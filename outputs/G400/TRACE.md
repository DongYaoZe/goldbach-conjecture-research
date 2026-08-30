# G400 TRACE — blind hostile duplicate of random-permutation first-crossing T0 deletion

Date: 2026-08-30
Durable child: `goldbach-g400-260830`
Logical session: `s_0fd467f748cc8632c333e51f`
Write boundary: **only `outputs/G400/`**.

No Lean/lake. No push. Goldbach remains OPEN.

## T00 — bind / protocol / blind fence

Started a fresh Local Shell MCP logical session in Goal mode and bound

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g400-260830 --session-id s_0fd467f748cc8632c333e51f
```

successfully.

Read `tasks/G400.md` and `00_RESEARCH_PROTOCOL.md`. G400 is explicitly a blind hostile duplicate. Before freezing `PROVISIONAL.md`, the following were forbidden and were **not read**:

- `outputs/G395/RESULT.md`;
- `outputs/G395/TRACE.md`;
- `synthesis/PARENT_ROUTE_165_wave9_live_obstruction_map.md`;
- any synthesis derived from G395.

Allowed pre-freeze inputs actually read:

- Routes153/156/158/162;
- G381/G386/G387 RESULTs;
- primary Fouvry--Shparlinski 2011 source text copied beside G381's primary PDF.

The blind provisional was written and then made read-only before the forbidden comparison sources were opened.

Frozen blind provisional SHA-256:

`6356e1c856f4d499ffcc18663d91f0c158c65894049b20d971e1da324c506f0d`

## T01 — starting Route162 T0 geometry

On the primitive squarefree H5 root,

\[
Q=A=N^{1/2},\qquad u\asymp M=N^\beta.
\]

Route162's pure tiny shape T0 satisfies

\[
P^+(u)\le N^{\sigma+o(1)},
\qquad
\boxed{\sigma=3\beta-\frac32}.
\]

In the first post-BC strip `10/19<beta<15/28`, T0 is the only primitive-squarefree no-good shape. The task asks whether random-permutation first crossing deletes it.

G386's deterministic first crossing uses the symmetric threshold exponent

\[
\boxed{\theta=\frac34-\beta},
\qquad Y=N^\theta.
\]

The exact identities

\[
\theta+\sigma=2\beta-\frac34,
\qquad
\beta-(\theta+\sigma)=\theta,
\qquad
\beta-\theta=\theta+\sigma
\]
show why this threshold creates a symmetric factor-length envelope.

## T02 — blind exact combinatorial derivation

Let squarefree

\[
u=\prod_{p\in P(u)}p,
\qquad k=\omega(u).
\]

Choose a uniformly random permutation `(p_1,...,p_k)` and let

\[
T=\min\{r:\prod_{i\le r}p_i>Y\}.
\]

Put

\[
d=\prod_{i\le T}p_i,\qquad e=u/d.
\]

For a fixed divisor `d|u`, put `s=omega(d)` and define

\[
\boxed{c_Y(d)=\#\{p\mid d:d/p\le Y<d\}}.
\]

A permutation chooses exactly this `d` iff:

1. its first `s` prime factors are precisely those of `d`;
2. the last one among these is some `p|d` satisfying `d/p<=Y`.

Once this last prime is chosen, the other `s-1` primes of `d` can be ordered arbitrarily: because their total product is `d/p<=Y`, every earlier partial product also remains `<=Y`. The remaining `k-s` primes can be ordered arbitrarily.

Thus exactly

\[
c_Y(d)(s-1)!(k-s)!
\]
permutations select `d`, and therefore

\[
\boxed{
\lambda_Y(d,e)
=\Pr(d\text{ is first-crossing prefix})
=\frac{c_Y(d)}{s\binom{k}{s}}.
}
\]

Since every permutation has exactly one first crossing,

\[
\boxed{\sum_{de=u\atop(d,e)=1}\lambda_Y(d,e)=1.}
\]

The word random is only a derivation device. `lambda_Y` is an exact deterministic rational partition of unity.

## T03 — exact separation after fixing s

Write `r=omega(e)`. Since `k=s+r`,

\[
\boxed{
\lambda_Y(d,e)
=
\frac{c_Y(d)}s
\binom{s+\omega(e)}s^{-1}.
}
\]

For fixed `s` this factors into a `d`-only multiplier and an `e`-only multiplier.

On squarefree support `(d,e)=1` and

\[
\kappa(u)=\kappa(d)\kappa(e).
\]

Therefore

\[
\boxed{
\kappa(u)=
\sum_{s\ge1}
\sum_{de=u\atop(d,e)=1}
A_{Y,s}(d)B_s(e),
}
\]
where

\[
A_{Y,s}(d)
=
\mu^2(d)\kappa(d)1_{\omega(d)=s}\frac{c_Y(d)}s,
\]

\[
B_s(e)
=
\mu^2(e)\kappa(e)\binom{s+\omega(e)}s^{-1}.
\]

The T0 tiny-prime restrictions are one-variable restrictions and may be inserted separately in `A_{Y,s}` and `B_s`.

Coefficient bounds:

\[
0\le c_Y(d)/s\le1,
\qquad
0<\binom{s+\omega(e)}s^{-1}\le1,
\]
so

\[
|A_{Y,s}(d)|\le\tau(d)=N^{o(1)},
\qquad
|B_s(e)|\le\tau(e)=N^{o(1)}.
\]

Only `O(log N)` values of `s` occur. Thus the old coupled selector is genuinely removed at subpower cost.

## T04 — exhaustive finite guardrail

Before reading G395, an independent Python checker enumerated literal prime permutations and compared them with the closed formula above.

It tested 3697 threshold cases built from prime sets

```text
(2,3,5)
(2,3,5,7)
(3,5,7,11)
(2,3,5,7,11)
```

and all integer thresholds `2<=Y<u`.

For every case it verified:

- exact probability formula equals literal permutation frequency;
- the weights sum exactly to `1` as `Fraction`s;
- weighted `kappa(d)kappa(e)` reconstructs `kappa(u)` exactly.

Checker output included:

```text
random-permutation first-crossing exact weight: PASS 3697 threshold cases
exponent ledger: PASS
```

This is only an algebra/combinatorics guardrail, not asymptotic evidence for Goldbach.

## T05 — first-crossing length envelope

Under T0,

\[
P^+(u)\le N^{\sigma+o(1)}.
\]

With `Y=N^theta`, first crossing gives

\[
N^{\theta-o(1)}<d\le N^{\theta+\sigma+o(1)}.
\]

Because `u~N^beta`, the same bounds hold for `e=u/d`:

\[
\boxed{
N^{\theta-o(1)}<d,e\le N^{\theta+\sigma+o(1)}.
}
\]

Write

\[
D=N^\delta,\qquad E=N^{\beta-\delta}.
\]

Then, up to the fixed T0/dyadic theorem slack,

\[
\boxed{
\theta\le\delta\le\beta-\theta,
}
\]
and the interval is symmetric about `beta/2`.

For strict `beta<9/16`,

\[
\theta>\sigma.
\]

Hence a selected `d` cannot be a single tiny prime; the same holds for `e` because `e>Y`. The selected factors are genuinely composite on this strict range.

## T06 — primary Fouvry--Shparlinski audit

Primary source independently read before the provisional freeze:

Étienne Fouvry and Igor E. Shparlinski,
*On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314.
Primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

### Lemma 2.3, printed p.294

For Cayley reciprocal energy `J_K(q)`,

\[
\sum_{q\sim Q}J_K(q)
\ll(K^2Q+K^4)K^\varepsilon.
\]

### Lemma 2.4, printed p.295

The source defines

\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|
\]
under:

- `(a,q)=1`;
- `L,M<=q`;
- `1<=M_ell<=M` may vary with outer `ell`;
- `beta_m` is one fixed finite complex sequence.

It proves, up to `||beta||_infty q^epsilon`, the minimum of the three branches

\[
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
\]

\[
q^{1/4}L^{3/4}J_M(q)^{1/4},
\]

\[
q^{1/4}M^{3/4}J_L(q)^{1/4}.
\]

### Corollary 2.6, printed pp.295--296

From the third branch and Lemma 2.3:

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}S
\ll
\|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right),
}
\]
for `L,M<=Q`.

The identical Hölder step applied to the second branch gives the symmetric companion

\[
\boxed{
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
}
\]

This companion is a direct derivation from the published Lemmas 2.3--2.4; it is not separately numbered by the authors.

## T07 — composite outer d is literally legal

FS Lemma 2.4 sums over **all outer integers** `ell<=L` coprime to `q`. It does not require `ell` to be prime.

For fixed `s`, our outer coefficient is `A_{Y,s}(d)`. At fixed q-level,

\[
\left|\sum_d A_{Y,s}(d)I_d\right|
\le \|A_{Y,s}\|_\infty\sum_d|I_d|.
\]

Only after this inner signed absolute value is formed do we enlarge the selected d-support to a complete dyadic integer interval. The sup-norm cost is `N^{o(1)}`.

Thus the composite first-crossing factor is a literal theorem-facing outer variable; no prime-variable theorem is being misapplied.

## T08 — exact Route125 G381 BV/Abel interface

G381 hostile-certified the exact post-Poisson Route125 weight issue.

For fixed `(q,d,j)` and a fixed dyadic `(D,E)` cell, the exact smooth/log Fourier amplitude is a bounded-variation function of the inner variable `e`. Abel summation bounds the weighted inner sum by a polylogarithmic BV norm times a maximizing partial sum

\[
\left|\sum_{e\le M_d}B_s(e)e_q(K\overline{de})\right|.
\]

The maximizing endpoint `M_d` is exactly the outer-dependent cutoff allowed in primary Lemma 2.4.

Crucially `B_s(e)` is independent of outer d, modulus q, frequency j, and the fixed target N except through fixed global cell parameters. Therefore the random-permutation coefficient remains legal after the exact Route125 analytic weight is restored.

No informal tensorization is used.

## T09 — `(d,e)=1` restoration

The exact partition has disjoint prime factors, hence `(d,e)=1`. To avoid an outer-dependent inner restriction, expand

\[
1_{(d,e)=1}=\sum_{c\mid d,e}\mu(c).
\]

For fixed c write

\[
d=c\ell,\qquad e=cm.
\]

Since d,e are reciprocal variables mod q, `(c,q)=1`; the phase becomes

\[
e_q(K\bar c^2\bar\ell\bar m),
\]
so `\bar c^2` is absorbed into the primitive numerator.

The d- and e-side squarefree/tiny/omega restrictions remain one-variable restrictions once c and s are fixed.

In Corollary 2.6, dividing both lengths by c gives gains

\[
c^{-5/4}
\]
in the first term and

\[
c^{-7/4}
\]
in the second. Hence the full c-family is absolutely summable. No positive-power gcd-family loss occurs.

## T10 — blind maximal exponent calculation

Put `Q=N^(1/2)`, `D=N^delta`, `E=N^(beta-delta)`.

Published-third-branch q-average exponents:

\[
E_{3,1}=\frac58+\frac34\beta-\frac14\delta,
\qquad
E_{3,2}=\frac12+\frac34\beta+\frac14\delta.
\]

Second-branch companion exponents:

\[
E_{2,1}=\frac58+\frac12\beta+\frac14\delta,
\qquad
E_{2,2}=\frac12+\beta-\frac14\delta.
\]

### Left half: delta<=beta/2

Use the third branch. Since `delta>=theta=3/4-beta`,

\[
E_{3,1}\le
\frac58+\frac34\beta-\frac14\left(\frac34-\beta\right)
=\boxed{\beta+\frac7{16}}.
\]

Also

\[
E_{3,2}\le\frac12+\frac78\beta.
\]
Since `beta>1/2`,

\[
\frac12+\frac78\beta<\beta+\frac7{16}.
\]

### Right half: delta>=beta/2

Use the second branch. The symmetric envelope gives

\[
\delta\le\beta-\theta=2\beta-\frac34,
\]
so

\[
E_{2,1}\le
\frac58+\frac12\beta+
\frac14\left(2\beta-\frac34\right)
=\boxed{\beta+\frac7{16}}.
\]

And

\[
E_{2,2}\le\frac12+\frac78\beta
<\beta+\frac7{16}.
\]

Therefore the entire exact first-crossing envelope obeys

\[
\boxed{
\mathcal T_{T0}
\ll N^{\beta+7/16+o(1)}.
}
\]

The strict power-saving frontier is

\[
\boxed{\beta<\frac9{16}}.
\]

Exact checkpoints:

\[
\beta=\frac{10}{19}:
\quad \beta+\frac7{16}=\frac{293}{304},
\]

\[
\beta=\frac{15}{28}:
\quad \beta+\frac7{16}=\frac{109}{112},
\]

\[
\beta=\frac9{16}:
\quad \beta+\frac7{16}=1.
\]

The raw exponent margin is

\[
\boxed{\frac9{16}-\beta}.
\]

This proves the requested `10/19<beta<15/28` strip with ample room and, for T0 alone, extends to `beta<9/16`.

## T11 — direct theorem-window interpretation

For `beta<4/7`, Route153's two asymmetric FS branches form the continuous theorem-good length union

\[
\sigma<\tau<\frac32-2\beta.
\]

The symmetric threshold is

\[
\theta=\frac34-\beta
=\frac12\left(\frac32-2\beta\right).
\]

The first-crossing block interval is

\[
(\theta,\theta+\sigma].
\]

Its distance from the lower theorem boundary is

\[
\theta-\sigma
=\frac94-4\beta,
\]
and its upper-bound distance is the same:

\[
\left(\frac32-2\beta\right)-(\theta+\sigma)
=\frac94-4\beta.
\]

Thus it lies strictly inside the full direct-FS union iff

\[
\boxed{\beta<9/16}.
\]

The exponent margin in T10 is exactly one quarter of this geometric length margin.

## T12 — frequencies / q-family / fixed adversarial N

The Route125 material frequency scale is

\[
H\asymp N^{\beta-1/2}.
\]

The Poisson prefactor is `H^{-1}` at power scale. As certified in G381, restoring all material nonzero frequencies costs no positive power; choose the frequency slack exponent below the fixed analytic margin, and sum the remaining tail by arbitrary-order Fourier decay.

For arbitrary fixed material j, write the phase numerator as `K_j`. Let

\[
h=(K_j,q),\qquad q=hq',\qquad K_j=hK'_j.
\]

Then

\[
(K'_j,q')=1,
\qquad
\boxed{e_q(K_j\overline{de})=e_{q'}(K'_j\overline{de})}.
\]

For each j, exact h values divide K_j, hence there are only `N^{o(1)}` layers. On good layers with `D,E<=q'`, applying the same FS bounds at scale `Q/h` gives negative powers `h^{-5/4}` and `h^{-1}`, so descent cannot worsen the root exponent.

Route156's certified complementary large-descent estimate is

\[
T_{bad}\ll M\max(D,E)N^{o(1)}.
\]

Here

\[
\max(D,E)\le N^{\theta+\sigma+o(1)}
=N^{2\beta-3/4+o(1)},
\]
so

\[
\boxed{T_{bad}\ll N^{3\beta-3/4+o(1)}}.
\]

This is power-saving for every `beta<7/12`, hence certainly throughout `beta<9/16`.

Therefore exact numerator primitivity/descent, fixed adversarial target N, the original q-family and all material frequencies are compatible with the new T0 saving. No N-average is substituted.

The zero mode is not estimated sectorwise here; it remains governed by the separately certified complete Route135 zero-mode theorem.

## T13 — provisional freeze event

The blind provisional verdict was written before any G395/Route165 access and then frozen read-only.

Frozen hash:

`6356e1c856f4d499ffcc18663d91f0c158c65894049b20d971e1da324c506f0d`

Only after this event were G395 and Route165 opened.

## T14 — post-freeze comparison with G395

G395 independently derives exactly the same key combinatorial identity:

\[
\lambda_Y(d,e)=
\frac{c_Y(d)}{s\binom{s+\omega(e)}s}.
\]

Agreement is exact on:

- permutation count `c_Y(d)(s-1)!(k-s)!`;
- separation after fixing s;
- kappa multiplicativity;
- subpower coefficient norms;
- composite outer-variable legality in FS Lemma 2.4;
- gcd Möbius restoration with `c^{-5/4}` / `c^{-7/4}` gains;
- G381 BV/Abel weight interface;
- fixed-N primitive numerator maximum;
- no endpoint `d=1/e=1` in the supported crossing range.

G395 chose a different threshold,

\[
T=a+\frac{5-9\beta}{4},
\]
optimized so that the entire crossing interval fits the **published third branch alone**. This proves its stated candidate range `10/19<beta<15/28` with raw margin `(5-9beta)/16`.

G400's blind threshold is the symmetric G386 threshold

\[
T=\theta=3/4-\beta.
\]

It uses the third branch when `D<=E` and the second branch when `D>=E`. This yields the sharper uniform exponent `beta+7/16` and the T0 frontier `beta<9/16`.

Thus the hostile comparison finds **no flaw in G395's claimed first-strip mechanism** and independently supplies the requested duplication.

## T15 — comparison with Route165 optimization target

After the provisional freeze, Route165 was read. Its Wave9 map explicitly states as an **unproved optimization target** that the symmetric threshold

\[
T=3/4-\beta
\]
should fit the full continuous direct-FS union precisely for

\[
\beta<9/16.
\]

That statement was not available to the blind derivation. G400 independently derived and proved exactly this target, including:

- the explicit branch-by-branch q-average exponent;
- the uniform bound `N^{beta+7/16+o(1)}`;
- complete c-gcd summation;
- G381 weight restoration;
- Route156 nonprimitive descent / large-gcd check;
- fixed-N legality.

Hence G400 is both a hostile duplicate of G395 on its stated strip and an independent proof of Route165's immediate maximal-range T0 optimization target.

## T16 — scope after hostile comparison

### What G400 certifies for parent promotion

For every fixed-margin primitive squarefree Route162 T0 cell,

\[
\boxed{10/19<\beta<9/16,}
\]
random-permutation first crossing at

\[
Y=N^{3/4-\beta}
\]
produces an exact separated FS decomposition and a fixed-power nonzero estimate.

Consequently, in the original first post-BC strip

\[
10/19<\beta<15/28,
\]
where Route162 says T0 is the only primitive-squarefree no-good survivor, the G395 candidate has passed this independent blind hostile duplication and is eligible for parent promotion.

### What is not certified

Above `15/28`, Route162 has additional non-T0 shapes. Removing T0 through `9/16` does **not** remove those U1/M1/M2 or one-medium/upper families.

G400 does not claim:

- whole H5 deletion through `9/16`;
- new squarepart integration beyond already separate routes;
- a sectorwise zero/principal estimate;
- Goldbach.

Goldbach remains **OPEN**.

## T17 — provenance hashes

Pre-freeze inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
c628b8bffd6537540c1fb2c32a2d27127d2fa42ced8b81d053b087e9c998dd16  tasks/G400.md
02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025  Route153
6063f27aadf8689e874076f247881931bfc2f5903516e69e480faec722eda0bb  Route156
533c25cee0c29e62335145fde9c776d726ca7df59726841bf2f710aa7b347f3c  Route158
f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d  Route162
c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9  G381 RESULT
470f9acf96b174a99876c6ea0cc0eee9e6e0b3d1e8d991adf773acbc5de15b3c  G386 RESULT
20df242af9b7fdd8e8992ec35d8be2011ac6d9e57690652778b8756808e7ca36  G387 RESULT
dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff  FS 2011 primary PDF
```

Post-freeze comparison inputs:

```text
b51a3733cf3378deb25146d4c83c887c5a719a577f6caeecb18919fe4ebfb719  G395 RESULT
79cad2bb6a2b3ef6fc6b0fbeefcdedaefeac0e1a4d02b231cb6c8b28c4f86981  G395 TRACE
daf49a971590105b38a3770ee0ffbb9db52217554a250c0ecbc41f956b747f91  Route165
6356e1c856f4d499ffcc18663d91f0c158c65894049b20d971e1da324c506f0d  G400 frozen PROVISIONAL
```

## T18 — classification

- exact random-permutation first-crossing probability: **proved_lemma**;
- partition of unity: **proved_lemma**;
- separation after fixing `s=omega(d)`: **proved_lemma**;
- exact separated kappa identity: **proved_lemma**;
- FS Lemmas 2.3--2.4 / Corollary 2.6: **literature, primary checked**;
- composite outer d legality: **primary-source theorem-interface fact**;
- G381 BV/Abel transfer: **hostile-certified project input, exact interface rechecked**;
- coprimality restoration: **proved_lemma**;
- root exponent `beta+7/16`: **proved exponent lemma**;
- T0 frontier `beta<9/16`: **proved fixed-margin component/anatomy theorem from allowed certified inputs**;
- Route156 fixed-N nonprimitive descent compatibility: **certified attachment + G400 exponent check**;
- G395 `10/19<beta<15/28` candidate survives blind hostile duplication: **YES**;
- Route165 symmetric-threshold optimization target: **INDEPENDENTLY PROVED by G400**;
- whole H5 through `9/16`: **NO**;
- Goldbach: **OPEN**.
