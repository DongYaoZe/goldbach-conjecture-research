# G184 TRACE — hostile audit of Route095 Deng reciprocal wings

Date: 2026-08-30
Durable child: `goldbach-g184-260830`
Logical session: `s_fb992b0a74b15480fdde1a23`
Active run: `r_57e6f1a5233de9f1282190fc`

## Session and hard constraints

- New durable Local Shell logical session started and Goal plan activated.
- Bound from `D:\Documents\tools\localshell-web-supervisor` with
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g184-260830 --session-id s_fb992b0a74b15480fdde1a23`.
- Workspace writes confined to `outputs/G184/`.
- No Lean/lake command run. No push run.

## Required material read

1. `00_RESEARCH_PROTOCOL.md`
2. `tasks/G184.md`
3. `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
4. `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
5. `synthesis/PARENT_ROUTE_092_polylog_product_endpoint_removal_candidate.md`
6. `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
7. `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
8. `synthesis/PARENT_ROUTE_095_direct_Deng_Mobius_reciprocal_wings_candidate.md`
9. `outputs/G165/RESULT.md`
10. `outputs/G166/RESULT.md`
11. `outputs/G172/RESULT.md`
12. `outputs/G173/RESULT.md`
13. `outputs/G178/RESULT.md` and `TRACE.md` as prior context only; the G184 normalization was rederived independently.

Primary source checked directly: Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canadian Mathematical Bulletin 42 (1999), 285–290, DOI `10.4153/CMB-1999-034-8`. The Cambridge primary PDF theorem page was visually inspected.

## Primary Deng theorem — exact statement checked

For positive integers `a,q` with `(a,q)=1` and

\[
1\le q\le X/\log^{3/4}X,
\]

Deng proves uniformly

\[
\sum_{n\le X,(n,q)=1}\mu(n)e_q(a\bar n)
\ll X d(q)\left(q^{-1/2}\log^{5/2}X+q^{1/5}X^{-1/5}\log^{13/5}X\right).
\]

Thus the second term is `X^(4/5) q^(1/5) log^(13/5) X`. The theorem is for arbitrary positive integer modulus, not prime modulus, and the reciprocal numerator must be primitive modulo `q`.

A sharp dyadic interval `[X,2X]` is a difference of prefixes. For a fixed smooth weight `W(n/X)` supported in a dyadic compact interval, Abel/partial summation uses the same prefix bound for `t` in that support. Hence the same `N`-power bound transfers provided the modulus range is valid at the lower endpoint. This is the form needed below.

## Exact smooth Route086 Poisson box

Work only on a complete smooth `d>1` box

\[
\sum_{ab+cd=N}\mu(a)\mu(c)\log b\log d\,W_AW_BW_CW_D.
\]

Put

\[
g=(a,c),\quad a=ga_0,\quad c=gc_0,\quad N=gN_0.
\]

On nonzero Möbius support, `a,c` are squarefree, hence `g,a0,c0` are pairwise coprime and

\[
\mu(a)\mu(c)=\mu(a_0)\mu(c_0).
\]

The equation is

\[
a_0b+c_0d=N_0,
\]

and therefore

\[
d\equiv N_0\overline{c_0}\pmod{a_0}.
\]

If

\[
\lambda=AB/N,\qquad \rho=CD/N,\qquad P=\lambda\rho,
\]

with the retained Route092 shares `lambda,rho >= log^{-K}N`, then the simultaneous `b,d` smooth support has effective `d` length

\[
L_{\rm eff}\asymp \left(D^{-1}+\frac{c_0}{a_0B}\right)^{-1}
\asymp \frac{PN}{C},
\]

because `lambda+rho` is bounded above and below on a legal additive box. Hence

\[
H_g\asymp \frac{a_0}{L_{\rm eff}}
\asymp \frac{AC}{gPN},
\qquad
\frac{L_{\rm eff}}{a_0}\asymp\frac{gPN}{AC}=H_g^{-1}.
\]

Poisson gives exactly

\[
\frac1{a_0}\sum_{h\in\mathbb Z}\widehat F_{a_0,c_0}(h/a_0)
 e_{a_0}(N_0h\overline{c_0}).
\]

The `h=0` mode is retained and governed by Route093. G184 audits only the nonzero modes.

For every fixed `J`, smoothness gives

\[
\frac1{a_0}|\widehat F(h/a_0)|
\ll \frac{L_{\rm eff}}{a_0}\log^{O(1)}N
\left(1+\frac{|h|}{H_g}\right)^{-J},
\]

with only `log^{O_K(1)}N` additional derivative/separation losses when the product shares are as small as `log^{-K}N`.

## Primitive reduction `r=(N0 h,a0)`

For fixed nonzero `h`, set

\[
k=N_0h,\qquad r=(k,a_0),\qquad a_0=rq,
\qquad k=rk_1.
\]

Since `a0` is squarefree, `(r,q)=1`. By definition `(k1,q)=1`. The original condition `(c0,a0)=1` says simultaneously `(c0,q)=1` and `(c0,r)=1`. The phase descends exactly:

\[
e_{a_0}(k\overline{c_0})
=e_{rq}(rk_1\overline{c_0})
=e_q(k_1\overline{c_0}).
\]

So the new reciprocal numerator is primitive modulo `q`, as Deng requires.

## Hostile finding: the finite `e|r` sentence in Route095 is incomplete

Route095 says to impose the extra `(c0,r)=1` by inclusion-exclusion over `e|r`, set `c0=en`, and apply Deng at length `C/(ge)`. Taken literally, this misses a condition.

Indeed

\[
1_{(c_0,r)=1}=\sum_{e|(c_0,r)}\mu(e).
\]

After `c0=en`, squarefree Möbius support gives

\[
\mu(e)\mu(en)=\mu(n)1_{(n,e)=1},
\]

not just `mu(n)`. Thus a finite `e|r` expansion leaves the extra restriction `(n,e)=1`, which is not present in Deng's printed theorem. Consequently the claim “worst `e=r` length condition and then apply Deng directly” is not a complete proof.

The geometric length comparison itself is correct if one temporarily grants the missing restriction transfer: with `q~A/(gr)` and `X_e~C/(ge)`, the ratio `q/X_e ~ Ae/(Cr)` is worst at `e=r`, reducing to the expected orientation `A<C` plus the theorem's logarithmic slack. But this does not remove `(n,e)=1`.

## Exact repair using an r-smooth convolution identity

The missing coprimality can be removed without a new external theorem. Let

\[
\mathcal D(r)=\{d\ge1:\operatorname{rad}(d)\mid r\}.
\]

The exact multiplicative identity is

\[
\boxed{
\mu(n)1_{(n,r)=1}
=\sum_{\substack{d|n\\ d\in\mathcal D(r)}}\mu(n/d).
}
\]

At a prime `p|r`, this is the local identity `(1-x)(1+x+x^2+\cdots)=1`; at `p\nmid r` it leaves the local Möbius factor `1-x`. Therefore the restricted `c0` sum becomes

\[
\sum_{d\in\mathcal D(r)}
\sum_{m}
\mu(m)1_{(m,q)=1}
W(dm/X)
 e_q(k_1\bar d\bar m),
\qquad X\asymp C/g.
\]

Because `(r,q)=1`, every `d in D(r)` is coprime to `q`; hence `k1*bar(d)` remains primitive modulo `q`. This is now exactly Deng's coefficient/phase type.

For fixed `sigma>0`,

\[
R_\sigma(r):=\sum_{d\in\mathcal D(r)}d^{-\sigma}
=\prod_{p|r}(1-p^{-\sigma})^{-1}=N^{o(1)}
\]

uniformly for `r<=N^{O(1)}`. The worst case is obtained from small prime factors; standard maximal-order estimates give `log R_sigma=o(log N)`.

Choose fixed `B>3/4` and

\[
D_0=\frac{X}{q\log^B N}.
\]

On a fixed exponent box with `A<C` by a fixed power (or sufficient fixed polylog slack), `D0>=1` eventually.

### Good r-smooth scales `d<=D0`

For `Y=X/d`, one has `Y>=q log^B N`, so certainly

\[
q\le Y/\log^{3/4}Y
\]

for all large `N`. Apply the smooth dyadic Deng estimate and sum over `d`:

\[
S_{\rm good}
\ll N^{o(1)}
\left[
Xq^{-1/2}+X^{4/5}q^{1/5}
\right]
\]

with the printed logarithmic powers absorbed in `N^{o(1)}` / explicit polylogs.

### Large r-smooth scales `d>D0`

Use the trivial inner bound `O(X/d)`. For any fixed `0<eta<1`, Rankin gives

\[
\sum_{d>D_0,d\in\mathcal D(r)}\frac1d
\le D_0^{-(1-\eta)}R_\eta(r),
\]

so

\[
S_{\rm tail}
\ll N^{o(1)}X^\eta q^{1-\eta}.
\]

Thus the exact coprimality repair creates one additional power term, but no uncontrolled factor.

## Restoration of the a,h,r,g sums

For fixed `g,h,r`, write

\[
Q\asymp A/(gr),\qquad X\asymp C/g.
\]

The number of possible `q` in the dyadic `a0=rq` shell is `O(Q)`. The Fourier factor and the number/effective mass of nonzero `h` cancel at the natural scale:

\[
\frac{L_{\rm eff}}{a_0}
\sum_{h\ne0}\left(1+\frac{|h|}{H_g}\right)^{-J}
\ll 1.
\]

For `H_g>=1` this is the usual `H_g^{-1} * H_g`. For `H_g<1`, the left side is `O(H_g^{J-1})`, so the short-H layers are smaller; no fictitious sub-unit frequency block is needed.

After grouping `r=(N0h,a0)` and harmlessly upper-bounding by divisor sums `r|N0h`, the three restored terms are

\[
E_{g,1}
\ll N^{o(1)} C A^{1/2}g^{-3/2},
\]

\[
E_{g,2}
\ll N^{o(1)} A^{6/5}C^{4/5}g^{-2},
\]

and the repair tail

\[
E_{g,\mathrm{tail}}(\eta)
\ll N^{o(1)}A^{2-\eta}C^\eta g^{-2}.
\]

The `r` weights are respectively `r^{-1/2}`, `r^{-6/5}`, and `r^{-(2-eta)}` before their divisor sums. The factors `d(q)`, `R_sigma(r)`, and `sum_{r|N0h}` are all target-uniform `N^{o(1)}` for polynomial-size `h`. The final sums over `g|N` are harmless because the displayed `g` powers exceed 1.

Crucially, the Route092 product-share factor `P` cancels from the `h` normalization (`H_g^{-1}*H_g`), while smoothness and conductor bookkeeping contributes only `log^{O_K(1)}N`. Hence the `N` exponents below are unchanged for shares `>=log^{-K}N`.

## Independent exponent reconstruction

Take the Deng orientation

\[
A=N^\alpha<C=N^\gamma.
\]

The two Route095 exponents are exactly

\[
\boxed{E_{D,1}=\gamma+\alpha/2},
\qquad
\boxed{E_{D,2}=6\alpha/5+4\gamma/5}.
\]

The coprimality-repair tail has exponent

\[
E_{\rm tail}(\eta)=2\alpha+\eta(\gamma-\alpha).
\]

The advertised open Deng wedge is

\[
\boxed{
\alpha<\gamma,
\quad \alpha+2\gamma<2,
\quad 6\alpha+4\gamma<5.
}
\]

Its closure in the first quadrant has vertices

\[
(0,0),\quad(0,1),\quad(1/4,7/8),\quad(1/2,1/2),
\]

with supremal `alpha+gamma=9/8` at `(1/4,7/8)`. Reflecting `alpha,gamma` gives the opposite wing.

The repair tail does not shrink this open polygon. From `alpha<gamma` and `6alpha+4gamma<5`, one gets `10alpha<5`, hence `alpha<1/2`. Therefore at every point of the open wedge one can choose a fixed sufficiently small `eta>0` such that

\[
2\alpha+\eta(\gamma-\alpha)<1.
\]

On any compact subregion, the same `eta` works uniformly. Thus every compact subset of the original Deng wedge retains a fixed power saving after the exact coprimality repair.

## Root line and strict high-high

On `alpha+gamma=1` with `0<alpha<1/2`,

\[
E_{D,1}=1-\alpha/2<1,
\]

\[
E_{D,2}=4/5+2\alpha/5<1.
\]

The repair tail also satisfies `E_tail(eta)<1` for every fixed `eta<1`. Therefore Deng covers every fixed off-center root point on this orientation. The reflected orientation covers `1/2<alpha<1`; the center `(1/2,1/2)` is already certified by Route088/BC with exponent `39/40`. The literal endpoints `alpha=0` or `1` are not part of this fixed-positive-power complete-shell statement.

The Deng wing cannot enter the strict high-high residual `alpha,gamma>1/2`: the smaller exponent in either orientation is forced below `1/2` by the second Deng inequality. Hence Route095 does not enlarge the post-BV strict-high-high frontier, despite its raw enlargement of the BC polygon on asymmetric low-high cells.

## Route093 zero-mode discipline

Everything above controls only `h!=0` for a complete smooth `d>1` shell. It does not estimate or discard the Poisson zero mode.

Route093 may be invoked only after recombining the entire smooth `a,c` shell, with no prime/arithmetic subsector deletion, both divisor scales above its promoted subpower boundary, product shares in the legal range, and `d=1` excluded. Under those conditions its shell zero mode is `O_A(N/log^A N)`. The singular-series major remains the unique cumulative low-boundary main and must not be added again.

The internal `g,r,d` decompositions used in this audit are fully resummed; they do not license deletion of only a prime-modulus or other arithmetic subsector.

## Final hostile classification

- Exact Deng theorem/range and smooth-dyadic transfer: `literature`, checked.
- `g=(a,c)` Poisson box and primitive `r=(N0h,a0)` descent: `proved_lemma`.
- Route095's literal finite `e|r` direct-Deng sentence: `refuted as written` because `(n,e)=1` remains.
- Repaired extra-coprimality transfer using the exact r-smooth convolution plus good/tail split: `proved_lemma` from Deng and elementary estimates.
- Two advertised Deng exponents and the reflected wedge polygon: survive unchanged on every compact open subregion after repair.
- Entire fixed-positive-power root line after adding the Route088 center: survives.
- New strict high-high/post-BV shell coverage: none.
- Goldbach closure: `open`; none claimed.

## Final verification

- `git diff --check -- outputs/G184`: clean.
- Scoped `git status --short -- outputs/G184`: only the new `outputs/G184/` directory.
- Final `RESULT.md` SHA-256: `D11DA9AEFE965261B7C00933B29BEF3313F8A8B9A38A4E083B24220884F753B7`.
