# G403 PROVISIONAL — blind hostile duplicate of FS Lemma 2.7 one-medium deletion

Date: 2026-08-30
Status: **BLIND PROVISIONAL FROZEN BEFORE READING G396. Goldbach OPEN.**

## Reading discipline

Before freezing this file I read only the required independent inputs: `00_RESEARCH_PROTOCOL.md`, `tasks/G403.md`, Routes 153/156/158/162, G381, and the primary Fouvry–Shparlinski 2011 paper. I did **not** read `outputs/G396/RESULT.md`, `outputs/G396/TRACE.md`, `synthesis/PARENT_ROUTE_165_wave9_live_obstruction_map.md`, or any synthesis derived from G396.

## Verdict

**PASS, with the usual fixed-margin/whole-anatomy scope guardrails.**

Fouvry–Shparlinski Lemma 2.7 gives a legal tagged-prime theorem for the Route162 one-medium survivor. After restoring the entire `q` family and Route125 Poisson-frequency ledger, its exact power-saving window is

\[
\boxed{2\beta-\frac34<\tau<1-\beta.}
\]

In the Route162 strip

\[
\frac{15}{28}<\beta<\frac{13}{24},
\qquad
b:=\frac32-2\beta\le \tau\le c:=12\beta-6,
\]

the lower Lemma-2.7 inequality is automatically satisfied with room because

\[
b-\left(2\beta-\frac34\right)=\frac94-4\beta>0
\]
throughout the strip. The upper inequality meets the Route162 upper endpoint at

\[
c=1-\beta
\iff 12\beta-6=1-\beta
\iff \boxed{\beta=\frac7{13}}.
\]

Therefore, away from transition collars:

- for `15/28 < beta < 7/13`, **the entire one-medium prime interval is deleted** by Lemma 2.7;
- for `7/13 < beta < 13/24`, the deleted part is
  \[
  b\lesssim \tau<1-\beta,
  \]
  while the surviving one-medium tail is
  \[
  \boxed{1-\beta\lesssim\tau\lesssim c};
  \]
- at `beta=7/13`, the top point `tau=c=1-beta=6/13` is exactly a zero-margin boundary and is not a fixed-power theorem point.

The same theorem is uniform in arbitrary bounded inner coefficients, so the Route158 equal-weight selector promotes this tagged theorem to a **whole-`u` primitive-squarefree deletion** whenever the one-medium survivor contains a Lemma-2.7-good medium prime.

This does not delete the all-tiny core, squareparts, or any residual upper tail beyond `tau=1-beta`; Goldbach remains open.

---

## 1. Primary source and literal Lemma 2.7

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arithmetica 150 (2011), 285–314, DOI `10.4064/aa150-3-5`.

The source defines, on printed pp. 294–295,

\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\substack{1\le \ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{1\le m\le M_\ell\\(m,q)=1}}
\beta_m e_q(a\overline{\ell m})
\right|,
\]

under:

1. `(a,q)=1`, `q>=1`;
2. `L,M` positive integers;
3. `1<=M_l<=M` may vary with `l`;
4. `beta=(beta_m)_{m<=M}` is one fixed finite complex sequence.

Lemma 2.7, printed p. 296, adds the condition

\[
\boxed{L,M\le q}
\]

and states, for every fixed `epsilon>0`,

\[
\boxed{
S(a,q,\beta,L,M,(M_\ell))
\ll \|\beta\|_\infty q^\varepsilon
\left(LM^{1/2}+q^{1/4}L^{1/2}M\right).
}
\]

It is an **individual-modulus** estimate; unlike Corollary 2.6 it does not itself sum over `q`.

---

## 2. Exact theorem-facing Route162 component

Use

\[
Q=N^{1/2},\qquad P=N^\tau,\qquad R=N^{\beta-\tau},\qquad PR=N^{\beta+o(1)}.
\]

Put the peeled prime `p~P` in the outer reciprocal variable `ell` and the complete signed residual in the arbitrary inner coefficient:

\[
\boxed{
\beta_r=\mu^2(r)\kappa(r)1_{r\sim R},\qquad \kappa=\mu*\mu.
}
\]

For squarefree `r`, `|kappa(r)|=2^{omega(r)}<=tau(r)=N^{o(1)}`. The source only pays `||beta||_infty`, so there is no need to open `kappa(r)` or destroy its signs.

The primitive post-Poisson reciprocal phase has the form

\[
e_q(K_j\overline{pr}),
\]

with fixed adversarial target information contained in `K_j`; on primitive layers `(K_j,q)=1`, Lemma 2.7 is uniform in this numerator.

---

## 3. Exact bounded-variation weight interface

The exact Route125 post-Poisson amplitude depends smoothly on `(q,p,r,j,N)`. This does not force a forbidden `p`-dependent inner arithmetic coefficient.

The source already permits variable inner cutoffs `M_l`. Exactly as in G381, for fixed `(q,p,j)` normalize the analytic `r`-weight as `w_{q,p,j}(r)`. On a central/macroscopic smooth cell,

\[
\|w_{q,p,j}\|_\infty+\operatorname{Var}_{r\asymp R}w_{q,p,j}
\ll (\log N)^C.
\]

Abel summation yields

\[
\left|\sum_r\beta_r w_{q,p,j}(r)e_q(K_j\overline{pr})\right|
\ll (\log N)^C
\max_T\left|\sum_{r\le T}\beta_r e_q(K_j\overline{pr})\right|.
\]

Choosing the maximizing `T=M_p` uses exactly the source's permitted `M_l` architecture. Hence Lemma 2.7 survives the exact Route125 analytic weight at only polylogarithmic cost, with the arithmetic residual sequence fixed independently of `p` and `q`.

After this inner absolute value is formed, the outer prime sum may be enlarged to all integers `ell~P`; this is a legal inequality and introduces no prime powers into the arithmetic identity.

---

## 4. Restoring the q family and deriving the exponent window

For a fixed material frequency, Lemma 2.7 at each `q~Q` gives

\[
P R^{1/2}+Q^{1/4}P^{1/2}R
\]

up to `N^{o(1)}`. Summing the full `q~Q` family gives

\[
\boxed{
B_{2.7}
\ll N^{o(1)}
\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right).
}
\]

Substitute `Q=N^{1/2}`, `P=N^tau`, `R=N^{beta-tau}`. The two exponents are

\[
E_1=\frac12+\frac\beta2+\frac\tau2,
\]

and

\[
E_2=\frac58+\beta-\frac\tau2.
\]

Thus both are `<1` with fixed power margin iff

\[
\tau<1-\beta
\]

and

\[
\tau>2\beta-\frac34.
\]

Hence the exact open theorem window is

\[
\boxed{2\beta-\frac34<\tau<1-\beta.}
\]

The corresponding raw exponent margin is

\[
\boxed{
\Delta_{2.7}(\beta,\tau)
=\frac12\min\left\{
\tau-\left(2\beta-\frac34\right),
(1-\beta)-\tau
\right\}.
}
\]

---

## 5. Route125 frequency restoration

Since `MF~N`,

\[
F=N^{1-\beta+o(1)},
\qquad
H=Q/F=N^{\beta-1/2+o(1)}.
\]

For material frequencies `1<=|j|<=HN^eta`, the Poisson prefactor times the frequency count is

\[
\frac FQ\cdot HN^\eta=N^\eta.
\]

Thus a fixed interior Lemma-2.7 point retains power saving after choosing `eta<Delta_{2.7}`. Frequencies beyond `HN^eta` are killed by arbitrary-order smooth Fourier decay; the full absolute `q,p,r` family is only

\[
QPR=N^{1/2+\beta+o(1)}.
\]

No hidden polynomial frequency-family loss occurs.

---

## 6. Source length conditions

Lemma 2.7 requires `P,R<=q`.

On the claimed window,

\[
\tau<1-\beta<\frac12
\]

because `beta>1/2`, so `P<Q` with fixed margin at any interior point.

Also

\[
\beta-\tau<\beta-\left(2\beta-\frac34\right)=\frac34-\beta<\frac14<\frac12,
\]

so `R<Q` automatically with ample margin.

Inside the actual Route162 one-medium band this is even stronger: `tau>=b=3/2-2beta`, hence

\[
\log_N R\le \beta-b=3\beta-\frac32=a\le\frac18
\]

at the top of the strip.

Thus there is no literal root-modulus length obstruction.

---

## 7. Intersection with the Route162 one-medium band

Route162 gives, for `15/28<beta<13/24`, the one-medium survivor

\[
b\le\tau\le c,
\qquad
b=\frac32-2\beta,
\qquad
c=12\beta-6.
\]

### Lower edge

\[
b-\left(2\beta-\frac34\right)
=\frac94-4\beta.
\]

At `beta=13/24` this equals `1/12>0`; hence the entire Route162 medium interval lies strictly above the Lemma-2.7 lower boundary throughout the strip.

### Upper edge and breakpoint

\[
(1-\beta)-c=7-13\beta.
\]

Hence

\[
c<1-\beta\iff\beta<\frac7{13},
\]

with equality exactly at `beta=7/13`.

Consequently the new anatomy is:

\[
\boxed{
\frac{15}{28}<\beta<\frac7{13}:
\text{ all one-medium cells are Lemma-2.7-good}
}
\]

and

\[
\boxed{
\frac7{13}<\beta<\frac{13}{24}:
\text{ only }1-\beta\lesssim\tau\lesssim c
\text{ remains from one-medium.}
}
\]

All statements are fixed-margin dyadic statements; `tau=1-beta` is a new transition collar.

---

## 8. p|r and coprimality

The exact squarefree peel has `p\nmid r`. This condition is outer-variable dependent and cannot be hidden inside one fixed inner sequence. Remove it before Lemma 2.7 and subtract the artificial diagonal `r=ps`.

The already audited Route125 diagonal ledger gives

\[
T_{p\mid r}\ll N^{1/2+\beta-\tau+o(1)}.
\]

On the Lemma-2.7 window,

\[
\frac12+\beta-\tau
<\frac12+\beta-\left(2\beta-\frac34\right)
=\frac54-\beta<\frac34
\]

for `beta>1/2`, so this correction is strongly power-saving. The equal-weight selector denominator only decreases the residual coefficient and does not worsen the estimate.

The source requires `(p,q)=(r,q)=1`; these are exactly the reciprocal-invertibility conditions on the primitive Route125 component. No target averaging is used.

---

## 9. Nonprimitive numerator descent

For material frequency `j`, let

\[
d=(K_j,q),\qquad q=dq',\qquad K_j=dK'_j,
\qquad (K'_j,q')=1.
\]

Then exactly

\[
e_q(K_j\overline{pr})=e_{q'}(K'_j\overline{pr}).
\]

On layers with `P,R<=q'`, summing Lemma 2.7 over the descended family `q'~Q/d` gives

\[
\ll N^{o(1)}
\left(
\frac Qd PR^{1/2}
+\left(\frac Qd\right)^{5/4}P^{1/2}R
\right),
\]

so every positive power of `d` is favorable. For each `j`, only `N^{o(1)}` exact divisor layers occur. The original Poisson prefactor `F/Q` and original material frequency length `H=Q/F` remain unchanged; one must not replace them by `F/q'` or `q'/F`.

When `q'<max(P,R)`, Lemma 2.7 is not source-legal. Route156's exact large-gcd isolation is theorem-independent at this stage and gives

\[
T_{\rm large\ gcd}
\ll M\max(P,R)N^{o(1)}.
\]

In the one-medium band `P>R`, hence

\[
T_{\rm large\ gcd}\ll N^{\beta+\tau+o(1)}.
\]

This is power-saving precisely when

\[
\tau<1-\beta,
\]

the same upper inequality already required by Lemma 2.7. Thus all exact nonprimitive numerator-gcd layers are closed throughout every fixed interior point of the claimed window. At `tau=1-beta` this crude large-gcd bound is only size `N^{1+o(1)}`, confirming that the equality line must remain a collar.

---

## 10. Whole-u selector promotion

Lemma 2.7 is uniform for one arbitrary fixed inner complex sequence through only `||beta||_infty`. Therefore Route158 applies verbatim.

Let `G` be the deterministic union of Lemma-2.7-good prime dyadic cells and define

\[
\Omega_G(u)=\#\{p\mid u:p\in G\},
\qquad
\lambda_p(u)=\frac{1_G(p)}{\Omega_G(u)}.
\]

For squarefree `u=pr` and `p in G`, the theorem-facing residual becomes

\[
\boxed{
\beta_r^{(G)}
=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)},
}
\]

which is independent of the outer selected prime `p`, modulus, frequency, and fixed numerator, and satisfies

\[
|\beta_r^{(G)}|\le|\kappa(r)|\le\tau(r)=N^{o(1)}.
\]

Hence every primitive squarefree `u`-fiber containing a Lemma-2.7-good prime is deleted as a **whole fiber**, not merely as one tagged component.

Applied to the Route162 one-medium shape, this removes the whole one-medium survivor for `15/28<beta<7/13` (away from beta/tau collars). For `7/13<beta<13/24`, only the unique medium-prime tail `1-beta\lesssim tau\lesssim c` remains.

---

## 11. Hostile failure search

I tried the following failure modes and found no fatal point:

1. **Wrong use of a q-average theorem:** no; Lemma 2.7 is individual-q and the explicit extra factor `Q` was restored.
2. **Missing Route125 frequencies:** no; `H(F/Q)=1` at power scale, with `N^eta` buffer and Fourier tail.
3. **Inner coefficient depends on outer p:** no; bounded variation + Abel + source `M_l` leaves one fixed residual sequence.
4. **Outer prime restriction incompatible with Lemma 2.7:** no; enlarge primes to integers only after the inner absolute value.
5. **Source lengths fail:** no at root scale; after descent the failing layers are covered by the same large-gcd trivial estimate, which is saving exactly below `tau=1-beta`.
6. **p|r coupling:** removable with a strongly power-saving diagonal.
7. **Selector destroys coefficient independence:** no; equal weighting produces `kappa(r)/(1+Omega_G(r))`.
8. **Fixed target N averaged away:** no; primitive numerator uniformity is pointwise in `a`, and exact gcd descent handles nonprimitive numerator layers.
9. **Endpoint overclaim:** yes if one writes closed inequalities. Both `tau=2beta-3/4` and `tau=1-beta` are zero-margin lines; `beta=7/13, tau=6/13` is therefore a retained transition point/collar.

## Provisional promotion statement

**proved_lemma + literature-dependent attachment, blind provisional:** for any compact dyadic cell strictly inside

\[
\frac{15}{28}<\beta<\frac{13}{24},
\qquad
b\le\tau\le c,
\qquad
2\beta-\frac34<\tau<1-\beta,
\]

the complete Route125 one-medium primitive-squarefree component, including exact analytic weights, complete `q` family, all material frequencies, `p|r` correction and arbitrary exact numerator-gcd descent, is `O(N^{1-\delta})` for some fixed `delta>0`. By Route158 this is a whole-`u` deletion on primitive squarefree fibers containing such a medium prime.

The resulting new breakpoint is `beta=7/13`; no Goldbach closure follows.

**Goldbach remains OPEN.**
