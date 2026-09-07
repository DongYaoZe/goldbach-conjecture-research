# G923 RESULT ? exact reciprocity removes the old Type-I representation, but every audited replacement remains pre-4/7

Date: 2026-09-01

Durable child: `goldbach-g923-260901`

Logical session: `s_26e0fef8e8af0b48cc247f11`

## Executive verdict

G923 finds a clean exact algebraic reorientation of the U1 equality terminal giant-prime atom, but it does **not** certify any nonempty interval with `beta>4/7`.

The exact gain is the reciprocity identity

\[
 e_n(-Nh\overline q)\,e\!\left(\frac{Nh}{nq}\right)
 =e_q(Nh\overline n),
 \qquad q=rp,
\tag{923.1}
\]

so the Archimedean reciprocity partner already present in the physical packet cancels **exactly** with the correction produced by additive reciprocity. Thus the old orientation

\[
\text{hard prime }n\text{ as modulus, giant prime }p\text{ Vaughan-decomposed}
\]

can be replaced, on the terminal atom, by the pure reciprocal-prime orientation

\[
\text{physical }q=rp\asymp N^{1/2}\text{ as modulus, hard prime }n\asymp N^\beta\text{ as reciprocal variable}.
\]

This is a genuine bypass of the old G721 Type-I formula `7 beta/2 - 1 + eta`. However, a fresh source-level audit shows that the replacement does not reach `beta=4/7`:

1. Irving's printed fixed-numerator prime theorem is already supercritical before `4/7`.
2. Reopening the hard prime by Vaughan and using Irving's arbitrary `k` Type-II lemma gives a sharper structural no-go: the Type-I cutoff requires `u<1/4`, while the best Type-II lower-edge requirement is `u>4 beta-2`. Compatibility forces
   \[
   \boxed{\beta<9/16},
   \]
   hence there is no overlap at all with `beta>4/7`.
3. A direct coherent Bettin--Chandee trilinear attachment using the physical `h` average is even more supercritical: its two restored powers are
   \[
   E_{BC,1}=\frac12+\frac{19\beta}{20},
   \qquad
   E_{BC,2}=\frac7{16}+\beta,
   \]
   and both exceed `1` already at `beta=4/7`.
4. Shen's 2026 short-incomplete results do not attach: the composite physical modulus has a giant prime factor of size between `q^(2/3)` and `q^(5/7)`, violating the smooth-factor hypothesis of Shen I, while the prime-variable Bourgain/Shen-II results require prime modulus.
5. Blomer--Pascadi 2026 remains a plausible **successor mechanism**, but it bounds complete Kloosterman sums. No source theorem currently supplies the coherent conversion from the exact prime-reciprocal packet (923.1) to its complete-Kloosterman interface without introducing a `q`-dependent prime Fourier/support family and losing the physical one-count structure.

Therefore the certified post-`4/7` range produced by G923 is

\[
\boxed{\textbf{EMPTY}.}
\tag{923.2}
\]

This is a theorem-interface obstruction for the audited architectures, not a proof that every possible future method must fail.

Binary Goldbach remains **OPEN**.

---

## 1. Fixed-target physical scales and certified project input

Work at one fixed adversarial sufficiently large even target `N`. No target average is used.

Use the maintained U1 equality scales

\[
Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=P/Q_0=N^{\beta-1/2},
\tag{923.3}
\]

\[
R=H^2=N^\lambda,
\qquad \lambda=2\beta-1,
\tag{923.4}
\]

\[
G=Q_0/R=N^\nu,
\qquad \nu=\frac32-2\beta,
\qquad \lambda+\nu=\frac12.
\tag{923.5}
\]

The intended hostile strip is

\[
\frac47<\beta<\frac7{12}.
\tag{923.6}
\]

The exact unrestricted squarefree `Omega(r)=7` strict-interior component below `4/7` is already promoted by frozen G912; G923 only investigates what happens after crossing the `4/7` Type-I wall.

Frozen project inputs used here are:

- G721, the original prescribed-J=7 giant-prime Vaughan bridge;
- G773, the primary-source post-`4/7` theorem sweep;
- G774, the exact second-opening audit showing a terminal giant-prime atom survives finite convolution reopening;
- G815/G817, equality-specific coefficient/interface and endpoint ledgers;
- G912, the frozen unrestricted `Omega(r)=7` strict-interior promotion.

No unfinalized sibling result is used positively.

---

## 2. Exact terminal atom before reciprocity

After the equality-specific one-copy repair, the nonprincipal physical atom may be written schematically as

\[
\frac1H\sum_h c_h
\sum_{n\asymp P}\Lambda(n)
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G\atop p\ {
m prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right),
\tag{923.7}
\]

with the exact one-count residual convention and the physical sign chronology inherited from G912. Smooth/projective coefficient separation is performed before any theorem call; no sign is reused after positivity.

Put

\[
q=rp\asymp Q_0.
\tag{923.8}
\]

In the entire strip (923.6),

\[
\nu-\lambda=\frac52-4\beta>0,
\tag{923.9}
\]

so `p` is larger than the whole residual `r`, not merely larger than each residual prime. Hence the giant prime is uniquely recoverable from the physical factor state and the map from the deterministic pair `(r,p)` to the physical product `q=rp` preserves one-count. No divisor selector is introduced by (923.8).

The principal-centering correction is already fixed-power small in the G912/G721 ledger and is not the obstruction studied here.

---

## 3. Exact additive reciprocity cancels the Archimedean partner

For coprime positive integers `n,q`, additive reciprocity gives

\[
\frac{\overline q}{n}+\frac{\overline n}{q}
\equiv \frac1{nq}\pmod 1.
\tag{923.10}
\]

Multiplying by `-Nh` and exponentiating,

\[
 e_n(-Nh\overline q)
 =e_q(Nh\overline n)
  e\!\left(-\frac{Nh}{nq}\right).
\tag{923.11}
\]

But the physical packet (923.7) already contains

\[
 e\!\left(+\frac{Nh}{nq}\right).
\]

Therefore the two Archimedean factors cancel identically and one obtains the pure phase

\[
\boxed{
 e_n(-Nh\overline q)
 e\!\left(\frac{Nh}{nq}\right)
 =e_q(Nh\overline n).
}
\tag{923.12}
\]

This is the main exact algebraic finding of G923. It is stronger than merely saying that the reciprocity correction is smooth: there is no correction left to estimate.

After the already-certified one-copy coefficient separation, the terminal atom is consequently reduced to a structured version of

\[
\boxed{
\frac1H\sum_{h\asymp H} c_h
\sum_{q\asymp Q_0} b_q
\sum_{n\asymp P}\Lambda(n)
 e_q(Nh\overline n).
}
\tag{923.13}
\]

For the negative theorem tests below, we deliberately grant the most favorable bounded/separated coefficient interface. Any residual coefficient complication can only make a positive attachment harder; it is not used to manufacture the no-go exponents.

---

## 4. Direct Irving fixed-numerator prime theorem still stops before 4/7

The cached primary Irving TeX, SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`,

was read directly. Its fixed-numerator Theorem 2 states, in the notation `x=P`, `Q=Q_0`,

\[
\sum_{q\asymp Q}|S_q(a;x)|
\ll_\epsilon
\left(1+\frac{a}{xQ}\right)^{1/2}
\left(Q^{1/2}x^{11/8}+Q^{7/6}x^{2/3}\right)
(aQ)^\epsilon.
\tag{923.14}
\]

Here `a=Nh` and material `h\asymp H`, so

\[
\frac{a}{xQ_0}
\asymp
\frac{NH}{PQ_0}=1.
\tag{923.15}
\]

The two powers of the global target `N` are therefore

\[
E_{I,1}=\frac14+\frac{11\beta}{8},
\qquad
E_{I,2}=\frac7{12}+\frac{2\beta}{3}.
\tag{923.16}
\]

The first requires

\[
\beta<\frac6{11}=0.54545\ldots,
\tag{923.17}
\]

already below `9/16` and hence far below `4/7`.

Irving's max-numerator Theorem 1 is not enough either. Its three global powers are

\[
\frac58+\frac{5\beta}{8},
\qquad
\frac12+\frac{9\beta}{10},
\qquad
\frac7{12}+\frac{13\beta}{18}.
\tag{923.18}
\]

The middle term forces

\[
\beta<\frac59<\frac9{16}<\frac47.
\tag{923.19}
\]

Thus neither printed prime theorem gives the requested post-`4/7` interval.

---

## 5. Full arbitrary-k Irving replay: the exact cutoff incompatibility is beta<9/16

One might hope that the printed prime theorems are not optimized for our scale and that Irving's arbitrary higher-moment Type-II lemma can do better. G923 therefore replays the Vaughan reduction directly from the primary lemma instead of relying on the packaged theorem.

Let

\[
U=N^u
\tag{923.20}
\]

be the Vaughan cutoff for the hard prime `n\asymp P` after the exact reciprocity (923.12).

### 5.1 Type I

Irving's Type-I lemma is

\[
\sum_{q\asymp Q_0}|W_{a,q}|
\ll (LM+Q_0^{3/2}L)(aQ_0)^\epsilon.
\tag{923.21}
\]

For a Type-I cell, `LM\asymp P` and the short factor satisfies `L\le U`. The dangerous term has global exponent

\[
\frac34+u.
\tag{923.22}
\]

A fixed-power saving against the physical `N` scale therefore requires

\[
\boxed{u<\frac14.}
\tag{923.23}
\]

### 5.2 Type II, arbitrary k

Irving's arbitrary-`k` Type-II lemma is

\[
\sum_{q\asymp Q_0}\max_{(a,q)=1}|W_{a,q}|
\ll
Q_0\left(
Q_0^{1/(2k)}L^{(2k-1)/(2k)}M^{1/2}
+L^{(2k-1)/(2k)}M
\right)Q_0^\epsilon.
\tag{923.24}
\]

Write

\[
L=N^\ell,
\qquad M=N^{\beta-\ell},
\qquad \ell\le\frac\beta2
\tag{923.25}
\]

using the shorter orientation. The second term in (923.24) has global exponent

\[
E_{II,2}(k,\ell)
=\frac12+\beta-\frac{\ell}{2k}.
\tag{923.26}
\]

For a fixed-power saving it is necessary that

\[
\ell>2k\left(\beta-\frac12\right).
\tag{923.27}
\]

Since the Type-II range starts at the Vaughan cutoff, every Type-II cell can only be covered if

\[
u>2k\left(\beta-\frac12\right).
\tag{923.28}
\]

For `k\ge2`, the most favorable choice is `k=2`, giving

\[
\boxed{u>4\beta-2.}
\tag{923.29}
\]

Combining (923.23) and (923.29) gives the necessary compatibility condition

\[
4\beta-2<\frac14,
\]

or

\[
\boxed{\beta<\frac9{16}.}
\tag{923.30}
\]

This is already strictly below `4/7`.

At the desired frontier itself,

\[
4\left(\frac47\right)-2=\frac27,
\qquad
\frac27-\frac14=\frac1{28}>0,
\tag{923.31}
\]

so the Type-II lower edge and Type-I upper edge are separated by a genuine fixed-power gap.

Higher `k` only increases the right side of (923.28), so no higher Irving moment can repair this incompatibility.

For completeness, at `k=2` the first Type-II term gives

\[
E_{II,1}
=\frac58+\frac\beta2+\frac\ell4,
\tag{923.32}
\]

hence also requires

\[
\ell<\frac32-2\beta.
\tag{923.33}
\]

That upper condition is not the binding obstruction at `4/7`; the fatal conflict is already (923.23) versus (923.29).

Thus the exact reciprocity transformation does not merely replace the old `4/7` Type-I exponent by a slightly better Irving ledger. The complete reciprocal-prime Vaughan/Irving architecture has **no overlap whatsoever** with the requested `beta>4/7` region.

---

## 6. Why a second finite convolution opening does not remove the terminal prime

Frozen G774 independently opened the giant-prime logarithm a second time and found the exact identity

\[
\Lambda
=\Lambda_{\le V}
+\mu_{\le U}*\Lambda_{>V}*1
+\mu_{>U}*\Lambda_{>V}*1,
\tag{923.34}
\]

whose last two terms recombine to

\[
\mu*\Lambda_{>V}*1=\Lambda_{>V}.
\tag{923.35}
\]

For an actual prime, the terminal factorization is literally the one-point atom `d=1,a=p,b=1`. Therefore a finite exact Vaughan/Heath--Brown reopening can redistribute the nonterminal pieces but cannot simply delete the original prime packet. G923's reciprocal-prime obstruction must therefore be addressed by a genuinely different theorem or by a coherent cancellation before terminal positivity, not by repeating the same finite convolution tautology.

---

## 7. Direct Bettin--Chandee with the physical h-average also fails

The Bettin--Chandee primary source

`literature/bettin_chandee_1502.00769_source`,

SHA-256

`2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`,

was read directly. Its trilinear theorem bounds

\[
\sum_{a\asymp A}\sum_{m\asymp M}\sum_{n\asymp N_1}
\nu_a\alpha_m\beta_n
 e\!\left(\vartheta\frac{a\overline m}{n}\right)
\tag{923.36}
\]

by the product of the three `L^2` norms times

\[
\left(1+\frac{|\vartheta|A}{MN_1}\right)^{1/2}
\left[
(AMN_1)^{7/20}(M+N_1)^{1/4}
+(AMN_1)^{3/8}(AN_1+AM)^{1/8}
\right]N^{o(1)}.
\tag{923.37}
\]

The exact reciprocal packet (923.13) has the literal favorable orientation

\[
A=H=N^{\beta-1/2},
\qquad M=P=N^\beta,
\qquad N_1=Q_0=N^{1/2},
\qquad \vartheta=N.
\tag{923.38}
\]

The conductor ratio is exactly constant at power scale:

\[
\frac{|\vartheta|A}{MN_1}
=\frac{NH}{PQ_0}=1.
\tag{923.39}
\]

Even granting ideal theorem-facing separability, the project-certified power-scale norm bounds give `||c||_2 << H^(1/2)`, hard-prime norm `<< P^(1/2) N^o(1)`, and physical one-count modulus norm `<< Q_0^(1/2) N^o(1)`. Their product has exponent `beta`; the physical prefactor `H^{-1}` removes `beta-1/2`, leaving exponent `1/2` before the bracket. No unproved extra sparsity is credited.

Because `M=P>Q_0=N_1`, the first bracket term has exponent

\[
\frac7{20}(2\beta)+\frac\beta4
=\frac{19\beta}{20}.
\tag{923.40}
\]

Thus

\[
\boxed{E_{BC,1}=\frac12+\frac{19\beta}{20}.}
\tag{923.41}
\]

The second bracket term has exponent

\[
\frac{3\beta}{4}
+\frac18\left(2\beta-\frac12\right)
=\beta-\frac1{16},
\tag{923.42}
\]

so

\[
\boxed{E_{BC,2}=\frac7{16}+\beta.}
\tag{923.43}
\]

The two thresholds are

\[
\beta<\frac{10}{19},
\qquad
\beta<\frac9{16}.
\tag{923.44}
\]

At `beta=4/7`,

\[
E_{BC,1}=\frac{73}{70}>1,
\qquad
E_{BC,2}=\frac{113}{112}>1.
\tag{923.45}
\]

Hence even the especially natural joint `h x hard-prime x physical-modulus` Bettin--Chandee attachment fails by a fixed power at the desired frontier.

If `h` is frozen before the theorem, the first threshold drops further to `23/44`; joint treatment of `h` is therefore the more favorable test, but still insufficient.

---

## 8. Wright 2026 is current but not a literal rescue

Thomas Wright's *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions* was checked both in the local primary archive

`literature/wright_2604.25177_source`, SHA-256

`dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`,

and against the current arXiv record on 2026-09-01. The current record is v2, revised 2026-08-07; no withdrawal marker is present.

Wright's new theorem is designed for a denominator with a **fixed factor** `R`. In the physical packet the attractive identification is the residual factor

\[
R_{\rm Wright}=r\asymp N^\lambda,
\]

with the giant prime supplying the remaining denominator. But `r` is a full physical one-count family, not a fixed parameter. The theorem has no printed cancellation over that `R` family. Moreover, its displayed bound explicitly contains positive `R` and conductor costs. Restoring all physical residuals by triangle is therefore not a legal post-`4/7` promotion.

G923 does not turn this interface mismatch into an impossibility theorem for every future use of Wright; it records that the current fixed-`R` theorem is not a drop-in replacement for (923.13).

---

## 9. Shen 2026 short-incomplete mechanisms do not match the physical modulus

Qixiang Shen's *A problem of D. H. Lehmer in short intervals. I*, arXiv:2607.07710, was read from the cached primary TeX

`outputs/G304/sources/arxiv_2607.07710/20260701.tex`, SHA-256

`303a0f02bf77bab5aa6384884108aaedeb138865e39afdd2daa2d2b731a12acd`,

and checked against the current arXiv record on 2026-09-01. The record is v1, submitted 2026-07-02; no withdrawal marker is present.

Its very-short incomplete-Kloosterman theorem assumes a squarefree modulus `q` all of whose prime factors are at most `q^eta` for sufficiently small fixed `eta`.

Our physical modulus is squarefree on the relevant component, but it contains the unique giant prime

\[
p\asymp N^\nu.
\]

Since `q\asymp N^{1/2}`,

\[
p=q^{2\nu}=q^{3-4\beta}.
\tag{923.46}
\]

For

\[
\frac47<\beta<\frac7{12},
\]

we have

\[
\frac23<3-4\beta<\frac57.
\tag{923.47}
\]

Thus the physical modulus has a prime factor of size at least `q^(2/3+o(1))`, directly violating Shen I's small-prime-factor hypothesis.

Shen's prime-variable Bourgain lemma instead assumes **prime modulus**. The same is true of the prime-modulus mechanism in Shen II (`arXiv:2607.06575`); its separate average-modulus second moment is not a fixed-target theorem for the structured physical one-count family. Hence these results cannot be used positively for (923.13).

---

## 10. Blomer--Pascadi 2026: promising successor geometry, missing coherent transfer

Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, was checked in the cached primary text

`outputs/G423/sources/blomer_pascadi2026.txt`, SHA-256

`e0c290269a606476528f78a48886102a6353b35cb7c4dda1ec1bea28efe253df`,

and against the current arXiv record on 2026-09-01. The record is v1, submitted 2026-07-27; no withdrawal marker is present.

Its main theorem gives new fixed-power bounds for bilinear forms of **complete Kloosterman sums**, valid for arbitrary moduli. This is genuinely relevant geometry after (923.12), but it is not the same object as

\[
\sum_{n\asymp P\atop n\ {
m prime}}
 e_q(Nh\overline n).
\tag{923.48}
\]

A naive completion of (923.48) introduces Fourier coefficients of the prime support depending on the varying physical modulus `q`; equivalently, after reopening by Vaughan, one obtains a `q`-dependent inverse/support family. The current Blomer--Pascadi theorem does not state that this family can be inserted with no loss while simultaneously preserving the physical `q=rp` one-count coefficient.

Therefore Blomer--Pascadi is retained as a **successor theorem target**, not silently promoted as a proof.

---

## 11. Pointwise prime-reciprocal power saving is quantitatively too small

The Korolev--Changa route audited in G790 supplies a pointwise fixed-power saving for prime reciprocal sums with arbitrary integer modulus. Even granting that local attachment to every physical `q`, a pointwise bound of schematic strength

\[
P\,q^{-c}
\tag{923.49}
\]

summed over `q\asymp Q_0` has global power

\[
\frac12+\beta-\frac c2.
\tag{923.50}
\]

To beat the physical `N` scale requires

\[
\boxed{c>2\beta-1.}
\tag{923.51}
\]

Already at `beta=4/7`, this asks for

\[
c>\frac17.
\tag{923.52}
\]

The source-audited Korolev--Changa exponent extracted in G790/G794 is orders of magnitude smaller than `1/7`. Hence freezing `(q,h)` and recovering the outer family positively cannot close G923.

The lesson matches the M2 hostile audit G794: the next theorem must keep at least one outer physical family coherent with the reciprocal-prime cancellation rather than spend the local saving pointwise.

---

## 12. Sharp successor theorem target

The exact algebra (923.12) identifies the shortest useful target. A positive successor should prove, for each compact

\[
K\Subset(4/7,7/12),
\]

or at least for one nonempty subinterval, a bound of the schematic form

\[
\boxed{
\frac1H
\sum_{h\asymp H} c_h
\sum_{q\in\mathcal Q_{\rm phys}} b_q
\sum_{n\asymp P\atop n\ {
m prime}}
 a_n\,e_q(Nh\overline n)
\ll N^{1-c_K}
}
\tag{923.53}
\]

for some `c_K>0`, or at minimum `N L^{-1-sigma}` with a fixed `sigma>0` sufficient for the equality deletion.

Here:

- `N` is fixed and adversarial;
- `P=N^beta`, `H=N^(beta-1/2)`;
- `q=rp\asymp N^(1/2)` is the exact one-count physical modulus with squarefree `Omega(r)=7` residual and unique giant prime;
- the coefficients must permit the actual fixed-depth smooth/projective separation certified by G912;
- no target average may replace the fixed-target statement;
- no M?bius/root-number sign may be reintroduced after positivity.

An equivalent acceptable successor would be a **coherent completion theorem** converting (923.53), before positivity, into a bounded number of Blomer--Pascadi-type complete-Kloosterman forms with controlled `q`-dependent prime Fourier coefficients and no fixed-power restoration loss.

This target is substantially more precise than ?improve Irving Type I.? The old Type-I wall has already been algebraically bypassed; the missing input is now a joint physical-modulus / reciprocal-prime theorem.

---

## 13. Finite exact diagnostics

`outputs/G923/CHECKER.py` verifies with exact rational arithmetic:

- `9/16 < 4/7 < 7/12`;
- direct Irving Theorem-2 threshold `6/11`;
- Irving max-numerator Theorem-1 middle threshold `5/9`;
- reciprocal Vaughan compatibility `beta<9/16`;
- the frontier gap `2/7-1/4=1/28` at `beta=4/7`;
- Bettin--Chandee thresholds `10/19` and `9/16`;
- `E_BC,1(4/7)=73/70` and `E_BC,2(4/7)=113/112`;
- the Shen giant factor exponents `5/7` and `2/3` at the two hostile endpoints;
- pointwise reciprocal-prime recovery requires `c>1/7` at `beta=4/7`.

The checker is only a rational-algebra diagnostic. It is not substituted for any analytic proof.

---

## 14. Provenance and current-source status

Project/protocol hashes used:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G923.md`: `7de1c8a0b193d8c779145325dca4d96b15c814b49c3f832ddddb92c9e4c4d0d0`;
- G721 RESULT: `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- G773 RESULT: `d279c25d2d98b588aed18622ecc24542f7d6964299f671cfd2f06e2c7797fdac`;
- G774 RESULT: `c8aca139f76c3400af5e41d582e18142b144a7446abe66939f570e00d88c13e6`;
- G815 RESULT: `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`;
- G817 RESULT: `ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`;
- G912 RESULT: `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`.

Primary/local source hashes:

- Irving TeX: `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`;
- Bettin--Chandee source: `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`;
- Wright source: `dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`;
- Shen I cached TeX: `303a0f02bf77bab5aa6384884108aaedeb138865e39afdd2daa2d2b731a12acd`;
- Shen II cached TeX: `77619f3f447cabc32cecbbb4cb59d02fa2b557220a1130c4b641bc6c7ef3726c`;
- Blomer--Pascadi cached text: `e0c290269a606476528f78a48886102a6353b35cb7c4dda1ec1bea28efe253df`.

Current arXiv status was checked on 2026-09-01 for Irving 1301.6372, Wright 2604.25177, Shen 2607.07710 and Blomer--Pascadi 2607.24311. No withdrawal/correction marker invalidating the theorem statements used here was present. Wright is currently v2 dated 2026-08-07; the Shen and Blomer--Pascadi records checked are v1.

No Lean/lake command was used. No push was performed.

---

## Final classification

\[
\boxed{
\begin{array}{c}
\text{exact reciprocity + physical Archimedean cancellation: PASS},\\
\text{one-count physical }q=rp\text{ reorientation: PASS},\\
\text{direct Irving prime theorem beyond }4/7: FAIL,\\
\text{arbitrary-k Irving/Vaughan beyond }4/7: FAIL\ (\beta<9/16\text{ necessary}),\\
\text{coherent Bettin--Chandee beyond }4/7: FAIL,\\
\text{Shen 2026 literal attachment: FAIL / HYPOTHESIS MISMATCH},\\
\text{Wright fixed-factor literal promotion: NOT PROVED},\\
\text{Blomer--Pascadi coherent completion: OPEN SUCCESSOR TARGET},\\
\text{certified post-}4/7\text{ interval: EMPTY}.
\end{array}
}
\tag{923.54}
\]

The exact reciprocity identity is useful progress because it changes the theorem target. It does not, with the currently audited sources, delete any new `beta>4/7` component.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
