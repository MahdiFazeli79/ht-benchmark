"""Rewrite the manifest after the v1.4 move: the release becomes the repository itself.

v1.3 kept the benchmark in release/v1.3/ (circuits/ plus four index files). v1.4 moves circuits/ to the top of the
repository and the index files (labels.jsonl, hosts.json, flows.json, MANIFEST.json) to labels/. No data file
changes: the paths in labels.jsonl are relative to the repository root and stay as they are. This script lists the
files under circuits/ and labels/ again, checks that every file of the v1.3 manifest is still there with the same
SHA-256 under its new path, and writes labels/MANIFEST.json with release_version 1.4 and layout repo_root.

  python tools/htbench/repo_root_release.py .
  python tools/htbench/export_release.py --check .
"""
import hashlib
import json
import sys
from pathlib import Path

INDEX = {"labels.jsonl", "hosts.json", "flows.json"}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main(root):
    root = Path(root)
    mp = root / "labels" / "MANIFEST.json"
    man = json.loads(mp.read_text())
    if man.get("layout") == "repo_root":
        sys.exit("already a repo_root manifest")
    old = man["files"]
    files = sorted(p for d in ("circuits", "labels") for p in (root / d).rglob("*")
                   if p.is_file() and p.name != "MANIFEST.json")
    new = [{"path": str(p.relative_to(root)), "bytes": p.stat().st_size, "sha256": sha256(p)} for p in files]
    by_path = {f["path"]: f["sha256"] for f in new}
    lost = []
    for f in old:
        path = f"labels/{f['path']}" if f["path"] in INDEX else f["path"]
        if by_path.get(path) != f["sha256"]:
            lost.append(f["path"])
    if lost:
        sys.exit(f"{len(lost)} files of the v1.3 manifest are missing or changed, e.g. {lost[:3]}")
    man.update(release_version="1.4", layout="repo_root",
               derived_from={"release_version": man["release_version"], "layout": man["layout"]}, files=new)
    mp.write_text(json.dumps(man, indent=1) + "\n")
    print(f"all {len(old)} files of the v1.3 manifest found with the same bytes; manifest now lists {len(new)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
