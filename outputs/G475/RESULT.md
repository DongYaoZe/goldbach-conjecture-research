# G475 RESULT — sequential CRT does not improve ordinary completion, but exposes a diagonal-energy M2 target

Date: 2026-08-30
Durable child: `goldbach-g475-260830`

## Verdict

**Mixed result: exact no-gain for ordinary sequential completion, plus a genuine new conditional dispersion target. No M2 deletion.**

On the primitive `m=1` Route201/G463 face, additive reciprocity gives the hard packet

\[
S_{p,q}(A)
=\sum_{d\asymp Q}^{(d,pq)=1}
\mu(d)w(d)e_{pq}(A\bar d),
\qquad A=-Nh,
\]
with

\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
P=N^{\beta/2},\qquad
H=N^{\beta-1/2},\qquad
p,q\asymp P,\qquad
P^2=QH.
\]
The primes are distinct on the balanced M2 face.

The tempting fact `Q>P` is real, but it is only a **one-step** advantage. After resolving one prime modulus, the surviving progression length is

\[
\boxed{
L=\frac QP=\frac PH=N^{(1-\beta)/2}
=P^{(1-\beta)/\beta},
}
\]
so

\[
L=P^{5/7+o(1)}\text{ to }P^{3/4+o(1)}<P.
\]
If the coefficient were smooth, the second modulus would have a short dual of length `P/L=H`. But the exact coefficient contains `mu(d)`, so ordinary Fourier completion has no legal short-frequency truncation.

Completing the second prime as well produces **exactly the same full `pq`-modulus completion as G463**. Thus sequential CRT by itself does not create a new power saving.

However, stopping before the second completion produces a real new theorem interface. Grouping by one prime residue yields progression sums whose diagonal-sized second moment would close the primitive M2 face with a worst fixed margin `N^{-1/48}` throughout the whole M2 strip. The missing off-diagonal is an explicit shifted two-Möbius correlation with rational reciprocal phase.

Goldbach remains **OPEN**.

---

## 1. Exact CRT and sequential completion

For `(Ad,pq)=1`,

\[
\boxed{
e_{pq}(A\bar d)
=e_p(A\bar q\,\bar d)
 e_q(A\bar p\,\bar d).
}
\tag{1}
\]

With

\[
S_q(k,B)=\sum_{x\bmod q}^{*}e_q(kx+B\bar x),
\]
we have exactly

\[
e_q(B\bar d)
=\frac1q\sum_{k\bmod q}S_q(k,B)e_q(-kd).
\]
Therefore

\[
\boxed{
S_{p,q}(A)
=\frac1q\sum_{k\bmod q}
S_q(k,A\bar p)
\sum_{d\asymp Q}
\mu(d)w(d)e_p(A\bar q\bar d)e_q(-kd).
}
\tag{2}
\]

The exact dual family has all `q~P` frequencies. The fantasy smooth dual length `H=P/L` is not available because the Möbius coefficient has no smooth Fourier decay.

---

## 2. Completing both primes exactly returns full product completion

A second completion gives

\[
\boxed{
S_{p,q}(A)
=\frac1{pq}
\sum_{j\bmod p}\sum_{k\bmod q}
S_p(j,A\bar q)S_q(k,A\bar p)
F_{j,k},
}
\tag{3}
\]
where

\[
F_{j,k}
=\sum_{d\asymp Q}\mu(d)w(d)e_p(-jd)e_q(-kd).
\]

The pair `(j,k)` is in CRT bijection with a single `r mod pq`; the product of the two prime Kloosterman sums is the CRT factorization of the complete Kloosterman sum modulo `pq`. Hence (3) is literally

\[
\boxed{
S_{p,q}(A)
=\frac1{pq}\sum_{r\bmod pq}
S_{pq}(r,A)\widehat f(r).
}
\tag{4}
\]

Thus

\[
\boxed{
\text{sequential completion through both primes}
=\text{full product-modulus completion exactly}.}
\]

There is no reduced dual cardinality: `P x P=P^2` frequencies are restored.

---

## 3. All zero/principal modes are power-small

Since `(B,q)=1`,

\[
S_q(0,B)=-1.
\]

The first-stage `k=0` mode costs at most `Q/P` for a fixed `(p,q,h)`. Restoring both prime families and all `h` gives

\[
\boxed{
\mathcal Z_1\ll QPHN^{o(1)},
}
\tag{5}
\]
which is below the unnormalized target `Q^2H` by

\[
\boxed{
P/Q=N^{-(1-\beta)/2};
}
\]
the worst saving exponent is `5/24`.

After completing both primes:

- the double-zero cell contributes
  \[
  \boxed{\mathcal Z_{00}\ll QH N^{o(1)}},
  \]
  a factor `Q` below target;
- the exactly-one-zero cells satisfy
  \[
  \boxed{
  \mathcal Z_{10}+\mathcal Z_{01}
  \ll QP^{3/2}H N^{o(1)},
  }
  \tag{6}
  \]
  saving at least
  \[
  \boxed{N^{-1/16}}
  \]
  across the full M2 beta strip.

So none of the principal/zero modes is the obstruction.

---

## 4. The nonzero/nonzero full completion misses by `H^(3/2)`

Since

\[
pq=P^2=QH>Q,
\]
Parseval for the full Möbius Fourier array gives

\[
\sum_{j,k}|F_{j,k}|^2
\ll pq\,Q\,N^{o(1)}.
\]
Combining this with complete Kloosterman `ell^2` mass yields the standard bound

\[
\boxed{
S_{p,q}^{**}(A)
\ll P\sqrt Q\,N^{o(1)}.
}
\tag{7}
\]
After restoring the two prime families and `h`,

\[
\boxed{
\mathcal B^{**}_{\rm full}
\ll P^3\sqrt Q\,H\,N^{o(1)}.
}
\tag{8}
\]
Relative to `Q^2H`, the loss is

\[
\boxed{
H^{3/2}
=N^{\frac32(\beta-1/2)}.
}
\tag{9}
\]
This exponent ranges from `3/28` to `1/8` on the M2 strip.

Hence ordinary sequential completion is not just non-closing; after the standard Weil/Parseval step it is worse than the original uncompleted trivial packet, which misses by only one factor `H`.

---

## 5. The useful sequential object: residue-class energy before second completion

Instead of completing the second prime, group by `d mod q`:

\[
S_{p,q}(A)
=\sum_{b\bmod q}^{*}
 e_q(A\bar p\bar b)R_b,
\]
with

\[
\boxed{
R_b
:=\sum_{d\asymp Q\atop d\equiv b\ (q)}
\mu(d)w(d)e_p(A\bar q\bar d).
}
\tag{10}
\]
Each progression has length

\[
L=Q/q\asymp P/H.
\]
Cauchy gives

\[
\boxed{
|S_{p,q}(A)|^2
\le q\mathcal V_{p,q,A},
\qquad
\mathcal V_{p,q,A}:=\sum_{b\bmod q}|R_b|^2.
}
\tag{11}
\]

The trivial energy is

\[
\mathcal V_{p,q,A}\ll QL N^{o(1)},
\]
which merely recovers `|S|<<Q`.

But the diagonal is only `Q N^{o(1)}`. Therefore the following theorem would be sufficient:

\[
\boxed{
\mathcal V_{p,q,A}\ll QN^{o(1)}
}
\tag{12}
\]
(or a comparably strong aggregate version over `p,q,h`).

Under (12),

\[
|S_{p,q}(A)|\ll\sqrt{PQ}N^{o(1)}.
\]
After full family restoration, the ratio to the target becomes

\[
\boxed{
H\sqrt{P/Q}
=H/\sqrt L
=N^{(5\beta-3)/4}.
}
\tag{13}
\]
Since

\[
\beta<7/12<3/5,
\]
this is a power saving. The worst margin is

\[
\boxed{
N^{-1/48}}
\]
at the upper M2 endpoint.

This is a genuine gain mechanism that is **not visible after full product-modulus completion**.

---

## 6. Exact off-diagonal of the missing energy theorem

Write

\[
d_2=d_1+qr,
\qquad |r|\ll L.
\]
The reciprocal phase difference simplifies exactly to

\[
A\bar q(\bar d-\overline{d+qr})
\equiv
A r\overline{d(d+qr)}\pmod p.
\]
Thus, up to inherited smooth weights,

\[
\boxed{
\mathcal V_{p,q,A}
=
\sum_{|r|\ll L}
\sum_{d\asymp Q}
\mu(d)\mu(d+qr)
W_r(d)
 e_p\!\left(A r\overline{d(d+qr)}\right).
}
\tag{14}
\]
The `r=0` term is the diagonal. The required estimate (12) is therefore a cancellation theorem for the complete `r!=0` family in a **shifted two-Möbius rational-reciprocal correlation**.

This is the exact new obstruction exposed by sequential CRT.

---

## 7. Why current one-Möbius trace-function theorems do not close it

Parameterizing `d=b+qn` turns (10) into

\[
R_b
=\sum_{n\asymp L}
\mu(b+qn)\widetilde W(n)
 e_p\!\left(
A\bar q^{\,2}\overline{n+b\bar q}
\right).
\tag{15}
\]
The length is favorable:

\[
L=P^{5/7+o(1)}\text{ to }P^{3/4+o(1)}.
\]
But the Möbius coefficient is on the growing-step affine form `b+qn` with `q~p`, not on the interval variable `n` itself.

The closest standard trace-function/Möbius results apply to consecutive-interval coefficients `mu(n)` and do not give (12) for this affine progression. Detecting the progression by Fourier or characters reintroduces the second prime modulus and returns to the full `pq` completion. No audited current theorem supplies the required diagonal-sized energy.

Therefore G475 does **not** promote (12) from a theorem target to a proved estimate.

---

## 8. Finite guardrail

`outputs/G475/checker.py` verified:

- 1,544 exact CRT / one-stage / two-stage / full-completion identities;
- 1,956 exact progression-energy off-diagonal phase identities;
- the exact scale ledger
  \[
  L=P^{5/7\text{ to }3/4},
  \]
  the diagonal-energy closure margin `1/48` to `1/28`,
  the single-zero saving `>=5/24`,
  the one-zero tensor saving `>=1/16`,
  and the full-dual miss `3/28` to `1/8`.

All checks passed.

---

## Classification

- CRT factorization of the reciprocal phase: **proved_lemma**;
- one-prime completion with full Möbius dual: **proved_lemma**;
- sequential completion through both primes equals full `pq` completion: **proved_lemma / finite_verified**;
- all zero/principal-frequency sectors are fixed-power negligible: **proved_lemma**;
- standard full nonzero tensor misses by `H^(3/2)`: **proved exponent ledger**;
- residue-class energy identity (11) and off-diagonal expansion (14): **proved_lemma / finite_verified**;
- diagonal-sized energy (12) would close primitive M2 with at least `N^(-1/48)` margin: **conditional proved consequence**;
- current machinery proves (12): **NO / open theorem interface**;
- primitive M2/H5/Goldbach: **OPEN**.

## Bottom line

The proposed sequential CRT attack has a precise answer:

> **If both prime factors are completed, there is no new cancellation: the calculation is exactly the original product-modulus completion with the full Möbius Fourier array.**

But the route should not be discarded. Before the second completion, the long-`d` geometry creates the explicit progression energy (11). Diagonal-sized control of that energy is strong enough to delete the primitive M2 face throughout `4/7<beta<7/12`, with fixed room. The missing theorem is now a sharply stated shifted two-Möbius/rational-reciprocal dispersion estimate rather than an unspecified “sequential completion” hope.

**Goldbach remains OPEN.**
