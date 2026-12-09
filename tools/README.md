# tools: the htbench package

Python code for the benchmark. Researchers who only use the data need just the
release checker:

```bash
python tools/htbench/export_release.py --check .
```

| Path | Content |
|---|---|
| `htbench/export_release.py` | writes a release from the campaign outputs and checks one (`--check`) |
| `htbench/circuit_sizes.py` | counts ports, flip-flops and cells of each Trojan-free netlist; writes the size table in `README.md` |
| `htbench/reorganize_release.py`, `hdl_first_release.py`, `add_itc99_hdl.py`, `repo_root_release.py` | the steps from v1.1-draft to v1.4; each copies files byte for byte and verifies the hashes |
| `htbench/validate.py`, `resolve.py`, `extract.py`, `roundtrip.py`, `hw2vec_compat.py` | sample-schema validator, label resolver, reference extractor and round-trip gate of the v1.0 sample contract |
| `htbench/insertion.py`, `gauntlet.py`, `pilot.py`, `cost_guard.py` | the earlier LLM insertion pipeline (its runs are in `archive/runs/`) |
| `tests/` | pytest suite and fixtures |
| `hooks/pre-commit` | secret scan on staged files |

The schemas these tools enforce are in `docs/spec/`.

### The four inversions (store intrinsic truth, derive the rest)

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

### Handles are AST-derived

A handle comes from the Verilog **AST** (Pyverilog scoped signal names),
upstream of any tool preprocessing — e.g. `top.uart_rx.cnt`, or
`expr:and(top.a,top.b)@top.s:` for an unnamed expression node. It is **not** the
HW2VEC DFG node name: HW2VEC flattens and strips underscores, which is lossy
(`trojan_cnt` and `trojancnt` collapse) and tool-coupled. HW2VEC is a downstream
consumer mapped onto handles, with a collision detector (rule **R9**) that
rejects any sample whose handles would alias under that transform.

### Install

```bash
pip install -e tools/                 # core: jsonschema
pip install -e 'tools/[extract]'      # + Pyverilog, for the reference extractor / round-trip gate
pip install -e 'tools/[hw2vec]'       # + torch, torch_geometric, for to_hw2vec
```

The reference extractor also needs the Graphviz system library
(`brew install graphviz` / `apt-get install graphviz graphviz-dev`) for
`pygraphviz`.

### Use

```bash
# elaborate a parameterized / SystemVerilog core into flat Verilog-2005
# (sv2v -> yosys -chparam), preserving intrinsic signal names
htbench elaborate core.sv pkg.sv --top my_core --chparam CFG=33 -o elaborated.v

# gate a Phase-1 circuit-list manifest BEFORE any download (license + metrics)
htbench check-list archive/notes/phase1_candidates.yaml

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
`archive/notes/phase1_elaborate_stage.md`.

`validate` enforces the JSON Schemas plus cross-field rules **R1–R9** (taxonomy
feasibility, verification gates, manifest-matches-files diff, class consistency,
negative-class realism, AST-handle injectivity), handle uniqueness, and
forbidden-key patterns. `roundtrip` re-extracts the DFG, re-resolves the same
labels, and asserts the labeled `core` set is unchanged; `--perturb` shuffles
extraction order to prove handles are traversal-order-independent.

### Develop

```bash
python -m pytest tools/tests/ -v           # full suite
python tools/tests/build_fixtures.py     # regenerate fixtures from source
```

#### Secret guard (enable before any work that touches API keys)

A fail-closed scanner rejects known key prefixes and high-entropy secret
assignments. It runs in CI and ships as a pre-commit hook:

```bash
git config core.hooksPath tools/hooks # enable the pre-commit secret scan
htbench-scan-secrets .               # scan the tree manually
```

Mark legitimate fixtures with a trailing `# pragma: allowlist secret`.

### Status

v1 operates in `--rtl-only` mode. Netlist extraction and netlist round-trip are
deferred to the Phase-0.3 labeling-method spike (`hierarchy_path` vs
`structural_fingerprint`); the netlist schema, validator support, and converter
are already in place.

The flow-labelled release (`circuits/`, `labels/`) is separate from this v1 pipeline:
it follows the v1.1 draft spec and is checked by `export_release.py --check`,
not by `htbench validate`.

