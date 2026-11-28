"""Verify saved extraction text and bytes without executing source code."""
from pathlib import Path
import argparse
import hashlib
import json
import sys


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify(folder, approved_profile):
    checks = 0
    def check(condition, message):
        nonlocal checks
        checks += 1
        if not condition:
            raise ValueError(message)
    folder = folder.resolve()
    expected_names = {'SOURCE_SNAPSHOT.txt', 'EXTRACTION_PROFILE.json', 'EXTRACTION_RECORDS.json', 'SOURCE_MANIFEST.json', 'EXTRACTION_REPORT.md'}
    manifest = (folder / 'MANIFEST.sha256').read_text(encoding='ascii').splitlines()
    seen = set()
    for line in manifest:
        expected, name = line.split('  ', 1)
        check(name in expected_names, 'Unexpected manifest member')
        check(name not in seen, 'Duplicate manifest member')
        seen.add(name)
        check(digest((folder / name).read_bytes()) == expected, 'Manifest byte mismatch: ' + name)
    check(seen == expected_names, 'Manifest does not cover the required files')
    approved = json.loads(approved_profile.read_bytes())
    profile_raw = (folder / 'EXTRACTION_PROFILE.json').read_bytes()
    profile = json.loads(profile_raw)
    check(profile == approved, 'Saved profile differs from approved profile')
    raw = (folder / 'SOURCE_SNAPSHOT.txt').read_bytes()
    record = json.loads((folder / 'EXTRACTION_RECORDS.json').read_bytes())
    source = json.loads((folder / 'SOURCE_MANIFEST.json').read_bytes())
    expected_hash = approved['source_sha256']
    check(digest(raw) == expected_hash, 'Source snapshot hash differs from approved source')
    check(len(raw) == approved['source_bytes'], 'Source size differs from approved source')
    check(record['source_sha256'] == expected_hash, 'Record source hash mismatch')
    check(record['source_lines'] == approved['source_lines'], 'Record line count mismatch')
    check(source['source_sha256'] == expected_hash, 'Source manifest hash mismatch')
    check(source['source_bytes'] == len(raw), 'Source manifest size mismatch')
    check(source['profile_sha256'] == digest(profile_raw), 'Profile byte binding mismatch')
    check(record['encoding'] == 'UTF-8 without BOM' and record['newline'] == 'LF' and record['final_newline'] is True, 'Unexpected text encoding policy')
    text = raw.decode('utf-8')
    check(not text.startswith('\ufeff') and '\r' not in text and text.endswith('\n'), 'Unexpected snapshot encoding or newlines')
    lines = text[:-1].split('\n')
    check(len(lines) == approved['source_lines'], 'Snapshot line count mismatch')
    values = record['lines']
    check(len(values) == len(lines), 'Incomplete line record list')
    for number, (value, actual) in enumerate(zip(values, lines), 1):
        check(value['line_number'] == number, 'Missing, duplicate or unordered line number')
        check(value['text'] == actual, 'Source quotation differs at line ' + str(number))
    rebuilt = ('\n'.join(value['text'] for value in values) + '\n').encode('utf-8')
    check(rebuilt == raw, 'Line records cannot reconstruct exact source bytes')
    check(digest(rebuilt) == expected_hash, 'Reconstructed source hash mismatch')
    check(record['historical_selected_ranges'] == approved['historical_selected_ranges'], 'Historical coverage labels differ')
    old = set()
    for block in approved['historical_selected_ranges']:
        for number in range(block['start_line'], block['end_line'] + 1):
            check(number not in old, 'Overlapping historical ranges')
            old.add(number)
    check(len(old) == 197, 'Historical line count mismatch')
    remainder = [number for number in range(1, len(lines) + 1) if number not in old]
    chunks = record['completion_tranches']
    check([len(v['line_numbers']) for v in chunks] == [236, 235, 235, 235], 'Completion tranche sizes differ')
    check([v['tranche'] for v in chunks] == [1, 2, 3, 4], 'Completion tranche identifiers differ')
    check([number for chunk in chunks for number in chunk['line_numbers']] == remainder, 'Completion coverage missing, duplicated or reordered')
    check(old | set(remainder) == set(range(1, len(lines) + 1)), 'Source line coverage incomplete')
    check(record['source_execution'] == 'none' and source['source_execution'] == 'none', 'Unexpected execution claim')
    return {'status': 'PASS', 'checks': checks, 'source_lines': len(lines), 'source_bytes': len(raw), 'source_sha256': expected_hash, 'reconstructed_byte_identity': True, 'source_execution': 'none'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--profile', type=Path, default=Path(__file__).resolve().parent / 'EXTRACTION_PROFILE.json')
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.folder, args.profile)))
    except OSError:
        print(json.dumps({'status': 'FAIL', 'error': 'Required extraction files could not be read.'}), file=sys.stderr)
        raise SystemExit(1)
    except (ValueError, KeyError, TypeError) as error:
        print(json.dumps({'status': 'FAIL', 'error': str(error)}), file=sys.stderr)
        raise SystemExit(1)


if __name__ == '__main__':
    main()
