---
title: Lamport
hide:
  - navigation
  - toc
---

# Lamport

**Decide where every byte of an LLM lives, then measure whether you were right.**

Lamport is an open-source (Apache-2.0) deployment planner and hardware sizer for LLM inference. It chooses:

- the split across devices (tensor, pipeline, data and expert parallelism);
- how many cards to use;
- which memory tier holds which weights, experts and KV cache;
- the exact vLLM or SGLang command that runs it.

It also sizes accelerators that don't exist yet.

[Get started](get-started/install.md){ .md-button .md-button--primary }
[Quickstart](get-started/quickstart.md){ .md-button }
[GitHub](https://github.com/inferphysics/lamport){ .md-button }

<div class="grid cards" markdown>

-   **Plan**

    ---

    `lamport plan` searches every split with pruning that provably keeps the best one, places weights, experts and KV with a MILP, and reports ties instead of false winners.

    [Quickstart](get-started/quickstart.md)

-   **Explain**

    ---

    Every plan says where its time goes (memory, compute, sync, host), how far it is from a proven lower bound, its TTFT and its cost per million tokens.

    [Cost model](design/cost-model.md)

-   **Run and check**

    ---

    `--engine vllm|sglang` writes the launch settings, `lamport serve` runs them with allow-listed flags only, and `lamport bench ab` measures the plan against the engine default with 95% intervals.

    [Accuracy on hardware](accuracy.md#measured-on-hardware)

-   **Size the silicon**

    ---

    `lamport size` varies SRAM, bandwidth, links or chiplets on a chip that doesn't exist, prices die area, yield, memory and power, and finds the cheapest design meeting a latency target.

    [Sizing](design/sizing.md)

</div>

## What the evidence says

| Check | Result |
|---|---|
| TPOT, published runs held out, after public calibration | 5–15% median error on five of six GPUs (29% on MI325X) |
| Ordering two configurations predicted more than 10% apart | 98.7% correct (1,197 pairs) |
| Our own 4× H100 runs, replayed request for request | TPOT within 8% for Llama-3.1-8B and Qwen3-30B-A3B; 18–41% optimistic for Gemma-3-1B |
| Plan against vLLM's default, Gemma-3-1B on 4× H100 | Lamport's plan (4 replicas) 1.70× faster per token |
| FuriosaAI RNGD against published figures, uncalibrated | 1.1–2.4× optimistic |

Uncalibrated predictions are optimistic; the [accuracy statement](accuracy.md) says how much, and what each number rests on, including what didn't work.

## Hardware

NVIDIA H100, H200, B200, A100, L40S; AMD MI300X, MI325X, MI355X; Google TPU v6e; Intel Gaudi 3; FuriosaAI RNGD; Rebellions Rebel100; Tenstorrent Blackhole; d-Matrix Corsair; SambaNova SN40L; and a Fractile-like design. [All machines, with every figure's source](hardware/index.md).

## Hackathon

**13 December 2026 to 10 January 2027, ₹5,00,000 in prizes:** nine scored challenges, from measuring Lamport's plans on your own GPU to designing the cheapest chip. [Challenges](community/hackathon.md) · [Leaderboard](hackathon/leaderboard.md)
