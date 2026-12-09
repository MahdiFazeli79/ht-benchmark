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

## How the benchmark follows from the paper

TROVE is built on the findings of the paper *What Synthesis Leaves of a
Hardware Trojan* (M. Fazeli, under review). The paper measured seeded Trojans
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
