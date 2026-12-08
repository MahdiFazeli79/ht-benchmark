"""Rewrite a flow-labelled release from the per-sample layout (v1.1-draft) into the per-circuit layout (v1.2).

v1.1-draft                                            v1.2
  golden/<host>/rtl.v                                   circuits/<host>/trojan_free/rtl.v
  golden/<host>/<flow_id>/netlist.v                     circuits/<host>/trojan_free/<flow_id>/netlist.v
  data/samples/<host>__<variant>/sample.json, rtl.v     circuits/<host>/trojan_inserted/<variant>/sample.json, rtl.v
  data/samples/<host>__<variant>/flow_labels/<flow_id>/ circuits/<host>/trojan_inserted/<variant>/<flow_id>/

Every data file is copied byte for byte; label.json, sample.json, witnesses and netlists are not edited, so all
hashes inside the label records stay valid. Only labels.jsonl (the path column) and MANIFEST.json are rewritten.

  python tools/htbench/reorganize_release.py release/v1.1-draft release/v1.2
  python tools/htbench/export_release.py --check release/v1.2
"""
import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

RELEASE_VERSION = "1.2"
LAYOUT = "by_circuit"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


def reorganize(src, out, date):
    src, out = Path(src), Path(out)
    if out.exists() and any(out.iterdir()):
        sys.exit(f"{out} exists and is not empty")
    man = json.loads((src / "MANIFEST.json").read_text())
    if man.get("layout", "by_sample") != "by_sample":
        sys.exit(f"{src} is not a by_sample release")

    # Trojan-free designs
    for g in sorted((src / "golden").iterdir()):
        for p in sorted(g.rglob("*")):
            if p.is_file():
                copy(p, out / "circuits" / g.name / "trojan_free" / p.relative_to(g))

    # Trojan-inserted designs
    for s in sorted((src / "data" / "samples").iterdir()):
        host, variant = s.name.split("__", 1)
        sample = json.loads((s / "sample.json").read_text())
        if sample["host_id"] != host or sample["sample_id"] != s.name:
            sys.exit(f"sample folder {s.name} disagrees with its sample.json")
        dst = out / "circuits" / host / "trojan_inserted" / variant
        for p in sorted(s.rglob("*")):
            if p.is_file():
                rel = p.relative_to(s)
                if rel.parts[0] == "flow_labels":
                    rel = Path(*rel.parts[1:])
                copy(p, dst / rel)

    # index: same rows, new path column
    rows = [json.loads(l) for l in (src / "labels.jsonl").read_text().splitlines() if l.strip()]
    with open(out / "labels.jsonl", "w") as f:
        for r in rows:
            host, variant = r["sample_id"].split("__", 1)
            r["path"] = f"circuits/{host}/trojan_inserted/{variant}/{r['flow_id']}"
            if not (out / r["path"] / "label.json").exists():
                sys.exit(f"no label.json at {r['path']}")
            f.write(json.dumps(r) + "\n")

    for name in ("flows.json", "hosts.json"):
        copy(src / name, out / name)

    files = sorted(p for p in out.rglob("*") if p.is_file())
    new_man = {k: v for k, v in man.items() if k != "files"}
    new_man.update({"release_version": RELEASE_VERSION, "layout": LAYOUT, "date": date,
                    "derived_from": {"release_version": man.get("release_version", man["schema_version"]),
                                     "layout": "by_sample"}})
    new_man["files"] = [{"path": str(p.relative_to(out)), "bytes": p.stat().st_size, "sha256": sha256(p)}
                        for p in files]
    (out / "MANIFEST.json").write_text(json.dumps(new_man, indent=1) + "\n")

    # every file of the source, except the two index files, must reappear with the same bytes
    old = {f["sha256"] for f in man["files"] if not f["path"].endswith(("labels.jsonl",))}
    new = {f["sha256"] for f in new_man["files"]}
    lost = old - new
    if lost:
        sys.exit(f"{len(lost)} source files have no byte-identical copy in {out}")
    n_src = sum(1 for f in man["files"] if f["path"] != "labels.jsonl")
    n_out = sum(1 for f in new_man["files"] if f["path"] != "labels.jsonl")
    if n_src != n_out:
        sys.exit(f"file count changed: {n_src} -> {n_out}")
    print(f"wrote {out}: {len(files)} files, {len(rows)} label records, "
          f"{len({r['sample_id'] for r in rows})} Trojan-inserted designs, "
          f"{len(list((out / 'circuits').iterdir()))} circuits")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", help="a by_sample release, e.g. release/v1.1-draft")
    ap.add_argument("out", help="the new by_circuit release, e.g. release/v1.2")
    ap.add_argument("--date", required=True, help="release date, YYYY-MM-DD")
    a = ap.parse_args()
    return reorganize(a.src, a.out, a.date)


if __name__ == "__main__":
    sys.exit(main())
