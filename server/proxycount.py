"""A localhost HTTP proxy that forwards to an upstream proxy and counts bytes.

Extraction tools (yt-dlp, gallery-dl) are pointed at 127.0.0.1 so every request
is measured. The listener is not reachable from outside the machine. Media uses
it only after a direct download of a proxy-extracted URL fails.
"""
import base64, select, socket, threading, time
from urllib.parse import urlparse


class Counter:
    def __init__(self, name):
        self.name = name
        self._lock = threading.Lock()
        self.inbound = 0
        self.outbound = 0
        self.requests = 0
        self.refusal = ''
        self.refused_at = 0.0

    def refused(self, status_line):
        """The upstream proxy refused a tunnel (for example `407 TRAFFIC_EXHAUSTED` when the plan has no data left)."""
        with self._lock:
            self.refusal = status_line[:80]
            self.refused_at = time.time()

    def ok(self):
        with self._lock:
            self.refusal = ''

    def add(self, direction, n):
        with self._lock:
            if direction == 'in':
                self.inbound += n
            else:
                self.outbound += n

    def hit(self):
        with self._lock:
            self.requests += 1

    def snapshot(self):
        with self._lock:
            return {'in': self.inbound, 'out': self.outbound, 'requests': self.requests,
                    'refusal': self.refusal, 'refused_ago': int(time.time() - self.refused_at) if self.refusal else None}


class UpstreamRefused(OSError):
    """The upstream proxy answered the CONNECT with something other than 200. Carries its status line."""


def _read_headers(sock):
    data = b''
    while b'\r\n\r\n' not in data:
        chunk = sock.recv(4096)
        if not chunk:
            break
        data += chunk
        if len(data) > 65536:
            break
    return data


def _connect_upstream(upstream, host, port, counter):
    parsed = urlparse(upstream)
    remote = socket.create_connection((parsed.hostname, parsed.port or 80), timeout=30)
    auth = ''
    if parsed.username:
        raw = f'{parsed.username}:{parsed.password or ""}'.encode()
        auth = 'Proxy-Authorization: Basic ' + base64.b64encode(raw).decode() + '\r\n'
    request = f'CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n{auth}\r\n'.encode()
    remote.sendall(request)
    counter.add('out', len(request))
    reply = _read_headers(remote)
    counter.add('in', len(reply))
    status = reply.split(b'\r\n', 1)[0]
    if b' 200 ' not in status:
        remote.close()
        line = status.decode('latin1', 'replace').strip() or 'HTTP/1.1 502 Bad Gateway'
        counter.refused(line.split(' ', 1)[-1])
        raise UpstreamRefused(line)
    counter.ok()
    return remote


def _splice(left, right, counter):
    sockets = [left, right]
    try:
        while True:
            readable, _, _ = select.select(sockets, [], [], 60)
            if not readable:
                break
            for sock in readable:
                other = right if sock is left else left
                data = sock.recv(65536)
                if not data:
                    return
                counter.add('in' if sock is right else 'out', len(data))
                other.sendall(data)
    except OSError:
        pass
    finally:
        for sock in (left, right):
            try:
                sock.close()
            except OSError:
                pass


def _handle(client, upstream, counter):
    try:
        header = _read_headers(client)
        if not header:
            client.close()
            return
        counter.hit()
        line = header.split(b'\r\n', 1)[0].decode('latin1', 'replace')
        parts = line.split(' ')
        if len(parts) >= 2 and parts[0].upper() == 'CONNECT':
            host, _, port = parts[1].partition(':')
            try:
                remote = _connect_upstream(upstream, host, int(port or 443), counter)
            except UpstreamRefused as refusal:
                # Pass the upstream's own status on (407 TRAFFIC_EXHAUSTED), so the caller can tell
                # "no proxy data left" from a dropped connection.
                client.sendall(str(refusal).encode('latin1', 'replace') + b'\r\n\r\n')
                client.close()
                return
            client.sendall(b'HTTP/1.1 200 Connection Established\r\n\r\n')
            _splice(client, remote, counter)
            return
        # Plain HTTP proxy request: hand the whole header to the upstream proxy.
        remote_addr = urlparse(upstream)
        remote = socket.create_connection((remote_addr.hostname, remote_addr.port or 80), timeout=30)
        remote.sendall(header)
        counter.add('out', len(header))
        _splice(client, remote, counter)
    except Exception:
        try:
            client.close()
        except OSError:
            pass


def start(upstream, name):
    """-> (http://127.0.0.1:port, Counter). The thread is a daemon."""
    counter = Counter(name)
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('127.0.0.1', 0))
    server.listen(64)
    port = server.getsockname()[1]

    def serve():
        while True:
            try:
                client, _ = server.accept()
            except OSError:
                return
            threading.Thread(target=_handle, args=(client, upstream, counter), daemon=True).start()

    threading.Thread(target=serve, daemon=True).start()
    return f'http://127.0.0.1:{port}', counter
