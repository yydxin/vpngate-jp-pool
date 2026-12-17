#!/usr/bin/env python3
"""jp.yaml -> jp-concord.yaml: re-sign the shared VPN Gate client cert as X.509 v3/SHA256.
Concord (FlClash 0.9.6) rejects the original 2013 v1/SHA1 client cert; Mihomo accepts both.
Same key, same subject/issuer (self-signed CN=VPNGateClientCert,C=JP), CA cert untouched."""
import re, subprocess, sys, tempfile, os
src, dst = sys.argv[1], sys.argv[2]
text = open(src, encoding='utf-8').read()
def block(field, t):
    m = re.search(rf'(?m)^    {field}: \|\n((?:      .*\n)+)', t)
    if not m: sys.exit(f'no {field} block')
    return '\n'.join(l[6:] for l in m.group(1).splitlines()) + '\n'
cert_pem, key_pem = block('cert', text), block('key', text)
with tempfile.TemporaryDirectory() as d:
    open(f'{d}/cert.pem','w').write(cert_pem); open(f'{d}/key.pem','w').write(key_pem)
    subj = subprocess.check_output(['openssl','x509','-in',f'{d}/cert.pem','-noout','-subject','-nameopt','RFC2253'],text=True).strip().split('=',1)[1]
    # RFC2253 order is reversed; rebuild openssl -subj form
    parts = [p.strip() for p in subj.split(',')]
    subj_arg = '/' + '/'.join(reversed(parts))
    subprocess.check_call(['openssl','req','-new','-key',f'{d}/key.pem','-subj',subj_arg,'-out',f'{d}/csr.pem'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    open(f'{d}/ext.cnf','w').write('basicConstraints=critical,CA:FALSE\nkeyUsage=critical,digitalSignature,keyEncipherment\nextendedKeyUsage=clientAuth\nsubjectKeyIdentifier=hash\nauthorityKeyIdentifier=keyid:always\n')
    subprocess.check_call(['openssl','x509','-req','-in',f'{d}/csr.pem','-signkey',f'{d}/key.pem','-days','3650','-sha256','-extfile',f'{d}/ext.cnf','-out',f'{d}/new.pem'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    new_pem = open(f'{d}/new.pem').read()
indented = ''.join('      '+l+'\n' for l in new_pem.strip().splitlines())
out, n = re.subn(r'(?m)^(    cert: \|\n)(?:      .*\n)+', lambda m: m.group(1)+indented, text)
if n == 0: sys.exit('no cert blocks replaced')
out = out.replace('# Auto-refreshed every 3 hours by GitHub Actions; do not edit by hand.',
 '# Auto-refreshed every 3 hours by GitHub Actions; do not edit by hand.\n# Concord variant: client cert re-signed X.509 v3/SHA256 (same key/subject) for FlClash 0.9.6.')
open(dst,'w',encoding='utf-8').write(out)
print(f're-signed client cert in {n} nodes -> {dst}')
