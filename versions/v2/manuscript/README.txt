A sharp coefficient for Cazenave's Conjecture 4 extending the bound of Zhu and Wang

Run tectonic note.tex with Tectonic 0.17.0 or pdflatex note.tex twice.
The bibliography is included. The note is licensed under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/).

The written proof bounds λ₁ − R by (d₂ − 1)/2, where d₂ is the second-largest degree, and characterizes equality. The Lean declaration CazenaveRandicSpectralBound.result proves the original inequality λ₁ ≤ R + μ₂ for connected simple graphs of order at least two.
https://github.com/the-omega-institute/trureturing/blob/d3e19fff631e9776ff41e554768b76ffc5314f68/D5/S3/Combinatorics/SpectralGraph/CazenaveRandicSpectralBound.lean#L330

Run python3 check_graphs.py with Python 3.9 or later. It enumerates all
connected labeled simple graphs of orders 2 through 5. For stars it checks
the adjacency cubic and inertia, the shifted Laplacian inertia and all
degree products. For other cliques it verifies the exact extremal eigenvalues
and Randić sum. For every remaining graph it rounds the largest adjacency
eigenvalue up and each edge contribution down on a grid of mesh 10^-6,
using rational congruence elimination and integer square roots. These bounds
certify strictness in the first step of (1). The negative index of L − dI
is at most n − 2, certifying the second step. Here d is the second-largest
degree. At order two only the original bound applies.

Order | Connected labeled graphs | Stars (including K2) | Other cliques | Remaining
2 | 1 | 1 | 0 | 0
3 | 4 | 3 | 1 | 0
4 | 38 | 4 | 1 | 33
5 | 728 | 5 | 1 | 722
