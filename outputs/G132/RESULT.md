# G132 RESULT — direct circle attack on `ab+pcd=N`: a prime-only `c` box reaches the `N/log N` endpoint and survives

Date: 2026-08-29  
Durable child: `goldbach-g132-260829`  
Logical session: `s_cdc3dd2763729e896f2fe24f`

## Executive verdict

**No direct pre-Cauchy circle-method closure was found.** The obstruction is sharper than a generic statement that current minor-arc bounds are weak.

Starting from the exact G126 block

\[
\mathcal T_j(\mathcal B)
=-\!\sum_{ab+pcd=N}
\omega_p\alpha_j(a)\beta_j(b)
\frac{\mu(c)\Lambda(d)}{\log(cd)}\Xi_{\mathcal B}(a,b,p,c,d),
\tag{1}
\]

Fourier orthogonality gives an exact, selector-preserving circle representation. However, in the prioritized fixed-power regime there are macroscopic blocks where the least-prime selector itself **freezes the Möbius sign**.

Take, up to fixed harmless constants in the dyadic windows,

\[
P=N^{1/10},\qquad C=N^{3/20},\qquad D=N^{3/4},
\qquad PCD\asymp N.
\tag{2}
\]

Because `C<P^2` and the exact canonical selector has `P^-(c)>p` with `p\asymp P`, every admissible `c\asymp C` is prime for large `N`. Hence

\[
\boxed{\mu(c)=-1\quad\text{throughout this block}.}
\tag{3}
\]

There is no Möbius cancellation left for Davenport to exploit. The three prime scales are disjoint, so the product `pcd` has a unique representation in the block. For the centered unit-weight packet `\omega_p=1`, Parseval and the prime number theorem give

\[
\boxed{
\|G_{P,C,D}\|_2\asymp \frac{N^{1/2}}{(\log N)^{3/2}},
}
\tag{4}
\]

where `G` is the exact `p,c,d` Fourier polynomial. If one makes the **optimistic** move of recombining all Vaughan pieces on the other side back into the full prime polynomial, then

\[
\|S_\Lambda\|_2\asymp (N\log N)^{1/2}.
\tag{5}
\]

Therefore the best phase-blind `L^2\times L^2` estimate is already

\[
\boxed{
\|S_\Lambda\|_2\|G_{P,C,D}\|_2\asymp \frac N{\log N},
}
\tag{6}
\]

**exactly at the parent closure margin, not `o(N/log N)`.** For the derivative stress test `\omega_p=\log p`, the same product is `\asymp N`.

Keeping individual Vaughan classes instead of optimistically recombining them only worsens the logarithmic budget. Thus the first clean surviving box is already a sign-frozen prime-only `c` box, before any sophisticated minor-arc issue arises.

On major arcs this box has a nonzero main, not an error. Its rational local coefficient is the same `\mu(q)/\varphi(q)` factor as one prime sum; paired with the reflected prime factor it contributes the ordinary Goldbach singular-series kernel. Hence the box main must be retained and recombined with the Route064 centered scalar. Discarding it blockwise is illegal.

**Goldbach remains open.** The direct circle reformulation is useful diagnostically, but current separate exponential-sum estimates do not supply the phase-sensitive cross-correlation needed to beat (6).

---

## 1. Exact Fourier representation with every selector retained

Fix one dyadic G126 block

\[
p\asymp P,\quad a\asymp A,\quad b\asymp B,
\quad c\asymp C,\quad d\asymp D,
\tag{7}
\]

and let `Xi_B` carry **all** conditions inherited from G126: squarefreeness, `p<P^-(c)` (or the stronger `alpha<P^-(c)` clean selector), `d>p`, `(c,d)=1`, coprimality to the fixed target when required, moving endpoint restrictions, and the dyadic cutoffs. No selector is dropped below.

For one Vaughan class `j=2,3,4`, define

\[
F_j(\theta)
:=\sum_{a\asymp A}\sum_{b\asymp B}
\alpha_j(a)\beta_j(b)\Xi^{(ab)}_{\mathcal B}(a,b)
 e(\theta ab),
\tag{8}
\]

and

\[
G_{\mathcal B}(\theta)
:=\sum_{p\asymp P}\sum_{c\asymp C}\sum_{d\asymp D}
\omega_p\mu(c)\frac{\Lambda(d)}{\log(cd)}
\Xi^{(pcd)}_{\mathcal B}(p,c,d)
 e(\theta pcd).
\tag{9}
\]

If a selector genuinely couples the two sides, leave it inside a finite partition of the block rather than deleting it. For the G126 selectors, after the usual localization of the physical endpoints the arithmetic roughness lives on the `p,c,d` side, so (8)–(9) are the exact relevant separated factors.

Fourier orthogonality then gives

\[
\boxed{
\mathcal T_j(\mathcal B)
=-\int_0^1F_j(\theta)G_{\mathcal B}(\theta)e(-N\theta)\,d\theta .
}
\tag{10}
\]

This is an identity, not an approximation.

There is an important consistency check. If all dyadic `D`-blocks are recombined before absolute values, the prime-divisor peel

\[
-\frac1{\log r}\sum_{cd=r}\mu(c)\Lambda(d)=\mu(r)
\tag{11}
\]

collapses exactly back to the original rough Möbius coefficient. Thus the `d` expansion does not generate cancellation by itself; it only redistributes the original sign among positive prime-divisor weights.

---

## 2. Exact sign-freezing lemma from least-prime roughness

### Lemma 2.1 — prime-only `c` band

Suppose on a block

\[
p\asymp P,\qquad c\asymp C,
\qquad P^-(c)>p,
\tag{12}
\]

and the fixed constants in the dyadic windows are chosen so that

\[
2C<P^2.
\tag{13}
\]

Then every admissible `c>1` is prime.

**Proof.** If `c` were composite, every prime factor of `c` would exceed `p\gg P`; hence `c>P^2` up to the fixed endpoint constants, contradicting (13). ∎

Consequently `mu(c)=-1` identically on this band. The selector that was supposed to expose a Möbius sign has instead selected a fixed sign.

For `P=N^\rho`, every exponent band

\[
\rho<\kappa<2\rho,
\qquad C=N^\kappa,
\tag{14}
\]

contains such prime-only cells after shrinking fixed dyadic constants. At the prioritized `\rho=1/10`, choose

\[
\boxed{\kappa=3/20.}
\tag{15}
\]

Then taking

\[
\delta=1-\rho-\kappa=3/4
\tag{16}
\]

makes `PCD\asymp N`. To keep the complement `ab=N-pcd` macroscopic, choose fixed subboxes with, say, `PCD=c_0N` for one fixed `0<c_0<1`; this changes no exponent or logarithmic calculation.

This is the first clean survivor when one descends from the top `p` shell into the first nontrivial rough `c` band: the Möbius sign has already disappeared before any dispersion Cauchy.

---

## 3. Reproducible `L^2` norm of the surviving `p,c,d` factor

Write

\[
\rho=\frac1{10},\qquad
\kappa=\frac3{20},\qquad
\delta=\frac34,
\qquad \rho+\kappa+\delta=1.
\tag{17}
\]

The three prime scales `P<C<D` are disjoint. Hence a number in this block has at most one ordered representation `m=pcd` with `p,c,d` in the prescribed windows. This removes multiplicity from Parseval.

On the block, `c` and `d` are prime and

\[
\left|\frac{\Lambda(d)}{\log(cd)}\right|
=\frac{\log d}{\log c+\log d}
=\frac{\delta}{\kappa+\delta}+o(1).
\tag{18}
\]

The prime number theorem gives

\[
\#\{p\asymp P\}\sim\frac{P}{\rho L},\quad
\#\{c\asymp C\}\sim\frac{C}{\kappa L},\quad
\#\{d\asymp D\}\sim\frac{D}{\delta L},
\quad L:=\log N.
\tag{19}
\]

For `\omega_p=1`, exact Parseval therefore yields

\[
\begin{aligned}
\|G\|_2^2
&=\sum_m|g(m)|^2\\
&\sim
\left(\frac{\delta}{\kappa+\delta}\right)^2
\frac{P}{\rho L}\frac{C}{\kappa L}\frac{D}{\delta L}\\
&=
\frac{\delta}{\rho\kappa(\kappa+\delta)^2}
\frac{PCD}{L^3}.
\end{aligned}
\tag{20}
\]

Since `PCD\asymp N`, this proves (4).

For the derivative stress packet `\omega_p=\log p=(\rho+o(1))L`, (20) is multiplied by `\rho^2L^2`, so

\[
\boxed{\|G_{\log p}\|_2\asymp (N/L)^{1/2}.}
\tag{21}
\]

The same block also gives an exact global `L^\infty` scale. All coefficients have the same sign at `theta=0`, so

\[
\boxed{
|G(0)|\asymp \frac{N}{L^3}
\quad(\omega_p=1),
\qquad
|G_{\log p}(0)|\asymp\frac N{L^2}.
}
\tag{22}
\]

Thus the exact selected polynomial cannot satisfy a Davenport-style `N/L^A` bound for arbitrary `A` uniformly in frequency: the major frequency already has an explicit nonzero main.

---

## 4. The strongest phase-blind comparison already stops at the endpoint

Forget the individual Vaughan pieces for a moment and recombine them back to the full reflected prime polynomial on a macroscopic complement interval,

\[
S_\Lambda(\theta)=\sum_{n\asymp N}\Lambda(n)e(\theta n).
\tag{23}
\]

This is **optimistic** for the circle attack because it removes all decomposition log losses. Parseval plus the prime number theorem gives

\[
\boxed{\|S_\Lambda\|_2^2\sim N\log N.}
\tag{24}
\]

Therefore

\[
\left|\int_E S_\Lambda(\theta)G(\theta)e(-N\theta)d\theta\right|
\le \|S_\Lambda\|_2\|G\|_2
\asymp \frac N L
\tag{25}
\]

for any measurable set `E`, including the minor arcs. There is no little-`o` saving.

For `\omega_p=\log p`, the same estimate is `\asymp N`.

This is a robust obstruction: a proof based only on separate `L^2` information for the two Fourier factors cannot close the unit packet, even after favorable Vaughan recombination.

---

## 5. Honest `L^2` losses for the individual Vaughan classes

For completeness, retain G126's exact classes. If

\[
\gamma_j(n)=\sum_{ab=n}\alpha_j(a)\beta_j(b),
\tag{26}
\]

then

\[
|\gamma_j(n)|^2
\le \tau(n)\sum_{ab=n}|\alpha_j(a)\beta_j(b)|^2
\tag{27}
\]

and `tau(ab)<=tau(a)tau(b)`. On `AB\asymp N`, the standard divisor moments give safe block bounds.

### V2

`|alpha_2(a)|<=log a`, `beta_2(b)=1`. Hence

\[
\sum_a\tau(a)|\alpha_2(a)|^2\ll A L^3,
\qquad
\sum_b\tau(b)\ll BL,
\tag{28}
\]

so

\[
\boxed{\|F_2\|_2\ll N^{1/2}L^2.}
\tag{29}
\]

### V3

`alpha_3(a)=mu(a)1_{a<=V}`, `beta_3(b)=log b`, so similarly

\[
\boxed{\|F_3\|_2\ll N^{1/2}L^2.}
\tag{30}
\]

### V4

`alpha_4(a)=-Lambda(a)1_{a>U}`, `beta_4(b)=c_V(b)1_{b>V}` and `|c_V(b)|<=tau(b)`. Using

\[
\sum_{a\le A}\tau(a)\Lambda(a)^2\ll A L,
\qquad
\sum_{b\le B}\tau(b)^3\ll B L^7,
\tag{31}
\]

one gets the safe estimate

\[
\boxed{\|F_4\|_2\ll N^{1/2}L^4.}
\tag{32}
\]

Pairing (29)–(32) with (4) gives

\[
\|F_{2,3}\|_2\|G\|_2\ll N L^{1/2},
\qquad
\|F_4\|_2\|G\|_2\ll N L^{5/2}.
\tag{33}
\]

Relative to `N/L`, the losses are respectively `L^{3/2}` and `L^{7/2}`. The derivative stress packet loses one additional factor `L`.

These are only safe upper bounds; the decisive fact is that even the much stronger recombined estimate (25) merely reaches the endpoint.

---

## 6. What Davenport would give — and why it is not a legal estimate for this block

The classical Davenport theorem gives, for every fixed `A>0`,

\[
\sup_{\theta\in\mathbb R}
\left|\sum_{n\le X}\mu(n)e(\theta n)\right|
\ll_A \frac X{(\log X)^A}.
\tag{34}
\]

Green–Tao's linear-phase discussion records this as the classical degree-one Möbius orthogonality input.

But G132 needs

\[
\sum_{c\asymp C}\mu(c)
1_{P^-(c)>p}\,W(c;p,d,N)e(\theta pdc),
\tag{35}
\]

with a moving least-prime cutoff and the exact squarefree/coprime/end-point selectors. Equation (34) does **not** estimate (35). In the concrete cell (17), (35) reduces to

\[
-\sum_{c\asymp C\atop c\text{ prime}}W(c;p,d,N)e(\theta pdc),
\tag{36}
\]

which has no Möbius cancellation at all.

Even a counterfactual deletion of the selector would not by itself finish the circle argument. If one inserted (34) for the bare `c`-sum and then summed `p,d` absolutely, one would obtain an arbitrarily large logarithmic saving in `\|G\|_\infty`, but pairing it with the only unconditional phase-blind `L^1` estimate

\[
\|S_\Lambda\|_1\le\|S_\Lambda\|_2\asymp (NL)^{1/2}
\tag{37}
\]

still leaves a factor `N^{1/2}` that no fixed power of `log N` can overcome. So the illegal bare-Davenport route fails twice: first at the selector, and then at normalization.

---

## 7. Minor arcs: honest bounds and the first missing saving

For the reflected prime factor, the classical Vinogradov–Vaughan bound states that if `(a,q)=1` and `|theta-a/q|<q^{-2}`, then schematically

\[
|S_\Lambda(\theta)|
\ll
\left(Nq^{-1/2}+N^{4/5}+(Nq)^{1/2}\right)L^{O(1)}.
\tag{38}
\]

This is a genuine pointwise minor-arc frequency bound.

For the exact `p,c,d` factor, the following bounds are honest in the survivor cell:

\[
\|G\|_2\asymp N^{1/2}L^{-3/2},
\qquad
\|G\|_\infty\ll \|g\|_1\asymp N/L^3,
\tag{39}
\]

with equality in order at the major frequency `0`. There is no selector-compatible Davenport improvement available in this block because of (3).

Trying to use (38) on a central minor denominator `q\asymp N^{1/2}` gives

\[
\|S_\Lambda\|_{\infty,\mathfrak m}
\ll N^{4/5}L^{O(1)}.
\tag{40}
\]

But then

\[
\int_{\mathfrak m}|S_\Lambda G|
\le
\|S_\Lambda\|_{\infty,\mathfrak m}\|G\|_1
\le
\|S_\Lambda\|_{\infty,\mathfrak m}\|G\|_2
\tag{41}
\]

is at best

\[
N^{13/10}L^{-3/2+O(1)},
\tag{42}
\]

which misses `N/L` by a power `N^{3/10-o(1)}`. Reversing the roles does not help with the available exact `G` sup bound.

More fundamentally, on a set of measure at most one, separate `L^p` interpolation does not beat the `L^2\times L^2` endpoint unless one factor is known below its `L^2` scale on the same frequency set. Here (25) already saturates the needed logarithmic scale, while (40) is still much larger than the square-root scale. Thus generic Hölder/Cauchy manipulations cannot produce the missing little-`o`.

The necessary new input is phase-sensitive and joint:

\[
\boxed{
\int_{\mathfrak m}F(\theta)G(\theta)e(-N\theta)d\theta
=o(N/\log N)
}
\tag{43}
\]

for the exact selected factors, not separate smallness of `F` and `G`.

### First failure quantified

For the clean survivor (17), the optimistic phase-blind bound is exactly `\asymp N/L`. Hence the missing saving is **any unbounded factor** `h(N)\to\infty`; equivalently one needs

\[
\int_{\mathfrak m}FGe(-N\theta)
\ll \frac{N}{Lh(N)}.
\tag{44}
\]

At the level of the individual V2/V3 safe norms, the current bound loses `L^{3/2}` relative to the target; V4 loses `L^{7/2}`. A pure one-sided use of the Vinogradov–Vaughan sup bound in the central minor range loses a power `N^{3/10-o(1)}`.

---

## 8. Major arcs: the box has a real Goldbach-type main

The sign-frozen cell is actually the easiest place to see the local main explicitly.

Take a reduced rational `a/q` with `q` polylogarithmic. Since `p,c,d` are fixed-power primes, they are eventually coprime to `q`. For every unit residue `r mod q`, the number of triples

\[
(u,v,w)\in((\mathbb Z/q\mathbb Z)^\times)^3,
\qquad uvw=r,
\tag{45}
\]

is exactly `phi(q)^2`: choose `u,v` freely and solve for `w`.

Therefore

\[
\sum_{u,v,w\in(\mathbb Z/q\mathbb Z)^\times}
 e(auv w/q)
=\varphi(q)^2 c_q(a).
\tag{46}
\]

After the three prime-progression density factors `1/phi(q)^3`, the rational coefficient of the `pcd` factor is

\[
\boxed{\frac{c_q(a)}{\varphi(q)}=\frac{\mu(q)}{\varphi(q)}}
\tag{47}
\]

for squarefree reduced `q`, exactly the same coefficient as a single prime sum. The fixed `mu(c)=-1` supplies the block sign.

After recombining Vaughan on the `ab` side to `Lambda`, the other rational factor is again `mu(q)/phi(q)`. Summing over reduced numerators against `e(-Na/q)` therefore produces

\[
\sum_q\frac{\mu(q)^2c_q(N)}{\varphi(q)^2},
\tag{48}
\]

the ordinary Goldbach singular-series kernel.

Consequently the block has an explicit principal major term of the shape

\[
\boxed{
M_{\mathcal B}(N)
=+\mathfrak S(N)\,J_{\mathcal B}(N)
\frac{PCD}{\rho\kappa(\kappa+\delta)L^3}
+o(N/L^3)
}
\tag{49}
\]

for `omega_p=1`, where `J_B` is the positive archimedean volume imposed by the fixed smooth/dyadic windows and the equality `n+pcd=N`. The displayed sign is the sign in the G126 peeled block (1): the outer minus combines with `mu(c)=-1`.

For `omega_p=log p`, (49) is larger by `(rho+o(1))L`, hence has scale `N/L^2`.

Equation (49) must **not** be called a negligible error. A two-parameter family of such dyadic factor cells can accumulate to the global `N/L` scale. The full Route064 centered coefficient also contains its singular-series Möbius term and the physical `-log p` boundary term. Therefore the correct operation is to retain these local mains and recombine them with the complete Route064/Route006 centering. The algebraic identity (11) guarantees that recombining all prime-divisor blocks recovers the original rough Möbius packet; it does not make its main disappear.

This matches G118/G126's warning that physical or factor-restricted components can have macroscopic mains even when the final centered scalar is much smaller after signed recombination.

---

## 9. Cutoff comparison

### 9.1 Fixed power `alpha=N^(1/10-epsilon)`

This is the best of the three regimes for a first circle attack. The rough-support density supplies two logarithmic prime/rough factors on the `p,c` side, and the global Route065 parity tax is only iterated-logarithmic. Nevertheless the prime-only band `rho<kappa<2rho` exists and gives the endpoint witness (25).

A useful general heuristic, made rigorous as an upper-sieve norm bound when the least-prime representation is unique, is

\[
\|G\|_2
\lesssim
\frac{N^{1/2}}{(\log N)^{1/2}\log P}
\quad(\omega_p=1),
\tag{50}
\]

so pairing with the recombined prime-side norm gives

\[
\|S_\Lambda\|_2\|G\|_2
\lesssim \frac N{\log P}.
\tag{51}
\]

For `P=N^rho`, this is `N/(rho L)`: the correct endpoint scale, but not a little-`o`.

### 9.2 `eta=1/3`

At the top shell `p\asymp N^{1/3}`, the sign-freezing becomes stronger. If `c` were composite with `P^-(c)>p`, then `c>p^2`; also `d>p`, hence

\[
pcd>p^4\asymp N^{4/3}>N,
\tag{52}
\]

impossible. So `c` is necessarily prime in every macroscopic top-shell packet. There is **no Möbius cancellation in `c` at all** there.

Route068's `eta=1/3` advantage is different: rough squarefree composite complements become favorable in the full centered sign analysis. That one-sided sign fact may be useful globally, but it does not improve the present direct Möbius-Fourier mechanism.

### 9.3 Subpower `alpha=exp((loglog N)^3)`

Now `log P=o(log N)`, so the phase-blind scale (51) becomes roughly

\[
\frac N{(\log\log N)^3},
\tag{53}
\]

already larger than `N/L` by `L/(loglog N)^3` before the additional family/logarithmic bookkeeping emphasized by Route065. Rough `c` can also contain an unbounded number of prime factors, so a finite prime-product decomposition no longer uniformly replaces the selector.

Thus subpower is worse for this circle route unless one imports a genuinely new theorem that is uniform for the exact sifted/least-prime coefficient.

---

## 10. Modern Möbius Fourier/Gowers inputs: exact applicability audit

### Davenport / Green–Tao linear phase

**[literature]** Davenport's classical theorem gives arbitrary fixed logarithmic saving for the complete Möbius exponential sum, uniformly in the linear phase. Green–Tao cite this as the degree-one case of Möbius orthogonality.

**[refuted application]** It does not estimate the moving sifted sequence `mu(c)1_{P^-(c)>p}`. The prime-only cell (17) is an exact counterexample to any attempt to transfer arbitrary-log cancellation to that selected sequence without an additional main term.

### Green–Tao nilsequence/Gowers technology

**[literature]** Möbius is strongly orthogonal to each fixed-complexity polynomial nilsequence with arbitrary logarithmic saving.

**[open mismatch]** The least-prime sieve cutoff grows with `N` and with the dyadic `p` variable; encoding `1_{P^-(c)>p}` has growing arithmetic complexity. No theorem checked here gives constants uniform enough to turn the selected coefficient into a fixed-complexity nilsequence test. Again, the prime-only band has a genuine main rather than cancellation.

### Pilatte 2026 short Fourier uniformity

**[literature]** Pilatte proves strong Fourier uniformity for Liouville on very short intervals down to `H>=exp((log X)^(2/5+epsilon))`, but the theorem averages the `sup_alpha` norm over interval starting points `x`.

**[refuted application to fixed G132 target]** G132 requires a prescribed dyadic interval tied to one fixed Goldbach `N`, together with the least-prime selector and complementary prime equation. An average over interval centers cannot be promoted to that fixed interval, and it does not restore the missing prime-support correlation.

### Goldbach minor-arc literature

The Vinogradov–Vaughan bound (38), Helfgott-type refinements, and current exceptional-set work give powerful frequency control. For the binary problem, however, prior G07 already records the same logical gap seen in (43): existing technology obtains the needed additive conclusion after averaging over target integers, whereas G132 needs a fixed prescribed `N` and a special selected second factor.

No “almost all centers/targets” theorem is used here as an every-`N` statement.

---

## 11. What theorem would actually improve on this circle endpoint?

A successful circle input must preserve the exact selectors and exploit the **joint phase** of the two factors. One sufficient theorem would be a selected bilinear minor-arc correlation estimate of the form

\[
\boxed{
\int_{\mathfrak m}
F_j(\theta)
G_{\mathcal B}(\theta)
e(-N\theta)d\theta
\ll
\frac{N}{L h(N)},
\qquad h(N)\to\infty,
}
\tag{54}
\]

uniformly for every fixed even `N`, every G126 Vaughan block, and the exact least-prime/rough selector, together with an explicit major term whose sum is compatible with Route064 centering.

This is essentially the Fourier dual of Route070's missing pre-Cauchy signed dispersion theorem. Separate sup norms of Möbius, primes, or Vaughan factors are not enough; the improvement has to use cancellation in the **specific coefficient of frequency `N`**.

---

## 12. Classification

- exact Fourier identity (10): **proved lemma**;
- recombination of the `c,d` peel to the original `mu(r)` coefficient: **proved algebraic identity, inherited/audited from G126**;
- prime-only rough band Lemma 2.1: **proved lemma**;
- concrete exponent box `(rho,kappa,delta)=(1/10,3/20,3/4)`: **proved admissible macroscopic geometry after fixed endpoint shrinkage**;
- exact `G` Parseval norm (20): **proved from unique factorization in disjoint prime windows + PNT**;
- optimistic full-prime `L^2` endpoint (25): **proved norm obstruction; does not claim the integral attains that size**;
- individual Vaughan `L^2` bounds (29)–(32): **proved safe upper bounds from divisor moments**;
- Davenport transferred to exact rough selector: **refuted**;
- major-arc local coefficient (47) and singular-series recombination (48): **proved finite residue calculation, with the archimedean asymptotic literature-dependent on standard PNT-in-AP/Siegel–Walfisz machinery**;
- current separate minor-arc norms imply `o(N/log N)`: **refuted by endpoint budget**;
- modern short/Gowers results give the required fixed-`N` selected correlation: **not found / interface mismatch**;
- theorem (54): **open new input**;
- Goldbach conjecture: **open**.

---

## 13. Primary/reference sources used

1. H. Davenport, *On Some Infinite Series Involving Arithmetical Functions*, Quarterly Journal of Mathematics, os-8 (1937), 8–13, DOI `10.1093/qmath/os-8.1.8`, and Part II, os-8 (1937), 313–320, DOI `10.1093/qmath/os-8.1.313`. Used for the classical uniform linear-phase Möbius bound.
2. Ben Green and Terence Tao, *The Möbius function is strongly orthogonal to nilsequences*, Annals of Mathematics 175 (2012), 541–566. Used only to calibrate what modern fixed-complexity Möbius uniformity does and does not say; their linear example points back to Davenport.
3. Cédric Pilatte, *Improved bounds for the Fourier uniformity conjecture*, arXiv:2604.26564 (2026). Used for the modern short-interval comparison; crucially its theorem averages over interval starting points.
4. Classical Vaughan/Vinogradov exponential-sum bound for `sum Lambda(n)e(alpha n)` as recorded in Vaughan's additive prime number theory framework; the same shape is quoted in the local G07 audit from Bhowmik–Grimmelt, Proposition 4.1.
5. Gautami Bhowmik and Lasse Grimmelt, *The exceptional set of the Goldbach problem*, arXiv:2607.27282v2 (2026). Used only for current minor-arc/exceptional-set calibration, not as a pointwise theorem for every target.
6. Workspace primary structural inputs: `PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`, `PARENT_ROUTE_065_alpha_tradeoff_parity_density.md`, `PARENT_ROUTE_068_eta_one_third_sign_phase.md`, `PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`, `PARENT_ROUTE_070_preCauchy_additive_product_interface.md`, and hostile child `G126`.

## Bottom line

The pre-Cauchy equation

\[
ab+pcd=N
\]

has a perfectly exact circle representation, but the least-prime selector does not automatically make the `c` factor Fourier-uniform. In the first fixed-power rough band above `p`, it does the opposite: it forces `c` to be prime and fixes `mu(c)=-1`.

That explicit block has

\[
\|G\|_2\asymp N^{1/2}L^{-3/2},
\]

so even pairing it with the **fully recombined** prime side gives only `N/L`, exactly the global closure margin. Its major arcs carry a genuine singular-series main that must be centered/recombined, while current minor-arc bounds do not provide an extra unbounded saving for the fixed target.

Therefore G132 gives a **negative current-tool result plus a sharper obstruction**: a successful circle attack must prove a new selector-compatible, fixed-`N`, phase-sensitive cross-correlation estimate. Bare Davenport cancellation, separate Vaughan prime bounds, and almost-all Fourier uniformity do not close the first surviving block.
