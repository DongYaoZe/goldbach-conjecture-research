# G981 RESULT — unified A0/post-4/7 pretrace attack reaches an exact neutral Kloosterman operator, but no saving

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g981-260901`
Logical session: `s_26cd3ddadd387e00192904de`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT PRETRACE NORMAL FORM + EXACT }H^{-1/2}\textbf{ RECOVERY, BUT ONLY TO THE NEUTRAL }N\textbf{ LINE.}}
\]

G981 attacks the unified theorem requested by G924 before the two destructive operations which create the present separate obstructions:

- before the giant-prime Irving Type-I wall, and
- before the Stage-A/Stage-B split which creates the constant Stage-A scalar `A0`.

The main new positive fact is that the exact post-reciprocity hard-prime packet admits a hard-`Lambda` Vaughan factorization followed by **one-factor completion** and a ratio-residue grouping.  On every Type-II cell this recovers exactly the half-material factor that G924 identified as numerically critical:

\[
\boxed{H^{-1/2}.}
\]

More precisely, it improves G980's direct full-prime completion scale from `q H^{1/2}` per physical modulus to

\[
\boxed{q^{1+o(1)}}
\]

per physical modulus.  This is a genuine structural gain, not a heuristic.

However the gain is spent completely in repairing the long hard-prime Fourier vector.  After exact completion the two Kloosterman coefficient vectors occupy the **full residue system modulo `q`**, not additive intervals of length `sqrt(q)`.  Therefore the headline Blomer--Pascadi saving `q^{-1/32}` does **not** apply.  The correct source-level full-vector operator estimate is the neutral bound

\[
\boxed{
|\mathcal K_q(\Gamma,\widehat B)|
\ll q^{1+o(1)}\|\Gamma\|_2\|\widehat B\|_2.
}
\tag{0.1}
\]

Restoring the physical `1/(Hq)` completion normalization gives

\[
\boxed{|T_q^{II}|\ll q^{1+o(1)},}
\tag{0.2}
\]

and positive restoration over `q\asymp Q_0=N^{1/2}` gives only

\[
\boxed{N^{1+o(1)}.}
\tag{0.3}
\]

That is not enough for the required `o(N/log N)` deletion.

The Type-I side itself becomes harmless if the hard-prime Vaughan cutoff is chosen at the material scale

\[
U_0\asymp H=N^{\beta-1/2}.
\]

Irving's source Type-I lemma then gives the dangerous power

\[
\boxed{N^{\beta+1/4+o(1)}},
\tag{0.4}
\]

which is at most `N^{5/6+o(1)}` as `beta<7/12`.

Thus, on this reoriented terminal packet, G981 removes the old Irving **Type-I power** obstruction throughout the strict U1 strip, but lands exactly on a new **neutral pretrace operator**.  No currently audited theorem supplies the additional fixed negative logarithm or fixed power on the actual coefficient pair.

Consequently:

\[
\boxed{
\text{post-}4/7\text{ power wall is algebraically bypassed, but the packet is not deleted};
}
\]

\[
\boxed{
A0\text{ is conditionally bypassed by any saving on this unsplit operator, but G981 does not prove }A0\text{ small};
}
\]

\[
\boxed{\textbf{U1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Status gate and controlling inputs

The positive project inputs used by G981 are frozen/hash-valid:

- G857/G858: the one-copy equality packet has no nonexceptional discrete hard-`n` selector outside the reciprocal kernel; all remaining hard-`n` dependence is scalar/smooth and admits exact Abel/Stieltjes separation;
- G912: the unrestricted squarefree `Omega(r)=7` canonical residual partition commutes with that equality-specific separation and costs only `N^{o(1)}L^{O(1)}` on fixed-power estimates;
- G917: literal theorem-facing A0 formula;
- G919: standard major-arc collapse reconstructs A0 rather than cancelling it;
- G923: exact additive reciprocity
  \[
  e_n(-Nh\bar q)e(Nh/(nq))=e_q(Nh\bar n)
  \]
  and exact one-count reorientation `q=rp`;
- G924: A0 and the post-`4/7` wall are two later shadows of one earlier physical covariance;
- G980: frozen independent completion audit showing that completing the **entire** hard-prime vector gives a Fourier norm `P`, causing a global `NH^{1/2}` neutral-loss problem.

G974 is frozen and used only as comparison evidence for the fact that direct Stage-A spectralization is too late.  G975/G976/G977/G979 were not frozen/hash-valid at the G981 comparison gate and are not used positively.  G978 had no returned result at that gate.

No target average is introduced.

---

## 2. Exact pretrace packet and reciprocity

Fix one sufficiently large adversarial even target `N`.  On one strict U1 equality cell put

\[
Q:=Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=P/Q=N^{\beta-1/2},
\tag{2.1}
\]

with

\[
\frac9{16}<\beta<\frac7{12}.
\tag{2.2}
\]

On the prime-residual terminal packet,

\[
q=rp\asymp Q,
\]

where `r` is the physical residual and `p` is the unique giant prime.  G923 proves that `p>r` by a fixed power throughout the strip, so the map `(r,p)->q` preserves the physical one-count.

After the already-certified one-copy coefficient separation, the live packet has the form

\[
\frac1H\sum_h c_h
\sum_{q\in\mathcal Q_{\rm phys}} b_{q,h}
\sum_{n\asymp P}\Lambda(n)
 e_q(Nh\bar n),
\tag{2.3}
\]

up to fixed-dimensional smooth/Stieltjes superposition and already-controlled exceptional layers.  Formula (2.3) is obtained from the original reciprocal orientation by the exact G923 identity

\[
 e_n(-Nh\bar q)e\!\left(\frac{Nh}{nq}\right)
=e_q(Nh\bar n).
\tag{2.4}
\]

The coefficient notation in (2.3) is schematic only.  The exact discipline is:

- the actual Poisson coefficient is retained;
- physical one-count/gcd/local data may depend jointly on `(q,h)`;
- there is no arbitrary discrete dependence on the running hard variable `n` outside the reciprocal kernel;
- the residual Möbius/root-number chronology is not reused after positivity.

The last point is essential for the Vaughan factorization below.

---

## 3. Hard-`Lambda` Vaughan at the material cutoff

Apply Vaughan's identity to the hard variable `n` with

\[
\boxed{U_0\asymp H.}
\tag{3.1}
\]

Irving's primary source explicitly permits `U=V<=P^{1/3}`.  Here

\[
H\le P^{1/3}
\]

throughout the present strip because `beta<3/4`.

The source decomposition reduces to:

- Type I with short factor `L<=U_0`;
- Type II with both factors at least `U_0`, product `UV\asymp P`, and after swapping the two factors if necessary
  \[
  U\le V,\qquad U\le P^{1/2},\qquad V\le P/U_0=Q.
  \tag{3.2}
  \]

Irving also states directly that the Type-II product condition may be removed by Fourier analysis.  Combined with G857/G858's exact hard-variable inventory, each fixed smooth/Stieltjes/Fourier atom can therefore be written with all nonsmooth physical data independent of the factorized product `uv`, while one-variable factors are absorbed into the two Vaughan coefficient sequences.

The Vaughan coefficients have only fixed-depth divisor/logarithmic growth, hence `N^{o(1)}` pointwise and `N^{o(1)}` in the `L^2` ledgers below.

### Type I

Irving's primary Type-I lemma gives

\[
\sum_{q\sim Q}|W_{a,q}|
\ll (LM+Q^{3/2}L)(aQ)^\epsilon.
\tag{3.3}
\]

Since `LM\asymp P` and `L<=U_0\asymp H`, the dangerous term is

\[
Q^{3/2}H
=N^{3/4}N^{\beta-1/2}
=N^{\beta+1/4}.
\tag{3.4}
\]

Thus

\[
\boxed{E_I(\beta)=\beta+\frac14<\frac56<1}
\tag{3.5}
\]

uniformly on compact subsets of `beta<7/12`.  The normalized `h` restoration is absolutely summable by the actual Poisson decay, as in G857/G858.

So the old post-`4/7` Type-I power wall disappears in this reoriented terminal-packet ledger once the **hard prime**, rather than the giant prime, is Vaughan-decomposed at the material scale.  This statement does not by itself delete the packet, because the Type-II pretrace operator below is only neutral.

---

## 4. Exact Type-II one-factor completion

Fix one Type-II cell with

\[
U\le V,\qquad UV\asymp P,
\qquad H\lesssim U\le P^{1/2},
\qquad V\le Q.
\tag{4.1}
\]

After the legal coefficient separation described above, one atom has the exact schematic form

\[
T_q(U,V)
=\frac1H
\sum_h\sum_{u\asymp U}\sum_{v\asymp V}
A_{q}(h,u)B_q(v)
 e_q(Nh\overline{uv}),
\tag{4.2}
\]

with `(uv,q)=1` inserted exactly.  This coprimality factor separates as `(u,q)=(v,q)=1`.

Define the unnormalized finite Fourier transform

\[
\widehat B_q(k)
:=\sum_{v\asymp V\atop(v,q)=1}
B_q(v)e_q(-kv).
\tag{4.3}
\]

Fourier inversion on `Z/qZ` gives the exact completion identity

\[
\boxed{
T_q(U,V)
=\frac1{Hq}
\sum_{h,u}\sum_{k\bmod q}
A_q(h,u)\widehat B_q(k)
S(k,Nh\bar u;q).
}
\tag{4.4}
\]

Using the exact symmetry

\[
S(a,b;q)=S(b,a;q),
\tag{4.5}
\]

define the physical ratio-residue coefficient

\[
\boxed{
\Gamma_q(z)
:=\sum_{h,u:\ Nh\bar u\equiv z\ (q)}A_q(h,u).
}
\tag{4.6}
\]

Then

\[
\boxed{
T_q(U,V)
=\frac1{Hq}
\sum_{z,k\bmod q}
\Gamma_q(z)\widehat B_q(k)S(z,k;q).
}
\tag{4.7}
\]

This is the central G981 pretrace normal form.

**Classification:** exact finite Fourier/Kloosterman algebra.

---

## 5. The ratio-residue `L^2` norm really gains `H^{-1/2}`

### 5.1 Fourier-vector norm

Because `V<=Q\asymp q`, each residue class modulo `q` contains only `O(1)` integers from one fixed Type-II `v` interval.  Parseval gives

\[
\boxed{
\|\widehat B_q\|_2^2
\ll qV\,N^{o(1)}.
}
\tag{5.1}
\]

This is the key improvement over G980's direct completion of the unsplit hard interval `P>q`, where the safe norm is `P` rather than `sqrt(qP)`.

### 5.2 Target-gcd split

Put

\[
d_q=(N,q).
\]

Choose the fixed threshold

\[
D=N^{1/8}.
\tag{5.2}
\]

If `d_q>D`, then the number of such `q\asymp Q` is bounded crudely by

\[
\sum_{d\mid N,\ d>D}\left(\frac Qd+1\right)
\ll (Q/D+1)N^{o(1)}.
\tag{5.3}
\]

The original normalized packet is trivially `P N^{o(1)}` per `q`, so these bad target-gcd moduli contribute

\[
\boxed{
\ll P Q D^{-1}N^{o(1)}
=N^{\beta+3/8+o(1)}
\le N^{23/24+o(1)}
}
\tag{5.4}
\]

at the hostile top `beta=7/12`.  They are fixed-power harmless.

Hence only

\[
(N,q)\le N^{1/8}
\tag{5.5}
\]

needs the pretrace estimate.

### 5.3 Congruence rigidity

Expanding `||Gamma_q||_2^2`, a collision satisfies

\[
Nh_1\bar u_1\equiv Nh_2\bar u_2\pmod q,
\]
so

\[
\frac q{(N,q)}\mid h_1u_2-h_2u_1.
\tag{5.6}
\]

Truncate the actual material family at

\[
|h|\le H(\log N)^B.
\tag{5.7}
\]

The omitted tail is arbitrarily fixed-log small from the concrete `C^{12}` Poisson decay already used in G857/G858.

On a compact

\[
K\Subset(9/16,7/12)
\]

there exists `kappa_K>0` such that

\[
HU(\log N)^B
\le H P^{1/2}(\log N)^B
=N^{3\beta/2-1/2}(\log N)^B
\le N^{3/8-\kappa_K},
\tag{5.8}
\]

while from (5.5)

\[
\frac q{(N,q)}\gg N^{3/8}.
\tag{5.9}
\]

Therefore (5.6) lifts to the integer equality

\[
\boxed{h_1u_2=h_2u_1.}
\tag{5.10}
\]

### 5.4 Multiplicative energy lemma

For positive ranges `h<=H_1`, `u<=U_1`, the number of solutions to

\[
h_1u_2=h_2u_1
\]

is

\[
\ll H_1U_1\log(2\min(H_1,U_1)).
\tag{5.11}
\]

Indeed write the common reduced ratio as `a/b` with `(a,b)=1`.  Its multiplicity is

\[
K_{a,b}=\left\lfloor\min(H_1/a,U_1/b)\right\rfloor.
\]

Then

\[
\sum_{(a,b)=1}K_{a,b}^2
\le
\sum_{t\ge1}(2t-1)
\#\{a\le H_1/t,\ b\le U_1/t\}
\ll H_1U_1\sum_{t\le\min(H_1,U_1)}\frac1t.
\]

Signs of `h` and dyadic endpoints cost only constants.  The physical coefficient has at most `N^{o(1)}` size on a fixed atom.  Hence

\[
\boxed{
\|\Gamma_q\|_2^2
\ll HU\,N^{o(1)},
\qquad
\|\Gamma_q\|_2
\ll (HU)^{1/2}N^{o(1)}.
}
\tag{5.12}
\]

This is the exact half-material recovery.

---

## 6. The gain is exactly spent: neutral full-residue Kloosterman operator

Blomer--Pascadi's primary source contains the general full-vector bound

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\ll c^{o(1)}\|\alpha\|_2\|\beta\|_2
\min(c,\sqrt{MNc}).
\tag{6.1}
\]

For the complete residue vectors in (4.7) one has

\[
M=N=q,
\]

and the source explicitly permits dropping the joint gcd condition on the complete initial intervals.  Taking `a=1` gives

\[
\boxed{
\left|
\sum_{z,k\bmod q}\Gamma_q(z)\widehat B_q(k)S(z,k;q)
\right|
\ll q^{1+o(1)}
\|\Gamma_q\|_2\|\widehat B_q\|_2.
}
\tag{6.2}
\]

Substituting (5.1) and (5.12) into (4.7),

\[
|T_q(U,V)|
\ll
\frac{q^{1+o(1)}}{Hq}
(HU)^{1/2}(qV)^{1/2}.
\]

Since

\[
UV=P=Hq,
\]

this simplifies exactly to

\[
\boxed{|T_q(U,V)|\ll q^{1+o(1)}.}
\tag{6.3}
\]

Thus after positive restoration over `q\asymp Q=N^{1/2}`,

\[
\boxed{
\sum_q|T_q(U,V)|
\ll Q^2N^{o(1)}
=N^{1+o(1)}.
}
\tag{6.4}
\]

The fixed-dimensional Stieltjes/Fourier/Vaughan/canonical-cell losses remain `N^{o(1)}L^{O(1)}` and do not convert (6.4) into the required fixed negative logarithm.

---

## 7. Hostile correction: why the tempting `q^{-1/32}` is false here

A tempting but incorrect reading of the Blomer--Pascadi headline would replace (6.2) by

\[
q^{1-1/32+o(1)}\|\Gamma\|_2\|\widehat B\|_2
\]

and apparently yield `N^{63/64+o(1)}` globally.

This is **not source-legal**.

The primary theorem states explicitly that the `c^{-1/32}` saving occurs in the critical range

\[
\boxed{\text{additive interval length }\asymp\sqrt c.}
\tag{7.1}
\]

In G981, after ratio grouping and completion:

- `z=Nh\bar u mod q` is spread over the complete residue system;
- `k` is a complete Fourier variable modulo `q`.

Their **support cardinalities may be sparse**, but the Blomer--Pascadi theorem is formulated in terms of containing additive intervals, not support cardinality.  Both containing intervals have length `q`, not `sqrt(q)`.

Partitioning both full vectors into `sqrt(q)`-length blocks and applying the headline theorem positively is worse: there are `sqrt(q)` blocks in each variable, and Cauchy restoration gives the schematic operator exponent

\[
\frac{31}{32}+\frac12
=\frac{47}{32}>1.
\tag{7.2}
\]

Frozen G980 independently audits the more sophisticated unequal-length Theorems 5.2, 5.5 and 5.7 and finds no full-vector saving either.  G981's hard-Vaughan factorization improves the **coefficient norms**, but it does not change this additive-diameter obstruction.

This correction is binding.

---

## 8. Relation to G980: exact recovery of the G924 half-material factor

G980 directly completes the entire hard interval of length

\[
P=Hq>q.
\]

Because each residue modulo `q` receives `O(H)` hard integers, the safe completed Fourier norm is

\[
\|\widehat A_q\|_2\ll P N^{o(1)}.
\]

With the normalized material `L^2` norm `H^{1/2}`, the neutral Kloosterman operator then gives

\[
\boxed{|T_q^{\rm direct}|\ll qH^{1/2+o(1)}.}
\tag{8.1}
\]

G981 first Vaughan-factorizes `P=UV` and completes only the factor `V<=q`.  Equations (5.1) and (5.12) replace the direct coefficient product

\[
H^{1/2}\cdot P
\]

by

\[
(HU)^{1/2}(qV)^{1/2}
=H^{1/2}q\,H^{1/2},
\]

and after the common `1/H` normalization the result is smaller than (8.1) by exactly

\[
\boxed{H^{-1/2}.}
\tag{8.2}
\]

Equivalently,

\[
qH^{1/2}\times H^{-1/2}=q.
\]

Thus the G924 half-material scale is **real and recoverable** by a legal hard-Vaughan/ratio-energy mechanism.  But it is consumed entirely in bringing the full-prime completion back from `NH^{1/2}` to `N`.

This is the main quantitative synthesis of G981.

---

## 9. Why a coefficient-uniform full-vector saving is impossible

The neutral `q` in (6.2) is not merely a weakness of the proof.

On a clean prime modulus, or on primitive character sectors of a squarefree modulus, the complete Kloosterman matrix

\[
K_q(z,k)=S(z,k;q)
\]

is diagonalized (up to conjugation) by multiplicative characters.  For a primitive nonprincipal character `chi`, its Gauss sum satisfies

\[
|\tau(\chi)|=q^{1/2},
\]

and the corresponding Kloosterman singular value has size

\[
\boxed{q.}
\tag{9.1}
\]

Therefore no theorem uniform over arbitrary complete coefficient vectors can replace the operator factor `q` by `q^{1-delta}`.

The physical G981 vectors are highly special:

- `Gamma_q` is a pushforward of the short ratio family `(h,u)->Nh/u`;
- `widehat B_q` is the additive Fourier transform of one Vaughan factor;
- the actual Poisson coefficient and one-count remain present.

Any successful theorem must exploit this specificity, or retain a coherent outer `q` family.  Generic complete-Kloosterman operator theory cannot suffice.

On the clean unit face, the same obstruction can be written as an exact cubic character moment.  With the usual Gauss sum convention,

\[
 e_q(Nh\overline{uv})
=\frac1{\phi(q)}
\sum_{\chi\bmod q}
\tau(\chi)\overline{\chi(Nh)}\chi(u)\chi(v),
\tag{9.2}
\]

so the Type-II packet becomes a weighted correlation of three short/medium character sums.  Standard orthogonality/Hölder reproduces the neutral scale.  A strict saving requires a genuinely new correlation theorem, not another use of Parseval.

---

## 10. Sharp successor theorem

The shortest theorem which would now finish the G981 route is a **coefficient-specific sparse-ratio/full-Fourier pretrace estimate**.

For each good physical modulus `q`, define `Gamma_q` and `widehat B_q` by (4.6) and (4.3), including the actual physical coefficients after the certified finite Stieltjes/Fourier superposition.  It would suffice to prove, uniformly on each compact strict U1 cell, either

\[
\boxed{
|\mathcal K_q(\Gamma_q,\widehat B_q)|
\ll q^{1-\delta}
\|\Gamma_q\|_2\|\widehat B_q\|_2
}
\tag{10.1}
\]

for some fixed `delta>0`, **for these physical vectors only**, or the weaker aggregate fixed-target form

\[
\boxed{
\frac1H\sum_{q\in\mathcal Q_{\rm phys}}
\frac{b_q}{q}
\mathcal K_q(\Gamma_q,\widehat B_q)
\ll N^{1-c_K}
}
\tag{10.2}
\]

for some `c_K>0`.

A sufficiently strong fixed negative logarithm in (10.2) would also suffice after an exact restoration ledger.

The theorem may exploit:

- the actual Poisson transform in the `h` coefficient;
- the multiplicative ratio geometry of `Gamma_q`;
- Vaughan arithmetic in `u,v`;
- coherent variation in the physical `q=rp` family;
- the exact fixed target.

It may **not** replace the physical vectors by arbitrary full vectors, because (9.1) forbids a uniform power saving.  It may not first collapse the resonant divisor family to its CRT density, because G919 shows that operation has already reconstructed A0.

This is sharper than both G924's abstract “preserve `H^{-1/2}`” target and G980's “improve the full-prime Fourier vector” target: G981 proves the half-material recovery and isolates the **one remaining strict operator saving**.

---

## 11. Relation to A0

G981 does **not** prove

\[
\mathcal A_0(N)\ll QP L^{-4-\delta}.
\]

Instead it remains before Stage A is created.  If (10.1) or (10.2) were proved, then the original pre-split equality packet would already be `o(N/log N)` and the later decomposition

\[
I-V=(\mathfrak S-1)V+(I-\mathfrak S V)
\]

would never be needed for that packet.  In that sense the theorem would **bypass** A0, exactly as G924 intended.

Without the missing strict saving, however, the neutral bound (6.4) does not justify bypassing Stage A.  Hence A0 remains an open theorem-facing scalar in the maintained decomposition.

---

## 12. Diagnostics

`outputs/G981/CHECKER.py` verifies diagnostically:

1. the exact one-factor finite Fourier completion (4.4) on a composite modulus;
2. Kloosterman symmetry and exact ratio grouping (4.7);
3. finite multiplicative-energy rigidity once the reduced modulus exceeds the product range;
4. the Type-I cutoff exponent `beta+1/4`, with hostile top value `5/6`;
5. the bad target-gcd exponent `beta+3/8`, with hostile top value `23/24`;
6. the exact neutral coefficient algebra using `UV=P=Hq`;
7. the correction that the Blomer--Pascadi headline critical length is `sqrt(q)`;
8. the naive positive `sqrt(q)`-block restoration exponent `47/32>1`.

Output:

```text
G981_DIAGNOSTICS=PASS
exact_completion_and_ratio_grouping=PASS
multiplicative_energy_lift=PASS
typeI_cutoff_H_top_exponent=5/6
bad_target_gcd_top_exponent=23/24
full_vector_operator_scale=NEUTRAL_q
BP_headline_critical_length=sqrt(q)
naive_sqrtq_block_restore_exponent=47/32>1
```

Finite computation is diagnostic only.  The promoted identities above are algebraic/source-based.

---

## 13. Primary-source and provenance gate

Primary sources read directly:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.  Cached primary TeX SHA-256:
   `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.
   Used positively for Vaughan's decomposition geometry, Type-I Lemma `typei`, and the source statement that Type-II product support is removed by Fourier analysis.

2. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.  Local primary TeX SHA-256:
   `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.
   Used positively only for the complete-vector neutral Lemma 5.1 and for the precise scope of the balanced Theorem 1.1.

Current arXiv records were checked on 2026-09-01.  No withdrawal/correction marker invalidating the theorem statements used here was present.

Project/protocol hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
641bdec60ad76006617b96956864dab48417cfed6daff00569d563dfb3ac8e3a  tasks/G981.md
acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  outputs/G924/RESULT.md
d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69  outputs/G923/RESULT.md
e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616  outputs/G980/RESULT.md
04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889  outputs/G857/RESULT.md
62572c7698d43f8f00a927d3c7c8678613ac815e6e888b05e32e0d714b25667f  outputs/G858/RESULT.md
e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31  outputs/G912/RESULT.md
4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  outputs/G917/RESULT.md
2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da  outputs/G919/RESULT.md
```

No Lean/lake command was used.  No push was performed.  All G981 writes are under `outputs/G981/`.

---

## 14. Claim ledger

| Item | G981 status |
|---|---|
| G923 reciprocity `e_n(-Nh q^-1)e(Nh/(nq))=e_q(Nh n^-1)` | **frozen exact input** |
| hard-`Lambda` Vaughan cutoff `U0=H` is source-admissible | **proved/source checked** |
| Type-I power after this cutoff is `beta+1/4<1` | **proved consequence** |
| Type-II factor lengths satisfy `U<=sqrt(P)`, `V<=q` | **proved consequence of Vaughan geometry** |
| one-factor Fourier completion (4.4) | **proved exact** |
| ratio-residue grouping (4.6)-(4.7) | **proved exact** |
| bad `(N,q)>N^(1/8)` family | **fixed-power negligible by divisor counting** |
| good-target-gcd collision congruence lifts to `h1u2=h2u1` | **proved on compact strict cells** |
| multiplicative ratio energy `<<HU N^o(1)` | **proved elementary** |
| `||Bhat||_2^2 << qV N^o(1)` | **proved by Parseval since `V<=q`** |
| hard-Vaughan completion gains `H^-1/2` versus G980 direct completion | **proved exact scale comparison** |
| Blomer--Pascadi headline `q^-1/32` applies to G981 full vectors | **NO — source-range mismatch** |
| complete-vector Kloosterman operator gives strict saving | **NO — neutral `q`; generic operator norm is genuinely `q`** |
| Type-II global bound from current inputs | **`N^{1+o(1)}` only / insufficient** |
| fixed-power or fixed-log post-`4/7` deletion | **OPEN** |
| G917 A0 separately bounded | **NO / OPEN** |
| A0 can be bypassed if the G981 successor theorem is proved | **YES / exact logical consequence** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Bottom line

G981 finds the cleanest unified pretrace coordinate yet.

The hard-prime Vaughan decomposition at the material scale, followed by completion of only one Vaughan factor, converts the physical packet into a complete Kloosterman operator whose first coefficient is the short multiplicative ratio pushforward `(h,u)->Nh/u`.  Exact multiplicative-energy rigidity recovers precisely the `H^{-1/2}` factor that G924 predicted.

But that factor only cancels the `H^{1/2}` penalty exposed by G980's full-prime completion.  The remaining complete Kloosterman operator is on full residue vectors and sits exactly at operator norm `q`.  Blomer--Pascadi's `q^{-1/32}` theorem is a square-root-additive-interval theorem and cannot be charged to this full-residue geometry.

Therefore the unified route is no longer blocked by the old Irving power exponent.  It is blocked by one sharply defined coefficient-specific pretrace problem:

\[
\boxed{
\text{save anything genuinely beyond the neutral }q\text{ operator on the physical ratio/Fourier vectors.}
}
\]

That theorem would simultaneously remove the post-`4/7` family and bypass A0 before Stage A exists.  No current certified input proves it.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
