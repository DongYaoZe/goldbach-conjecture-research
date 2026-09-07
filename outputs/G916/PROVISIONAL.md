# G916 PROVISIONAL — strict-blind Stage-A A1 cancellation from the actual Poisson coefficient

Date: 2026-09-01 (+08:00)

## Blind fence

This provisional was written **before reading `outputs/G865/**` or any G865-derived synthesis/result**.  The derivation starts from frozen G819/G820 and pre-G865 Route125/U1 ancestry.  It is therefore an independent strict-blind duplicate as requested by `tasks/G916.md`.

## Verdict before unblinding

\[
\boxed{\textbf{A1 ON COMPACT STRICT U1 PRIME-RESIDUAL CELLS HAS A FIXED-POWER MATERIAL-RESIDUE SAVING.}}
\]

More precisely, on every fixed adversarial sufficiently large even `N`, every fixed compact strict prime-residual U1 Stage-A cell, every bounded nonzero quotient `c`, every bounded `e|k`, and every fixed local/conditioned state, the centered Stage-A local-density covariance `A1` admits, after the exact G819 continuous-shell/projective reduction, a saving

\[
\boxed{H^{-1/2}(\log N)^{O(1)}}
\]

relative to the corresponding uncentered material-pair envelope, where

\[
H=N^{\beta-1/2},\qquad \frac9{16}<\beta<\frac7{12}.
\]

Thus on a compact strict beta-cell this is a fixed power of `N`; in particular

\[
H^{-1/2}\le N^{-1/32-\epsilon_{\rm cell}}
\]

for some cell-dependent fixed `epsilon_cell>=0` (strictly positive if the cell is separated from `beta=9/16`).  Consequently any fixed-polylog restoration is harmless, and the A1 contribution is stronger than the requested extra fixed logarithm.  In the inherited Stage-A normalization this yields schematically

\[
\boxed{
|\mathcal A_1|
\ll Q_0P(\log N)^{-4}\,H^{-1/2}(\log N)^{C}
\ll_A Q_0P(\log N)^{-A}
}
\]

for every prescribed fixed `A`, after the same fixed-cell prime-density/normalization ledger used by G819/G820.

The mechanism is **not** a new external analytic-number-theory theorem.  It is an elementary weighted residue-class equidistribution lemma applied to the *actual smooth Poisson coefficient*, together with G820's exact multiplicative factorization of the Stage-A singular-series multiplier and G819's exact continuous-shell low-projective reduction.

This provisional does **not** control the Stage-A constant projection `A0/X_c`.  G819's coherent zero mode remains a separate obstruction.  Whole Stage A, U1, and Goldbach remain OPEN.

---

## 1. Exact inputs used before unblinding

The following ingredients were read directly before this provisional.

1. **G819:** on a compact strict U1 Stage-A cell the affine line volume has an exact continuous delta-shell representation and, after exact physical shell replacement, the normalized shell kernel has fixed-polylogarithmic projective complexity.  In particular, after the primitive material projector is kept exactly, the material sides may be represented by smooth one-side weights in `(a_2,r_1)` and `(a_1,r_2)`; cross material/residual divisibility is impossible by scale; bounded `c`, parity, numerator-gcd descendants, one-count membership and fixed local states are finite/one-side projectors.

2. **G820:** on the pairwise-coprime affine shell the flat singular series factorizes exactly as

   \[
   \mathfrak S(A,B,C)=2C_2F(A)F(B)F(C),
   \]

   with

   \[
   F(m)=\prod_{\substack{p\mid m\\p>2}}\frac{p-1}{p-2}
   =\sum_{\substack{d\mid m\\d\text{ odd squarefree}}}
   g(d),
   \qquad
   g(d):=\prod_{p\mid d}\frac1{p-2}.
   \]

   The centered Stage-A term is the singular-series multiplier minus its exact constant material projection `A_E(c)`.

3. **G273/G301 Route125 Poisson formula:** for the smooth primal progression one has literally

   \[
   \frac1q\sum_{h\in\mathbb Z}
   \widehat\Phi(h/q)e_q(\text{fixed numerator}\cdot h),
   \]

   with material scale `H=q/(primal length)` and normalized Poisson prefactor `H^{-1}`.  Thus after fixing/separating the compact smooth outer coordinates the material coefficient is a smooth Fourier sample on scale `H`, not an arbitrary bounded sequence.

4. **G583:** a concrete `C^{12}` implementation has fixed derivative norms, `c_h` decay

   \[
   |c_h|\ll(1+|h|/H)^{-12},
   \]

   and normalized weighted restoration.  Since the literal coefficient is a Fourier transform of a fixed compact `C^{12}` cutoff, differentiation under the integral also gives, on every compact normalized material cell,

   \[
   |c_{h+1}-c_h|\ll H^{-1}(\log N)^{O(1)}.
   \]

   Multiplication by the G819 compact-smooth projective factors and the already-reassembled slow reciprocity factor preserves discrete bounded variation `L^{O(1)}`.

5. **G550 one-count ancestry:** the physical transition representation is deterministically

   \[
   q=rp,
   \]

   with `p` the unique giant prime and `r` the physical residual.  The one-count rule selects the semiprime factorization; it does not impose a new sparse residue condition on the material slope `a=h/e`.

No new external theorem is used positively in the blind argument.

---

## 2. The actual local centered multiplier

Fix the prime-residual Stage-A cell.  Write

\[
h_i=e a_i,\qquad (a_1,a_2)=1,
\]

and

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn.
\]

Here `e|k` and `k=O(1)`, hence `e=O(1)`; therefore each signed material side still has length `asymp H` after passing from `h_i` to `a_i`.

On the prime-residual component, `r_i~R=H^2` are primes and `n~P` is prime.  Therefore

\[
F(r_i)=1+O(R^{-1}),\qquad F(n)=1+O(P^{-1}),
\]

which are fixed-power errors.  Primes dividing bounded `c` and parity contribute only fixed local factors.  Thus the only macroscopic varying arithmetic factor in Stage A is

\[
F(|a_1|)F(|a_2|).
\]

For every odd unconditioned prime `p\nmid c`, the primitive local residue domain is

\[
\mathcal D_p=\{(a_1,a_2)\bmod p:(a_1,a_2)\ne(0,0)\}.
\]

The local generic singular factor is

\[
\sigma_p^{\rm gen}=\frac{p(p-2)}{(p-1)^2},
\]

and multiplying by `F(a_1)F(a_2)` inserts the factor `(p-1)/(p-2)` exactly when one material coordinate is divisible by `p`.  Hence

\[
\frac1{|\mathcal D_p|}
\sum_{\mathcal D_p}
\sigma_p^{\rm gen}F_p(a_1)F_p(a_2)
=\frac{p^2}{p^2-1},
\]

which is exactly G688/G820's constant local projection.  If `p|c`, the physical coprimality `(AB,C)=1` forces both material slopes to be units and the local factor is already constant `p/(p-1)`.

So A1 is precisely the difference between a weighted primitive material average of `F(a_1)F(a_2)` and its uniform primitive Euler mean.

---

## 3. Weighted arithmetic-progression lemma

Let `w(a)` be a complex sequence supported on an interval of `O(H)` consecutive integers and put

\[
\|w\|_{BV}:=\|w\|_\infty+\sum_a|w(a+1)-w(a)|.
\]

For every modulus `q>=1` and every residue class `r mod q`, discrete Abel summation against the partial sums of

\[
1_{a\equiv r\ (q)}-\frac1q
\]

gives the elementary bound

\[
\boxed{
\sum_{a\equiv r\,(q)}w(a)
=\frac1q\sum_aw(a)+O(\|w\|_{BV}).
}
\tag{3.1}
\]

If a fixed finite local condition modulo `q_0=O_c(1)` is imposed, apply (3.1) on each allowed `q_0` residue class.  For `(q,q_0)=1`,

\[
\boxed{
\sum_{q\mid a}^{\rm fixed\ local\ state}w(a)
=\frac1q\sum_a^{\rm fixed\ local\ state}w(a)
+O_c(\|w\|_{BV}).
}
\tag{3.2}
\]

This lemma is coefficient-sensitive: it uses the actual smooth Fourier/BV structure.  It is false with an `O(1)` error for a completely arbitrary bounded sequence.

For every G819 projective side mode, after fixing the residual variable, the actual material side coefficient has

\[
\|w\|_{BV}\ll(\log N)^C
\]

for some fixed cell-dependent `C`, because:

- the Route125 Poisson transform varies on the `H` scale;
- G583's cutoff has fixed `C^{12}` norms;
- the G819 normalized shell/projective factors have only fixed-polylog derivatives;
- the surviving reciprocity phase has derivative `O(H^{-1})` in the material coordinate;
- one-count depends on the physical semiprime factorization, not on a new material residue sieve.

---

## 4. Primitive two-side divisor expansion

Let `q_0` contain the fixed parity/`c`/conditioned local primes, and define over unconditioned odd primes

\[
g(d)=\mu^2(d)\prod_{p\mid d}\frac1{p-2}.
\]

Then on the fixed local state

\[
F(a)=\sum_{d\mid a}g(d).
\]

Let `u(a_1),v(a_2)` be two G819 material projective side weights, with support length `O(H)` and BV norms `L^{O(1)}`.  Put

\[
U(q)=\sum_{q\mid a_1}u(a_1),\qquad
V(q)=\sum_{q\mid a_2}v(a_2),
\]

with the fixed local restrictions understood.  Exact Möbius inversion gives

\[
1_{(a_1,a_2)=1}=\sum_{m\mid a_1,\,m\mid a_2}\mu(m).
\]

Therefore

\[
\begin{aligned}
S_F
&:=\sum_{(a_1,a_2)=1}u(a_1)v(a_2)F(a_1)F(a_2)\\
&=\sum_{m,d_1,d_2}
\mu(m)g(d_1)g(d_2)
U([m,d_1])V([m,d_2]).
\end{aligned}
\tag{4.1}
\]

Likewise

\[
S_0:=\sum_{(a_1,a_2)=1}u(a_1)v(a_2)
=\sum_m\mu(m)U(m)V(m).
\tag{4.2}
\]

The coefficient sums needed below are elementary.  Since for every odd prime `p`,

\[
\frac1{p-2}\le\frac3p,
\]

one has

\[
\sum_{d\le H}g(d)\ll(\log H)^{O(1)},
\tag{4.3}
\]

and, by Rankin with exponent `1/2`,

\[
\sum_{d>H}\frac{g(d)}d
\ll H^{-1/2}
\sum_d\frac{3^{\omega(d)}}{d^{3/2}}
\ll H^{-1/2}.
\tag{4.4}
\]

Also

\[
\sum_{m>H}\frac{\mu^2(m)}{m^2}\ll H^{-1}.
\tag{4.5}
\]

Apply (3.2) to every `U([m,d])`, `V([m,d])`.  Because `[m,d]>=m`, the terms with one progression error cost only

\[
\ll H(\log H)^{O(1)}\|u\|_{BV}\|v\|_{BV},
\]

while the terms with two progression errors cost

\[
\ll H(\log H)^{O(1)}\|u\|_{BV}\|v\|_{BV},
\]

since there are only `O(H)` possible common divisors `m` on the supported material box and (4.3) is polylogarithmic.

The density main in (4.1) is an absolutely convergent Euler product

\[
C_F\,U(1)V(1),
\]

and (4.2) has main

\[
C_0\,U(1)V(1),
\qquad C_0=\prod_{p\nmid q_0}(1-p^{-2}).
\]

The tails (4.4)--(4.5) contribute at most

\[
O\bigl(H^{3/2}(\log N)^{O(1)}\bigr).
\]

Thus

\[
S_F=C_FU(1)V(1)+O\bigl(H^{3/2}L^{O(1)}\bigr),
\tag{4.6}
\]

\[
S_0=C_0U(1)V(1)+O\bigl(HL^{O(1)}\bigr).
\tag{4.7}
\]

Let

\[
\kappa:=C_F/C_0.
\]

Subtracting gives the central blind lemma

\[
\boxed{
S_F-\kappa S_0
\ll H^{3/2}(\log N)^{O(1)}.
}
\tag{4.8}
\]

The uncentered two-material envelope is `O(H^2L^{O(1)})`, so (4.8) saves `H^{-1/2}`.

---

## 5. Euler-factor match to the exact G820 constant projection

It remains essential to prove that `kappa` in (4.8) is the **same** centering constant used by Stage A, rather than an invented smooth mean.

At one unconditioned odd prime `p\nmid c`, the local factor of `C_0` is

\[
1-p^{-2}.
\]

A direct eight-state calculation over `m,d_1,d_2 in {1,p}` gives

\[
\frac{C_{F,p}}{C_{0,p}}
=\frac{p(p-1)}{(p-2)(p+1)}.
\tag{5.1}
\]

Multiplying by the generic affine singular factor gives

\[
\frac{p(p-2)}{(p-1)^2}
\frac{p(p-1)}{(p-2)(p+1)}
=\boxed{\frac{p^2}{p^2-1}},
\tag{5.2}
\]

exactly the G688/G820 uniform primitive local mean.

For `p|c` the local material factor is constant because both slopes are units; parity and already-conditioned primes are likewise fixed/deleted consistently.  Hence after restoring the fixed factor `2C_2F(c)` and the fixed local state,

\[
\boxed{2C_2F(c)\,\kappa=\mathfrak A_E(c)}
\]

with the corresponding conditioned normalization.  Therefore (4.8) estimates the literal Stage-A `A1` multiplier, not a surrogate centering.

`outputs/G916/checker.py` independently verifies (5.1)--(5.2) by exact rational arithmetic for odd primes below 80 and verifies finite CRT products.

---

## 6. Restoration to the physical Stage-A cell

G819 gives, after its exact continuous-shell replacement and primitive projector bookkeeping, a fixed-polylog projective family.  For one projective mode and fixed residual/hard-prime coordinates, apply (4.8) to the two material sides.  The residual-prime and hard-prime sums are then restored by their existing absolute one-count envelopes; no residual Möbius cancellation is credited.

The same operation is uniform in the bounded quotient `c`, bounded `e|k`, fixed parity/local state, and the compact normalized shell coordinates.  The G819 projective seminorm mass and the Route125/G583 smooth restoration cost only a fixed power of `log N`.

Thus the centered Stage-A term gains

\[
H^{-1/2}L^{O(1)}
\]

against the uncentered physical Stage-A envelope.  Since `H` is a fixed positive power on every compact strict U1 cell, this is stronger than every prescribed fixed negative logarithm.

No target average has been introduced.  `N` remains fixed and adversarial in all smooth phases and in the affine support.

---

## 7. Sign / chronology audit

The proof does **not** spend any unavailable sign.

- Prime residuals satisfy `mu(r_i)=-1`, so their covariance pair is `+1`; no Möbius saving is used.
- Route125 `kappa` has already reduced to its physical residual-free value in this U1 component; it is not resurrected.
- Root numbers have already reassembled/cancelled according to the hostile-certified chronology; they are not reused.
- One-count `q=rp` is retained exactly and only supplies its genuine prime support/density.
- The primitive material condition `(a_1,a_2)=1` is kept exactly through Möbius inversion in (4.1)--(4.2); no cancellation from the auxiliary Möbius sign is claimed beyond the exact identity.
- Absolute values are taken only after the centered material Euler main has been subtracted using the actual smooth coefficient.

---

## 8. What this does and does not solve

### Proved in the strict-blind provisional

1. the actual Route125 Fourier coefficient supplies uniform BV material-residue equidistribution on compact cells;
2. G820's full material divisor multiplier can be averaged against those weights while keeping `(a_1,a_2)=1` exactly;
3. its Euler density main is exactly `A_E(c)`, the existing Stage-A constant projection;
4. the centered remainder saves `H^{-1/2}L^{O(1)}`;
5. hence A1 is fixed-power/arbitrary-log small on compact strict prime-residual U1 Stage-A cells.

### Not solved

The Stage-A constant projection

\[
\sum_c(\mathfrak A_E(c)-1)X_c
\]

is untouched.  In particular G819's coherent low-frequency `X_c` obstruction is not contradicted: the new argument uses the fact that **A1 has an explicit centered divisor multiplier**; A0 has no such multiplier.

Therefore:

\[
\boxed{\textbf{A1: blind fixed-power closure candidate/proved lemma. A0: OPEN. U1: OPEN. Goldbach: OPEN.}}
\]

---

## 9. Blind diagnostics

`outputs/G916/checker.py` gives

```text
G916 BLIND CHECK PASS
exact/local checks = 61
verified: primitive local centering, Euler-ratio match, finite CRT, BV progression sanity
```

The finite checks are diagnostic only.  The infinite bound is the elementary BV/Möbius/divisor argument in Sections 3--6.
