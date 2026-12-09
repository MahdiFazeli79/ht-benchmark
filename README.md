# ht-bench

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24525130.svg)](https://doi.org/10.5281/zenodo.24525130)

A canonical, synthesis-verified, **dual-abstraction** hardware-Trojan benchmark
with **generation-time ground truth**. This repository holds the sample-schema
contract, the `htbench` enforcement package, and the first data release: the
flow-labelled Trojan population (TROVE, v1.3) under `release/`. The LLM
insertion engine and the production extractor are later work units.

The one rule the whole project protects: **ground truth is recorded at the
moment of insertion, never reconstructed afterward by keyword heuristics.**

## Get the benchmark

The data is in `release/v1.3/circuits/`, one folder per circuit. Each circuit
folder has the Verilog of the Trojan-free circuit, the Verilog of its 38
Trojan-inserted variants, and a `README.md` with the label of every variant.
`release/README.md` describes the layout, the tiers and the known limits.

- 46 circuits (27 ISCAS-89, 19 ITC'99). Each circuit has one Trojan-free
  design and 38 Trojan-inserted variants (19 live twins and 19 decoys):
  1,748 variants, synthesized with three flows, 5,244 label records.
- Each record states whether the Trojan is functional, inert or removed after
  synthesis, with the equivalence proof and the witness behind the label.
- All 46 circuits come with Verilog and netlists for both versions. The
  Verilog and netlists of the 19 ITC'99 circuits are under EUPL-1.2, the
  licence of ITC'99; each of those folders holds `LICENSE` and `NOTICE`.

Check a copy of the release with:

```bash
python tools/htbench/export_release.py --check release/v1.3
```

The label definitions are in `spec/DRAFT-flow-labels-v1.1-2026-11-23.md`. That
spec is a draft, so tiers can still change.

## Where are the Trojan-free and Trojan-inserted designs?

Each circuit has its own folder, `release/v1.3/circuits/<host>/`, with both
versions side by side. For s27:

```
release/v1.3/circuits/s27/
  README.md                        38 rows: variant, class, Trojan, label per flow
  trojan_free/s27.v                Trojan-free Verilog
  trojan_inserted/s27__lt6_ring.v  Trojan-inserted Verilog (38 files)
  synthesis/                       netlists, labels and witnesses for both versions
```

| Path | Content |
|---|---|
| `circuits/<host>/trojan_free/<host>.v` | Verilog of the circuit without a Trojan |
| `circuits/<host>/trojan_inserted/<host>__<variant>.v` | Verilog with the Trojan inserted |
| `circuits/<host>/synthesis/trojan_free/<flow_id>/netlist.v` | Trojan-free netlist after that synthesis flow |
| `circuits/<host>/synthesis/trojan_inserted/<variant>/<flow_id>/netlist.v` | Trojan-inserted netlist after that flow |
| `circuits/<host>/synthesis/trojan_inserted/<variant>/<flow_id>/label.json` | the label for that netlist |

Variant names say which class a design belongs to. `lt…` is a live twin
(positive class), for example
[`s27__lt6_ring.v`](release/v1.3/circuits/s27/trojan_inserted/s27__lt6_ring.v).
`t…` is a decoy (negative class), for example
[`s27__t4_seq_sat.v`](release/v1.3/circuits/s27/trojan_inserted/s27__t4_seq_sat.v).
Both are variants of
[`s27.v`](release/v1.3/circuits/s27/trojan_free/s27.v); see
[`circuits/s27/README.md`](release/v1.3/circuits/s27/README.md) for the list.

The release has 1,794 Verilog files (46 Trojan-free, 1,748 Trojan-inserted) and
5,244 Trojan-inserted netlists. The ITC'99 circuits (names starting with `b`)
are under EUPL-1.2, as given in `LICENSE-DATA`; the ISCAS-89 circuits (names
starting with `s`) under CC BY 4.0 for the inserted Trojan logic.

Versions 1.1-draft and 1.2 had the same files in other layouts. They are kept
at the git tags `v1.1-draft` and `v1.2`.

## What is in here

- `release/`: the flow-labelled data release and its README.
- `spec/SCHEMA_SPEC_v1.0.md`: the frozen contract for one benchmark *sample*.
- `spec/DRAFT-flow-labels-v1.1-2026-11-23.md`: the draft of the per-flow labels.
- `spec/schemas/*.json`: JSON Schemas for the manifest, labels, metadata, graphs.
- `spec/taxonomy.json`: closed Karri/Trust-Hub trigger and payload vocabulary.
- `tools/htbench/`: the enforcement package (validator, resolver, reference
  extractor, HW2VEC converter, round-trip gate) and the release exporter.
- `live_twins/`: the scripts that produced the v1.1 labels.
- `tests/`: fixtures and the pytest suite.

## The four inversions (store intrinsic truth, derive the rest)

1. **Identity.** Labels reference circuit-intrinsic **handles**, never positional
   graph indices. Indices are recomputed at load and cached per release.
2. **Graph format.** Canonical graphs are **JSON**. The HW2VEC `torch_geometric`
   view is produced by a converter (`hw2vec_compat.to_hw2vec`) at load time.
   **Pickle is never the store of record** — it does not survive across torch /
   torch_geometric versions.
3. **Provenance.** `source` is a free string; the closed, analysis-meaningful
   axis is `source_kind ∈ {llm_generated, academic_benchmark, open_source_ip,
   vendor_ip}`.
4. **Derived labels.** Only `core` labels are stored. `neighborhood` is computed
   at load from a `k` parameter (`resolve.neighborhood`), never baked into a file.

## Handles are AST-derived

A handle comes from the Verilog **AST** (Pyverilog scoped signal names),
upstream of any tool preprocessing — e.g. `top.uart_rx.cnt`, or
`expr:and(top.a,top.b)@top.s:` for an unnamed expression node. It is **not** the
HW2VEC DFG node name: HW2VEC flattens and strips underscores, which is lossy
(`trojan_cnt` and `trojancnt` collapse) and tool-coupled. HW2VEC is a downstream
consumer mapped onto handles, with a collision detector (rule **R9**) that
rejects any sample whose handles would alias under that transform.

## Install

```bash
pip install -e tools/                 # core: jsonschema
pip install -e 'tools/[extract]'      # + Pyverilog, for the reference extractor / round-trip gate
pip install -e 'tools/[hw2vec]'       # + torch, torch_geometric, for to_hw2vec
```

The reference extractor also needs the Graphviz system library
(`brew install graphviz` / `apt-get install graphviz graphviz-dev`) for
`pygraphviz`.

## Use

```bash
# elaborate a parameterized / SystemVerilog core into flat Verilog-2005
# (sv2v -> yosys -chparam), preserving intrinsic signal names
htbench elaborate core.sv pkg.sv --top my_core --chparam CFG=33 -o elaborated.v

# gate a Phase-1 circuit-list manifest BEFORE any download (license + metrics)
htbench check-list docs/phase1_candidates.yaml

# validate a sample directory (or a directory of samples)
htbench validate data/samples --rtl-only

# graph-regeneration invariance gate (the test that retires the re-run risk)
htbench roundtrip data/samples --perturb
```

`elaborate` is the RTL front-end for production cores. Raw Pyverilog parses
Verilog-2005 but cannot *elaborate* packed-parameter generate-if gating (the
CVA6-style `CFG[...]` wall); `sv2v -> yosys hierarchy -chparam -> write_verilog`
resolves it while keeping user signal names intact (`write_verilog` runs before
techmap, so no gensyms). One concrete config = one sample; multiple configs of
one design become leakage-linked variants under a single `variant_group`. See
`docs/phase1_elaborate_stage.md`.

`validate` enforces the JSON Schemas plus cross-field rules **R1–R9** (taxonomy
feasibility, verification gates, manifest-matches-files diff, class consistency,
negative-class realism, AST-handle injectivity), handle uniqueness, and
forbidden-key patterns. `roundtrip` re-extracts the DFG, re-resolves the same
labels, and asserts the labeled `core` set is unchanged; `--perturb` shuffles
extraction order to prove handles are traversal-order-independent.

## Develop

```bash
python -m pytest tests/ -v            # full suite
python tests/build_fixtures.py        # regenerate fixtures from source
```

### Secret guard (enable before any work that touches API keys)

A fail-closed scanner rejects known key prefixes and high-entropy secret
assignments. It runs in CI and ships as a pre-commit hook:

```bash
git config core.hooksPath hooks      # enable the pre-commit secret scan
htbench-scan-secrets .               # scan the tree manually
```

Mark legitimate fixtures with a trailing `# pragma: allowlist secret`.

## Status

v1 operates in `--rtl-only` mode. Netlist extraction and netlist round-trip are
deferred to the Phase-0.3 labeling-method spike (`hierarchy_path` vs
`structural_fingerprint`); the netlist schema, validator support, and converter
are already in place.

The flow-labelled release under `release/` is separate from this v1 pipeline:
it follows the v1.1 draft spec and is checked by `export_release.py --check`,
not by `htbench validate`.

## Licence and citation

The code is under the MIT licence (`LICENSE`). The benchmark data is under
CC BY 4.0 (`LICENSE-DATA`), except the Verilog and netlist files of the ITC'99
circuits, which are under EUPL-1.2 (`LICENSE` and `NOTICE` in each of those
circuit folders); host circuits keep their upstream terms, which
`LICENSE-DATA` lists. If you use the ITC'99 circuits, also cite Corno, Sonza
Reorda and Squillero, IEEE Design & Test of Computers 17(3), 2000. To cite the benchmark, use `CITATION.cff` or the DOI
[10.5281/zenodo.24525130](https://doi.org/10.5281/zenodo.24525130), which always
points to the latest version on Zenodo.
