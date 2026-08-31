# G600 RESULT — prime-preserving short reciprocal completion: natural linear schemes are impossible; exact missing transference theorem isolated

Date: 2026-08-31  
Durable child: `goldbach-g600-260831`

## Verdict

\[
\boxed{\textbf{SHARPENED NO-GO / THEOREM-INTERFACE REDUCTION; NO NEW WHOLE-M2 DELETION}}
\]

G600 attacks the exact interface left open by G580: on the Route249 common-frequency M2 packet, with squarefree reduced modulus `d~Q`, preserve a prime variable of length `P` and try to manufacture a genuine complementary Kloosterman variable of length `d/P`, so that the 2026 Blomer--Pascadi squarefree bilinear theorem can be used without replacing prime support by a full arbitrary Fourier spectrum.

The attack does **not** produce such a legal completion. Instead it proves that the most natural completion mechanisms fail for three independent structural reasons.

1. **Rank / dimension obstruction.** A coefficient-uniform linear additive completion from prime-supported sequences to only `d/P` Fourier modes is impossible. The physical prime-support dimension is
   \[
   R\asymp \frac{P}{\log P},
   \]
   whereas the desired dual dimension is
   \[
   H_*:=\frac dP.
   \]
   Since `P=d^{\beta+o(1)}` with `4/7<\beta<7/12`,
   \[
   \frac{R}{H_*}
   \asymp
   \frac{P^2}{d\log P}
   =\frac{d^{2\beta-1}}{\log P}
   \to\infty,
   \]
   with fixed-power exponent between `1/7` and `1/6`. Hence no universal exact linear transform using only `d/P` scalar additive modes can encode all legal prime-supported coefficient vectors.

2. **Fourier-energy obstruction even for the actual prime projector.** The problem is not only adversarial arbitrary coefficients. For the ordinary prime indicator, Parseval shows that **any** set of only `d/P` additive frequencies carries at most `O(1/log P)` of the total Fourier `L^2` mass. The same conclusion holds for von Mangoldt weights. Thus one cannot justify a short dual by saying that the prime Fourier spectrum is naturally concentrated on `d/P` frequencies. Almost all of its `L^2` mass remains outside every such short set.

3. **Kloosterman-parameter / Cartesian-support obstruction.** Exact additive completion of one prime variable does yield complete Kloosterman sums, but the surviving physical prime occurs as an **inverse Kloosterman argument**. The exact identity is
   \[
   \boxed{
   \mathcal S_d(C)
   =\frac1d\sum_{h\bmod d}\widehat b(h)
   \sum_{p\sim P}a_p\,S(h,C\bar p;d),
   }
   \tag{600.1}
   \]
   for
   \[
   \mathcal S_d(C)
   :=\sum_{p_1,p_2\sim P}a_{p_1}b_{p_2}
   e_d(C\overline{p_1p_2}),
   \qquad
   \widehat b(h):=\sum_{p\sim P}b_p e_d(-hp).
   \]
   Blomer--Pascadi requires two independent interval variables in `S(am,n;d)`. Formula (600.1) gives the pair `(h,\bar p)`, not `(h,p)`. Re-scaling the Kloosterman sum to force the second variable to be the physical prime necessarily makes the other argument depend jointly on the same prime through `\bar p^2`. Thus standard completion does not produce a Cartesian `P x d/P` box with one physical prime coordinate.

These three obstructions are already present on the primitive `m=1`, `t=c=a=1` face. The small-quotient and exact descent layers therefore cannot repair the interface by averaging.

The good news is that G580's theorem-strength diagnosis survives exact source checking. If a genuinely prime-aware transference theorem could somehow produce a `P x d/P` Cartesian Kloosterman interface with only `d^{o(1)}` restoration cost, the squarefree Blomer--Pascadi fourth-moment theorem would give the relative saving
\[
\boxed{
 d^{-(1-\beta)/16+o(1)}
}
\tag{600.2}
\]
uniformly across the M2 strip. Its worst endpoint is
\[
\boxed{d^{-5/192+o(1)}}
\]
at `\beta=7/12`. Thus the *downstream* Kloosterman theorem has ample fixed-power strength; the open problem is the upstream prime-preserving transference.

G600 also checked current 2026 literature for a direct escape. A July 2026 preprint of Qixiang Shen records Bourgain's prime-modulus reciprocal-prime estimate, nontrivial for prime modulus `r` once the prime length exceeds `r^{1/2+\eta}`. This is highly relevant conceptually because `P=d^\beta` has `\beta>1/2`. However:

- it is stated for **prime modulus**, not arbitrary squarefree reduced `d`;
- CRT over a composite squarefree `d` leaves reciprocal phases from the complementary factors depending on the same prime, so Bourgain's unweighted prime-modulus statement cannot simply be applied factor-by-factor;
- G600 did not obtain the original Bourgain Theorem A.9 primary text in the local source cache, so under the project rule requiring direct primary-source verification for a positive imported theorem, this is recorded as a literature lead rather than promoted as a new certified M2 component.

No whole-M2 deletion follows. Goldbach remains OPEN.

---

## 1. Exact inherited Route249 geometry

Use the hostile-certified M2 scales
\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P=N^{\beta/2},
\qquad
\frac47<\beta<\frac7{12}.
\tag{600.3}
\]
Then
\[
P^2=QH=N^\beta,
\qquad
J:=\frac QH=N^{1-\beta},
\qquad
JP^2=N=Q^2.
\tag{600.4}
\]

For one small projector quotient `m<=log^B N`, Route249/G566 gives
\[
d\asymp Q/m,
\qquad
k\asymp Q/(mH),
\qquad
j=mk\asymp J,
\tag{600.5}
\]
and the common incidence
\[
\boxed{d\mid N-jp_1p_2.}
\tag{600.6}
\]
On the primitive-numerator squarefree layer, with `q=dm`,
\[
\boxed{m=(q,j).}
\tag{600.7}
\]
Hence `m=1` is the literal gcd-one stratum; no theorem that only gains after averaging `m>1` can close M2.

### Complete repaired descendant

G571's hostile repair must be retained. After numerator-gcd descent and the exact pre-Poisson coprimality expansion,
\[
\boxed{q=amtcr,\qquad j=amk,\qquad ar\mid N-jp_1p_2.}
\tag{600.8}
\]
Put
\[
\widetilde q:=q/(tc)=amr.
\]
Then exactly
\[
\boxed{(\widetilde q,j)=am,\qquad a=(\widetilde q,N),}
\tag{600.9}
\]
and therefore
\[
\boxed{m=\frac{(\widetilde q,j)}{(\widetilde q,N)}.}
\tag{600.10}
\]
The uncorrected formula `(q/t,j)=am` is not valid in general because
\[
(q/t,j)=am(c,k).
\]

The physical sign after the exact `c` inclusion--exclusion is
\[
\boxed{\frac{\mu(t)\mu(\widetilde q)}{\phi(m)}}
\tag{600.11}
\]
with Poisson amplitude `H/(tc)`. The `t,c` restoration is harmonic/logarithmic, but neither layer may be omitted from a final theorem.

---

## 2. The formal Blomer--Pascadi attachment really is strong enough

The primary source independently re-read by G600 is Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, cached as

`outputs/G580/sources/bp/main.tex`.

For squarefree modulus `c=d`, their fourth-moment theorem gives, for interval-supported variables of lengths `M,N<=d`, arbitrary complex sequences and the exact unit condition,
\[
\sum_{m,n}\alpha_m\beta_n S(am,n;d)
\ll
\|\alpha\|_2\|\beta\|_2 d^{1+o(1)}F(M,N,d,1)^{1/4}.
\tag{600.12}
\]

Insert the hypothetical geometry
\[
M=P=d^\beta,
\qquad
N=d/P=d^{1-\beta},
\qquad
MN=d.
\tag{600.13}
\]
A direct exponent audit of the source formula gives:

- squarefree/square-full term in `F`:
  \[
  d^{-(1-\beta)};
  \]
- first `F_0` term:
  \[
  d^{-(1-\beta)/4};
  \]
- second `F_0` term:
  \[
  d^{-1/4+\beta/8}=d^{-(2-\beta)/8}.
  \]

The first `F_0` term dominates throughout `4/7<\beta<7/12`. Taking the outer fourth root yields exactly
\[
F^{1/4}=d^{-(1-\beta)/16+o(1)},
\]
which proves (600.2). At the two endpoints this is
\[
\frac{3}{112},\qquad \frac{5}{192}.
\tag{600.14}
\]

Therefore G580's formal exponent diagnostic is **PASS**. The obstruction is not downstream theorem strength.

Pascadi's earlier non-abelian bilinear theorem was also re-read at its Theorem 7.1 interface. It likewise starts with two variables already supported on intervals and arbitrary coefficients. It does not itself manufacture a short prime-preserving reciprocal dual.

---

## 3. Exact additive completion identity

Fix a squarefree reduced modulus `d`, a unit `C mod d`, and prime-supported sequences `a_p,b_p`. Extend `b` by zero to `Z/dZ` and define the unnormalized additive Fourier transform
\[
\widehat b(h)=\sum_{x\bmod d}b(x)e_d(-hx).
\tag{600.15}
\]
Fourier inversion gives
\[
b(x)=\frac1d\sum_{h\bmod d}\widehat b(h)e_d(hx).
\]
Therefore, using the Blomer--Pascadi convention
\[
S(u,v;d)=\sum_{x\in(\mathbb Z/d\mathbb Z)^\times}
 e_d(ux+v\bar x),
\]
one obtains the exact identity (600.1):
\[
\mathcal S_d(C)
=
\frac1d\sum_{h\bmod d}\widehat b(h)
\sum_{p\sim P}a_p S(h,C\bar p;d).
\]

This is the legal starting point. It also shows precisely why the naive story “Poisson gives length `d/P`, then apply Blomer--Pascadi” is incomplete: for a prime-supported sequence, (600.15) has **all `d` frequencies** a priori.

---

## 4. Rank obstruction to coefficient-uniform `d/P` completion

Let the physical prime support be
\[
\mathcal P_P:=\{p\sim P:p\text{ prime},\ (p,d)=1\},
\qquad R:=|\mathcal P_P|\asymp P/\log P.
\tag{600.16}
\]
Because `P<d` in the M2 strip, these primes represent distinct residue classes modulo `d`.

The vector space of coefficient sequences supported on `\mathcal P_P` has dimension `R`. Suppose an exact linear “short completion” used only a fixed set `E` of additive modes with
\[
|E|\ll d/P=d^{1-\beta+o(1)}.
\]
The map from physical prime coefficients to those `E` Fourier coordinates has rank at most `|E|`. But
\[
\frac{R}{|E|}
\gg
\frac{P^2}{d\log P}
=d^{2\beta-1-o(1)}.
\tag{600.17}
\]
Throughout the strip
\[
\frac17<2\beta-1<\frac16.
\tag{600.18}
\]
Hence for sufficiently large `d`, `R>|E|`. There are nonzero prime-supported coefficient vectors annihilated by every selected frequency in `E`.

Thus:

> **G600 linear-rank no-go lemma.** No coefficient-uniform exact linear additive completion can replace a prime-supported length-`P` sequence by only `d/P` scalar Fourier modes in the M2 range.

This does not rule out a nonlinear or arithmetic transformation that uses the special prime weights. It does rule out treating the desired short dual as an automatic formal consequence of support length.

---

## 5. Parseval obstruction for the actual prime projector

The rank lemma uses arbitrary coefficients. The actual prime indicator is also spectrally incompatible with short truncation.

Take
\[
b(p)=1_{p\in\mathcal P_P}.
\]
By Parseval,
\[
\sum_{h\bmod d}|\widehat b(h)|^2=dR.
\tag{600.19}
\]
For **any** frequency set `E` with `|E|<=d/P`, the trivial pointwise bound `|\widehat b(h)|<=R` gives
\[
\sum_{h\in E}|\widehat b(h)|^2
\le \frac dP R^2.
\tag{600.20}
\]
Dividing by (600.19),
\[
\boxed{
\frac{\sum_{h\in E}|\widehat b(h)|^2}
{\sum_{h\bmod d}|\widehat b(h)|^2}
\le \frac RP
\asymp \frac1{\log P}.
}
\tag{600.21}
\]
So every `d/P`-frequency set misses a proportion `1-O(1/log P)` of the total Fourier `L^2` energy.

For von Mangoldt prime weights on the same dyadic interval,
\[
\sum_p\Lambda(p)^2\asymp P\log P,
\qquad
\sum_p\Lambda(p)\asymp P.
\]
The identical argument gives
\[
\frac{\text{energy in any }d/P\text{ modes}}
{\text{total Fourier energy}}
\ll \frac1{\log P}.
\tag{600.22}
\]

Therefore the missing interface cannot be justified by Fourier concentration of the prime projector. A successful theorem must cancel the **long Fourier tail jointly with the Kloosterman kernel**.

---

## 6. The surviving prime is in the wrong Kloosterman coordinate

Even grant, counterfactually, that `\widehat b(h)` could be restricted to one interval `h` of length `d/P`. Formula (600.1) contains
\[
S(h,C\bar p;d).
\tag{600.23}
\]
The second variable lives on the inverse-prime set, not a physical interval of length `P`.

For a unit `u`, Kloosterman scaling gives
\[
S(a,b;d)=S(au,b\bar u;d).
\tag{600.24}
\]
If one chooses `u` to force the first or second Kloosterman argument to equal the physical prime `p`, the other argument necessarily acquires a factor `\bar p^2`. For example, forcing the first argument to be `p` gives a second argument proportional to
\[
Ch\bar p^2.
\tag{600.25}
\]
Thus the two arguments are no longer independent variables in a Cartesian product.

Equivalently, the symmetry
\[
S(a,b;d)=S(1,ab;d)
\]
for unit scaling shows that the invariant product in (600.23) is
\[
Ch\bar p.
\]
A representation with one argument proportional to `p` must put `\bar p^2` into the other.

Hence:

> **G600 orientation no-go.** Standard additive completion plus elementary Kloosterman scaling cannot simultaneously preserve a physical prime interval and create an independent short complementary Kloosterman interval.

This is a second obstruction, independent of Fourier-tail length.

---

## 7. Ordinary interval chopping of inverse primes destroys the Blomer--Pascadi gain

Suppose again that the `h` side had already been restricted to length
\[
H_*=d/P=d^{1-\beta}.
\]
The inverse-prime support `\bar p mod d` lies throughout the full residue interval. Partition that ambient interval into
\[
B\asymp d/P=d^{1-\beta}
\tag{600.26}
\]
blocks of length `P`. On each block the squarefree Blomer--Pascadi theorem would have the formal saving (600.2).

Let `a_I` denote the inverse-prime coefficient restricted to one block. Blockwise application followed by Cauchy gives at best
\[
\sum_I\|a_I\|_2
\le B^{1/2}\|a\|_2.
\tag{600.27}
\]
Thus the restoration cost is
\[
B^{1/2}=d^{(1-\beta)/2}.
\tag{600.28}
\]
This overwhelms the theorem saving
\[
d^{-(1-\beta)/16},
\]
leaving the net fixed-power loss
\[
\boxed{d^{7(1-\beta)/16}.}
\tag{600.29}
\]
At `\beta=4/7` and `7/12`, the loss exponents are respectively
\[
\frac3{16},\qquad \frac{35}{192}.
\]

If the `h` spectrum is also left full and chopped into `d/P`-long intervals, there are `P` frequency blocks and `d/P` inverse-prime blocks. Naive two-dimensional Cauchy restoration costs
\[
(P\cdot d/P)^{1/2}=d^{1/2},
\tag{600.30}
\]
which is vastly larger than every Blomer--Pascadi saving available here.

So a successful approach must have a **cross-block orthogonality/cancellation theorem**. Ordinary block partition plus triangle/Cauchy is provably insufficient.

---

## 8. Enlarging the inverse-prime variable to a full interval also fails

Blomer--Pascadi permits arbitrary coefficients in an interval, so one might place the sparse inverse-prime coefficients inside an ambient interval of length `M=d` and keep the hypothetical short side `N=d/P`.

This loses the theorem's nontrivial range immediately. In the squarefree fourth-moment factor,
\[
\frac{(M+N)MN}{d^2}
\asymp d^{1-\beta}>1
\qquad(M=d,\ N=d^{1-\beta}).
\tag{600.31}
\]
Thus the theorem does not provide a saving. Its input length is an **ambient interval length**, not the cardinality of a sparse subset inside that interval.

This closes another common loophole: inverse primes cannot be relabelled as a “length `P` sequence” merely because there are `~P/log P` of them.

---

## 9. Other natural completion attempts

### 9.1 Smooth Poisson first, prime projector later

For a smooth interval weight `W(n/P)`, ordinary Poisson/Fourier analysis does give rapid decay beyond `d/P`. But the physical prime weight is
\[
\Lambda(n)W(n/P).
\]
Multiplication in physical space becomes convolution in additive frequency. Therefore the short transform of `W` is convolved with the full additive spectrum of `\Lambda`; the latter is precisely the prime Fourier spectrum whose tail is measured in (600.21)--(600.22). The short dual is lost again.

A Vaughan/Heath--Brown decomposition of `\Lambda` may turn this into smooth Type-I/II variables, but then the transformed variable is no longer a literal preserved prime factor. One has moved to a new multilinear theorem problem rather than solved the requested interface.

### 9.2 Multiplicative-character completion

Multiplicative characters preserve the prime polynomial cleanly, but the complete character family has conductor-square size. This is exactly the positive-moment architecture already proved critical by G518/G566. It does not create an additive dual of length `d/P`.

### 9.3 Additive reciprocity

Reciprocity can move an inverse-prime phase from modulus `d` to a modulus depending on `p`. That abandons the fixed squarefree-`d` Blomer--Pascadi interface; the modulus then varies with the preserved prime. No current theorem audited here closes the resulting family.

### 9.4 Current prime-variable reciprocal estimates

A current-literature search found Qixiang Shen, *A problem of D. H. Lehmer in short intervals. I*, arXiv:2607.07710 (July 2026). Shen records Bourgain's Theorem A.9 in the form
\[
\sum_{p\le X}e_r(k\bar p)\ll X^{1-\delta(\eta)}
\qquad
(X>r^{1/2+\eta}),
\tag{600.32}
\]
for prime modulus `r`.

This is exactly the kind of arithmetic prime cancellation that the rank theorem says a successful method must exploit. It also sits in the right length regime because `P=d^\beta` and `\beta>4/7>1/2`.

However G600 does **not** use (600.32) as a certified positive theorem attachment:

- the reduced Route249 modulus is arbitrary squarefree, not necessarily prime;
- CRT introduces complementary reciprocal phases depending on the same prime;
- the required arbitrary squarefree weighted version is not stated by Shen;
- the project protocol requires the original positive theorem to be checked directly, while G600's available local source set did not contain Bourgain 2005 Theorem A.9 itself.

So (600.32) is a high-value lead, not a G600 deletion theorem.

A search through other current 2026 Kloosterman-fraction/bilinear work likewise did not locate a literal theorem that converts the exact squarefree Route249 prime-supported reciprocal packet into the required short Cartesian Blomer--Pascadi box.

---

## 10. What theorem is actually missing?

G600 sharpens G580's wording. The missing theorem should **not** be demanded to give a coefficient-uniform exact `d/P` Fourier truncation; Section 4 proves that impossible. It must exploit the special prime arithmetic.

### 10.1 Weakest completion-style target

A sufficient prime-aware transference theorem would have the following form.

For squarefree `d~Q`, `P=d^{\beta+o(1)}`, `4/7<\beta<7/12`, and the actual Route249 prime weights (von Mangoldt/prime projector times the inherited finite-complexity smooth/unit/localizer factors), decompose the exact completed expression (600.1) into `d^{o(1)}`-weighted Cartesian Kloosterman pieces
\[
\sum_{m\in I_\nu}\sum_{n\in J_\nu}
\alpha_{\nu,m}\beta_{\nu,n}S(a_\nu m,n;d)
\tag{600.33}
\]
with
\[
|I_\nu|\asymp P,
\qquad
|J_\nu|\asymp d/P,
\tag{600.34}
\]
such that the **aggregate coefficient-norm restoration** satisfies
\[
\boxed{
\sum_\nu
\|\alpha_\nu\|_2\|\beta_\nu\|_2
\le d^{o(1)}\,\mathcal N_{\rm physical},
}
\tag{600.35}
\]
and all discarded/nonunit pieces are fixed-power smaller.

The theorem must be prime-specific: arbitrary prime-by-prime coefficients cannot satisfy this universally because of the rank obstruction. Uniformity may cover the inherited smooth/unit/tensor masks, but the arithmetic prime projector must remain visible.

If (600.33)--(600.35) were proved, the primary Blomer--Pascadi theorem immediately supplies the uniform relative saving (600.2), and the remaining `j,m,a,t,c` families are only the already-audited common-coordinate/descent restoration problem.

### 10.2 Equivalent operator target

Instead of literally manufacturing short boxes, one may attack (600.1) directly. Prove a prime-aware bound for the mixed operator
\[
\boxed{
\frac1d\sum_{h\bmod d}\widehat b(h)
\sum_{p\sim P}a_pS(h,C\bar p;d)
}
\tag{600.36}
\]
which gains a fixed power over the full-spectrum `L^2 x L^2` completion bound, uniformly over the legal Route249 phases and exact squarefree reduced moduli. Such a theorem may exploit cancellation in the long Fourier tail rather than truncate it.

This is conceptually weaker than demanding exact short Fourier support and is not contradicted by the no-go lemmas.

### 10.3 Architecture-free parent target

At the full M2 level, the safest weakest theorem remains G571's repaired aggregate:
\[
\boxed{
\mathcal T_B^{\rm full}(N)
\ll_{A,B}Q^2(\log N)^{-A}
}
\tag{600.37}
\]
for every `A,B`, uniformly over the exact `(t,c)` descent layers and while preserving the physical Möbius coefficient (600.11). The outer Poisson `H` and Route125 `H^{-1}` normalization cancel, so `Q^2=N` is the exact physical target.

A theorem of type (600.33) or (600.36) is a plausible mechanism for (600.37); existing audited technology does not prove it.

---

## 11. Attack ledger

| mechanism | G600 verdict | reason |
|---|---|---|
| formal `P x d/P` Blomer--Pascadi strength | **PASS as conditional exponent calculation** | exact primary formula gives `d^{-(1-beta)/16+o(1)}` |
| coefficient-uniform linear short completion | **REFUTED** | prime-support dimension `~P/log P` is fixed-power larger than `d/P` |
| prime Fourier spectrum concentrated in `d/P` modes | **REFUTED** | Parseval: any such modes contain only `O(1/log P)` of total `L2` energy |
| exact additive completion | **VALID but full spectrum** | identity (600.1) has all `d` frequencies |
| exact completion directly matches BP `P x d/P` | **REFUTED** | surviving physical prime occurs as inverse Kloosterman argument; Cartesian orientation fails |
| chop inverse-prime residues into `P`-intervals | **REFUTED for triangle/Cauchy architecture** | `d^{(1-beta)/2}` block cost overwhelms `d^{-(1-beta)/16}` saving |
| enlarge inverse-prime support to ambient length `d` | **REFUTED** | BP squarefree `F` term is `d^{1-beta}>1` |
| smooth Poisson then multiply by `Lambda` | **REFUTED as short-support argument** | frequency convolution restores full prime spectrum |
| multiplicative-character completion | **NO NEW GAIN** | returns G518/G566 conductor-square criticality |
| prime-modulus Bourgain reciprocal-prime theorem | **PROMISING LITERATURE LEAD, NOT PROMOTED HERE** | right length regime, but prime modulus only and original theorem not directly source-audited in G600 |
| arbitrary squarefree Route249 M2 deletion | **NO** | prime-preserving transference remains open |
| Goldbach conjecture | **OPEN** | no global closure |

---

## 12. Exact checker

`outputs/G600/check_g600.py` verifies with exact rational arithmetic:

- `P/(d/P)` has fixed-power exponents `1/7` to `1/6` before the prime-density logarithm;
- the Blomer--Pascadi formal saving is `3/112` at `beta=4/7` and `5/192` at `beta=7/12`;
- the source `F`-term ordering that yields `(1-beta)/16`;
- inverse-prime block Cauchy restoration exceeds the BP saving by `7(1-beta)/16`;
- two-sided full block decomposition has `d^{1/2}` Cauchy cost.

The checker output begins

`G600 EXACT EXPONENT CHECKS PASS`.

These are algebraic diagnostics; they are not the missing analytic theorem.

---

## 13. Classification

| statement | status |
|---|---|
| exact completion identity (600.1) | **proved_lemma** |
| formal squarefree BP saving (600.2) under a genuine `P x d/P` box | **literature-dependent proved exponent calculation** |
| linear rank no-go | **proved_lemma** |
| prime-indicator / Lambda Fourier `L2` nonconcentration | **proved_lemma from Parseval + standard prime-size estimates** |
| Kloosterman orientation obstruction | **proved_lemma** |
| ordinary inverse-prime block restoration no-go | **proved_lemma for blockwise triangle/Cauchy architecture** |
| smooth-Poisson shortness survives prime multiplication | **refuted** |
| direct present BP/Pascadi theorem closes squarefree M2 | **refuted as a literal interface claim** |
| Bourgain prime-modulus theorem closes arbitrary squarefree d | **not established / interface mismatch** |
| prime-aware transference theorem (600.33)--(600.35) | **open** |
| mixed long-tail operator theorem (600.36) | **open** |
| repaired full Route249 theorem (600.37) | **open** |
| Goldbach conjecture | **OPEN** |

## Parent-facing reusable statement

> **G600 prime-preserving completion audit.** On the repaired Route249 M2 packet, the hoped-for `P x d/P` squarefree Kloosterman geometry would be analytically strong enough: Blomer--Pascadi's primary fourth-moment theorem gives relative saving `d^{-(1-beta)/16+o(1)}`, uniformly at least `d^{-5/192+o(1)}`. However no standard completion produces that geometry. Exact additive completion has all `d` frequencies and yields `S(h,C\bar p;d)`. A coefficient-uniform truncation to `d/P` modes is impossible by rank because the prime-support dimension is `~P/log P >> d/P`; even the actual prime indicator has only `O(1/log P)` of its Fourier `L2` energy in any `d/P` frequencies. Moreover the surviving physical prime sits in the inverse Kloosterman argument; forcing a physical-prime Kloosterman coordinate makes the other argument depend jointly on `\bar p^2`. Partitioning inverse-prime residues into interval boxes costs `d^{(1-beta)/2}`, overwhelming the BP saving. Therefore the missing input is a genuinely prime-arithmetic transference/cross-tail theorem, not a formal Poisson completion. It must retain G571's exact `q=amtcr`, `j=amk`, `(q/(tc),j)=am`, sign `mu(t)mu(q/(tc))/phi(m)`, and harmonic `(t,c)` restoration. No new whole-M2 deletion is proved.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
