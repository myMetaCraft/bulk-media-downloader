/* Builds the ZIP in a background thread so the page stays responsive (INP).
   The same code is kept inline in the page (tools/make_site.py) as a fallback. */
var CRC = (function () {
  var table = new Uint32Array(256), n, k, c;
  for (n = 0; n < 256; n++) { c = n; for (k = 0; k < 8; k++) c = (c & 1) ? (0xedb88320 ^ (c >>> 1)) : (c >>> 1); table[n] = c >>> 0; }
  return table;
})();
function crc32(data) {
  var c = 0xffffffff, i;
  for (i = 0; i < data.length; i++) c = CRC[(c ^ data[i]) & 255] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}
function le(n, bytes) {
  var out = new Uint8Array(bytes), i;
  for (i = 0; i < bytes; i++) { out[i] = n & 255; n = Math.floor(n / 256); }
  return out;
}
function zipStore(files) {
  var parts = [], central = [], offset = 0, enc = new TextEncoder(), utf8 = 0x0800;
  files.forEach(function (file) {
    var name = enc.encode(file.name), crc = crc32(file.data), local = [
      le(0x04034b50, 4), le(20, 2), le(utf8, 2), le(0, 2), le(0, 2), le(0, 2),
      le(crc, 4), le(file.data.length, 4), le(file.data.length, 4), le(name.length, 2), le(0, 2), name
    ];
    var localSize = local.reduce(function (sum, part) { return sum + part.length; }, 0);
    parts.push.apply(parts, local); parts.push(file.data);
    central.push(le(0x02014b50, 4), le(20, 2), le(20, 2), le(utf8, 2), le(0, 2), le(0, 2), le(0, 2),
      le(crc, 4), le(file.data.length, 4), le(file.data.length, 4), le(name.length, 2), le(0, 2), le(0, 2),
      le(0, 2), le(0, 2), le(0, 4), le(offset, 4), name);
    offset += localSize + file.data.length;
  });
  var cdSize = central.reduce(function (sum, part) { return sum + part.length; }, 0);
  parts.push.apply(parts, central);
  parts.push(le(0x06054b50, 4), le(0, 2), le(0, 2), le(files.length, 2), le(files.length, 2), le(cdSize, 4), le(offset, 4), le(0, 2));
  return new Blob(parts, {type: 'application/zip'});
}

self.onmessage = function (e) {
  var files = e.data.files || [];
  Promise.all(files.map(function (file) {
    var data = file.data;
    if (data instanceof Blob) return data.arrayBuffer().then(function (buf) { return {name: file.name, data: new Uint8Array(buf)}; });
    return Promise.resolve({name: file.name, data: data});
  })).then(function (ready) {
    self.postMessage({blob: zipStore(ready)});
  }).catch(function (err) {
    self.postMessage({error: String(err && err.message || err)});
  });
};
