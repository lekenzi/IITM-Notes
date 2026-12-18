---
title: Revision Sheet
---
# Computer Networks: Revision Sheet

> Add 5–10 lines after every study session. This is the only thing you revise in wedding week (3–8 Jan).
> Full notes: [Master Notes](Master_Notes.md) · Practice: [Practice Trainer](Practice_Trainer.md)

## Formulas / key facts
- Prop = d/v (×1000 → ms) · RTT = 2 × one-way · Tt = L/R (bits ÷ Mbps = μs)
- Queue pkts = (avg − min delay) ÷ (L/R)
- Circuit reservation = (n+1)·prop + n·proc
- Checksum: add 16-bit words, wrap carry (+1), flip each digit (F − d)
- Extra TCP conns = 65536 − 1024 − 1 = **64511** (total = 64512)
- Stop-and-wait rate = R · Tt/(Tt + 2Tp)
- SR bits: a = Tp/Tt → W = ⌈1+2a⌉ → ⌈log₂(2W)⌉ (GBN: ⌈log₂(W+1)⌉)
- Min cwnd = R·RTT/8 bytes · Throughput = cwnd·8/RTT (1 KB = 1000 B)
- BBR BtlBw = delivery rate (ignore RTT) · gain cycle max = rate × gain
- Reno: C × factor + k × inc · Subnets = 2^(q−p) · Hosts = 2^(32−q) − 2
- NAT IPs = ⌈devices / per-router⌉ · TCP hdr = nibble × 4 (0x50 = 20, 0x80 = 32)
- Dijkstra MCQ: "fewest vertices" is the FALSE statement
- Socket MCQs: handshake OK + never loads → missing \r\n\r\n · request printed + waiting → no send() · segfault at buf[n] → recv returned −1

## Traps I fell for
- Exponent in the speed (10⁶ vs 10⁸ vs 10⁹)
- Distractors: max delay (queue), RTTmin (BBR BtlBw), connection limit (NAT), customer IP (subnets)
- Units asked: ms / bytes / Mbps, 2 decimals
- PYQ checksum keys are WRONG: AAAA,1111,2222,FFEE,0011 → **0x2222**; with FFED → **0x2223**

## Error log
| Paper · Q | My answer | Correct | Why wrong |
|---|---|---|---|
