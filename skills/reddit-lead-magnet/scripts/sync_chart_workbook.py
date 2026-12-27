#!/usr/bin/env python3
"""Synchronize existing embedded chart cells from chart caches, without layout edits."""
from __future__ import annotations
import argparse
from decimal import Decimal, InvalidOperation
import io
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import stat
from urllib.parse import urlsplit
import zipfile
from xml.etree import ElementTree as ET

C = 'http://schemas.openxmlformats.org/drawingml/2006/chart'
X = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
NS = {'c': C, 'x': X}
REFERENCE = re.compile(r"(?:'(?P<quoted>(?:[^']|'')+)'|(?P<plain>[A-Za-z_][A-Za-z0-9_ .-]*))!(?P<first>\$?[A-Z]{1,3}\$?[1-9][0-9]*)(?::(?P<last>\$?[A-Z]{1,3}\$?[1-9][0-9]*))?\Z")


def package(data: bytes) -> tuple[list[zipfile.ZipInfo], dict[str, bytes]]:
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        infos = archive.infolist()
        names = [entry.filename for entry in infos]
        if len(names) != len(set(names)):
            raise ValueError('Duplicate ZIP entry')
        if sum(entry.file_size for entry in infos) > 200_000_000:
            raise ValueError('Package exceeds supported uncompressed size')
        for entry in infos:
            path = PurePosixPath(entry.filename)
            if path.is_absolute() or '..' in path.parts or '\\' in entry.filename:
                raise ValueError('Unsafe ZIP entry path')
            if stat.S_ISLNK(entry.external_attr >> 16) or entry.file_size > 50_000_000:
                raise ValueError('Unsupported ZIP entry')
        return infos, {name: archive.read(name) for name in names}


def packed(infos: list[zipfile.ZipInfo], contents: dict[str, bytes]) -> bytes:
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, 'w') as archive:
        for entry in infos:
            archive.writestr(entry, contents[entry.filename])
    return stream.getvalue()


def target(part: str, value: str, contents: dict[str, bytes]) -> str:
    if not value or '\\' in value or urlsplit(value).scheme or '?' in value or '#' in value:
        raise ValueError('Unsupported relationship target')
    name = posixpath.normpath(value.lstrip('/') if value.startswith('/') else posixpath.join(posixpath.dirname(part), value))
    if name.startswith('../') or name not in contents:
        raise ValueError('Relationship target escapes package or is missing')
    return name


def relationships(part: str, contents: dict[str, bytes]) -> dict[str, ET.Element]:
    relpath = posixpath.join(posixpath.dirname(part), '_rels', posixpath.basename(part) + '.rels')
    if relpath not in contents:
        raise ValueError('Missing relationships for ' + part)
    relations = {}
    for relationship in ET.fromstring(contents[relpath]):
        if relationship.get('TargetMode', '').lower() == 'external':
            raise ValueError('External chart/workbook relationship is unsupported')
        identifier = relationship.get('Id')
        if not identifier or identifier in relations:
            raise ValueError('Invalid relationship identifier')
        relations[identifier] = relationship
    return relations


def cells(formula: str) -> tuple[str, list[str]]:
    match = REFERENCE.fullmatch(formula)
    if not match:
        raise ValueError('Unsupported chart reference: ' + formula)
    sheet = (match.group('quoted') or match.group('plain')).replace("''", "'")
    if any(character in sheet for character in '[]:/\\?*'):
        raise ValueError('External or unsupported sheet reference')
    first, last = match.group('first').replace('$', ''), (match.group('last') or match.group('first')).replace('$', '')
    def coordinate(value):
        column, row = re.fullmatch(r'([A-Z]+)([0-9]+)', value).groups()
        number = 0
        for letter in column:
            number = number * 26 + ord(letter) - 64
        return column, number, int(row)
    col1, n1, r1 = coordinate(first)
    col2, n2, r2 = coordinate(last)
    if n1 > 16384 or n2 > 16384 or max(r1, r2) > 1048576 or n2 < n1 or r2 < r1 or (n1 != n2 and r1 != r2):
        raise ValueError('Unsupported chart range')
    if max(n2 - n1, r2 - r1) > 100_000:
        raise ValueError('Chart range is too large')
    if n1 == n2:
        return sheet, [col1 + str(row) for row in range(r1, r2 + 1)]
    def letters(number):
        text = ''
        while number:
            number, remainder = divmod(number - 1, 26)
            text = chr(65 + remainder) + text
        return text
    return sheet, [letters(number) + str(r1) for number in range(n1, n2 + 1)]


def sync(source: Path, destination: Path) -> dict:
    if source.resolve() == destination.resolve() or destination.exists():
        raise ValueError('Output must be a new path; source is never overwritten')
    infos, contents = package(source.read_bytes())
    workbooks = {}
    updates = {}
    chart_count = 0
    for chart_name, data in list(contents.items()):
        if not chart_name.endswith('.xml'):
            continue
        root = ET.fromstring(data)
        if root.tag != '{' + C + '}chartSpace':
            continue
        external = root.find('c:externalData', NS)
        if external is None:
            raise ValueError('Chart has no embedded workbook relationship')
        relation = relationships(chart_name, contents).get(external.get('{' + R + '}id'))
        if relation is None or not relation.get('Type', '').endswith('/package'):
            raise ValueError('Chart workbook relationship is missing or unsupported')
        workbook_name = target(chart_name, relation.get('Target', ''), contents)
        if not workbook_name.endswith('.xlsx'):
            raise ValueError('Only embedded XLSX workbooks are supported')
        if workbook_name not in workbooks:
            wi, wc = package(contents[workbook_name])
            # Embedded workbooks must not require external data or links.
            for name, payload in wc.items():
                if name.endswith('.rels'):
                    for rel in ET.fromstring(payload):
                        if rel.get('TargetMode', '').lower() == 'external':
                            raise ValueError('External workbook relationship is unsupported')
            workbook = ET.fromstring(wc['xl/workbook.xml'])
            wr = relationships('xl/workbook.xml', wc)
            sheets = {}
            for sheet in workbook.findall('x:sheets/x:sheet', NS):
                rel = wr.get(sheet.get('{' + R + '}id'))
                if rel is None or not rel.get('Type', '').endswith('/worksheet'):
                    raise ValueError('Unsupported worksheet relationship')
                name = target('xl/workbook.xml', rel.get('Target', ''), wc)
                sheets[sheet.get('name')] = (name, ET.fromstring(wc[name]))
            workbooks[workbook_name] = (wi, wc, sheets)
        wi, wc, sheets = workbooks[workbook_name]
        if root.findall('.//c:multiLvlStrRef', NS):
            raise ValueError('Multilevel chart references are unsupported')
        refs = root.findall('.//c:strRef', NS) + root.findall('.//c:numRef', NS)
        if not refs:
            raise ValueError('Chart has no supported cached references')
        for reference in refs:
            formula = reference.find('c:f', NS)
            if formula is None or not formula.text:
                raise ValueError('Chart reference is missing its formula')
            sheet_name, addresses = cells(formula.text)
            if sheet_name not in sheets:
                raise ValueError('Referenced sheet is missing')
            numeric = reference.tag == '{' + C + '}numRef'
            cache = reference.find('c:numCache' if numeric else 'c:strCache', NS)
            if cache is None:
                raise ValueError('Chart reference is missing its cache')
            count = cache.find('c:ptCount', NS)
            points = cache.findall('c:pt', NS)
            if count is None or int(count.get('val', '-1')) != len(addresses) or len(points) != len(addresses):
                raise ValueError('Chart cache count does not match its range')
            values = {}
            for point in points:
                index = int(point.get('idx', '-1'))
                value = point.find('c:v', NS)
                if index in values or value is None:
                    raise ValueError('Invalid chart cache point')
                values[index] = value.text or ''
            if set(values) != set(range(len(addresses))):
                raise ValueError('Chart cache indices are not contiguous')
            sheet_part, sheet = sheets[sheet_name]
            existing = {cell.get('r'): cell for cell in sheet.findall('.//x:sheetData/x:row/x:c', NS)}
            for index, address in enumerate(addresses):
                if address not in existing:
                    raise ValueError('Referenced existing cell is missing: ' + address)
                cell = existing[address]
                if cell.find('x:f', NS) is not None:
                    raise ValueError('Refusing to overwrite formula cell: ' + address)
                value = values[index]
                if numeric:
                    try:
                        if not Decimal(value).is_finite():
                            raise ValueError('Chart numeric cache is not finite')
                    except InvalidOperation as exc:
                        raise ValueError('Chart numeric cache is invalid') from exc
                key = (workbook_name, sheet_part, address)
                proposed = (numeric, value)
                if key in updates and updates[key] != proposed:
                    raise ValueError('Chart references disagree on the same backing cell')
                updates[key] = proposed
                for child in list(cell):
                    if child.tag in {'{' + X + '}v', '{' + X + '}is'}:
                        cell.remove(child)
                if numeric:
                    cell.set('t', 'n')
                    ET.SubElement(cell, '{' + X + '}v').text = value
                else:
                    cell.set('t', 'inlineStr')
                    text = ET.SubElement(ET.SubElement(cell, '{' + X + '}is'), '{' + X + '}t')
                    text.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                    text.text = value
        chart_count += 1
    if not chart_count:
        raise ValueError('No embedded charts found')
    for name, (wi, wc, sheets) in workbooks.items():
        for sheet_part, sheet in sheets.values():
            wc[sheet_part] = ET.tostring(sheet, encoding='utf-8', xml_declaration=True)
        contents[name] = packed(wi, wc)
    output = packed(infos, contents)
    with destination.open('xb') as handle:
        handle.write(output)
    return {'status': 'pass', 'charts': chart_count, 'workbooks': len(workbooks), 'cells_synchronized': len(updates), 'output': str(destination)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    try:
        result = sync(args.source, args.output)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(json.dumps({'status': 'fail', 'error': str(exc)}))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
