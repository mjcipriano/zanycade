#!/usr/bin/env python3
"""Integrity tests using disposable archives; no cabinet access."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
from verify_recovery import verify


class RecoveryVerificationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.receipt = self.root / 'sample.receipt.json'
        self.archive = self.root / 'sample.tar.gz'
        self.manifest = self.root / 'sample.manifest.jsonl'
        self.build()

    def build(self, name='home/pi/example.cfg'):
        payload = b'example = preserved\n'
        member = tarfile.TarInfo(name)
        member.size = len(payload)
        member.mode = 0o640
        member.uid = member.gid = 1000
        link = tarfile.TarInfo('home/pi/.emulationstation')
        link.type = tarfile.SYMTYPE
        link.linkname = '/opt/retropie/configs/all/emulationstation'
        with tarfile.open(self.archive, 'w:gz') as tf:
            tf.addfile(member, io.BytesIO(payload))
            tf.addfile(link)
        rows = []
        for m in (member, link):
            row = dict(path=m.name, size=m.size, mode=m.mode, uid=m.uid,
                       gid=m.gid, mtime=m.mtime, type=m.type.decode(), linkname=m.linkname)
            if m.isfile():
                row['sha256'] = hashlib.sha256(payload).hexdigest()
            rows.append(row)
        self.manifest.write_text(''.join(json.dumps(r)+'\n' for r in rows))
        self.receipt.write_text(json.dumps(dict(group='sample', archive=self.archive.name,
            bytes=self.archive.stat().st_size, members=2,
            sha256=hashlib.sha256(self.archive.read_bytes()).hexdigest())))

    def test_valid_archive_and_absolute_link_are_verified_without_extraction(self):
        with contextlib.redirect_stdout(io.StringIO()):
            verify(self.receipt)
        self.assertFalse((self.root/'home').exists())

    def test_corrupt_archive_rejected(self):
        data = bytearray(self.archive.read_bytes()); data[-12] ^= 1
        self.archive.write_bytes(data)
        with self.assertRaisesRegex(ValueError, 'checksum'):
            verify(self.receipt)

    def test_tampered_manifest_rejected(self):
        self.manifest.write_text(self.manifest.read_text().replace('preserved', 'changed').replace('"mode": 416', '"mode": 511'))
        with self.assertRaisesRegex(ValueError, 'Manifest mismatch'):
            verify(self.receipt)

    def test_missing_manifest_member_rejected(self):
        self.manifest.write_text(self.manifest.read_text().splitlines()[0]+'\n')
        with self.assertRaisesRegex(ValueError, 'count mismatch'):
            verify(self.receipt)

    def test_parent_traversal_rejected(self):
        self.build('../outside')
        with self.assertRaisesRegex(ValueError, 'Unsafe'):
            verify(self.receipt)

    def test_receipt_cannot_name_external_archive(self):
        r=json.loads(self.receipt.read_text());r['archive']='../sample.tar.gz'
        self.receipt.write_text(json.dumps(r))
        with self.assertRaisesRegex(ValueError, 'basename'):
            verify(self.receipt)


if __name__ == '__main__':
    unittest.main()
