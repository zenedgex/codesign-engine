# Quickstart

This walks through the main loop: plan a model on a machine, read why the plan is what it is, run it, and check it against the engine's default. It ends with sizing hardware that doesn't exist yet. Run the commands from a clone of the repository; see [Install](install.md).

## 1. Plan

Give Lamport a model config, a machine file and a workload. This plans Qwen3-30B-A3B (a mixture-of-experts model) on an 8× H100 node, for a real conversation trace and a 20 ms per-token target:

```sh
lamport plan --model models/qwen3-30b-a3b --machine machines/h100x8-nvlink.yaml \
  --workload workloads/azure-conv-2023.yaml --tpot-target-ms 20 \
  --engine vllm --engine sglang --max-model-len 32768 --usd-per-device-hour 2.5
```

```text
split: tp=4 dp=2 pp=1 ep=True groups=1
predicted: 4.213 ms/token, 15189 tok/s, 1.01x its split's lower bound (uncalibrated model)
stage 0 time: memory 65%, sync 9%, overhead 6%, head 1%, host 19%; layers limited by read:hbm 48
unloaded TTFT (1357-token prompt): 0.006 s; goodput at target 15189 tok/s; $0.366 per million tokens
memory per device (hbm, stage 0): weights 7.49, room for KV 59.57 of 67.06 GiB
under load (simulated, Poisson): keeps up to 67.68 req/s (decode alone: 94.16); at 80% of that, TTFT p50 9 ms, p99 33 ms, TPOT 4.6 ms
search: 19 splits, 4 placed, 15 pruned
ties (within the 10% paired-error band, count as no difference):
  tp=2 dp=4 pp=1 ep=True groups=1: 1.041x
  tp=8 dp=1 pp=1 ep=False groups=1: 1.078x
  tp=8 dp=1 pp=1 ep=True groups=1: 1.089x
vllm (realisable; verified against vLLM v0.34.0 (62d4bc3c)), 1 x 8 devices:
  vllm serve models/qwen3-30b-a3b --tensor-parallel-size 4 --data-parallel-size 2 --enable-expert-parallel --max-num-seqs 32 --max-model-len 32768 --dtype bfloat16 --kv-cache-dtype bfloat16
```

**How to read it:**
- **The split:** TP4 × DP2 with expert parallelism. Lamport proved it is within 1% of the best possible time for that split.
- **Where the time goes:** 65% is reading HBM, so the step is memory-bound.
- **Ties:** three other splits are within Lamport's 10% error band. They count as no difference, not as losers.
- **The commands:** the last lines are the exact launch commands. They are also written to `plan.vllm.json` and `plan.sglang.json`.

Add `--calibration public` to use the shipped calibration for this machine. It brings absolute error to 5–15% on most GPUs, and prints its measured accuracy. See the [accuracy statement](../accuracy.md).

## 2. Run

`lamport serve` starts the engine from the plan, running allow-listed, range-checked flags only, with no shell. Each replica gets its own GPUs and port:

```sh
lamport serve plan.vllm.json --model Qwen/Qwen3-30B-A3B -- --api-key "$KEY"
```

## 3. Check it on your hardware

Don't trust a plan until it's measured. `lamport bench ab` runs the engine twice on the same devices: once with tensor parallelism over all of them (the usual default), once with the plan. Both runs get the same seeded requests. It reports plan/baseline ratios for throughput, TPOT and TTFT, with 95% bootstrap intervals, and only calls a difference when the interval excludes no change:

```sh
lamport bench ab plan.vllm.json --model Qwen/Qwen3-30B-A3B --workload workloads/azure-conv-2023.yaml
```

Run order can bias a single A/B by a few percent, so repeat with the order swapped. [Measured on hardware](../accuracy.md#measured-on-hardware) shows what this looked like on real H100s.

## 4. Size hardware before it exists

How fast is Llama-3.1-70B on a 2-card Corsair as on-chip SRAM grows?

```sh
lamport size --model models/llama-3.1-70b --machine machines/corsair-2card-bridged.yaml \
  --vary tier.sram.capacity_bytes=1GB,2GB,4GB,8GB --concurrency 8 --context 4096 --weights mxint4 --kv fp8
```

```text
        tier.sram.capacity_bytes   ms/token      tok/s  split            bottleneck
                             1GB     44.964        178  tp16 dp1 pp1     read:lpddr_bus
                             2GB     25.965        308  tp16 dp1 pp1     read:lpddr_bus
                             4GB      1.662       4815  tp4 dp1 pp4      compute
                             8GB      1.662       4815  tp4 dp1 pp4      compute
```

Once the weights fit in SRAM, the bottleneck moves from LPDDR to compute, and the best split changes with it. With a TPOT target and a [price or silicon file](../design/sizing.md), `lamport size` finds the cheapest machine that meets it.

## Where next

- **Your hardware:** [supported machines](../hardware/index.md), or describe your own: `lamport detect` on a GPU host, or the [machine file format](../design/machine-file.md).
- **Calibration:** [public calibration](../design/public-calibration.md), including importing FuriosaAI's `furiosa-perf` results.
- **A worked example:** [Qwen3-30B-A3B on 2× H100](../qwen3-2xh100-guide.md).
- **Every command:** the [CLI reference](../reference/cli.md).
