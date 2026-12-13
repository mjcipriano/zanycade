#!/usr/bin/env python3
"""Verify recovery receipts and every archived payload without extracting files."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path, PurePosixPath
import tarfile


def sha256(stream):
    result = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b''):
        result.update(block)
    return result.hexdigest()


def verify(receipt_path):
    receipt = json.loads(receipt_path.read_text())
    name = receipt['archive']
    if Path(name).name != name or not name.endswith('.tar.gz'):
        raise ValueError('Receipt archive must be a local .tar.gz basename')
    archive = receipt_path.parent / name
    manifest = receipt_path.parent / (receipt['group'] + '.manifest.jsonl')
    if manifest.parent != receipt_path.parent:
        raise ValueError('Invalid group name')
    if archive.stat().st_size != receipt['bytes']:
        raise ValueError('Archive size mismatch')
    with archive.open('rb') as stream:
        if sha256(stream) != receipt['sha256']:
            raise ValueError('Archive checksum mismatch')
    count = 0
    with tarfile.open(archive, 'r|gz') as tf, manifest.open() as mf:
        for member, line in itertools.zip_longest(tf, mf):
            if member is None or line is None:
                raise ValueError('Manifest member count mismatch')
            row = json.loads(line)
            path = PurePosixPath(member.name)
            if path.is_absolute() or '..' in path.parts:
                raise ValueError('Unsafe archive member path')
            for field, actual in [('path', member.name), ('size', member.size),
                                  ('mode', member.mode), ('uid', member.uid),
                                  ('gid', member.gid), ('mtime', member.mtime),
                                  ('type', member.type.decode('ascii', 'replace')),
                                  ('linkname', member.linkname)]:
                if row[field] != actual:
                    raise ValueError(f'Manifest mismatch: {field}')
            if member.isfile() and sha256(tf.extractfile(member)) != row['sha256']:
                raise ValueError('Member checksum mismatch')
            count += 1
    if count != receipt['members']:
        raise ValueError('Receipt member count mismatch')
    print(f'{name}: verified {count} members; no extraction performed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('receipts', type=Path, nargs='+')
    args = parser.parse_args()
    for receipt in args.receipts:
        verify(receipt)


if __name__ == '__main__':
    main()
