# G626 BLIND PROVISIONAL — U1 equality residual density and proportional-ratio hierarchy

Date: 2026-08-31
Blind stage: frozen before reading `outputs/G617`, Route280, Route286, or syntheses derived from them.

## Provisional verdict

**PROVED STRUCTURAL / LOCAL SUPPORT STATEMENTS, WITH GLOBAL CLOSURE OPEN.**

At exact U1 equality

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\]

fix one adversarial even target `N`, one normalized compact equality cell, one prime `n\asymp P`, and one fixed nonzero bounded shift `k` unless stated otherwise.

Let the deterministic residual family carry a one-count magnitude weight `w_R(r)>=0` after all duplicate representations have been removed, and put

\[
W_R:=\sum_{r\asymp R} w_R(r).
\]

Physical Möbius / kappa signs are retained before positivity. Once the Selberg support bound is invoked, `w_R` is a magnitude and no later sign cancellation is reused.

### 1. Nonzero equality shift: density squares

From the certified equality geometry,

\[
h_2r_1p_1-h_1r_2p_2=kn,\qquad k\ne0,
\]

and

\[
g=(h_2r_1,h_1r_2)\mid k.
\]

After division by `g`, the giant primes lie on two admissible coprime linear forms. Vaughan's Selberg Theorem 1 plus the dimension-two twin-prime calculation gives a local prime-pair support factor `L^{-2+o(1)}` on a fixed-power parameter interval.

For fixed `g|k`, dropping all residual divisibility restrictions only enlarges the support. The prime-pair parameter interval has length

\[
T_0\ll \frac{Gg}{R\max(|h_1|,|h_2|)}.
\]

Hence

\[
\begin{aligned}
\mathcal I_{n,k}^{\ne0}
&\ll L^{-2+o(1)}
\sum_{g\mid k}\frac{Gg}{R}
\sum_{h_1,h_2\asymp H}\frac1{\max(|h_1|,|h_2|)}
\,W_R^2\\
&\ll_k P\left(\frac{W_R}{R}\right)^2L^{-2+o(1)},
\end{aligned}
\]

because `sum 1/max(h1,h2) << H` and `GHR=P`.

Therefore the requested general density statement is

\[
\boxed{
W_R\le R L^{-\delta+o(1)}
\Longrightarrow
\mathcal I_{n,k}^{\ne0}
\ll_k P L^{-2-2\delta+o(1)}.
}
\]

This is a **raw/local support theorem**. A polylogarithmic family of shifts or material-frequency enlargement must be charged explicitly; no free global restoration is inferred.

For a one-count residual consisting of exactly `J` primes in fixed prescribed positive-power windows, the prescribed-window one-count density is `W_R/R=L^{-J+o(1)}`. Thus

\[
\boxed{
\mathcal I_{n,k}^{J\text{-window},\ne0}
\ll_k P L^{-2J-2+o(1)}.
}
\]

This statement is only for the prescribed windows. It does **not** imply any density theorem for unrestricted `Omega(r)=J`.

### 2. Zero shift needs ratio energy, not just W_R

For `k=0`, the certified exact proportional parameterization is

\[
p_1=p_2=p,
\qquad
r_1=as,\quad r_2=bs,
\qquad
h_1=\sigma a d,\quad h_2=\sigma b d,
\qquad (a,b)=1.
\]

Thus the invariant object is the residual ratio correlation

\[
\mathcal C_R(a,b)
:=\sum_s w_R(as)w_R(bs)
1_{as,bs\in\mathcal R_R},
\qquad (a,b)=1.
\]

A fixed ratio face contributes, at support level,

\[
\mathcal I_{n,0}(a,b)
\ll
\frac{G}{L}
\left(\frac{H}{\max(a,b)}+1\right)
\mathcal C_R(a,b),
\]

subject to the compact physical ratio intervals. Consequently `W_R` by itself does not determine the zero-shift floor: two residual families with the same one-count density may have very different multiplicative ratio energies.

A nonliteral proportional face can exist only if the reduced residual quotients fit inside the `h` scale:

\[
\boxed{\max(a,b)\ll H=R^{1/2}}
\]

(up to the fixed compact cell constants). This is the scale criterion behind the ratio hierarchy.

On squarefree residual support,

\[
\mu(r_1)\mu(r_2)=\mu(a)\mu(b),
\]

so the common residual factor `s` has lost its Möbius sign. Any remaining kappa/root-number sign must be retained until the actual centering or cancellation step; after a positive norm it cannot be invoked again.

### 3. Exact hierarchy for J prescribed prime windows

Assume first a canonical one-count model with pairwise disjoint labelled windows

\[
q_j\asymp X_j=R^{\alpha_j+o(1)},
\qquad \alpha_j>0,
\qquad \sum_{j=1}^J\alpha_j=1,
\]

and

\[
r=\prod_{j=1}^J q_j.
\]

For two residual copies, let `S` be the set of windows where the two chosen primes differ. Then the common gcd is the product of the matched-window primes and

\[
a=\prod_{j\in S}q_{1,j},
\qquad
b=\prod_{j\in S}q_{2,j}.
\]

Write

\[
A_S:=\prod_{j\in S}X_j
=R^{\alpha(S)+o(1)},
\qquad
\alpha(S):=\sum_{j\in S}\alpha_j.
\]

The proportional face indexed by `S` is structurally possible exactly when

\[
\boxed{A_S\ll H}
\]

with the fixed compact ratio compatibility, i.e. away from constant-factor endpoints

\[
\boxed{\alpha(S)\le \frac12.}
\]

The literal diagonal is `S=emptyset`.

If `m=|S|`, the residual-pair one-count support has scale

\[
\frac{R A_S}{L^{J+m+o(1)}}:
\]

a matched window contributes one prime density, while an unmatched window contributes two. The common giant prime contributes `G/L`, and the proportional `h` parameter contributes `H/A_S`. Hence every surviving `m`-swap face has raw support scale

\[
\boxed{
\mathcal I_{n,0}(S)
\asymp_{\rm support}
P L^{-J-m-1+o(1)}.
}
\]

This is a density hierarchy, not an asymptotic theorem for the signed physical packet.

In particular:

- literal diagonal `m=0`: `P L^{-J-1+o(1)}`;
- one-window swap `S={j}`: survives iff `X_j\ll H`, and then has scale `P L^{-J-2+o(1)}`;
- a higher swap set survives iff the product of its window scales is at most `H`;
- among surviving nonliteral faces, the smallest swap cardinality gives the weakest logarithmic decay.

For fixed `J` prime residuals, `mu(r_1)mu(r_2)=+1`; equivalently on an `m`-swap face `mu(a)mu(b)=+1`. Thus no Möbius cancellation is available between the two energy copies. Other physical signs are not discarded until positivity and are not reused after positivity.

If prescribed windows overlap, the slot-subset language is not invariant. One must first enforce the stated one-count convention and classify by the actual reduced quotient pair `(a,b)` after `s=(r_1,r_2)` is removed. Overlapping-window permutations may represent the same ratio face and must not be double-counted.

### 4. Prime residual J=1 is exceptional

For `J=1`, the unique prime residual has size

\[
r\asymp R=H^2.
\]

If `r_1\ne r_2`, then after removing the gcd `s=1`,

\[
a=r_1\asymp R,
\qquad b=r_2\asymp R,
\]

which cannot fit `h_1,h_2\asymp H`. Therefore

\[
\boxed{J=1:\quad k=0\text{ proportional support }=\text{ literal diagonal}.}
\]

Its diagonal support is `P L^{-2+o(1)}`, while the nonzero support is `P L^{-4+o(1)}`, matching the expected prime-residual hierarchy.

For `J>=3`, some `alpha_j<=1/3<1/2`, so at least one one-window ratio scale is structurally allowed (subject only to the fixed compact ratio cell). For `J=2`, at least one `alpha_j<=1/2`; equality at `1/2` is a constant-factor endpoint case and must be checked against the actual window/cell constants.

### 5. What the two centerings remove

**Full proportional centering** subtracts the entire `k=0` Gram indexed by every admissible reduced ratio `(a,b)`. It removes:

- the literal diagonal;
- all one-window swap faces;
- all higher swap / permutation ratio faces satisfying the `H`-scale criterion;
- the corresponding physical signs as part of the exact Gram subtraction.

After exact full proportional centering, the remaining raw support is the nonzero-shift family, hence the density-squared bound above.

**Literal-diagonal compensation only** removes `S=emptyset`. It leaves every nonliteral proportional face with `max(a,b)\ll H`. For `J>=2` such faces generally exist; a one-window face, when present, has scale

\[
P L^{-J-2+o(1)},
\]

which is larger than the nonzero-shift scale `P L^{-2J-2+o(1)}` by `L^{J+o(1)}`. Therefore literal-diagonal compensation is not equivalent to proportional centering except in the prime-residual `J=1` case (or in an specially engineered window system where every nonempty reduced quotient exceeds `H`).

## Blind finite diagnostic

`outputs/G626/blind_ratio_check.py` was written without reading G617/Route280/Route286. It verifies the exact gcd/proportional parameterization, exhibits a surviving small-window one-swap face, excludes a large-window swap by the quotient-scale criterion, and checks that a `J=1` prime residual with residual scale much larger than `H` has diagonal-only zero-shift support.

Output:

`G626 blind ratio checker: PASS`.

## Blind-stage classification

- General nonzero support `P(W_R/R)^2 L^{-2+o(1)}`: **proved local support consequence** of the certified equality geometry plus the directly checked Selberg source interface.
- `W_R<=R L^{-delta+o(1)}` implies `P L^{-2-2delta+o(1)}`: **proved local support consequence**.
- Prescribed `J` prime windows give nonzero scale `P L^{-2J-2+o(1)}`: **proved within the prescribed-window one-count model; no unrestricted Omega inference**.
- General zero shift depends on ratio energy `C_R(a,b)`, not only one-count density: **proved structural statement**.
- `J`-window ratio-face survival criterion `A_S<=H` / `alpha(S)<=1/2`: **proved structural statement**.
- `m`-swap raw support hierarchy `P L^{-J-m-1+o(1)}`: **proved support bookkeeping for fixed prescribed disjoint labelled windows**.
- `J=1` proportional zero shift equals literal diagonal: **proved structural statement**.
- Full proportional centering removes all `k=0` ratio faces: **exact by definition of the full Gram subtraction**.
- Literal diagonal removes all zero shift for general `J`: **false in general**.
- Global restored U1 equality closure: **OPEN**.
- Goldbach conjecture: **OPEN**.

## Primary source checked directly

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025, local PDF SHA-256
`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.
Directly checked PDF Theorem 1 (page 101) and the twin-prime dimension-two calculation (pp. 128-151), which yields the two-log upper-bound scale. No stronger sieve statement is imported.

Goldbach remains **OPEN**.
