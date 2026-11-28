"""Verify exact exported bytes and reject unexpected archive contents."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify(root=ROOT):
    manifest = json.loads((root/'provenance/source_manifest.json').read_text(encoding='utf-8'))
    errors = []
    expected = set()
    for record in manifest['files']:
        path = (root/record['path']).resolve()
        expected.add(record['path'])
        if not path.is_relative_to((root/'archive').resolve()):
            errors.append('Unsafe path: '+record['path'])
        elif not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
            errors.append('Missing or changed: '+record['path'])
    actual = {p.relative_to(root).as_posix() for p in (root/'archive').rglob('*') if p.is_file()}
    errors += ['Unmanifested archive file: '+p for p in sorted(actual-expected-{'archive/README.md'})]
    if errors: raise SystemExit('\n'.join(errors))
    return len(expected)


if __name__ == '__main__':
    print(f'Verified {verify()} exact source/evidence exports. Hash identity is not scientific replication.')
