#!/usr/bin/env python3
"""Create and verify a SHA-256 manifest for one local artifact."""
import argparse
import hashlib
import json
from pathlib import Path

def checksum(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for data in iter(lambda:f.read(1024*1024),b''):h.update(data)
    return h.hexdigest()

def make_manifest(path):
    p=Path(path)
    return {'filename':p.name,'bytes':p.stat().st_size,'sha256':checksum(p)}

def check_manifest(path,manifest):
    return make_manifest(path)=={key:manifest.get(key) for key in ('filename','bytes','sha256')}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation',choices=('create','verify'))
    parser.add_argument('artifact')
    parser.add_argument('--manifest',required=True)
    a=parser.parse_args()
    try:
        if a.operation=='create':
            Path(a.manifest).write_text(json.dumps(make_manifest(a.artifact),indent=2)+'\n',encoding='utf-8')
            print('Manifest written')
        else:
            valid=check_manifest(a.artifact,json.loads(Path(a.manifest).read_text(encoding='utf-8')))
            print('PASS: digest and metadata match' if valid else 'FAIL: artifact mismatch')
            return 0 if valid else 1
    except (OSError,ValueError,TypeError) as e:
        parser.exit(2,f'Cannot process artifact: {e}\n')
    return 0
if __name__=='__main__':raise SystemExit(main())
