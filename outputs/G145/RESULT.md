# G145 RESULT — the G132 prime-only `c` box is locally upper-sieve small; the `L^2` endpoint is not a box obstruction

Date: 2026-08-29  
Durable child: `goldbach-g145-260829`  
Logical session: `s_266cb24a767b4916219d3697`

## Executive verdict

**The specific G132 prime-only `c` exponent box is not a genuine local survivor.** G132 correctly proved that a phase-blind Fourier `L^2\times L^2` treatment stops at `N/log N`, but that norm barrier is an artifact of that method. After legally recombining the reflected Vaughan pieces back to the original von Mangoldt factor, the sign-frozen box is nonnegative and can be bounded by a classical fixed-target two-dimensional Selberg/Brun upper sieve.

For the G132 geometry
\[
P=N^{1/10},\qquad C=N^{3/20},\qquad D=N^{3/4},\qquad PCD\asymp N,
\]
with a macroscopic reflected complement `q=N-pcd\asymp N`, the exact least-prime ordering gives
\[
p<c<d,
\]
and `P^-(c)>p` together with `C<P^2` forces `c` to be prime. Thus `mu(c)=-1` and the peeled G126 sign becomes positive.

Let `L=log N` and let `mathfrak S(N)` be the usual even Goldbach singular series. For one fixed dyadic/localized box, the number of prime quadruples
\[
q+pcd=N,\qquad p\asymp P,\ c\asymp C,\ d\asymp D,\ q\asymp N
\]
satisfies
\[
\boxed{
R_{\mathcal B}(N)
\ll
\mathfrak S(N)\frac{N}{L^4}
+N^{7/20}L^{O(1)}.
}
\tag{1}
\]
Consequently the **actual G126 unit packet** on this box obeys
\[
\boxed{
\mathcal T_{\mathcal B}^{(1)}
\ll
\mathfrak S(N)\frac{N}{L^3}
+N^{7/20}L^{O(1)}
=o(N/L),
}
\tag{2}
\]
and even the hostile `omega_p=log p` packet obeys
\[
\boxed{
\mathcal T_{\mathcal B}^{(\log p)}
\ll
\mathfrak S(N)\frac{N}{L^2}
+N^{7/20}L^{O(1)}
=o(N/L).
}
\tag{3}
\]
Here the standard bound `mathfrak S(N)\ll loglog(3N)` is more than enough.

So G132's statement that separate Fourier norms cannot prove little-`o` is **correct**, while its designation of this box as the first local analytic survivor is **refuted** once one uses the arithmetic sparsity of the two prime linear forms instead of Cauchy on the circle.

This does **not** solve Route070 or Goldbach. Summing a two-parameter family of prime-only factor boxes can restore the `N/log N` scale, and composite-`c` boxes retain genuine Möbius signs. The result here removes one local obstruction; it does not provide the signed cross-box cancellation required globally.

---

## 1. Exact object audited and the legal recombination

G126 gives before the first large `q=pc` Cauchy
\[
-\sum_{p,c,d}
\omega_p\frac{\mu(c)\Lambda(d)}{\log(cd)}
\Xi(p,c,d)\Lambda(N-pcd),
\tag{4}
\]
where the canonical selector includes
\[
p<P^-(c),\qquad d>p,\qquad (c,d)=1,
\tag{5}
\]
plus squarefree, dyadic and physical endpoint conditions.

G132 expands the reflected `Lambda(N-pcd)` by Vaughan and then studies Fourier blocks. G145 instead follows the task instruction literally: **recombine all reflected Vaughan pieces before taking absolute values**, recovering the original nonnegative `Lambda(q)` with
\[
q=N-pcd.
\tag{6}
\]
This recombination is an identity. The conclusion below is therefore for the prime-only `c` box of the original G126 packet, not for one isolated signed Vaughan subclass.

For
\[
\rho=1/10,\qquad \kappa=3/20,\qquad \delta=3/4,
\tag{7}
\]
we have
\[
\rho<\kappa<\delta,\qquad \rho+\kappa+\delta=1,
\qquad \kappa<2\rho.
\tag{8}
\]
After harmless fixed shrinkage of the dyadic windows, `c<P^2`. If `c` were composite while `P^-(c)>p\asymp P`, then `c>p^2\gg P^2`, contradiction. Hence every admissible `c` is prime and
\[
\mu(c)=-1.
\tag{9}
\]
The outer minus in (4) therefore cancels (9). On this box the coefficient is nonnegative:
\[
\mathcal T_{\mathcal B}
=
\sum_{p,c,d}
\omega_p\frac{\Lambda(d)}{\log(cd)}
\Xi(p,c,d)\Lambda(q),
\qquad q=N-pcd.
\tag{10}
\]
Because `p,c,d` lie in disjoint prime ranges, their ordering is exactly
\[
\boxed{p<c<d}
\tag{11}
\]
for sufficiently large `N`; `(c,d)=1` and `d>p` are then automatic. Dropping any remaining nonnegative endpoint/coprimality selector can only enlarge an upper bound.

G132 explicitly localizes to a fixed subbox with `PCD=c_0N`, `0<c_0<1`, so the reflected variable satisfies
\[
q\asymp N.
\tag{12}
\]
This macroscopic `q` localization is retained below.

---

## 2. Proper prime powers in the reflected `Lambda` are negligible

The task asks for one prime plus a product of three primes. Formula (10) still has the von Mangoldt support `q=s^k`, `k>=1`.

If `k>=2` and `q\asymp N`, there are `O(N^{1/2})` possible proper prime powers `q`. For each such `q`, the equation
\[
pcd=N-q
\]
has at most one ordered representation inside the three disjoint prime windows `P<C<D` by unique factorization. Since
\[
0<\frac{\Lambda(d)}{\log(cd)}\le1,
\qquad \Lambda(q)\le L,
\tag{13}
\]
and `omega_p<=L` even in the hostile stress packet, the total proper-prime-power contribution is
\[
O(N^{1/2}L^2)=o(N/L).
\tag{14}
\]
Thus it is legitimate, at the required scale, to restrict (10) to prime `q`.

---

## 3. Fixed `p,c`: reduce to two prime linear forms in `d`

Fix primes `p\asymp P`, `c\asymp C`, and write
\[
A=pc.
\tag{15}
\]
Let `I_{p,c}` be the intersection of the `d\asymp D` interval with the macroscopic `q=N-Ad` localization. Its length `H` is at most a constant multiple of `D`.

We need only upper-bound
\[
R_{p,c}
:=\#\{d\in I_{p,c}: d\text{ prime},\ N-Ad\text{ prime}\}.
\tag{16}
\]
This is a standard dimension-two sieve problem for the polynomial
\[
F_A(n)=n(N-An).
\tag{17}
\]
Choose
\[
z=P^{1/2}.
\tag{18}
\]
Then `z<p<c` throughout the box for large `N`, so every prime `ell<z` is coprime to `A`.

For a prime `ell<z`, let `nu(ell)` be the number of roots of `F_A(n)=0 (mod ell)`. Since `A` is invertible modulo `ell`,
\[
\boxed{
\nu(\ell)=
\begin{cases}
1,&\ell=2\text{ or }\ell\mid N,\\
2,&\ell\nmid 2N.
\end{cases}}
\tag{19}
\]
Indeed the two candidate roots are `n=0` and `n=N A^{-1}`; they coincide exactly when `ell|N`. For squarefree `r` supported on primes below `z`, the Chinese remainder theorem makes `nu(r)` multiplicative and gives the exact interval count
\[
\#\{n\in I_{p,c}:r\mid F_A(n)\}
=
\frac{H\nu(r)}r+O(\nu(r)).
\tag{20}
\]
This is pointwise in the fixed even target `N`; there is no average over `N`, `p`, `c`, or interval centers.

Every actual solution of (16) has both prime values `d,q` much larger than `z`, hence lies in the sifted set
\[
(F_A(d),\prod_{\ell<z}\ell)=1.
\tag{21}
\]

---

## 4. Classical Selberg upper sieve and the local factor

Apply the classical Selberg upper-bound sieve to (20). In the standard dimension-two form, with Selberg weights supported below `z`, it gives
\[
R_{p,c}
\ll
\mathfrak S_z(N)\frac{H}{(\log z)^2}
+z^2(\log z)^{O(1)},
\tag{22}
\]
where the local factor is the truncated Goldbach/twin-prime factor generated by (19). Explicitly its Euler factors are obtained from
\[
1-\frac{\nu(\ell)}\ell
=
\begin{cases}
1-1/\ell,&\ell\mid N,\\
1-2/\ell,&\ell\nmid 2N.
\end{cases}
\tag{23}
\]
Relative to `(1-1/ell)^2`, an odd `ell\nmid N` contributes
\[
\frac{1-2/\ell}{(1-1/\ell)^2}
=1-\frac1{(\ell-1)^2},
\tag{24}
\]
while replacing that generic factor at an odd divisor `ell|N` multiplies the local constant by
\[
\frac{\ell-1}{\ell-2}.
\tag{25}
\]
The prime `2` supplies the usual factor `2`. Thus
\[
\mathfrak S_z(N)\ll \mathfrak S(N),
\qquad
\mathfrak S(N)
=2C_2\prod_{\substack{\ell\mid N\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\tag{26}
\]
Standard Mertens estimates give, uniformly in even `N`,
\[
\mathfrak S(N)\ll \log\log(3N).
\tag{27}
\]

The only feature of the sieve remainder needed here is that it is polynomially smaller than the main scale. With `z=P^{1/2}=N^{1/20}`, (22) has per-`(p,c)` remainder at most `P L^{O(1)}` in this standard Selberg setup, while `H\asymp D=N^{3/4}`. There is enormous power slack.

This is precisely where the local arithmetic beats the G132 Fourier Cauchy estimate: the sieve sees **two simultaneous prime conditions in one long variable**, contributing two logarithmic densities. Parseval did not.

---

## 5. Sum the fixed exponent box and restore every log normalization

Classical Chebyshev/PNT upper bounds give
\[
\#\{p\asymp P\}\ll\frac{P}{\log P},
\qquad
\#\{c\asymp C\}\ll\frac{C}{\log C}.
\tag{28}
\]
Here
\[
\log P=(1/10+o(1))L,
\quad
\log C=(3/20+o(1))L,
\quad
\log z=(1/20+o(1))L.
\tag{29}
\]
Summing (22) over the prime `p,c` windows, using `H\ll D` and `PCD\asymp N`, yields
\[
\begin{aligned}
R_{\mathcal B}(N)
&\ll
\frac{P}{\log P}\frac{C}{\log C}
\left(
\mathfrak S(N)\frac{D}{(\log z)^2}
+P L^{O(1)}
\right)\\
&\ll
\boxed{
\mathfrak S(N)\frac{N}{L^4}
+N^{7/20}L^{O(1)} }.
\end{aligned}
\tag{30}
\]
The error exponent is reproducible:
\[
P^2C=N^{2/10+3/20}=N^{7/20}.
\tag{31}
\]

Now restore the exact peeled weight. For prime `d`,
\[
\frac{\Lambda(d)}{\log(cd)}
=
\frac{\log d}{\log c+\log d}
=\frac{\delta}{\kappa+\delta}+o(1)
=\frac56+o(1),
\tag{32}
\]
so in particular it is at most `1`. For the macroscopic prime `q`,
\[
\Lambda(q)=\log q=(1+o(1))L.
\tag{33}
\]
For the G126 unit Möbius core `omega_p=1`, (30) therefore gives
\[
\mathcal T_{\mathcal B}^{(1)}
\ll
\mathfrak S(N)\frac{N}{L^3}
+N^{7/20}L^{O(1)}.
\tag{34}
\]
Route064's full centered coefficient can carry one additional common parent singular-series factor. Restoring that factor changes the displayed main bound only to
\[
\ll \mathfrak S(N)^2\frac{N}{L^3}+N^{7/20}L^{O(1)}\mathfrak S(N),
\]
which is still `o(N/L)` by `mathfrak S(N)\ll loglog(3N)`. Thus the conclusion is unchanged whether one quotes the stripped G126 core or the fully restored Route064 centered contribution.
Using (27),
\[
\frac{\mathcal T_{\mathcal B}^{(1)}}{N/L}
\ll
\frac{\log\log N}{L^2}+N^{-13/20}L^{O(1)}\to0.
\tag{35}
\]

For the hostile derivative packet,
\[
\omega_p=\log p=(1/10+o(1))L,
\tag{36}
\]
so
\[
\mathcal T_{\mathcal B}^{(\log p)}
\ll
\mathfrak S(N)\frac{N}{L^2}
+N^{7/20}L^{O(1)},
\tag{37}
\]
and
\[
\frac{\mathcal T_{\mathcal B}^{(\log p)}}{N/L}
\ll
\frac{\log\log N}{L}+N^{-13/20}L^{O(1)}\to0.
\tag{38}
\]
If the same additional Route064 parent singular-series factor is restored, the leading ratio becomes `O((loglog N)^2/L)`, still tending to zero. This proves (2)–(3) with the requested exact logarithmic normalization and with the parent common factor audited separately.

---

## 6. Consistency check against G132's major arc

G132 itself computed a nonzero major-arc main of size
\[
\asymp \mathfrak S(N)\frac{N}{L^3}
\tag{39}
\]
for the unit box and one factor `L` larger for `omega_p=log p`. That is exactly the scale predicted by the fixed-box sieve bound (34), (37).

The apparent contradiction in G132 was only between two **upper bounds**:

- arithmetic sparsity / two-linear-form sieve: `N/L^3` (unit) or `N/L^2` (stress), up to the local factor;
- phase-blind Fourier Cauchy: `N/L` (unit) or `N` (stress).

The second bound is simply too crude by two logarithms. It never implied that the actual signed Fourier coefficient had size `N/L`.

Therefore the correct status is:

\[
\boxed{\text{G132 `L^2` endpoint obstruction: valid for that method; prime-only local box obstruction: refuted.}}
\tag{40}
\]

---

## 7. Why this does not close the whole prime-only sector

The dyadic localization is essential. If one sums fixed `(P,C)` boxes over a broad prime-only region, the two logarithms gained from the `p,c` prime counts can be consumed by the number/harmonic mass of factor scales.

Schematically, after the two-linear-form sieve in `d`, the unit weighted contribution behaves like
\[
\frac{N}{L}
\sum_p\frac1p\sum_c\frac1c
\tag{41}
\]
over the admissible prime factor ranges. On fixed exponent intervals, each prime harmonic sum can have constant order. Thus a broad two-parameter family can naturally return to the `N/L` scale (with the target local factor). This is consistent with Route069/G122's warning that positive factor-restricted sieve mains can accumulate at the entire parent reserve.

So (34) must **not** be multiplied by a crude `O(L^2)` box count and declared globally negligible. The conclusion is only that the particular G132 localized witness does not certify a missing local theorem.

Moreover, outside `C<P^2`, the rough `c` variable can be composite and `mu(c)` is no longer frozen. Those boxes again require genuine signed cancellation or cross-sector recombination. Nothing here controls them.

---

## 8. Primary-literature audit through 2026

### 8.1 Classical upper sieve — directly sufficient locally

**Atle Selberg,** *On an elementary method in the theory of primes*, Det Kongelige Norske Videnskabers Selskabs Forhandlinger 19 (1947), 64–67.

The classical Selberg upper-bound sieve is exactly the tool needed after fixing `p,c`: the sequence is an interval and the two local roots (19) are explicit. No distribution theorem for primes in progressions, no Type III estimate, and no averaging over targets is needed for the local upper bound.

**Verdict:** directly supplies the required type of fixed-target upper-bound mechanism; the specialization (19)–(38) is the G145 calculation.

### 8.2 Chen / Ross almost-prime Goldbach

**Jing-Run Chen,** *On the representation of a large even integer as the sum of a prime and the product of at most two primes*, Scientia Sinica 16 (1973), 157–176. Chen proves a fixed-target theorem for every sufficiently large even integer: prime plus `P_2`.

**P. M. Ross,** *On Chen's Theorem that Each Large Even Number has the Form P1+p2 OR p1+p2p3*, Journal of the London Mathematical Society (2) 10 (1975), 500–506, DOI `10.1112/jlms/s2-10.4.500`.

These are highly relevant methodologically: Chen's architecture obtains lower almost-prime mass and upper-bounds unwanted higher-factor configurations. But an existence theorem `prime+P_2` does not itself give an asymptotic or cancellation theorem for this prescribed `p<c<d` `prime+P_3` box. The local upper-bound part is simpler and already follows from Selberg sieve.

**Verdict:** fixed-`N`, but not a black-box localized `q+pcd` asymptotic; not needed for (34).

### 8.3 Li–Liu 2026

**Jiamin Li and Jianya Liu,** *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224 (2026). They prove unconditionally that every sufficiently large even `N` has
\[
N=p+rq,
\]
with `p,q` prime, `r=1` or prime, and `r<=q^{0.9}`; under Elliott–Halberstam the exponent is further improved.

This is a genuinely **every sufficiently large fixed even `N`** result, so no almost-all loophole is involved. Nevertheless its conclusion is about a prime plus a constrained semiprime; it does not furnish the exact localized four-prime count `q+pcd=N`, nor does its existential lower bound estimate the G132 box.

**Verdict:** important current fixed-target almost-prime benchmark; interface mismatch for the exact localized `P_3` box.

### 8.4 Ternary Goldbach / circle method

**H. A. Helfgott,** *The ternary Goldbach conjecture is true*, arXiv:1312.7748, and *The ternary Goldbach problem*, arXiv:1501.05438; see also *Minor arcs for Goldbach's problem*, arXiv:1205.5252, and *Major arcs for Goldbach's problem*, arXiv:1305.2897.

Helfgott proves a fixed-target theorem for an **additive** three-prime convolution `p_1+p_2+p_3=N`. That extra additive prime factor gives the circle method enough averaging. G145 has one additive prime and a **multiplicative** triple product `pcd`; fixing `p,c` leaves the twin-prime-type pair `d, N-pcd`. The ternary theorem does not transform into an asymptotic for that pair.

**Verdict:** fixed-target circle-method success in a different convolution geometry; no direct transplant.

### 8.5 Type III / beyond-root AP distribution

**Yitang Zhang,** *Bounded gaps between primes*, Annals of Mathematics 179 (2014), 1121–1174, DOI `10.4007/annals.2014.179.3.7`.

**D. H. J. Polymath,** *New equidistribution estimates of Zhang type*, arXiv:1402.0811 (2014), proving prime distribution estimates to large smooth squarefree moduli.

**James Maynard,** *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250 (2020), proving mean-value AP results beyond `x^{1/2}` for moduli with conveniently sized divisors, uniformly in residue classes.

These Type III / dispersion results are mean-value distribution theorems over moduli. They do not state a fixed-target asymptotic for the simultaneous primality of `d` and `N-pcd` with prescribed `p<c<d`. More importantly, G145 does not need them to upper-bound the sign-frozen local box.

**Verdict:** no direct fixed-target `q+pcd` black box; overpowered and mismatched for the local upper bound.

### 8.6 Recent binary Goldbach exceptional-set / Goldbach-prime distribution work

**Gautami Bhowmik and Lasse Grimmelt,** *The exceptional set of the Goldbach problem*, arXiv:2607.27282 (2026), surveys and refines the major/minor-arc exceptional-set framework.

**Mizuki Akeno,** *On the level of distribution of Goldbach primes and its applications*, arXiv:2606.29559 (2026), proves its level-of-distribution statement for **almost all even `N`**.

These results are useful calibration but cannot be promoted to every fixed target. G145 uses neither of them in (22)–(38).

**Verdict:** not admissible as every-`N` substitutes; no hidden averaging used here.

---

## 9. Classification

- G132 prime-only lemma `C<P^2` forces `c` prime and `mu(c)=-1`: **proved lemma; independently confirmed**.
- exact ordering `p<c<d` in the `(1/10,3/20,3/4)` box: **proved lemma**.
- recombination of reflected Vaughan classes to `Lambda(q)`: **exact identity, inherited from G126/G132 and used before absolute values**.
- proper reflected prime powers contribute `O(N^{1/2}L^2)`: **proved lemma** for the disjoint macroscopic box.
- local root count (19)–(20): **proved lemma**.
- Selberg upper-sieve specialization (22): **literature-dependent classical theorem with exact local data supplied here**.
- localized quadruple bound (30): **proved from the Selberg upper sieve + classical prime-count upper bounds**.
- unit and `log p` weighted bounds (34), (37): **proved lemma**, both `o(N/log N)` for the fixed box.
- G132 claim that phase-blind `L^2\times L^2` cannot by itself beat `N/log N`: **confirmed**.
- G132 prime-only box as a genuine local theorem survivor: **refuted**.
- full prime-only family globally `o(N/log N)` by this positive sieve: **not proved; generally the harmonic factor-scale budget returns to the endpoint**.
- composite-`c` signed Route070 packet: **open**.
- Goldbach conjecture: **open**.

---

## Bottom line

The first prime-only `c` cell found by G132 has a frozen sign, and that fact is more useful than G132 allowed: after recombining the reflected prime side, there is no reason to force cancellation through Fourier norms. Fixing the two small primes `p,c` leaves two linear forms in the long variable `d`, and the classical dimension-two upper sieve supplies the missing two logarithmic densities pointwise for every fixed target.

Hence the localized G132 witness satisfies
\[
\mathcal T_{\mathcal B}^{(1)}=o(N/\log N),
\qquad
\mathcal T_{\mathcal B}^{(\log p)}=o(N/\log N).
\]
The real obstruction moves back to **aggregation and sign**: broad factor-scale families can accumulate to the parent `N/log N` reserve, and once `c` is allowed to be composite the Möbius parity reappears. G145 therefore removes a false local bottleneck but does not close the parent route.