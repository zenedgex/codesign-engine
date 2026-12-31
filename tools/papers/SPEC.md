# Spec for Lamport research papers (zenedgex.in/research)

Audience: systems and infrastructure engineers and researchers who deploy and size LLM serving.

## What each paper is
A white paper with the structure of a systems research paper. It explains what Lamport does and how its algorithms work, precisely enough to reimplement, with the evidence for each claim.
- Lamport is an open-source (Apache-2.0) LLM deployment planner and sizer: github.com/inferphysics/lamport.
- Voice: "we" / "Lamport", never "I". Short, precise sentences. No hype or marketing words.
- Claims: say what Lamport does and what was measured. Where a method comes from prior work, cite it.
  - Our research found that Lamport's individual methods are mostly known.
  - What we can claim, "to our knowledge", is a specific combination, and only where our notes support it.
  - Never say "novel", "first", "invention" or "breakthrough" without a cited basis.
- Numbers: every number must come from the repo (docs, decision records, CHANGELOG, accuracy statement, experiment results) or a cited paper.
  - Label predictions vs measurements, calibrated vs uncalibrated.
  - Write no number you cannot point to.
- Code claims: verify every statement about Lamport's code against the code itself, in `c:\workspace\lamport-graph` (read only; do not edit or run anything that writes there).

## Output: one HTML fragment, saved to `C:\workspace\codesign-engine\tools\papers\<slug>.html`
The site supplies `<html>`, the page title, the byline and the PDF link. The fragment contains, in order:
1. `<p class="kicker">Lamport research paper · December 2026</p>`
2. `<section class="abstract"><h2>Abstract</h2><p>…150–220 words…</p></section>`
3. Numbered sections: `<h2>1. Introduction</h2>` … with `<h3>1.1 …</h3>` subsections. Required sections:
   - Introduction (problem and contributions as a short list)
   - Background / problem model
   - The method sections
   - Evaluation / evidence
   - Limitations
   - Related work
   - Conclusion
   - `<h2>References</h2>` as `<ol class="refs">` with `<li id="ref-N">`
4. In-text citations as `<a href="#ref-N">[N]</a>`. Repo files are linked to `https://github.com/inferphysics/lamport/blob/main/<path>`.
5. Tables: `<div class="tablewrap"><table>…</table></div>`, with a caption paragraph before each: `<p class="tcap">Table N. …</p>`.
6. Equations: plain HTML (`<code>` or `<span class="eq">`), with no MathJax or scripts.
7. Figures: 4–6 per paper, hand-authored inline SVG:
   ```
   <figure id="fig-N"><svg viewBox="0 0 W H" role="img" aria-label="<the claim>" class="diagram">…</svg>
   <figcaption><b>Figure N.</b> One or two sentences stating what the figure shows.</figcaption></figure>
   ```
   - Draw mechanisms (data flow, the search and its pruning, solver stages, queues, the graph), not boxes with names.
   - Label arrows.
   - Use `currentColor` for strokes and text, so the figure works on light and dark backgrounds.
   - Use exactly one accent colour, `#2f7d6b`, for the one element that carries the point.
   - Fill boxes with `none`, or with `currentColor` at `fill-opacity="0.06"`.
   - Text is 12–13 px in `font-family="Inter, sans-serif"`, with `text-anchor` for alignment. Align to a grid, keep labels short, and put explanations in the caption.
   - Arrowheads: a `<defs><marker id="arr-<slug>-N">` per figure (unique ids across the page), or small polygons.
   - No `<script>`, `<style>`, `<foreignObject>`, images or external fonts inside the SVG.
   - Width about 680–760 px of viewBox.
   - Charts of real data are allowed only with numbers from the repo (draw them as simple bars or lines with axis labels).
8. Length: 4,500–7,000 words of text.

## Facts and sources to use
- Repo design docs: `docs/design/*.md` (`cost-model.md`, `public-calibration.md`, `heterogeneous-graph.md`, `deployment-record.md`, and others).
- Decision records: `docs/decisions/*.md`, especially 0008 MILP solver, 0012 dense replicas, 0013 PP stage overhead, 0014 model-side analysis, 0015/0018 heterogeneous graph, 0017 canonical placement, 0019–0025 prefix caching and sizing, 0021 colocated occupancy, 0022 robust pick, 0023 pooled calibration.
- Other repo sources: `docs/accuracy.md`, `CHANGELOG.md`, `README.md`.
- Code: `crates/lamport-core/src/`, `python/lamport/`.
- Prior-art notes:
  - `C:\workspace\research_notes\Lamport plan search algorithms\`
  - `C:\workspace\research_notes\Lamport plan quality algorithms\`
  - `C:\workspace\research_notes\Lamport planning novelty check\`
  - `C:\workspace\research_notes\Lamport planner gap taxonomy\`
  - `C:\workspace\research_notes\Lamport architecture aware planning\`
  - the reports with the same names in `C:\workspace\reports\`
- Forbidden: anything about customers, partners, outreach, sales, funding or pricing deals. Don't redistribute InferenceMAX/InferenceX raw data (aggregate figures from the accuracy statement are fine).

## Also write
`C:\workspace\codesign-engine\tools\papers\<slug>.json`:
```
{"title": "...", "subtitle": "...", "date": "2026-12-31", "summary": "two sentences for the research index", "words": N}
```

## Reply with
- 3 lines of summary
- a list of every claim you could not verify, and why
