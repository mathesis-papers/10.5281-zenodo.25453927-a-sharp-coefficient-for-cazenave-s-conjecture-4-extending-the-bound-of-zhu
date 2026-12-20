# A sharp coefficient for Cazenave's Conjecture 4 extending the bound of Zhu and Wang

**Authors:** Haobo Ma, Wenlin Zhang

We sharpen Zhu and Wang’s Corollary 2 for Cazenave’s Conjecture 4 (arXiv:2611.03879v1, §7, p. 11, #112951), proved in Cazenave’s Theorem 35 in v2. For a connected simple graph on at least three vertices, the excess of its adjacency spectral radius over its Randić index is at most (μ₂ − 1)/2, where μ₂ is its second-largest Laplacian eigenvalue. Adding two bounds on the squared spectral radius gives the factor 1/2. Stars give equality and complete graphs show optimality.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25453928](https://doi.org/10.5281/zenodo.25453928)
- Concept DOI: [https://doi.org/10.5281/zenodo.25453927](https://doi.org/10.5281/zenodo.25453927)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [op-cazenave2611c4](https://mathesis-omega-research.apps.chrono-ai.fun/papers/op-cazenave2611c4?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A sharp coefficient for Cazenave's Conjecture 4 extending the bound of Zhu and Wang. Mathesis, version 2. https://doi.org/10.5281/zenodo.25453928

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d3e19fff631e9776ff41e554768b76ffc5314f68/D5/S3/Combinatorics/SpectralGraph/CazenaveRandicSpectralBound.lean#L330) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/d3e19fff631e9776ff41e554768b76ffc5314f68/D5/S3/Combinatorics/SpectralGraph/CazenaveRandicSpectralBound.lean#L330) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
