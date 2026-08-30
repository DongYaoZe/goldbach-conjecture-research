# G511 TRACE — M1 low-conductor spectrum after the G496 repair

Date: 2026-08-31
Durable child: `goldbach-g511-260830`
Logical session: `s_5f15f0d5684f73496ad9b316`

## 0. Scope and status discipline

G511 attacks only the low primitive-conductor packet left by the hostile G496 repair of Route207. The fixed adversarial even target `N` is retained. No sibling result was used as an independent duplicate. No Lean/lake command was run. No push was performed. All writes are under `outputs/G511/`.

Claim statuses used below:

- algebraic/conductor identities: **proved_lemma** from the cited project inputs;
- imported analytic estimates: **literature** with exact theorem-interface notes;
- GRH statements: **conditional**;
- the complete unconditional estimate `E_<K << QX N^{o(1)}`: **open**.

Goldbach remains OPEN.

## 1. Repaired starting point

G496 hostile-certified the centered M1 product variance in the form

\[
V_A\ll QX N^{o(1)}+\mathcal E_{<K},
\]

where

\[
\mathcal E_{<K}
=\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2.
\tag{1.1}
\]

The high-conductor range `d>=K=X/Q` is already at the desired `QX` scale by the primitive multiplicative large sieve. The live task is therefore only (1.1).

The frequency-side variance and principal packet are already certified by G496 and are not reproved here.

## 2. Exact M1 geometry and a stronger scale ledger

Use the hostile M1 parametrization

\[
\frac47<\beta<\frac7{12},
\quad
a=3\beta-\frac32,
\quad
m_-=2-3\beta,
\quad
m_+=4\beta-2,
\]

\[
P=N^\tau,
\qquad
T_1=N^{\sigma_1},
\qquad
\sigma_1=a-\varepsilon,
\qquad
m_-<\tau<m_+,
\]

with fixed positive strict-cell margins. Put

\[
Q=N^{1/2},\qquad X=PT_1=QK,
\qquad
K=N^{\tau-m_- -\varepsilon}.
\tag{2.1}
\]

The exact-rational `checker.py` proves the following closure inequalities; strict cells have strict versions of the first three:

\[
\boxed{T_1>K^3,\qquad P>K^4,\qquad Q>K^6.}
\tag{2.2}
\]

At the excluded limiting top `beta=7/12`, `tau=m_+`, `epsilon=0`, all three become equalities and

\[
\boxed{K=N^{1/12},\quad Q=K^6,\quad P=K^4,\quad T_1=K^3,\quad X=K^7.}
\tag{2.3}
\]

Two further inequalities retain a uniform power margin even at that closure:

\[
\boxed{\frac{PK}{Q}\le N^{-1/12},\qquad
\frac{T_1K}{Q}\le N^{-1/6}.}
\tag{2.4}
\]

These margins are important: if one can obtain random-scale character variance for either prime factor, there is much more than enough room to pay the low-conductor multiplicity.

## 3. The actual coefficient factors on each tensor packet

G454/G460 certify a standard smooth Mellin/tensor separation of the exact Route125 amplitude. On one tensor mode,

\[
a_{p,t_1}=\beta_p\,\delta_{t_1}
\tag{3.1}
\]

with bounded-variation/smooth coefficients and only `N^{o(1)}` total tensor-restoration cost. Therefore, before the local exclusions caused by induction to `q`, the primitive-character transform factors exactly:

\[
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)
=P_\chi T_\chi,
\]

\[
P_\chi:=\sum_{p\sim P}\beta_p\chi(p),
\qquad
T_\chi:=\sum_{t_1\sim T_1}\delta_{t_1}\chi(t_1).
\tag{3.2}
\]

This is the genuine extra structure unavailable to G496's arbitrary-coefficient stress test.

## 4. Honest induced-character multiplicity

The shorthand `N^{o(1)}/d` in (1.1) comes from a more exact object. Write a squarefree physical modulus as

\[
q=dr,\qquad (d,r)=1,\qquad q\asymp Q,
\]

and let `chi* mod d` be primitive. Its induced character modulo `q` equals `chi*(n)` only on `(n,r)=1`; hence the physical transform is

\[
S_{\chi^*,r}
=\sum_{p,t_1}\beta_p\delta_{t_1}\chi^*(pt_1)\mathbf 1_{(pt_1,r)=1}.
\tag{4.1}
\]

Because `p,t1` are prime,

\[
S_{\chi^*,r}
=(P_{\chi^*}-E_{P,r})(T_{\chi^*}-E_{T,r}),
\tag{4.2}
\]

where `E_{P,r}` and `E_{T,r}` contain only primes in the corresponding dyadic interval which divide `r`. Thus each has at most `omega(r)=N^{o(1)}` terms.

The exact low-conductor energy is bounded by

\[
\sum_{d<K}\sum_{\chi^*\bmod d}^{*}
\sum_{\substack{r\asymp Q/d\\(r,d)=1\\\mu^2(dr)=1}}
\frac{1}{\varphi(dr)}|S_{\chi^*,r}|^2,
\tag{4.3}
\]

with any additional Route125 coprimality restrictions only reducing the family. There is exactly one induced character modulo each compatible `q=dr` for a fixed primitive `chi*`.

Since

\[
\sum_{r\asymp Q/d}\frac{\mu^2(r)}{\varphi(dr)}
\ll \frac{N^{o(1)}}d,
\tag{4.4}
\]

(4.3) recovers the G496 weight honestly.

### Local exclusion errors are power-negligible

Expanding (4.2), the difference from `P_chi*T_chi` is bounded by

\[
N^{o(1)}(P+T_1).
\]

After summing primitive characters and `d<K`, its positive energy is at most

\[
K(P^2+T_1^2)N^{o(1)}.
\tag{4.5}
\]

Relative to `QPT_1=QX`, `checker.py` gives uniformly on the hostile closure

\[
\frac{KP^2}{QPT_1}=\frac{KP}{QT_1}\le N^{-1/3},
\qquad
\frac{KT_1^2}{QPT_1}=\frac{KT_1}{QP}\le N^{-1/2}.
\tag{4.6}
\]

Hence induced-character local coprimality does not recreate the obstruction. It must nevertheless be retained in the exact formula, as done above.

## 5. First deletion: subpower K is already closed

The generic positive low-conductor estimate is

\[
\mathcal E_{<K}\ll X^2N^{o(1)}.
\tag{5.1}
\]

Since `X=QK`,

\[
X^2=QX\,K.
\]

Therefore if

\[
K=N^{o(1)},
\]

then

\[
\boxed{\mathcal E_{<K}\ll QX N^{o(1)}}.
\tag{5.2}
\]

So the G511 obstruction exists only on fixed-power `K=N^kappa` cells.

This is an unconditional component deletion.

## 6. Second deletion: conductors adjacent to K are already closed

On a dyadic primitive-conductor block `d~D`, the G496 primitive-large-sieve bound is

\[
\mathcal E_D
\ll (D+X/D)X N^{o(1)}.
\tag{6.1}
\]

The dangerous ratio is the second term:

\[
\frac{(X/D)X}{QX}=\frac KD.
\tag{6.2}
\]

Thus for every fixed `B`,

\[
D\ge K(\log N)^{-B}
\]

already implies

\[
\mathcal E_D\ll QX N^{o(1)}.
\tag{6.3}
\]

Equivalently, on a fixed-power `K` cell, only genuinely separated low conductors, e.g. `D<=K^{1-delta}` for fixed `delta>0`, require a power-saving theorem.

## 7. What prime factorization would need: a random-scale small-modulus BDH bound

The exact factorization (3.2) makes the missing theorem very transparent.

Suppose on a dyadic block `d~D<K` one had, for the actual prime coefficient on the `t1` scale,

\[
\boxed{
\sum_{d\sim D}\sum_{\chi\bmod d}^{*}|T_\chi|^2
\ll D^2T_1N^{o(1)}.
}
\tag{7.1}
\]

This is the natural random-character / random-scale Barban-Davenport-Halberstam size. Trivially `|P_chi|<=P N^{o(1)}`, so after the `1/d` induced weight,

\[
\mathcal E_D
\ll \frac1D P^2(D^2T_1)N^{o(1)}
=P^2DT_1N^{o(1)}.
\]

Relative to `QX=QPT1`,

\[
\frac{P^2DT_1}{QPT_1}=\frac{PD}{Q}
\le \frac{PK}{Q}\le N^{-1/12}.
\tag{7.2}
\]

Thus (7.1) would close the entire G511 low spectrum with a uniform fixed-power spare.

Likewise, if one had random-scale variance for the `p` factor,

\[
\sum_{d\sim D}\sum_{\chi}^{*}|P_\chi|^2
\ll D^2PN^{o(1)},
\tag{7.3}
\]

then trivial control on `T_chi` gives the stronger ratio

\[
\frac{T_1D}{Q}\le\frac{T_1K}{Q}\le N^{-1/6}.
\tag{7.4}
\]

Hence the structured product is extremely favorable **if** a true small-modulus prime BDH theorem at random scale is available.

At the limiting balance this asks for prime variance with

\[
D\le K=T_1^{1/3}=P^{1/4}.
\tag{7.5}
\]

That range is the precise theorem-interface bottleneck found by G511.

## 8. Why the audited BDH theorems do not supply (7.1)

### 8.1 Classical/Yao-type arbitrary-log variance

WeiLi Yao, Theorem 1.1, proves for `f_k(n)=1_{Omega(n)=k}` that for every `A` there is `B(A)` such that, for `Q<=x(log x)^(-B)`, the total progression variance is

\[
S(x;Q,k)\ll \pi_k(x)^2(\log x)^{-A}.
\tag{8.1}
\]

The proof explicitly handles induced primitive conductors and local coprimality. This is highly relevant structurally, but its scale is `x^2` times arbitrary logarithmic saving, not the random scale `xQ` needed when `Q=x^{1/3}` or smaller.

On a fixed-power K cell, no fixed logarithmic saving can pay the missing factor `K/D`. Therefore Yao's theorem does not prove (7.1) or the G511 target.

### 8.2 Gallagher prime-number theorem

Ramaré Theorem 11.2 gives a strong **sum over primitive characters** after subtracting an exceptional-zero term, but requires

\[
Q^{a_0}\le x/Q
\tag{8.2}
\]

for an effective absolute `a0` inherited from the zero-free machinery. The source does not provide `a0<=2` or `a0<=3`; hence G511 cannot infer (8.2) from the sharp M1 relations `T1>K^3` or `P>K^4`.

The Zaccagnini/Montgomery-Vaughan form similarly states a modulus condition `P_mod<=N_length^{c3}` for an unspecified absolute `c3>0`. The limiting G511 ratios only certify exponents `1/3` and `1/4`; an unspecified positive `c3` cannot legally be assumed to reach them.

Moreover, the displayed nonexceptional saving `exp(-c log x/log Q)` is only a constant-factor saving when `x=Q^3` or `Q^4`, not the `Q^{-eta}` power saving demanded deep below `D=K`.

Thus Gallagher's theorem correctly identifies the exceptional-zero phenomenon but does not close G511 at the audited constants/ranges.

## 9. The zero-danger curve

The failure can be expressed sharply for a single primitive character.

Suppose a real primitive character of conductor `d<K` has a real zero `beta_chi` sufficiently near 1. The explicit formula predicts a prime-character term on a smooth dyadic scale `Z` of natural size `Z^{beta_chi}` (up to logarithmic factors and the usual zero term sign). If the same character is used on both prime factors, its semiprime transform can therefore be of size

\[
|P_\chi T_\chi|\asymp X^{\beta_\chi}
\]

at the theorem-facing worst scale.

Its single-character contribution relative to the desired `QX=X^2/K` is then

\[
\boxed{
\frac{X^{2\beta_\chi}/d}{X^2/K}
=\frac Kd\,X^{-2(1-\beta_\chi)}.
}
\tag{9.1}
\]

Thus an individual character is potentially critical whenever

\[
\boxed{
1-\beta_\chi
<\frac{\log(K/d)}{2\log X}
}
\tag{9.2}
\]

up to the fixed logarithmic/tensor budget.

At the limiting balance `X=K^7`, if `d=K^theta`, this becomes

\[
\boxed{
1-\beta_\chi<\frac{1-\theta}{14}.
}
\tag{9.3}
\]

This is much wider than the classical Landau-Page exceptional strip of width `c/log K`. Consequently it is not rigorous to say that only the unique traditional Siegel character remains: a theorem at the G511 target must also control the aggregate of primitive characters carrying zeros inside the wider conductor-dependent danger region (9.2).

Landau-Page is still valuable: at the very closest scale to 1 there is at most one exceptional real primitive character. But that fact alone does not imply the `K/D` power gain for every lower conductor block.

## 10. Exceptional character contribution if one is present

If a genuine exceptional real primitive character `chi_e` of conductor `d_e<K` has zero `beta_e`, its induced copies occur for every compatible squarefree `q=d_e r~Q`; their total multiplicity weight is `N^{o(1)}/d_e`, not `1/Q`.

Therefore its contribution has the natural obstruction ratio

\[
\boxed{
R_e\asymp \frac{K}{d_e}X^{-2(1-\beta_e)}N^{o(1)}.
}
\tag{10.1}
\]

No cancellation from the physical outer Möbius sign is available inside this positive variance: G496's Cauchy/variance step has already replaced it by a positive family. Likewise `kappa(pt1t2)=-8` on the hostile three-prime fiber is constant and supplies no cancellation.

So any future unconditional `E_<K` theorem must either prove `R_e<=N^{o(1)}` from zero information, project/subtract the exceptional mode explicitly and treat it before positive Cauchy, or exploit a different signed covariance mechanism.

## 11. GRH closes this component (conditional diagnostic)

Under GRH for the relevant primitive Dirichlet L-functions, standard explicit-formula bounds give, for the smooth prime sums,

\[
|T_\chi|\ll T_1^{1/2}(\log N)^{O(1)},
\]

uniformly for `d<K` (and similarly for `P_chi`). Since the number of primitive characters in `d~D` is `O(D^2)`, this gives exactly

\[
\sum_{d\sim D}\sum_{\chi}^{*}|T_\chi|^2
\ll D^2T_1(\log N)^{O(1)},
\]

i.e. (7.1). Hence, conditionally on GRH,

\[
\boxed{\mathcal E_{<K}\ll QX\,N^{-1/12+o(1)}}
\]

using the `t1` factor, with an even larger spare available from the other factor depending on the chosen trivial/GRH side.

This is only a diagnostic for the nature of the obstruction; it is not used as an unconditional step.

## 12. Strongest unconditional G511 reduction

G511 does **not** prove the full `E_<K<<QX` target. It does sharpen it substantially:

1. `K=N^{o(1)}` is already closed unconditionally by the generic G496 bound.
2. On fixed-power K cells, conductor blocks `D>=K(log N)^(-B)` are already closed by the primitive large sieve.
3. Induced-character local coprimality corrections are power-negligible with explicit margins `N^{-1/3}` and `N^{-1/2}`.
4. The actual tensor coefficient factors as prime × prime, and a random-scale prime BDH estimate on either factor would close **all** remaining low conductors with uniform spare at least `N^{-1/12}`.
5. The exact limiting theorem range is `D<=T1^(1/3)` (equivalently `D<=P^(1/4)`) at the hostile top.
6. Audited classical/Yao/Gallagher results do not supply that random-scale power estimate at these small moduli.
7. The remaining theorem-facing characters are growing primitive conductors genuinely below K whose prime twists are too large; a precise single-character danger curve is (9.2). The traditional exceptional real character is the worst explicit case, but current audited inputs do not justify reducing the entire obstruction to that one character alone.

Thus Route207's low-conductor repair remains OPEN, but its obstruction is narrower and quantitatively specified.

## 13. Reusable theorem target

A sufficient theorem, already stronger than needed by a fixed power, is:

> For each strict M1 tensor packet and every dyadic `D<K`, prove
> \[
> \sum_{d\sim D}\sum_{\chi\bmod d}^{*}
> \left|\sum_{t_1\sim T_1}\delta_{t_1}\chi(t_1)\right|^2
> \ll D^2T_1N^{o(1)},
> \]
> uniformly with the induced local exclusions restored. Then
> \[
> \mathcal E_{<K}\ll QX N^{-1/12+o(1)}.
> \]

The symmetric prime-factor version also suffices and carries a `N^{-1/6}` geometric margin in the corresponding ledger.

This is a small-modulus prime spectral-variance theorem, not a generic large-sieve theorem.

## 14. Computational / provenance artifacts

- `checker.py`, `checker.out`: exact rational verification of all affine M1 scale inequalities used above.
- `SOURCES.md`: source/theorem interface ledger.
- `sources/zaccagnini_circle_gallagher.pdf`: cached Gallagher/Montgomery-Vaughan statement.
- `sources/ramare_chennai_gallagher.pdf`: cached Landau-Page and Gallagher statements.
- Yao 2014 publisher PDF was inspected via its publisher endpoint; direct local download timed out, so its DOI, endpoint and exact theorem interface are recorded in `SOURCES.md` rather than pretending a local cache exists.

No Lean/lake. No push.
