# G993 RESULT — hostile Bourgain–Garaev factor-block attachment audit for the M2 top shell

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g993-260901`  
Logical session: `s_a87d65cb94f0083c34623ffd`

## Executive verdict

\[
\boxed{
\textbf{PARTIAL STRUCTURAL PASS / SHARP PARAMETER FAILURE / NO M2 DELETION.}
}
\]

G993 tests the literal Bourgain–Garaev general-modulus multilinear product-phase theorem against the exact high-`Omega` M2 top conductor, including the two source parameters which were left symbolic in G926, the divisor anti-concentration condition, inversion, coefficient chronology, one-count factorization, and the final physical restoration.

The outcome is sharper than the earlier generic phrase “factor entropy is missing.”

1. **The top reciprocal phase is exactly theorem-facing.**  Frozen G794 gives, on the top divisor `d=r`,
   \[
   \mu(r)e_r\!\left(Nh\,\overline{s p_1p_2}\right).
   \]
   With
   \[
   u=s p_1p_2,
   \]
   additive reciprocity gives
   \[
   \boxed{
   e_r(Nh\bar u)
   =e\!\left(\frac{Nh}{ru}\right)e_u(-Nh\bar r).
   }
   \tag{0.1}
   \]
   Thus, if a squarefree conductor is written one-count as
   \[
   r=w x_1\cdots x_k,
   \]
   then modulo `u`
   \[
   \bar r=\bar w\,\bar x_1\cdots\bar x_k,
   \]
   exactly the product phase required by Bourgain's arbitrary-modulus lemma.  The Archimedean factor in (0.1) is smooth on a compact dyadic cell and belongs to the already-certified fixed-polylog tensor/Mellin class.

2. **Inversion does not damage the Bourgain–Garaev quotient hypothesis.**  If all block elements are units modulo `u`, inversion is a bijection modulo every divisor `q_1|u`.  Hence the fiber cardinalities of a block set and its inverse set are identical after relabeling the residue class.

3. **For dense interval blocks, divisor anti-concentration is automatic.**  Suppose a candidate block set `A` is contained in an interval of length `O(R)`,
   \[
   |A|\gg R L^{-C},
   \qquad |A|>u^{\gamma+\eta}
   \]
   for fixed `C,eta>0`.  For every `q_1|u` with `q_1>u^{\varepsilon}`, a single residue class contains at most `O(R/q_1+1)` integers.  Since
   \[
   L^C=o(q_1^{1-\gamma})
   \]
   and `|A|>u^{\gamma+\eta}\ge q_1^\gamma`, one obtains for sufficiently large `N`
   \[
   \boxed{
   \max_\xi|A\cap\pi_{q_1}^{-1}(\xi)|
   <q_1^{-\gamma}|A|.
   }
   \tag{0.2}
   \]
   Therefore anti-concentration is **not** an independent hard wall once a genuinely dense positive-power block has been produced.

4. **The first source-parameter wall is the exact volume condition.**  Bourgain–Garaev quote Bourgain's lemma in the form: for every fixed `gamma>0` there exist
   \[
   \varepsilon(\gamma)>0,
   \quad \tau(\gamma)>0,
   \quad k(\gamma)\in\mathbb Z_{>0},
   \]
   such that `k(gamma)` sets, each larger than `u^gamma` and satisfying (0.2), yield a relative `u^{-tau}` product-phase saving.

   On M2,
   \[
   P=Q^\beta,
   \qquad H=Q^{2\beta-1},
   \qquad u\asymp P^2=Q^{2\beta},
   \qquad \frac47<\beta<\frac7{12}.
   \]
   Put
   \[
   \rho:=\frac{\log Q}{\log u}=\frac1{2\beta}.
   \]
   Thus
   \[
   \frac67<\rho<\frac78.
   \]
   If `k(gamma)` physical blocks each have a fixed exponent margin `>u^{gamma+eta}`, a necessary product-volume condition is
   \[
   \boxed{k(\gamma)(\gamma+\eta)<\rho.}
   \tag{0.3}
   \]
   Uniformly through the hostile M2 strip this requires
   \[
   \boxed{k(\gamma)(\gamma+\eta)<\frac67.}
   \tag{0.4}
   \]
   The printed theorem supplies no quantitative relation between `k(gamma)` and `gamma` from which (0.3), even with `eta=0`, follows.  Therefore **no physical M2 block count is certified by the source statement itself**.

5. **There is a stronger independent restoration wall.**  Grant optimistically that every combinatorial hypothesis has passed and that, for each fixed physical `u=s p_1p_2` and `h`, the conductor factor blocks yield the full relative Bourgain saving `u^{-tau(gamma)}`.  Restoring the physical `h`-family by positivity is exactly cancelled by the Route125 prefactor `H^{-1}`.  Restoring both physical prime variables without the G868 Parseval step contributes their actual density `P^2/L^2`, while the Route125 macroscopic coefficient restores one factor `L`.  Hence the optimistic fully physical bound is only
   \[
   \boxed{
   \mathcal B_{BG}^{\rm pointwise}
   \ll
   \frac{Q P^2}{L}\,u^{-\tau}\,L^{C_{\rm rest}}
   =
   \frac{Q^2}{L}\,H\,u^{-\tau}\,L^{C_{\rm rest}}.
   }
   \tag{0.5}
   \]
   Since
   \[
   H=Q^{2\beta-1}=u^{1-\rho},
   \]
   any fixed power margin sufficient to beat all fixed polylog restoration must satisfy
   \[
   \boxed{
   \tau(\gamma)>1-\rho
   =1-\frac1{2\beta}.
   }
   \tag{0.6}
   \]
   Even at the favorable lower M2 endpoint this requires
   \[
   \tau>\frac18,
   \]
   and uniform deletion up to `beta=7/12` requires
   \[
   \boxed{\tau>\frac17.}
   \tag{0.7}
   \]
   Bourgain's quoted theorem asserts only `tau(gamma)>0`.  It does not supply `tau>1/8`, let alone `tau>1/7`.

   Consequently, **even after granting the factor-block construction, quotient anti-concentration, one-count and coefficient compatibility for free, the printed Bourgain–Garaev exponent does not certify any nonempty M2 beta-range after physical restoration.**

   For a hypothetical explicit exponent `tau`, the exact pointwise-deletion range would be
   \[
   \boxed{
   \frac47<\beta<
   \min\!\left(\frac7{12},\frac1{2(1-\tau)}\right),
   }
   \tag{0.8}
   \]
   which is nonempty if and only if `tau>1/8`; the whole strip is covered if `tau>1/7`.

6. **The same primary source gives an explicit arbitrary-weight bilinear fallback, and it is provably too weak after restoration.**  Bourgain–Garaev Theorem 3 controls
   \[
   \sum_{x_1\le N_1}\sum_{x_2\le N_2}
   \alpha_1(x_1)\alpha_2(x_2)
   e_u(a\bar x_1\bar x_2)
   \]
   for arbitrary 1-bounded coefficients and arbitrary modulus `u`.  On two balanced factor blocks
   \[
   N_1,N_2\asymp u^{\theta},
   \qquad \theta=\rho/2,
   \]
   choosing their moment parameters `k_1=k_2=2` gives a fixed power
   \[
   \boxed{
   u^{-\delta_B+o(1)},
   \qquad
   \delta_B=\frac{1-\rho}{8}.
   }
   \tag{0.9}
   \]
   Thus the M2 endpoint values are
   \[
   \delta_B=\frac1{64}\quad(\beta=4/7),
   \qquad
   \delta_B=\frac1{56}\quad(\beta=7/12).
   \]
   But physical pointwise restoration needs `delta>1-rho`; (0.9) supplies exactly only one eighth of that exponent.  Hence this explicit general-modulus arbitrary-weight theorem **cannot** pay the physical `H` deficit anywhere in M2.

7. **One-count and coefficient hypotheses do not pass automatically from `Omega(r)` either.**  The source lemma is an unweighted Cartesian-set theorem.  A deterministic factorization of each physical conductor into blocks is not yet a Cartesian product of independent sets; ordering, pairwise coprimality and the product shell couple the blocks.  Conversely, freely assigning each of `omega(r)` prime factors to `k` labeled blocks produces `k^{\omega(r)}` representations unless an exact normalized partition or prime-species decomposition is proved.  Such a theorem is absent from the frozen ancestry.

   The equivalent Bourgain form
   \[
   \sum_{x_1,\ldots,x_{k-1}}
   \left|\sum_{x_k}e_u(\xi x_1\cdots x_k)\right|
   \ll u^{-\tau}\prod_i|A_i|
   \tag{0.10}
   \]
   does permit arbitrary bounded coefficients on the first `k-1` outer blocks after triangle inequality.  Therefore the coefficient problem can be localized sharply: **one final block must still have a source-compatible unweighted/constant-sign or separately partial-summable coefficient.**  A single-prime block has constant Möbius sign and is a legal model; an arbitrary squarefree composite block does not become legal merely because `omega(r)` is large.

8. **High factor count is strictly weaker than factor entropy.**  For any fixed number of required macroscopic blocks, one may have a squarefree conductor with one macroscopic prime carrying nearly all of `log r` and arbitrarily many small prime factors in a subpower cofactor.  Thus `omega(r)\to\infty` alone does not imply (0.3), nor does it produce a theorem-legal final block for (0.10).  A separate smooth-number/largest-factor theorem is genuinely required to delete such low-entropy shapes; no unfinished Wave37 sibling is promoted in G993.

These points give the requested exact hypothesis audit.  The direct Bourgain–Garaev factor-block route is **not** currently a black-box deletion of the high-`Omega` M2 shell.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence discipline

The task is not STRICT BLIND, but unfinished Wave37 siblings were not used positively.

At the G993 dependency gate the following project results were read-only and matched their `RESULT.sha256` sidecars:

```text
G794  b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45
G867  352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0
G868  215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a
G872  b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876
G926  38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f
G986  6aa667726e660e526e0b575c84d3d49a1611d2c7133cfe0c3bf900d20c3bc7d1
```

G985 existed but was writable and had no sidecar at this gate, so **no positive conclusion in G993 depends on G985**.

Wave37 siblings G987, G988, G990, G991 and G992 had no `RESULT.md` when checked.  G989 had a writable result with no sidecar.  They were therefore excluded from positive evidence.

Task/protocol hashes:

```text
aaa22e70a62efecf946b6b8f586fd90949a971acd12685d9b322e77010382a7f  tasks/G993.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

The target `N` is fixed and adversarial throughout.

---

## 2. Exact top-shell product phase

Frozen G794 proves for odd squarefree `r` and `(u,r)=1`

\[
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}\tau_r(\chi)\chi(u)
=
\mu(r)\sum_{d\mid r}\frac1{\phi(r/d)}
 e_d\!\left(\overline{r/d}\,\bar u\right).
\tag{2.1}
\]

On the top divisor `d=r`, the divisor weight is one and the phase is

\[
\mu(r)e_r(\bar u).
\]

In the literal physical packet the character argument is

\[
u=s p_1p_2\overline{Nh}\pmod r,
\]
so its inverse is

\[
\bar\nu\equiv Nh\,\overline{s p_1p_2}\pmod r.
\]
Thus the top term is precisely

\[
\boxed{
\mu(r)e_r\!\left(Nh\,\overline{s p_1p_2}\right).
}
\tag{2.2}
\]

Set

\[
u_0:=s p_1p_2.
\]
For `(r,u_0)=1`, exact additive reciprocity gives

\[
\frac{\overline{u_0}}r+
\frac{\bar r}{u_0}
\equiv\frac1{ru_0}\pmod1,
\]
which proves (0.1).

If `g=(Nh,u_0)>1`, the additive phase modulo `u_0` reduces exactly to modulus `u_0/g`; this is a gcd-state refinement, not permission to assume `(Nh,u_0)=1`.  The clean generic unit state has modulus `u_0\asymp P^2`; target-prime or lift gcd states must be restored separately.  G993 does not use a false global coprimality assumption.

Now suppose a legal factor packet has

\[
r=w x_1\cdots x_j,
\qquad (x_i,x_{i'})=(x_i,w)=1,
\]
with all factors units modulo the reduced modulus.  Then

\[
\bar r=\bar w\prod_i\bar x_i.
\tag{2.3}
\]
The difficult non-Archimedean phase is therefore a literal multilinear product phase in the inverse block variables.

**Classification:** frozen G794 + exact algebra.

---

## 3. Primary Bourgain–Garaev theorem and current-source check

G993 directly read the current arXiv PDF of

> J. Bourgain and M. Z. Garaev, *Kloosterman sums in residue rings*, Acta Arith. 164 (2014), 43–64, DOI 10.4064/aa164-1-4, arXiv:1309.1124.

Preserved source hashes:

```text
3746adb39e0a64bdbab19f49596e9623ba943ca505211b95224ed0ca04d8d785  bourgain_garaev_1309.1124.pdf
f6b8e7ae4b6253b77f2c00a46d6f4f21cdba5f31ae4c27d93cd96beec3500270  bourgain_garaev_1309.1124.txt
```

The current IMPAN publisher record was also checked on 2026-09-01; it lists the ordinary published article and free full text.  No correction, withdrawal or retraction notice was found on that record.

The paper states Bourgain's arbitrary-modulus lemma as follows.  For every `gamma>0`, there exist

\[
\varepsilon(\gamma)>0,
\qquad \tau(\gamma)>0,
\qquad k(\gamma)\in\mathbb Z_{>0},
\]

such that if `A_1,...,A_k subset Z_q` satisfy

\[
|A_i|>q^\gamma
\]
and, for every divisor `q_1|q` with `q_1>q^\varepsilon`,

\[
\max_{\xi\in\mathbb Z_{q_1}}
|A_i\cap\pi_{q_1}^{-1}(\xi)|
<q_1^{-\gamma}|A_i|,
\tag{3.1}
\]
then

\[
\max_{\xi\in\mathbb Z_q^*}
\left|
\sum_{x_1\in A_1}\cdots\sum_{x_k\in A_k}
 e_q(\xi x_1\cdots x_k)
\right|
\ll q^{-\tau}\prod_i|A_i|.
\tag{3.2}
\]

The paper credits the underlying lemma to Bourgain's *The sum-product theorem in Z_q with q arbitrary*, J. Analyse Math. 106 (2008), 1–93.

The G993 search did not locate a later general-modulus arbitrary-set theorem that replaces (3.2) with an explicit `gamma -> (k,tau)` relation suitable for the physical M2 factor-block volume.  Recent 2025–26 Kloosterman advances improve fixed-modulus bilinear forms but do not change this particular arbitrary-set product theorem interface.

No stronger unstated exponent is imported.

---

## 4. Volume hypothesis

On the hard top shell,

\[
u_0\asymp P^2=Q^{2\beta},
\qquad r\asymp Q/s=Q^{1+o(1)}.
\]
Hence

\[
r=u_0^{\rho+o(1)},
\qquad \rho=\frac1{2\beta}.
\tag{4.1}
\]

If a direct physical factor-block implementation uses `k=k(gamma)` disjoint blocks and each set is dense on a scale at least

\[
R_i\ge u_0^{\gamma+\eta},
\]
then the product of the block scales is at least

\[
u_0^{k(\gamma)(\gamma+\eta)}.
\]
Since their product divides `r`, (0.3) is necessary.

At the M2 upper edge `beta=7/12`,

\[
\rho=6/7,
\]
so the uniform condition is (0.4).  At the lower edge `beta=4/7`, `rho=7/8`.

The theorem statement only says that `k(gamma)` is finite.  Finiteness for every `gamma` does not logically imply

\[
\gamma k(\gamma)<6/7.
\]
For example, a hypothetical theorem with `k(gamma)` growing faster than `1/gamma` would satisfy the printed qualitative existence statement while violating the physical volume condition for all sufficiently small `gamma`.

Thus no M2 volume match can be asserted from the published statement alone.

**Classification:** exact necessary condition + source-interface failure, not an impossibility theorem for Bourgain's method.

---

## 5. Anti-concentration passes once dense blocks exist

Let `A` lie in an interval containing at most `C_0R` integers, and suppose

\[
|A|\ge c_0 R L^{-C},
\qquad |A|>u^{\gamma+\eta}.
\tag{5.1}
\]
For a divisor `q_1|u`, one residue class meets the ambient interval at most

\[
C_0(R/q_1+1)
\tag{5.2}
\]
points.

Because `q_1>u^\varepsilon`,

\[
L^C q_1^{\gamma-1}\to0.
\tag{5.3}
\]
Thus the `R/q_1` part of (5.2) is `o(q_1^{-gamma}|A|)`.  Also

\[
|A|>u^{\gamma+\eta}>q_1^\gamma
\]
for `q_1<=u`, so the `+1` term is also smaller than `q_1^{-gamma}|A|`.

This proves (0.2).

If `A` consists only of units modulo `u`, inversion induces a bijection on units modulo every divisor `q_1|u`; therefore the same fiber estimate holds for

\[
A^{-1}:=\{\bar a\pmod u:a\in A\}.
\]

So the reciprocal coordinate itself causes no loss in the quotient hypothesis.

**Classification:** new elementary proved lemma.

---

## 6. Coefficient chronology

The exact top sign is `mu(r)`.  If

\[
r=w x_1\cdots x_k
\]
is a squarefree pairwise-coprime factorization, then

\[
\mu(r)=\mu(w)\prod_i\mu(x_i).
\tag{6.1}
\]

However (3.2) is a set theorem, not an arbitrary-weight multilinear theorem.  Therefore one cannot silently insert arbitrary factors `mu(x_i)` or block-dependent localizer coefficients into every `A_i` sum.

The equivalent form printed immediately after the lemma is

\[
\sum_{x_1\in A_1}\cdots\sum_{x_{k-1}\in A_{k-1}}
\left|
\sum_{x_k\in A_k}e_u(\xi x_1\cdots x_k)
\right|
\ll u^{-\tau}\prod_i|A_i|.
\tag{6.2}
\]

Hence arbitrary bounded coefficients on the **outer** `k-1` variables can be discarded after the absolute value at no additional loss.  This is useful: the physical coefficient obstruction need not be imposed symmetrically on every factor block.

But the final inner block still needs a literal source-compatible set sum.  Legal examples include:

- a single-prime block, on which the Möbius sign is constant;
- a fixed-parity block with a separately proved density/anti-concentration theorem;
- a smooth one-variable block for which partial summation is justified uniformly over all necessary truncations.

An arbitrary squarefree factor block with variable `omega(x_k)` and an arbitrary inherited coefficient is not automatically covered.

This localizes, but does not remove, the coefficient issue.

The Archimedean factor in (0.1) and the legal Route125 tensor dependence can be separated by the already-frozen fixed-polylog Mellin/tensor machinery.  Such fixed logarithmic costs would be harmless **if** a genuine fixed power survived the complete physical restoration.

**Classification:** exact source reading + frozen tensor interface.

---

## 7. One-count / Cartesian hypothesis

The physical conductor is summed once.  A theorem on independent Cartesian sets cannot be obtained merely by writing “split the prime factors into `k` blocks.”

For one squarefree integer with `omega(r)=m`, assigning its primes freely to `k` labeled blocks creates `k^m` tuples.  This is unbounded on the high-`Omega` family.  Restoring all such tuples by positivity would therefore violate the required one-count chronology.

A deterministic rule, such as grouping ordered prime factors greedily, restores one-count but creates cross-block ordering and product constraints.  The resulting block ranges are not independent Cartesian sets, so (3.2) is again not a black-box theorem.

There are conceivable exact repairs — for example a fixed partition of the prime species, or a normalized random-color partition followed by a theorem controlling bad color-entropy states — but none is present in the frozen ancestry, and proving it is a separate factor-entropy theorem rather than a formal application of Bourgain–Garaev.

This is why the source paper's own proof of its short reciprocal theorem does **not** simply identify the `A_i` with multiplicative factors of one integer.  It constructs amplified additive sets of reciprocal primes and proves their cardinality/energy and quotient distribution before invoking Bourgain's lemma.  Importing that amplification into the physical M2 packet would require a new sign/one-count/Cauchy chronology audit.

**Classification:** exact combinatorial obstruction / successor architecture.

---

## 8. Physical restoration creates a stronger exponent threshold

Assume every issue in Sections 4–7 has been solved optimistically and that for each fixed `(s,h,p_1,p_2)` the physical conductor sum receives the full relative factor

\[
u_0^{-\tau}.
\]

The conductor interval has length `Q`.  The two physical prime boxes contain

\[
\ll (P/L)^2
\]
weighted prime states at the clean density level.  The `h` count `H` is cancelled by the explicit physical `H^{-1}` prefactor.  Restoring the Route125 macroscopic coefficient contributes `L`, and all remaining legal cells cost at most a fixed `L^{C_rest}`.

Thus

\[
\mathcal B_{BG}^{\rm pointwise}
\ll
H^{-1}\cdot H\cdot \frac{P^2}{L^2}\cdot Q\cdot u_0^{-\tau}\cdot L\cdot L^{C_{rest}},
\]
which is (0.5).

Using

\[
P^2=QH,
\]
this is

\[
\frac{Q^2}{L}H u_0^{-\tau}L^{C_{rest}}.
\tag{8.1}
\]

The maintained critical deletion scale is at most the `Q^2/L` boundary; a fixed positive power in (8.1) is sufficient only when

\[
H u_0^{-\tau}=u_0^{1-\rho-\tau}
\]
has a negative fixed exponent.  This proves (0.6).

The source does not quantify `tau(gamma)` at the level needed by (0.6).  Hence there is no legal inference

\[
\tau(\gamma)>1/8.
\]

This is stronger than the volume objection: **even a perfect physical factor-block theorem with the printed qualitative Bourgain exponent does not yet survive the actual semiprime-modulus restoration.**

A successful application could avoid (8.1) only by proving a theorem which is joint in the varying semiprime modulus/prime pair, or by coupling the Bourgain cancellation to the G868 prime/`h` energy before the positive level norm erases `mu(r)`.  That is a genuinely new matrix/cross-level theorem.

---

## 9. Explicit bilinear fallback: source-legal but quantitatively insufficient

Bourgain–Garaev Theorem 3 is useful as a numerical control experiment because it accepts arbitrary 1-bounded coefficients and an arbitrary integer modulus.

For intervals `I_i=[1,N_i]`, it bounds

\[
S=
\sum_{x_1\in I_1}\sum_{x_2\in I_2}
\alpha_1(x_1)\alpha_2(x_2)
 e_u(a\bar x_1\bar x_2)
\]
by `N_1N_2` times explicit moment factors.

Take a balanced two-block model

\[
N_1\asymp N_2\asymp u^\theta,
\qquad \theta=\rho/2,
\]
and choose the theorem's integer moments `k_1=k_2=2`.  Since throughout M2

\[
\frac37\le\theta\le\frac7{16}<\frac12,
\]
the dominant bracket in the theorem is `u^{theta-1/2}`.  The two brackets together, each raised to `1/8`, yield

\[
|S|\ll N_1N_2 u^{-(1-2\theta)/8+o(1)}.
\]
Since `2theta=rho`, this proves (0.9).

At the M2 edges:

\[
\begin{array}{c|c|c}
\beta&\rho&\delta_B\\ \hline
4/7&7/8&1/64\\
7/12&6/7&1/56
\end{array}
\]

But the restoration threshold is

\[
1-\rho\in[1/8,1/7].
\]
Therefore

\[
\delta_B=\frac18(1-\rho)<1-\rho
\]
identically.  The explicit arbitrary-weight two-block theorem leaves a fixed power of the physical `H` deficit and cannot delete the M2 top shell after pointwise prime-modulus restoration.

This is a rigorous quantitative no-go for the simplest two-balanced-block black-box route; it is not a no-go for stronger joint reciprocal theorems.

---

## 10. Sharp successor theorem

The strongest safe successor is now more specific than “prove factor entropy.”  One of the following is required.

### A. Quantified joint Bourgain-type theorem

Prove, for a one-count physical factor-block partition and the varying semiprime moduli `u=s p_1p_2`, a theorem which either

1. gives explicit source parameters satisfying simultaneously
   \[
   k(\gamma)(\gamma+\eta)<\frac1{2\beta}
   \]
   and a **jointly restored** exponent exceeding
   \[
   1-\frac1{2\beta},
   \]
   or
2. averages over `p_1,p_2` inside the theorem so that the `H` factor in (8.1) is never recreated.

It must retain the physical `mu(r)` until the saving is produced and accept the exact unit/target/lift/localizer masks.

### B. Two-stage factor-entropy + cross-level energy theorem

Prove a one-count decomposition of the high-`Omega` conductors into:

- a low-entropy exception already `o(Q^2/L)` after exact physical restoration; and
- a good Cartesian block family for which the block cancellation can be inserted **before** G868's positive conductor norm, allowing the prime/`h` energy to recover the `H` factor without erasing the cross-level saving.

### C. Balanced arbitrary-weight reciprocal matrix theorem

The explicit Bourgain–Garaev bilinear theorem shows that balanced block geometry itself is not hopeless; its pointwise exponent is simply eight times too small in the restoration ledger.  A matrix/vector-valued strengthening gaining at the critical prime-sample normalization, rather than a pointwise modulus estimate, would directly attack the quantitative deficit.

No theorem with these properties is proved in G993.

---

## 11. Diagnostics

`outputs/G993/CHECKER.py` verifies only exact algebra/exponent bookkeeping:

```text
beta=4/7 rho=7/8
beta=7/12 rho=6/7
uniform_BG_volume_requires=(gamma+eta)*k<6/7 PASS
inverse_map_preserves_divisor_fibers=PASS
additive_reciprocity=PASS 2151
dense_interval_anti_concentration_exponent_test=PASS
balanced_bilinear_rho=7/8 theta=7/16 saving_exponent=1/64
balanced_bilinear_rho=6/7 theta=3/7 saving_exponent=1/56
checks=PASS (diagnostic only)
```

No finite check is used as an analytic proof.

---

## 12. Claim ledger

| Claim | G993 status |
|---|---|
| top `d=r` phase contracts to `mu(r)e_r(Nh overline{s p1 p2})` | **frozen G794 + exact specialization** |
| additive reciprocity produces product of inverse conductor blocks modulo `u=s p1p2` | **proved algebra** |
| inversion preserves BG divisor-fiber counts | **proved lemma** |
| dense interval positive-power blocks satisfy BG anti-concentration | **proved lemma** |
| anti-concentration is the principal obstruction once such blocks exist | **NO** |
| direct block volume requires `k(gamma)(gamma+eta)<1/(2beta)` | **proved necessary condition** |
| uniform M2 direct-block condition is `<6/7` | **proved** |
| published BG lemma quantifies `gamma*k(gamma)` enough | **NO** |
| BG equivalent form tolerates arbitrary bounded outer-block coefficients | **YES** |
| arbitrary physical coefficient on the final inner block is automatically legal | **NO** |
| high `Omega(r)` alone gives a one-count Cartesian block family | **NO** |
| optimistic pointwise BG restoration needs `tau>1-1/(2beta)` | **proved ledger** |
| any M2 beta-range follows from printed `tau(gamma)>0` | **NO** |
| existence of a pointwise-deleted M2 range requires at least `tau>1/8` | **proved** |
| uniform full-strip pointwise deletion requires `tau>1/7` | **proved** |
| BG Theorem 3 arbitrary-weight balanced two-block saving | **positive primary-source theorem** |
| balanced two-block exponent is `(1-rho)/8` | **proved specialization** |
| that explicit exponent pays the physical `H` restoration | **NO; eightfold exponent deficit** |
| unrestricted high-`Omega` top shell deleted | **NO** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — OPEN** |

---

## Parent-facing bottom line

G993 converts the Bourgain–Garaev idea into a complete hypothesis and restoration ledger.

The good news is that the exact top conductor really does become a product of inverse factor blocks modulo the physical composite modulus, inversion preserves every divisor-fiber condition, and dense positive-power interval blocks automatically satisfy Bourgain's quotient anti-concentration.  Thus quotient anti-concentration is not the main hidden wall.

The direct factor-block route nevertheless fails at two source-quantitative levels.  First, direct `k(gamma)` blocks require

\[
k(\gamma)(\gamma+\eta)<1/(2\beta),
\]
so hostile-uniform M2 needs `<6/7`; the printed theorem does not quantify `k(gamma)` against `gamma`.  Second, and more decisively, even granting every block hypothesis, a pointwise `u^{-tau}` theorem restored over the physical prime pair gives

\[
\frac{Q^2}{L}H u^{-\tau}L^{O(1)}.
\]
Therefore a nonempty M2 deletion interval requires `tau>1/8`, and the full strip requires `tau>1/7`; Bourgain's lemma only states `tau(gamma)>0`.

The same paper's explicit arbitrary-weight balanced bilinear theorem confirms the restoration issue numerically: it gives only

\[
u^{-(1-\rho)/8+o(1)},
\]
exactly one eighth of the exponent needed to pay `H=u^{1-\rho}`.

So the sharp successor is not merely “find many factors.”  It is a **one-count factor-entropy decomposition plus a joint varying-semiprime-modulus reciprocal theorem that couples the block cancellation to the physical prime/`h` energy before positivity**.  No current audited theorem supplies that package.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
