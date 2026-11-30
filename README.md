# Evidence: 6-bit Ripple-Carry and Carry-Lookahead Adders

This repository contains reproducibility materials for the study comparing the logic depth of two 6-bit unsigned adders built in CircuitVerse.

## Study setup

- Both operands are 6-bit unsigned values; each output is 7 bits including the final carry.
- Carry-in is fixed at 0 for both circuits.
- Primitive gates are two-input AND, OR, and XOR gates.
- Logic depth is the number of gate levels on the longest input-to-output path. Wires count as zero levels.
- Gates inside the ripple-carry full-adder subcircuits are counted individually, as if flattened.
- The reported result is a structural gate-level count, not a physical timing measurement.

## Reported measurements

| Circuit | Maximum logic depth | Longest path endpoint |
|---|---:|---|
| Ripple-carry adder | 12 gate levels | C6 |
| Carry-lookahead adder | 9 gate levels | C6 |

These are the measurements reported for the specific CircuitVerse implementations shown in the included diagrams.

## Files

- `test_vectors.csv`: six selected operand pairs and their expected 7-bit sums.
- `verify_adder_cases.py`: Python reference calculation for the expected sums; it can be run in OneCompiler or Python 3.
- `images/full_adder_subcircuit.png`: one-bit full-adder implementation used by the ripple-carry circuit.
- `images/ripple_carry_6bit.png`: six-bit ripple-carry implementation.
- `images/carry_lookahead_6bit.png`: six-bit carry-lookahead implementation.

## Reproduction steps

1. Run `verify_adder_cases.py` in OneCompiler with Python selected.
2. Apply each row of `test_vectors.csv` to both CircuitVerse circuits, keeping carry-in at 0.
3. Compare each observed 7-bit output with the expected sum in the CSV.
4. Trace the longest path in each diagram using the gate-level counting rule above.

The six tests include zero, a single-bit sum, alternating patterns, and long carry-chain cases. They are selected checks, not an exhaustive test of all 4,096 operand pairs.

CircuitVerse project URLs: not included in the materials available for this repository. The diagrams are included as visual evidence.