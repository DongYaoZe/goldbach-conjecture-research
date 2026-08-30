# G282 RESULT — gcd descent does not extend the maximal-BV collar

Date: 2026-08-30  
Durable child: `goldbach-g282-260830`  
Logical session: `s_a71ff92c3570bf432373b3f0`  
Session run: `r_b0793b1ff598f80e30ec077b`

## Verdict

**NEGATIVE CERTIFICATE, with an exact reusable lemma.**

A second gcd reduction inside the Route118 equation does make the congruence modulus look smaller, but the gain is illusory for ordinary maximal-BV/BDH/large-sieve treatment.  The reduction forces a local coprimality condition on the remaining Möbius variable; exact inclusion--exclusion over that condition produces progression moduli `er`, and the endpoint divisor restores the full original actual modulus.  Hence resolving the sieve divisors separately gives **no extension at all** beyond the already-certified Route118 square-root actual-modulus collar.

Moreover the identity class `q=1` and the fixed-target gcd class `h=1` survive with no sieve-divisor averaging.  After localizing the logarithmic factor to `k=2`, this class contains the same every-target affine two-Möbius/Chowla-type slice identified by Routes111/117/121.  Thus generic averaging over sieve divisors, actual moduli, or gcd classes does not remove the fixed-`N` obstruction.

This is not a proof of Goldbach.

---

## Averaging source

Start from the exact Route118 cell

\[
\boxed{dk+qm=N,}
\tag{1}
\]

with weight

\[
\mu(d)\mu(m)\log k.
\]

The first actual-modulus split already used by Route118 is

\[
g=(d,q),\qquad d=ga,\qquad q=gc,\qquad N=gM,
\]

which gives

\[
ak+cm=M,\qquad (a,c)=1.
\tag{2}
\]

For fixed `(q,d)`, `m` lies in one residue class modulo

\[
a=\frac d{(d,q)}.
\]

G282 tests a second fixed-target gcd split

\[
\boxed{h=(a,M),\qquad a=hr,\qquad M=hX.}
\tag{3}
\]

Since `(h,c)=1`, every solution of (2) has `h|m`; write `m=ht`.  Then

\[
\boxed{rk+ct=X,}
\tag{4}
\]

and

\[
t\equiv X\bar c\pmod r,\qquad (r,X)=1.
\tag{5}
\]

So the apparent new averaging family is over the **reduced modulus `r`**, with `h` a gcd class dividing the fixed target `M`.

However, on nonzero Möbius support, `d=ghr` and `m=ht` are squarefree, so `(t,h)=1` and the two `h` signs cancel:

\[
\boxed{
\mu(d)\mu(m)=\mu(g)\mu(r)\mu(t),
\qquad (t,h)=1.
}
\tag{6}
\]

Thus `h` itself is not a new alternating Möbius average.

---

## Fixed-N audit

The fixed target survives throughout.  After the gcd descent, it is encoded in

\[
X=\frac{N/g}{h}
\]

and in the residue `X c^{-1} (mod r)`.  Inside the square-root range this is harmless because the audited maximal Möbius Bombieri--Vinogradov theorem maximizes over all residue classes and all endpoints.

The obstruction is what happens beyond that range.

The forced condition `(t,h)=1` must be retained.  Expanding it exactly,

\[
1_{(t,h)=1}=\sum_{e\mid(t,h)}\mu(e),
\]

so for every weight `w(t)`,

\[
\sum_{t\equiv u\,(r)}\mu(t)1_{(t,h)=1}w(t)
=
\sum_{e\mid h}\mu(e)
\sum_{\substack{t\equiv u\,(r)\\e\mid t}}
\mu(t)w(t).
\tag{7}
\]

Because `(e,r)=1`, the Chinese remainder theorem turns each inner sum into one progression modulo

\[
\boxed{er.}
\tag{8}
\]

The divisor `e=h` is present, and its modulus is

\[
\boxed{hr=a=d/(d,q).}
\tag{9}
\]

Therefore the exact sieve expansion recreates the original Route118 actual modulus.  A termwise/L1 application of maximal BV to (7) cannot exploit the smaller `r` unless it already has the original modulus `a` inside the BV range.

So fixing `N` remains fatal beyond the known Type-I collar: the gcd split changes coordinates but does not create a new macroscopic shift/target average.

There is also an unavoidable identity class.  The selector support contains an isolatable `q=1` atom.  Inside it, take

\[
h=(d,N)=1.
\]

Then there is no `e`-family at all, and the hard class is simply

\[
\boxed{
\sum_{dk+m=N\atop (d,N)=1}
\mu(d)\mu(m)\log k.
}
\tag{10}
\]

After the inherited square-root collar is removed, localizing to `k=2` produces an every-target two-Möbius affine slice

\[
\boxed{
(\log2)
\sum_{d\ \mathrm{post\text{-}BV}\atop(d,N)=1}
\mu(d)\mu(N-2d),
}
\tag{11}
\]

up to the standard parity rewriting for even `N`.  Each outer modulus has only one reflected `k=2` value, so the proposed progression average has degenerated to the original fixed-target correlation.

A theorem stable under ordinary `q` localization and `k` localization would therefore have to estimate (11) itself.  No audited maximal BV/BDH/large-sieve theorem supplies that every-target two-Möbius cancellation.

---

## Quantitative ledger

Let

\[
L=\log N.
\]

The required scale is

\[
\boxed{o(N/L).}
\]

### Existing certified range

For Route118, with `X_q=N/q`, the already-certified actual-modulus Type-I condition is

\[
\boxed{
\frac d{(d,q)}
\le
\frac{X_q^{1/2}}{(\log X_q)^B}.
}
\tag{12}
\]

After Abel summation, the logarithmic weight contributes only an `O(L)` variation factor, absorbed by asking the maximal-BV theorem for one extra logarithmic power.

### Proposed gcd reduction

Write

\[
a=\frac d{(d,q)}=hr.
\]

The bare congruence after dividing by `h` has modulus `r`, suggesting the formally larger condition

\[
r\le X^{1/2}L^{-B}.
\]

But exact support introduces every modulus

\[
er,\qquad e\mid h.
\]

Since `e=h` occurs, the maximal modulus in the exact expansion is

\[
hr=a.
\]

Hence ordinary separate use of maximal BV still requires (12).  **Net new modulus range: empty.**

### Multiplicity

- `g=(d,q)` is unique once `(d,q)` is fixed; Route118 already controls the divisor multiplicity arising when summing over `q`.
- `h=(a,M)` is unique, so the gcd decomposition itself has no cardinality loss.
- exact restoration of `(t,h)=1` introduces `e|h`, hence at most `tau(h)` cells if treated separately.
- no reciprocal coefficient `1/e` occurs in the exact identity (7); taking absolute values over `e` therefore creates a genuine cardinality loss.
- this cardinality issue is secondary: the single divisor `e=h` already restores the original modulus and blocks any square-root extension.

### One-point degeneration

On the `q=1,h=1,k=2` slice, each outer `d` contributes one value `m=N-2d`.  If one takes absolute values after fixing the modulus, the available bound is only the count/length scale of that outer family (times `log 2`), not `o(N/L)`.  Achieving the target requires cancellation in

\[
\mu(d)\mu(N-2d)
\]

across `d`, which is precisely the fixed-target two-Möbius phenomenon the modulus-averaging strategy was meant to avoid.

### Finite sanity check

For the simpler `q=1` master, the exact gcd-class formula was checked at

\[
N=60,84,90,120,210,\qquad R=4.
\]

Original and gcd-rebuilt sums agreed to at most `1.8e-14`; each gcd class matched separately.  This is only an algebra sanity check, not asymptotic evidence.

---

## Primary-source ledger

### Murty--Vatwani maximal Möbius Bombieri--Vinogradov theorem

**Primary source read:** M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33, No.2 (2018), 111--123.  Cached text SHA-256:

`3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

**Exact location:** Proposition 3, p.115, stated as cf. Corollary 1 of Siebert--Wolke.

**Statement used:** for every fixed `A>0` there is `B=B(A)>0` such that

\[
\boxed{
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv a\pmod q}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
}
\tag{13}
\]

**Uniformity audit:**

- all residue classes are allowed; primitive residues are not required;
- maximal endpoint `y<=x` is included;
- modulus range is `x^{1/2}/log^B x`;
- the sequence is the ordinary Möbius function, not a family with an `h`-dependent coprimality mask;
- no modulus-dependent coefficient weight is part of the theorem;
- the G282 logarithmic `log k` weight is handled by Abel summation because its endpoint size plus total variation is `O(log N)`.

**Why it stops:** applying (13) after the exact local-coprimality expansion (7) requires it for the moduli `er`; `e=h` returns the original actual modulus `a`.  Thus the theorem certifies the inherited square-root collar but no new gcd-descended region.

No BDH or large-sieve theorem is invoked as a proof input in this result; they are mentioned only as alternative averaging architectures subject to the same identity-class obstruction.

---

## Reusable statement

### Gcd-descent / sieve-reinflation lemma

Let integers `d,q,k,m,N>0` satisfy

\[
dk+qm=N,
\]

and let

\[
g=(d,q),\quad d=ga,\quad q=gc,\quad N=gM,
\]

so `(a,c)=1`.  Put

\[
h=(a,M),\quad a=hr,\quad M=hX.
\]

Then every solution has `m=ht` and

\[
rk+ct=X,\qquad (r,X)=(r,c)=1.
\]

On the support `mu(d)mu(m) != 0`, one has `(t,h)=1` and

\[
\boxed{
\mu(d)\mu(m)=\mu(g)\mu(r)\mu(t).
}
\tag{14}
\]

For any function `w`, the exact remaining Möbius progression satisfies

\[
\boxed{
\sum_{t\equiv u\,(r)}\mu(t)1_{(t,h)=1}w(t)
=
\sum_{e\mid h}\mu(e)
\sum_{t\equiv u_e\,(er)}\mu(t)w(t),
}
\tag{15}
\]

where `u_e` is the unique CRT residue determined by

\[
t\equiv u\pmod r,\qquad t\equiv0\pmod e.
\]

In particular the term `e=h` has modulus

\[
hr=a=d/(d,q).
\]

**Corollary (no separate-BV gain).** Any argument that restores `(t,h)=1` by (15), takes absolute values over the `e`-cells, and then applies a square-root maximal Möbius-BV theorem separately to those cells cannot certify any modulus range beyond the one already available for the original actual modulus `a=d/(d,q)`.

**Corollary (identity-class no-go).** In the `q=1,h=1` class the sieve family collapses to `e=1`; after fixed-`k` localization it is an every-target affine two-Möbius correlation.  Therefore a localization-stable averaging theorem over sieve divisors/gcd classes is at least as strong as the unresolved fixed-target two-Möbius slice on that class.

What this does **not** rule out is a bespoke theorem for one fixed signed aggregate that exploits cancellation jointly across gcd/sieve classes and is not stable under such localization.  Such a theorem would be genuinely new and would have to preserve both Möbius signs rather than resolving the divisor classes by absolute values.

---

## Goldbach

**OPEN.**

G282 finds no closure.  The proposed new averaging source is real algebraically but collapses analytically: exact support restores the old modulus, while the `q=1,h=1` identity class retains the fixed-target two-Möbius obstruction.  The next theorem would need either direct every-target cancellation for that two-sign affine form or a specially coupled non-localization-stable signed aggregate; standard maximal BV/BDH/large-sieve family averaging is not enough.
