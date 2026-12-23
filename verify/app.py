# -*- coding: utf-8 -*-
"""Azuli root verification station — public verification layer for scoped-key seals.
- Serves the public material directory (root pub + all Organ Authorization credentials)
- POST /api/verify: accepts any scoped receipt, selects credential by cred_serial,
  recomputes four steps (v:1/v:2 legacy) or five steps (v:3 strictly paired) offline
- Never signs. Never calls back to an issuer. No private key on this host.
A-form: open submission (append-only, uncurated); B-content: seeded with the live scopes.
"""
import os, json, re, hashlib, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ed25519 as E

MAT = os.path.join(HERE, 'materials')
ROOT_PUB = bytes.fromhex(open(os.path.join(MAT, 'root_pub.hex'), encoding='utf-8').read().strip())
NAME_INTENT = re.compile(r'^[A-Za-z0-9][A-Za-z0-9-]{1,}$')
HASH_INTENT = re.compile(r'^[0-9a-f]{8}$')

def _load_creds():
    out = {}
    for fn in os.listdir(MAT):
        if fn.endswith('.json') and fn != 'index.json':
            c = json.load(open(os.path.join(MAT, fn), encoding='utf-8'))
            if c.get('serial'):
                out[c['serial']] = c
    return out

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')

def verify(receipt, creds):
    """Offline verification. Returns (ok, why, scope, extras)."""
    serial = receipt.get('cred_serial', '')
    if serial not in creds:
        return False, 'credential_not_in_directory', None, {}
    cred = creds[serial]
    cs = dict(cred); csig = bytes.fromhex(cs.pop('sig'))
    if not E.verify(ROOT_PUB, canonical(cs), csig):
        return False, 'credential_root_sig_bad', None, {}
    scope = cs.get('scope', '')
    seq_alloc = cs.get('seq_alloc')
    seal_seq = receipt.get('seal_seq')
    scoped_pub = bytes.fromhex(cs['scoped_pub'])
    fp = E.fingerprint(scoped_pub); fp = fp.hex() if isinstance(fp, bytes) else fp
    extras = {'credential_version': cred.get('v', 1), 'verification_path': 'legacy'}

    if cred.get('v') == 3:
        extras['verification_path'] = 'paired'
        iu = receipt.get('intent_uri', '')
        tmpl = cred.get('intent_template', '')
        if not (iu.startswith('rttp://') and '/' not in iu[7:] and '.' in iu[7:]
                and tmpl == 'rttp://*.' + iu[7:].split('.', 1)[1]):
            return False, 'intent_template_bad', scope, {}
        intent = iu[7:].split('.', 1)[0]
        if not (NAME_INTENT.match(intent) or HASH_INTENT.match(intent)):
            return False, 'intent_syntax_bad', scope, {}
        subject = receipt.get('subject', '')
        if not subject.startswith(scope[:-1]):
            return False, 'subject_out_of_scope', scope, {}
        if not isinstance(seq_alloc, list) or not isinstance(seal_seq, int) or not (seq_alloc[0] <= seal_seq <= seq_alloc[1]):
            return False, 'seq_out_of_alloc', scope, {}
        authority = iu[7:].split('/', 1)[0]
        rs = hashlib.sha256(authority.encode('ascii')).hexdigest()[:32]
        if rs != receipt.get('route_shard'):
            return False, 'route_shard_bad', scope, {}
        if receipt.get('address') != 'iqa://' + rs + '.forge.iqa':
            return False, 'address_pairing_bad', scope, {}
        if fp[:16] != receipt.get('scoped_fp'):
            return False, 'scoped_fp_mismatch', scope, {}
        body = {k: v for k, v in receipt.items() if k not in ('sig', 'address', 'canonical_digest')}
        if hashlib.sha256(canonical(body)).hexdigest() != receipt.get('canonical_digest'):
            return False, 'canonical_digest_bad', scope, {}
        rsig = dict(receipt); rsig.pop('address', None); rsig.pop('sig', None)
        if not E.verify(scoped_pub, canonical(rsig), bytes.fromhex(receipt['sig'])):
            return False, 'record_sig_bad', scope, {}
        extras.update(intent_uri=iu, route_shard=rs, canonical_digest=receipt.get('canonical_digest'))
        return True, 'VERIFIED', scope, extras

    # legacy v:1 / v:2 four steps
    if seal_seq is not None:
        if not isinstance(seq_alloc, list) or not (seq_alloc[0] <= seal_seq <= seq_alloc[1]):
            return False, 'seq_out_of_alloc', scope, {}
    if fp[:16] != receipt.get('scoped_fp'):
        return False, 'scoped_fp_mismatch', scope, {}
    subject = receipt.get('subject', '')
    if not subject.startswith(scope[:-1]):
        return False, 'subject_out_of_scope', scope, {}
    rs = dict(receipt); rsig = bytes.fromhex(rs.pop('sig')); addr = rs.pop('address', '')
    if not E.verify(scoped_pub, canonical(rs), rsig):
        return False, 'record_sig_bad', scope, {}
    if addr != 'iqa://' + hashlib.sha256(canonical(rs)).hexdigest()[:32] + '.forge.iqa':
        return False, 'address_derive_bad', scope, {}
    return True, 'VERIFIED', scope, extras

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, obj, ctype='application/json; charset=utf-8'):
        b = obj if isinstance(obj, bytes) else json.dumps(obj, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(b)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        p = self.path.split('?', 1)[0]
        m = {'/': 'index.html', '/index.html': 'index.html', '/style.css': 'style.css',
             '/favicon.svg': 'favicon.svg',
             '/materials/index.json': os.path.join('materials', 'index.json'),
             '/materials/root_pub.hex': os.path.join('materials', 'root_pub.hex')}
        if p in m:
            fp = os.path.join(HERE, m[p])
            if os.path.isfile(fp):
                ct = {'/style.css': 'text/css; charset=utf-8', '/favicon.svg': 'image/svg+xml',
                      '/materials/root_pub.hex': 'text/plain; charset=utf-8'}.get(p, 'text/html; charset=utf-8')
                if p == '/materials/index.json': ct = 'application/json; charset=utf-8'
                return self._send(200, open(fp, 'rb').read(), ct)
        if p.startswith('/materials/') and p.endswith('.json'):
            fn = os.path.basename(p)
            fp = os.path.join(MAT, fn)
            if os.path.isfile(fp):
                return self._send(200, open(fp, 'rb').read())
        self._send(404, {'error': 'not found'})

    def do_POST(self):
        if self.path.split('?', 1)[0] != '/api/verify':
            return self._send(404, {'error': 'not found'})
        try:
            n = int(self.headers.get('Content-Length', 0))
            obj = json.loads(self.rfile.read(n).decode('utf-8'))
        except Exception as e:
            return self._send(400, {'error': 'bad json', 'detail': str(e)[:100]})
        receipt = obj.get('receipt', obj)
        creds = _load_creds()
        ok, why, scope, extras = verify(receipt, creds)
        return self._send(200, {'ok': ok, 'why': why, 'organ_stamp': 'IQA Organ Stamp (delegated)',
                                'seal_seq': receipt.get('seal_seq'),
                                'seq_alloc': creds.get(receipt.get('cred_serial', ''), {}).get('seq_alloc'),
                                'scope': scope, 'serial': receipt.get('cred_serial'),
                                'subject': receipt.get('subject'), **extras})

if __name__ == '__main__':
    print('[azuli-verify] http://127.0.0.1:8133/', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8133), H).serve_forever()
