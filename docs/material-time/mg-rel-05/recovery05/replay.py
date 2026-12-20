"""Reproduce the two matched deletion data files and failure list off-ledger."""
from pathlib import Path
import tempfile
import hashlib
from unittest.mock import patch
import matched


if __name__ == '__main__':
    source = matched.HERE
    with tempfile.TemporaryDirectory() as output:
        with patch.object(matched,'HERE',Path(output)):
            matched.main()
        for name in ('observations.json','failures.json','snapshots.npz'):
            raw = (Path(output)/name).read_bytes()
            if raw != (source/name).read_bytes():
                raise RuntimeError(f'{name} differs')
            print(hashlib.sha256(raw).hexdigest(), name)
