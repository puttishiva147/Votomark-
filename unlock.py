#!/usr/bin/env python3
import argparse, getpass, json, hashlib, shutil, tempfile
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

def key_for(pw,salt):
    k=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=salt,iterations=600000)
    return k.derive(pw.encode())

p=argparse.ArgumentParser(description='Unlock Votomark protected source after authorization.')
p.add_argument('--out',default='votomark-unlocked',help='output directory')
a=p.parse_args()
root=Path(__file__).resolve().parent.parent
protected=root/'protected'; manifest=json.loads((protected/'manifest.json').read_text())
pw=getpass.getpass('Votomark Master Password: ')
out=Path(a.out).resolve(); out.mkdir(parents=True,exist_ok=True)
try:
    for item in manifest['files']:
        enc=protected/item['path']; rel=item['original']; salt=bytes.fromhex(item['salt']); nonce=bytes.fromhex(item['nonce'])
        data=AESGCM(key_for(pw,salt)).decrypt(nonce,enc.read_bytes(),rel.encode())
        if hashlib.sha256(data).hexdigest()!=item['sha256']: raise ValueError('integrity check failed')
        dest=out/rel; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(data)
except Exception:
    shutil.rmtree(out,ignore_errors=True)
    raise SystemExit('ACCESS DENIED: invalid password or corrupted protected file.')
print('ACCESS GRANTED. Votomark source unlocked at:',out)
