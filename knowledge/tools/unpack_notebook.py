#!/usr/bin/env python
"""Unpack a Kaggle notebook into readable Python modules (for code study only).

Handles:
- %%writefile NAME cells
- cells that decode a base85 + lzma compressed module and write it to a file
- remaining plain code cells -> cell_NNN.py

Usage:
  python knowledge/tools/unpack_notebook.py <notebook.ipynb> <out_dir>
"""
import argparse
import base64
import hashlib
import json
import lzma
import re
from pathlib import Path


def get_source(cell):
    s = cell.get("source", "")
    return "".join(s) if isinstance(s, list) else s


def unpack(ipynb, out_dir):
    nb = json.loads(Path(ipynb).read_text(encoding="utf-8"))
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for i, cell in enumerate(nb.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue
        src = get_source(cell)
        if not src.strip():
            continue
        kind = None
        fname = None
        body = None
        sha_expected = None
        sha_actual = None

        m = re.match(r"%%writefile\s+(\S+)\s*\n", src)
        if m:
            kind = "writefile"
            fname = Path(m.group(1)).name
            body = src[m.end():]
        else:
            m2 = re.search(r'_z\.decompress\(_b\.b85decode\("([^"]+)"\)\)\.decode\(\)', src)
            if m2 is None:
                m2 = re.search(r"_z\.decompress\(_b\.b85decode\('([^']+)'\)\)\.decode\(\)", src)
            if m2 is not None:
                decoded = lzma.decompress(base64.b85decode(m2.group(1).encode())).decode("utf-8")
                sha_actual = hashlib.sha256(decoded.encode()).hexdigest()
                ms = re.search(r'hexdigest\(\)\s*==\s*"([0-9a-f]{64})"', src)
                if ms is None:
                    ms = re.search(r"hexdigest\(\)\s*==\s*'([0-9a-f]{64})'", src)
                sha_expected = ms.group(1) if ms else None
                mo = re.search(r'open\("([^"]+)",\s*"w"', src)
                if mo is None:
                    mo = re.search(r"open\('([^']+)',\s*'w'", src)
                fname = Path(mo.group(1)).name if mo else f"cell_{i:03d}.py"
                body = decoded.split("\n", 1)[1] if "\n" in decoded else ""
                kind = "b85+lzma"
            else:
                if len(src.strip()) < 20:
                    continue
                kind = "plain"
                fname = f"cell_{i:03d}.py"
                body = src

        if not body.endswith("\n"):
            body += "\n"
        (out / fname).write_text(body, encoding="utf-8")
        manifest.append({
            "cell": i,
            "kind": kind,
            "file": fname,
            "chars": len(body),
            "sha256_expected": sha_expected,
            "sha256_actual": sha_actual,
            "sha_ok": (sha_expected == sha_actual) if sha_expected else None,
        })

    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    kinds = {}
    for row in manifest:
        kinds[row["kind"]] = kinds.get(row["kind"], 0) + 1
    bad = [row["file"] for row in manifest if row["sha_ok"] is False]
    print(f"unpacked {len(manifest)} files -> {out}")
    print("kinds:", kinds)
    if bad:
        print("SHA MISMATCH:", bad)
        raise SystemExit(1)
    print("sha checks OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ipynb")
    ap.add_argument("out_dir")
    args = ap.parse_args()
    unpack(args.ipynb, args.out_dir)
