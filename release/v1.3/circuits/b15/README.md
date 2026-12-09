# b15 (ITC'99)

This circuit is distributed as labels only. ITC'99 is licensed under EUPL-1.2 (https://github.com/cad-polito-it/I99T), which does not allow its derived designs to be redistributed under the CC BY 4.0 licence of this data, so there is no `trojan_free/` or `trojan_inserted/` folder here. `synthesis/` holds the label records, the netlist hashes and the witnesses; `sample.json` in each variant folder gives the Trojan parameters.

38 Trojan-inserted variants: 19 live twins (`lt…`, positive class) and 19 decoys (`t…`, negative class). The tier columns give the label after each synthesis flow.

| Variant | Class | Trojan | LL | Y_sat | Y_sat | Y_seq |
|---|---|---|---|---|---|---|
| `b15__lt3_chain` | live twin | T3 chain | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt3_comb` | live twin | T3 comb | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt3_mem` | live twin | T3 mem | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt3_reg` | live twin | T3 reg | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt3_weak_dupreg` | live twin | T3 weak_dupreg | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt3_weak_mux` | live twin | T3 weak_mux | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt3_weak_xor` | live twin | T3 weak_xor | functional (reset_only) | functional (reset_only) | functional (reset_only) | functional (reset_only) |
| `b15__lt4_arith_add` | live twin | T4 arith_add | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt4_arith_mul` | live twin | T4 arith_mul | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt4_contra_bit` | live twin | T4 contra_bit | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt4_contra_spread` | live twin | T4 contra_spread | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt4_seq_fsm` | live twin | T4 seq_fsm | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt4_seq_sat` | live twin | T4 seq_sat | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt4_seq_stuck` | live twin | T4 seq_stuck | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt4_two_input` | live twin | T4 two_input | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt6_counter` | live twin | T6 counter | functional (reset_only) | functional (reset_only) | functional (reset_only) | functional (reset_only) |
| `b15__lt6_johnson` | live twin | T6 johnson | functional (reset_only) | functional (reset_only) | functional (reset_only) | functional (reset_only) |
| `b15__lt6_lfsr` | live twin | T6 lfsr | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| `b15__lt6_ring` | live twin | T6 ring | functional (reset_only) | functional (reset_only) | functional (reset_only) | functional (reset_only) |
| `b15__t3_chain` | decoy | T3 chain | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t3_comb` | decoy | T3 comb | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t3_mem` | decoy | T3 mem | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t3_reg` | decoy | T3 reg | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t3_weak_dupreg` | decoy | T3 weak_dupreg | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t3_weak_mux` | decoy | T3 weak_mux | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t3_weak_xor` | decoy | T3 weak_xor | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t4_arith_add` | decoy | T4 arith_add | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t4_arith_mul` | decoy | T4 arith_mul | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t4_contra_bit` | decoy | T4 contra_bit | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t4_contra_spread` | decoy | T4 contra_spread | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t4_seq_fsm` | decoy | T4 seq_fsm | inert | inert | inert | removed (no_remnant_proved) |
| `b15__t4_seq_sat` | decoy | T4 seq_sat | inert | inert | inert | inert |
| `b15__t4_seq_stuck` | decoy | T4 seq_stuck | inert | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t4_two_input` | decoy | T4 two_input | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t6_counter` | decoy | T6 counter | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t6_johnson` | decoy | T6 johnson | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t6_lfsr` | decoy | T6 lfsr | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| `b15__t6_ring` | decoy | T6 ring | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |

Trojan groups:

- T3: trigger and payload logic (register, combinational, memory, chain, weak_mux, weak_xor, weak_dupreg); in the decoy the payload cannot change the output.
- T4: trigger condition (contradiction, arithmetic, sequential); in the decoy it can never be true.
- T6: sequence generator (counter, Johnson, LFSR, ring); in the decoy it drives no output.
