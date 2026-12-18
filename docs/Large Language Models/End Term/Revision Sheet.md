---
tags: [iitm, endterm, revision]
subject: "LLM"
---
# LLM — Revision Sheet

> Add 5–10 lines after every study session. This is the only thing you revise in wedding week (3–8 Jan).

## Formulas / key facts
**Numericals (about 40% of the paper; the SA ones are the cheapest marks)**
- **Params:** MHA $4d^2$ (+$4d$ bias), heads don't matter · FFN $2d\,d_{ff}$ (+$d_{ff}+d$) · LN/BN $2d$ · $W_{Q,K,V}$ sets $=L\cdot h\cdot3$ · sinusoidal/RoPE/ALiBi add **0**.
- **Shapes:** encoder output $B\cdot T\cdot d$ · scores $B\cdot h\cdot T^2$ · $QK^T$ is $T\times T$ · valid $(d_k,d_q)$ iff equal.
- **KV cache:** $2\cdot L\cdot n_{kv}\cdot d_{head}\cdot\text{bytes}$ per token, × $n$ × $B$. **MB $=2^{20}$.** GQA → use the **K/V heads**.
- **LayerNorm:** row-wise, population σ. With 2 features → $\pm\gamma+\beta$.
- **Viterbi:** best[i] = max over j of best[j] + logP(piece). Maximise the sum; don't guess by piece count.
- **WordPiece:** init = chars + `</w>`; score $f(ab)/(f(a)f(b))$; ties → vocab order; only word frequencies given → "insufficient info".
- **BPE:** lower-case, then apply merges in learned order, then count.
- **Sampling:** temperature never changes the rank (so it never changes top-k or greedy). Top-p: sort → cumsum → stop at the first ≥ p (that token is in) → renormalise by the kept mass. "Min P to allow X" = cumsum **through** X.
- **Masks:** causal $T(T+1)/2$ · prefix $+p(p-1)/2$ · links BERT $LT^2$, GPT $LT(T+1)/2$ · output ≤ ctx − input.
- **Sparse:** full $O(T^2d)$ · local $O(cTd)$, mults $Tcd$ · strided exact count $Tc-2\sum_{k\le\lfloor c/2\rfloor}k$ (T=16,c=5 → 74) · block n fixed $O(T^2d/n)$, size B fixed $O(TBd)$ · diag + 1 random $=2T/B$ · hybrid $w+r+g$ · linear $O(Td^2)$ · 2×T → attention ×4, FFN ×2.
- **Block perm:** row block r → key block π(r); nnz $T^2/n$; sparsity $1-1/n$; $n!$ perms.
- **RPE:** pairs at offset k: $T-k$ · vectors $2T-1$ (clip $2k+1$) · clip-changed $(T-k)(T-k-1)$ · logit = base + b(d); check $d=i-j$ vs $j-i$ · $P_K$ is $T\times T\times d$.
- **RoPE:** $(x\cos-y\sin,\ x\sin+y\cos)$, counter-clockwise, radians · $\theta_i=10000^{-2(i-1)/d}$ ($d=4$: 1, 0.01) · score $=q^\top R_{n-m}k$ · Q,K only, after projection.
- **ALiBi:** $qk-m|i-j|$, slopes $2^{-8k/h}$ fixed, **0 params**, applied after $QK^T$, best extrapolation.
- **Tokens/scaling:** steps × batch × seq (B = $10^9$) · Kaplan $[(N_c/N)^{\alpha_N/\alpha_D}+D_c/D]^{\alpha_D}$ · Chinchilla $D\approx20N$, $C\approx6ND$.

**Concept one-liners**
- Encoder: no causal mask. Decoder mask = auto-regressive property. Cross-attention: Q from the decoder, K/V from the encoder. Teacher forcing = faster, but causes exposure bias at inference.
- BERT: WordPiece (not BPE), 512, contiguous text, [CLS]/[SEP], segment embeddings for NSP, NotNext = random sentence, MLM 15% (80/10/10). Multi-label → sigmoid per label; entity extraction → NER; feature-based = frozen.
- GPT-2 zero-shot = prompts, no weight updates. GPT-3: decoder-only, learned APE, composite data. Deterministic: greedy, beam. Random: sampling with >1 candidate.
- T5: prefix-LM target = suffix; MASS = whole text; span corruption = sentinels + spans, ending with the final sentinel; labels as strings (no head, no vocab change); gradual unfreezing top → bottom; multi-task alone is NOT uniform. BART = corrupt → reconstruct (OCR correction).
- C4 removes non-English, code, lorem ipsum, javascript/boilerplate, duplicates. Duplicates are harmful.
- Flash = exact, IO-aware (HBM↔SRAM): tiling + recomputation + fusion (no low-rank). One local layer = limited receptive field. BigBird = global + random + local.
- KV cache = less compute, more memory, inference only, useless for BERT. MQA = 1 K/V head; GQA = G K/V heads; Paged = fixes fragmentation.
- APE fails beyond the trained length (100 → 1000 = 900 vectors). RoPE/ALiBi: 0 new params. Sinusoidal: unique, deterministic, constant norm, dot product oscillates (NOT monotone). Explicit PE = inductive bias even with a causal mask.

## Traps I fell for
- (Pre-filled from the past-paper analysis. Add your own below.)
- Site keys that are WRONG: Apr25 Q15 (164 → **154**), Apr24 AN Q7 (ends "[end]" → **"…waiting be"**), Sep26 S1 Q20 (−22…−19 → **−28.18**), May26 Q18 (ABD → **ACD**), Dec25(21) Q22 (ABC → **AB**, disputed).
- Apr24 "representation" keys use $z=AV$ (no $W_O$); Aug25 says "after $W_O$" → apply it. Read the wording.
- Use the scaling ($\sqrt{d_k}$) only if the question states it. Use a printed A matrix as given.
- Causal argmax: mask first (Apr24: unmasked max 3.92 is at index 4; the answer is 3).

## Error log
| Paper · Q | My answer | Correct | Why wrong |
|---|---|---|---|
