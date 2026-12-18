---
title: Revision Sheet
---
# Computer System Design — Revision Sheet

> Add 5–10 lines after every study session. This is the only thing you revise in wedding week (3–8 Jan).

Paper = 5 × 1 mark (True/False) + 15 × 3 marks = 50. X′ = X with a bar. Full notes: [End Term Notes](End_Term_Notes.pdf) · [Master Notes](Master_Notes.md) · Practice: [Practice Trainer](Practice_Trainer.md)

## Formulas / key facts

**One-markers**
- Flip-flops for N states = ⌈log₂ N⌉ (64 → 6, 65 → 7). Moore: × 2^(years/2); the *number* doubles, not the size.
- One's complement = flip. Two's = flip + 1. Decoder: exactly one output is 1. Synchronous = one common clock.
- J-K: 00 hold · 01 reset · 10 set · 11 toggle. D: Q⁺ = D at the rising edge only.

**Gate and MUX counts (an inverter costs one)**

| | NAND | NOR | 2:1 MUX |
|---|---|---|---|
| XOR (A ≠ B) | **4** | 5 | 2 |
| XNOR (A = B) | 5 | **4** | 2 |
| A > B = AB′ | 3 | 2 | 1 |

- Σ(0,2,8,10) = B′D′ = 1 NOR. Σ(1,3,9,11) = B′D = 2 NOR. 3-literal AND/OR = 2 MUXes. Any f(X,Y,Z) with complements = one 4:1 MUX.
- Delay with 2-input gates: 2×1 MUX = 3, 2×4 decoder = 2, 3×8 decoder = 3.
- Minterms = rows with 1. Maxterms = rows with 0. Sum = 2ⁿ. Exactly 2 of 4: 6 and 10.

**Sequential**
- D "Logic" block = the Qₙ₊₁ column. Any plain 0 or 1 in the table kills all three XOR/XNOR options.
- D circuits: write D₁, D₂, D₃ equations → step from the OLD values → count states including the start.
- Mod-N: (start ± pulses) mod N; down from 0 goes to N − 1. Johnson: 2n states; minimum FFs = ⌈log₂ 2n⌉. Ring: n.
- Q and Q′ into XOR/OR/NAND = 1, into XNOR/AND/NOR = 0. J = X, K = X′ is just D = X.
- D latch: WE high → Q = D now. WE low → Q = D just before WE fell.

**Processor**
- Instruction bits = ⌈log₂ ops⌉ + k·log₂ regs; "third register" k = 3, "register of the first operand" k = 2. Field of b bits = 2ᵇ registers.
- Bus word: MR 80, MW 40, Xin 20, Xout 10, Yin 08, Yout 04, Zin 02, Zout 01. Source Output + destination Input. X→Y = 0x18.
- MOV Rd, Rr: d = destination. 5 bits each, fill the pattern left to right, MSB first. R30→R23 in `0010 11rd drdr rdrd` = 0x2F7D.
- A − B negative: 8 bits of 256 − |x|, must start with 1. Memory = locations × width (÷ 8 for bytes).
- (11)_b = b + 1. Probability = rows with 1 ÷ 2ⁿ. Encoder: index of the highest 1 (0111 → 10).

## Traps I fell for

*(Pre-filled with the traps the papers set. Add your own.)*
- **Site keys are wrong** for MOV in Dec 23 ×2, Apr 24 AN, Dec 24, Aug 25; both Dec 23 down counters (both are 1101); Apr 24 FN Q4 (64 states, 5 FFs is FALSE); Aug 25 Q9 (0.5); Dec 25 Q7 (None).
- "Address space size of 20 bits", 8-bit → the key is 20 × 8 = 160, not 2²⁰ × 8.
- Exactly-two POS: 10 maxterms, but the Sep 26 key says 8 (minimised).
- ∏ lists zeros, Σ lists ones. (xyz)′ is not x′y′z′. A⊙B⊙C = A⊕B⊕C.
- Outputs "for the next n pulses" start after the first pulse. Never include the initial state.
- All leading zeros in binary answers. "None of these" was right in the last 5 find-the-Logic questions.

## Error log
| Paper · Q | My answer | Correct | Why wrong |
|---|---|---|---|
