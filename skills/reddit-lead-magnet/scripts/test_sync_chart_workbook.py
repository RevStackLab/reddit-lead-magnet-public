#!/usr/bin/env python3
"""Offline tests for chart/backing-cell consistency; no live research is bundled."""
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
import zipfile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('syncer', ROOT / 'scripts/sync_chart_workbook.py')
S = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(S)
MASTER = ROOT / 'assets/locked-report-master-v1.pptx'


class ChartSyncChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.source = self.folder / 'source.pptx'
        self.output = self.folder / 'output.pptx'
        self.infos, self.contents = S.package(MASTER.read_bytes())
        self.chart_name = next(name for name, data in self.contents.items() if name.endswith('.xml') and ET.fromstring(data).tag == '{' + S.C + '}chartSpace')
        # Build a synthetic cached chart + workbook over the neutral master.
        # The blank master itself uses literal chart data without a workbook.
        self.chart = ET.Element('{' + S.C + '}chartSpace')
        series = ET.SubElement(ET.SubElement(self.chart, '{' + S.C + '}chart'), '{' + S.C + '}ser')
        for role, kind, formula, values in [
            ('tx', 'str', "'Chart Data'!$B$1", ['Synthetic series']),
            ('cat', 'str', "'Chart Data'!$A$2:$A$7", ['One', 'Two', 'Three', 'Four', 'Five', 'Six']),
            ('val', 'num', "'Chart Data'!$B$2:$B$7", ['0.1', '0.2', '0.3', '0.4', '0.5', '0.6'])]:
            ref = ET.SubElement(ET.SubElement(series, '{' + S.C + '}' + role), '{' + S.C + '}' + kind + 'Ref')
            ET.SubElement(ref, '{' + S.C + '}f').text = formula
            cache = ET.SubElement(ref, '{' + S.C + '}' + kind + 'Cache')
            ET.SubElement(cache, '{' + S.C + '}ptCount', {'val': str(len(values))})
            for i, value in enumerate(values):
                ET.SubElement(ET.SubElement(cache, '{' + S.C + '}pt', {'idx': str(i)}), '{' + S.C + '}v').text = value
        ET.SubElement(self.chart, '{' + S.C + '}externalData', {'{' + S.R + '}id': 'rBook'})
        self.workbook_name = 'ppt/slides/charts/embeddings/synthetic.xlsx'
        relpath = str(Path(self.chart_name).parent / '_rels' / (Path(self.chart_name).name + '.rels'))
        relns = 'http://schemas.openxmlformats.org/package/2006/relationships'
        self.contents[relpath] = ('<Relationships xmlns="' + relns + '"><Relationship Id="rBook" Type="' + S.R + '/package" Target="embeddings/synthetic.xlsx"/></Relationships>').encode()
        self.sheet_name = 'xl/worksheets/sheet1.xml'
        sheet = ET.Element('{' + S.X + '}worksheet')
        data = ET.SubElement(sheet, '{' + S.X + '}sheetData')
        for r in range(1, 8):
            line = ET.SubElement(data, '{' + S.X + '}row', {'r': str(r)})
            for column in (['B'] if r == 1 else ['A', 'B']):
                cell = ET.SubElement(line, '{' + S.X + '}c', {'r': column + str(r), 's': '1', 't': 'n'})
                ET.SubElement(cell, '{' + S.X + '}v').text = '0'
        self.wc = {
            'xl/workbook.xml': ('<workbook xmlns="' + S.X + '" xmlns:r="' + S.R + '"><sheets><sheet name="Chart Data" sheetId="1" r:id="rSheet"/></sheets></workbook>').encode(),
            'xl/_rels/workbook.xml.rels': ('<Relationships xmlns="' + relns + '"><Relationship Id="rSheet" Type="' + S.R + '/worksheet" Target="worksheets/sheet1.xml"/></Relationships>').encode(),
            self.sheet_name: ET.tostring(sheet),
        }
        self.wi = [zipfile.ZipInfo(name) for name in self.wc]
        self.infos += [zipfile.ZipInfo(relpath), zipfile.ZipInfo(self.workbook_name)]

    def tearDown(self):
        self.temp.cleanup()

    def write(self):
        self.contents[self.chart_name] = ET.tostring(self.chart)
        self.contents[self.workbook_name] = S.packed(self.wi, self.wc)
        self.source.write_bytes(S.packed(self.infos, self.contents))

    def test_cache_names_categories_numbers_sync_exactly_and_layout_unchanged(self):
        refs = self.chart.findall('.//c:strRef', S.NS)
        refs[0].find('c:strCache/c:pt/c:v', S.NS).text = 'Synthetic title'
        for i, point in enumerate(refs[1].findall('c:strCache/c:pt/c:v', S.NS)):
            point.text = 'Synthetic category ' + str(i)
        numbers = self.chart.findall('.//c:numRef/c:numCache/c:pt/c:v', S.NS)
        numbers[0].text = '0.20588235294117646'
        sheet = ET.fromstring(self.wc[self.sheet_name])
        row = ET.SubElement(sheet.find('x:sheetData', S.NS), '{' + S.X + '}row', {'r': '20'})
        cell = ET.SubElement(row, '{' + S.X + '}c', {'r': 'Z20'})
        ET.SubElement(cell, '{' + S.X + '}f').text = '1+2'
        ET.SubElement(cell, '{' + S.X + '}v').text = '3'
        self.wc[self.sheet_name] = ET.tostring(sheet)
        self.write()
        source_bytes = self.source.read_bytes()
        result = S.sync(self.source, self.output)
        self.assertGreater(result['cells_synchronized'], 0)
        self.assertEqual(self.source.read_bytes(), source_bytes)
        _, output = S.package(self.output.read_bytes())
        self.assertEqual({n: d for n, d in output.items() if n != self.workbook_name}, {n: d for n, d in self.contents.items() if n != self.workbook_name})
        _, workbook = S.package(output[self.workbook_name])
        sheet = ET.fromstring(workbook[self.sheet_name])
        cells = {c.get('r'): c for c in sheet.findall('.//x:c', S.NS)}
        self.assertEqual(cells['B1'].find('x:is/x:t', S.NS).text, 'Synthetic title')
        self.assertEqual(cells['A2'].find('x:is/x:t', S.NS).text, 'Synthetic category 0')
        self.assertEqual(cells['B2'].find('x:v', S.NS).text, '0.20588235294117646')
        self.assertEqual(cells['Z20'].find('x:f', S.NS).text, '1+2')
        self.assertEqual(cells['Z20'].find('x:v', S.NS).text, '3')

    def test_formula_target_is_rejected_without_output(self):
        sheet = ET.fromstring(self.wc[self.sheet_name])
        cell = next(c for c in sheet.findall('.//x:c', S.NS) if c.get('r') == 'B1')
        ET.SubElement(cell, '{' + S.X + '}f').text = '1+2'
        self.wc[self.sheet_name] = ET.tostring(sheet)
        self.write()
        with self.assertRaisesRegex(ValueError, 'formula cell'):
            S.sync(self.source, self.output)
        self.assertFalse(self.output.exists())

    def test_unsupported_references_rejected(self):
        for ref in ["'[Other.xlsx]Sheet1'!$B$1", "'Chart Data'!$B$1,$D$1", "'Chart Data'!$A$1:$B$2", "NamedRange", "'Chart Data'!$B$0"]:
            with self.subTest(reference=ref), self.assertRaises(ValueError):
                S.cells(ref)

    def test_external_chart_relationship_rejected(self):
        relpath = str(Path(self.chart_name).parent / '_rels' / (Path(self.chart_name).name + '.rels'))
        rels = ET.fromstring(self.contents[relpath])
        rels[0].set('TargetMode', 'External')
        self.contents[relpath] = ET.tostring(rels)
        self.write()
        with self.assertRaisesRegex(ValueError, 'External'):
            S.sync(self.source, self.output)
        self.assertFalse(self.output.exists())

    def test_zip_path_escape_rejected(self):
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, 'w') as z:
            z.writestr('../unsafe', 'synthetic')
        with self.assertRaisesRegex(ValueError, 'Unsafe'):
            S.package(stream.getvalue())

    def test_existing_output_and_source_overwrite_rejected(self):
        self.write()
        self.output.write_bytes(b'preserve existing file')
        for path in [self.source, self.output]:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, 'new path'):
                S.sync(self.source, path)
        self.assertEqual(self.output.read_bytes(), b'preserve existing file')

    def test_nonfinite_cache_rejected(self):
        self.chart.find('.//c:numRef/c:numCache/c:pt/c:v', S.NS).text = 'NaN'
        self.write()
        with self.assertRaisesRegex(ValueError, 'not finite'):
            S.sync(self.source, self.output)

    def test_quoted_sheet_names_and_ranges(self):
        self.assertEqual(S.cells("'Owner''s Data'!$A$2:$A$3"), ("Owner's Data", ['A2', 'A3']))
        self.assertEqual(S.cells('Sheet1!A1:C1'), ('Sheet1', ['A1', 'B1', 'C1']))


if __name__ == '__main__':
    unittest.main(verbosity=2)
