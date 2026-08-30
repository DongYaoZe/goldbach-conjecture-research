# G341 RESULT — target-compatible reduction inside the Route137 small-g matched family

**Status:** positive structural reduction beyond G331 + sharper theorem interface; no H3 closure. **Goldbach remains OPEN.**

Let

\[
L=\log N,\qquad
R=\exp((\log\log(3N))^3),\qquad
H=L^K,
\]

and use Route137/G331 to restrict, at arbitrary logarithmic cost, to

\[
g=(s,t)\le G=L^{A+3},\qquad h=g\ell<H.
\]

The exact signed cell is

\[
\begin{aligned}
T_{g,a,b,\ell}(N)=
\sum_{\substack{u\ge1\\b\mid au+\ell\\gau+g\ell<N}}
&\mu(u)\mu\!\left(\frac{au+\ell}{b}\right)
1_{P^-(u(au+\ell)/b)>R}\\
&\times\Lambda(N-gau)\Lambda(N-gau-g\ell),
\end{aligned}
\tag{1}
\]

with `g,a,b` squarefree pairwise coprime, `ga,gb<=R`, `(ab,ell)=1`, and outer sign `mu(a)mu(b)`.

G341 finds a further unconditional reduction that uses the fact that the two von Mangoldt outputs must be prime powers.

## 1. Exact fixed-g reassembly

Put

\[
r=au,\qquad r+\ell=bv,
\qquad v=(au+\ell)/b,
\]

and for squarefree `r` define

\[
\rho_R(r)=\prod_{p\le R,\ p\mid r}p.
\]

Because `a,b` contain only primes `<=R` while `u,v` are `R`-rough, every live term has the **unique** decomposition

\[
a=\rho_R(r),\quad u=r/a,
\qquad b=\rho_R(r+\ell),\quad v=(r+\ell)/b,
\tag{2}
\]

and

\[
\mu(a)\mu(u)=\mu(r),\qquad
\mu(b)\mu(v)=\mu(r+\ell).
\tag{3}
\]

Hence one fixed `(g,ell)` layer reassembles exactly to

\[
\boxed{
A_{g,\ell}(N)=
\sum_r\mu(r)\mu(r+\ell)E_{g,\ell,R}(r)
\Lambda(N-gr)\Lambda(N-g(r+\ell)),
}
\tag{4}
\]

where `E` is the exact support condition

\[
\rho_R(r),\rho_R(r+\ell)\le R/g,\qquad
(g,r(r+\ell))=1,\qquad
(r,r+\ell)=1,
\tag{5}
\]

plus positivity.

This identity is diagnostic rather than a closure: it shows that blindly summing out `a,b` recreates the matched rough-Chowla / reflected prime-pair core. Any future use of `a,b` must exploit their small-prime anatomy before a Cauchy/reassembly step.

## 2. Prime-bulk stripping lemma

Write

\[
P_1=N-gau=N-gr,
\qquad
P_2=N-gbv=N-g(r+\ell)=P_1-h.
\tag{6}
\]

Let

\[
\mathcal E_R(N)
=\{p\le R:p\text{ prime}\}
\cup\{p^j\le N:j\ge2\}.
\]

Then

\[
|\mathcal E_R(N)|\ll R+N^{1/2}L.
\tag{7}
\]

The complete small-g cell family has cardinality at most

\[
\sum_{g\le G}\frac Hg\left(\frac Rg\right)^2
\ll HR^2.
\tag{8}
\]

For a fixed cell, prescribing `P_1` determines at most one `u`; prescribing `P_2` determines at most one `v`. Since `|Lambda|<=L`, the total absolute contribution of all cells for which either `P_i` lies in `mathcal E_R(N)` is

\[
\ll HR^2L^2(R+N^{1/2}L).
\tag{9}
\]

As `R=N^{o(1)}`, for every fixed `B>0`,

\[
\boxed{
HR^2L^2(R+N^{1/2}L)=O_B(NH/L^B).
}
\tag{10}
\]

Therefore the Route137 small-g family may, with **arbitrary logarithmic loss**, be restricted to

\[
\boxed{P_1,P_2\text{ genuine primes }>R.}
\tag{11}
\]

No selector sign is discarded in deriving (10).

## 3. Target-coprime bulk lemma — the new nonempty deletion

In the prime bulk, `ga,gb<=R<P_1,P_2`. From

\[
P_1\equiv N\pmod{ga},\qquad
P_2\equiv N-h\pmod{ga},
\]

we get

\[
(ga,N(N-h))=1.
\tag{12}
\]

Similarly

\[
P_2\equiv N\pmod{gb},\qquad
P_1\equiv N+h\pmod{gb}
\]

gives

\[
(gb,N(N+h))=1.
\tag{13}
\]

Since `g|h`, these conditions are equivalent to

\[
\boxed{
(g,N)=1,\qquad
(a,N(N-h))=1,\qquad
(b,N(N+h))=1.
}
\tag{14}
\]

Every cell violating (14) can survive only through the exceptional small-prime / higher-prime-power outputs already bounded in (10). Thus (14) is an exact **target-compatible bulk reduction** beyond G331's common-gcd truncation.

For fixed even `N`, (14) forces

\[
\boxed{g,a,b\text{ odd}.}
\tag{15}
\]

Both primes in (11) are odd, so their difference `h=g ell` is even. Since `g` is odd,

\[
\boxed{\ell\text{ even}.}
\tag{16}
\]

Then the prime parity also forces `u,v` odd. Consequently, after the arbitrary-log exceptional set is stripped, the entire subfamily with

\[
\boxed{h\text{ odd}\quad\text{or}\quad 2\mid gab}
\tag{17}
\]

is absent. In particular **all even common-gcd layers `g` are arbitrary-log negligible** for the fixed even target. This is a concrete nonempty deletion not contained in Route137.

More generally, every small prime dividing `N` is excluded from `g,a,b`; primes dividing `N-h` are excluded from `a`, and primes dividing `N+h` are excluded from `b` in the prime bulk.

## 4. Exact checker

`outputs/G341/checker.py` was run successfully. For `R=5,7`, even `N=40,...,120`, and its full finite admissible box it verified:

- 9769 exact `(a,u,b,v)` reassemblies and sign identities;
- 966 genuine-prime-bulk terms satisfying (12)--(14);
- 2045 bad-target-gcd / prime-power-support incidences, each with the forced prime-power base predicted by the proof.

Live output:

```text
checked_reassembled=9769
checked_prime_bulk=966
checked_bad_gcd_primepower_support=2045
```

## 5. Why the new reduction still does not attach to current theorems

### Shifted primes
Lichtman, *Averages of the Möbius function on shifted primes*, arXiv:2009.08969v2:

- Theorem 1.1, printed p.1, averages one Möbius shift on primes;
- Theorem 1.3, printed p.2, allows `(log X)^300<H<X` but the prime tuple is **fixed** while Möbius shifts are averaged;
- the technical Section 6 interface likewise uses an auxiliary coefficient independent of the averaged shift.

In (1), `ell` moves both the second Möbius form and the second reflected prime. The prime weight is therefore not fixed as `ell` varies.

### Averaged prime pairs / circle method
Matomäki--Radziwiłł--Tao, arXiv:1707.01315v3, Theorem 1.3(i), printed p.8, requires

\[
H\ge X^{8/33+\varepsilon}
\]

for its almost-all-shift prime-pair asymptotic. G341 has `H=L^K<R=N^{o(1)}`, so the range is disjoint. Part (iv) averages `N`, which is forbidden here because `N` is adversarial and fixed. The theorem also has no matched Möbius coefficient.

### Averaged Chowla
Matomäki--Radziwiłł--Tao, arXiv:1503.05121v3, Theorem 1.1, printed p.2, controls pure Möbius/Liouville correlations even for slowly growing `H`, but it has no simultaneous matched prime-pair weight. The same page explicitly notes that the method does not provide the gain needed to localize such short averaged correlations to primes.

### Current Gowers / nilsequence machinery
Matomäki--Radziwiłł--Shao--Tao--Teräväinen, arXiv:2411.05770, Theorem 1.1, printed pp.3--4, has the outer requirement

\[
X^{\theta+\varepsilon}\le H.
\]

Even the `theta=0` Möbius case therefore needs `H>=X^epsilon`, far longer than the G341 polylogarithmic range.

There is also an exact degeneracy. In variables `(u,ell)`,

\[
L_1=u,\qquad L_2=(au+\ell)/b,
\]

while

\[
P_1=N-gaL_1,\qquad P_2=N-gbL_2.
\tag{18}
\]

Thus the linear parts of `L_1,P_1` are proportional, as are those of `L_2,P_2`. The current linear-forms pseudorandomness framework assumes pairwise linearly independent linear parts. The new `ell` variable therefore does not turn the four factors into a non-degenerate Gowers linear-forms system.

### Type-I/II / Fourier
With

\[
F_{g,a}(u)=\mu(a)\mu(u)1_{P^-(u)>R}\Lambda(N-gau),
\]

the exact signed cell is

\[
\mu(a)\mu(b)T_{g,a,b,\ell}(N)
=\sum_{bv-au=\ell}F_{g,a}(u)F_{g,b}(v).
\tag{19}
\]

Fourier treatment of the near-diagonal strip would require pointwise control of reflected sums such as

\[
\sum_u\mu(u)\Lambda(N-gau)e(\alpha au),
\]

uniformly in fixed `N`; no audited theorem gives this. Opening one or both Lambda factors by Type-I/II identities either retains the opposite matched two-sign prime coefficient or, after Cauchy, returns the Route134 positive-energy barrier.

## 6. Sharper theorem target: MC_tc(g)

Let `T^{pb}` denote (1) with both prime outputs restricted to genuine primes `>R`. After the proved deletions above, a sufficient theorem is the following.

For every fixed `delta>0`, uniformly in every sufficiently large fixed even `N` and every squarefree

\[
g\le G,\qquad(g,N)=1,
\]

prove

\[
\boxed{
\sum_{\substack{1\le\ell<H/g\\2\mid\ell}}
\left|
\sum_{\substack{ga,gb\le R\\
 g,a,b\text{ squarefree pairwise coprime}\\
 (ab,\ell)=1\\
 (a,N(N-g\ell))=1\\
 (b,N(N+g\ell))=1}}
\mu(a)\mu(b)T^{pb}_{g,a,b,\ell}(N)
\right|
\ll_\delta
\frac{NH}{g^2L^{2+2\delta}}.
}
\tag{MC_tc(g)}
\]

Summing this over `g`, adding G331's `g>G` tail and the new prime-power/small-prime exceptional tail, would prove the Route131 sufficient estimate.

`MC_tc(g)` is strictly sharper than G331's MC(g): it removes all target-incompatible local coefficient cells and all odd-shift/parity-degenerate layers while retaining **every** `a,b,u,v` sign and the fixed adversarial target `N`. It still contains `g=a=b=1` with even `ell`, so the fundamental matched rough-Chowla / prime-pair atom remains exposed rather than hidden.

## 7. Verdict

G341 achieves the requested nonempty constructive subfamily deletion beyond the trivial common-gcd truncation:

1. non-prime-bulk Lambda outputs are arbitrary-log negligible;
2. the remaining coefficient family is forced into the exact target-coprime conditions (14);
3. for even `N`, all even `g,a,b` and all odd `ell/h` are arbitrary-log negligible;
4. the fixed-g `a,b` anatomy admits the exact reassembly (4), clarifying why naive summation or Cauchy simply recreates the hard atom;
5. current shifted-prime, prime-pair, averaged Chowla, Gowers, Type-I/II and circle-method interfaces still do not control the reduced matched family;
6. `MC_tc(g)` is the sharpened next theorem target.

No unconditional closure of H3 or Goldbach is obtained. **Goldbach remains OPEN.**

Full derivations, theorem provenance, source hashes, and checker details are preserved in `outputs/G341/TRACE.md`.
