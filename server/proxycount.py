"""A localhost HTTP proxy that forwards to an upstream proxy and counts bytes.

Extraction tools (yt-dlp, gallery-dl) are pointed at 127.0.0.1 so every request
is measured. The listener is not reachable from outside the machine. Media uses
it only after a direct download of a proxy-extracted URL fails.
"""
import base64, os, select, socket, threading, time
from urllib.parse import quote, urlparse

# Bytes one job may send and receive through the paid proxy (both directions, all of its links together).
# Above this, the proxy refuses that job's new connections and cuts its open ones.
JOB_CAP_BYTES = int(os.environ.get('PROXY_JOB_CAP_MB', '100') or 0) * 1024 * 1024
CAP_STATUS = 'HTTP/1.1 403 PROXY_JOB_CAP'


def tagged(local_url, job_id, n=None):
    """The local proxy address with this job (and link) as the user name, so its bytes are counted and capped."""
    if not local_url or not job_id:
        return local_url
    parsed = urlparse(local_url)
    if parsed.hostname not in ('127.0.0.1', 'localhost') or parsed.username:
        return local_url   # only our own counting listener understands the tag
    tag = f'{job_id}.{n}' if n is not None else str(job_id)
    return f'{parsed.scheme}://{quote(tag, safe=".")}:x@{parsed.hostname}:{parsed.port}'


def _tag_of(header):
    """The job tag from a Proxy-Authorization: Basic header, or ''."""
    for line in header.split(b'\r\n')[1:]:
        name, _, value = line.partition(b':')
        if name.strip().lower() != b'proxy-authorization':
            continue
        value = value.strip()
        if not value.lower().startswith(b'basic '):
            return ''
        try:
            user = base64.b64decode(value[6:]).decode('utf-8', 'replace').split(':', 1)[0]
        except Exception:
            return ''
        return user[:80]
    return ''


def _strip_auth(header):
    """The request header without our own Proxy-Authorization (the upstream gets its own)."""
    lines = header.split(b'\r\n')
    kept = [l for l in lines if not l.lower().startswith(b'proxy-authorization:')]
    return b'\r\n'.join(kept)


class Counter:
    def __init__(self, name):
        self.name = name
        self._lock = threading.Lock()
        self.inbound = 0
        self.outbound = 0
        self.requests = 0
        self.refusal = ''
        self.refused_at = 0.0
        self.tags = {}      # 'job.n' -> bytes
        self.jobs = {}      # 'job' -> bytes
        self.capped = set()

    def refused(self, status_line):
        """The upstream proxy refused a tunnel (for example `407 TRAFFIC_EXHAUSTED` when the plan has no data left)."""
        with self._lock:
            self.refusal = status_line[:80]
            self.refused_at = time.time()

    def ok(self):
        with self._lock:
            self.refusal = ''

    def add(self, direction, n, tag=''):
        """Count n bytes. Returns False once the tag's job is over JOB_CAP_BYTES (the caller then cuts it)."""
        with self._lock:
            if direction == 'in':
                self.inbound += n
            else:
                self.outbound += n
            if not tag:
                return True
            job = tag.split('.', 1)[0]
            self.tags[tag] = self.tags.get(tag, 0) + n
            self.jobs[job] = self.jobs.get(job, 0) + n
            if JOB_CAP_BYTES and self.jobs[job] > JOB_CAP_BYTES:
                self.capped.add(job)
                return False
            return True

    def over_cap(self, job_id):
        with self._lock:
            return str(job_id) in self.capped or bool(JOB_CAP_BYTES and self.jobs.get(str(job_id), 0) > JOB_CAP_BYTES)

    def tag_bytes(self, job_id, n=None):
        with self._lock:
            if n is None:
                return self.jobs.get(str(job_id), 0)
            return self.tags.get(f'{job_id}.{n}', 0)

    def forget(self, job_id):
        with self._lock:
            job = str(job_id)
            self.jobs.pop(job, None)
            self.capped.discard(job)
            for tag in [t for t in self.tags if t.split('.', 1)[0] == job]:
                self.tags.pop(tag, None)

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


def _connect_upstream(upstream, host, port, counter, tag=''):
    parsed = urlparse(upstream)
    remote = socket.create_connection((parsed.hostname, parsed.port or 80), timeout=30)
    auth = ''
    if parsed.username:
        raw = f'{parsed.username}:{parsed.password or ""}'.encode()
        auth = 'Proxy-Authorization: Basic ' + base64.b64encode(raw).decode() + '\r\n'
    request = f'CONNECT {host}:{port} HTTP/1.1\r\nHost: {host}:{port}\r\n{auth}\r\n'.encode()
    remote.sendall(request)
    counter.add('out', len(request), tag)
    reply = _read_headers(remote)
    counter.add('in', len(reply), tag)
    status = reply.split(b'\r\n', 1)[0]
    if b' 200 ' not in status:
        remote.close()
        line = status.decode('latin1', 'replace').strip() or 'HTTP/1.1 502 Bad Gateway'
        counter.refused(line.split(' ', 1)[-1])
        raise UpstreamRefused(line)
    counter.ok()
    return remote


def _splice(left, right, counter, tag=''):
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
                within = counter.add('in' if sock is right else 'out', len(data), tag)
                other.sendall(data)
                if not within:
                    return   # this job used up its proxy allowance: cut the connection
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
        tag = _tag_of(header)
        if tag and counter.over_cap(tag.split('.', 1)[0]):
            client.sendall(CAP_STATUS.encode() + b'\r\n\r\n')
            client.close()
            return
        header = _strip_auth(header) if tag else header
        line = header.split(b'\r\n', 1)[0].decode('latin1', 'replace')
        parts = line.split(' ')
        if len(parts) >= 2 and parts[0].upper() == 'CONNECT':
            host, _, port = parts[1].partition(':')
            try:
                remote = _connect_upstream(upstream, host, int(port or 443), counter, tag)
            except UpstreamRefused as refusal:
                # Pass the upstream's own status on (407 TRAFFIC_EXHAUSTED), so the caller can tell
                # "no proxy data left" from a dropped connection.
                client.sendall(str(refusal).encode('latin1', 'replace') + b'\r\n\r\n')
                client.close()
                return
            client.sendall(b'HTTP/1.1 200 Connection Established\r\n\r\n')
            _splice(client, remote, counter, tag)
            return
        # Plain HTTP proxy request: hand the whole header to the upstream proxy.
        remote_addr = urlparse(upstream)
        remote = socket.create_connection((remote_addr.hostname, remote_addr.port or 80), timeout=30)
        upstream_auth = ''
        if remote_addr.username:
            raw = f'{remote_addr.username}:{remote_addr.password or ""}'.encode()
            upstream_auth = 'Proxy-Authorization: Basic ' + base64.b64encode(raw).decode()
        if upstream_auth:
            head, _, rest = header.partition(b'\r\n')
            header = head + b'\r\n' + upstream_auth.encode() + b'\r\n' + rest
        remote.sendall(header)
        counter.add('out', len(header), tag)
        _splice(client, remote, counter, tag)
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
