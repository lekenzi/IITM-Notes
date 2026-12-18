---
title: Master Notes
---
# Computer Networks: Master Notes for 100/100

> Course BSCS4024 (Ayon Chakraborty), 12 weeks. Exam: **10 Jan 2027**.
> Practice tool: [Practice Trainer](Practice_Trainer.md).

## 0. The one insight that matters

Both past papers (Dec '25: 42 Q = two sets of 21; May '26: 22 Q) are **the same ~17 question templates with the numbers changed**. Even the Dijkstra MCQ and the "64511 ports" question repeat word for word. So:

1. **~90% of the marks** = 17 numeric/MCQ templates. Get these to automatic: right in under 90 s, every time.
2. **Insurance** = the rest of the syllabus (weeks 1–12 concepts plus the numericals they haven't asked yet), in case they add new templates.
3. **Careless errors** are the real threat to 100. Every template below has a "Trap" line.

### ⚠ Answer-key errors in your PYQ files (don't "learn" these)
| Paper · Q | Words | Site key | **Correct** |
|---|---|---|---|
| Dec '25 Q5 | AAAA, 1111, 2222, FFEE, 0011 | 0x2223 | **0x2222** |
| Dec '25 Q26 | AAAA, 1111, 2222, **FFED**, 0011 | 0x2222 | **0x2223** |
| May '26 Q11 | AAA1, 111A, 2222, FFEE, 0011 | 0x2322 | **0x2222** |

(The two Dec keys are swapped. Verified by code.) Everything else in both keys checks out.

---

## 1. The 17 exam templates: recipe + trap

| # | Template (marks) | Recipe | Trap |
|---|---|---|---|
| 1 | Propagation delay (2) | `d(m) / v` → ×1000 for ms | **Read the exponent**: 2×10⁶ → 755 ms; 2×10⁹ → 0.65 ms |
| 2 | RTT (1–2) | 2 × one-way | none |
| 3 | Mean packets in queue (3) | `(avg − min) / (L/R)` | **Max delay is a distractor.** L/R in ms = bits / (Mbps×1000) |
| 4 | Circuit-switch reservation (3) | `(n+1)·prop + n·proc` | links = switches + 1; processing only at switches |
| 5 | UDP checksum (3) | add, wrap carries (+1), flip each hex digit (F−d) | keys are wrong; do the arithmetic |
| 6 | Extra TCP connections (3) | 65536 − 1024 − 1 = **64511** | "additional" (−1) vs "total" (64512) |
| 7 | Stop-and-wait max rate (3) | `R · Tt/(Tt + 2Tp)` | **2Tp**. bits/Mbps = μs |
| 8 | SR sequence-number bits (4) | Tt = frame/R; a = Tp/Tt; W = ⌈1+2a⌉; bits = ⌈log₂(2W)⌉ | SR → 2W. GBN would be ⌈log₂(W+1)⌉ |
| 9 | Min cwnd (bytes) (3) | `R × RTT / 8` | bytes, not bits; full RTT |
| 10 | Throughput (3) | `cwnd·8 / RTT` with **1 KB = 1000 B** | 60 KB/600 ms = **0.80** (key uses 1000) |
| 11 | BBR BtlBw (3) | = delivery rate | **RTTmin is a distractor** |
| 12 | Reno after 3 dup ACKs (3) | `C × factor + k × inc` | "reduced **to** 3/4" means ×0.75 |
| 13 | Subnets /p → /q (3) | `2^(q−p)` | customer IP is a distractor |
| 14 | Prefixes /p up to /q (3) | `2^(q−p)` | same as above |
| 15 | NAT public IPs (3) | `⌈devices / devices-per-router⌉` | connection count is a distractor; always CEIL |
| 16 | BBR gain cycle max (2) | `rate × gain` (10 × 1.2 = 12) | max = probe phase |
| 17 | TCP header length (1) | upper nibble × 4 | 0x50 → 20, 0x80 → 32, 0xF0 → 60 |
| 18 | Dijkstra "NOT true" MCQ (1) | **least cost ≠ fewest vertices** | none |
| 19 | Socket/HTTP debugging MCQs (1–2) | see §5 rules | the answer is almost always "no response sent" or "missing \r\n\r\n / headers" |

### Worked check: May Q21 (4 marks)
8 Mbps, one-way 1.55 s, 2 kB frames → Tt = 16000/8e6 = 2 ms → a = 775 → W = 1551 → 2W = 3102 → 2¹² = 4096 ≥ 3102 → **12 bits** ✓

### Worked check: Dec Q7
20 Mbps, Tp = 100 μs, 150 B → Tt = 1200/20 = 60 μs → 60/(60+200) = 0.2308 → ×20 = **4.62 Mbps** ✓

---

## 2. Week-by-week concepts (insurance)

### W1: Internet architecture
- **Edge** (hosts) vs **core** (routers). ISPs: access → regional → tier-1; IXPs and peering; content-provider networks (Google, etc.).
- **Circuit switching**: reserved resources, guaranteed rate, setup delay, idle waste (FDM/TDM; a TDM slot gets R/slots).
- **Packet switching**: store-and-forward, statistical multiplexing, queuing and loss. Better for bursty traffic.

### W2: Layers and packet analysis
- 5-layer: Application (message) / Transport (segment) / Network (datagram) / Link (frame) / Physical (bits).
- OSI adds Presentation + Session (folded into Application in TCP/IP).
- Encapsulation: each layer adds its header. Devices: hub L1, switch L2, router L3.
- Wireshark fields: EtherType 0x0800 IPv4, 0x0806 ARP, 0x86DD IPv6. IP Protocol 1 ICMP, 6 TCP, 17 UDP.

### W3: Performance
- d_nodal = d_proc + d_queue + d_trans (L/R) + d_prop (d/s).
- Traffic intensity La/R: → 1 means delay explodes; > 1 means unbounded.
- Little's law: N = λT. Throughput = bottleneck = min(links) (shared link: R/n).
- traceroute: TTL = 1, 2, 3… with ICMP Time Exceeded.

### W4: QoE and web performance
- Metrics: TTFB, Page Load Time (onload), Speed Index, MOS (1–5, subjective).
- HTTP timing (negligible tx): non-persistent = 2 RTT/object; persistent no pipelining = 2 RTT + N·RTT; pipelined = 3 RTT; k parallel = 2 RTT + ⌈N/k⌉·2 RTT.
- Improvements: CDN (proximity), caching / conditional GET (304), persistent connections, HTTP/2 multiplexing.
- DASH: the client picks the bitrate per chunk.

### W5: Sockets (C)
- Server: `socket → bind → listen → accept → recv/send → close`. Client: `socket → connect → send/recv → close`.
- `accept()` returns a NEW fd. `listen(fd, backlog)`: backlog = pending-connection queue.
- `recv()` returns >0 bytes, **0 = peer closed**, **−1 = error**. TCP is a byte stream: one recv ≠ one message.
- `htons(port)`: network byte order (big-endian). Without it 8080 becomes 36895.
- "Address already in use" → TIME_WAIT → `SO_REUSEADDR`. UDP: `SOCK_DGRAM`, `recvfrom/sendto`, no listen/accept.

### W6: Application protocols and TCP traffic
- HTTP request line `GET /path HTTP/1.1\r\n`; response `HTTP/1.1 200 OK\r\n`; headers end with `\r\n\r\n`. Content-Length marks where the body ends.
- Codes: 200, 301 (moved permanently), 302, 304 (not modified), 400, 403, 404, 500.
- DNS: UDP 53; A / AAAA / CNAME / MX / NS; local resolver queries iteratively (root → TLD → authoritative); caching with TTL.
- Ports: 80, 443, 53, 25, 22, DHCP 67/68.
- TCP demux by 4-tuple; UDP by (dst IP, dst port). UDP header = 8 B. Checksum receiver: sum incl. checksum = 0xFFFF.
- 3-way handshake SYN → SYN-ACK → ACK; teardown FIN/ACK each way; TIME_WAIT = 2·MSL.

### W7: Reliable data transfer
- rdt 2.0 (ACK/NAK) → 2.1 (seq #s, for duplicates) → 2.2 (NAK-free) → 3.0 (timer, for loss).
- Stop-and-wait U = 1/(1+2a). Pipelining: GBN (cumulative ACK, resend whole window, receiver discards out-of-order) vs SR (individual ACKs, receiver buffers, resend only the lost one).
- Window ≤ 2^k − 1 (GBN), ≤ 2^(k−1) (SR).
- TCP: ACK = next byte expected; fast retransmit on 3 dup ACKs. EstRTT = 0.875·Est + 0.125·S; Dev = 0.75·Dev + 0.25·|S − Est|; Timeout = Est + 4·Dev.

### W8: Flow control and TCP sliding window
- rwnd protects the **receiver**; cwnd protects the **network**; in flight ≤ min(cwnd, rwnd).
- rwnd = 0 → zero-window probes. 16-bit window → 64 KB max; window-scale option for high BDP.
- Header: 20–60 B; data offset = 4 bits in 32-bit words; flags SYN/ACK/FIN/RST/PSH/URG.

### W9: Congestion control and fairness
- Slow start (×2/RTT) to ssthresh → congestion avoidance (+1 MSS/RTT).
- **Reno**: 3 dup ACKs → ssthresh = cwnd/2, cwnd = ssthresh (+3), fast recovery. Timeout → cwnd = 1. **Tahoe**: cwnd = 1 on both.
- AIMD gives a sawtooth that converges to fairness. RTT unfairness: short-RTT flows win.
- **CUBIC**: W(t) = C(t−K)³ + Wmax, time-based, RTT-independent, Linux default.
- **BBR**: model-based. BtlBw = windowed **max** delivery rate; RTprop = windowed **min** RTT. Pacing = gain × BtlBw; in-flight ≈ 2 × BDP. ProbeBW gains 1.25, 0.75, 1×6; Startup 2/ln2 ≈ 2.89, then Drain; ProbeRTT every ~10 s.
- Jain's index = (Σx)²/(nΣx²) ∈ [1/n, 1]. Bufferbloat: big buffers plus loss-based CC → latency.

### W10: IP addressing, subnetting, NAT
- CIDR a.b.c.d/p. Usable hosts = 2^(32−p) − 2. Masks: /25 .128, /26 .192, /27 .224, /28 .240, /29 .248, /30 .252.
- Private: 10/8, 172.16/12 (16–31), 192.168/16. Loopback 127/8.
- Longest prefix match. DHCP = DORA (UDP 67/68). NAT/NAPT table: (private IP, port) ↔ (public IP, port).
- IPv4: TTL, Protocol, header checksum, fragmentation (offset in 8-byte units; data per fragment = ⌊(MTU−20)/8⌋×8). IPv6: 128-bit, 40 B fixed header, no router fragmentation, no checksum.

### W11: Routing
- Forwarding (data plane, per packet) vs routing (control plane, computes tables).
- **Link-state / Dijkstra (OSPF)**: flood LSAs, global view, O(n²). Needs non-negative weights. Least cost ≠ fewest hops.
- **Distance-vector / Bellman-Ford (RIP)**: Dx(y) = min_v{c(x,v) + Dv(y)}; count-to-infinity (bad news travels slowly); poisoned reverse helps 2-node loops; RIP infinity = 16.
- **BGP**: inter-AS path vector, policy-driven (eBGP/iBGP).

### W12: MAC and wireless
- Slotted ALOHA max 1/e ≈ 0.368; pure 1/(2e) ≈ 0.184; slot success = Np(1−p)^(N−1).
- CSMA/CD (Ethernet): L_min = 2·Tp·R (64 B at 10 Mbps = 512 bits); binary exponential backoff K ∈ {0 … 2^m − 1}.
- Wi-Fi CSMA/CA: can't detect collisions → backoff + ACK each frame; RTS/CTS for the **hidden** terminal. Exposed terminal = needless deferral.
- MAC 48-bit; ARP IP→MAC (broadcast request, unicast reply); switch learns from the source MAC, floods unknown destinations.
- CRC: append r zeros, XOR-divide by the generator, remainder = r bits. It catches all bursts ≤ r.

---

## 3. Unit-conversion cheats (where marks get lost)
- bits ÷ Mbps = **μs** · bits ÷ kbps = ms · bytes × 8 = bits
- 1 KB = **1000 B** for this exam's keys · ms ↔ s: ÷1000
- Answer formats: "in ms", "in bytes", "in Mbps, 2 decimals". **Re-read the unit before typing.**

## 4. Exam-hall procedure
1. Do every MCQ + RTT/prop first (≈ 5 min).
2. Numericals: write the formula **before** the numbers; circle the asked unit.
3. Checksum: do it twice (forward, then check sum + checksum = FFFF).
4. Last 5 min: re-check units on every SA answer.

## 5. Socket-debugging MCQ decision rule
- Handshake fine, page never loads → **missing `\r\n\r\n` / headers**
- Request printed, browser waiting → **no `send()` of a response**
- `read → printf → close` → **no HTTP response before close**
- Segfault at `buffer[n]` → **recv returned −1** (or n == BUFFER_SIZE)
- Refused → nothing listening / missing `htons`
- Rule of thumb: whichever option names a step the symptoms prove *did* happen (bind, accept, listen) is wrong.

## 6. Study protocol (so you don't need to revise the day before)
| When | What | Done when |
|---|---|---|
| 9–14 Dec (≈5 h) | Trainer → Drill, tick "past-paper types only", press "Drill my weakest" until all 17 PYQ gauges are green | 3 in a row on every type |
| 15–20 Dec (≈4 h) | Concept MCQs: exam-pattern first, then W5, W6, W9 (highest yield), then the rest | ≥ 75% on every week |
| 21–26 Dec (≈4 h) | Insurance numericals (non-PYQ gauges) + Error log redo | all 31 gauges green |
| 27 Dec – 2 Jan (≈5 h) | Mock paper with insurance, 60 min, one per session | **50/50 twice in a row** |
| 3–8 Jan | Revision Sheet + one 20-min mock on 4 Jan and 7 Jan | no new material |
| 9 Jan | Nothing. It's overlearned. | |

Spaced re-tests (the 4 Jan and 7 Jan mocks) are what make "no revision the day before" safe. Don't skip them.
