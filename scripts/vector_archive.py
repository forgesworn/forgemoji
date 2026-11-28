"""Build or verify the gallery download using the packaged SVGs and manifest."""

import argparse
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / 'review/vectors/forgemoji-svg.zip'


def distribution_vectors(assets):
    vectors = {}
    for asset in assets:
        name = asset['file']
        expected = PurePosixPath('svg', asset['slug'] + '.svg')
        if expected.parts != ('svg', expected.name) or name != str(expected) or name in vectors:
            raise ValueError(f'Invalid or repeated SVG entry: {name}')
        data = (ROOT / name).read_bytes()
        if len(data) != asset['bytes'] or hashlib.sha256(data).hexdigest() != asset['sha256']:
            raise ValueError(f'{name} does not match manifest.json')
        vectors[name] = data
    return vectors


def verify_archive(archive, vectors):
    with zipfile.ZipFile(archive) as bundle:
        names = bundle.namelist()
        if len(names) != len(vectors) or set(names) != vectors.keys():
            raise ValueError('The ZIP must contain exactly the manifest SVGs')
        for name, data in vectors.items():
            if bundle.read(name) != data:
                raise ValueError(f'{name} in the ZIP does not match the distribution')


def build_archive(assets):
    vectors = distribution_vectors(assets)
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ARCHIVE.parent) as directory:
        candidate = Path(directory) / ARCHIVE.name
        with zipfile.ZipFile(candidate, 'w') as bundle:
            for name, data in sorted(vectors.items()):
                entry = zipfile.ZipInfo(name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                bundle.writestr(entry, data, zipfile.ZIP_DEFLATED, compresslevel=9)
        verify_archive(candidate, vectors)
        candidate.replace(ARCHIVE)
    return {
        'file': str(ARCHIVE.relative_to(ROOT)),
        'bytes': ARCHIVE.stat().st_size,
        'entries': len(vectors),
        'sha256': hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify the existing ZIP')
    args = parser.parse_args()
    assets = json.loads((ROOT / 'manifest.json').read_text())['vectorArtwork']
    try:
        if args.check:
            verify_archive(ARCHIVE, distribution_vectors(assets))
            print(f'Verified {len(assets)} SVGs in {ARCHIVE.relative_to(ROOT)}.')
        else:
            print(json.dumps(build_archive(assets)))
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
