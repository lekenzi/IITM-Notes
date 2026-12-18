---
title: End Term Kit
---

# LLM End-Term Kit (Jan 2027)

Built from 10 unique past papers (Apr 2024 – Sep 2026). Every answer key was recomputed in code.

<div class="pdf-actions">
<a class="md-button md-button--primary" href="LLM_End_Term_Trainer.html" target="_blank">Open the trainer</a>
<a class="md-button" href="LLM_EndTerm_Notes.pdf" target="_blank">Notes (PDF)</a>
<a class="md-button" href="LLM_EndTerm_Notes.tex" download>LaTeX source</a>
</div>

## What's here

- **Trainer**: unlimited numericals for 17 past-paper question types plus 10 insurance types. Each question comes with a notes card, working and a trap line. Also a timed mock paper (50 marks, real blueprint), 185 concept MCQs (131 from past papers) and an error log.
- **Notes (LaTeX)**: blueprint table, wrong-key warnings, one section per question type (idea, formula, every past version solved, twists, trap, practice) and answers P1–P76.
- **Revision Sheet**: a one-page summary for wedding week.

## Where the marks are (last 5 papers, 250 marks)

| Block | Marks | Share |
|---|---|---|
| Positional encoding (APE/RPE/RoPE/ALiBi, concept + numerics) | ~70 | 28% |
| Efficient attention + inference (sparse/block, KV cache, MQA/GQA, Flash) | ~64 | 26% |
| Everything else (transformer, GPT/decoding, BERT, tokenizers, T5, data) | ~116 | 46% |

## Wrong / disputed keys in the PYQ files

| Paper · Q | Site key | Correct |
|---|---|---|
| Apr25 Q15 (strided, c=5, T=32) | 164 | **154** |
| Apr24 AN Q7 (greedy) | "…waiting [end]" | **"…waiting be"** (0.23 > 0.22) |
| Sep26 S1 Q20 (RoPE score) | −22 … −19 | **−28.18** |
| May26 Q18 (T5 strategies) | A, B, D | **A, C, D** |
| Dec25 (21) Q22 (causal LM) | A, B, C | **A, B** (disputed) |

## Conventions the keys reveal

- MB = 2²⁰ bytes; billion = 10⁹.
- Top-p: include the token that crosses p. "Min P so X can be picked" = cumsum **through** X.
- Scale by √d_k only when the question says so.
- The Apr24 "representation" keys use z = AV (no W_O).

## Never examined yet (insurance)

Optimizers (W7), PEFT (W8), benchmarks (W9), mixed precision / ZeRO / parallelism (W10), recent advances (W12).
