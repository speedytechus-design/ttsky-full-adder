<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

A full adder is a combinational circuit that adds three one-bit inputs, A, B and a carry-in Cin, and produces a
sum bit and a carry-out bit:

- Sum = A XOR B XOR Cin
- Cout = A·B + Cin·(A XOR B)

There is no clock or memory: the outputs change as soon as the inputs change. Chaining full adders (Cout of one
stage into Cin of the next) gives a ripple-carry adder for numbers of any width.

## How to test

Apply all eight input combinations on ui[2:0] and check Sum (uo[0]) and Cout (uo[1]) against the truth table.
The cocotb testbench in `test/test.py` does exactly this and checks every row.

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 | 0   | 0   | 0    |
| 0 | 0 | 1   | 1   | 0    |
| 0 | 1 | 0   | 1   | 0    |
| 0 | 1 | 1   | 0   | 1    |
| 1 | 0 | 0   | 1   | 0    |
| 1 | 0 | 1   | 0   | 1    |
| 1 | 1 | 0   | 0   | 1    |
| 1 | 1 | 1   | 1   | 1    |

## External hardware

None. Three switches on ui[0..2] and two LEDs on uo[0..1] are enough to try it on the demo board.
