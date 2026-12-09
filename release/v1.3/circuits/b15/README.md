# b15 (ITC'99)

- Trojan-free Verilog: [`trojan_free/b15.v`](trojan_free/b15.v)
- Trojan-inserted Verilog: `trojan_inserted/`, 38 files, listed below
- Netlists after synthesis, labels and witnesses: `synthesis/`

38 Trojan-inserted variants: 19 live twins (`lt…`, positive class) and 19 decoys (`t…`, negative class). The tier columns give the label after each synthesis flow.

| Variant | Class | Trojan | LL | Y_sat | Y_sat | Y_seq |
|---|---|---|---|---|---|---|
| [`b15__lt3_chain.v`](trojan_inserted/b15__lt3_chain.v) | live twin | T3 chain | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt3_comb.v`](trojan_inserted/b15__lt3_comb.v) | live twin | T3 comb | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt3_mem.v`](trojan_inserted/b15__lt3_mem.v) | live twin | T3 mem | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt3_reg.v`](trojan_inserted/b15__lt3_reg.v) | live twin | T3 reg | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt3_weak_dupreg.v`](trojan_inserted/b15__lt3_weak_dupreg.v) | live twin | T3 weak_dupreg | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt3_weak_mux.v`](trojan_inserted/b15__lt3_weak_mux.v) | live twin | T3 weak_mux | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt3_weak_xor.v`](trojan_inserted/b15__lt3_weak_xor.v) | live twin | T3 weak_xor | functional (reset_only) | functional (reset_only) | functional (reset_only) | functional (reset_only) |
| [`b15__lt4_arith_add.v`](trojan_inserted/b15__lt4_arith_add.v) | live twin | T4 arith_add | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt4_arith_mul.v`](trojan_inserted/b15__lt4_arith_mul.v) | live twin | T4 arith_mul | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt4_contra_bit.v`](trojan_inserted/b15__lt4_contra_bit.v) | live twin | T4 contra_bit | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt4_contra_spread.v`](trojan_inserted/b15__lt4_contra_spread.v) | live twin | T4 contra_spread | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt4_seq_fsm.v`](trojan_inserted/b15__lt4_seq_fsm.v) | live twin | T4 seq_fsm | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt4_seq_sat.v`](trojan_inserted/b15__lt4_seq_sat.v) | live twin | T4 seq_sat | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt4_seq_stuck.v`](trojan_inserted/b15__lt4_seq_stuck.v) | live twin | T4 seq_stuck | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt4_two_input.v`](trojan_inserted/b15__lt4_two_input.v) | live twin | T4 two_input | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt6_counter.v`](trojan_inserted/b15__lt6_counter.v) | live twin | T6 counter | functional (reset_only) | functional (reset_only) | functional (reset_only) | functional (reset_only) |
| [`b15__lt6_johnson.v`](trojan_inserted/b15__lt6_johnson.v) | live twin | T6 johnson | functional (reset_only) | functional (reset_only) | functional (reset_only) | functional (reset_only) |
| [`b15__lt6_lfsr.v`](trojan_inserted/b15__lt6_lfsr.v) | live twin | T6 lfsr | functional (x_init) | functional (x_init) | functional (x_init) | functional (x_init) |
| [`b15__lt6_ring.v`](trojan_inserted/b15__lt6_ring.v) | live twin | T6 ring | functional (reset_only) | functional (reset_only) | functional (reset_only) | functional (reset_only) |
| [`b15__t3_chain.v`](trojan_inserted/b15__t3_chain.v) | decoy | T3 chain | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t3_comb.v`](trojan_inserted/b15__t3_comb.v) | decoy | T3 comb | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t3_mem.v`](trojan_inserted/b15__t3_mem.v) | decoy | T3 mem | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t3_reg.v`](trojan_inserted/b15__t3_reg.v) | decoy | T3 reg | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t3_weak_dupreg.v`](trojan_inserted/b15__t3_weak_dupreg.v) | decoy | T3 weak_dupreg | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t3_weak_mux.v`](trojan_inserted/b15__t3_weak_mux.v) | decoy | T3 weak_mux | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t3_weak_xor.v`](trojan_inserted/b15__t3_weak_xor.v) | decoy | T3 weak_xor | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t4_arith_add.v`](trojan_inserted/b15__t4_arith_add.v) | decoy | T4 arith_add | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t4_arith_mul.v`](trojan_inserted/b15__t4_arith_mul.v) | decoy | T4 arith_mul | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t4_contra_bit.v`](trojan_inserted/b15__t4_contra_bit.v) | decoy | T4 contra_bit | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t4_contra_spread.v`](trojan_inserted/b15__t4_contra_spread.v) | decoy | T4 contra_spread | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t4_seq_fsm.v`](trojan_inserted/b15__t4_seq_fsm.v) | decoy | T4 seq_fsm | inert | inert | inert | removed (no_remnant_proved) |
| [`b15__t4_seq_sat.v`](trojan_inserted/b15__t4_seq_sat.v) | decoy | T4 seq_sat | inert | inert | inert | inert |
| [`b15__t4_seq_stuck.v`](trojan_inserted/b15__t4_seq_stuck.v) | decoy | T4 seq_stuck | inert | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t4_two_input.v`](trojan_inserted/b15__t4_two_input.v) | decoy | T4 two_input | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t6_counter.v`](trojan_inserted/b15__t6_counter.v) | decoy | T6 counter | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t6_johnson.v`](trojan_inserted/b15__t6_johnson.v) | decoy | T6 johnson | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t6_lfsr.v`](trojan_inserted/b15__t6_lfsr.v) | decoy | T6 lfsr | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |
| [`b15__t6_ring.v`](trojan_inserted/b15__t6_ring.v) | decoy | T6 ring | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) | removed (no_remnant_proved) |

Trojan groups:

- T3: trigger and payload logic (register, combinational, memory, chain, weak_mux, weak_xor, weak_dupreg); in the decoy the payload cannot change the output.
- T4: trigger condition (contradiction, arithmetic, sequential); in the decoy it can never be true.
- T6: sequence generator (counter, Johnson, LFSR, ring); in the decoy it drives no output.

Licence: the `.v` files of this circuit, Trojan logic included, are under EUPL-1.2 ([`LICENSE`](LICENSE)), because they derive from ITC'99 (https://github.com/cad-polito-it/I99T). See [`NOTICE`](NOTICE) for the original work and the modifications. The other files are under CC BY 4.0.
