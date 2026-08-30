# Parent Route 107 鈥?completing the short-divisor boundary returns the original Goldbach/M枚bius obstruction

Date: 2026-08-30
Status: **HOSTILE-CERTIFIED exact consistency/no-free-lunch theorem.** G235 independently verified all signs, strict endpoints, Route100 packet identifications, Möbius-BV use, centered sign, and dyadic completion. Scope: full completion/recombination only; a genuinely new pre-completion estimate remains logically possible. Goldbach remains open.

Route102 rewrites the strict high-divisor coefficient as
\[
Q_R=\Lambda-M_R*\Lambda,
\qquad
M_R=\mu_{\le R}*\mathbf1.
\]
A natural pre-Cauchy idea is to expand the short divisor in `M_R`, complete the remaining divisor sum, and use only moduli `d<=R`. G228 discovered that this completion is completely legal 鈥?but the omitted `m=1` faces return exactly the two classical fixed-target obstructions already isolated in Route085.

Route107 records this as a no-free-lunch consistency theorem.

Put
\[
A_R:=\mu_{\le R}*\log=M_R*\Lambda.
\tag{107.1}
\]
Then Route102 gives
\[
\boxed{Q_R=\Lambda-A_R.}
\tag{107.2}
\]
For additive convolution at fixed `N`, write
\[
(f\oplus g)(N):=\sum_{x+y=N}f(x)g(y).
\tag{107.3}
\]

---

## 1. Ordinary strict-high-high packet

Route102 gives exactly
\[
\mathcal H_R^{(0)}=Q_R\oplus Q_R.
\tag{107.4}
\]
Using (107.2),
\[
\boxed{
\mathcal H_R^{(0)}
=r_\Lambda-2(\Lambda\oplus A_R)+(A_R\oplus A_R),
}
\tag{107.5}
\]
where
\[
r_\Lambda=\Lambda\oplus\Lambda.
\]

The two completed packets on the right are exactly Route100 low-boundary objects.

First,
\[
(\Lambda\oplus A_R)(N)
=\sum_{c\le R}\mu(c)
  \sum_{d<N/c}\log d\,\Lambda(N-cd).
\tag{107.6}
\]
This is the ordinary `d>1` part of Route100's low-`c` packet. Its omitted centered `d=1` atom is
\[
\mathfrak S(N)\sum_{c\le R}\mu(c)\Lambda(N-c)
=O_A(N\log^{-A}N),
\tag{107.7}
\]
by the crude subpower bound already used in Route100. Hence Route100/G219 implies
\[
\boxed{
(\Lambda\oplus A_R)(N)
=\mathfrak S(N)N+O_A(N\log^{-A}N).
}
\tag{107.8}
\]

Second,
\[
(A_R\oplus A_R)(N)
=\sum_{a,c\le R}\mu(a)\mu(c)
  \sum_{ab+cd=N}\log b\log d,
\tag{107.9}
\]
which is the ordinary log-log part of Route100's low-low overlap. The centered `d=1` low-low atom is `O(\mathfrak S R^2\log N)`, arbitrary-log negligible. Thus G219 gives
\[
\boxed{
(A_R\oplus A_R)(N)
=\mathfrak S(N)N+O_A(N\log^{-A}N).
}
\tag{107.10}
\]

Substituting (107.8)--(107.10) into (107.5),
\[
\boxed{
\mathcal H_R^{(0)}(N)
=r_\Lambda(N)-\mathfrak S(N)N
+O_A(N\log^{-A}N).
}
\tag{107.11}
\]

Therefore a theorem proving
\[
\mathcal H_R^{(0)}(N)=o(N/\log N)
\]
for every sufficiently large even `N` would already prove the corresponding pointwise binary von-Mangoldt Goldbach asymptotic
\[
r_\Lambda(N)=\mathfrak S(N)N+o(N/\log N).
\]
The Route102 ordinary boundary is a useful coordinate, but after complete short-divisor summation its total scalar is exactly the ordinary Goldbach error up to the already-certified low-boundary error.

---

## 2. Centered boundary packet

Route102 defines
\[
\mathcal E_R(N)
:=\sum_{\substack{x+y=N\\y>R}}Q_R(x)\mu(y).
\tag{107.12}
\]
Let
\[
C_\mu(N):=(\Lambda\oplus\mu)(N)
=\sum_{m<N}\Lambda(N-m)\mu(m),
\tag{107.13}
\]
which is exactly Route085's centered M枚bius correlation.

First complete the `y` range. The omitted collar satisfies
\[
\left|
\sum_{\substack{x+y=N\\y\le R}}Q_R(x)\mu(y)
\right|
\le R\max_{n\le N}|Q_R(n)|.
\tag{107.14}
\]
From the divisor definition,
\[
|Q_R(n)|\le \tau(n)\log N=N^{o(1)},
\]
so with `R=N^{o(1)}` the collar is
\[
O_A(N\log^{-A}N)
\tag{107.15}
\]
for every fixed `A`.

Using `Q_R=\Lambda-A_R`,
\[
Q_R\oplus\mu
=C_\mu-(A_R\oplus\mu).
\tag{107.16}
\]
But
\[
(A_R\oplus\mu)(N)
=\sum_{d\le R}\mu(d)
  \sum_{dt+y=N}\log t\,\mu(y),
\tag{107.17}
\]
which is precisely the Route100 low-`a` M枚bius-progression packet after the complete divisor sum. Murty--Vatwani/Siebert--Wolke M枚bius Bombieri--Vinogradov plus Abel summation, as audited by G219, gives
\[
\boxed{A_R\oplus\mu=O_A(N\log^{-A}N).}
\tag{107.18}
\]
Therefore
\[
\boxed{
\mathcal E_R(N)
=C_\mu(N)+O_A(N\log^{-A}N).
}
\tag{107.19}
\]

Thus a theorem giving `\mathcal E_R=o(N/log N)` pointwise would require the corresponding fixed-shift prime--M枚bius cancellation at exactly that scale. Completing the short divisor does not remove this correlation; it exposes it as the missing `m=1` face.

---

## 3. Full Route086 strict-high-high packet

Route102 gives
\[
\mathcal H_R
=\mathcal H_R^{(0)}+\mathfrak S(N)\mathcal E_R.
\tag{107.20}
\]
Combining (107.11) and (107.19),
\[
\boxed{
\mathcal H_R(N)
=r_\Lambda(N)-\mathfrak S(N)N
+\mathfrak S(N)C_\mu(N)
+O_A(N\log^{-A}N).
}
\tag{107.21}
\]
Equivalently, with Route086
\[
T_N=r_\Lambda+\mathfrak S C_\mu,
\]
\[
\boxed{
\mathcal H_R(N)=T_N-\mathfrak S(N)N+O_A(N\log^{-A}N).
}
\tag{107.22}
\]
This is exactly consistent with Route100's independent inclusion--exclusion theorem and Route085's minor-only coordinate.

So the entire chain closes into a consistency triangle:

- Route100: low-boundary union extracts one `\mathfrak S N` main;
- Routes102/106: high-high divisor parity can be exactly recombined to boundary coefficients;
- Route107: completing those boundary coefficients restores `r_\Lambda-\mathfrak S N` and `C_\mu` separately.

There is no contradiction and no free analytic saving.

---

## 4. Where a genuinely new proof must act

Route107 does **not** make Routes102/106 useless. It says exactly where their potential lies.

If one completes all short-divisor sums before applying a new theorem, the original hard scalars return. Therefore any genuine gain must occur **before full completion**, while retaining one of the special boundary structures:

1. giant-prime times subpower cutoff crossings from Route106;
2. the signed small-radical coefficient from Route105;
3. the coupled ordinary + centered boundary before separating them into (107.11) and (107.19);
4. a dispersion/circle transformation that preserves cancellation between boundary classes before Cauchy.

A theorem that merely estimates the fully completed ordinary and centered packets separately is asking for essentially the original Goldbach and prime--M枚bius problems.

---

## 5. Classification

- `A_R=mu_{<=R}*log=M_R*Lambda`: **EXACT**.
- `Q_R=Lambda-A_R`: **EXACT**.
- ordinary completion identity (107.5): **EXACT**.
- `Lambda鈯旳_R=S(N)N+small`: **Route100/G219 certified**.
- `A_R鈯旳_R=S(N)N+small`: **Route100/G219 certified**.
- `H_R^(0)=r_Lambda-S(N)N+small`: **PROVED consequence**.
- centered short-divisor completion `A_R鈯昺u=small`: **M枚bius-BV / G219 certified**.
- low-y collar in `E_R`: **subpower negligible**.
- `E_R=C_mu+small`: **PROVED consequence**.
- full `H_R=T_N-S(N)N+small`: **PROVED consistency with Route100/085**.
- completing Route102 boundary before the decisive estimate creates a new easier scalar: **FALSE**.
- potential gain from an incomplete/pre-Cauchy boundary theorem: **OPEN**.
- Goldbach conjecture: **OPEN**.

## G235 independent audit
G235 independently checked the identities with exact formal logarithm bases for 382 even-target/cutoff cases and re-read Murty--Vatwani Proposition 3. In particular E_R=+C_mu+small; the opposite sign in G228 belongs to the auxiliary coefficient A_R-Lambda=-Q_R. The audit confirms Route107 as a no-free-lunch statement for **full completion**, not a theorem excluding all incomplete or pre-Cauchy boundary estimates.

