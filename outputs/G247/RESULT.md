# G247 RESULT — adversarial audit of Route118 q=1 versus q>R cancellation

Date: 2026-08-30  
Durable child: `goldbach-g247-260830`  
Logical session: `s_ffdbf5a001eea06ca76ecd80`

## Verdict

**Negative/no-free-lunch certificate obtained. Route118's algebraic compression and Type-I deletion remain valid, but the optimistic interpretation that the `q>R` correction band can generically neutralize the isolated `q=1` two-Möbius slice is structurally false on the retained selector support. Goldbach remains OPEN.**

Let
\[
L=\log(3N),\qquad R=\exp((\log\log(3N))^3),
\]
\[
c_R(q)=1_{P^+(q)\le R}\sum_{\substack{s\mid q\\s\le R}}\mu(s),
\qquad
\nu_R=c_R*\mu
=\mu(\cdot)1_{s_R(\cdot)\le R},
\]
where
\[
s_R(y)=\prod_{p\mid y,\ p\le R}p.
\]
Route118 proves `c_R(1)=1`, `c_R(q)=0` for `2<=q<=R`, and after a subpower high-q truncation plus maximal Möbius-BV Type-I deletion leaves the signed residual
\[
\mathcal T(N)=
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\ d/(d,q)>D_q}}
\mu(d)\mu(m)\log k,
\qquad
D_q:=\frac{(N/q)^{1/2}}{(\log(N/q))^B},
\tag{1}
\]
up to `O_A(NL^{-A})`, with actual support
\[
q=1
\quad\text{or}\quad
R<q\le Q_A,
\quad P^+(q)\le R,
\quad \operatorname{rad}(q)>R.
\tag{2}
\]

## 1. Exact q=1 residual and correction band

At `q=1`, `(d,q)=1`, so the surviving atom is exactly
\[
\boxed{
T_1(N)=
\sum_{\substack{dk+m=N\\ d>N^{1/2}/(\log N)^B}}
\mu(d)\mu(m)\log k.
}
\tag{3}
\]

The rest is
\[
\boxed{
T_{>R}(N)=
\sum_{\substack{R<q\le Q_A\\P^+(q)\le R\\\operatorname{rad}(q)>R}}
 c_R(q)
\sum_{\substack{dk+qm=N\\d/(d,q)>D_q}}
\mu(d)\mu(m)\log k.
}
\tag{4}
\]

No size assertion about `T_1` is made.

## 2. The decisive support invariant

Fix `(d,k)` and put
\[
y=N-dk>0.
\]
Before Type-I deletion, all q-representations at this same additive share recombine coefficientwise as
\[
\sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y).
\tag{5}
\]
This gives a sharp dichotomy.

### Retained selector shares: q=1 is exactly isolated

If
\[
s_R(y)\le R,
\tag{6}
\]
then no nonzero correction-band coefficient can occur. Indeed a correction term would require `q|y`, `P^+(q)<=R`, and `rad(q)>R`; but then
\[
\operatorname{rad}(q)\mid s_R(y)\le R,
\]
a contradiction. Hence
\[
\boxed{
\sum_{\substack{q\mid y\\q>R}}c_R(q)\mu(y/q)=0
\qquad(s_R(y)\le R).
}
\tag{7}
\]
This remains true after the Type-II survivor restriction, because the obstruction is support-theoretic and independent of `d/(d,q)`.

### Selector-excluded shares: q>R cancels q=1 exactly before deletion

If `s_R(y)>R`, then `nu_R(y)=0`, so
\[
\boxed{
\mu(y)+
\sum_{\substack{q\mid y\\q>R}}c_R(q)\mu(y/q)=0.
}
\tag{8}
\]
Thus the correction band is principally the algebraic mechanism that deletes selector-excluded shares. It is **not** a free cancellation reservoir acting on the shares that survive the selector.

After Route118's Type-I deletion the survivor indicators break this coefficientwise identity on the excluded shares, but the aggregate discrepancy is exactly part of the already-proved arbitrary-log Type-I/high-q error. Consequently
\[
\boxed{
T_1(N)+T_{>R}(N)
=
\sum_{dk+y=N}\mu(d)\nu_R(y)\log k
+O_A(NL^{-A}).
}
\tag{9}
\]
So, at the theorem scale, the q-aggregate is simply the original selector face after `Lambda=mu*log`.

## 3. Legal localizations that separate q=1 from q>R

The separation is robust. For **any** bounded weight `W(d,k,y)` supported on
\[
s_R(y)\le R,
\]
one has exactly
\[
\boxed{
\sum_{q>R}c_R(q)
\sum_{dk+qm=N}
W(d,k,qm)\mu(d)\mu(m)\log k=0.
}
\tag{10}
\]
The same is true after imposing arbitrary finite/dyadic boxes in `d` or `k`, or the Route118 Type-II condition.

A particularly transparent sublocalization is
\[
P^-(y)>R,
\tag{11}
\]
for which `s_R(y)=1`; then every correction-band term vanishes. Finite singleton examples include any realized prime share `y>R`. A toy finite check at `R=5` verified the coefficient identity for all `y<=60` and exhibited, for example, `N=100`, `(d,k,y)=(11,3,67)`, where the q=1 cell is nonzero while every q>R correction at that share is absent. This is only a structural sanity check, not evidence that such sums are large.

Parity alone does not separate the families: supported correction q can be odd or even. The exact invariant is instead the divisibility condition
\[
q\mid y=N-dk,
\tag{12}
\]
together with `q` being R-smooth and having `rad(q)>R`.

## 4. Fixed-k no-free-lunch: k=2 recovers the pointwise two-Möbius obstacle

The `k=2` slice of (3) is
\[
T_{1,2}(N)
=(\log2)
\sum_{D_1<d<N/2}\mu(d)\mu(N-2d),
\qquad D_1=N^{1/2}/(\log N)^B.
\tag{13}
\]
For `N=2M`,
\[
\mu(2(M-d))=-\mu(M-d)1_{M-d\ {m odd}},
\]
so
\[
\boxed{
T_{1,2}(2M)
=-(\log2)
\sum_{D_1<d<M}
\mu(d)\mu(M-d)1_{M-d\ {m odd}}.
}
\tag{14}
\]
This is a parity-restricted fixed-target additive two-Möbius correlation, matching the Route087/G238 diagnostic.

Therefore a method that both

1. isolates q=1, and
2. is stable under localization to a fixed `k` box such as `k=2`,

has recreated the fixed-target two-Möbius problem. No audited unconditional theorem controls (14) with the required every-target power-log saving.

This does **not** show that `T_1` or (14) is large, and the single full q-aggregate is still logically weaker than estimating each q/k slice separately.

## 5. Smooth q-Mellin localization does not evade the atom

The residual q-support is a discrete measure
\[
\mathfrak m
=T_1\delta_1+
\sum_{q\in\mathcal B_R}c_R(q)T_q\delta_q,
\qquad
\mathcal B_R\subset(R,Q_A].
\tag{15}
\]
In logarithmic/Mellin frequency,
\[
\widehat{\mathfrak m}(t)
=T_1+
\sum_{q\in\mathcal B_R}c_R(q)T_qe^{-it\log q}.
\tag{16}
\]
The atom `q=1` contributes the constant term `T_1`, since `1^{-it}=1`. It receives no Mellin oscillation.

More importantly, the exact support gap `(1,R]` means a completely ordinary smooth multiplicative cutoff can isolate the atom: choose smooth `w` with
\[
w(1)=1,
\qquad
w(q)=0\quad(q\ge R).
\tag{17}
\]
Because `c_R(q)=0` for `2<=q<=R`, this smooth localization selects **only q=1** on the actual support. In log-coordinate the transition occurs over length `\asymp\log R`, so its derivatives are mild rather than singular.

Hence:

- a theorem uniform under normal smooth q-Mellin/dyadic localizers would automatically imply a q=1 estimate;
- if it is also stable under k-localization, it encounters (14);
- a Mellin theorem restricted to `q>R` cannot exploit cancellation with q=1;
- a single broad nonlocal weight can include both atom and band, but smoothness itself supplies no mechanism cancelling the atom.

So q-Mellin localization is legal only with the atom treated explicitly, and it is not a loophole around the q=1 obstruction.

## 6. Weakest aggregate statement that genuinely permits cross-q cancellation

Define
\[
\mathcal U_q(N):=
\sum_{\substack{dk+qm=N\\d/(d,q)>D_q}}
\mu(d)\mu(m)\log k.
\tag{18}
\]
The weakest natural statement preserving genuine q-cancellation is the **single fixed signed aggregate**
\[
\boxed{
\mathcal U_1(N)+
\sum_{q\in\mathcal B_R}c_R(q)\mathcal U_q(N)
=o(N/L),
}
\tag{19}
\]
with the exact Route118 coefficient vector and no uniformity promise under q-localization. This is indeed strictly weaker than bounding every `\mathcal U_q` separately.

The precise no-free-lunch criterion is linear-algebraic. Suppose a proposed estimate is uniform for multipliers `w` in a class `\mathcal W`:
\[
\left|
 w(1)\mathcal U_1+
 \sum_{q\in\mathcal B_R}w(q)c_R(q)\mathcal U_q
\right|\le E_N.
\tag{20}
\]
If the restrictions of `\mathcal W` to `{1}\cup\mathcal B_R` contain, or linearly span, the atom selector
\[
\delta_1(1)=1,
\qquad
\delta_1(q)=0\quad(q\in\mathcal B_R),
\tag{21}
\]
then (20) already gives `|\mathcal U_1|\ll E_N`. Standard smooth q-localizer classes do contain such a weight because of the support gap.

Thus, to avoid secretly demanding singleton q=1 control, the new theorem must be genuinely nonlocal in q. The safest formulation is essentially one-dimensional: control only the actual fixed `c_R`-weighted aggregate (or a weight family whose span provably cannot isolate `q=1`) while also allowing cancellation across `d,k`.

In particular, estimates of the forms
\[
\sum_q|c_R(q)\mathcal U_q|,
\qquad
\left(\sum_q|c_R(q)\mathcal U_q|^2\right)^{1/2},
\tag{22}
\]
or uniform dyadic/smooth q-block estimates immediately dominate the q=1 atom and therefore lose the only logical advantage of (19).

## 7. Final classification

- exact q=1 residual (3): **PROVED / exact**;
- exact correction-band formula (4): **PROVED / exact**;
- q>R support lies only on `s_R(y)>R`: **PROVED**;
- q>R correction vanishes identically on every retained share `s_R(y)<=R`: **PROVED**;
- full undeleted q>R band cancels q=1 coefficientwise on selector-excluded shares: **PROVED** from `nu_R=c_R*mu`;
- Type-I deletion/high-q truncation preserve the global selector face up to arbitrary-log error: **PROVED** using Route118's audited Möbius-BV input;
- parity alone separates q=1/q>R: **NO**;
- additive-share / d-k localizations supported on `s_R(y)<=R` separate q=1 exactly: **YES, PROVED**;
- smooth q-Mellin localization can mix away the q=1 atom automatically: **NO**;
- a normal smooth q-cutoff can isolate q=1 because of the support gap: **YES, PROVED**;
- any localization-stable q-theorem avoids the singleton q=1 problem: **NO**;
- the single fixed `c_R`-weighted aggregate (19) is a genuinely weaker missing theorem than termwise q control: **YES**;
- such an aggregate is thereby known to be true: **NO, OPEN**;
- q=1 is proved large: **NO CLAIM**;
- Goldbach conjecture: **OPEN**.

## Bottom line

Route118 remains a valid reduction, but its q-compression should be interpreted narrowly. The `q>R` coefficients are chiefly an exact inclusion-exclusion device enforcing the selector `1_{s_R(y)<=R}`. They cancel q=1 on the shares that the selector excludes, while they are completely absent on the shares the selector retains. Therefore reciprocal-zeta cancellation does not provide a generic mechanism for neutralizing the q=1 two-Möbius obstruction.

A successful theorem may still exploit the **single fixed global q-aggregate** before absolute values. What it may not do, without paying the old fixed-target price, is claim robustness under ordinary q-localization, Mellin/dyadic decomposition, L1/L2-in-q bounds, or separate d/k boxes: the large support gap then exposes q=1, and the fixed `k=2` box reproduces a parity-restricted additive two-Möbius correlation.

This is a structural negative certificate, not a lower bound and not a proof of Goldbach.
