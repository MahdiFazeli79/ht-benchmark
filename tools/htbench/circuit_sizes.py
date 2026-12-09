"""Size of each circuit: ports, flip-flops and cells of its Trojan-free netlist under each flow.

Counts the sky130_fd_sc_hd cell instances in circuits/<host>/synthesis/trojan_free/<flow_id>/netlist.v. A flip-flop
is a cell of type df* or edf* (dfrtp, dfstp, dfxtp, edfxtp are the ones used). Input and output counts are bits,
from labels/hosts.json, with clock and reset counted as inputs.

  python tools/htbench/circuit_sizes.py .            # print the table
  python tools/htbench/circuit_sizes.py . --readme   # replace the table between the size markers in README.md
"""
import argparse
import json
import re
import sys
from pathlib import Path

FLOWS = ("ll_classic", "y_sat", "y_seq")
CELL = re.compile(r"^\s+sky130_fd_sc_hd__(\w+)\s+\S+\s*\(", re.M)
START, END = "<!-- circuit-sizes:start -->", "<!-- circuit-sizes:end -->"


def sizes(root):
    root = Path(root)
    hosts = json.loads((root / "labels" / "hosts.json").read_text())
    rows = []
    for h, info in hosts.items():
        r = {"host": h, "family": info["family"].replace("ISCAS89", "ISCAS-89").replace("ITC99", "ITC'99"),
             "in": sum(p[2] for p in info["ports"] if p[1] == "input"),
             "out": sum(p[2] for p in info["ports"] if p[1] == "output")}
        for fd in (root / "circuits" / h / "synthesis" / "trojan_free").iterdir():
            fam = fd.name.split("@")[0]
            cells = CELL.findall((fd / "netlist.v").read_text())
            r[fam] = (len(cells), sum(1 for c in cells if c.startswith(("df", "edf"))))
        missing = [f for f in FLOWS if f not in r]
        if missing:
            sys.exit(f"{h}: no Trojan-free netlist for {missing}")
        rows.append(r)
    rows.sort(key=lambda r: (-r["ll_classic"][0], r["host"]))
    return rows


def table(rows):
    out = ["| Circuit | Family | Inputs | Outputs | Flip-flops (LL / Y_sat / Y_seq) | Cells (LL / Y_sat / Y_seq) |",
           "|---|---|--:|--:|--:|--:|"]
    for r in rows:
        ff = " / ".join(f"{r[f][1]:,}" for f in FLOWS)
        cells = " / ".join(f"{r[f][0]:,}" for f in FLOWS)
        out.append(f"| [`{r['host']}`](circuits/{r['host']}/) | {r['family']} | {r['in']} | {r['out']} | {ff} | {cells} |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--readme", action="store_true")
    a = ap.parse_args()
    t = table(sizes(a.root))
    if not a.readme:
        print(t)
        return 0
    p = Path(a.root) / "README.md"
    s = p.read_text()
    if s.count(START) != 1 or s.count(END) != 1:
        sys.exit("README.md needs exactly one pair of circuit-size markers")
    i, j = s.index(START) + len(START), s.index(END)
    p.write_text(s[:i] + "\n" + t + "\n" + s[j:])
    print(f"README.md: table of {t.count(chr(10)) - 1} circuits written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
