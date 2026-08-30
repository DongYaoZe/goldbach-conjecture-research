# G246 TRACE — signed reciprocal-zeta structure of the Route118 selector

Date: 2026-08-30  
Durable child: `goldbach-g246-260830`  
Logical session: `s_8d8bff341a96351737a44327`

## Setup / protocol

- Started a new durable Local Shell logical session in Goal mode and bound it to `goldbach-g246-260830`.
- Read `00_RESEARCH_PROTOCOL.md` and task packet `tasks/G246.md`.
- Read independently the required project chain: Routes100/109/116/118 and `outputs/G227/RESULT.md`, `outputs/G236/RESULT.md`, `outputs/G241/RESULT.md`, `outputs/G243/RESULT.md`.
- Re-read the zero-free/Perron input at source level from Huang--Li v2, `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, especially Lemma 2 and its contour, together with the independent hostile audit `outputs/G106/RESULT.md`.
- No Lean/lake command. No push. Persistent writes are restricted to `outputs/G246/`.

## Starting exact algebra

Route118/G243 gives
\[
\nu_R=c_R*\mu,\qquad c_R=b_R*h_R,
\]
with
\[
b_R(s)=\mu(s)1_{s\le R},\qquad h_R(h)=1_{P^+(h)\le R},
\]
and therefore
\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s).
\]
Hence `c_R(q)=0` for `2<=q<=R`; the support is `q=1` or `R`-smooth `q` with `rad(q)>R`.

For `Re z>0`, the Dirichlet series is exactly
\[
C_R(z):=\sum_{q\ge1}\frac{c_R(q)}{q^z}
=M_R(z)H_R(z),
\]
where
\[
M_R(z)=\sum_{s\le R}\frac{\mu(s)}{s^z},\qquad
H_R(z)=\prod_{p\le R}(1-p^{-z})^{-1}.
\]
The task is to understand this product before absolute values, especially near `z=1`, and compare its cancellation class with Route118's actual two-sign affine kernel.

## First source-level contour observation

Huang--Li's primary proof factors a coefficient Dirichlet series as `1/zeta(1+s)` times a tame Euler product and shifts Perron into a classical zero-free rectangle. G106 repairs the low-height handling by working with `Z(s)=1/zeta(1+s)`, where `Z(s)=s+O(s^2)` near `s=0`, and obtains errors of shape `poly(log R,loglog N) exp(-c sqrt(log R))`. At `R=exp((loglog N)^3)` this is `O_A(log^{-A}N)` for every fixed `A`.

For G246 this immediately suggests a crucial distinction: `C_R(1)` may be arbitrarily-log small, but derivatives of `C_R` at `1` need not be. The next step is to quantify that derivative structure rather than infer cancellation from the value alone.

## Mellin zero and derivative structure

Let `M(x)=sum_{n<=x}mu(n)`. The same classical zeta zero-free region supplies
\[
M(x)\ll x\exp(-c\sqrt{\log x}).
\]
Partial summation therefore gives, for each fixed `j`,
\[
M_R^{(j)}(1)=\left(\frac1\zeta\right)^{(j)}(1)
+O_j((\log R)^{j+1/2}e^{-c\sqrt{\log R}}).
\]
In particular
\[
M_R(1)=O((\log R)^{1/2}e^{-c\sqrt{\log R}}),
\qquad M_R'(1)=1+O((\log R)^{3/2}e^{-c\sqrt{\log R}}).
\]
Classical Mertens/PNT estimates give
\[
H_R(1)=e^\gamma\log R(1+o(1)),\qquad
\frac{H_R'(1)}{H_R(1)}=-\sum_{p\le R}\frac{\log p}{p-1}=-\log R+O(1).
\]
Hence
\[
C_R(1)=O(\operatorname{poly}(\log R)e^{-c\sqrt{\log R}})=O_A(L^{-A}),
\]
but
\[
\boxed{C_R'(1)=e^\gamma\log R(1+o(1)).}
\]
Thus
\[
\sum_q\frac{c_R(q)}q=C_R(1)=O_A(L^{-A}),
\qquad
\sum_q\frac{c_R(q)\log q}{q}=-C_R'(1)=-e^\gamma\log R(1+o(1)).
\]
Since `c_R(1)=1` and `c_R(q)=0` for `2<=q<=R`, this means the correction band has harmonic mass `-1+o_A(1)` but first logarithmic moment of size `-e^gamma log R`.

A sharper scaling check uses `z=1+u/log R` with fixed complex `u`, `Re u>=0`. Standard PNT partial summation yields
\[
H_R(1+u/\log R)
\sim e^\gamma\log R\,
\Phi(u),
\quad
\Phi(u):=\exp\!\left(\int_0^1\frac{e^{-uv}-1}{v}\,dv\right),
\]
while the Mertens tail gives
\[
M_R(1+u/\log R)=\frac1{\zeta(1+u/\log R)}+o(1/\log R)
=\frac{u}{\log R}+o(1/\log R).
\]
Therefore
\[
\boxed{C_R(1+u/\log R)\to e^\gamma u\Phi(u).}
\]
The limiting profile is nonzero for fixed `u!=0`: reciprocal-zeta smallness is confined to the exact zero frequency, not a Mellin window of width `1/log R`.

### Finite sanity check (evidence only)

A local Python sieve (no persistent file) evaluated the exact finite `M_R,H_R` for `R<=200000`. At `R=200000`,
`C_R(1)=0.000545...`, while `C_R'(1)=21.7313...` and
`C_R'(1)/(e^gamma log R)=0.999605...`. For `u=1`, the measured
`C_R(1+1/logR)=0.803161...` versus scaling prediction `0.803013...`; for `u=i`, the complex ratio to the prediction was `0.99984-0.00036 i`. This is only a sign/constant sanity check, not part of the proof.

## Exact divisor-localization identity: the decisive no-go

The Mellin calculation by itself is misleading for the actual affine kernel because `q` is not tested by a smooth function. Write
\[
y=N-dk.
\]
Then the full signed `q`-sum at fixed `(d,k)` is exactly
\[
\sum_{q\mid y}c_R(q)\mu(y/q)=(c_R*\mu)(y)=\nu_R(y).
\]
More sharply, since `\nu_R(y)=\mu(y)1_{s_R(y)\le R}`,
\[
\boxed{
\sum_{q\mid y,\ q>1}c_R(q)\mu(y/q)
=-\mu(y)1_{s_R(y)>R}.
}
\]
This already identifies the true role of the correction band: it cancels the `q=1` atom exactly on selector-*excluded* `y`, and nowhere else in aggregate.

There is an even stronger termwise support statement. If `s_R(y)<=R` and `q>1` divides `y` with `P^+(q)<=R`, then `rad(q)|s_R(y)<=R`, hence Route118's support rule forces `c_R(q)=0`. Therefore on every selector-admitted squarefree `y`, **the only nonzero divisor term is literally `q=1`**. The correction band cannot cancel it coefficientwise.

Conversely, every nonzero correction coefficient has `rad(q)>R`; if such a `q` divides `y`, then automatically `s_R(y)>R`. So correction coefficients live only on the complement that the selector is designed to annihilate.

Thus before the Type-I/II split,
\[
\sum_qc_R(q)\sum_{dk+qm=N}\mu(d)\mu(m)\log k
=\sum_{dk<N}\mu(d)\log k\,\nu_R(N-dk),
\]
which is exactly a return to the Route116 prime-selector geometry, not a new small object.

After Route118's Type-I deletion, the first additional `q`-oscillation is the moving indicator
\[
1_{\,d/(d,q)>\sqrt{N/q}/L^B},
\]
whose gcd and threshold both jump with the prime factors of `q`. But the divisor-localization obstruction is already present before this cutoff: the actual `q` test is `1_{q|y}\mu(y/q)`, not a smooth Mellin test.

## Primary-source cross-check

Independently extracted Murty--Vatwani, Proposition 3, from cached `literature/murty_vatwani_chowla.pdf` (journal p.115 / PDF p.5). It indeed states a sum over `q<=x^{1/2}/log^B x` with both `max_{a (mod q)}` and `max_{y<=x}` of the Möbius progression sum. This confirms the all-residue/maximal-endpoint input inherited by Route118's Type-I deletion.

## A rigorous smooth-test class

Let `J>=2` be fixed and, after fixing a desired logarithmic error exponent `A`, choose
\[
Q=R\exp(C_{A,J}\log(2R)\log L)=\exp(O_{A,J}(\ell^4)).
\]
The same Rankin tail used in G243, with a polynomial `(log q)^J` absorbed by enlarging `C_{A,J}`, gives
\[
\sum_{q>Q}\frac{|c_R(q)|(1+\log q)^J}{q}\ll_{A,J}L^{-A}.
\]
Also globally
\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2.
\]

Let `G` be `C^J` on `[0,log Q/L]`, with bounded derivatives, and suppose
\[
G^{(r)}(0)=0\quad(1\le r<J).
\]
Taylor's theorem gives, uniformly for `q<=Q`,
\[
G(\log q/L)=G(0)+O_G((\log q/L)^J).
\]
Consequently
\[
\boxed{
\sum_{q\le Q}\frac{c_R(q)}qG\!\left(\frac{\log q}{L}\right)
=G(0)C_R(1)
+O_G\!\left(\frac{(\log Q)^J(\log R)^2}{L^J}\right)
+O_{A,G}(L^{-A}).
}
\]
Since `log Q=O(ell^4)` and `log R=ell^3`, choosing `J>A+1` makes the right side `O_{A,G}(L^{-A})`. Thus **high-order-flat harmonic test functions form a genuine arbitrary-log cancellation class.**

For a general `C^2` test there is a sharper first-order expansion
\[
\sum_{q\le Q}\frac{c_R(q)}qG\!\left(\frac{\log q}{L}\right)
=G(0)C_R(1)-\frac{G'(0)}L C_R'(1)
+O_G\!\left(\frac{(\log Q)^2(\log R)^2}{L^2}\right)
+O_A(L^{-A}),
\]
so
\[
\boxed{
=-e^\gamma G'(0)\frac{\log R}{L}(1+o(1))
+O_G(\ell^{14}/L^2)+O_A(L^{-A}).
}
\]
Hence the first nonconstant Mellin mode already loses arbitrary-log cancellation. Multiplying by a natural macroscopic scale `N`, the linear response is `N log R/L`, which is larger than the theorem target `N/L` by a factor `log R`.

This smooth-test lemma cannot simply be inserted into Route118: its actual fixed-target kernel is not a function of `log q/L` with bounded derivatives. At fixed `(d,k)` it is the divisor spike `1_{q|N-dk}mu((N-dk)/q)`, and after the Type-I deletion it is additionally multiplied by the moving gcd-threshold indicator. Replacing it by a constant or smooth profile would require a new theorem, precisely as the task warning requires.

## Reciprocity / hyperbola / Poisson attempt

The natural hyperbola variable is `qm=y=N-dk`. Keeping both signs and swapping the `q,m` sums does not produce a new average: it evaluates exactly to
\[
(c_R*\mu)(y)=\nu_R(y).
\]
This exact divisor convolution is stronger than applying Poisson or Mellin to an interval in `q`: there is no free interval once `(d,k,y)` is fixed, only the divisors `q|y`. Any Dirichlet-hyperbola split of `qm=y` partitions this identity; after reassembly it returns the same selector projection. On `s_R(y)<=R`, every `q>1` correction term is zero individually, so no hyperbola partition can manufacture same-`y` cancellation with `q=1`.

Additive reciprocity/Poisson becomes potentially meaningful only after opening a different variable and averaging over many targets/residues; for the present fixed target it does not erase the second Möbius sign. This is the same geometric obstruction emphasized independently in Route117/G238, now sharpened by the selector support identity.

## Finalization

`RESULT.md` was written with the proved Mellin lemmas, the exact selector-projection identity, smooth-test class, Type-II comparison, source ledger, and explicit OPEN classification for Goldbach.

Final SHA-256 of `outputs/G246/RESULT.md` before durable completion:

`4e5c7f0df34d74d821db2b30dbc03b5cf92705031d7973fd50eb6815caa975c0`

Output-scope check: `outputs/G246/` contains exactly `TRACE.md` and `RESULT.md`. No Lean/lake command and no push were used.

The first `child-complete` call was blocked by stale spawn attempt `spawn_0df9dd1efa164d91` in `RECONCILE_REQUIRED`. Read-only `child-spawn-reconcile` correctly refused to replay an ambiguous send. The durable task record was then independently checked to be bound to this exact logical session `s_8d8bff341a96351737a44327`; following the already-established G244 recovery pattern, only the stale LWS spawn fence was terminalized as `COMPLETED`, with metadata `prompt_replayed=false`, `reconcile_source=bound-durable-session-current-child-execution`, and the RESULT hash. No browser mutation or prompt replay occurred.

Final LWS completion succeeded:

- durable task status: `completed`
- completion ref: `sha256:4e5c7f0df34d74d821db2b30dbc03b5cf92705031d7973fd50eb6815caa975c0`
- generation: `0`
- protocol revision: `1`
