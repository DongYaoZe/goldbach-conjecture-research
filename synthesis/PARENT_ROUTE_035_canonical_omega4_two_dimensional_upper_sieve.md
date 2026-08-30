# Parent Route 035 — canonical root-adjacent Omega=4 sector is absolutely negligible by a two-dimensional upper sieve

Date: 2026-08-29

Status: **proved support/upper-sieve lemma for the canonical ordered physical sector; does not perform the Wu-to-Route006 signed transport.**

## 1. Scope

Work in one Route006/011 physical dyadic block

\[
P_H=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{H\le k<2H\\dk<N}}
\mu^2(dk)\Lambda(N-dk),
\qquad
\alpha=\frac{\sqrt N}{(\log N)^L}.
\]

Consider the canonical ordered four-prime configuration isolated in G54:

\[
m=dk=p_1p_2p_3p_4<N,
\qquad p_1<p_2<p_3<p_4,
\]

with

\[
d=p_1p_2>\alpha,
\qquad k=p_3p_4\asymp H,
\]

and the ordered residual condition (the first pair are the two smallest prime factors).  We prove that the **absolute physical contribution** of this canonical root-adjacent `Omega=4` sector is

\[
\boxed{o(N/\log^2N)}.
\]

This is stronger than the bare `O(N/\log^2N)` support count in G54.  The extra logarithm comes from sieving the reflected prime simultaneously with the last explicit prime, not from a parity cancellation.

## 2. Root-adjacent pair forces all four primes into a polylogarithmic quarter shell

Put `L_N=log N`. Since

\[
p_1p_2>\frac{N^{1/2}}{L_N^L}
\]

and `p_1<=p_2<=p_3<=p_4`, while `m<N`, we have

\[
m=(p_1p_2)(p_3p_4)\ge (p_1p_2)p_2^2,
\]
so

\[
p_2<N^{1/4}L_N^{L/2}.
\]

On the other hand `p_1p_2<=p_2^2`, hence

\[
p_2>N^{1/4}L_N^{-L/2}.
\]

Therefore

\[
p_1>\alpha/p_2>N^{1/4}L_N^{-3L/2}.
\]

Also

\[
p_3p_4<N/(p_1p_2)<N^{1/2}L_N^L.
\]

Since `p_3<=p_4`,

\[
p_3<N^{1/4}L_N^{L/2},
\]
while `p_3>=p_2>N^{1/4}L_N^{-L/2}`. Finally

\[
p_4<\frac{N^{1/2}L_N^L}{p_3}
<N^{1/4}L_N^{3L/2}.
\]

Thus every canonical tuple lies in

\[
\boxed{
N^{1/4}L_N^{-3L/2}<p_i<N^{1/4}L_N^{3L/2}
\quad(1\le i\le4).
}
\tag{2.1}
\]

A dyadic partition of (2.1) uses only `O_L(log log N)` intervals per variable, hence `O_L((log log N)^4)` four-dimensional boxes.

## 3. Fixed dyadic box

Fix one box

\[
p_i\in(P_i,2P_i]\qquad(1\le i\le4)
\]

which intersects the canonical region.  Because some tuple in the box has product `<N`,

\[
P_1P_2P_3P_4<N,
\]

and therefore throughout the enlarged box

\[
(2P_1)(2P_2)(2P_3)(2P_4)<16N.
\tag{3.1}
\]

We may discard the ordering, squarefreeness and exact product cutoffs whenever doing so enlarges a nonnegative upper bound.

Fix `p_1,p_2,p_3` and put

\[
A=p_1p_2p_3.
\]

The allowed `p_4` form a subinterval `J\subset(P_4,2P_4]`.  We must bound

\[
\sum_{\substack{p_4\in J\\ p_4\ {
m prime}}}
\Lambda(N-Ap_4).
\tag{3.2}
\]

## 4. Proper-prime reflected values: two-dimensional upper sieve

Assume first `(A,N)=1` and restrict (3.2) to `N-Ap_4` prime.

Apply the standard Selberg/Brun upper-bound sieve to the two primitive linear forms

\[
t,\qquad N-At.
\]

For a prime `ell` not dividing `AN`, two residue classes modulo `ell` are forbidden.  For `ell|AN` the two classes merge or one form becomes nonzero identically, producing the usual local correction.  Uniformly for a subinterval `J` of length at most `P_4`,

\[
\#\{t\in J:t\text{ prime},\ N-At\text{ prime}\}
\ll
\frac{P_4}{(\log P_4)^2}
\prod_{\substack{\ell\mid AN\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\tag{4.1}
\]

The three prime factors of `A` are all `N^{1/4+o(1)}`, so their contribution to the product is `1+o(1)`.  The factor from `N` is bounded by the standard primorial extremal/Mertens estimate

\[
\prod_{\substack{\ell\mid N\\\ell>2}}
\frac{\ell-1}{\ell-2}
\ll\log\log(3N).
\tag{4.2}
\]

Since `log P_4=(1/4+o(1))log N`, multiplying (4.1) by `\Lambda(N-At)\le\log N` gives

\[
\sum_{\substack{p_4\in J\\N-Ap_4\in\mathbb P}}
\Lambda(N-Ap_4)
\ll
\frac{P_4\log\log(3N)}{\log N}.
\tag{4.3}
\]

The other three prime sums are bounded by Brun--Titchmarsh/PNT upper bounds

\[
\#\{p_i\in(P_i,2P_i]\}\ll P_i/\log N.
\]

Using (3.1), the proper-prime reflected contribution in one box is therefore

\[
\ll
\frac{N\log\log(3N)}{(\log N)^4}.
\tag{4.4}
\]

The Route006 coefficient has absolute size at most `log N`, so its weighted physical contribution is

\[
\boxed{
\ll\frac{N\log\log(3N)}{(\log N)^3}.
}
\tag{4.5}
\]

## 5. Reflected proper prime powers are power-negligible

Still suppose `(A,N)=1`.  If

\[
N-Ap_4=\ell^e,\qquad e\ge2,
\]

then `ell<=sqrt N`.  By (2.1),

\[
A=p_1p_2p_3=N^{3/4+o(1)}>\sqrt N,
\]

so `ell<A` for large `N`.  The congruence

\[
\ell^e\equiv N\pmod A
\]

has, by CRT, at most

\[
\prod_{j=1}^3\gcd(e,p_j-1)\le e^3
\]

unit roots modulo `A`.  Since `ell<A`, this is also an upper bound for the number of possible `ell` in the physical range.  Summing over `2<=e<=log_2N` gives `O((log N)^4)` possible reflected prime powers per fixed triple.

Each determines at most one `p_4`.  Even restoring both logarithmic weights, summing the three prime boxes and all dyadic boxes gives only

\[
N^{3/4+o(1)},
\]

which is `o(N/log^A N)` for every fixed `A`.

## 6. The sector `(A,N)>1` is also power-negligible

If a quarter-size prime factor `p_j|A` also divides `N`, then

\[
N-Ap_4\equiv0\pmod{p_j}.
\]

For `\Lambda(N-Ap_4)` to be nonzero, the reflected value must be a power of that same `p_j`.  Since `p_j=N^{1/4+o(1)}`, there are only `O(1)` relevant exponents and at most one `p_4` per exponent.

Moreover an integer `N` has only `O_L(1)` prime divisors in the quarter shell (2.1).  Summing the remaining two free prime variables and both logarithmic weights gives a power-saving `N^{1/2+o(1)}` contribution.

## 7. Sum over boxes

There are `O_L((log log N)^4)` intersecting dyadic boxes.  Combining Sections 4--6,

\[
|P_{H,\mathrm{can},\Omega=4}|
\ll_L
\frac{N(\log\log N)^5}{(\log N)^3}
+N^{3/4+o(1)}.
\]

Hence

\[
\boxed{
P_{H,\mathrm{can},\Omega=4}
=o(N/\log^2N).
}
\tag{7.1}
\]

uniformly for the root-adjacent canonical ordered four-prime sector.

## 8. Centered block mean does not need to be partitioned into this cell

Route011 writes the dyadic centered block as physical part minus a global block mean `M_H`.  Its Section 2 proves `M_H=O_A(N/log^A N)` by writing the inner `k`-sum as a difference of two Huang--Li initial sums whose `-S(N)` main terms cancel.

The proof only uses that every nonempty cutoff is a fixed power of `N`; the later hypothesis `H>=sqrt(N)(log N)^R` is needed for the **physical BV** step, not for the mean estimate.  In the present canonical sector, (2.1) gives

\[
H\asymp p_3p_4=N^{1/2+o(1)}>N^{1/3}
\]

for large `N`.  Therefore the same zero-free-region argument yields

\[
M_H=O_A(N/\log^A N)
\]

throughout this root-adjacent `H` band.

There is no need to assign a separate centered mean to the canonical `Omega=4` subcell: remove its physical contribution using (7.1), while retaining the already-small global `M_H`.

## 9. Consequence and limitation

This closes the analytic issue identified in G54 **for the surviving canonical ordered `Omega=4` physical sector itself**: once such a four-prime cell is isolated, it is already absolutely `o(N/log^2N)` by a standard two-dimensional upper sieve.

It does **not** supply the missing Wu-to-Route006 identity that cancels the canonical `Omega=3` residual-prime branch.  That three-prime branch remains exactly at the `N/log^2N` scale even after the same two-dimensional sieve, so it still requires Route033-type analytic control or a genuine signed transport.

Nor does (7.1) cover noncanonical/unbalanced higher-`Omega` cells with a small residual factor.  Those require a separate Buchstab/factor-geometry partition.

## 10. Classification

- root-adjacent canonical `Omega=4` implies a polylogarithmic quarter shell: **proved algebraically**;
- standard two-linear-form upper sieve recovers the reflected-prime logarithm: **standard sieve theorem applied in a uniform fixed-target form**;
- proper prime powers contaminate the bound at `N/log^2N`: **false; power-negligible by CRT root counting**;
- primes shared with `N` contaminate the bound: **false; power-negligible**;
- canonical ordered `Omega=4` physical sector is `o(N/log^2N)`: **proved from the preceding upper sieve**;
- this alone transports Wu's `Omega=3` cancellation into Route006: **false**;
- all higher-`Omega` sectors are solved: **false / open**;
- Goldbach conjecture: **open**.
