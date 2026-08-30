# G48 RESULT — moderate-`H` fixed-target parity block via modern large-modulus distribution

Date: 2026-08-28

Status: **open**. No proof or counterexample to binary Goldbach was obtained. The principal output is a sharp theorem-mismatch certificate, plus one genuine structured-subfamily range just below the square-root boundary.

## Executive verdict

Put
\[
H=N^\eta,\qquad D=N/H=N^{1-\eta}.
\]
For a Route006 complementary block, the repaired Route011 physical term is
\[
P_H=-\sum_{\alpha<d<D}\mu(d)\log d
\sum_{\substack{k\in[H,2H)\\dk<N}}
\mu^2(dk)\Lambda(N-dk),
\tag{1}
\]
and the G38 squarefree expansion gives the exact prime-progression modulus
\[
q=dgc^2=[d,b^2],
\tag{2}
\]
with `g,c` truncatable at arbitrary polylogarithmic size at arbitrary logarithmic saving.

The conclusions are:

1. **No new unconditional whole-block fixed-power interval `eta<1/2` is obtained from the checked post-BV prime-AP theorems.** In the actual Route006 geometry `k<K\asymp\sqrt N(\log N)^L`, the previous unconditional whole-block result remains the repaired Route011 logarithmic wedge
   \[
   H\ge \sqrt N(\log N)^R.
   \]
   Modern large-modulus theorems do not extend this to any nonempty fixed interval below `eta=1/2`.

2. **There is a genuine structured-subfamily gain from Maynard III.** His good-error, almost-uniform Theorem 1.2 applies to the growing residue `a=N` and to moduli of full exponent `1/2+delta`, `0<delta<1/1000`, if the modulus admits his precise three-box factorization. Translating `1-eta=1/2+delta`, the corresponding open strip is
   \[
   \boxed{0.499<\eta<0.5.}
   \tag{3}
   \]
   For every fixed `eta` strictly inside this strip, structured top-scale `d`-subfamilies satisfying the Maynard factor inequalities with fixed exponent slack have arbitrary-log-saving AP discrepancy, including the exact moving Route011 interval after a terminal-edge truncation. This is **not** a whole-block theorem.

3. **The obstruction already survives on dangerous squarefree semiprimes.** For every fixed `eta<1/2`, let
   \[
   \vartheta=1-\eta>1/2,
   \qquad d=pr\asymp N^\vartheta,
   \qquad p,r\asymp N^{\vartheta/2}.
   \tag{4}
   \]
   Then `mu(d)=+1`, so this is a negative parity class in (1). At the top `d\asymp D` scale, such a balanced semiprime cannot fit Maynard III Theorem 1.2's factor boxes. It also certifies failure of triply-well-factorable support hypotheses. Hence every moderate fixed-power block retains an uncovered dangerous family.

4. The identity
   \[
   -\mu(d)\log d=(\Lambda*\mu)(d)
   \tag{5}
   \]
   does not remove parity. It exposes the balanced semiprime core
   \[
   (k,p,r)\sim
   \left(N^\eta,N^{(1-\eta)/2},N^{(1-\eta)/2}\right).
   \tag{6}
   \]
   The familiar `1/2,1/4,1/4` box is only the symmetric endpoint `eta=1/2`; the surviving mismatch is the larger full rough-semiprime family.

5. **The favorable sign of prime `d` does not yield a sufficient one-sided estimate with known theorems.** Dropping favorable parity layers is algebraically valid but leaves a negative mass of natural order, while the Route007/010 witness scale is `N/log^2 N`. G38's finite experiments directly show large cancellation between parity layers. Prime minorants also have the wrong inequality direction when multiplied by the dangerous negative coefficient.

Thus the strongest defensible G48 statement is not a new Goldbach reduction but a localization: **modern distribution clears additional conveniently factorable pieces extremely close to the square-root boundary, while the fixed-target rough-semiprime parity block survives.**

---

## 1. Exact block expansion and what remains after Route011

For squarefree `d`, expand
\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b).
\]
Write
\[
b=gc,\qquad g=(b,d),\qquad g\mid d,\qquad(c,d)=1.
\]
Then
\[
b^2\mid dk\iff k=gc^2\ell,
\]
so the exact AP modulus is (2). The prime variable lies in
\[
\boxed{
\max(0,N-2dH)<n\le N-dH,
\qquad n\equiv N\pmod{dgc^2}.
}
\tag{7}
\]
The two real interval endpoints are independent of `g,c`.

G38 and the hostilely repaired Route011 give, for arbitrarily prescribed `A`, fixed polylogarithmic cutoffs
\[
g\le(\log N)^u,\qquad c\le(\log N)^v
\tag{8}
\]
such that all discarded physical and AP-main-term tails are `O_A(N/log^A N)`. Consequently
\[
q=dN^{o(1)}
\tag{9}
\]
at polynomial exponent scale.

The repaired Route011 main-term argument is important here. After retaining `(d,N)=1,(c,N)=1`, extending the legitimately truncated `g,c` sums, and collapsing the Euler product, the AP main term is expressed using the zero-free-region sums `U_N,V_N`; the two limiting `-\mathfrak S(N)` constants in `V_N` cancel between the physical endpoints. For fixed-power moderate blocks all nonzero cutoffs have logarithm comparable with `log N`, so the same full AP main term remains
\[
O_A(N/\log^A N).
\tag{10}
\]
Thus a modern theorem may legitimately remove a structured **discrepancy** subfamily without needing that subfamily's AP main term to cancel by itself: the global main term (10) is already small. The remaining issue is the unstructured discrepancy.

---

## 2. Maynard III — exact theorem match

I checked the primary local PDF/text of James Maynard, *Primes in Arithmetic Progressions to Large Moduli III: Uniform Residue Classes*, arXiv:2006.08250. The theorem page was separately rendered to `maynard_thm12_page.png` to avoid transcription ambiguity in the nested absolute values and suprema.

### 2.1 Theorem 1.1 has the right residue uniformity but the wrong error scale

Maynard III Theorem 1.1 takes
\[
Q_1\le x^{1/10-3\delta}(\log x)^{-C},
\qquad
Q_2\le x^{4/10+4\delta}(\log x)^C
\]
and is completely uniform in the reduced residue class, but its error is only
\[
\ll_C \delta\pi(x)+\frac{x(\log\log x)^2}{(\log x)^2}.
\tag{11}
\]
After partial summation from `pi` to a von-Mangoldt sum this is, at best,
\[
O\!\left(\delta x+rac{x(\log\log x)^2}{\log x}\right),
\tag{12}
\]
up to harmless fixed logarithmic factors. This is much larger than the `N/log^2 N` counterexample-witness scale. The second term in (12) remains too large even if one tries to make `delta` small. Hence Theorem 1.1 cannot eliminate the Route007 negative witness.

This also blocks the tempting shortcut “every dangerous modulus has a divisor near `N^{1/10}`, therefore Maynard solves it”: even when that divisor exists, the available completely-uniform theorem has insufficient quantitative saving.

### 2.2 Theorem 1.2 has the right error and residue, but a narrow factor geometry

Maynard III Theorem 1.2 states that for
\[
0<\delta<1/1000,\qquad Q_1Q_2Q_3=x^{1/2+\delta},
\tag{13}
\]
with
\[
x^{40\delta}<Q_2<x^{1/20-7\delta},
\tag{14}
\]
\[
\frac{x^{1/10+12\delta}}{Q_2}<Q_3
<\frac{x^{1/10-4\delta}}{Q_2^{3/5}},
\tag{15}
\]
one has arbitrary-log-saving total discrepancy. The residue structure is
\[
a\equiv b\pmod{q_1q_2}
\]
inside suprema over `b` and then `a`; therefore, for one fixed Goldbach target, taking `a=N` and `b=N mod q_1q_2` is fully legitimate. This is exactly the large/growing-residue feature G48 needs.

Writing
\[
Q_2=x^\beta,\qquad Q_3=x^\gamma,
\]
conditions (14)-(15) become
\[
40\delta<\beta<1/20-7\delta,
\tag{16}
\]
\[
1/10+12\delta-\beta<\gamma
<1/10-4\delta-\frac35\beta.
\tag{17}
\]
The remaining box has exponent
\[
\alpha=1/2+\delta-\beta-\gamma.
\tag{18}
\]
Translating a top modulus `d\asymp D=N^{1-\eta}` gives
\[
1-\eta=1/2+\delta,
\]
hence (3).

For any fixed interior `eta` one may absorb the polylogarithmic factors in (9) and the endpoint reduction below by a sufficiently small fixed exponent slack. Therefore (3) is a genuine structured-subfamily range, not just a formal exponent comparison.

### 2.3 Exact top-scale semiprime counterexample to full coverage

A subtle point in Theorem 1.2 is that it sums `q_i<=Q_i`; the actual `q_i` are not explicitly required to be dyadic or nontrivial. Thus it would be incorrect merely to say “a semiprime has only two factors but Maynard requires three”. The correct obstruction uses capacity at the full top scale.

From the lower bound in (15),
\[
Q_1=rac{x^{1/2+\delta}}{Q_2Q_3}
<x^{2/5-11\delta}.
\tag{19}
\]
Also
\[
Q_2<x^{1/20-7\delta},
\qquad
Q_3<x^{1/10-4\delta}.
\tag{20}
\]
For a balanced top-scale semiprime
\[
d=pr\asymp x^{1/2+\delta},
\qquad p,r\asymp x^{1/4+\delta/2},
\tag{21}
\]
neither prime fits the `Q2` or `Q3` box. Only one can fit `Q1`; their product cannot because (19) is strictly below the full modulus exponent. Setting an actual `q2=1` or `q3=1` does not help: the capacities of the remaining boxes then miss the full level by a fixed positive power. Polylogarithmic `g,c` from (8) cannot repair a polynomial-scale capacity gap.

Therefore Maynard III Theorem 1.2 controls important factorable pieces but **cannot control the full top `d\asymp D` block**.

### 2.4 Moving endpoints do not create a new obstruction if exponent slack is kept

The physical interval (7) is a difference of variable prefixes, whereas Maynard's theorem is stated up to one parameter `x`. This needs an argument rather than an implicit replacement.

Fix a small `kappa>0` and write `Y=N^{1-\kappa}`. For the terminal part
\[
0<N-dH\le Y,
\]
the number of possible `d` is `O(Y/H+1)`, while for each such `d` the number of `k` in the physical block is
\[
O(1+HY/N).
\]
Hence, absolutely,
\[
\text{terminal edge}
\ll\left(\frac YH+\frac{Y^2}{N}\right)(\log N)^2
=O\!\left(N^{1-\eta-\kappa}+N^{1-2\kappa}\right)(\log N)^2,
\tag{22}
\]
which is power-negligible compared with `N/log^A N` for every fixed `kappa>0`. The corresponding AP main-term edge is no larger at the required scale.

On the complement, every nonzero prefix endpoint is at least `N^{1-\kappa}`. Partitioning endpoint sizes into `O(log N)` dyadic ranges changes all polynomial exponents by `O(kappa)`. If the Maynard factor conditions are assumed with fixed positive exponent slack, choose `kappa` smaller than that slack and apply the theorem to each prefix scale. Thus the moving Route011 boundary is compatible with the structured claim, but **not on an exact theorem boundary with zero slack**.

---

## 3. Lichtman 2023 — large residue solved, factorability not solved

In Jared Duker Lichtman's *Primes in Arithmetic Progressions to Large Moduli, and Goldbach Beyond the Square-Root Barrier*, arXiv:2309.08522, Theorem 1.7 gives for triply-well-factorable weights a large-residue range
\[
|a|<x^{1+\varepsilon}
\]
with level
\[
\vartheta_1=\frac{5-\theta}{8}-\varepsilon.
\tag{23}
\]
With Kim-Sarnak `theta=7/32`, this is
\[
\vartheta_1=\frac{153}{256}-\varepsilon
\approx0.597656-\varepsilon.
\tag{24}
\]
If the coefficient hypothesis matched, this would formally reach
\[
\eta>1-153/256=103/256\approx0.402344.
\tag{25}
\]
The residue `a=N\asymp x` is therefore **not** the obstruction here.

The exact obstruction is triply well factorability. If `lambda_q` is triply well-factorable of level `Q`, choose the mandatory factorization
\[
Q=Q^{1/3}Q^{1/3}Q^{1/3}.
\]
For a rough semiprime
\[
q=pr\asymp Q,\qquad p,r>Q^{1/3},
\]
there is no factorization `q=q1q2q3` with all `qi<=Q^{1/3}`. Consequently every TWF weight must vanish at this `q`. The G48 raw coefficient does not vanish there. This is a direct support contradiction, not a heuristic lack of smoothness.

Hence (25) is **not** an unconditional G48 eta range.

---

## 4. BFI / Maynard II / Pascadi — exact quantifier and weight mismatches

### BFI and Maynard II

Maynard II, arXiv:2006.07088, records BFI level `4/7-eps` for well-factorable weights and proves level `3/5-eps` for triply-well-factorable weights. These estimates are for a fixed integer residue `a`, and the raw G48 coefficient is neither WF nor TWF; the rough-semiprime support test above already certifies failure. The special linear-sieve-weight theorems concern different coefficients and do not identify the alternating `mu(d) log d` weight.

### Pascadi 2025

Pascadi, *On the Exponents of Distribution of Primes and Smooth Numbers*, arXiv:2505.00653v2, Theorem 1.3 reaches
\[
Q\le x^{5/8-\varepsilon}
\]
for triply-well-factorable prime weights, and `3/5-eps` for a specific upper-bound well-factorable linear-sieve weight. The theorem is stated for fixed `a in Z\{0}` and its implied constant depends on `a`. The paper remarks that analogous larger-`a` results should be possible; that remark is not a proved theorem uniform on the diagonal `a=N\asymp x`.

Thus the enticing formal threshold `eta>3/8` fails twice for G48:

1. fixed-residue quantifiers do not imply the moving diagonal `a=N`;
2. the raw coefficient fails the TWF/special-sieve-weight hypothesis.

---

## 5. Runbo Li 2026 — improved product geometry, still no fixed-target diagonal theorem

I checked Runbo Li, *Primes in Arithmetic Progressions to Large Moduli and Refinements of Harman's Sieve*, arXiv:2602.20917v6, dated 27 May 2026.

His Theorem 1.1 gives a bilinear product-weight estimate for divisor-bounded coefficients under
\[
Q_1^2Q_2<x^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon},
\tag{26}
\]
for a **fixed** nonzero residue `a`.

Write `Q1=x^u,Q2=x^v`. The largest possible total exponent occurs at
\[
2u+v=1,\qquad7u+12v=4,
\]
namely
\[
(u,v)=\left(\frac8{17},\frac1{17}\right),
\qquad u+v=\frac9{17}.
\tag{27}
\]
For a modulus of total exponent `vartheta`, the permitted `Q1` exponent must satisfy
\[
\frac{12\vartheta-4}{5}<u<1-\vartheta,
\tag{28}
\]
which is feasible exactly below `vartheta=9/17` (with theorem epsilon slack). Formally this could address factorable moduli for `eta>8/17`.

But for a balanced semiprime assignment `u=v=vartheta/2`, the second inequality (26) becomes
\[
\frac{19}{2}\vartheta<4,
\quad\text{or}\quad
\vartheta<\frac8{19}<\frac12.
\tag{29}
\]
Thus balanced rough semiprimes fail this bilinear geometry throughout the entire beyond-square-root regime.

Li also obtains selected trilinear product-weight ranges up to total exponent `17/32`, but the prime-distribution theorems are again formulated for fixed nonzero `a`. A statement
\[
\text{for each fixed }a,\;x\to\infty,
\]
with constants/thresholds depending on `a`, does not imply the diagonal statement obtained by setting `a=x=N`. Hence these 2026 advances do not produce a G48 whole-block interval.

---

## 6. Dangerous composite classification and explicit factorization refutations

Let
\[
\vartheta=1-\eta>1/2.
\]
For all sufficiently large `N`, the prime number theorem supplies primes in fixed dyadic intervals around `N^{\vartheta/2}`. Choose
\[
p,r\asymp N^{\vartheta/2},
\qquad d=pr\asymp N^\vartheta.
\tag{30}
\]
Then `d` is squarefree, `mu(d)=+1`, and its divisor exponents are only
\[
0,\quad\vartheta/2,\quad\vartheta.
\tag{31}
\]
Near the central boundary these are approximately `0,1/4,1/2`. In particular there is no divisor near `N^{1/10}`. This explicitly refutes any assertion that every dangerous squarefree composite near `D` has Maynard's convenient `N^{1/10}`-scale divisor.

The obstruction is not confined to exactly balanced factors. More generally, rough semiprimes
\[
d=pr,\qquad p\asymp N^\rho,\qquad r\asymp N^{1-\eta-\rho}
\tag{32}
\]
form a continuum of factor geometries. Some highly unbalanced boxes fall into a structured large-modulus theorem, but no checked theorem covers all `rho`; the balanced neighborhood alone is enough to prevent full-block coverage.

Because the legitimate `g,c` factors in (2) are only polylogarithmic after (8), they cannot create a missing fixed positive-power divisor. Allowing polynomially large `g,c` merely reintroduces a tail that Route011 controls absolutely and does not provide a free structured factorization of the surviving main block.

---

## 7. The `(Lambda*mu)` rewrite: exact balanced core

For squarefree `d`,
\[
-\mu(d)\log d
=(\Lambda*\mu)(d)
=\sum_{pe=d}(\log p)\mu(e),
\tag{33}
\]
where the `Lambda`-supported factor is prime. Substituting into (1) gives schematically
\[
P_H=\sum_{p,e}(\log p)\mu(e)\,\mathcal A_{pe}(N;H),
\qquad \mathcal A_{pe}\ge0,
\tag{34}
\]
with all squarefree and coprimality restrictions retained.

This is not parity breaking:

- `e=1` corresponds to prime `d` and has favorable positive sign;
- `e=r` prime corresponds to semiprime `d=pr` and has negative sign;
- for `d=pr`, the two terms in (33) are exactly
  \[
  -\log p-\log r=-\log d.
  \]

Thus no favorable hidden sign appears after factorization. The semiprime layer becomes the three-variable geometry
\[
(k,p,r)\sim
\left(N^\eta,N^\rho,N^{1-\eta-\rho}\right).
\tag{35}
\]
At `rho=(1-eta)/2` this is (6). Hence the `1/2,1/4,1/4` box is the symmetric limiting point of a **larger rough-semiprime obstruction**, not the complete obstruction itself.

Higher `Omega(d)` layers may expose additional factors and some can be handled by modern structured-modulus results. But the `e`-prime layer is already irreducible under (33), so this rewrite cannot close the parity block.

---

## 8. Hostile one-sided sign audit

Define
\[
A_d(N;H):=
\sum_{\substack{k\in[H,2H)\\dk<N}}
\mu^2(dk)\Lambda(N-dk)\ge0.
\]
Then
\[
P_H=-\sum_d\mu(d)\log d\,A_d.
\tag{36}
\]
Prime `d` has `mu(d)=-1` and is favorable for a lower bound. The elementary deletion
\[
P_H\ge
-\sum_{\substack{d\text{ squarefree}\\\mu(d)=+1}}
\log d\,A_d
\tag{37}
\]
is valid. It is also quantitatively useless at the target scale.

G38's exact finite experiments show why. For instance at `N=300000`, in its large-divisor slice, the separate `Omega(d)` layers divided by `N` were approximately
\[
+1.7405\;(\Omega=1),
\quad-2.8410\;(\Omega=2),
\quad+1.1265\;(\Omega=3),
\quad-0.1080\;(\Omega=4).
\tag{38}
\]
The small signed remainder is produced by large cancellation across parity layers. Keeping only the negative even-parity mass loses a quantity of natural order, hundreds of times the `N/log^2 N` scale in the tested endpoint examples.

Standard Brun-Titchmarsh or upper-bound sieve estimates for the right side of (37) likewise remain at natural order. They do not prove the needed logarithmic-square saving.

Maynard III Theorem 1.3 supplies a **minorant** for the prime indicator. On a dangerous term with negative outer coefficient, replacing the prime indicator by a minorant gives an **upper** bound, not the lower bound required for (36). Thus it cannot justify the hoped-for one-sided shortcut. Modern majorants in Harman-sieve settings have different structured/fixed-residue hypotheses and, even if applicable to a subfamily, do not recover the parity-layer cancellation discarded in (37).

Therefore G48 found no legitimate one-sided inequality that simultaneously exploits prime-`d` positivity and retains enough cancellation to rule out a Route007 negative witness.

---

## 9. Friedlander-Iwaniec asymptotic-sieve interface

G38 already checked the primary Friedlander-Iwaniec *Asymptotic sieve for primes* text. Its decisive bilinear axiom contains a term of the form
\[
\sum_m\left|\sum_n\gamma(n)\mu(mn)a_{mn}\right|
\]
with strong logarithmic saving. For the reflected Goldbach sequence `a_m=Lambda(N-m)`, this asks for cancellation in
\[
\mu(mn)\Lambda(N-mn),
\]
which is exactly the parity-sensitive fixed-target object at issue. The asymptotic sieve therefore supplies a clean interface for a future theorem but does not supply that theorem for this sequence.

The same applies to dispersion after Cauchy: one reaches fixed-target correlations
\[
\sum_k\Lambda(N-d_1k)\Lambda(N-d_2k)
\]
whose useful average must retain the `mu(d_1)mu(d_2)` sign. Unsigned upper bounds lose the required logarithmic-square cancellation.

---

## 10. Theorem-by-theorem mismatch certificate

| Input | Formal modulus reach | `a=N` allowed? | Coefficient/factor hypothesis | G48 verdict |
|---|---:|---|---|---|
| Classical maximal BV / repaired Route011 | `<1/2` with log slack | yes | arbitrary modulus after weighted bookkeeping | proves only high-`H` logarithmic wedge |
| BFI | `4/7` | fixed `a` | well-factorable | residue + support mismatch |
| Maynard II | `3/5` | fixed `a` | triply well-factorable | residue + support mismatch |
| Maynard III Thm 1.1 | `1/2+delta` | **yes, fully uniform** | convenient 2-factor geometry | error (12) far too large |
| Maynard III Thm 1.2 | `1/2+delta`, `delta<1/1000` | **yes** | exact three-box geometry (14)-(15) | structured pieces for `0.499<eta<0.5`; rough top semiprimes survive |
| Maynard III Thm 1.3 | slightly beyond `1/2` | yes | special prime minorant / factor geometry | wrong one-sided direction for negative parity terms |
| Lichtman 2023 Thm 1.7 | `153/256` for large residue | **yes** | triply well-factorable | exact TWF support mismatch |
| Pascadi 2025 Thm 1.3 | `5/8` | fixed `a` in proved theorem | triply well-factorable | residue + support mismatch |
| Runbo Li 2026 bilinear | up to `9/17` geometry | fixed `a` | divisor-bounded product weights + (26) | diagonal mismatch; balanced rough semiprimes also fail geometry |
| Runbo Li 2026 trilinear | selected ranges up to `17/32` | fixed `a` | structured product weights | diagonal + incomplete factor-geometry coverage |
| Friedlander-Iwaniec asymptotic sieve | potentially much deeper | target sequence must satisfy bilinear axiom | parity-sensitive bilinear cancellation | missing axiom is essentially the G48 obstruction |

The entries called “formal reach” are **not claimed G48 intervals** unless all other columns match.

---

## 11. Reproducibility

`factor_geometry.py` and `factor_geometry.txt` under `outputs/G48/` independently reproduce the exponent arithmetic used above. In particular:

- Maynard III: `eta=1/2-delta`, `0<delta<1/1000`, hence (3);
- Lichtman large-residue formal level `153/256`, hence formal `eta>103/256` before the TWF obstruction;
- Runbo Li bilinear extreme `(8/17,1/17)`, total `9/17`, and balanced failure threshold `vartheta<8/19`.

`maynard_thm12_page.png` is a local render of the primary theorem page used to check Theorems 1.1-1.2 visually.

A current primary-literature search on 2026-08-28 rechecked Maynard III, Lichtman 2023, Pascadi 2025, and Runbo Li 2026. I found no newer primary theorem in that search that simultaneously provides:

1. arbitrary/growing residue `a\asymp x`;
2. arbitrary-log-saving error at the needed scale;
3. coverage of the raw Möbius-log / rough-semiprime modulus coefficient beyond `x^{1/2}`.

This is a search result, not a proof that no such theorem exists anywhere.

---

## Final assessment

**No unconditional fixed-power `eta<1/2` interval for the full moderate-`H` Route006 block is obtained.** The largest genuinely new checked positive result is the Maynard-III structured-subfamily strip
\[
0.499<\eta<0.5,
\]
with exact factor hypotheses and exponent slack; it is not one-sided-sufficient because uncovered rough-semiprime discrepancy remains.

The sharp mismatch witness is the dangerous top-scale squarefree semiprime family
\[
d=pr\asymp N^{1-\eta},
\qquad p,r\asymp N^{(1-\eta)/2},
\qquad\mu(d)=+1.
\]
It simultaneously defeats the convenient-factor shortcut, the TWF-support shortcut, and the balanced bilinear-product shortcut. After `-mu log=(Lambda*mu)`, it becomes the fixed-target parity box (6), with `1/2,1/4,1/4` only its central endpoint.

The next genuinely new input would need to do at least one of the following uniformly for every even target `N`:

- prove a large-residue product-weight theorem whose factor geometry covers the rough semiprime continuum, especially the balanced box;
- prove a signed fixed-target Type-II/Friedlander-Iwaniec-style bilinear estimate retaining Möbius parity;
- or give a new one-sided inequality that keeps the cancellation between parity layers instead of deleting the favorable layers.

Until such an input is available, Route011 plus the structured Maynard-III excision is a localization of the barrier, not a proof of Goldbach.
