"""Rewrite a by_circuit release (v1.2) into the hdl_first layout (v1.3).

In hdl_first the HDL of both versions of a circuit is at the top of the circuit folder, and the synthesis
results (netlists, labels, witnesses) are one level down:

  circuits/<host>/
    README.md                                   variant table (generated)
    trojan_free/<host>.v                        host Verilog, no Trojan
    trojan_inserted/<host>__<variant>.v         host Verilog with the Trojan inserted, 38 per circuit
    synthesis/
      trojan_free/<flow_id>/netlist.v
      trojan_inserted/<variant>/sample.json
      trojan_inserted/<variant>/<flow_id>/label.json, netlist.v, witness.vec, power_up_state.json

Every data file is copied byte for byte (rtl.v files are only renamed), so the hashes inside the label records
stay valid. labels.jsonl (path column), MANIFEST.json and the per-circuit README.md files are written new.

  python tools/htbench/hdl_first_release.py release/v1.2 release/v1.3 --date YYYY-MM-DD
  python tools/htbench/export_release.py --check release/v1.3
"""
import argparse
import collections
import hashlib
import json
import shutil
import sys
from pathlib import Path

RELEASE_VERSION = "1.3"
LAYOUT = "hdl_first"
FLOW_NAMES = {"ll_classic": "LL", "y_sat": "Y_sat", "y_seq": "Y_seq"}
# from live_twins/trojan_gen.py; the decoy form of each group is the one synthesis can remove
GROUP_TEXT = {"T3": "trigger and payload logic (register, combinational, memory, chain, weak_mux, weak_xor, "
                    "weak_dupreg); in the decoy the payload cannot change the output",
              "T4": "trigger condition (contradiction, arithmetic, sequential); in the decoy it can never be true",
              "T6": "sequence generator (counter, Johnson, LFSR, ring); in the decoy it drives no output"}


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)


def tier_text(r):
    t = r["tier"]
    extra = r["functional_grade"] or r["removed_reason"]
    return f"{t} ({extra})" if extra else t


def circuit_readme(host, info, rows, samples, has_hdl):
    fam = {"ISCAS89": "ISCAS-89", "ITC99": "ITC'99"}.get(info["family"], info["family"])
    flows = sorted({r["flow_id"] for r in rows}, key=lambda f: list(FLOW_NAMES).index(f.split("@")[0]))
    by = collections.defaultdict(dict)
    for r in rows:
        by[r["sample_id"]][r["flow_id"].split("@")[0]] = r
    out = [f"# {host} ({fam})", ""]
    if has_hdl:
        out += [f"- Trojan-free Verilog: [`trojan_free/{host}.v`](trojan_free/{host}.v)",
                f"- Trojan-inserted Verilog: `trojan_inserted/`, {len(samples)} files, listed below",
                "- Netlists after synthesis, labels and witnesses: `synthesis/`", ""]
    else:
        lic = info["upstream"]
        out += [f"This circuit is distributed as labels only. ITC'99 is licensed under {lic['license']} "
                f"({lic['license_url']}), which does not allow its derived designs to be redistributed under "
                "the CC BY 4.0 licence of this data, so there is no `trojan_free/` or `trojan_inserted/` "
                "folder here. `synthesis/` holds the label records, the netlist hashes and the witnesses; "
                "`sample.json` in each variant folder gives the Trojan parameters.", ""]
    out += [f"{len(samples)} Trojan-inserted variants: {sum(1 for s in samples if samples[s]['population'] == 'live_twin')} "
            f"live twins (`lt…`, positive class) and {sum(1 for s in samples if samples[s]['population'] == 'decoy')} "
            "decoys (`t…`, negative class). The tier columns give the label after each synthesis flow.", ""]
    head = "| Variant | Class | Trojan | " + " | ".join(FLOW_NAMES[f.split("@")[0]] for f in flows) + " |"
    out += [head, "|" + "---|" * (3 + len(flows))]
    for sid in sorted(samples, key=lambda s: (samples[s]["population"] != "live_twin", samples[s]["trojan_class"],
                                               samples[s]["sub_variant"])):
        s = samples[sid]
        name = f"[`{sid}.v`](trojan_inserted/{sid}.v)" if has_hdl else f"`{sid}`"
        cls = "live twin" if s["population"] == "live_twin" else "decoy"
        trojan = f"{s['trojan_class']} {s['sub_variant']}"
        cells = [tier_text(by[sid][f.split('@')[0]]) for f in flows]
        out.append(f"| {name} | {cls} | {trojan} | " + " | ".join(cells) + " |")
    out += ["", "Trojan groups:", ""] + [f"- {k}: {v}." for k, v in GROUP_TEXT.items()] + [""]
    return "\n".join(out)


def convert(src, out, date):
    src, out = Path(src), Path(out)
    if out.exists() and any(out.iterdir()):
        sys.exit(f"{out} exists and is not empty")
    man = json.loads((src / "MANIFEST.json").read_text())
    if man.get("layout") != "by_circuit":
        sys.exit(f"{src} is not a by_circuit release")
    hosts = json.loads((src / "hosts.json").read_text())
    rows = [json.loads(l) for l in (src / "labels.jsonl").read_text().splitlines() if l.strip()]

    for c in sorted((src / "circuits").iterdir()):
        h = c.name
        dst = out / "circuits" / h
        tf = c / "trojan_free"
        if tf.exists():
            for p in sorted(tf.rglob("*")):
                if p.is_file():
                    rel = p.relative_to(tf)
                    if rel == Path("rtl.v"):
                        copy(p, dst / "trojan_free" / f"{h}.v")
                    else:
                        copy(p, dst / "synthesis" / "trojan_free" / rel)
        samples = {}
        for v in sorted((c / "trojan_inserted").iterdir()):
            sid = f"{h}__{v.name}"
            samples[sid] = json.loads((v / "sample.json").read_text())
            if samples[sid]["sample_id"] != sid:
                sys.exit(f"{v} holds sample.json of {samples[sid]['sample_id']}")
            for p in sorted(v.rglob("*")):
                if p.is_file():
                    rel = p.relative_to(v)
                    if rel == Path("rtl.v"):
                        copy(p, dst / "trojan_inserted" / f"{sid}.v")
                    else:
                        copy(p, dst / "synthesis" / "trojan_inserted" / v.name / rel)
        has_hdl = (dst / "trojan_free" / f"{h}.v").exists()
        (dst / "README.md").write_text(circuit_readme(h, hosts[h], [r for r in rows if r["host_id"] == h],
                                                      samples, has_hdl))

    with open(out / "labels.jsonl", "w") as f:
        for r in rows:
            h, variant = r["sample_id"].split("__", 1)
            r["path"] = f"circuits/{h}/synthesis/trojan_inserted/{variant}/{r['flow_id']}"
            if not (out / r["path"] / "label.json").exists():
                sys.exit(f"no label.json at {r['path']}")
            f.write(json.dumps(r) + "\n")
    for name in ("flows.json", "hosts.json"):
        copy(src / name, out / name)

    files = sorted(p for p in out.rglob("*") if p.is_file())
    new_man = {k: v for k, v in man.items() if k not in ("files", "derived_from")}
    new_man.update({"release_version": RELEASE_VERSION, "layout": LAYOUT, "date": date,
                    "derived_from": {"release_version": man["release_version"], "layout": man["layout"]}})
    new_man["files"] = [{"path": str(p.relative_to(out)), "bytes": p.stat().st_size, "sha256": sha256(p)}
                        for p in files]
    (out / "MANIFEST.json").write_text(json.dumps(new_man, indent=1) + "\n")

    # every source data file must reappear with the same bytes, and nothing else may be added but the READMEs
    skip = ("labels.jsonl",)
    old = collections.Counter(f["sha256"] for f in man["files"] if f["path"] not in skip)
    new = collections.Counter(f["sha256"] for f in new_man["files"]
                              if f["path"] not in skip and not f["path"].endswith("/README.md"))
    if old != new:
        sys.exit(f"data files differ from {src}: {sum((old - new).values())} missing, {sum((new - old).values())} extra")
    n_hdl = sum(1 for p in files if p.suffix == ".v" and "synthesis" not in p.parts)
    print(f"wrote {out}: {len(files)} files, {len(rows)} label records, {n_hdl} HDL files, "
          f"{len(list((out / 'circuits').iterdir()))} circuits")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", help="a by_circuit release, e.g. release/v1.2")
    ap.add_argument("out", help="the new hdl_first release, e.g. release/v1.3")
    ap.add_argument("--date", required=True, help="release date, YYYY-MM-DD")
    a = ap.parse_args()
    return convert(a.src, a.out, a.date)


if __name__ == "__main__":
    sys.exit(main())
