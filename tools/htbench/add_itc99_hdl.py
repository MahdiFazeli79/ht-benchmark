"""Add the ITC'99 Verilog and netlists to an hdl_first release (v1.3) under EUPL-1.2.

Up to v1.2 the 19 ITC'99 circuits were distributed as labels only, because ITC'99 (I99T, CAD Group of Politecnico
di Torino) is licensed under EUPL-1.2 and the data of this benchmark under CC BY 4.0. EUPL-1.2 allows derivative
works to be redistributed under EUPL-1.2 itself, so from v1.3 the ITC'99 Verilog and netlists ship under EUPL-1.2,
each circuit folder with the licence text and a notice of the modifications (EUPL-1.2 article 5).

The files come from the archived campaign runs on the lab (live_twins_20261124 and host_population_20261122_153549)
and were checked before the copy: every netlist has the SHA-256 recorded in its label, and every Verilog file is
the one read by its own Y_sat synthesis script. The same path rule reproduces all 4,212 published ISCAS-89 files
byte for byte.

  python tools/htbench/add_itc99_hdl.py FILES_DIR release/v1.3 --eupl LICENSE_TEXT --date YYYY-MM-DD
  python tools/htbench/export_release.py --check release/v1.3

FILES_DIR holds circuits/<host>/... in the hdl_first layout, as packed on the lab.
"""
import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from hdl_first_release import circuit_readme  # noqa: E402

I99T = "https://github.com/cad-polito-it/I99T"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def notice(host, date):
    return f"""Notice for the files of circuit {host} in this folder
{'=' * (34 + len(host))}

Original work: ITC'99 benchmark {host}, from the I99T benchmark set of the CAD
Group of Politecnico di Torino ({I99T}), licensed under the European Union
Public Licence v. 1.2 (EUPL-1.2). I99T distributes {host} as RT-level VHDL and
gate-level netlists.

Benchmark: F. Corno, M. Sonza Reorda and G. Squillero, "RT-level ITC'99
benchmarks and first ATPG results", IEEE Design & Test of Computers, 17(3),
pp. 44-53, 2000, doi:10.1109/54.867894.

Modifications, made by Mahdi Fazeli in November 2026 for the TROVE benchmark
and first distributed here on {date}:

- trojan_free/{host}.v: the circuit written as Verilog by Yosys 0.70
  (module {host}_core) inside a wrapper module {host} with the original
  ports.
- trojan_inserted/{host}__<variant>.v: the same Verilog with a hardware
  Trojan inserted in the wrapper module, 38 variants.
- synthesis/**/netlist.v: gate-level netlists of these files after three
  synthesis flows (see flows.json in the release folder).

Licence: the Verilog and netlist files (*.v) in this folder, including the
inserted Trojan logic, are distributed under EUPL-1.2, whose text is in the
file LICENSE in this folder. The source of the original work is available at
{I99T}.

The other files in this folder (README.md, sample.json, label.json,
witness.vec, power_up_state.json) are benchmark data under CC BY 4.0, as
described in LICENSE-DATA at the top of the repository.
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", help="folder with circuits/<host>/... of the ITC'99 hosts")
    ap.add_argument("release", help="an hdl_first release, e.g. release/v1.3")
    ap.add_argument("--eupl", required=True, help="text of EUPL-1.2 (the LICENSE file of I99T)")
    ap.add_argument("--date", required=True)
    a = ap.parse_args()
    src, rel = Path(a.files), Path(a.release)
    man = json.loads((rel / "MANIFEST.json").read_text())
    if man.get("layout") != "hdl_first":
        sys.exit("not an hdl_first release")
    eupl = Path(a.eupl).read_text()
    if "EUROPEAN UNION PUBLIC LICENCE v. 1.2" not in eupl:
        sys.exit("--eupl is not the EUPL-1.2 text")
    hosts = json.loads((rel / "hosts.json").read_text())
    rows = [json.loads(l) for l in (rel / "labels.jsonl").read_text().splitlines() if l.strip()]
    itc = sorted(h for h in hosts if hosts[h]["family"] == "ITC99")

    n = 0
    for p in sorted((src / "circuits").rglob("*")):
        if not p.is_file():
            continue
        relp = p.relative_to(src)
        h = relp.parts[1]
        if h not in itc or p.suffix != ".v":
            sys.exit(f"unexpected file {relp}")
        dst = rel / relp
        if dst.exists():
            sys.exit(f"{dst} exists already")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, dst)
        n += 1

    for h in itc:
        c = rel / "circuits" / h
        (c / "LICENSE").write_text(eupl)
        (c / "NOTICE").write_text(notice(h, a.date))
        samples = {}
        for sj in sorted((c / "synthesis" / "trojan_inserted").glob("*/sample.json")):
            s = json.loads(sj.read_text())
            samples[s["sample_id"]] = s
        text = circuit_readme(h, hosts[h], [r for r in rows if r["host_id"] == h], samples, True)
        text += (f"\nLicence: the `.v` files of this circuit, Trojan logic included, are under EUPL-1.2 "
                 f"([`LICENSE`](LICENSE)), because they derive from ITC'99 ({I99T}). See [`NOTICE`](NOTICE) "
                 "for the original work and the modifications. The other files are under CC BY 4.0.\n")
        (c / "README.md").write_text(text)
        hosts[h]["distribution"] = "netlists"
        hosts[h]["data_license"] = "EUPL-1.2"
        hosts[h]["upstream"]["note"] = ("Verilog and netlists derived from this host are distributed under EUPL-1.2, "
                                        "with LICENSE and NOTICE in the circuit folder (from v1.3)")
    (rel / "hosts.json").write_text(json.dumps(hosts, indent=1) + "\n")

    files = sorted(p for p in rel.rglob("*") if p.is_file() and p.name != "MANIFEST.json")
    man["labels_only_hosts"] = []
    man["files"] = [{"path": str(p.relative_to(rel)), "bytes": p.stat().st_size, "sha256": sha256(p)} for p in files]
    (rel / "MANIFEST.json").write_text(json.dumps(man, indent=1) + "\n")
    print(f"added {n} ITC'99 Verilog and netlist files to {rel} for {len(itc)} circuits; manifest {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
