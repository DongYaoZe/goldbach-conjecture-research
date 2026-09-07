# G1001 TRACE — sub-quarter matched short-k theorem

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N`
Durable child: `goldbach-g1001-260901`
Logical session: `s_7b90184271c6b366118a93ea`
Write boundary: only `outputs/G1001/`

No target averaging. No Lean/lake. No push. Physical one-count and Möbius/kappa/root-number/character chronology are preserved. No sign is reused after a positive estimate erases it.

## T00 — protocol and task gate

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G1001.md`, SHA-256 `217dbe23b2264f6d260e9f9a8d174aae855cf0dfac1fe2a099d78e25c81c2999`.

G1001 is not STRICT BLIND. The task asks for a fixed-target sub-quarter theorem below the G940 Burgess frontier, using the literal target-sharing / primitive-g / one-count structure if possible. If no H4 deletion is obtained, the required output is the sharpest exact obstruction and the minimal successor theorem.

Durable registry resolution and bind:

`goldbach-g1001-260901 -> s_7b90184271c6b366118a93ea`.

## T01 — frozen ancestry and exact surviving object

Frozen/hash-valid project inputs inspected positively include:

```text
819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6  outputs/G940/RESULT.md
832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364  outputs/G939/RESULT.md
da47476aa79479a1a636dd8f1301d6644390e188a7a982b18ec433f57acbda96  outputs/G942/RESULT.md
21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258  outputs/G732/RESULT.md
c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371  outputs/G716/RESULT.md
4457b530d2100cf819a05977a25ee4788c8ec63bafa3cd876517f150b30513cf  outputs/G880/RESULT.md
daba698144cbe8e2f99c45f6ecbf3543fea71779c2adb90b1b09aa8c2db8c849  synthesis/PARENT_ROUTE_422_H4_wave36_compressed_frontier.md
```

G940 proves, for every fixed `eta>0`, arbitrary-log deletion of every legal matched actual-conductor physical factor cell with

\[
K\ge q_*^{1/4+\eta}.
\]

The exact G939/G940 residue cell is a literal physical sum

\[
S_A(K;m)
:=
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right),
\tag{T01.1}
\]

with `m=g_h M_h(v,x)` and

\[
\log\frac{k^2}{m}=\log\frac{k}{E_{\rm phys}}.
\tag{T01.2}
\]

The normalized variation bound is

\[
\|A\|_\infty+
\int|A'(t)|dt
\ll
K^{-\beta_*}(1+\log K)(\log N)^{C_F},
\tag{T01.3}
\]

for the physical weight

\[
A(k)=(\log k)k^{-\beta_*}F(\log(k^2/m)).
\]

The same-seminorm absolute envelope has size

\[
K^{1-\beta_*}(1+\log K)(\log N)^{C_F}.
\tag{T01.4}
\]

G942 moves one step earlier, before the third `v` contour, and leaves the joint packet

\[
\sum_v \mu(v)\chi_*(v)
\int \cdots
\sum_k\chi_*(k)(\log k)k^{-\beta_*}F(\cdots),
\tag{T01.5}
\]

with all target-sharing, affine, ratio, endpoint, primitive-g and one-count data still literal. Thus any genuine factor-coupled successor must act before positivity on (T01.5), not on a fabricated independent character ensemble.

**Classification:** frozen exact/proved project input.

## T02 — exceptional scale input

Put

\[
\mathcal L:=\log N,
\qquad
\ell:=\log\mathcal L=\log\log N,
\qquad
q:=q_*,
\qquad
\delta_*:=1-\beta_*.
\]

The synchronized H4 exceptional scale used by G732/G735/G940 gives

\[
\boxed{
\delta_*\ll_A \mathcal L^{-73/100},
\qquad
\log q\le \mathcal L^{1/2}+O_A(\ell^4).
}
\tag{T02.1}
\]

G882/G940 also give the ineffective but asymptotically sufficient lower bound

\[
\boxed{q\gg_{A,C}\mathcal L^C\quad\text{for every fixed }C>0.}
\tag{T02.2}
\]

In particular `q -> infinity` and

\[
\delta_*\log q
\ll_A
\mathcal L^{-23/100}+o(1)
\to0.
\tag{T02.3}
\]

The primitive real exceptional character has order two and conductor

\[
q=q_2q_o,
\qquad q_2\in\{1,4,8\},
\qquad q_o\text{ odd squarefree},
\tag{T02.4}
\]

by frozen G940.

## T03 — direct primary source: Granville–Soundararajan

Primary source saved locally:

`outputs/G1001/sources/granville_soundararajan_1501.01804v2.pdf`

SHA-256:

`2b55c864541a4df336ccaae69e76b34b0c0d8ff1c09119c5c08e99a920954bd0`.

Direct inspection of Andrew Granville and Kannan Soundararajan, *Large character sums: Burgess's theorem and zeros of L-functions*, arXiv:1501.01804v2, gives Theorem 1.4:

Let `chi mod q` be primitive of order `k`; let

\[
\exp(\sqrt{\log q})\le x\le\sqrt q,
\qquad
|S(x,\chi)|=x/\mathcal N,
\qquad
1\le\mathcal N\le(\log x)^{1/100}.
\]

For every parameter

\[
\frac12\log x\ge \mathcal M\ge(c\mathcal N)^{2k^2},
\]

the disk

\[
\boxed{
|s-1|<
\frac{\mathcal M\log q}{(\log x)^2}
}
\tag{T03.1}
\]

contains at least `mathcal M/400` zeros of `L(s,chi)`, counted with multiplicity.

For the H4 exceptional character `k=2`, the lower threshold is

\[
\boxed{\mathcal M\ge(c\mathcal N)^8.}
\tag{T03.2}
\]

The current arXiv record was checked on 2026-09-01: arXiv lists v2 as its latest version; no later arXiv revision or withdrawal is displayed.

**Classification:** primary-source literature input.

## T04 — direct primary source: explicit Deuring–Heilbronn

Directly inspected current cached primary source:

`outputs/G784/sources/benli_src/main-arxiv-v3.tex`

SHA-256:

`01059a1a6baadf97f740f2dfdf5651b4add5a796f35c38ac7484ebdad4b4012f`.

Benli–Goel–Twiss–Zaman, arXiv:2410.06082v3, Corollary 1.1 states, with

\[
c_1=10,\quad c_2=1,\quad c_3=107,\quad c_4=1/16,
\]
that if the modulus family contains a real zero `beta_*` sufficiently near one, then every other zero `rho=beta+i gamma` with `|gamma|<=T` satisfies

\[
\beta<1-
\frac{
\log\!\left(
\dfrac{1/16}{(1-\beta_*)(10\log q+\log T+107)}
\right)
}{10\log q+\log T+107}.
\tag{T04.1}
\]

Take `T=4`. Since (T02.3) holds and `log q -> infinity`, the numerator obeys

\[
\begin{aligned}
\log\frac{1}{16\delta_*(10\log q+O(1))}
&\ge
\frac{23}{100}\ell-O_A(\log\ell+1)
\\
&\gg_A \ell.
\end{aligned}
\tag{T04.2}
\]

Therefore there is a fixed `c_DH>0` such that, for all sufficiently large target `N`, every zero of `L(s,chi_*)` other than `beta_*` with `|Im rho|<=4` satisfies

\[
\boxed{
1-\Re\rho
\ge
c_{DH}\frac{\ell}{\log q}.
}
\tag{T04.3}
\]

Equivalently, the disk

\[
\boxed{
|s-1|<
\frac{c_{DH}}{2}\frac{\ell}{\log q}
}
\tag{T04.4}
\]

contains at most the single simple exceptional zero `beta_*`.

This is a same-`L`-function application: every other zero of `L(s,chi_*)` is also an “other zero” in the explicit Deuring–Heilbronn family.

The current arXiv status had already been rechecked in the H4 source-audit chain: v3, revised 2026-01-08, with no later arXiv correction/withdrawal found at the G1001 check time.

**Classification:** primary-source literature + proved H4 scale attachment.

## T05 — new proved sub-quarter exceptional-character theorem

Fix constants

\[
0<\theta_0<\theta_1<\frac14.
\tag{T05.1}
\]

Let

\[
q^{\theta_0}\le x\le q^{\theta_1}.
\tag{T05.2}
\]

For sufficiently large `q`, this interval lies inside the Granville–Soundararajan source range

\[
\exp(\sqrt{\log q})\le x\le\sqrt q.
\]

Suppose first that

\[
|S(x,\chi_*)|=x/\mathcal N
\]

with

\[
\mathcal N\le c_0\ell^{1/8},
\tag{T05.3}
\]

where `c_0>0` will be chosen small depending only on `theta_0` and the absolute source constants. Choose

\[
\mathcal M=a\ell,
\tag{T05.4}
\]

with `a>0` sufficiently small that

\[
\frac{a}{\theta_0^2}<\frac{c_{DH}}{4}.
\tag{T05.5}
\]

After shrinking `c_0`, (T05.3) gives

\[
(c\mathcal N)^8\le \mathcal M.
\tag{T05.6}
\]

For large `q`, also

\[
\mathcal M\le\frac12\log x
\]

and

\[
\mathcal N\le(\log x)^{1/100}.
\]

Thus Granville–Soundararajan Theorem 1.4 applies and forces at least

\[
\mathcal M/400\asymp\ell
\]

zeros into the disk of radius

\[
\begin{aligned}
r_{GS}
&=
\frac{\mathcal M\log q}{(\log x)^2}
\\
&\le
\frac{a\ell}{\theta_0^2\log q}
<
\frac{c_{DH}}4\frac{\ell}{\log q}.
\end{aligned}
\tag{T05.7}
\]

But (T04.4) says a larger disk of radius `(c_DH/2) ell/log q` contains at most the one simple zero `beta_*`. For large `N`, `mathcal M/400>1`. Contradiction.

If instead the amplitude parameter already exceeds `(log x)^{1/100}`, then the trivial translation

\[
|S(x,\chi_*)|<x(\log x)^{-1/100}
\]

is stronger than the desired conclusion. Hence uniformly throughout (T05.2),

\[
\boxed{
\left|\sum_{n\le x}\chi_*(n)\right|
\ll_{A,\theta_0,\theta_1}
\frac{x}{(\log\log N)^{1/8}}.
}
\tag{T05.8}
\]

This is a genuine fixed-target, special-exceptional, **strictly sub-quarter** character-sum estimate. It is not available from the generic Burgess exponent ledger.

Important scope: (T05.8) is an iterated-log relative saving only. It is not `q^{-delta}` and not `(log N)^{-A}`.

**Classification:** new `proved_lemma`, literature-dependent on primary GS + primary BGTZ and frozen H4 exceptional-scale inputs.

## T06 — current Kerr–Klurman–Thorner comparison

Primary source saved locally:

`outputs/G1001/sources/kerr_klurman_thorner_2408.03938.pdf`

SHA-256:

`08d7901b6a074106cd9057313398718898a82f8b8e8751008d2e086a5788890c`.

Direct inspection of Bryce Kerr, Oleksiy Klurman, Jesse Thorner, *Zeros of L-functions and large partial sums of Dirichlet coefficients*, arXiv:2408.03938v1, Corollary 1.1 gives for primitive characters a quantitatively smaller zero disk. For order two one may center at `1` once the zero-count parameter is large enough. In the notation of that source, the character-sum amplitude threshold enters as `N^{10}`.

For a fixed `x=q^theta` corridor and the H4 Deuring–Heilbronn gap (T04.3), the zero disk must still have radius `O(ell/log q)`. This constrains the source zero-count parameter to `O(ell)`, hence the `N^{10}` threshold yields at best

\[
|S(x,\chi_*)|\ll x\ell^{-1/10}
\]

by this direct combination. That is weaker in amplitude than (T05.8), despite the newer theorem's sharper zero localization.

The current arXiv page was checked on 2026-09-01: it lists only v1, submitted 2024-08-07; it displays no later arXiv version and no journal reference. G1001 therefore does **not** describe this paper as a 2026 publication.

Kerr–Klurman–Thorner is a comparison/current-source audit here, not a positive premise of the sharper exponent `1/8` in (T05.8).

**Classification:** primary-source comparison / no stronger H4 deletion.

## T07 — weighted physical k-cell consequence

Take a dyadic physical factor cell whose complete support lies in a buffered fixed sub-quarter exponent corridor. Equivalently, after slightly widening the fixed endpoints if needed, all support points `t` satisfy

\[
q^{\theta_0}\le t\le q^{\theta_1},
\qquad
0<\theta_0<\theta_1<1/4.
\tag{T07.1}
\]

Equation (T05.8) gives the same bound for interval sums by subtraction of two prefixes:

\[
\sup_{I\subseteq[K/2,3K]}
\left|\sum_{n\in I}\chi_*(n)\right|
\ll
K\ell^{-1/8}.
\tag{T07.2}
\]

Abel summation and the frozen physical seminorm (T01.3) therefore yield

\[
\boxed{
|S_A(K;m)|
\ll
\ell^{-1/8}
K^{1-\beta_*}(1+\log K)\mathcal L^{C_F}.
}
\tag{T07.3}
\]

Thus G1001 genuinely crosses below the Burgess `1/4` threshold for the **scalar physical k-cell**.

However G939/G940 restoration costs a fixed positive power

\[
\mathcal L^{C_{\rm rest}}
\]

from the legal target-sharing, smooth/tensor/localizer, material-frequency, parity/mask and one-count architecture. The new gain satisfies

\[
\ell^{-1/8}\mathcal L^{C_{\rm rest}}
\not\ll_A
\mathcal L^{-A}
\]

for any requested positive `A`; in fact it diverges for positive `C_rest`.

Therefore (T07.3) is **not** an H4 arbitrary-log component deletion.

## T08 — exact factor-coupling resonance, not a second Burgess amplifier

The task explicitly requests exploiting target sharing / primitive-g / one-count rather than treating `chi_*(k)` as a generic isolated sign. Return to the original discrete matched support before the exceptional poles have consumed the relevant factors.

The affine matched eigenrelation from the hostile-certified ancestry is

\[
\boxed{
\chi_*(c_h-a_hvn)
=
\sigma(r_h^*)\chi_*(-a_h)\chi_*(v)\chi_*(n).
}
\tag{T08.1}
\]

On the literal factor support,

\[
M_h:=c_h-a_hvn=kE'.
\tag{T08.2}
\]

Hence multiplicativity also gives

\[
\chi_*(M_h)=\chi_*(k)\chi_*(E').
\tag{T08.3}
\]

On every nonzero matched row all displayed character values are units, so squaring them gives one. Comparing (T08.1) and (T08.3) yields the exact identity

\[
\boxed{
\chi_*(k)\chi_*(E')\chi_*(v)\chi_*(n)
=
\sigma(r_h^*)\chi_*(-a_h).
}
\tag{T08.4}
\]

Thus restoring all four matched exceptional character factors does **not** create two or four independent oscillations. They resonate to the deterministic orientation already carried by the physical row.

Consequences:

1. a naive bilinearization of the four `chi_*` factors is a mirage;
2. using (T08.4) after one of the character factors has already been spent in a pole or positive norm would double-count the same exceptional structure;
3. the still-live pre-third `mu(v)chi_*(v)` direction in G942 is genuine, but it must be controlled jointly with `chi_*(k)` by a new theorem before positivity; it cannot be replaced by an independent second scalar Burgess estimate obtained from (T08.4).

The factor-side Möbius sign used to build the exceptional denominator pole is likewise unavailable for reuse.

**Classification:** new exact resonance lemma from frozen physical algebra.

## T09 — primitive-g / target-sharing support gives no missing logarithmic density

G942 proves the exact matched divisibility filter

\[
q_*^{\rm odd}\mid c_h,
\qquad
h q_*^{\rm odd}\mid C,
\tag{T09.1}
\]

and primewise

\[
v_p(B)+1_{p\mid h}<v_p(C)
\qquad(p\mid q_*^{\rm odd}).
\tag{T09.2}
\]

These identities do produce exact zero cells. They do **not** provide a uniform logarithmic density saving on every remaining target: if `q_*^{odd}` consists of one large tight prime, the positive reciprocal `h`-mass changes only by `1-O(1/p)`.

The one-count rule further forbids treating deterministic selectors `(h,t_h,g_h,r_h^*)` as independent averaging variables. Thus there is no legal positive factor available to amplify the iterated-log gain (T07.3) into an arbitrary-log H4 estimate.

**Classification:** frozen exact support + no-go ledger.

## T10 — bilinear/current-literature interface audit

G1001 searched the current short-character/bilinear literature for a theorem that could act on the full fixed-target packet (T01.5). The checked classes include:

- classical/fixed-modulus Burgess, already exhausted by G940/G1000;
- large-partial-sum/zero-distribution theorems (GS and Kerr–Klurman–Thorner), yielding T05 but only iterated-log amplitude gain;
- bilinear multiplicative-character or polynomial-character estimates over finite fields;
- recent quadratic-character/Kloosterman bilinear methods.

No audited theorem supplies a fixed `q_*^{-delta}` gain for a packet simultaneously retaining:

- the fixed adversarial target;
- the affine constraint `M_h=c_h-a_hvn` and factor relation `M_h=kE'`;
- the physical moving ratio/endpoints/localizers;
- primitive-g and target-sharing support;
- the unique one-count state;
- the live pre-positivity `mu(v)chi_*(v) chi_*(k)` chronology.

Generic bilinear finite-field theorems require a rectangular or fixed-polynomial family after fixing the modulus and coefficients. Applying Cauchy/positivity first to manufacture such a family discards exactly the coupled signed coefficient G1001 needs, while (T08.4) shows that the visible matched character factors themselves are resonant rather than independent.

No external bilinear theorem is used positively in G1001.

## T11 — minimal successor theorem

Fix any compact sub-quarter exponent corridor

\[
0<\theta_0<\theta_1<1/4.
\]

Let `mathcal S^*_{theta0,theta1}` denote the complete G942 pre-third physical packet restricted to

\[
q_*^{\theta_0}\le K\le q_*^{\theta_1},
\]

with the exact live coefficient

\[
\mu(v)\chi_*(v)\chi_*(k)
\]

and all target-sharing / primitive-g / affine / endpoint / ratio / one-count data retained.

The clean minimal sufficient theorem is:

> There exists **any fixed** `delta>0` such that, before positivity,
> \[
> \boxed{
> |\mathcal S^*_{\theta_0,\theta_1}|
> \ll
> q_*^{-\delta}
> \times
> (\text{its natural physical absolute envelope})
> }
> \tag{T11.1}
> \]
> uniformly for the fixed adversarial target and all legal physical states.

Because of the super-polylog exceptional-conductor lower bound (T02.2), even an arbitrarily small fixed `delta>0` absorbs every fixed power of `log N` in the H4 restoration and would give the desired arbitrary-log component deletion.

A direct `(log N)^{-A}` theorem would also suffice, but (T11.1) is quantitatively cleaner and weaker.

The new scalar result (T05.8)/(T07.3) falls short precisely because

\[
(\log\log N)^{-1/8}
\]

is not a fixed negative power of `q_*` and not a fixed negative power of `log N`.

## T12 — source hashes and current-status corrections

Primary/local source hashes used or audited:

```text
2b55c864541a4df336ccaae69e76b34b0c0d8ff1c09119c5c08e99a920954bd0  outputs/G1001/sources/granville_soundararajan_1501.01804v2.pdf
08d7901b6a074106cd9057313398718898a82f8b8e8751008d2e086a5788890c  outputs/G1001/sources/kerr_klurman_thorner_2408.03938.pdf
01059a1a6baadf97f740f2dfdf5651b4add5a796f35c38ac7484ebdad4b4012f  outputs/G784/sources/benli_src/main-arxiv-v3.tex
6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f  outputs/G940/sources/heath_brown_1203.5219v2.pdf
```

Current-source status audit performed 2026-09-01:

- Granville–Soundararajan `1501.01804`: arXiv v2 is latest listed.
- Kerr–Klurman–Thorner `2408.03938`: arXiv v1 is the only version listed; current arXiv page gives submission date 2024-08-07 and no journal reference. Any earlier working note describing it as a 2026 publication is withdrawn by G1001.
- Benli–Goel–Twiss–Zaman `2410.06082`: current v3 in the project source audit, revised 2026-01-08.
- Heath-Brown `1203.5219`: current v2 in the G940 source audit.

No withdrawn/corrected theorem is used positively.

## T13 — claim ledger

| Claim | G1001 status |
|---|---|
| G940 arbitrary-log deletion for `K>=q_*^(1/4+eta)` | **frozen proved input** |
| exact G942 pre-third `(v,k)` packet | **frozen proved input** |
| GS Theorem 1.4 source statement | **primary-source literature** |
| BGTZ explicit DH gap attachment | **primary-source literature + proved scale attachment** |
| uniform fixed sub-quarter prefix bound `S(x,chi_*) << x ell^-1/8` | **NEW PROVED LEMMA** |
| same relative `ell^-1/8` gain for literal smooth physical k-cells | **NEW PROVED COMPONENT ESTIMATE** |
| this gain is arbitrary-log in `log N` | **NO** |
| this gain is a fixed negative power of `q_*` | **NO** |
| complete sub-quarter H4 corridor deleted | **NO / OPEN** |
| KKT improves the scalar exponent `1/8` in this DH combination | **NO; direct attachment gives at best `1/10`** |
| four matched exceptional character factors yield independent bilinear oscillation | **NO / exact resonance (T08.4)** |
| primitive-g/target-sharing support supplies a uniform missing logarithm | **NO** |
| a fixed `q_*^-delta` joint `(v,k)` theorem would suffice | **YES / exact restoration ledger** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

## T14 — final verdict before freeze

\[
\boxed{
\textbf{NEW SUB-QUARTER EXCEPTIONAL-CHARACTER CANCELLATION,}
\quad
\textbf{BUT NO H4 COMPONENT DELETION.}
}
\]

For every compact fixed exponent interval below `1/4`, the exceptional zero itself forces the special character to have the nontrivial prefix and weighted-cell cancellation factor

\[
(\log\log N)^{-1/8}.
\]

This genuinely passes below the generic Burgess quarter barrier. But the gain is too weak to survive the fixed-polylog H4 restoration at arbitrary requested logarithmic precision. The full target-sharing character algebra also resonates exactly to a deterministic orientation, so it cannot be counted as an independent second Burgess amplifier.

The remaining theorem wall is the complete pre-positivity `(v,k)` packet with live `mu(v)chi_*(v)chi_*(k)`. Any fixed `q_*^{-delta}` saving for that physical packet would close this sub-quarter branch after restoration.

H4 remains OPEN. Binary Goldbach remains OPEN.
