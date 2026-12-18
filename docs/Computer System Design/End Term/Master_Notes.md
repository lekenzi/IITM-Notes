---
title: Master Notes
---
# Computer System Design: Master Notes

> Course BSCS3031 (Ayon Chakraborty), 12 weeks. Exam: **10 Jan 2027**.
> Full notes (29 pages, 104 practice problems): [End Term Notes](End_Term_Notes.pdf) · Practice: [Practice Trainer](Practice_Trainer.md) · [Revision Sheet](Revision_Sheet.md)

## 0. The insight that matters

The 16 uploaded papers are only **9 distinct exams** (Dec 2023 AN/FN, Apr 2024 AN/FN, Dec 2024, Aug 2025, Dec 2025, Sep 2026 S1/S2). Every one is **50 marks = 5 × 1-mark True/False + 15 × 3-mark questions**. Typed answers carry 36–42 marks, and one wrong bit costs all 3.

Seven types appear in **all nine** papers: MOV machine code, bus control word, instruction length, control-word field size, two's-complement subtraction, D flip-flop circuits, J-K flip-flop circuits.

The risk is Dec 2025: five of its 3-mark questions were new types (number base, missing gates GT1/GT2, truth table, D latch, timing diagram). The latch, timing-diagram and 4-NAND questions came from Quiz 2 material.

## 1. Answer-key errors in the PYQ files (don't learn these)

| Paper · Q | Site key | **Correct** | Why |
|---|---|---|---|
| Dec 23 AN Q12 | 1100 | **1101** | mod-14 down from 0, 29 pulses: 0 wraps to 13 |
| Dec 23 FN Q12 | 1110 | **1101** | mod-15 down from 0, 32 pulses: 0 → 14 → 13 |
| Dec 23 AN Q14 | 0x2F79 | **0x2F73** | MOV bits filled wrongly |
| Dec 23 FN Q14 | 0x2D48 | **0x2F7D** | same question keyed right in Apr 24 FN |
| Apr 24 AN Q20 | 0x2FBE | **0x2F7D** | source and destination swapped |
| Dec 24 Q17 | 0x2E39 | **0x2C73** | MOV bits filled wrongly |
| Aug 25 Q20 | 0x2D4D | **0x2D2D** | MOV bits filled wrongly |
| Apr 24 FN Q4 | TRUE | **FALSE** | 64 states need 6 flip-flops |
| Aug 25 Q9 | 5 | **0.5** | the circuit reduces to f = y |
| Dec 25 Q7 | B | **E (None)** | no listed gate pair works on all 16 rows |

Disputed: Dec 23 FN Q8 (3×8 decoder delay: 3 with 2-input gates, key 2), Dec 25 Q4 (inverse of a MUX is a DEMUX, key TRUE), Dec 25 Q13 (bar over the whole xyz), Sep 26 S1 Q11 (10 maxterms, key 8). Dec 23 FN Q20 has two right options (C and D).

Convention: "8-bit addressability, address space size of 20 bits" is keyed **20 × 8 = 160**, every time. Inverters count as gates. All keys recomputed by [`CSD_solvers.py`](CSD_solvers.py).

## 2. The exam templates: recipe + trap

| Template | Recipe | Trap |
|---|---|---|
| Flip-flops for N states (1) | ⌈log₂ N⌉ | 64 → 6, 65 → 7 |
| Moore's law (1) | N₀ × 2^(years/2) | the *number* doubles, not the size |
| Complements (1) | one's = flip; two's = flip + 1 | 0111 for 1001 is two's, not one's |
| Two's-complement A − B (3) | 8 bits of 256 − \|x\| if negative | sign-magnitude is forbidden; keep leading zeros |
| Minterms / maxterms (3) | count rows with 1 / with 0 | they add to 2ⁿ; count rows, don't minimise |
| Min NAND/NOR gates (3) | XOR 4 NAND/5 NOR; XNOR 5 NAND/4 NOR; K-map first for Σ | inverters count |
| Min MUXes (3) | 2:1 → XOR/XNOR = 2; any f(X,Y,Z) = one 4:1 if complements given | ∏ lists zeros |
| D flip-flop Logic block (3) | Logic = Qₙ₊₁ column | "None of these" was right 5 times running |
| D flip-flop circuit states (3) | write D equations, step from OLD values | count the start state |
| Mod-N counter (3) | (start ± pulses) mod N | down from 0 goes to N − 1 |
| Johnson counter (3) | 2n states; min FFs ⌈log₂ 2n⌉ | ring counter is n |
| J-K circuits (3) | Q and Q′ into XOR/OR/NAND = 1, XNOR/AND/NOR = 0 | don't write the initial state |
| MOV machine code (3) | d = destination; 5 bits each, fill MSB first | site keys wrong in 5 of 9 papers |
| Instruction bits (3) | ⌈log₂ ops⌉ + k·log₂ regs (k = 3 or 2) | "register of the first operand" → k = 2 |
| Bus control word (3) | MR 80 MW 40 Xin 20 Xout 10 Yin 08 Yout 04 Zin 02 Zout 01 | source = Output, destination = Input |
| Memory size (3) | locations × width (÷ 8 for bytes) | use the key's N × 8 convention |
| Gate delay (3) | 2×1 MUX = 3; 3×8 decoder = 3 with 2-input gates | the key used 2 |
| Priority encoder (3) | index of the highest 1 | 0111 → 10 |

## 3. Never asked

Week 6 (7-segment display), adders and PLA (W5), ALU flags (W11), and Week 12 apart from the bus. Covered in Part B of the PDF and the trainer's insurance generators.
