"""Recompute the complete experiment in an empty scratch output directory."""
import hashlib
from pathlib import Path
import tempfile
from unittest.mock import patch
import generate


def main():
    original = generate.HERE
    with tempfile.TemporaryDirectory() as output:
        with patch.object(generate,'HERE',Path(output)):
            generate.main()
        for filename in ('failures.json','observations.json','snapshots.npz'):
            data = (Path(output)/filename).read_bytes()
            if data != (original/filename).read_bytes():
                raise RuntimeError(f'replay mismatch: {filename}')
            print(hashlib.sha256(data).hexdigest(), filename)


if __name__ == '__main__':
    main()
