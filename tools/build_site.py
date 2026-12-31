"""Build the home page, the research index and articles, and the labs page.

These pages use assets/site.css and assets/site.js. Everything else (the Lamport overview,
the hackathon page, the lab projects, contact) keeps the zx chrome from tools/build_nav.py.

    python -X utf8 tools/build_site.py

Every figure on these pages comes from the Lamport repository (decision records, the accuracy
statement, the changelog, merged pull requests). Each article lists its sources.
"""
import hashlib
from html import escape
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
GH = "https://github.com/inferphysics/lamport"
BLOB = f"{GH}/blob/main"
EMAIL = "hello@zenedgex.in"


def ver(name):
    """Content hash for cache-busting an asset link."""
    return hashlib.sha256((SITE / "assets" / name).read_bytes()).hexdigest()[:10]

LOGO = ('<svg viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="{id}" x1="10" y1="54" x2="54" y2="10" '
        'gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#6A9A2C"/><stop offset="1" stop-color="#A9CC72"/>'
        '</linearGradient></defs><rect x="1" y="1" width="62" height="62" rx="15" fill="#F3F5EF"/>'
        + "".join(f'<rect x="{x + .9}" y="{y + .9}" width="10.2" height="10.2" rx="2" fill="none" stroke="#C3C9D1" stroke-width="1.8"/>'
                  if not on else f'<rect x="{x}" y="{y}" width="12" height="12" rx="2.5" fill="url(#{{id}})"/>'
                  for (x, y, on) in [(10, 10, 0), (26, 10, 0), (42, 10, 1), (10, 26, 0), (26, 26, 1), (42, 26, 0),
                                     (10, 42, 1), (26, 42, 0), (42, 42, 0)])
        + "</svg>")
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
GITHUB = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.64 0 0 .84-.27 2.75 1.02a9.5 9.5 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.37.2 2.39.1 2.64.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2z"/></svg>'
MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

NAV = [("lamport/", "Lamport"), ("research/", "Research"), ("lamport/hackathon/", "Hackathon"),
       ("lamport/docs/", "Docs"), ("labs/", "Labs"), ("contact/", "Contact")]


def page(path, title, desc, body, *, light=False, here="", scripts=""):
    rel = "../" * path.count("/")
    links = "".join(f'<a href="{rel}{p}"{" aria-current=\"page\"" if p == here else ""}>{n}</a>' for p, n in NAV)
    full = title if title.startswith("ZenEdgeX") or title.startswith("Lamport") else f"{title} · ZenEdgeX"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<script>document.documentElement.classList.add("js")</script>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="https://zenedgex.in/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="https://zenedgex.in/{path}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://zenedgex.in/og-image.png">
<meta name="theme-color" content="{"#ffffff" if light else "#090b0a"}">
<link rel="canonical" href="https://zenedgex.in/{path}">
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{rel}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{rel}apple-touch-icon.png">
<title>{escape(full)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=satoshi@400,500,700&amp;display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap">
<link rel="stylesheet" href="{rel}assets/site.css?v={ver('site.css')}">
</head>
<body{' class="light"' if light else ""}>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top__row">
    <a class="brand" href="{rel or './'}">{LOGO.replace("{id}", "lg")}<span>ZenEdgeX</span></a>
    <nav class="nav" aria-label="Main">{links}</nav>
    <div class="top__cta"><a class="btn btn--sm" href="{GH}">{GITHUB}GitHub</a></div>
    <button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false">{MENU}</button>
  </div>
</header>
<main id="main">
{body}
</main>
{footer(rel)}
<script src="{rel}assets/site.js?v={ver('site.js')}" defer></script>{scripts}
</body>
</html>
'''


def footer(rel):
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot__row">
      <div><a class="brand" href="{rel or './'}">{LOGO.replace("{id}", "lgf")}<span>ZenEdgeX</span></a>
        <p style="margin:16px 0 0;max-width:300px">We build Lamport, an open-source planner for LLM inference on GPUs and accelerators.</p></div>
      <div><h4>Lamport</h4><ul>
        <li><a href="{rel}lamport/">Overview</a></li><li><a href="{rel}lamport/docs/">Documentation</a></li>
        <li><a href="{rel}lamport/hackathon/">Hackathon</a></li><li><a href="{GH}">GitHub</a></li></ul></div>
      <div><h4>Company</h4><ul>
        <li><a href="{rel}research/">Research</a></li><li><a href="{rel}labs/">Labs</a></li>
        <li><a href="{rel}contact/">Contact</a></li></ul></div>
      <div><h4>Community</h4><ul>
        <li><a href="https://discord.gg/d2A7356kfC">Discord</a></li>
        <li><a href="{GH}/discussions">Discussions</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
    </div>
    <div class="foot__base"><span>© 2026 ZenEdgeX</span><span>Lamport is Apache-2.0</span></div>
  </div>
</footer>'''


def table(head, rows, num=()):
    th = "".join(f'<th{" class=\"n\"" if i in num else ""}>{h}</th>' for i, h in enumerate(head))
    trs = "".join("<tr>" + "".join(f'<td{" class=\"n\"" if i in num else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def a(href, text):
    return f'<a href="{href}">{text}</a>'


def dec(n, slug):
    return f"{BLOB}/docs/decisions/{n}-{slug}.md"


def issue(n):
    return f"{GH}/issues/{n}"


def pr(n):
    return f"{GH}/pull/{n}"


# ---------------------------------------------------------------------------------------- research
# Newest first within each group. Dates are when the work was accepted on main.
ANNOUNCEMENTS = [
    {"title": "Lamport v0.5.0: mixed-vendor deployments", "date": "2026-12-28", "href": f"{GH}/releases/tag/v0.5.0",
     "summary": "Deployment graphs across machine types with one exact solve, export to Dynamo and llm-d, prefix caching in sizing, pooled calibration for unmeasured GPUs, and work from about 50 contributor pull requests."},
    {"title": "The Lamport hackathon: nine challenges, ₹5,00,000 in prizes", "date": "2026-12-13",
     "href": "lamport/hackathon/", "summary": "Measure Lamport's plans on your own hardware, grow the calibration corpus, or design the cheapest chip that meets a latency target. Open until 10 January 2027."},
    {"title": "Lamport v0.4.0", "date": "2026-12-15", "href": f"{GH}/releases/tag/v0.4.0",
     "summary": "Prebuilt wheels for Linux and Windows, public calibrations for six GPU nodes, and the accuracy statement."},
]

ARTICLES = []


def article(slug, title, date, summary, body, sources, tag="Research"):
    ARTICLES.append({"slug": slug, "title": title, "date": date, "summary": summary, "body": body, "sources": sources, "tag": tag})


# Research papers: long-form, paper-style pages with figures, each also printed to PDF
# (tools/papers/<slug>.html and .json, written to tools/papers/SPEC.md). Order is the index order.
PAPER_ORDER = ["lamport-system", "exact-search-and-placement", "sizing-under-load", "heterogeneous-fleets"]


def papers():
    import json
    out = []
    for slug in PAPER_ORDER:
        meta = SITE / "tools" / "papers" / f"{slug}.json"
        if meta.exists():
            out.append({"slug": slug, **json.loads(meta.read_text(encoding="utf-8")),
                        "body": (SITE / "tools" / "papers" / f"{slug}.html").read_text(encoding="utf-8")})
    return out


def paper(slug, title, date, summary, sources):
    """A white paper: its body is an HTML fragment in tools/articles/, converted from the paper's
    Markdown, so the long text stays out of this file."""
    body = (SITE / "tools" / "articles" / f"{slug}.html").read_text(encoding="utf-8")
    article(slug, title, date, summary, body, sources, tag="Technical note")


paper(
    "prefix-caches-under-load", "Prefix caches under load: why a cached rate can collapse, and how to plan for it",
    "2026-12-31",
    "A plan that counts on prefix hits has two exposures: queueing stretches the gap between a session's turns, and above the all-miss rate one burst can trap the queue. On an agent trace, reading each pool's hits at its own wait cut planned capacity by 13–16% at a 10 s TTFT target.",
    [(dec("0025", "session-cache-and-wait"), "Decision 0025: a pool's own wait sets its prefix hits"), (pr(484), "Pull request #484"),
     (issue(364), "Issue #364"), (issue(485), "Issue #485: burst recovery"),
     (f"{GH}/tree/main/experiments/prefix_cache", "experiments/prefix_cache"),
     ("https://huggingface.co/datasets/harvardMadsys/2026_prefixcache", "FreeInference and Chutes block traces (CC-BY-4.0)"),
     ("https://arxiv.org/abs/2612.29390", "Prefix-cache thrashing (arXiv 2612.29390)")])

paper(
    "engine-cache-settings", "Your engine's cache settings change your capacity plan", "2026-12-31",
    "vLLM, SGLang and LMCache evict prefix caches differently. On the Mooncake traces, LFU, SLRU, ARC and batch eviction move the hit share by up to 0.12 against LRU, enough to change a plan.",
    [(dec("0024", "prefix-cache-engine-settings"), "Decision 0024: a curve says which engine cache it measures"),
     (pr(477), "Pull request #477"), (issue(469), "Issue #469"),
     (f"{BLOB}/experiments/prefix_cache/block_policy.json", "experiments/prefix_cache/block_policy.json")])

paper(
    "plans-that-say-what-they-do-not-know", "A capacity plan should say what it doesn't know", "2026-12-31",
    "Plans within 10% of each other are ordered correctly only 79% of the time. A planner should report what it checked, what failed and what it never looked at. Seven gap classes, the check for each, and which ones Lamport runs today.",
    [(f"{BLOB}/docs/accuracy.md", "Accuracy statement"), (dec("0022", "robust-pick"), "Decision 0022: the robust pick"),
     (f"{BLOB}/docs/design/public-calibration.md#ranking-and-choices", "Design: ranking and choices")])

paper(
    "plan-from-the-architecture", "Plan from the architecture: what a model config tells you about how to serve it",
    "2026-12-31",
    "Which caches grow with the prompt, how tokens scatter across experts, what a speculative step costs: a model config says all of this. Where Lamport uses it, two places it still drops it, and the known techniques it doesn't use yet.",
    [(dec("0014", "model-side-analysis"), "Decision 0014: model-side analysis from the one cost model"),
     (f"{BLOB}/docs/design/cost-model.md", "Design: the cost model")])


article(
    "resident-or-offload", "Stay resident and queue, or offload weights?", "2026-12-28",
    "When every client doesn't fit, offloading weights to host memory is the obvious answer. It is often the wrong one: a resident batch with a queue can serve several times more.",
    f'''<p class="lead">When a model and its batch don't fit in GPU memory, an engine can move some weights to host memory and read them back each step. vLLM's <code>--cpu-offload-gb</code> does this. Until now, Lamport's plan did the same whenever it was the only way to admit every client. We changed that.</p>
<h2>What went wrong</h2>
<p>A contributor ran one of Lamport's offload plans on an RTX 4060 Laptop GPU ({a(issue(355), "#355")}): Qwen3-0.6B, 28 clients at 2,048 tokens each. The plan offloaded 0.56 GiB of weights to admit all 28. It measured 465 ms per token, where Lamport had predicted 49.3 ms, and vLLM's resident default was ten times faster than the plan.</p>
<p>Two things were wrong. Lamport priced offloaded weights as if they streamed over PCIe at the link's rate, while vLLM's offloader reads them from host memory inside its kernels at a fraction of that rate. And Lamport never asked whether admitting fewer clients at once would do better.</p>
<h2>What we do now</h2>
<p>When the best plan for every client offloads weights, <code>lamport plan</code> also finds the largest batch that fits with nothing offloaded. The remaining clients wait for a slot, which the engine already does at <code>--max-num-seqs</code>. It keeps whichever serves more: throughput, or goodput when there is a TPOT target. The plan prints both as <code>admission</code>, so the choice is visible.</p>
{table(["Case", "Before", "After"], [
    ["Qwen3-0.6B, 28 clients, RTX 4060 Laptop (#355)", "offload 0.56 GiB, 568 tok/s", "resident at 25 slots, 882 tok/s"],
    ["Llama-3.1-8B, one H100, Mooncake conversation, 64 clients", "offload 2.1 GB, 73 tok/s", "resident at 35 slots, 1,593 tok/s"],
])}
<p>Both rows are Lamport's predictions. The measured fact is #355's: vLLM's resident default was ten times faster than the offload plan.</p>
<h2>What is still open</h2>
<p>Offload remains the right plan when a model can't fit at any batch. For that case Lamport needs an engine-specific read rate for offloaded weights, measured rather than taken from the link, and vLLM also ships a prefetch backend that streams whole layers ahead of use. That work is tracked in {a(issue(375), "#375")}. Lamport doesn't yet predict the time to first token with the queue, because <code>plan</code> has no output length.</p>''',
    [(issue(376), "Issue #376: stay resident and queue admissions"), (pr(431), "Pull request #431"),
     (issue(355), "Issue #355: the RTX 4060 Laptop measurements"), (issue(375), "Issue #375: an engine-specific offload rate")])

article(
    "pooled-calibration", "Calibrating a GPU that has no public benchmarks", "2026-12-27",
    "Uncalibrated, Lamport predicts decode 40–58% too fast. Pooling other machines' calibrations brings a held-out GPU to 8–25%. Two of our three gates failed, and we ship it as opt-in.",
    f'''<p class="lead">Lamport calibrates a machine from published serving runs. A machine with none, such as a new accelerator or a GPU nobody has benchmarked with vLLM, plans on its defaults. On the six public vLLM GPUs those defaults predict TPOT 40–58% too fast, on every machine in the same direction, because the memory efficiency, hop latency and host overhead they assume are all optimistic.</p>
<h2>The idea</h2>
<p>Each shipped calibration fits a few physical parameters. We pooled each one across the other machines as its log offset from that machine's default, and applied the pooled offsets to the new machine. A vendor's headline speed can be added as a one-sided bound: the machine is at least that fast for some batch, precision and setting we don't know.</p>
<p>We set three gates before testing ({a(issue(362), "#362")}): a 10-point gain over uncalibrated on four of six GPUs, sensible 90% interval coverage, and a win over simply copying the nearest sibling machine's calibration.</p>
<h2>What we found</h2>
<p>Each GPU was held out in turn and scored on its full corpus. Its only input was a synthetic headline: its best measured per-user speed for one model, with batch, TP and concurrency left unstated.</p>
{table(["Median TPOT error", "H100", "H200", "B200", "MI300X", "MI325X", "MI355X"], [
    ["Uncalibrated", "40%", "45%", "47%", "54%", "58%", "54%"],
    ["Pool", "23%", "8%", "22%", "23%", "25%", "12%"],
    ["Pool + headline bound", "14%", "7%", "9%", "23%", "25%", "12%"],
    ["Nearest same-vendor calibration", "7%", "6%", "21%", "13%", "19%", "42%"],
    ["Its own fit (the floor)", "4%", "5%", "6%", "12%", "17%", "9%"],
], num=range(1, 7))}
<p>On NVIDIA NIM's 32 usable Llama-3.1-70B inter-token latencies on A100, which no fit used, the pool cut median error from 40.5% to 9.8%.</p>
<ul>
<li><strong>Gain over uncalibrated: passed</strong> on all six GPUs, by 17–42 points, and on A100.</li>
<li><strong>Coverage: failed.</strong> Prior draws that meet the headline cover 23–68% of points against a nominal 90%. The spread across five machines is not an interval.</li>
<li><strong>Beating the sibling copy: failed</strong> on four of six. Copying is better when both machines fit the same overhead parameter. It is worse when they don't: B200 and MI355X give 21% and 42% from their siblings. The pool's worst case is 25%.</li>
</ul>
<h2>What we ship</h2>
<p><code>lamport calibrate pooled --machine M</code> writes the pooled calibration as an ordinary file, opt-in, labelled as pooled. It is a better starting point than the defaults on every machine we tested, and not a substitute for measuring the machine.</p>''',
    [(dec("0023", "pooled-calibration"), "Decision 0023: pooled calibration, opt-in"), (issue(362), "Issue #362"),
     (pr(395), "Pull request #395"), (f"{GH}/tree/main/experiments/vendor_claims", "experiments/vendor_claims")])

article(
    "robust-pick", "A robust pick: fewer missed latency targets on unmeasured models", "2026-12-26",
    "On a model no calibration has seen, the plan predicted best often misses its TPOT target. Choosing the plan with the smallest worst-case shortfall cut misses from 14% to 1%.",
    f'''<p class="lead">Lamport's fleet solve returns the best plan at the model's nominal step times. On a model with no published runs those times are off: held-out-model median TPOT error is 7–34% on the shipped public calibrations, and plans predicted within 10% of each other are ordered correctly only 71% of the time.</p>
<h2>Two proposals, tested</h2>
<p>{a(issue(361), "#361")} proposed a <strong>parameter bracket</strong>, solving at the slow and fast corners of the calibrated parameter intervals, and a <strong>regret pick</strong>, keeping the plan with the smallest worst-case shortfall across shared scenarios. Every prediction in the test came from a fit that never saw the model.</p>
<p><strong>The bracket failed.</strong> The corners of the 95% parameter intervals covered every held-out point, at a median width of 15–42×. The joint 90% band covered only 33–69%. Parameter uncertainty explains little of the error on an unmeasured model: most of it comes from the model's own structure.</p>
<p><strong>The regret pick missed its regret gate but cut missed targets.</strong> A decision is one model on one machine and engine, at one prompt and output length and one of five TPOT targets. Candidates are the measured configurations, scored by measured output per device within the target, and a pick that misses counts as a full loss.</p>
{table(["Policy, 484 decisions", "Mean regret", "Missed TPOT target"], [
    ["Nominal (best predicted)", "17.2%", "14%"],
    ["A fixed slow-down quantile", "18.9%", "14%"],
    ["Minimax shortfall over 5 scenarios", "17.7%", "1%"],
], num=(1, 2))}
<p>Against nominal, the minimax pick cuts misses by 13.2 points (cluster-bootstrap 90% interval 8.9 to 18.1), and mean regret changes by +0.5 points (−4.4 to +5.3).</p>
<div class="callout"><b>A criterion chosen after the test.</b> #361 asked for a 20% cut in regret, which this does not deliver. Missed targets is the claim, and we say so wherever it is reported.</div>
<h2>What we ship</h2>
<p><code>pd --deployment-graph --robust-pick</code> solves at five TPOT slow-down scenarios, ×0.76 to ×1.61, the spread of held-out-model error on the public corpus, and reports the robust plan beside the nominal one.</p>''',
    [(dec("0022", "robust-pick"), "Decision 0022: an opt-in robust pick"), (issue(361), "Issue #361"),
     (f"{GH}/tree/main/experiments/robust_fleet", "experiments/robust_fleet")])

article(
    "colocated-occupancy", "Pricing colocated serving at the batch it actually runs", "2026-12-25",
    "An analytic check that ran every slot full was wrong both ways: 0.76× of the planned rate at small batches, 28% pessimistic at large ones. Little's law and an M/G/c slot queue fixed most of it.",
    f'''<p class="lead">Most deployments run prefill and decode on the same instance, with prompts chunked into the decode steps. Lamport sizes these analytically. It used to price every step as if all <i>b</i> slots were decoding and charge each prompt whole steps of its own.</p>
<p>Against Lamport's serving simulator on Llama-3.1-8B, 8× H100 and five shipped workloads, that was wrong in both directions. At batch 8 the simulator sustained as little as 0.76 of the planned rate. At batch 128 the old sizing understated the rate by up to 28%, because on long-prompt traces only 30–45 requests decode at once, so steps are faster than a full batch.</p>
<h2>The model</h2>
<ul>
<li><strong>Steps are priced at the occupied batch.</strong> By Little's law, the requests decoding on average are <i>n</i> = λ · E[output] · TPOT. TPOT depends on <i>n</i>, so <i>n</i> is solved as the least fixed point in [0, <i>b</i>].</li>
<li><strong>TPOT is the decode step stretched by prefill's share of time:</strong> TPOT = T<sub>dec</sub>(<i>n</i>) / (1 − λ · E[work]). Every step gives each decode one token, however prompts pack.</li>
<li><strong>A request holds a slot while it prefills and decodes,</strong> and waits for one as in an M/G/c queue: Erlang C with the Allen–Cunneen correction.</li>
</ul>
<h2>Against the simulator</h2>
<p>"Simulated ÷ analytic" is the highest simulated rate meeting both mean targets over the analytic rate. Below 1, the plan promises too much.</p>
{table(["Workload, cache, batch", "Before", "After"], [
    ["Tool-and-agent, cache, 8", "0.76", "1.06"],
    ["Tool-and-agent, cache, 128", "1.28", "1.07"],
    ["Tool-and-agent, 32", "0.93", "1.06"],
    ["Mooncake conversation, cache, 8", "0.80", "0.87"],
    ["Mooncake conversation, cache, 128", "0.99", "0.81"],
], num=(1, 2))}
<p>Most cells move close to 1. The conversation trace with a prefix cache moves the wrong way at large batches, and the full grid, including those rows, is in the decision record.</p>''',
    [(dec("0021", "colocated-occupancy"), "Decision 0021: colocated occupancy"), (issue(357), "Issue #357"),
     (f"{GH}/tree/main/experiments/slot_residency", "experiments/slot_residency")])

article(
    "prefix-cache-planning", "Prefix caches as a planning input, and a cache tier that didn't pay", "2026-12-24",
    "On agent traffic much of each prompt is never prefilled. We plan the cache from the plan's own free KV, extend it into host memory (+26% on 8× H100), and killed a decode-side session tier on our own criteria.",
    f'''<p class="lead">vLLM and SGLang keep recent prompts' KV in free memory and serve a new prompt's longest cached prefix from it. On agent and multi-turn traffic, much of each prompt is never prefilled. Lamport priced every prompt in full, which overstated prefill on exactly that traffic.</p>
<h2>How much hits depends on the plan</h2>
<p>On the Mooncake traces, an LRU cache of 512-token blocks serves this share of prompt tokens:</p>
{table(["Cache (M tokens)", "0.5", "1", "2", "4", "8", "17", "34", "∞"], [
    ["Tool and agent", "0.35", "0.36", "0.39", "0.45", "0.52", "0.56", "0.57", "0.57"],
    ["Conversation", "0.05", "0.06", "0.09", "0.19", "0.27", "0.34", "0.37", "0.37"],
], num=range(1, 9))}
<p>One million tokens of Llama-3.1-70B KV is about 335 GB, roughly what an 8× H100 has free after weights and its batch. So a plan's free KV sits on the steep part of the curve, and any choice that frees KV, such as FP8 KV or fewer weight replicas, also changes how much prefill is skipped.</p>
<p>Lamport now reads the curve from the workload, sizes each instance's cache from its plan's free KV, and solves the instance's rate and hit rate together: a busier instance sees fewer seconds of traffic in the same cache.</p>
<h2>Extending into host memory</h2>
<p>Because LRU is a stack, the share served from the fast tier is exactly the curve at the fast size, and the rest comes from the lower tier. On Llama-3.1-70B with the tool-and-agent trace, 8× H100 with its host-memory tier serves 2.36 requests/s against 1.87 with HBM alone (+26%), at a 57% hit share against 41%.</p>
<h2>A tier we didn't build</h2>
<p>{a(issue(337), "#337")} asked whether a decode machine with a large lower tier, such as SN40L with 1.5 TB of DDR per socket, should hold sessions' KV so returning turns skip prefill. We set two kill criteria before testing, and both were met: the tier saved no prefill machines in a 20-server, two-rack graph, and SN40L alone met no layout on this trace even at a 5 s TTFT. We will reopen it when a public session trace with heavier reuse can be shipped, or when SN40L is calibrated from measured prefill runs.</p>''',
    [(dec("0019", "prefix-reuse-planning-input"), "Decision 0019: prefix reuse is a planning input"),
     (dec("0020", "prefix-cache-tiers"), "Decision 0020: the prefix cache spans tiers"), (issue(93), "Issue #93"), (issue(337), "Issue #337")])

article(
    "canonical-placement", "Canonical placement: the same plan on every solver path", "2026-12-23",
    "Many placements tie on predicted time, and which one the MILP solver returned depended on its path. We made placement exactly time-optimal and canonical, recomputed from the problem's own data.",
    f'''<p class="lead">Lamport places every weight, expert and KV byte with an exact mixed-integer program. A split usually has many placements with the same predicted time: compute-bound layers have slack, identical layers are interchangeable, and empty classes can sit anywhere. Which one came back depended on the solver's presolve, seed and version.</p>
<p>That mattered. A contributor's sweep found 1,276 cases placing bytes differently at equal cost, and 6 plans slower, one by 28%, because stage rebalancing started from different per-layer times. So the plan and its launch flags could change with the solver's mood.</p>
<h2>The rule</h2>
<ol>
<li><strong>Exactly time-optimal:</strong> each stage minimises time with no MIP gap.</li>
<li><strong>Canonical among the time-optimal:</strong> a small, ordered set of tie-breaks settles unread bytes on the fastest tier that allows them and lets later layers spill first.</li>
<li><strong>Recomputed exactly:</strong> the solver only makes the discrete choices. The fractions are then solved from the problem's coefficients by Gaussian elimination on the tight rows, so solver noise of about 10⁻⁷ never reaches the plan.</li>
</ol>
<p>The same steps run in the Rust core and in an independent NumPy reference, and the tests check that both give the same fractions, not just the same time.</p>
<h2>What it costs</h2>
{table(["Benchmark", "Before aggregation", "Aggregated", "Canonical"], [
    ["405B on 64 × H100", "1.19 s", "15.8 ms", "194 ms"],
    ["405B on 64 × SN40L", "6.56 s", "30.3 ms", "369 ms"],
    ["1T MoE on 1,024 × H100", "258 ms", "12.1 ms", "47 ms"],
], num=(1, 2, 3))}
<p>Placements, TPOT and objective are now byte-identical across solver paths. The search is slower than the aggregated version, and still well inside our 10-second planning requirement. Later work bounded the solver's node count and records any remaining gap in the plan's provenance.</p>''',
    [(dec("0017", "canonical-placement"), "Decision 0017: placement is canonical and exact"), (issue(157), "Issue #157"),
     (dec("0008", "milp-solver"), "Decision 0008: HiGHS for placement"), (issue(416), "Issue #416: the solver's node limit")])

article(
    "deployment-graphs", "Mixed-vendor deployments as graphs of units on pools", "2026-12-21",
    "Prefill on one vendor, decode on another, and links that limit throughput. One exact outer solve sizes any number of machine pools; on our cases a mixed fleet was 5.6–20% cheaper in 5 of 12 price settings.",
    f'''<p class="lead">Serving one model across chips from different vendors is in production: since December 2026, Gimlet Labs has run prefill on NVIDIA GB300 NVL72 and decode on Cerebras CS-3 as one service. A planner has to answer, before anyone buys, which machines to pair and for which role, how many of each, where weights and KV live on each, and whether pairing beats running each machine on its own.</p>
<h2>The representation</h2>
<p>A deployment is a graph. <strong>Pools</strong> are a machine file and a count, optionally priced. <strong>Units</strong> hold a model or part of one: prefill, decode, colocated, encoder. <strong>Edges</strong> carry what crosses between units, and <strong>links</strong> between pools have an identity and a capacity. A link limits throughput as well as adding delay, and its bandwidth always comes from the user or a named fabric preset, never inferred from the machine files.</p>
<h2>The solve</h2>
<p>Lamport's exact per-unit search and placement stay as they are. A new outer model in Rust chooses integer instance counts per unit, pool and configuration under pool, unit and link constraints. It is exact over the enumerated configurations, and it shipped only after a gate: the same answers as the two-machine sizer, under 10 s for 10 pools, 5 units and 50 configurations, and identical records across solver paths.</p>
<p>Solving two machine types as a graph lets the fleet split: some machines colocated, others paired. On the shipped cases that was 5.6–20% cheaper at 400 requests/s in 5 of 12 price settings, and the same elsewhere.</p>
<h2>What comes out</h2>
<p>A <code>deployment-v2</code> record with every role's machine, split and placement, launch settings per machine, P99 certification by replicated simulation with each instance on its own pool's cost model, and export to NVIDIA Dynamo and llm-d. A mixed layout is always judged against each machine running its own best layout on the same devices.</p>''',
    [(dec("0015", "heterogeneous-deployments"), "Decision 0015: a deployment can span vendors"),
     (dec("0018", "heterogeneous-graph"), "Decision 0018: deployments are graphs"),
     (f"{BLOB}/docs/design/heterogeneous-graph.md", "Design: heterogeneous deployments as a graph"),
     ("https://www.cerebras.ai/blog/gimlet-labs-deploys-ultrafast-inference-cluster-powered-by-nvidia-and-cerebras-into-production", "Cerebras, 16 December 2026")])

article(
    "first-h100-measurements", "First measurements on H100: what held up and what didn't", "2026-12-13",
    "42 vLLM runs on 1× and 4× H100. Rankings held, two planner errors surfaced, and on NVLink the only measured win over vLLM's default came from replicas: 1.70× on Gemma-3-1B.",
    f'''<p class="lead">On 13 December 2026 we ran 42 vLLM runs on 1× and 4× H100 80GB SXM with vLLM 0.32.0, and replayed every request through Lamport's serving simulator. Every run, with its exact flags and results, is in the repository.</p>
<h2>Run order matters</h2>
<p>On the 1-GPU box, the arm that ran first was faster in all three pairs, by 3–7% in TPOT, whichever arm it was. Every comparison therefore ran in both orders, and only differences larger than the order effect count.</p>
<h2>Tensor-parallel size</h2>
{table(["Llama-3.1-8B, 4× H100", "TP1", "TP2", "TP4"], [
    ["Measured mean TPOT", "19.1 ms", "11.9 ms", "8.3–8.5 ms"],
    ["Predicted, steady decode", "11.35 ms", "8.20 ms", "5.94 ms"],
    ["Predicted, serving simulator", "18.0 ms", "12.0 ms", "9.07 ms"],
], num=(1, 2, 3))}
<p>The order is right, and the TP2/TP4 ratio is within 2%. The steady-decode figure leaves out the prompts vLLM prefills inside the same steps, so it reads 30–40% low against this traffic. The serving simulator on the same requests is within −6% to +8% for all four Llama-3.1-8B configurations.</p>
<h2>Replicas against tensor parallelism</h2>
{table(["4× H100, 64 clients", "TP4 (vLLM default)", "DP4 (4 replicas)"], [
    ["Gemma-3-1B", "5.11–5.19 ms, 8,700 tok/s", "<b>3.02–3.03 ms, 12,900 tok/s</b>"],
    ["Llama-3.1-8B", "<b>8.30–8.35 ms, 5,525 tok/s</b>", "9.54–9.58 ms, 4,155 tok/s"],
])}
<p>The cost model chose the winner in both cases, but the split search didn't consider replicas for dense models, so Lamport had recommended PP4 for Gemma-3-1B. We fixed the search: Lamport now plans DP4 there, <strong>1.70× faster per token than vLLM's default</strong>, and keeps TP4 for Llama-3.1-8B. A second error, the engine's step overhead per pipeline stage, was fixed the same week.</p>
<div class="callout"><b>The honest summary.</b> On NVLink GPUs, no plan has yet beaten vLLM's default except by choosing replicas. The predicted gains for PCIe GPUs, larger machines and MoE models are not measured yet, and the 1B model's TPOT is 18–41% optimistic.</div>''',
    [(f"{BLOB}/docs/accuracy.md#measured-on-hardware", "Accuracy statement: measured on hardware"),
     (f"{BLOB}/experiments/hardware/2026-12-13-h100.json", "experiments/hardware/2026-12-13-h100.json"),
     (dec("0012", "dense-replicas-in-search"), "Decision 0012: dense replicas in the search"),
     (dec("0013", "pp-stage-engine-overhead"), "Decision 0013: engine overhead per pipeline stage")])

article(
    "public-calibration", "Calibrating against published benchmarks, and reporting ties", "2026-12-12",
    "Fitting three physical parameters to published vLLM and SGLang runs brings held-out decode error to 5–15% on five of six GPUs. Plans within 10% of each other are reported as ties.",
    f'''<p class="lead">Uncalibrated, Lamport's predicted times are 39–60% too optimistic against 1,116 published GPU measurements. That is fine for comparing options on one machine and useless as a promise. So we fit each machine to what vendors and benchmark projects have already published.</p>
<h2>Three parameters, physically meaningful</h2>
<p>Each public calibration fits a memory efficiency, a collective latency and a host overhead, separately per machine and engine, with a 95% interval on every value. Nothing else is tuned. Held out by benchmark run, vLLM median TPOT error is 5–15% on five of six GPUs, and 29% on MI325X. On a model absent from the fit it is 8–9% on H100 and H200, and 20–37% on B200 and AMD. Against NVIDIA's and AMD's own published numbers, which were never fitted, it is 5–17%, down from 36–55%.</p>
<h2>Ties, not wins</h2>
<p>A planner that reports a 4% win inside a 10% error is guessing. We measured how often Lamport orders two configurations correctly, each predicted by a calibration that never saw that run:</p>
{table(["Predicted gap between two plans", "Ordered correctly"], [
    ["10% or less", "71%"], ["More than 10%", "98.6%"], ["More than 20%", "98.8%"],
], num=(1,))}
<p>So Lamport reports plans within 10% of each other as a tie. Choosing a tensor-parallel size for the most output per GPU under a 20 ms TPOT target, its pick was the best measured choice in 86% of 254 decisions, and missed the target in 7%. Always choosing TP8, the safe rule, gave 56% less output per GPU.</p>
<h2>What it doesn't cover</h2>
<p>Memory-centric accelerators have few public runs, so their calibrations are thin or absent, and TTFT under heavy load is under-predicted. Both are open research problems on this page.</p>''',
    [(f"{BLOB}/docs/accuracy.md", "Accuracy statement"), (f"{BLOB}/docs/design/public-calibration.md", "Design: public calibration"),
     (f"{GH}/tree/main/calibrations/public", "calibrations/public")])

OPEN = [
    (360, "TTFT under load", "Published TTFT under load is under-predicted. Recover the server flags each run used, then price prefill by prompt length."),
    (363, "Which measurement to take next", "Report which calibration parameters a corpus can identify, and choose the next measurement that would identify the rest."),
    (485, "Burst recovery for cached plans", "A plan above its all-miss rate holds only while its cache keeps hitting. Estimate how long it holds, and whether it recovers from a stated burst."),
    (365, "Fleet solve speed", "Break-even and fleet solves take minutes. Profile, then size pools lazily and exactly."),
    (366, "MoE at scale", "Per-layer routing statistics, replica budgets for hot experts, and a floor for all-to-all traffic."),
    (367, "Time-varying load", "Size fleets per time window, carrying cache state across windows."),
    (375, "Weight offload per engine", "Model each engine's weight offloader at its measured read rate, not ideal PCIe streaming."),
]


def fmt_date(d):
    y, m, day = d.split("-")
    return f"{int(day)} {['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][int(m) - 1]} {y}"


def rows(items, rel, summaries=True):
    out = []
    for it in sorted(items, key=lambda x: x["date"], reverse=True):
        href = it.get("href") or f"research/{it['slug']}/"
        href = href if href.startswith("http") else rel + href
        s = f'<span class="s">{it["summary"]}</span>' if summaries else ""
        out.append(f'<li><a href="{href}"><span class="t">{it["title"]}</span><span class="d">{fmt_date(it["date"])}</span>{s}</a></li>')
    return '<ul class="rlist">' + "".join(out) + "</ul>"


def paper_cards(items, rel):
    out = []
    for it in items:
        out.append(f'''<li><a href="{rel}research/{it["slug"]}/"><span class="t">{it["title"]}</span>'''
                   f'''<span class="d">Paper · {fmt_date(it["date"])}</span><span class="s">{it["summary"]}</span></a></li>''')
    return '<ul class="rlist rlist--papers">' + "".join(out) + "</ul>"


def build_papers(items):
    for i, it in enumerate(items):
        path = f"research/{it['slug']}/"
        rel = "../../"
        pdf = f"{it['slug']}.pdf"
        nxt = items[i + 1] if i + 1 < len(items) else None
        pg = '<nav class="pager" aria-label="More papers">'
        if i > 0:
            pg += f'<a href="{rel}research/{items[i - 1]["slug"]}/"><small>Previous paper</small><b>{items[i - 1]["title"]}</b></a>'
        if nxt:
            pg += f'<a class="next" href="{rel}research/{nxt["slug"]}/"><small>Next paper</small><b>{nxt["title"]}</b></a>'
        pg += "</nav>"
        sub = f'<p class="paper__sub">{it["subtitle"]}</p>' if it.get("subtitle") else ""
        body = f'''<article class="article paper"><div class="wrap read">
  <a class="article__back" href="{rel}research/">← Research</a>
  <h1>{it["title"]}</h1>
  {sub}
  <div class="byline"><span>{fmt_date(it["date"])}</span><span>The Lamport team, ZenEdgeX</span><span>Research paper</span><a class="paper__pdf" href="{pdf}">Download PDF</a></div>
  <div class="prose">
{it["body"]}
  </div>
  {pg}
</div></article>'''
        out = SITE / path / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        desc = it["summary"].replace("<", "").replace(">", "")
        out.write_text(page(path, it["title"], desc, body, light=True, here="research/"), encoding="utf-8", newline="\n")


def build_research():
    rel = "../"
    items = papers()
    build_papers(items)
    paper_group = (f'<div class="rgroup"><h2 class="rgroup__t">Papers</h2>{paper_cards(items, rel)}</div>'
                   if items else "")
    open_rows = "".join(
        f'<li><a href="{issue(n)}"><span class="t">{t}</span><span class="d">#{n}</span><span class="s">{s}</span></a></li>' for n, t, s in OPEN)
    body = f'''<section class="phead"><div class="wrap" style="max-width:1020px">
  <span class="eyebrow">Research</span>
  <h1>Research</h1>
  <p class="lede">What we learn building Lamport: what we tried, what we measured, and what didn't work. Every figure links to the decision record, data and code behind it.</p>
</div></section>
<section><div class="wrap" style="max-width:1020px">
  {paper_group}
  <div class="rgroup"><h2 class="rgroup__t">Engineering notes</h2>{rows(ARTICLES, rel)}</div>
  <div class="rgroup"><h2 class="rgroup__t">Announcements</h2>{rows(ANNOUNCEMENTS, rel)}</div>
  <div class="rgroup"><h2 class="rgroup__t">Open problems</h2><ul class="rlist">{open_rows}</ul></div>
  <p class="note" style="margin-top:56px">Want to work on one of these? Every open problem is a GitHub issue with its kill criteria written down before any code. See the {a(f"{GH}/blob/main/CONTRIBUTING.md", "contributing guide")}.</p>
</div></section>'''
    out = SITE / "research" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page("research/", "Research", "Research from the Lamport project: calibration, placement, sizing and mixed-vendor deployments, with the data and code behind every figure.", body, light=True, here="research/"), encoding="utf-8", newline="\n")

    for i, it in enumerate(ARTICLES):
        path = f"research/{it['slug']}/"
        rel = "../../"
        src = "".join(f'<li>{a(h, t)}</li>' for h, t in it["sources"])
        newer = ARTICLES[i - 1] if i > 0 else None
        older = ARTICLES[i + 1] if i + 1 < len(ARTICLES) else None
        pg = '<nav class="pager" aria-label="More research">'
        if older:
            pg += f'<a href="{rel}research/{older["slug"]}/"><small>Older</small><b>{older["title"]}</b></a>'
        if newer:
            pg += f'<a class="next" href="{rel}research/{newer["slug"]}/"><small>Newer</small><b>{newer["title"]}</b></a>'
        pg += "</nav>"
        body = f'''<article class="article"><div class="wrap read">
  <a class="article__back" href="{rel}research/">← Research</a>
  <h1>{it["title"]}</h1>
  <div class="byline"><span>{fmt_date(it["date"])}</span><span>The Lamport team</span><span>{it["tag"]}</span></div>
  <div class="prose">
{it["body"]}
  <div class="sources"><h2>Sources</h2><ul>{src}</ul></div>
  </div>
  {pg}
</div></article>'''
        out = SITE / path / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        desc = it["summary"].replace("<", "").replace(">", "")
        out.write_text(page(path, it["title"], desc, body, light=True, here="research/"), encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------------------- labs
LABS = [
    ("Perch", "LLM serving · evaluation release",
     "Runs beneath unmodified vLLM and lets each GPU serve many models while holding first-token and per-token deadlines.",
     [("perch/", "Overview")]),
    ("Proprio", "Robot inference · technical preview",
     "Runs an unmodified vision-language-action robot policy faster and proves, tick by tick, that the actions are bit-identical to the policy as trained.",
     [("proprio/", "Overview")]),
    ("Atelier Studio", "Chip design · technical preview",
     "Design-space exploration for accelerators, with the architecture and the compiler optimised together for a workload.",
     [("engine/", "Overview"), ("technology/", "Technology"), ("benchmarks/", "Benchmarks"), ("demo/", "Live demo")]),
    ("Sutra NPU IP", "Silicon IP · evaluation preview",
     "A digital in-memory-compute accelerator IP for language and vision models at the edge, with a RISC-V control core.",
     [("ip/", "Overview")]),
]


def build_labs():
    rel = "../"
    cells = []
    for name, meta, blurb, links in LABS:
        ls = "".join(f'<a href="{rel}{p}">{t}</a>' for p, t in links)
        cells.append(f'<div class="lab"><span class="lab__meta">{meta}</span><h2 class="h3">{a(rel + links[0][0], name)}</h2><p>{blurb}</p><div class="lab__links">{ls}</div></div>')
    body = f'''<section class="phead"><div class="wrap">
  <span class="eyebrow">Labs</span>
  <h1>Labs</h1>
  <p class="lede">Earlier and exploratory projects from ZenEdgeX. Our main work is {a(rel + "lamport/", "Lamport")}; these are available for evaluation and design partnerships.</p>
</div></section>
<section style="padding-bottom:80px"><div class="wrap"><div class="grid grid--2">{"".join(cells)}</div>
<p class="note">Interested in one of these? {a(rel + "contact/", "Get in touch")}.</p></div></section>'''
    out = SITE / "labs" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page("labs/", "Labs", "Exploratory projects from ZenEdgeX: Perch, Proprio, Atelier Studio and Sutra NPU IP.", body, here="labs/"), encoding="utf-8", newline="\n")

    # the old projects index now lives at labs/
    redirect = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Labs · ZenEdgeX</title>
<link rel="canonical" href="https://zenedgex.in/labs/"><meta http-equiv="refresh" content="0; url=../labs/">
<meta name="robots" content="noindex"></head><body><p>Moved to <a href="../labs/">Labs</a>.</p></body></html>
'''
    (SITE / "projects" / "index.html").write_text(redirect, encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------------------- home
def build_home():
    rel = ""
    latest = rows(ARTICLES[:5], rel)
    body = f'''<section class="hero">
  <canvas id="zx-attractor" data-system="mark" aria-hidden="true"></canvas>
  <div class="hero__shade" aria-hidden="true"></div>
  <div class="wrap hero__in">
    <span class="eyebrow">Lamport · open source, Apache-2.0</span>
    <h1 class="display">Plan LLM inference before you buy the hardware.</h1>
    <p class="lede">Lamport decides which machine runs what, where every weight and KV byte lives, and how many machines you need. It writes the vLLM or SGLang command, and tells you how far to trust its own numbers.</p>
    <div class="hero__cta">
      <a class="btn btn--primary" href="{GH}">{GITHUB}Get Lamport</a>
      <a class="btn" href="research/">Read the research {ARROW}</a>
    </div>
    <div class="hero__meta"><span><b>Rust</b> core, Python CLI</span><span>GPUs and accelerators</span><span>Exports to <b>Dynamo</b> and <b>llm-d</b></span></div>
  </div>
</section>

<section class="section section--flush"><div class="wrap">
  <p class="statement rv">Most inference fleets are sized by rule of thumb: tensor-parallel over every GPU, weights wherever they fit, one machine type. <span>Lamport replaces the rule with a search that provably keeps the best split, an exact placement of every byte, and a fleet solve across vendors, and then checks itself against published and measured runs.</span></p>
</div></section>

<section class="section"><div class="wrap">
  <div class="section__head"><span class="eyebrow">What it decides</span><div><h2 class="h2">Four decisions, one deterministic solve.</h2></div></div>
  <div class="grid grid--4 rv">
    <div class="cell"><span class="cell__num">01 · Split</span><h3 class="h3">How each machine runs the model</h3><p>Tensor, pipeline, data and expert parallelism, searched with proven lower bounds. The result equals full enumeration.</p><span class="cell__foot">lamport plan</span></div>
    <div class="cell"><span class="cell__num">02 · Placement</span><h3 class="h3">Where every byte lives</h3><p>Weights, experts and KV across HBM, SRAM, host memory and DDR, placed by an exact MILP. Canonical, so the same inputs give the same plan.</p><span class="cell__foot">exact MILP, HiGHS</span></div>
    <div class="cell"><span class="cell__num">03 · Fleet</span><h3 class="h3">How many of which machines</h3><p>Prefill on one vendor, decode on another, links that limit throughput, prefix caches and queues. The cheapest mix at your prices and targets.</p><span class="cell__foot">lamport pd --deployment-graph</span></div>
    <div class="cell"><span class="cell__num">04 · Silicon</span><h3 class="h3">The chip that doesn't exist yet</h3><p>Sweep SRAM, bandwidth, die and stack counts on a hypothetical accelerator and find the cheapest design that meets a latency target.</p><span class="cell__foot">silicon cost model</span></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section__head"><span class="eyebrow">Evidence</span><div><h2 class="h2">Every number is labelled predicted or measured.</h2><p class="lede">Including what didn't work. These come from held-out tests, where the calibration never saw the run it predicts, and from our own hardware.</p></div></div>
  <div class="grid grid--4 rv">
    <div class="stat"><span class="stat__v">5–15<small>%</small></span><span class="stat__k">Median decode error, held out</span><p class="stat__d">vLLM TPOT on five of six calibrated GPUs, against 39–60% uncalibrated. 29% on MI325X.</p></div>
    <div class="stat"><span class="stat__v">98.6<small>%</small></span><span class="stat__k">Plans ordered correctly</span><p class="stat__d">When two are predicted more than 10% apart. Closer than that, Lamport reports a tie.</p></div>
    <div class="stat"><span class="stat__v">1.70<small>×</small></span><span class="stat__k">Measured on 4× H100</span><p class="stat__d">Gemma-3-1B per token against vLLM's default. On Llama-3.1-8B the default was already best, and Lamport kept it.</p></div>
    <div class="stat"><span class="stat__v">14→1<small>%</small></span><span class="stat__k">Missed latency targets</span><p class="stat__d">The robust pick on 484 held-out decisions, against the plan predicted best.</p></div>
  </div>
  <p class="note">Sources: the {a(f"{BLOB}/docs/accuracy.md", "accuracy statement")}, {a("research/first-h100-measurements/", "first H100 measurements")} and {a("research/robust-pick/", "the robust pick")}.</p>
</div></section>

<section class="section"><div class="wrap">
  <div class="section__head"><span class="eyebrow">How it works</span><div><h2 class="h2">From a config file to a launch command you can check.</h2></div></div>
  <ol class="flow rv" style="padding:0;margin:0">
    <li><h3>Describe</h3><p>A Hugging Face config, machine files with sourced figures, and a workload or trace.</p></li>
    <li><h3>Calibrate</h3><p>Fit to published runs, your own measurements, or pooled from similar machines.</p></li>
    <li><h3>Search</h3><p>Exact split search and MILP placement per machine, then the outer fleet solve.</p></li>
    <li><h3>Certify</h3><p>P99 targets by replicated simulation, every instance on its own machine's model.</p></li>
    <li><h3>Launch</h3><p>vLLM or SGLang flags, a deployment record, and exports to Dynamo or llm-d.</p></li>
  </ol>
  <div class="term rv"><div class="term__bar"><i></i><i></i><i></i></div><pre><span class="p">$</span> lamport plan --model models/qwen3-30b-a3b --machine machines/h100x8-nvlink.yaml \\
    --workload workloads/azure-conv-2023.yaml --tpot-target-ms 20 --engine vllm
split: tp=4 dp=2 pp=1 ep=True groups=1
predicted: 4.201 ms/token, 15233 tok/s, 1.01x its split's lower bound (uncalibrated model)
stage 0 time: memory 65%, sync 9%, overhead 6%, head 1%, host 20%
vllm (realisable; verified against vLLM v0.34.0 (62d4bc3c)), 1 x 8 devices:
  vllm serve models/qwen3-30b-a3b --tensor-parallel-size 4 --data-parallel-size 2 --enable-expert-parallel ...

<span class="c"># any number of machine pools and links: the outer solve places prefill, decode and whole requests</span>
<span class="p">$</span> lamport pd --deployment-graph graphs/h100-a100-sn40l.yaml --model models/llama-3.1-8b \\
    --workload workloads/azure-code-2023.yaml --ttft-target-ms 300 --tpot-target-ms 20</pre></div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section__head"><span class="eyebrow">Research</span><div><h2 class="h2">What we tried, and what we measured.</h2></div></div>
  <div class="rv offset">{latest}<p class="note"><a href="research/">All research →</a></p></div>
</div></section>

<section class="section"><div class="wrap">
  <div class="banner rv">
    <div><span class="eyebrow">Hackathon · until 10 January 2027</span>
      <h2 class="h2" style="margin-top:18px">Prove Lamport wrong on your hardware.</h2>
      <p>Nine scored challenges: measure plans against engine defaults, grow the calibration corpus, speed up the planner, or design the cheapest chip that meets a latency target.</p></div>
    <div class="banner__end"><span class="banner__big">₹5,00,000</span><a class="btn btn--primary" href="lamport/hackathon/">Join the hackathon {ARROW}</a></div>
  </div>
</div></section>

<section class="section"><div class="wrap">
  <div class="section__head"><span class="eyebrow">Labs</span><div><h2 class="h2">Also from ZenEdgeX.</h2><p class="lede">Earlier and exploratory work: serving many models per GPU, verified robot inference, accelerator design and edge NPU IP.</p><p style="margin-top:24px"><a class="btn" href="labs/">Visit Labs {ARROW}</a></p></div></div>
</div></section>'''
    html = page("", "ZenEdgeX: Lamport, the LLM inference planner",
                "Lamport, from ZenEdgeX, is an open-source planner for LLM inference on GPUs and accelerators: the split, where every byte lives, how many machines, and the launch command.",
                body, scripts=f'\n<script src="assets/hero.js" defer></script>')
    (SITE / "index.html").write_text(html, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build_research()
    build_labs()
    build_home()
    print(f"built index.html, labs/, research/ and {len(ARTICLES)} articles")
