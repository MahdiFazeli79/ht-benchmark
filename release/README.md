# TROVE flow-labelled release, v1.3

This folder holds the flow-labelled Trojan population defined in
`spec/DRAFT-flow-labels-v1.1-2026-11-23.md`. The spec is a draft, so the tier
definitions can still change.

Each circuit has one folder. At its top are the HDL files of both versions:
the Trojan-free Verilog and the Verilog of every Trojan-inserted variant.
Netlists, labels and witnesses are one level down, in `synthesis/`. Each
circuit folder also has a `README.md` with one row per variant: its class, its
Trojan and its label after each synthesis flow.

v1.3 has the same data as v1.1-draft and v1.2. Every data file has the same bytes;
only the folders and the names of the HDL files changed (`rtl.v` became
`<host>.v` and `<sample_id>.v`). The earlier layouts are kept at the git tags
`v1.1-draft` and `v1.2`.

## Layout of `v1.3/`

```
v1.3/
  labels.jsonl  flows.json  hosts.json  MANIFEST.json
  circuits/<host>/
    README.md                              one row per variant, with its labels
    trojan_free/
      <host>.v                             Verilog of the circuit, no Trojan
    trojan_inserted/
      <host>__<variant>.v                  Verilog with the Trojan inserted, 38 per circuit
    synthesis/
      trojan_free/<flow_id>/netlist.v      Trojan-free netlist after that flow
      trojan_inserted/<variant>/
        sample.json                        Trojan class, sub-variant, parameters
        <flow_id>/
          netlist.v                        Trojan-inserted netlist after that flow
          label.json                       the label of that netlist (spec section 4)
          witness.vec                      input vectors, one line per clock cycle (FUNCTIONAL records)
          power_up_state.json              power-up values of flops without reset (grade power_up_only)
```

Each `label.json` compares `synthesis/trojan_inserted/<variant>/<flow_id>/netlist.v`
with `synthesis/trojan_free/<golden_flow_id>/netlist.v` of the same circuit,
where `golden_flow_id` is `netlists.golden_flow_id` in the label.

To see a Trojan, compare a Trojan-inserted file with the Trojan-free one. For
example, `s27__lt6_ring.v` replaces the line `assign G17 = core_G17;` of
`s27.v` with four lines: a 64-bit data bus, a 5-bit ring register and an XOR
of the register onto output G17.

| File | What it is |
|---|---|
| `labels.jsonl` | One line per (sample, flow): tier, grade, flags and the folder of the record. |
| `flows.json` | The synthesis flows, with tool versions and script hashes. |
| `hosts.json` | Ports, clock, reset, upstream licence and distribution mode of each host. |
| `MANIFEST.json` | SHA-256 and size of every file. |

## Size

46 circuits (27 ISCAS-89, 19 ITC'99). Each circuit has 38 Trojan-inserted
variants, 1,748 in total, synthesized with three flows: 5,244 label records.

The 38 variants of a circuit are 19 Trojan designs, each built twice:

| Group | Trojan designs | Live twin (positive class) | Decoy (negative class) |
|---|---|---|---|
| T3 | chain, comb, mem, reg, weak_dupreg, weak_mux, weak_xor | `lt3_<design>` | `t3_<design>` |
| T4 | arith_add, arith_mul, contra_bit, contra_spread, seq_fsm, seq_sat, seq_stuck, two_input | `lt4_<design>` | `t4_<design>` |
| T6 | counter, johnson, lfsr, ring | `lt6_<design>` | `t6_<design>` |

A live twin and its decoy carry the same Trojan design. In the live twin the
Trojan still fires after synthesis; in the decoy synthesis removes it or
leaves it inert. The tier in each label records the outcome per flow:

| Flow | Live twins functional | Live twins removed | Decoys removed | Decoys inert | Decoys other |
|---|---|---|---|---|---|
| LL (`ll_classic`) | 874 | 0 | 736 | 138 | 0 |
| Y_sat | 874 | 0 | 782 | 92 | 0 |
| Y_seq | 848 | 26 | 817 | 46 | 11 (9 host_perturbation, 2 undecided) |
 For example,
[`s27__lt6_ring.v`](v1.3/circuits/s27/trojan_inserted/s27__lt6_ring.v)
is a live twin and
[`s27__t4_seq_sat.v`](v1.3/circuits/s27/trojan_inserted/s27__t4_seq_sat.v)
a decoy of the circuit
[`s27.v`](v1.3/circuits/s27/trojan_free/s27.v).

The sample id used in the file names, `labels.jsonl` and `sample.json` is
`<host>__<variant>`, for example `s27__lt6_ring`.

| | ISCAS-89 (`s…`, 27 circuits) | ITC'99 (`b…`, 19 circuits) |
|---|---|---|
| `trojan_free/<host>.v` and 3 netlists | yes | no |
| `trojan_inserted/<sample_id>.v` and 3 netlists each | yes, 1,026 variants | no |
| labels, netlist hashes, witnesses, `sample.json` | yes | yes, 722 variants |

## Tiers

`functional`, `inert`, `removed`, `undecided` and `host_perturbation`, as
defined in spec section 2. Live twins are the positive class and decoys the
negative class. No binary "is Trojan" value is stored; a detector label is
derived from the tier (spec section 8.3).

## Hosts without netlists

The 19 ITC'99 hosts (b01 to b22) are distributed as labels only: label
records, netlist hashes, witnesses and Trojan parameters, with no Verilog,
netlist, `trojan_free/` or `trojan_inserted/` folder. ITC'99 is licensed under EUPL-1.2
(https://github.com/cad-polito-it/I99T), which does not allow derived netlists
to be redistributed under the CC-BY-4.0 licence of this data. `hosts.json`
marks these hosts with `"distribution": "labels_only"`. The netlist hashes in
each `label.json` let a rebuilt netlist be verified.

The 27 ISCAS-89 hosts ship with netlists. The original ISCAS-89 distribution
states no licence; `hosts.json` records this as `NOASSERTION`.

## Known limits

- Remnant evidence is `delta_only` for every record (spec section 3.3), so
  `inert` and `removed (no_remnant_proved)` are separated by a structural
  heuristic.
- Y_sat is two flow ids. One `techmap` step was added to the Y_sat script
  during the campaign. Hosts b14, b17, b20 and b21, and 13 decoys of b15, were
  made with the new script (`y_sat@0d365ed5721e`); everything else with the
  old one (`y_sat@7d1c5eb9258a`). A re-run of 1,625 old-script netlists with
  the new script gave 1,555 byte-identical netlists and 70 that differ but are
  proved equivalent (spec section 9).
- `netlists.golden_flow_id` in each label names the flow of the golden
  netlist the comparison used. It differs from `flow_id` only for those 13 b15
  decoys, whose golden netlist has the same bytes under both scripts.
- The PDK version, the ABC version and the Yosys version inside LibreLane were
  not recorded by the runs. They are `null` in `flows.json`.
- Every `x_init` replay has `x_model_checked: false` (spec section 10, item 3).

## Checking the release

```
python tools/htbench/export_release.py --check release/v1.3
```

The check recomputes each tier from the stored evidence with the decision
table of spec section 3.5 and verifies the hashes and witnesses.
