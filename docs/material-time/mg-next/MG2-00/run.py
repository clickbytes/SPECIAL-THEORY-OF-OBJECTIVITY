"""Verify the frozen baseline manifest and protocol checkpoint."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


if __name__ == '__main__':
    baseline = json.loads((HERE / 'results.json').read_text())
    for source in baseline['sources']:
        assert sha(ROOT / source['path']) == source['expected'], source['path']
    for protocol, digest in baseline['protocols'].items():
        assert sha(HERE.parent / protocol) == digest, protocol
    print(f"Verified {len(baseline['sources'])} artifacts and {len(baseline['protocols'])} protocols.")
