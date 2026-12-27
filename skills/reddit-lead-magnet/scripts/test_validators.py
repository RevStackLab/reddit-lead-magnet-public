#!/usr/bin/env python3
"""Offline regression checks; all generated records are synthetic."""
import csv
import binascii
import struct
import zlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / 'assets/locked-report-master-v1.pptx'
CONTRACT = ROOT / 'references/template-contract-v1.json'
SPEC = importlib.util.spec_from_file_location('report_validator', ROOT / 'scripts/validate_report.py')
REPORT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REPORT)
SPEC = importlib.util.spec_from_file_location('dataset_validator', ROOT / 'scripts/validate_dataset.py')
DATA = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DATA)


def row():
    values = {field: '' for field in DATA.REQUIRED_COLUMNS}
    values.update(recordType='comment', brand='Synthetic', username='synthetic',
                  community='synthetic', text='Synthetic fixture, not research evidence.',
                  upvotes='12', createdAt='2026-12-27T00:00:00Z',
                  url='https://www.reddit.com/r/synthetic/comments/abc123/title/def456/',
                  sourceWindow='Synthetic fixture', promotionalRisk='false',
                  medicalOrSafetyClaim='false', quoteCandidate='true', themes='Synthetic')
    return values


class DatasetChecks(unittest.TestCase):
    def check_rows(self, rows):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'fixture.csv'
            with path.open('w', newline='') as handle:
                writer = csv.DictWriter(handle, fieldnames=sorted(DATA.REQUIRED_COLUMNS))
                writer.writeheader()
                writer.writerows(rows)
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_dataset.py'), str(path)],
                                    capture_output=True, text=True)
            return result.returncode, json.loads(result.stdout)

    def test_valid_record(self):
        code, result = self.check_rows([row()])
        self.assertEqual(code, 0)
        self.assertTrue(result['counts_ready_for_analysis'])

    def test_invalid_semantics_rejected(self):
        for field, value in [('recordType', 'banana'), ('url', 'javascript:invalid'),
                             ('url', 'https://reddit.com.evil.test/comments/abc123/'),
                             ('url', 'https://[invalid/comments/abc123/'),
                             ('upvotes', '1.9'), ('upvotes', ''), ('upvotes', 'nan'),
                             ('upvotes', 'inf'), ('createdAt', 'invalid'),
                             ('sourceWindow', ''), ('promotionalRisk', 'unknown'),
                             ('medicalOrSafetyClaim', ''), ('quoteCandidate', 'maybe')]:
            with self.subTest(field=field, value=value):
                record = row()
                record[field] = value
                code, result = self.check_rows([record])
                self.assertEqual(code, 1)
                self.assertFalse(result['counts_ready_for_analysis'])

    def test_duplicate_text_and_url_block_analysis(self):
        code, result = self.check_rows([row(), row()])
        self.assertEqual(code, 1)
        self.assertEqual(result['exact_duplicate_text_rows'], 1)
        self.assertEqual(result['duplicate_url_rows'], 1)

    def test_same_source_query_variant_blocks_analysis(self):
        first = row()
        second = row()
        second['url'] += '?utm_source=synthetic'
        second['text'] = 'Another synthetic capture of the same source.'
        code, result = self.check_rows([first, second])
        self.assertEqual(code, 1)
        self.assertEqual(result['duplicate_url_rows'], 1)

    def test_promotional_theme_excluded(self):
        record = row()
        record['promotionalRisk'] = 'true'
        code, result = self.check_rows([record])
        self.assertEqual(code, 0)
        self.assertEqual(result['usable_records'], 0)
        self.assertEqual(result['top_themes'], [])

    def test_missing_csv_field_fails_without_traceback(self):
        record = row()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'fixture.csv'
            keys = sorted(record)
            with path.open('w', newline='') as handle:
                writer = csv.writer(handle)
                writer.writerow(keys)
                writer.writerow([record[key] for key in keys[:-1]])
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_dataset.py'), str(path)],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertTrue(json.loads(result.stdout)['malformed_csv_rows'])


class ReportChecks(unittest.TestCase):
    def mutated(self, mutation, structure_only=True):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'fixture.pptx'
            with zipfile.ZipFile(MASTER) as source, zipfile.ZipFile(path, 'w') as target:
                for name in source.namelist():
                    target.writestr(name, mutation(name, source.read(name)))
            return REPORT.validate(path, MASTER, CONTRACT, structure_only)

    def test_raster_fallbacks_are_valid_pngs(self):
        with zipfile.ZipFile(MASTER) as archive:
            pngs = [name for name in archive.namelist() if name.startswith('ppt/media/') and name.endswith('.png')]
            self.assertTrue(pngs)
            for name in pngs:
                with self.subTest(image=name):
                    content = archive.read(name)
                    self.assertEqual(content[:8], b'\x89PNG\r\n\x1a\n')
                    position = 8
                    image_data = b''
                    while position < len(content):
                        size = struct.unpack('>I', content[position:position + 4])[0]
                        kind = content[position + 4:position + 8]
                        data = content[position + 8:position + 8 + size]
                        crc = struct.unpack('>I', content[position + 8 + size:position + 12 + size])[0]
                        self.assertEqual(crc, binascii.crc32(kind + data) & 0xffffffff)
                        if kind == b'IDAT':
                            image_data += data
                        position += size + 12
                    self.assertTrue(zlib.decompress(image_data))

    def test_master_structure_passes(self):
        self.assertEqual(REPORT.validate(MASTER, MASTER, CONTRACT, True)['status'], 'pass')

    def test_blank_master_not_finished_report(self):
        self.assertEqual(REPORT.validate(MASTER, MASTER, CONTRACT, False)['status'], 'fail')

    def test_actual_slide_order_change_rejected(self):
        def mutate(name, content):
            if name == 'ppt/presentation.xml':
                root = ET.fromstring(content)
                ids = root.find('p:sldIdLst', REPORT.NS)
                ids[:] = list(ids)[::-1]
                return ET.tostring(root)
            return content
        self.assertEqual(self.mutated(mutate)['status'], 'fail')

    def test_geometry_change_rejected(self):
        def mutate(name, content):
            if name == 'ppt/slides/slide1.xml':
                root = ET.fromstring(content)
                offset = root.find('.//a:off', REPORT.NS)
                offset.set('x', str(int(offset.get('x')) + 100))
                return ET.tostring(root)
            return content
        self.assertEqual(self.mutated(mutate)['status'], 'fail')

    def test_missing_relationship_rejected(self):
        def mutate(name, content):
            if name == 'ppt/_rels/presentation.xml.rels':
                root = ET.fromstring(content)
                for relationship in list(root):
                    if relationship.get('Type', '').endswith('/slide'):
                        root.remove(relationship)
                        break
                return ET.tostring(root)
            return content
        with self.assertRaisesRegex(ValueError, 'missing slide'):
            self.mutated(mutate)


if __name__ == '__main__':
    unittest.main(verbosity=2)
