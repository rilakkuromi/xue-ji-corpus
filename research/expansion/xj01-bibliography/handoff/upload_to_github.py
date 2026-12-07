#!/usr/bin/env python3
"""Upload unchanged XJ-01 archives to an authorized private GitHub release.
Python 3.11+ and authenticated GitHub CLI are needed for network mode.
No credentials are read, printed, stored, or passed to subprocess arguments.
"""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

PROCESS = ('XJ01-transfer-process-records.zip', 10426, '1891854116bd60978a8ac2aaffa7b1c625b591c963d3b8054481bd41e4c5c23d')
MANIFEST = ('TRANSFER_MANIFEST.json', 14998, '57dd1e0ed6dd517681cd3c74277b7a80204d5dfdc892c7fba91971e5ea3ff26d')
TAG = 'xj01-transfer-20261207'
CONTROL = 'rilakkuromi/xue-ji-corpus'
BRANCH = 'research/xj01-bibliography'
RECEIPT_PATH = 'research/expansion/xj01-bibliography/handoff/GITHUB_ASSET_RELEASE_RECEIPT.json'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def check(path, size, sha):
    if path.stat().st_size != size or digest(path) != sha:
        raise RuntimeError(f'Byte verification failed: {path.name}')


def gh(*args, input_text=None):
    return subprocess.run(['gh', *args], input=input_text, check=True, text=True, stdout=subprocess.PIPE).stdout


def api(path):
    return json.loads(gh('api', path))


def register_receipt(raw):
    endpoint = f'repos/{CONTROL}/contents/{RECEIPT_PATH}'
    read_endpoint = endpoint + '?ref=research%2Fxj01-bibliography'
    try:
        existing = api(read_endpoint)
    except subprocess.CalledProcessError:
        existing = None
    if existing is not None:
        if base64.b64decode(existing['content']) != raw:
            raise RuntimeError('Different release receipt already registered; refusing overwrite')
    else:
        body = dict(message='XJ-01: register verified GitHub asset release', branch=BRANCH,
                    content=base64.b64encode(raw).decode('ascii'))
        gh('api', '--method', 'PUT', endpoint, '--input', '-', input_text=json.dumps(body))
    actual = api(read_endpoint)
    if base64.b64decode(actual['content']) != raw:
        raise RuntimeError('Registered receipt differs on GitHub readback')
    print(f'REGISTER PASS {CONTROL}:{BRANCH}:{RECEIPT_PATH}')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--directory', type=Path, required=True)
    p.add_argument('--repo', default='rilakkuromi/xue-ji-corpus-assets')
    p.add_argument('--upload', action='store_true')
    p.add_argument('--create-private', action='store_true', help='Explicit permission to create the specified private repository if absent')
    p.add_argument('--receipt', type=Path, default=Path('GITHUB_ASSET_RELEASE_RECEIPT.json'))
    a = p.parse_args()
    base = a.directory.resolve()
    check(base / MANIFEST[0], MANIFEST[1], MANIFEST[2])
    m = json.loads((base / MANIFEST[0]).read_text(encoding='utf-8'))
    packages = [(x['filename'], x['bytes'], x['sha256']) for x in m['packages']]
    if len(packages) != 6 or sum(x[1] for x in packages) != 1230568431:
        raise RuntimeError('Unexpected package inventory')
    items = packages + [PROCESS, MANIFEST]
    for name, size, sha in items:
        if Path(name).name != name:
            raise RuntimeError('Unsafe asset name')
        check(base / name, size, sha)
        print(f'LOCAL PASS {name}', flush=True)
    if not a.upload:
        print('Local preflight only. No GitHub upload attempted.')
        return
    if a.repo == 'rilakkuromi/xue-ji-corpus':
        raise RuntimeError('Current main repository is public; use an authorized private asset repository.')
    try:
        repo = api(f'repos/{a.repo}')
    except subprocess.CalledProcessError:
        if not a.create_private:
            raise
        gh('repo', 'create', a.repo, '--private', '--add-readme')
        repo = api(f'repos/{a.repo}')
    if not repo.get('private') or repo.get('visibility') != 'private':
        raise RuntimeError('Destination must be private. No upload performed.')
    try:
        release = api(f'repos/{a.repo}/releases/tags/{TAG}')
    except subprocess.CalledProcessError:
        gh('release', 'create', TAG, '--repo', a.repo, '--target', repo['default_branch'], '--title', 'XJ-01 exact archival transfer', '--notes', 'Controlled research assets. Preserve provenance and original hashes. Main registry: rilakkuromi/xue-ji-corpus, XJ-01.')
        release = api(f'repos/{a.repo}/releases/tags/{TAG}')
    present = {x['name']: x for x in release['assets']}
    for name, size, sha in items:
        if name in present:
            if present[name]['size'] != size:
                raise RuntimeError(f'Existing release asset differs in size: {name}; refusing overwrite')
        else:
            gh('release', 'upload', TAG, str(base / name), '--repo', a.repo)
    release = api(f'repos/{a.repo}/releases/tags/{TAG}')
    remote = {x['name']: x for x in release['assets']}
    verified = []
    # Re-download every exact asset; never infer verification from upload success.
    with tempfile.TemporaryDirectory(prefix='xj01-download-') as tmp:
        for name, size, sha in items:
            gh('release', 'download', TAG, '--repo', a.repo, '--pattern', name, '--dir', tmp)
            check(Path(tmp) / name, size, sha)
            verified.append(dict(filename=name, bytes=size, sha256=sha, asset_id=remote[name]['id'], url=remote[name]['browser_download_url']))
            (Path(tmp) / name).unlink()
            print(f'REMOTE PASS {name}', flush=True)
    receipt = dict(schema_version=1, scope='XJ-01', repo=a.repo, tag=TAG, release_url=release['html_url'], release_id=release['id'], visibility='private', assets=verified, sender_readback_verified=True, independent_recipient_access_verified=False, status='uploaded_and_sender_readback_verified')
    raw = (json.dumps(receipt, indent=2) + '\n').encode('utf-8')
    a.receipt.write_bytes(raw)
    print(f'Receipt: {a.receipt}')
    register_receipt(raw)
    print('Independent recipient must separately download and verify using authorized access.')


if __name__ == '__main__':
    main()
