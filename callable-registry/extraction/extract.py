"""Extract the approved source profile as data. Never import or execute it."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import tempfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=here / 'source' / 'callable-registry.txt')
    parser.add_argument('--profile', type=Path, default=here / 'EXTRACTION_PROFILE.json')
    parser.add_argument('--expected-sha256', help='Must agree with the approved profile and source bytes.')
    parser.add_argument('--output', type=Path, required=True, help='A new output directory; existing paths are refused.')
    args = parser.parse_args()
    target = args.output.resolve()
    if target.exists():
        parser.error('Output already exists. Choose a new directory; nothing was overwritten.')
    if not target.parent.is_dir():
        parser.error('Output parent must already exist.')
    try:
        profile = json.loads(args.profile.read_bytes())
        raw = args.source.read_bytes()
    except (OSError, ValueError) as error:
        parser.error("Input or profile could not be read using the approved format.")
    expected = args.expected_sha256 or profile['source_sha256']
    if expected != profile['source_sha256'] or digest(raw) != expected:
        parser.error('Source SHA-256 does not match the approved profile and expected hash.')
    if len(raw) != profile['source_bytes']:
        parser.error('Source byte count differs from the profile.')
    try:
        text = raw.decode('utf-8')
    except UnicodeDecodeError as error:
        parser.error("Input or profile could not be read using the approved format.")
    # This approved source is UTF-8 without BOM, LF only, with a final LF.
    if text.startswith('\ufeff') or '\r' in text or not text.endswith('\n'):
        parser.error('Source encoding or newline form differs from the approved profile.')
    lines = text[:-1].split('\n')
    if len(lines) != profile['source_lines']:
        parser.error('Source line count differs from the approved profile.')
    historical = set()
    for block in profile['historical_selected_ranges']:
        historical.update(range(block['start_line'], block['end_line'] + 1))
    if len(historical) != 197 or not historical <= set(range(1, len(lines) + 1)):
        parser.error('Invalid historical coverage in profile.')
    new_lines = [i for i in range(1, len(lines) + 1) if i not in historical]
    if len(new_lines) != 941 or sum(profile['completion_tranche_sizes']) != 941:
        parser.error('Invalid completion partition in profile.')
    tranches = []
    offset = 0
    for index, size in enumerate(profile['completion_tranche_sizes'], 1):
        tranches.append({'tranche': index, 'line_numbers': new_lines[offset:offset + size]})
        offset += size
    records = {
        'schema': 'repeatable-callable-extraction/1',
        'analysis_provenance_label': 'heuristically generated from user source',
        'source_sha256': expected,
        'source_bytes': len(raw),
        'source_lines': len(lines),
        'encoding': 'UTF-8 without BOM',
        'newline': 'LF',
        'final_newline': True,
        'lines': [{'line_number': i, 'text': line} for i, line in enumerate(lines, 1)],
        'historical_selected_ranges': profile['historical_selected_ranges'],
        'completion_tranches': tranches,
        'source_execution': 'none',
        'proof_limit': 'Exact text and historical coverage partitions; no executable semantics or runtime proof.'
    }
    profile_raw = args.profile.read_bytes()
    source_manifest = {
        'source_reference': 'SOURCE_SNAPSHOT.txt',
        'source_sha256': expected,
        'source_bytes': len(raw),
        'snapshot': 'SOURCE_SNAPSHOT.txt',
        'profile_sha256': digest(profile_raw),
        'profile': 'EXTRACTION_PROFILE.json',
        'source_execution': 'none'
    }
    staging = Path(tempfile.mkdtemp(prefix='.callable-extraction-', dir=target.parent))
    try:
        (staging / 'SOURCE_SNAPSHOT.txt').write_bytes(raw)
        (staging / 'EXTRACTION_PROFILE.json').write_bytes(profile_raw)
        (staging / 'EXTRACTION_RECORDS.json').write_bytes((json.dumps(records, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
        (staging / 'SOURCE_MANIFEST.json').write_bytes((json.dumps(source_manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
        report = [
            '# Callable source text extraction', '',
            'heuristically generated from user source', '',
            f'{len(lines)} one-based source lines preserved; SHA-256 `{expected}`.', '',
            'Historical partitions are recorded as 197 earlier lines and 941 completion lines in four tranches of 236 / 235 / 235 / 235.', '',
            'These partitions reproduce extraction coverage labels, not function boundaries. Source code was not executed.', '',
            'The byte-identical source is SOURCE_SNAPSHOT.txt. Exact line records are in EXTRACTION_RECORDS.json.', ''
        ]
        (staging / 'EXTRACTION_REPORT.md').write_bytes('\n'.join(report).encode('utf-8'))
        names = sorted(p.name for p in staging.iterdir())
        manifest = ''.join(digest((staging / name).read_bytes()) + '  ' + name + '\n' for name in names)
        (staging / 'MANIFEST.sha256').write_bytes(manifest.encode('ascii'))
        # Publishing the completed directory never replaces an existing target.
        if target.exists():
            parser.error('Output appeared during extraction; refusing to replace it.')
        staging.rename(target)
    finally:
        if staging.exists():
            if staging.resolve().parent != target.parent or not staging.name.startswith('.callable-extraction-'):
                raise RuntimeError('Refusing cleanup outside the verified staging directory.')
            shutil.rmtree(staging)
    print(json.dumps({'status': 'EXTRACTED', 'output': 'requested-output-directory', 'lines': len(lines), 'source_sha256': expected, 'source_execution': 'none'}))


if __name__ == '__main__':
    main()
