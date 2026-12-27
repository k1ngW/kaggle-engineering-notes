import base64
import hashlib
import importlib.util
import json
import lzma
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "knowledge" / "tools" / "unpack_notebook.py"
spec = importlib.util.spec_from_file_location("unpack_notebook", TOOL)
unpack_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(unpack_mod)


class TestUnpack(unittest.TestCase):
    def test_unpack_writefile_and_compressed(self):
        src = "# header\nX = 1\n"
        blob = base64.b85encode(lzma.compress(src.encode("utf-8"))).decode()
        sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
        compressed_cell = (
            'import base64 as _b, hashlib as _h, lzma as _z\n'
            f'_src = _z.decompress(_b.b85decode("{blob}")).decode()\n'
            f'assert _h.sha256(_src.encode()).hexdigest() == "{sha}"\n'
            '_body = _src.split("\\n", 1)[1]\n'
            'open("mod.py", "w", encoding="utf-8").write(_body)\n'
        )
        notebook = {
            "cells": [
                {"cell_type": "code", "source": ['%%writefile hello.py\n', 'print("hi")\n']},
                {"cell_type": "code", "source": compressed_cell},
            ]
        }
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            nb = td / "nb.ipynb"
            nb.write_text(json.dumps(notebook), encoding="utf-8")
            out = td / "out"
            unpack_mod.unpack(nb, out)
            self.assertEqual((out / "hello.py").read_text(encoding="utf-8"), 'print("hi")\n')
            self.assertEqual((out / "mod.py").read_text(encoding="utf-8"), "X = 1\n")
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(len(manifest), 2)
            self.assertTrue(manifest[1]["sha_ok"])


if __name__ == "__main__":
    unittest.main()
