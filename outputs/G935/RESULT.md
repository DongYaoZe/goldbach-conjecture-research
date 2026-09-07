# G935 RESULT — additive-energy / joint-large-spectrum audit for the M2 semiprime residue variance

Date: 2026-09-01 (+08:00)
Logical session: `s_f05364e2d99e004e491b2ede`

## Verdict

\[
\boxed{\textbf{EXACT JOINT-SPECTRUM REFORMULATION + LARGE-SPECTRUM/ENERGY-INCREMENT OBSTRUCTION; NO M2 CLOSURE.}}
\]

For one fixed hard squarefree level `d`, let

\[
G_d=(\mathbb Z/d\mathbb Z)^\times,
\qquad q=|G_d|=\phi(d),
\]

and let the two physical short-prime packets be

\[
f_i(r)=\sum_{p\equiv r\ (d)} b_i(p),
\qquad
P_i(\chi)=\sum_{r\in G_d}f_i(r)\chi(r)=\sum_p b_i(p)\chi(p).
\]

Their multiplicative convolution

\[
F_d=f_1*_{G_d}f_2
\]

is exactly the semiprime residue function

\[
F_d(r)=\sum_{p_1p_2\equiv r\ (d)}b_1(p_1)b_2(p_2).
\]

The frozen G828/G871/G878 reduction gives the centered variance

\[
V_d
=\sum_{r\in G_d}\left|F_d(r)-\frac{T_1T_2}{q}\right|^2
=\frac1q\sum_{\chi\ne\chi_0}|P_1(\chi)|^2|P_2(\chi)|^2.
\tag{935.1}
\]

The G935 attack asks whether additive-combinatorial energy / large-spectrum ideas can prove the diagonal-strength bound for the actual short prime set. The answer obtained here is:

1. the problem does admit a clean exact additive-energy formulation;
2. after normalization, the desired estimate is exactly a theorem about the **joint overlap of two square-root-scale character spectra**;
3. separate Parseval large-spectrum bounds do not control that overlap;
4. in the symmetric packet case the required joint-tail theorem is, up to dyadic logarithms, simply another formulation of the original centered fourth moment, so the reformulation does not lower the theorem's difficulty;
5. classical high-energy inverse/energy-increment mechanisms are not triggered at the relevant scale: even an `H`-times-diagonal failure of the desired variance is still a vanishing fraction of the maximal multiplicative-energy scale `M^3` for a prime set of cardinality `M`.

Thus no diagonal-strength variance theorem is proved. The sharp successor target is a **joint large-spectrum incidence theorem** at square-root Fourier scale, stated precisely below.

Binary Goldbach remains **OPEN**.

---

## 1. Dependency and chronology gate

The positive structural inputs used here are frozen and hash-valid:

- G828 RESULT SHA-256 `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- G871 RESULT SHA-256 `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`;
- G878 RESULT SHA-256 `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`.

G925 was inspected only after the main G935 derivation. At the G935 dependency check it was **not frozen and had no RESULT.sha256 sidecar**, so it is used only as provisional consistency evidence and never as a positive proof input.

No external theorem is used positively in G935. Therefore there is no new primary-source theorem whose correction/withdrawal status must be imported for a proof step.

The fixed adversarial even target `N` is preserved exactly through the inherited chronology. G828 forms the positive centered variance only after the physical reciprocal phase has been transformed; at that stage the fixed-target unit acts only by a permutation of reduced residues and disappears from (935.1). G935 never reuses the physical Mobius/kappa/root-number signs after positivity has erased them, and introduces no target averaging.

---

## 2. Exact group-energy formulation

Let

\[
T_i=\sum_{r\in G_d}f_i(r)=\sum_p b_i(p).
\tag{935.2}
\]

With multiplicative convolution

\[
(f_1*f_2)(r)=\sum_{xy=r}f_1(x)f_2(y),
\tag{935.3}
\]

we have exactly

\[
F_d=f_1*f_2,
\qquad
\sum_rF_d(r)=T_1T_2.
\tag{935.4}
\]

Expanding the centered norm gives

\[
\boxed{
V_d=\|f_1*f_2\|_2^2-\frac{|T_1T_2|^2}{q}.
}
\tag{935.5}
\]

Equivalently,

\[
\|f_1*f_2\|_2^2
=
\sum_{x_1x_2=y_1y_2}
 f_1(x_1)f_2(x_2)
 \overline{f_1(y_1)f_2(y_2)}.
\tag{935.6}
\]

Thus the G828 variance is literally the multiplicative convolution energy after subtracting the rank-one uniform component.

Fourier transform on the finite abelian group gives

\[
\widehat{f_1*f_2}(\chi)=P_1(\chi)P_2(\chi),
\tag{935.7}
\]

and Plancherel yields (935.1).

**Classification:** exact algebra / inherited frozen identity.

---

## 3. Normalize the two prime spectra

Put

\[
B_i:=\|f_i\|_2^2=\sum_{r\in G_d}|f_i(r)|^2.
\tag{935.8}
\]

On the strict hard cells `P<d`, distinct supported primes cannot coincide modulo `d`, hence

\[
B_i=\sum_p|b_i(p)|^2.
\tag{935.9}
\]

Define the normalized nonnegative spectral energies

\[
X_i(\chi):=\frac{|P_i(\chi)|^2}{B_i}.
\tag{935.10}
\]

Character orthogonality gives exactly

\[
\frac1q\sum_{\chi\ne\chi_0}X_i(\chi)
=1-\frac{|T_i|^2}{qB_i}.
\tag{935.11}
\]

For a bounded nondegenerate prime-indicator localizer,

\[
B_i\asymp \frac P{\log P},
\qquad
|T_i|\ll \frac P{\log P}L^{O(1)},
\]

so

\[
\frac{|T_i|^2}{qB_i}
\ll \frac{P}{d\log P}L^{O(1)}=d^{\beta-1+o(1)}=o(1)
\tag{935.12}
\]

on the M2 strip `beta<1`.

Most importantly,

\[
\boxed{
\frac{V_d}{B_1B_2}
=\frac1q\sum_{\chi\ne\chi_0}X_1(\chi)X_2(\chi).
}
\tag{935.13}
\]

Hence the diagonal-strength target `V_d \ll B_1B_2 L^C` is exactly a bounded/polylogarithmic **same-character covariance** statement for the two normalized spectral-energy profiles.

**Classification:** new exact reformulation.

---

## 4. The precise joint-large-spectrum theorem target

For `t>=1`, define

\[
\mathcal S_i(t)
:=\{\chi\ne\chi_0:X_i(\chi)\ge t\}.
\tag{935.14}
\]

A sufficient theorem for diagonal-strength variance is the following joint incidence estimate:

\[
\boxed{
|\mathcal S_1(t)\cap\mathcal S_2(u)|
\ll
\frac{qL^C}{tu}
\qquad (t,u\ge1),
}
\tag{935.JLS}
\]

uniformly for every hard physical squarefree `d` and every legal physical pair of prime localizers.

To see sufficiency, split the spectrum into

\[
X_i<1,
\qquad
2^j\le X_i<2^{j+1}\quad(j\ge0).
\]

The region where either `X_1<1` or `X_2<1` contributes `O(1)` after normalization by (935.11). On a high-high dyadic box `(j,k)`,

\[
X_1X_2<4\,2^{j+k}
\]

and (935.JLS) gives contribution `O(L^C)` per box. Since the physical trivial maxima satisfy

\[
X_i(\chi)
\le
U_i:=\frac{(\sum_p|b_i(p)|)^2}{B_i},
\tag{935.15}
\]

there are only `O(log U_1 log U_2)=L^{O(1)}` boxes. Therefore

\[
V_d\ll B_1B_2L^{C+O(1)}.
\tag{935.16}
\]

Conversely, if

\[
V_d\le C_*B_1B_2,
\tag{935.17}
\]

then every character in `S_1(t) cap S_2(u)` contributes at least `tu B_1B_2` to the positive sum (935.1), so Markov gives

\[
\boxed{
|\mathcal S_1(t)\cap\mathcal S_2(u)|
\le \frac{qC_*}{tu}.
}
\tag{935.18}
\]

Thus, up to harmless dyadic logarithms, **diagonal centered variance and the joint-tail theorem are equivalent**.

This is the exact additive-combinatorial theorem interface produced by G935.

**Classification:** new proved lemma.

---

## 5. Why separate large-spectrum bounds do not suffice

From (935.11), elementary Markov/Parseval gives separately

\[
|\mathcal S_i(t)|
\le \frac{q}{t}
\left(1-\frac{|T_i|^2}{qB_i}\right)
\le \frac qt.
\tag{935.19}
\]

Therefore the strongest bound obtainable from the two separate estimates alone is

\[
|\mathcal S_1(t)\cap\mathcal S_2(u)|
\le
q\min(t^{-1},u^{-1}).
\tag{935.20}
\]

On a dyadic box this yields normalized contribution at most

\[
2^{j+k}\min(2^{-j},2^{-k})
=
2^{\min(j,k)},
\tag{935.21}
\]

which grows with the threshold and is not summable to a polylogarithmic bound.

So a proof that controls the two prime spectra independently and only intersects them afterwards cannot supply the missing estimate. The gain must come from **same-character anticorrelation / joint incidence**, not from the marginal large-spectrum sizes.

This is a strict algebraic obstruction to the proposed naive large-spectrum route; it is not an impossibility theorem for all additive-combinatorial arguments.

**Classification:** new proved no-go lemma for separate-tail arguments.

---

## 6. Symmetric packets show the reformulation is not easier than the fourth moment

Take `b_1=b_2=b`. Then

\[
X_1=X_2=:X,
\]

and

\[
\frac{V_d}{B^2}
=\frac1q\sum_{\chi\ne\chi_0}X(\chi)^2.
\tag{935.22}
\]

The joint theorem (935.JLS) with `t=u` becomes

\[
\boxed{
|\{\chi\ne\chi_0:X(\chi)\ge t\}|
\ll \frac{qL^C}{t^2}.
}
\tag{935.23}
\]

But (935.23) is exactly the square-tail estimate obtained from a fourth-moment bound by Markov. Conversely, dyadically summing (935.23) gives

\[
\frac1q\sum X(\chi)^2\ll L^{C+O(1)}.
\tag{935.24}
\]

Hence for symmetric physical prime cells the desired additive-combinatorial large-spectrum statement is equivalent, up to logarithms, to the same centered fourth moment already isolated by G878.

Therefore a generic "prove the large spectrum is small" reformulation does **not** evade the M2 fourth-moment theorem; it restates it.

**Classification:** new proved equivalence/no-simplification lemma.

---

## 7. Why square-root-scale spectrum is the difficult scale

For an unweighted prime packet with cardinality

\[
M\asymp P/\log P,
\]

we have `B=M`. The natural diagonal fourth-moment scale is `M^2`. Thus the characters contributing materially have

\[
|P(\chi)|^2\asymp M,
\qquad
|P(\chi)|\asymp \sqrt M.
\tag{935.25}
\]

Relative to the full `l^1` mass `M`, this is only

\[
\frac{|P(\chi)|}{M}\asymp M^{-1/2}.
\tag{935.26}
\]

Accordingly, structural large-spectrum principles that become powerful only when a Fourier coefficient is a fixed or moderately small fraction of the full `l^1` mass are aimed at a much larger Fourier scale than the one controlling G935. At the square-root scale, Parseval permits a positive proportion of the character family to have `X(chi)` of order one.

The finite diagnostics in Section 10 show precisely this behavior: many characters lie at `|P(chi)| >= sqrt(M)` even while the total fourth moment remains of diagonal order.

This explains why an energy-increment argument that merely detects a "large Fourier coefficient" has no automatic stopping criterion yielding (935.JLS).

**Classification:** scale analysis from exact norms; no external theorem invoked positively.

---

## 8. High-energy inverse mechanisms are at the wrong normalization

Consider the symmetric unweighted prime set `A` in one dyadic packet, of size

\[
M\asymp P/\log P.
\]

Its uncentered multiplicative product energy modulo `d` is

\[
E_d(A)
=V_d+\frac{M^4}{q}.
\tag{935.27}
\]

The maximal combinatorial scale for a set of size `M` is `M^3`.

At the desired diagonal variance scale `V_d\asymp M^2`,

\[
\frac{E_d(A)}{M^3}
\ll
\frac1M+\frac Mq
=o(1).
\tag{935.28}
\]

More importantly, even if the centered variance is as bad as the generic `H`-loss scale

\[
V_d\asymp HM^2,
\tag{935.29}
\]

one still has

\[
\frac{E_d(A)}{M^3}
\ll
\frac HM+\frac Mq.
\tag{935.30}
\]

Using

\[
H=\frac{P^2}{d},
\qquad
M\asymp\frac P{\log P},
\]

we obtain

\[
\frac HM\asymp \frac{P\log P}{d}=d^{\beta-1+o(1)}=o(1),
\qquad
\frac Mq\asymp\frac{P}{d\log P}=o(1).
\tag{935.31}
\]

Therefore **both** the desired diagonal regime and an `H`-times-too-large failure regime have energy `o(M^3)`.

So any inverse/energy-increment scheme whose structural branch activates only when the energy is a non-negligible fraction of `M^3` cannot distinguish the two M2 regimes at the needed power resolution. This does not refute more delicate sparse inverse theorems; it pinpoints the normalization they would have to improve.

**Classification:** new proved scale obstruction.

---

## 9. What a successful additive-combinatorial theorem must actually exploit

The preceding lemmas isolate three necessary features.

### 9.1 It must be joint

Marginal estimates

\[
|S_i(t)|\ll q/t
\]

are insufficient. The theorem must gain an additional factor comparable to the second threshold when **the same character is simultaneously large for both physical prime packets**.

### 9.2 It must operate at square-root Fourier scale

The material range begins already at

\[
|P_i(\chi)|\asymp \sqrt{B_i},
\]

not at a fixed fraction of `|T_i|`.

### 9.3 It must be uniform for each adversarial hard squarefree modulus

An average over `d` or over the Goldbach target does not establish the fixed-target M2 theorem. Composite squarefree levels also contain imprimitive character slices, so a theorem for only primitive characters of prime modulus is not by itself the required result.

A sharp successor statement is therefore:

> **M2 joint prime-spectrum incidence theorem.** For every hard physical squarefree level `d`, every legal pair of short prime packets `b_1,b_2`, and all `t,u>=1`, prove
> \[
> |S_1(t)\cap S_2(u)|
> \ll \frac{\phi(d)L^C}{tu}
> \]
> with one fixed legal logarithmic budget `C`; equivalently, prove the integrated form
> \[
> \frac1{\phi(d)}\sum_{\chi\ne\chi_0}
> \frac{|P_1(\chi)|^2}{B_1}
> \frac{|P_2(\chi)|^2}{B_2}
> \ll L^{O(1)}.
> \]

For identical packets this contains the fixed-modulus prime fourth-moment theorem as a special case. A genuinely new proof must therefore exploit arithmetic information about primes in the multiplicative character family rather than only abstract finite-group energy.

---

## 10. Finite diagnostics on the actual short prime set

`CHECKER.py` performs a dependency-free finite experiment for prime moduli `d=1009,2003,4001` at the representative exponent `beta=0.575`. For the unweighted actual prime set in `[P,2P]`, it computes all multiplicative characters by a primitive-root coordinate and evaluates

\[
V_d=\frac1{d-1}\sum_{\chi\ne\chi_0}|P(\chi)|^4.
\]

The observed values are:

| `d` | `P` | prime count `M` | `P^2/d` | `V_d/M^2` | `#(|P(chi)|>=sqrt(M))` | `#(|P(chi)|>=2sqrt(M))` |
|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 53 | 12 | 2.784 | 1.885 | 377 | 11 |
| 2003 | 79 | 16 | 3.116 | 1.903 | 743 | 38 |
| 4001 | 117 | 21 | 3.421 | 1.851 | 1498 | 52 |

No tested character reached `3 sqrt(M)`.

Two qualitative facts are visible:

1. the centered fourth moment is close to a constant multiple of the diagonal scale `M^2` in these small samples;
2. nevertheless the square-root-scale spectrum `|P(chi)|>=sqrt(M)` contains a substantial fraction of all characters.

Thus the finite data support the structural conclusion that the G935 problem is not to prove that the square-root spectrum is tiny; it is to control its **weighted fourth/joint overlap**.

These computations are diagnostics only and prove nothing asymptotically.

---

## 11. Relation to earlier frozen obstructions

G871 and G878 already prove that

\[
V_d
\]

has a genuine diagonal lower floor of order `P^2/log^2 P` on overlapping symmetric packets and that the shifted-product asymptotic must reconstruct a principal term larger by a fixed-power factor.

G935 is compatible with and sharpens that picture in a different coordinate:

- G871/G878: the obstruction is an `O(H)` family of shifted multiplicative product correlations requiring a fixed-power relative asymptotic;
- G935: the same obstruction is the inability of marginal large-spectrum bounds to control the joint square-root-scale spectral overlap.

These are equivalent views of the same positive centered variance, not independent savings that can be multiplied.

The currently unfrozen G925 result provisionally localizes the surviving global M2 logarithmic issue toward the top complementary-divisor collar. G935 does not rely on that claim; it only notes that the fixed-level theorem here is exactly of the type that would be needed on such a hard top shell if that localization survives parent audit.

---

## 12. Claim classification

| Claim | G935 status |
|---|---|
| semiprime residue function is a multiplicative convolution on `G_d` | **proved exact** |
| centered variance equals nonprincipal same-character product moment | **frozen G828/G871/G878 input; re-derived exactly** |
| normalized variance equals average `X_1 X_2` | **NEW PROVED LEMMA** |
| joint-tail bound (935.JLS) implies diagonal variance up to dyadic logs | **NEW PROVED LEMMA** |
| diagonal variance implies corresponding joint-tail bound | **NEW PROVED LEMMA** |
| separate Parseval large-spectrum bounds imply (935.JLS) | **NO; proved insufficient** |
| symmetric joint-tail theorem is easier than the fourth moment | **NO; equivalent up to logs** |
| classical high-energy inverse normalization detects an `H`-loss failure | **NO; both regimes have energy `o(M^3)`** |
| finite actual-prime data are consistent with diagonal scale | **finite diagnostic only** |
| additive-energy approach proves `V_d << P^2/log^B P` uniformly | **OPEN / NOT PROVED** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — remains OPEN** |

---

## 13. Bottom line

The requested additive-combinatorial attack does not produce the missing M2 theorem, but it gives a sharp structural certificate.

The exact target is not merely "small multiplicative energy". After centering and normalization it is

\[
\boxed{
\frac1{\phi(d)}\sum_{\chi\ne\chi_0}X_1(\chi)X_2(\chi)
\ll L^{O(1)},
}
\]

where each marginal has mean about one. Parseval supplies only `1/t` tails for each `X_i`; the M2 theorem requires essentially `1/(tu)` control for their **intersection**. In the symmetric case this is exactly the desired `1/t^2` fourth-moment tail.

Moreover, the physical prime set is so sparse in `G_d` that even an `H`-times-diagonal excess does not create high multiplicative energy relative to `M^3`. Standard energy-increment inverse logic therefore has no automatic structural trigger at the distinction M2 needs.

The successor theorem is consequently a new fixed-modulus, square-root-scale **joint prime-character large-spectrum incidence theorem**, or an arithmetically equivalent fixed-modulus prime fourth-moment theorem. Abstract energy rearrangement alone does not remove the wall.

\[
\boxed{\textbf{G935: SHARP SPECTRAL OBSTRUCTION / SUCCESSOR TARGET. M2 AND BINARY GOLDBACH REMAIN OPEN.}}
\]
