# TROVE: a hardware-Trojan benchmark labelled after synthesis

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24525130.svg)](https://doi.org/10.5281/zenodo.24525130)

TROVE pairs each of 46 benchmark circuits with 38 versions that carry an
inserted hardware Trojan. Every design is given as Verilog and as a netlist
after three open-source synthesis flows, and every Trojan-inserted netlist has
a label that says what synthesis left of the Trojan: whether it can still
change an output, is present but cannot act, or was removed.

## Where to start

Open [`circuits/`](circuits/). There is one folder per circuit, and each folder
holds both versions side by side:

```
circuits/s27/
  README.md                        table of the 38 variants with their labels
  trojan_free/s27.v                the circuit without a Trojan
  trojan_inserted/s27__lt6_ring.v  the circuit with a Trojan (38 files)
  synthesis/                       netlists, labels and witnesses for both versions
```

[`circuits/s27/README.md`](circuits/s27/README.md) is a good first page. To see
what a Trojan adds, compare [`s27.v`](circuits/s27/trojan_free/s27.v) with
[`s27__lt6_ring.v`](circuits/s27/trojan_inserted/s27__lt6_ring.v): the
Trojan-inserted file replaces the line `assign G17 = core_G17;` with a ring
register whose output is XORed onto G17.

## What the repository holds

| Folder | Content |
|---|---|
| [`circuits/`](circuits/) | the benchmark: 46 circuits, each with its Trojan-free and Trojan-inserted Verilog, netlists and labels |
| [`labels/`](labels/) | the index of all labels (`labels.jsonl`), the circuits (`hosts.json`), the synthesis flows (`flows.json`) and the file manifest |
| [`docs/`](docs/) | how the benchmark is organised and labelled ([`docs/benchmark.md`](docs/benchmark.md)) and the label specification ([`docs/spec/`](docs/spec/)) |
| [`generator/`](generator/) | the scripts that inserted the Trojans, ran the flows and computed the labels |
| [`tools/`](tools/) | the `htbench` Python package: release checker, schemas, validator, tests |
| [`archive/`](archive/) | early test runs and planning notes; not part of the benchmark |

## Contents in numbers

- 46 circuits: 27 from ISCAS-89 (names starting with `s`) and 19 from ITC'99
  (names starting with `b`).
- 38 Trojan-inserted variants per circuit, 1,748 in all:
  - 19 live twins (`lt…`), built so that the Trojan can change an output;
  - 19 decoys (`t…`), Trojans built so that they cannot act from reset.
- Three synthesis flows built on Yosys and ABC, with tool versions and scripts
  in [`labels/flows.json`](labels/flows.json): 5,244 labelled netlists.
- Each label rests on evidence: an input sequence replayed in gate-level
  simulation for a Trojan that acts (`witness.vec`), and byte identity with
  the Trojan-free netlist or an unbounded equivalence proof for one that does
  not.

The labels are defined in
[`docs/spec/DRAFT-flow-labels-v1.1-2026-11-23.md`](docs/spec/DRAFT-flow-labels-v1.1-2026-11-23.md).
The specification is a draft, so tiers can still change.
[`docs/benchmark.md`](docs/benchmark.md) lists the tiers, the counts per flow
and the known limits.

## Circuit sizes

Size of the Trojan-free netlist of each circuit under the three flows, in
cells of the SkyWater sky130 library, largest first. The largest circuit is
b17, with 16,473 cells and 1,336 flip-flops under LL; the smallest is s27.
Y_seq removes registers it proves redundant, so its counts can be much lower,
as for b17. Inputs and outputs are bits, with clock and reset counted as
inputs. The table is written by `python tools/htbench/circuit_sizes.py . --readme`.

<!-- circuit-sizes:start -->
| Circuit | Family | Inputs | Outputs | Flip-flops (LL / Y_sat / Y_seq) | Cells (LL / Y_sat / Y_seq) |
|---|---|--:|--:|--:|--:|
| [`b17`](circuits/b17/) | ITC'99 | 39 | 97 | 1,336 / 1,336 / 585 | 16,473 / 17,029 / 6,813 |
| [`b22`](circuits/b22/) | ITC'99 | 34 | 22 | 703 / 710 / 611 | 10,670 / 10,574 / 10,416 |
| [`b21`](circuits/b21/) | ITC'99 | 34 | 22 | 490 / 495 / 429 | 7,144 / 6,839 / 6,864 |
| [`b20`](circuits/b20/) | ITC'99 | 34 | 22 | 490 / 495 / 429 | 6,863 / 7,015 / 6,804 |
| [`b15`](circuits/b15/) | ITC'99 | 38 | 70 | 424 / 424 / 422 | 5,412 / 5,491 / 5,643 |
| [`b14`](circuits/b14/) | ITC'99 | 34 | 54 | 245 / 248 / 215 | 3,123 / 3,258 / 3,105 |
| [`s13207`](circuits/s13207/) | ISCAS-89 | 33 | 121 | 225 / 212 / 193 | 951 / 883 / 753 |
| [`b12`](circuits/b12/) | ITC'99 | 7 | 6 | 121 / 121 / 121 | 900 / 906 / 901 |
| [`s5378`](circuits/s5378/) | ISCAS-89 | 37 | 49 | 162 / 162 / 148 | 885 / 863 / 743 |
| [`s15850`](circuits/s15850/) | ISCAS-89 | 16 | 87 | 157 / 128 / 128 | 705 / 550 / 497 |
| [`s9234_1`](circuits/s9234_1/) | ISCAS-89 | 38 | 39 | 135 / 130 / 129 | 684 / 636 / 710 |
| [`s1423`](circuits/s1423/) | ISCAS-89 | 19 | 5 | 74 / 74 / 73 | 441 / 448 / 430 |
| [`b05`](circuits/b05/) | ITC'99 | 3 | 36 | 34 / 34 / 34 | 368 / 356 / 335 |
| [`b11`](circuits/b11/) | ITC'99 | 9 | 6 | 31 / 31 / 31 | 365 / 360 / 363 |
| [`b04`](circuits/b04/) | ITC'99 | 13 | 8 | 66 / 66 / 66 | 339 / 324 / 297 |
| [`s1238`](circuits/s1238/) | ISCAS-89 | 16 | 14 | 18 / 18 / 18 | 310 / 333 / 323 |
| [`s1488`](circuits/s1488/) | ISCAS-89 | 10 | 19 | 6 / 6 / 6 | 303 / 323 / 322 |
| [`s1494`](circuits/s1494/) | ISCAS-89 | 10 | 19 | 6 / 6 / 6 | 297 / 317 / 328 |
| [`s1196`](circuits/s1196/) | ISCAS-89 | 16 | 14 | 18 / 18 / 18 | 295 / 303 / 304 |
| [`b07`](circuits/b07/) | ITC'99 | 3 | 8 | 43 / 43 / 38 | 294 / 287 / 244 |
| [`b13`](circuits/b13/) | ITC'99 | 12 | 10 | 65 / 65 / 62 | 252 / 273 / 232 |
| [`s838_1`](circuits/s838_1/) | ISCAS-89 | 36 | 1 | 32 / 32 / 32 | 197 / 200 / 207 |
| [`s820`](circuits/s820/) | ISCAS-89 | 20 | 19 | 5 / 5 / 5 | 157 / 147 / 153 |
| [`b03`](circuits/b03/) | ITC'99 | 6 | 4 | 30 / 30 / 21 | 152 / 150 / 65 |
| [`s832`](circuits/s832/) | ISCAS-89 | 20 | 19 | 5 / 5 / 5 | 151 / 153 / 160 |
| [`b10`](circuits/b10/) | ITC'99 | 13 | 6 | 17 / 17 / 17 | 138 / 123 / 127 |
| [`s641`](circuits/s641/) | ISCAS-89 | 37 | 23 | 17 / 15 / 14 | 138 / 113 / 95 |
| [`s713`](circuits/s713/) | ISCAS-89 | 37 | 23 | 17 / 15 / 14 | 138 / 113 / 94 |
| [`b09`](circuits/b09/) | ITC'99 | 3 | 1 | 28 / 28 / 28 | 132 / 118 / 127 |
| [`s510`](circuits/s510/) | ISCAS-89 | 21 | 7 | 6 / 6 / 6 | 131 / 133 / 134 |
| [`b08`](circuits/b08/) | ITC'99 | 11 | 4 | 21 / 21 / 21 | 113 / 109 / 122 |
| [`s526`](circuits/s526/) | ISCAS-89 | 5 | 6 | 21 / 21 / 21 | 111 / 107 / 91 |
| [`s444`](circuits/s444/) | ISCAS-89 | 5 | 6 | 21 / 21 / 21 | 110 / 109 / 96 |
| [`s400`](circuits/s400/) | ISCAS-89 | 5 | 6 | 21 / 21 / 21 | 109 / 110 / 101 |
| [`s526n`](circuits/s526n/) | ISCAS-89 | 5 | 6 | 21 / 21 / 21 | 108 / 110 / 94 |
| [`s382`](circuits/s382/) | ISCAS-89 | 5 | 6 | 21 / 21 / 21 | 107 / 109 / 105 |
| [`s420_1`](circuits/s420_1/) | ISCAS-89 | 20 | 1 | 16 / 16 / 16 | 92 / 93 / 100 |
| [`s344`](circuits/s344/) | ISCAS-89 | 11 | 11 | 15 / 15 / 15 | 85 / 98 / 90 |
| [`s349`](circuits/s349/) | ISCAS-89 | 11 | 11 | 15 / 15 / 15 | 85 / 97 / 88 |
| [`s386`](circuits/s386/) | ISCAS-89 | 9 | 7 | 6 / 6 / 6 | 80 / 80 / 78 |
| [`s298`](circuits/s298/) | ISCAS-89 | 5 | 6 | 14 / 14 / 14 | 72 / 71 / 65 |
| [`s208_1`](circuits/s208_1/) | ISCAS-89 | 12 | 1 | 8 / 8 / 8 | 45 / 43 / 46 |
| [`b06`](circuits/b06/) | ITC'99 | 4 | 6 | 8 / 8 / 8 | 43 / 42 / 42 |
| [`b01`](circuits/b01/) | ITC'99 | 4 | 2 | 5 / 5 / 5 | 31 / 33 / 34 |
| [`b02`](circuits/b02/) | ITC'99 | 3 | 1 | 4 / 4 / 4 | 19 / 18 / 20 |
| [`s27`](circuits/s27/) | ISCAS-89 | 6 | 1 | 3 / 3 / 3 | 14 / 14 / 14 |
<!-- circuit-sizes:end -->

## How the benchmark follows from the paper

TROVE is built on the findings of the paper *What Synthesis Leaves of a
Hardware Trojan* (M. Fazeli, N. Fülling and A. Patooghy, under review). The
paper measured seeded Trojans
under three synthesis flows: synthesis removed most of them, a removal often
still changed the rest of the netlist, and so the label of a netlist cannot be
taken from its RTL. The paper ends with six guidelines for a Trojan benchmark,
and TROVE follows them:

| Guideline in the paper | In TROVE |
|---|---|
| A label belongs to a netlist and to a named flow | one `label.json` per netlist and flow; flows pinned in `labels/flows.json` |
| Evidence decides the label | a replayed witness for a Trojan that acts; byte identity or an unbounded proof for one that does not; `undecided` when a proof does not finish |
| A positive records the start state it needs | `functional_grade` in each label, and `power_up_state.json` for the 52 netlists whose Trojan acts only from a non-zero power-up state |
| Present but unable to act is a class of its own | the `inert` tier, kept apart from `removed` |
| The Trojan-free reference is built the same way | a Trojan-free netlist per circuit and flow, from the same scripts |
| A detector is scored against the label that matches its question | the population (live twin or decoy) and the tier after synthesis are stored apart |

The decoys are the Trojan sub-variants measured in the paper. The live twins
were added so that every circuit also has Trojans that survive synthesis and
act.

## Check a copy

```bash
python tools/htbench/export_release.py --check .
```

The check reads every label, recomputes its tier, compares every netlist and
witness with the SHA-256 in its label, and compares the files with
[`labels/MANIFEST.json`](labels/MANIFEST.json).

## Versions

| Version | Change |
|---|---|
| 1.4 | folders reorganised: `circuits/` at the top, index files in `labels/`, development history in `archive/`; no data file changed |
| 1.3 | Verilog of both versions in every circuit folder; ITC'99 Verilog and netlists added under EUPL-1.2 |
| 1.2 | one folder per circuit |
| 1.1-draft | first release |

Each version is kept at its git tag (`v1.1-draft`, `v1.2`, `v1.3`, `v1.4`).

## Licence and citation

The code is under the MIT licence ([`LICENSE`](LICENSE)). The benchmark data is
under CC BY 4.0 ([`LICENSE-DATA`](LICENSE-DATA)), except the Verilog and
netlist files of the ITC'99 circuits, which are under EUPL-1.2, the licence of
ITC'99; each of those circuit folders holds the licence text (`LICENSE`) and a
notice of the changes (`NOTICE`). If you use the ITC'99 circuits, also cite
Corno, Sonza Reorda and Squillero, IEEE Design & Test of Computers 17(3), 2000.

To cite TROVE, use [`CITATION.cff`](CITATION.cff) or the DOI
[10.5281/zenodo.24525130](https://doi.org/10.5281/zenodo.24525130), which
points to the latest version on Zenodo.
