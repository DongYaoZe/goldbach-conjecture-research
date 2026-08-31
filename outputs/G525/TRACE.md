# G525 TRACE — hostile primary-source audit of MPSSh Theorem 6.1 on the G489 tensor cell

Date: 2026-08-31  
Durable child: `goldbach-g525-260831`  
Logical session: `s_52b30680812a568b27d6c4b2`  
Active run: `r_700cc06b044e1134fb1588ed`

## Scope and discipline

Task: independently reopen Macourt–Petridis–Shkredov–Shparlinski (2020), Theorem 6.1, and hostilely audit every hypothesis used by G510 in its application to the G489 full-residual tensor–CRT component. The specific question is whether the strict numerical deletion line

\[
68\beta+69\rho<39
\]

survives verbatim once ordering, size, coefficient, inverse-interval energy, `p^{o(1)}`, zero/nonunit, fixed-numerator, and residue-restoration issues are restored.

Write restriction obeyed: all G525-created project files are under `outputs/G525`. No Lean/lake command was run. No push was performed.

## T01 — durable setup

Created Local Shell logical session `s_52b30680812a568b27d6c4b2`, started a Goal plan, and bound it from the LWS repository by

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g525-260831 --session-id s_52b30680812a568b27d6c4b2
```

Binding succeeded.

## T02 — project inputs

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G525.md`;
- `outputs/G489/RESULT.md` and relevant TRACE passages for the tensor–CRT map, exact residue restoration, Route200 deficit, zero/material-frequency and exceptional-`p` bookkeeping;
- `outputs/G510/RESULT.md` only as the claim under hostile audit, not as authority for the primary theorem.

The inherited G489 geometry is

\[
\frac9{16}<\beta<\frac7{12},\qquad
0\le\rho\le 2\beta-1,
\]

\[
p\asymp N^{1/2-\rho}\quad\text{prime},\qquad
r\asymp N^\rho,
\]

and each Type-III variable has scale

\[
T=N^{\beta/3+o(1)}.
\]

After splitting each variable by its residue modulo `r`, the quotient intervals have common scale

\[
K=\frac Tr=N^{\beta/3-\rho+o(1)}.
\]

The inherited direct Route200 power deficit is

\[
\Delta_{200}(\beta)=\frac{16\beta-9}{24}.
\]

## T03 — primary MPSSh source acquired independently

Fetched the arXiv primary source for

Simon Macourt, Giorgis Petridis, Ilya D. Shkredov, Igor E. Shparlinski, *Bounds of Trilinear and Trinomial Exponential Sums*, arXiv:2003.03493 / SIAM J. Discrete Math. 34 (2020), 2124–2136.

The arXiv e-print endpoint returned a gzip-compressed single TeX source. It was decompressed task-locally to

`outputs/G525/sources/mpssh_2003.03493.tex`.

Primary source SHA-256:

`F8538608572F63747B9A7216638D491F65AB8728119381ABF9BDC70A2FF58FA0`.

The downloaded compressed payload is retained under `outputs/G525/sources/2003.03493.tar` as acquisition provenance; despite the filename it is the arXiv gzip payload.

## T04 — exact MPSSh definitions and coefficient interface

Primary TeX lines 312–350 define

\[
S(\mathcal X,\mathcal Y,\mathcal Z;\alpha,\beta,\gamma)
=\sum_{x\in\mathcal X}\sum_{y\in\mathcal Y}\sum_{z\in\mathcal Z}
\alpha_x\beta_y\gamma_z e_p(xyz),
\]

for arbitrary sets `X,Y,Z subset F_p`, with complex unary weights satisfying

\[
|\alpha_x|,|\beta_y|,|\gamma_z|\le1.
\]

Therefore the G489 fixed Route200 unary coefficients are exactly in the written coefficient class after residue restriction. No positivity, smoothness, real-valuedness, character structure, or coefficient averaging is required.

## T05 — exact Theorem 6.1 statement; no hidden ordering

Primary TeX lines 812–829 state Theorem 6.1. Its `S` part is:

for any sets and bounded complex unary weights as above, **if only**

\[
Y\le p^{1/2},
\]

then

\[
\boxed{
|S|
\lesssim
p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}E^\times(\mathcal Z)^{1/8}.
}
\tag{T5.1}
\]

The paper defines `A\lesssim B` as

\[
A\le p^{o(1)}B\qquad(p\to\infty).
\]

Hostile ordering check: the source does **not** state `X>=Y>=Z` in Theorem 6.1. Such ordering appears in the introduction only for older Petridis–Shparlinski/Macourt/Shkredov bounds. Importing that older hypothesis into (T5.1) would be a source-reading error.

The proof of (T5.1) uses Theorem 4.3 on `D^\times(Y)`, whose hypothesis is exactly `Y<=p^(1/2)`, explaining the written theorem condition. There is no omitted `X` or `Z` size restriction in the theorem statement.

## T06 — exact G489 prime-field set map

On primitive support, G489 has

\[
d=a+rx,\qquad \ell=b+ry,\qquad k=c+rz
\]

for reduced residue classes `a,b,c mod r`. The `r`-part of the CRT phase is constant on the residue triple. Modulo the giant prime `p`, G489 gives

\[
e_p\!\left(
A\,\overline{(x+c_a)(y+c_b)(z+c_c)}
\right),
\qquad
A=K_{\rm freq}\,\bar r^{\,4}\pmod p,
\]

where `K_freq` is the fixed material-frequency numerator for that sum.

Define

\[
\mathcal X_a=A\{(x+c_a)^{-1}:x\in I_a\},
\]

and define `Y_b,Z_c` analogously without the leading scalar `A`. If `A` is nonzero modulo `p`, multiplication by `A` is a bijection of `F_p`, so the phase becomes literally `e_p(XYZ)`. Absorbing the fixed numerator in the `X` set is especially convenient because the MPSSh energy term remains on the unscaled `Z` set.

The original unary coefficient at `d=a+rx` is transferred to the unique point `A(x+c_a)^(-1)`. Because each quotient interval has length `<p`, this map is injective. Thus the transformed coefficient remains an arbitrary complex unary weight bounded by one, exactly as required by (T5.1).

## T07 — zero and nonunit audit

The inverse map requires `x+c_a !=0 mod p`. On the G489 primitive Type-III support, `p` is coprime to `d ell k`, so all three denominators are units modulo `p`.

There is also a simple size backstop in the G525 polygon: `d,ell,k asymp N^(beta/3)` while `p asymp N^(1/2-rho)`, and throughout the certified polygon the former exponent is much smaller. Thus a positive Type-III variable cannot equal a positive multiple of `p`.

Modulo `r`, nonreduced residue classes are absent on `(d ell k,r)=1`; only reduced classes are summed. This deletes terms rather than creating a family-size loss.

The theorem itself permits arbitrary subsets of `F_p`, but the inverse-interval energy input below is stated for nonzero intervals. The primitive support supplies exactly that condition.

## T08 — fixed numerator zero sector

For a nonzero material frequency and `p not dividing K_freq`, the fixed numerator `A` in T06 is a nonzero field element and is legally absorbed by a dilation of one theorem set.

G489 separately isolates `p | K_freq`. In the Route200 notation `K_freq=Nh`; the material-frequency length is shorter than the giant prime, hence `p|h` cannot occur for nonzero `h`. Therefore `p|K_freq` forces `p|N`.

For fixed adversarial `N`, there are only `O(1)` giant prime divisors `p|N`. G489 restores this sector absolutely at

\[
N^{\beta+\rho+o(1)}
\le N^{3\beta-1+o(1)}.
\]

In the new polygon `beta<39/68`, this is

\[
N^{49/68+o(1)},
\]

strictly power-negligible at the parent scale. Hence the zero-numerator sector is not silently put into MPSSh.

The `h=0` / principal Poisson component is also inherited unchanged from G489 and is not claimed to be deleted by Theorem 6.1.

## T09 — primary arbitrary-position interval-energy theorem

The key independent check was the energy estimate, because G510 needs it for translated quotient intervals.

Reopened the cached primary Bourgain–Garaev source

`outputs/G418/sources/bourgain_garaev_1211.4184.ungz`

SHA-256

`47E6937D6B75D7ED5A0652929AF65A87D37D9F667B67939A097C58CC95D76B82`.

Its Lemma `multEnergyTwoInt` explicitly says:

for **two intervals in arbitrary position** `I1,I2 subset F_p^*` satisfying

\[
|I_1||I_2|<p,
\]

the number of solutions

\[
xy=zt,
\qquad (x,z)\in I_1^2,
\quad (y,t)\in I_2^2
\]

is at most

\[
(|I_1||I_2|)^{1+o(1)}.
\]

The source explicitly attributes this arbitrary-position form to Ayyad–Cochrane–Zheng. Its later comment that the authors themselves only need one interval starting at the origin is not a restriction on the lemma statement.

Putting `I1=I2=J`, `|J|=K`, gives

\[
E^\times(J)\le K^{2+o(1)}
\]

whenever `K^2<p`.

## T10 — inversion preserves multiplicative energy exactly

For every `J subset F_p^*`, inversion is a bijection and

\[
a^{-1}b^{-1}=c^{-1}d^{-1}
\iff
ab=cd.
\]

Hence

\[
\boxed{E^\times(J^{-1})=E^\times(J).}
\tag{T10.1}
\]

This is exact, with no constant or `p^{o(1)}` loss.

The G489 theorem set is exactly the inverse of a translated quotient interval `J=I+c`. Bourgain–Garaev's interval lemma is uniform in the interval position, so the translation costs nothing. A cyclic wrap can alternatively be split into at most two ordinary pieces; no positive power is at stake. On the primitive actual support the translated interval contains no zero element.

## T11 — size conditions are automatic on the post-wall polygon

For the G489 block

\[
K=N^{\beta/3-\rho+o(1)},
\qquad
p=N^{1/2-\rho+o(1)}.
\]

Both the MPSSh condition `K<=sqrt(p)` and the Bourgain–Garaev energy condition `K^2<p` reduce at exponent level to

\[
\rho\ge \frac{2\beta}{3}-\frac12.
\]

For every `beta<3/4`, the right side is negative. Since G489 has `rho>=0`, both conditions hold with a fixed positive power margin throughout the entire inherited range `beta<7/12`, and a fortiori throughout G525's smaller polygon.

Thus neither condition adds a new boundary to G510's line.

## T12 — per-block MPSSh saving

Each residue-class quotient interval has length `K+O(1)`. In the new polygon `K=N^c` for a fixed `c>0`, so all nonempty blocks have cardinalities comparable to `K` uniformly.

Apply (T5.1) with all three theorem-set sizes `asymp K` and use (T10.1) plus T09:

\[
|S_{a,b,c}|
\le
p^{1/4+o(1)}K^{3/4}K^{21/26}K^{1/2}K^{1/4+o(1)}.
\]

Since

\[
\frac34+\frac{21}{26}+\frac12+\frac14
=\frac{30}{13},
\]

\[
\boxed{
|S_{a,b,c}|
\le p^{1/4+o(1)}K^{30/13}.
}
\tag{T12.1}
\]

Relative to the block volume `K^3`, the factor is

\[
\boxed{
p^{1/4+o(1)}K^{-9/13}.}
\tag{T12.2}
\]

This reproduces G510 independently from the primary theorem.

## T13 — actual-volume residue restoration

A hostile restoration cannot multiply a worst-block bound by `r^3`.

For one original interval of length `asymp T`, splitting by residues modulo `r` produces quotient intervals whose lengths differ by at most one and whose total actual cardinality is the original primitive cardinality, at most `O(T)`. Write these lengths `X_a,Y_b,Z_c`.

Because all nonempty lengths are uniformly `asymp K`, the theorem/energy calculation gives the same relative factor

\[
F=p^{1/4+o(1)}K^{-9/13}
\]

on every nonempty residue triple, up to absolute factors. Therefore

\[
\sum_{a,b,c}|S_{a,b,c}|
\ll
F\sum_{a,b,c}X_aY_bZ_c
=F\Bigl(\sum_aX_a\Bigr)
   \Bigl(\sum_bY_b\Bigr)
   \Bigl(\sum_cZ_c\Bigr)
\ll FT^3.
\]

Thus full residue restoration has **no positive power of `r`**. Restricting to reduced residue classes only reduces the three totals. This verifies G510's actual-volume argument independently.

## T14 — `p^{o(1)}` and strict margins

MPSSh defines `lesssim` by a `p^{o(1)}` loss. The interval energy input contributes another `K^{o(1)}`, which is also `p^{o(1)}` here because `K` and `p` are fixed powers of the common parameter `N`.

Moreover `p=N^{1/2-rho+o(1)}` with exponent bounded away from zero in the polygon, so all such factors are `N^{o(1)}`.

Consequently:

- any **fixed positive power surplus** absorbs the source losses for sufficiently large fixed-adversarial targets;
- equality on the numerical boundary cannot be claimed;
- an `N`-dependent approach to the boundary with vanishing margin is not certified by this argument.

Therefore the theorem-facing region must be open/strict.

## T15 — exponent ledger

From (T12.2), the prime-field theorem supplies the `N`-power saving

\[
\begin{aligned}
g(\beta,\rho)
&=\frac9{13}\left(\frac\beta3-\rho\right)
-rac14\left(\frac12-\rho\right)\\
&=\boxed{
\frac{3\beta}{13}-\frac18-rac{23\rho}{52}}.
\end{aligned}
\tag{T15.1}
\]

Against the inherited direct Route200 deficit

\[
\Delta_{200}=\frac{16\beta-9}{24},
\]

one gets

\[
g-\Delta_{200}
=rac14-rac{17\beta}{39}-rac{23\rho}{52}.
\tag{T15.2}
\]

Multiplying by `156`, strict positivity is exactly

\[
\boxed{68\beta+69\rho<39.}
\tag{T15.3}
\]

No theorem-hypothesis correction changes these coefficients.

`outputs/G525/polygon_check.py` verifies the rational arithmetic exactly; `polygon_check.txt` records `PASS`.

## T16 — maximal strict numerical polygon within G489 anatomy

Intersect (T15.3) with the inherited G489 range

\[
9/16<\beta<7/12,
\qquad
0\le\rho\le2\beta-1.
\]

The new line implies

\[
\beta<39/68<7/12.
\]

Also, throughout `beta>9/16`, its `rho` ceiling is already below `2beta-1` (the two ceilings cross at `beta=54/103<9/16`). Hence the maximal strict polygon certified by this exact MPSSh+energy+Route200 chain is equivalently

\[
\boxed{
\frac9{16}<\beta<\frac{39}{68},
\qquad
0\le\rho<\frac{39-68\beta}{69}.
}
\tag{T16.1}
\]

This is a component polygon, not a theorem for every Route213 residual cell.

Boundary data:

\[
\frac{39}{68}-\frac9{16}=rac3{272},
\qquad
\rho<\frac1{92}\quad\text{at }\beta=9/16.
\]

The exact wall `beta=9/16` is outside the inherited strict post-wall range, but these boundary values are useful for orientation.

## T17 — witness

For

\[
\beta=113/200,\qquad \rho=1/200,
\]

\[
68\beta+69\rho=7753/200<39.
\]

Further,

\[
K=N^{11/60+o(1)},\qquad p=N^{99/200+o(1)},
\]

\[
g=33/10400,\qquad
\Delta_{200}=1/600,
\]

and

\[
\boxed{g-\Delta_{200}=47/31200>0.}
\]

Thus the G510 concrete post-wall witness survives the full primary-source audit unchanged. The `N^{o(1)}` losses can, for sufficiently large `N`, consume for example half the fixed surplus while leaving a positive power.

## T18 — classification before final verification

- MPSSh Theorem 6.1 `S` statement: **primary-source verified**.
- arbitrary bounded complex unary weights: **verified exactly**.
- hidden `X>=Y>=Z` requirement: **refuted; absent from Theorem 6.1**.
- required `Y<=sqrt(p)`: **verified and automatic in G489 range**.
- inverse translated interval is a legal arbitrary theorem set: **verified**.
- translated interval multiplicative energy `K^{2+o(1)}` for `K^2<p`: **primary-source verified for arbitrary interval position**.
- inversion preserves multiplicative energy: **proved exact**.
- fixed nonzero numerator: **legally absorbed by a dilation of one arbitrary theorem set**.
- zero numerator `p|Nh`: **not put into theorem; inherited exceptional sector remains power-negligible**.
- nonunit classes: **excluded by primitive support; no family loss**.
- actual-volume residue restoration: **verified; no `r^c` cost**.
- `p^{o(1)}` at a strict fixed margin: **harmless; equality boundary not certified**.
- line `68 beta+69 rho<39`: **survives unchanged**.
- polygon (T16.1): **maximal strict numerical component polygon supplied by this exact audited chain**.
- Goldbach conjecture: **open**.

## T19 — freeze, hash and scope validation

Re-ran `polygon_check.py`; exact rational checker returned `PASS`.

Froze `outputs/G525/RESULT.md` read-only before durable completion. Final RESULT SHA-256:

`6fb67ee1a7427b9e3579793aa82cef73889c23f29f032d4409787d18393cbe8e`

Wrote the same digest to `outputs/G525/RESULT.sha256`. Scoped `git status --short -- outputs/G525` reports only the new G525 output directory. All task-created project files are inside `outputs/G525`; no shared synthesis/source file was edited. No Lean/lake command was run and no push was performed.

Durable completion verified: `goldbach-g525-260831` returned `completed`, generation 0, with completion reference `outputs/G525/RESULT.md#sha256=6fb67ee1a7427b9e3579793aa82cef73889c23f29f032d4409787d18393cbe8e`.
