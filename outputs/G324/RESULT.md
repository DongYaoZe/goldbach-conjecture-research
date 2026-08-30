# G324 RESULT — hostile audit certifies the Route125 zero-mode deletion

Date: 2026-08-30
Durable child: `goldbach-g324-260830`
Logical session: `s_0351f1d409b4b629c8660c82`

## Verdict

**Independent hostile certification of the Route125 `h=0` lemma.**

Before this verdict was written I did not read `outputs/G302/RESULT.md` or `outputs/G302/TRACE.md`.

For a central/macroscopic smooth Route125 lifted box

\[
-\sum_{ab+mf=N}
\mu(a)(\mu*\mu)(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f),
\]

with the inherited post-Route111 collar

\[
A\gg N^{1/2}(\log N)^{-B_0}
\]

on the `a`-scale, its Poisson zero frequency satisfies, for every fixed `J>0`,

\[
\boxed{
Z^{(0)}(N)
\ll_J N(\log N)^{-J}+N^{31/32+o(1)}.
}
\tag{G324.1}
\]

This is pointwise for every fixed even `N`; no target average is used.

The hostile checks named in G324 all survive. In particular:

- the substitution `u=mf/N` exactly changes `log(mf)` into `log(Nu)`;
- repeated prime powers in `kappa=mu*mu` are harmless because `kappa(gm_0)` is never falsely factored across `g` and `m_0`;
- the coprime Möbius harmonic sum has an exact semigroup expansion;
- the claimed modulus restriction `Q<=N^(1/8)` is not a real boundary: the same proof is uniform for every fixed-power `Q<=N^C`, and in the application `Q<=N`;
- the `g>N^(1/32)` and semigroup `d>N^(1/16)` tails are each `N^(31/32+o(1))` after restoring the outer factor `N`;
- for `g<=N^(1/32)` and `d<=N^(1/16)`, the surviving ordinary Möbius variable has length at least
  \[
  N^{13/32}(\log N)^{-B_0},
  \]
  so no central/macroscopic post-Route111 box makes it too short;
- all `g|N`, divisor, dyadic and smooth-derivative losses are only polylogarithmic or `N^{o(1)}`.

Therefore the Route125 zero mode is genuinely deleted at `o(N/log N)` scale. This does **not** close Route125: the large-`M`/short-`f` nonzero-frequency region beyond the Bettin--Chandee range remains open. Goldbach remains **OPEN**.

---

## Exact zero-mode reconstruction

Put

\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad (a_0,m_0)=1.
\]

Every solution of `ab+mf=N` has `g|N`; with `K=N/g`,

\[
a_0b+m_0f=K,
\qquad
f\equiv K\overline{m_0}\pmod{a_0}.
\]

The zero term after Poisson in `f` is `a_0^{-1}\int\Psi(f)df`. Now set

\[
u=\frac{mf}{N}=\frac{gm_0f}{N}.
\]

Exactly,

\[
f=\frac{Nu}{gm_0},\qquad
b=\frac{N(1-u)}{ga_0},\qquad
\log(mf)=\log(Nu),
\]

and

\[
\frac1{a_0}df
=\frac{N}{ga_0m_0}\,du.
\]

Hence

\[
\boxed{
Z^{(0)}(N)
=-N\sum_{g|N}\frac1g
\sum_{(a_0,m_0)=1}
\frac{\mu(ga_0)\kappa(gm_0)}{a_0m_0}
\mathcal V_{g,m_0}(a_0),
\qquad \kappa=\mu*\mu,
}
\tag{G324.2}
\]

where `mathcal V` is the smooth `u`-integral. On the inherited macroscopic support `mf,ab>=N/(log N)^C`, one has `log(Nu)\asymp log N`, and the scale-normalized `C^1` norm of `mathcal V` is at most a fixed power of `log N`.

---

## Coprime Möbius harmonic lemma

When `mu(ga_0)` is nonzero, `g` is squarefree and `(a_0,g)=1`; together with `(a_0,m_0)=1`, the oscillating variable is

\[
\mu(a_0)1_{(a_0,Q)=1},\qquad Q=gm_0.
\]

For any `Q`, define

\[
h_Q(d)=1_{\{p|d\Rightarrow p|Q\}}.
\]

Then coefficientwise

\[
\boxed{
\mu(n)1_{(n,Q)=1}=(\mu*h_Q)(n).
}
\tag{G324.3}
\]

Thus, for smooth dyadic `V`,

\[
H_Q(X;V)
:=\sum_n\frac{\mu(n)1_{(n,Q)=1}}nV(n/X)
=
\sum_{d\in\mathcal S(Q)}\frac1d
\sum_k\frac{\mu(k)}kV(dk/X).
\tag{G324.4}
\]

Take `D=N^(1/16)`. For `d<=D`, the inner scale is polynomially long and the `q=1` consequence of Siebert--Wolke gives arbitrary logarithmic saving after partial summation. For `d>D`, Rankin gives

\[
\sum_{\substack{d>D\\d\in\mathcal S(Q)}}\frac1d
\le
D^{-1/2}\prod_{p|Q}(1-p^{-1/2})^{-1}.
\]

For any fixed `C` and `Q<=N^C`, the Euler product is `N^{o(1)}` by an elementary small/large-prime split. Therefore, uniformly for

\[
X\ge N^{15/32}(\log N)^{-C_1},\qquad Q\le N^C,
\]

one has

\[
\boxed{
H_Q(X;V)
\ll_J (\log N)^{-J}+N^{-1/32+o(1)}.
}
\tag{G324.5}
\]

This directly answers the task's `Q<=N^(1/8)` challenge: the argument does not stop there.

---

## Primary theorem audit

Primary source:

**Hartmut Siebert and Dieter Wolke, _Über einige Analoga zum Bombierischen Primzahlsatz_, Mathematische Zeitschrift 122 (1971), 327--341, Korollar 1, journal p.328.**

The original p.328 scan was independently retrieved and visually checked. Corollary 1 states that for every `A>0` there is `B=B(A)>0` such that

\[
\sum_{k\le x^{1/2}/(\log x)^B}
\max_l\max_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv l\pmod k}}\mu(n)
\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{G324.6}
\]

Coefficient: Möbius exactly.
Residues: the displayed Corollary 1 has no reduced-residue restriction; for G324 only `k=1` is used anyway.
Averaging variable: modulus `k`.
Endpoint: maximal over `y<=x`.
Uniformity: `k<=x^(1/2)/(log x)^B`.
G324 application: only the `k=1` nonnegative summand is extracted, giving

\[
\max_{y\le x}\left|\sum_{n\le y}\mu(n)\right|
\ll_J x(\log x)^{-J}.
\]

No fixed-target quantifier is changed.

Murty--Vatwani Proposition 3, p.115, was independently checked as a later restatement of the same all-residue Möbius-BV theorem, but the original Siebert--Wolke source is sufficient here.

---

## Exponent and family-count ledger

Let

\[
G=N^{1/32},\qquad D=N^{1/16}.
\]

### Large `g`

From (G324.2), after absolute values,

\[
|Z^{(0)}_{g>G}|
\ll N(\log N)^{O(1)}
\sum_{\substack{g|N\\g>G}}\frac{\tau(g)}g.
\]

Using `tau(g)<=tau(N)` for `g|N` and the elementary `tau(N)=N^{o(1)}`,

\[
\sum_{\substack{g|N\\g>G}}\frac{\tau(g)}g
\le G^{-1}\tau(N)^2
=N^{-1/32+o(1)}.
\]

Hence

\[
Z^{(0)}_{g>G}\ll N^{31/32+o(1)}.
\]

### Small `g`

For fixed `(g,m_0)`, the Möbius harmonic variable has

\[
X=A/g,\qquad Q=gm_0\le N.
\]

Route111 gives `A>=N^(1/2)(log N)^(-B_0)`. Thus, for `g<=G`,

\[
X\ge N^{15/32}(\log N)^{-B_0}.
\]

Inside the small-semigroup piece `d<=D`, the ordinary Möbius variable has length

\[
X/d\ge N^{13/32}(\log N)^{-B_0}.
\]

So the feared short-variable box does not exist.

After applying (G324.5), the remaining sums satisfy

\[
\sum_{m_0\asymp M/g}\frac{|\kappa(gm_0)|}{m_0}=N^{o(1)},
\qquad
\sum_{g|N}\frac1g=N^{o(1)}.
\]

Therefore

\[
Z^{(0)}_{g\le G}
\ll_J N(\log N)^{-J}+N^{31/32+o(1)}.
\]

Combining the two `g` sectors gives (G324.1).

---

## Repeated prime powers and sign audit

No identity of the form `kappa(gm_0)=kappa(g)kappa(m_0)` is used. That would be false when `(g,m_0)>1`. The proof keeps `kappa(gm_0)` intact until after the `a_0` Möbius cancellation, then uses only

\[
|\kappa(n)|\le\tau(n).
\]

Exact finite checks included

\[
\kappa(4)=1,\quad\kappa(8)=0,\quad\kappa(9)=1,\quad\kappa(12)=-2.
\]

Thus repeated small-prime powers do not invalidate the lemma.

---

## Smooth weights, endpoints, and fixed `N`

The `u` substitution removes the arithmetic-variable coupling in the denominator exactly. On the inherited central/macroscopic support, `u` and `1-u` may be as small as reciprocal polylogarithms but not power-small; consequently `log(Nu)\asymp log N`, and all weight/logarithm derivatives incur only `log(N)^{O(1)}` losses. Arbitrary-log strength in the `q=1` Möbius estimate absorbs these losses.

The log-lift is never applied at `mf=1`; the parent endpoint reductions place this zero-mode box in `mf>=N/(log N)^C`. A polylogarithmic number of dyadic and smooth-separation pieces is harmless.

The target `N` remains fixed throughout. The only imported distribution theorem is used at modulus `1`, so there is no average over targets, shifts, or residue classes depending on `N`.

---

## Finite/exact checker

Before unblinding G302, an exact Python checker verified:

- (G324.3) for all `Q<=80`, `n<=200`;
- the repeated-prime-power `kappa` values above;
- for every `N<=60` and all positive `a,m<N`, the exact gcd/residue parametrization of solutions to `ab+mf=N`;
- the rational Jacobian identity
  \[
  \frac1{a_0}\frac{df}{du}
  =\frac{N}{ga_0m_0}
  =\frac{Ng}{am}.
  \]

All checks passed. They are bug checks, not proof of the infinite asymptotic.

---

## Reusable lemma

**Route125 zero-mode lemma.** Fix constants controlling the smooth dyadic partition and macroscopic endpoint collar. Let a lifted box have `a\asymp A` with

\[
A\ge N^{1/2}(\log N)^{-B_0},
\]

and `mf,ab>=N/(\log N)^C`. Then its Poisson zero frequency in the Route125 `f`-completion obeys, for every fixed `J`,

\[
Z^{(0)}(N)
\ll_J N(\log N)^{-J}+N^{31/32+o(1)}
=o(N/\log N),
\]

uniformly for every fixed even target `N`.

A sufficient coprime-harmonic sublemma is (G324.5), valid uniformly for any fixed-power coprimality modulus `Q<=N^C`.

---

## Goldbach

**OPEN.** The zero mode is certified, but Route125 still has a nonzero-frequency barrier in the large-`M`/short-`f` region outside the present Bettin--Chandee exponent range. This child does not prove the Goldbach conjecture.
