# G878 RESULT — mixed centered character fourth moment for M2

Date: 2026-09-01
Durable child: `goldbach-g878-260901`
Logical session: `s_92fa54891238ae7abc292554`

## Verdict

\[
\boxed{\textbf{EXACT FOURTH-MOMENT / SHIFTED-PRODUCT REDUCTION + DIAGONAL SATURATION; CURRENT TOOLS DO NOT CLOSE IT.}}
\]

Frozen G828 reduces the hard fixed-level M2 spectral packet to the centered semiprime residue variance

\[
V_d
=\frac1{\phi(d)}\sum_{\chi\bmod d\atop\chi\ne\chi_0}
|P_1(\chi)P_2(\chi)|^2,
\qquad
P_i(\chi)=\sum_{p\asymp P}b_i(p)\chi(p),
\tag{0.1}
\]

at the balanced scale

\[
P^2=dH.
\tag{0.2}
\]

G878 retains the two prime factors jointly and proves four precise facts.

1. **Mixed cross-fourth reduces to same-weight fourth moments without splitting the two-prime character.**  By Cauchy in the same character family,
   \[
   V_d(b_1,b_2)
   \le
   \sqrt{M_4^\circ(d;b_1)M_4^\circ(d;b_2)},
   \tag{0.3}
   \]
   where
   \[
   M_4^\circ(d;b)
   :=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}
   \left|\sum_p b(p)\chi(p)\right|^4.
   \tag{0.4}
   \]
   Thus a uniform same-prime-character fourth-moment theorem for the actual physical prime weight class is already sufficient for the mixed G828 variance.

2. **There is an unconditional diagonal-scale lower floor.**  Since the hard levels satisfy `P<d`, character orthogonality gives
   \[
   S_2^\circ(d;b)
   :=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}|P_b(\chi)|^2
   =\sum_p|b(p)|^2-\frac{|T_b|^2}{\phi(d)},
   \qquad T_b=\sum_p b(p).
   \tag{0.5}
   \]
   Cauchy over the `phi(d)-1` nonprincipal characters yields the exact inequality
   \[
   \boxed{
   M_4^\circ(d;b)
   \ge \frac{\phi(d)}{\phi(d)-1}\left(S_2^\circ(d;b)\right)^2.
   }
   \tag{0.6}
   \]
   For a nondegenerate bounded smooth prime-indicator weight,
   \[
   \sum_p|b(p)|^2\asymp \frac P{\log P},
   \qquad
   \frac{|T_b|^2}{\phi(d)}=o\!\left(\frac P{\log P}\right),
   \tag{0.7}
   \]
   because `d/P` is a fixed power on every strict M2 hard cell. Therefore
   \[
   \boxed{
   M_4^\circ(d;b)\gg \frac{P^2}{(\log P)^2}.
   }
   \tag{0.8}
   \]
   So the natural best possible scale is the literal two-prime-density diagonal scale. In particular a theorem `M_4^circ << P^2 L^{-B}` cannot have `B>2+o(1)` in the unweighted prime-indicator normalization. This is a genuine saturation statement, not a limitation of a proof technique.

3. **The centered fourth moment is exactly a short shifted-product asymptotic problem.**  For factorable coefficients put
   \[
   A(p_1,p_2)=b_1(p_1)b_2(p_2),
   \qquad
   T_{12}=\sum_{p_1,p_2}A(p_1,p_2)=T_1T_2.
   \tag{0.9}
   \]
   Multiplicative orthogonality gives
   \[
   \frac1{\phi(d)}\sum_{\chi\bmod d}|P_1(\chi)P_2(\chi)|^2
   =\sum_{p_1p_2\equiv q_1q_2\ (d)}
     A(p_1,p_2)\overline{A(q_1,q_2)}.
   \tag{0.10}
   \]
   Because every product is `asymp P^2`, write uniquely
   \[
   p_1p_2-q_1q_2=kd,
   \qquad |k|\ll \frac{P^2}{d}=H.
   \tag{0.11}
   \]
   If `E_k` denotes the corresponding weighted exact-equality sum, then
   \[
   \boxed{
   V_d=\sum_{|k|\ll H}E_k-\frac{|T_{12}|^2}{\phi(d)}.
   }
   \tag{0.12}
   \]
   Unique factorization of two primes shows
   \[
   E_0\ll
   \left(\sum_p|b_1(p)|^2\right)
   \left(\sum_p|b_2(p)|^2\right)
   +\left|\sum_p b_1(p)\overline{b_2(p)}\right|^2
   \ll \frac{P^2}{(\log P)^2}L^{O(1)}.
   \tag{0.13}
   \]
   Hence proving
   \[
   V_d\ll P^2L^{-B}
   \tag{0.14}
   \]
   is equivalent to proving the aggregate nonzero-shift asymptotic
   \[
   \boxed{
   \sum_{0<|k|\ll H}E_k
   =\frac{|T_{12}|^2}{\phi(d)}-E_0
   +O(P^2L^{-B}).
   }
   \tag{0.15}
   \]
   For prime-indicator normalization the principal term has size
   \[
   \frac{|T_{12}|^2}{\phi(d)}
   \asymp \frac{P^4}{d(\log P)^4}
   =\frac{P^2H}{(\log P)^4}.
   \tag{0.16}
   \]
   Consequently (0.15) requires relative accuracy
   \[
   \boxed{
   \frac{L^{4-B+O(1)}}{H}
   }
   \tag{0.17}
   \]
   against the main nonzero-shift mass. At the natural diagonal target `B=2`, this is `L^{2+O(1)}/H`. Since `H` is a fixed power in M2, a merely logarithmic centered saving corresponds to a fixed-power relative asymptotic for the uncentered shifted-product family.

4. **Ordinary positive large sieve loses exactly the missing material factor `H`.**  Let
   \[
   c_n=\sum_{p_1p_2=n}b_1(p_1)b_2(p_2).
   \tag{0.18}
   \]
   Its support has length `N_c\ll P^2`, and prime unique factorization gives
   \[
   \sum_n|c_n|^2\ll \frac{P^2}{(\log P)^2}L^{O(1)}.
   \tag{0.19}
   \]
   The fixed-modulus multiplicative large sieve / character mean-value inequality therefore gives
   \[
   \frac1{\phi(d)}\sum_{\chi\bmod d}
   \left|\sum_n c_n\chi(n)\right|^2
   \ll
   \left(1+\frac{P^2}{d}\right)
   \frac{P^2}{(\log P)^2}L^{O(1)}
   \asymp
   \boxed{H\frac{P^2}{(\log P)^2}L^{O(1)}}.
   \tag{0.20}
   \]
   Thus the generic large sieve is larger than the diagonal centered scale by exactly the material factor `H`. Removing the principal character after this positive estimate does not repair the loss because the principal contribution itself is power-larger than the desired centered variance.

No current source-legal theorem was found that proves (0.14) uniformly for every fixed hard squarefree `d` and the actual smooth prime weights in the M2 range. Spectral reciprocity by itself is only another basis change after G828's exact spectralization; without a theorem evaluating the restricted prime shifted-product family or preserving the live cross-level sign before positivity, it does not reduce the centered norm.

Therefore the strongest safe conclusion is

\[
\boxed{\textbf{THE M2 FOURTH-MOMENT TARGET IS SHARP AT }P^2/\log^2P\textbf{, BUT ITS REQUIRED UPPER BOUND REMAINS OPEN.}}
\]

M2 remains **OPEN**. Binary Goldbach remains **OPEN**.

---

## 1. Dependency gate and chronology

The task explicitly warned that G824 and G830 were unfinished at Wave35 dispatch.

At the G878 dependency gate:

- `outputs/G824/RESULT.md` had become read-only and hash-valid with SHA-256
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.
  It was therefore eligible project evidence, but **no external theorem from G824 is needed positively in G878**.
- `outputs/G830/RESULT.md` still had no final matching `RESULT.sha256`; G830 was not used positively. A separately frozen blind snapshot does not promote its unfinished final RESULT.
- G828 is frozen/hash-valid with RESULT SHA-256
  `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`.
- G844 is frozen/hash-valid with RESULT SHA-256
  `1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94`.

After the independent G878 derivation was already obtained, unfinished sibling G869 was read only as **provisional consistency evidence**. Its absence of final freeze/hash at that point means none of its statements is used positively here. It independently localizes a missing-log obstruction in the Parseval coordinate, consistent with the fourth-moment obstruction found here.

No target averaging is introduced anywhere.

---

## 2. Exact mixed character formulation

For a hard squarefree level `d`, all physical primes in the strict M2 cell are units modulo `d`. Define

\[
P_i(\chi)=\sum_{p\asymp P}b_i(p)\chi(p),
\qquad
T_i=P_i(\chi_0)=\sum_p b_i(p).
\tag{2.1}
\]

G828 proves by multiplicative Plancherel that the centered semiprime residue variance is exactly

\[
V_d(b_1,b_2)
=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}|P_1(\chi)|^2|P_2(\chi)|^2.
\tag{2.2}
\]

This is already centered at the character level. No principal term should be put back and then bounded positively.

Define the self moments

\[
M_4^\circ(d;b_i)
=\frac1{\phi(d)}\sum_{\chi\ne\chi_0}|P_i(\chi)|^4.
\tag{2.3}
\]

Cauchy in `chi` gives (0.3). This is the cleanest reduction of the mixed problem: **one does not split the two prime variables inside a character**; one only uses the positive same-character fourth moments after all physical linear signs relevant to the G828 transform have already been consumed according to their certified chronology.

If `b_1=b_2`, (2.2) is exactly the same-weight nonprincipal fourth moment.

---

## 3. New diagonal lower bound from the exact second moment

Because `P<d`, two distinct primes in the physical interval cannot be congruent modulo `d`. Therefore ordinary character orthogonality gives

\[
\frac1{\phi(d)}\sum_{\chi\bmod d}|P_b(\chi)|^2
=\sum_p|b(p)|^2.
\tag{3.1}
\]

Subtracting the principal character proves (0.5).

Now apply Cauchy to the nonnegative numbers `|P_b(chi)|^2` over the `phi(d)-1` nonprincipal characters:

\[
\left(\sum_{\chi\ne\chi_0}|P_b(\chi)|^2\right)^2
\le
(\phi(d)-1)
\sum_{\chi\ne\chi_0}|P_b(\chi)|^4.
\tag{3.2}
\]

After dividing by `phi(d)^2`, one obtains exactly (0.6).

For the physical prime-indicator normalization, the support cardinality and squared norm are both `asymp P/log P` up to the fixed smooth/localizer tensor budget. Since

\[
\frac{|T_b|^2/\phi(d)}{\sum|b|^2}
\ll \frac{P}{d\log P}L^{O(1)}=Q^{\beta-1+o(1)},
\tag{3.3}
\]

the principal correction in the second moment is power-small. This proves the lower floor (0.8).

This has an important interpretation. A desired theorem

\[
M_4^\circ(d;b)\ll P^2L^{-B}
\]

has only about two available prime-density logarithms before it reaches a genuine diagonal barrier. The natural target is therefore not an arbitrary-log theorem; it is a **diagonal-strength fourth moment with at most a fixed amount of logarithmic slack**.

---

## 4. Exact multiplicative-energy and shifted-product form

Expand the all-character mixed moment:

\[
\begin{aligned}
M_{12}^{\rm all}
&:=\frac1{\phi(d)}\sum_{\chi\bmod d}|P_1(\chi)P_2(\chi)|^2\\
&=\sum_{p_1,p_2,q_1,q_2}
 b_1(p_1)b_2(p_2)
 \overline{b_1(q_1)b_2(q_2)}
 1_{p_1p_2\equiv q_1q_2\ (d)}.
\end{aligned}
\tag{4.1}
\]

The centered moment is

\[
V_d=M_{12}^{\rm all}-\frac{|T_1T_2|^2}{\phi(d)}.
\tag{4.2}
\]

For primes in one dyadic interval, the product difference has absolute value `O(P^2)`. Hence every congruent quadruple lies on exactly one integer hypersurface

\[
p_1p_2-q_1q_2=kd,
\qquad |k|\ll H.
\tag{4.3}
\]

This proves (0.12) exactly.

On the zero shift, prime unique factorization says that the unordered multisets `{p_1,p_2}` and `{q_1,q_2}` coincide. Therefore there are only the direct and swapped pairings. This proves (0.13); no divisor-function loss larger than fixed logarithms is needed.

For nonnegative prime indicators, `E_k` is literally a count. For the actual smooth complex physical coefficients, (0.15) remains an exact signed weighted asymptotic target; one must not replace each `E_k` by its absolute value unless a theorem already supplies the needed gain.

The key scale mismatch is (0.16): the principal all-character contribution is larger than the expected centered diagonal variance by roughly

\[
\frac{H}{(\log P)^2}.
\tag{4.4}
\]

Hence proving the centered estimate by first evaluating the uncentered multiplicative energy requires the short family of `O(H)` nonzero shifts to reproduce the principal main term with fixed-power relative precision.

---

## 5. Ordinary multiplicative large sieve: exact `H` loss

Group the two primes by their integer product:

\[
c_n=\sum_{p_1p_2=n}b_1(p_1)b_2(p_2).
\tag{5.1}
\]

Then

\[
P_1(\chi)P_2(\chi)=\sum_n c_n\chi(n).
\tag{5.2}
\]

The support is contained in an interval of length `O(P^2)`. The standard fixed-modulus character mean-value inequality gives

\[
\sum_{\chi\bmod d}\left|\sum_n c_n\chi(n)\right|^2
\ll (P^2+\phi(d))\sum_n|c_n|^2.
\tag{5.3}
\]

Prime unique factorization bounds the integer product multiplicity by two, so

\[
\sum_n|c_n|^2
\ll
\left(\sum_p|b_1(p)|^2\right)
\left(\sum_p|b_2(p)|^2\right)L^{O(1)}
\ll \frac{P^2}{(\log P)^2}L^{O(1)}.
\tag{5.4}
\]

Dividing by `phi(d)` and using `P^2/d=H` proves (0.20).

Thus the generic multiplicative large sieve sees the semiprime Dirichlet polynomial as having ambient length `P^2`; the excess of this length over the modulus is exactly `H`. This is the same missing material factor that motivated the G828 spectral step. The character fourth-moment coordinate does not erase it by itself.

A one-factor `L^infinity x L^2` variant is also unrealistic. Exact second moment gives average `|P_2(chi)|^2` of size `P/log P`; to force a diagonal-strength mixed fourth moment by a uniform bound on `P_1(chi)` would require essentially square-root cancellation

\[
|P_1(\chi)|\ll P^{1/2}L^{O(1)}
\quad\text{for every nonprincipal }\chi,
\tag{5.5}
\]

which is far stronger than the pointwise input available in the present short-prime range. The fourth-moment problem must therefore exploit the distribution of character values, not only a pointwise maximum.

---

## 6. Multiplicative large-value / transference comparison

A current primary source was checked for a possible character-large-value shortcut:

Kaisa Matomäki and Joni Teräväinen, *Products of primes in arithmetic progressions*, arXiv:2301.07679v3.

The cached primary text is

`outputs/G450/sources/matomaki_teravainen_products_primes_2301.07679.txt`.

Direct checks:

- Lemma 3.6 is the ordinary character mean-value theorem.
- Lemma 3.8 gives Halász–Montgomery-type large-value bounds for rough-supported coefficient sequences; its first form contains a `q^{1/2+2epsilon}R` term.
- Proposition 5.2, the main multiplicative transference conclusion, assumes the prime length `N>=q^{2/3+kappa}`.

The current arXiv record was rechecked on 2026-09-01 and still lists this paper; no withdrawal or correction changing these statements was found.

For M2,

\[
P=d^{\beta+o(1)},
\qquad \frac47<\beta<\frac7{12}<\frac23.
\tag{6.1}
\]

Therefore Proposition 5.2 is outside the required length range. Using Lemma 3.8(i) directly as a fourth-moment large-value bound also does not reach (0.8): the `d^{1/2}R` term leaves a fixed-power ambient loss before the diagonal scale. G878 consequently does **not** import a positive fourth-moment theorem from this source.

This source comparison is negative/range-diagnostic only; no theorem from it is needed for the proved identities and lower bound in G878.

---

## 7. Spectral reciprocity comparison

G828 has already applied an exact finite Kloosterman completion followed by level-`d` Kuznetsov while retaining the `h` family, obtaining

\[
|\mathcal T_d^\circ(C)|
\ll L^{O(1)}\sqrt{dH\,V_d}.
\tag{7.1}
\]

Thus the remaining object after that spectral step is precisely the character variance studied here.

A second formal Fourier/Kuznetsov/relative-trace change of basis does not reduce `V_d` merely by being spectral: multiplicative Plancherel (4.1) is already unitary. Frozen G844 gives an analogous warning in the additive Kloosterman coordinate: after centering, the complete Kloosterman matrix retains a flat nonzero singular spectrum and no generic operator-norm gap.

Therefore a useful spectral reciprocity theorem would have to contribute genuinely new arithmetic content, for example:

1. an asymptotic for the aggregate shifted-product family (0.15) with error `O(P^2L^{-B})`; or
2. a cross-level relative trace that retains the physical Möbius/root-number/one-count coefficient until after summing the hard levels and gains before positivity.

A modulus-by-modulus absolute spectral bound that does neither is only a recoding of the same positive norm.

---

## 8. Sharp successor theorem

The cleanest same-prime-character successor is:

### Prime-weighted centered fourth-moment theorem

For every fixed adversarial target `N`, every hard squarefree M2 level `d`, and every actual physical bounded smooth prime weight `b` in the admissible tensor class,

\[
\boxed{
\frac1{\phi(d)}\sum_{\chi\ne\chi_0}
\left|\sum_{p\asymp P}b(p)\chi(p)\right|^4
\ll P^2L^{-B}
}
\tag{8.1}
\]

for some fixed `B>0`, uniformly at `P^2=dH`.

By (0.3), this implies the corresponding mixed theorem for `b_1,b_2`. The lower bound (0.8) shows that in prime-indicator normalization the natural ceiling is `B<=2+o(1)`; diagonal strength is `B=2`.

Equivalently, one may prove directly the two-prime shifted asymptotic (0.15). This is an **ACZ-type prime-weighted theorem**, but no classical complete-interval multiplicative-energy theorem may be substituted for it unless its prime weights, fixed squarefree modulus range, and required error are checked literally.

A potentially weaker alternative is the signed cross-level theorem already suggested by G828, because it may exploit a physical sign discarded by every per-level positive fourth moment.

---

## 9. Diagnostic checker

`outputs/G878/checker.py` verifies on finite prime moduli and finite prime intervals:

1. multiplicative character orthogonality against the residue-variance formula;
2. the all-character energy / nonprincipal centered identity;
3. the shifted-product decomposition `p1 p2-q1 q2=k d`;
4. the exact second-moment identity when the prime interval has length `<d`;
5. the Cauchy diagonal lower bound (0.6);
6. the direct/swapped description of the zero-shift integer energy.

These finite checks are diagnostic only.

---

## 10. Claim ledger

| Claim | G878 status |
|---|---|
| G828 `V_d` character identity | frozen inherited input |
| mixed cross-fourth `<=` geometric mean of self fourth moments | **proved lemma** |
| exact nonprincipal second moment for `P<d` | **proved lemma** |
| fourth-moment lower floor (0.6) | **proved lemma** |
| physical prime diagonal scale `M_4^circ >> P^2/log^2 P` | **proved scale consequence under nondegenerate prime weight** |
| exponent ceiling `B<=2+o(1)` for prime-indicator normalization | **proved consequence** |
| shifted-product decomposition with `|k|=O(H)` | **proved exact identity** |
| zero-shift energy is direct/swapped prime diagonal | **proved lemma** |
| relative accuracy required for uncentered shifted asymptotic | **proved scale consequence** |
| ordinary multiplicative large sieve loses factor `H` | **proved theorem-ledger no-go** |
| Matomäki–Teräväinen transference closes M2 fourth moment | **NO; length range starts above M2 for the cited proposition** |
| formal second spectral reciprocity alone closes variance | **NO; no norm gain without new arithmetic theorem** |
| fixed `B>0` upper bound (8.1) | **OPEN** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — remains OPEN** |

---

## Bottom line

G878 makes the G828 variance obstruction more rigid.

The desired centered semiprime variance is not merely “some fourth moment”: it is a same-character prime fourth/cross-fourth moment whose **best natural scale is forced from below** by the exact nonprincipal second moment. That scale is

\[
\boxed{P^2/(\log P)^2}.
\]

At the same time, the ordinary multiplicative large sieve gives only

\[
\boxed{H\,P^2/(\log P)^2},
\]

so it loses exactly the balanced material factor `H=P^2/d`.

In the equivalent shifted-product coordinate, the same issue becomes an aggregate `O(H)`-shift asymptotic whose main term is power-larger than the centered variance and must therefore be reproduced with relative error about `H^{-1}` up to logarithms.

That is the genuine remaining theorem: a **prime-weighted, centered, diagonal-strength multiplicative-energy/fourth-moment theorem**, or a signed cross-level substitute proved before positivity.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
