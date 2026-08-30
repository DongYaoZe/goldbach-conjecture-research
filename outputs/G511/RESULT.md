# G511 RESULT — exact low-conductor obstruction after the G496 repair

Date: 2026-08-31
Status: **HOSTILE-CERTIFIED PARTIAL REPAIR + SHARP SMALL-MODULUS PRIME-VARIANCE TARGET. Goldbach OPEN.**

## Verdict

G511 does **not** prove the full unconditional target

\[
\mathcal E_{<K}\ll QX N^{o(1)}.
\]

It does, however, use the actual `prime × prime` structure to shrink the obstruction substantially and to identify the exact theorem range that remains.

The repaired G496 low-conductor packet is

\[
\mathcal E_{<K}
=\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2,
\qquad X=PT_1=QK,\quad Q=N^{1/2}.
\tag{1}
\]

On every tensor-separated Route125 packet,

\[
a_{p,t_1}=\beta_p\delta_{t_1},
\qquad
\sum a_{p,t_1}\chi(pt_1)=P_\chi T_\chi.
\tag{2}
\]

The exact hostile M1 geometry gives

\[
K<N^{1/12},\qquad T_1>K^3,\qquad P>K^4,\qquad Q>K^6,
\tag{3}
\]

and at the limiting excluded top

\[
\boxed{K=N^{1/12},\quad Q=K^6,\quad P=K^4,\quad T_1=K^3,\quad X=K^7.}
\tag{4}
\]

The exact checker also gives the uniform closure margins

\[
\boxed{\frac{PK}{Q}\le N^{-1/12},\qquad
\frac{T_1K}{Q}\le N^{-1/6}.}
\tag{5}
\]

## Certified deletions

### 1. Subpower `K` is already harmless

The generic G496 bound gives

\[
\mathcal E_{<K}\ll X^2N^{o(1)}=QX\,K N^{o(1)}.
\]

Hence

\[
\boxed{K=N^{o(1)}\Longrightarrow \mathcal E_{<K}\ll QX N^{o(1)}.}
\tag{6}
\]

Only fixed-power `K` cells remain.

### 2. Conductors adjacent to `K` are already harmless

For a dyadic conductor block `d~D`, the primitive large sieve gives

\[
\mathcal E_D\ll (D+X/D)X N^{o(1)}.
\]

Since the dangerous ratio is

\[
\frac{X^2/D}{QX}=\frac KD,
\]

all blocks

\[
\boxed{D\ge K(\log N)^{-B}}
\tag{7}
\]

for fixed `B` are already at `QX N^{o(1)}` scale. On a fixed-power K cell, only genuinely separated conductors such as `D<=K^{1-delta}` need a new power-saving theorem.

### 3. Induced-character multiplicities do not recreate the barrier

For squarefree `q=dr~Q`, a primitive `chi* mod d` induces a physical character with the local condition `(pt1,r)=1`. The exact transform is

\[
S_{\chi^*,r}
=(P_{\chi^*}-E_{P,r})(T_{\chi^*}-E_{T,r}),
\tag{8}
\]

where the exclusion sums contain only prime divisors of `r`. The compatible induced copies have total weight

\[
\sum_{r\asymp Q/d}\frac{\mu^2(r)}{\varphi(dr)}
\ll \frac{N^{o(1)}}d.
\tag{9}
\]

The total positive energy of the local exclusion corrections is

\[
\ll K(P^2+T_1^2)N^{o(1)}.
\]

Relative to `QPT1=QX`, the exact M1 ledger yields

\[
\boxed{
\frac{KP^2}{QPT_1}\le N^{-1/3},
\qquad
\frac{KT_1^2}{QPT_1}\le N^{-1/2}.
}
\tag{10}
\]

Thus the induced-character restoration is harmless with fixed-power spare.

There is no usable hidden sign here: the outer squarefree Möbius sign has been lost in the positive variance/Cauchy step, and on the hostile three-prime fiber `kappa(pt1t2)=-8` is constant.

## The exact sufficient theorem

For every dyadic `D<K`, it is enough to prove the random-scale prime spectral variance

\[
\boxed{
\sum_{d\sim D}\sum_{\chi\bmod d}^{*}
\left|\sum_{t_1\sim T_1}\delta_{t_1}\chi(t_1)\right|^2
\ll D^2T_1N^{o(1)}.
}
\tag{11}
\]

Indeed, trivial control on the other prime factor gives

\[
\mathcal E_D
\ll \frac1D P^2(D^2T_1)N^{o(1)}
=P^2DT_1N^{o(1)},
\]

so

\[
\frac{\mathcal E_D}{QX}
\ll \frac{PD}{Q}N^{o(1)}
\le \frac{PK}{Q}N^{o(1)}
\le N^{-1/12+o(1)}.
\tag{12}
\]

The symmetric prime-factor estimate also suffices and has the stronger geometric margin `N^{-1/6}`.

At the hostile top, the required theorem range is exactly

\[
\boxed{D\le K=T_1^{1/3}=P^{1/4}.}
\tag{13}
\]

So the surviving G511 problem is a **small-modulus random-scale Barban–Davenport–Halberstam theorem for the actual prime coefficient**, not an arbitrary-sequence large-sieve problem.

## Literature audit

WeiLi Yao's 2014 BDH theorem for integers with fixed `Omega(n)=k` explicitly handles primitive induction, but its small-modulus conclusion is of size

\[
\pi_k(x)^2(\log x)^{-A},
\]

namely arbitrary logarithmic saving from the `x^2` scale. On a fixed-power K cell this cannot pay the missing `K/D` power.

Gallagher's prime-number theorem, in the Ramaré and Montgomery–Vaughan/Zaccagnini formulations checked here, correctly separates a possible exceptional real primitive character. But its stated polynomial-modulus hypotheses involve absolute constants (`a_0` or `c_3`) not certified to cover the limiting ratios `D<=T_1^{1/3}` or `D<=P^{1/4}`. Its displayed nonexceptional exponential factor is also only a constant-factor saving when the length is a fixed power (`D^3` or `D^4`) of the conductor, not the `D^{-eta}` saving needed deep below `K`.

Therefore the audited literature does **not** prove (11) in the whole G511 range.

## Exact zero-danger diagnostic

For one primitive real character of conductor `d<K` with a near-one zero `beta_chi`, the explicit-formula worst scale gives a semiprime transform of order `X^{beta_chi}`. Its single-character energy relative to `QX=X^2/K` is

\[
\boxed{
R_\chi
\asymp \frac Kd X^{-2(1-\beta_\chi)}N^{o(1)}.
}
\tag{14}
\]

Thus an individual character is potentially critical whenever

\[
\boxed{
1-\beta_\chi
<\frac{\log(K/d)}{2\log X}
}
\tag{15}
\]

up to the fixed logarithmic restoration budget. At the limiting balance `X=K^7`, writing `d=K^theta`, this is

\[
\boxed{1-\beta_\chi<\frac{1-\theta}{14}.}
\tag{16}
\]

A genuine Siegel character is the most extreme member of this danger set, and its induced copies carry the full `1/d` multiplicity weight. But the audited zero-free/BDH inputs do **not** justify the stronger statement that the unique traditional exceptional character is the *only* unresolved character: the G511 danger region (15) is wider than the classical `c/log K` Landau–Page strip.

Accordingly, the exact remaining critical class is:

\[
\boxed{
\text{growing primitive conductors }D\ll K
\text{ whose prime twists have near-one-zero-size excess,}
}
\]

with (15) giving the single-character threshold.

## Conditional diagnostic

Under GRH for the relevant primitive Dirichlet L-functions,

\[
|T_\chi|\ll T_1^{1/2}(\log N)^{O(1)},
\]

so (11) follows immediately from the `O(D^2)` primitive-character count. Consequently GRH would give

\[
\boxed{\mathcal E_{<K}\ll QX N^{-1/12+o(1)}}.
\]

This is only a diagnostic; it is not part of the unconditional route.

## Bottom line

G511 changes the repaired Route207 status as follows:

- **closed:** all subpower-K cells;
- **closed:** all conductor blocks adjacent to K up to polylogarithmic separation;
- **closed:** honest induced-character local-coprimality corrections;
- **open:** fixed-power K cells with genuinely smaller primitive conductors;
- **sharp sufficient input:** random-scale prime spectral variance (11) for `D<=T1^(1/3)=P^(1/4)`;
- **worst explicit obstruction:** an exceptional/near-one-zero primitive character satisfying the danger curve (15).

No unconditional current theorem checked in G511 closes that final small-modulus prime-variance range. Route207 and Goldbach therefore remain **OPEN**.

Exact calculations and source-interface details are preserved in `TRACE.md`, `checker.py`, `checker.out`, and `SOURCES.md`.
