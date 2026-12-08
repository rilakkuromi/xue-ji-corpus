#!/usr/bin/env python3
"""Reassemble verified transfer parts; filenames may have download suffixes."""
import argparse, hashlib, json, pathlib, shutil, sys


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def restore(manifest, input_dir, output_dir):
    assets = manifest['assets']
    wanted = {p['sha256']: p['bytes'] for a in assets for p in a['parts']}
    by_hash = {}
    sizes = set(wanted.values())
    for f in input_dir.rglob('*'):
        if f.is_file() and f.stat().st_size in sizes:
            h = digest(f)
            if h in wanted and f.stat().st_size == wanted[h]:
                by_hash.setdefault(h, f)
    missing = sorted(set(wanted) - set(by_hash))
    if missing:
        raise ValueError('Missing or corrupt parts: ' + ', '.join(missing))
    output_dir.mkdir(parents=True, exist_ok=True)
    result = []
    for asset in assets:
        name = asset['name']
        if pathlib.Path(name).name != name:
            raise ValueError('Unsafe output filename')
        out = output_dir / name
        tmp = output_dir / (name + '.partial')
        if out.exists():
            if out.stat().st_size != asset['bytes'] or digest(out) != asset['sha256']:
                raise ValueError('Existing output mismatch: ' + name)
        else:
            try:
                with tmp.open('wb') as dst:
                    for part in asset['parts']:
                        with by_hash[part['sha256']].open('rb') as src:
                            shutil.copyfileobj(src, dst, 1024 * 1024)
                if tmp.stat().st_size != asset['bytes'] or digest(tmp) != asset['sha256']:
                    raise ValueError('Assembled output mismatch: ' + name)
                tmp.replace(out)
            finally:
                tmp.unlink(missing_ok=True)
        result.append({'name': name, 'bytes': out.stat().st_size, 'sha256': digest(out)})
    return {'status': 'PASS', 'assets': result, 'part_count': len(wanted)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=pathlib.Path, default=pathlib.Path(__file__).with_name('CONTROLLED_ASSET_TRANSFER_20261208.json'))
    parser.add_argument('--input-dir', type=pathlib.Path, required=True)
    parser.add_argument('--output-dir', type=pathlib.Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(restore(json.loads(args.manifest.read_text()), args.input_dir, args.output_dir), indent=2))
    except (OSError, ValueError, KeyError) as exc:
        print('FAIL:', exc, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
