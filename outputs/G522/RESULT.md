# G522 RESULT — blind hostile duplicate of the G503 sparse-support Irving `/2` extension

Date: 2026-08-31  
Durable child: `goldbach-g522-260831`  
Logical session: `s_5f9508507861ed880db7f313`

## Verdict

**PASS.** Independently of G503/Route222/Route227, G522 rederived the sparse-support fixed-cofactor Irving/Vaughan strengthening and obtained the same binding window

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le \rho<\frac{4-7\beta}{2},
}
\tag{1}
\]

with fixed positive margin from every boundary.

The mechanism is source-level, not a verbatim printed theorem: one reopens Irving Lemmas 3.2/3.4 and retains the actual sparse support induced by the fixed physical residual `r` instead of enlarging it to a dense interval of length `rM` or `rL`.

The blind provisional already proved the `/2` window before unblinding. Post-freeze comparison found one **nonbinding sharpening** in G503: after simplifying the reciprocal difference before the Weil step, the second Type-II branch carries `r^(1/4)`, not the weaker `r^(1/2)` used in the G522 provisional. This improves the restored secondary exponent from

\[
\frac\beta2+\frac{11}{16}+\frac\rho8
\]

to

\[
\boxed{
F_2=\frac\beta2+\frac{11}{16}-\frac\rho8.
}
\tag{2}
\]

The binding branch

\[
\boxed{
F_1=\frac76\beta+\frac13+\frac\rho3
}
\tag{3}
\]

is unchanged, so the `/2` strengthening itself receives an unqualified **PASS**.

This is a hostile-certified **component theorem** on the Route205/216 nonzero giant-prime×tiny-residual structural core. It does not cover transition/equality collars, the remaining larger-residual core, the rest of U1, or Goldbach as a whole.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

---

## 1. Blindness and source gate

Before freezing `PROVISIONAL.md`, G522 did **not** read:

- `outputs/G503/RESULT.md`;
- `outputs/G503/TRACE.md`;
- Parent Route222;
- Parent Route227;
- any synthesis derived from G503.

The blind inputs were:

- `00_RESEARCH_PROTOCOL.md`;
- G522 task packet;
- hostile-certified Route205;
- hostile-certified Route216;
- hostile-certified G486/G502 `/6` theorem;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, author TeX SHA-256
  `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

The independent provisional was frozen read-only before unblinding:

`outputs/G522/PROVISIONAL.md`

SHA-256:

`5D681FA9B79D709F775E09CA9BBDDCB0303F88DB6F1251A9A02C0D92CE49A4AC`.

Its blind verdict was already **PASS candidate for (1)**.

Only after that freeze were G503 RESULT/TRACE and Routes222/227 opened.

---

## 2. Exact Route205/216 packet

On the strict structural complement after the hostile-certified Route205/216 factorable-modulus deletion,

\[
q_{\rm phys}=pr\asymp N^{1/2},
\qquad p\text{ is the unique giant prime},
\qquad r\asymp R=N^\rho,
\tag{4}
\]

with

\[
\frac9{16}<\beta<\frac7{12},
\qquad 0\le\rho\le 2\beta-1.
\tag{5}
\]

For each fixed residual `r`, the giant prime has scale

\[
X_r\asymp \frac{N^{1/2}}r=N^{1/2-\rho+o(1)}.
\tag{6}
\]

Route205 additive reciprocity converts the grouped residual-free Vaughan-B/Type-III product into Irving's theorem modulus

\[
n\asymp Q=N^\beta.
\tag{7}
\]

For one fixed nonzero material frequency `h`, put

\[
A=|Nh|.
\tag{8}
\]

The theorem-facing reciprocal prime packet is

\[
S_n^{(r)}(A;X_r)
=
\sum_{p\sim X_r\atop p\ {m prime},\ (rp,n)=1}
W_r(p/X_r)e_n(A\overline{rp}).
\tag{9}
\]

The Route205 material range gives

\[
|A|\ll rX_rQ\,N^{o(1)}=N^{\beta+1/2+o(1)},
\tag{10}
\]

so the Irving conductor is subpower throughout.

The grouped theorem-modulus coefficient and the residual coefficient `\kappa(r)` are divisor/log bounded. G522 uses no cancellation in `\kappa(r)`.

---

## 3. Primary-source sparse Type-II lemma

Irving Lemma 3.2 is stated for

\[
W_{a,q}
=
\sum_{l\sim L,m\sim M\atop(lm,q)=1}
\alpha_l\beta_m e_q(a\overline{lm}),
\]

with arbitrary bounded Type-II coefficients, and proves

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\varepsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(
QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}
\right)(aQ)^\varepsilon.
\tag{11}
\]

For the fixed-cofactor packet define instead

\[
W^{(r)}_{A,q}
=
\sum_{l\sim L,m\sim M\atop(rlm,q)=1}
\alpha_l\beta_m e_q(A\overline{rlm}).
\tag{12}
\]

Reopen Irving's proof without replacing `rm` by a dense variable.

### 3.1 Cauchy and the exact reciprocal difference

Fix `l`, apply Cauchy over `q`, and expand in `m_1,m_2`. The phase difference is

\[
\overline{rlm_1}-\overline{rlm_2}
\equiv
(m_2-m_1)\overline{rlm_1m_2}\pmod q.
\tag{13}
\]

The common residual occurs **once**, not twice. After Irving's additive reciprocity, the short Kloosterman modulus is therefore

\[
\boxed{c=rlm_1m_2.}
\tag{14}
\]

This is the key source-level sparse-support fact.

### 3.2 Diagonal, Weil branch, and gcd branch

The diagonal has only `M` choices and contributes the same `QM` bracket term as Irving.

The Weil square-root branch sees

\[
c^{1/2}\asymp r^{1/2}L^{1/2}M,
\]

and there are `M^2` pairs. Hence before the final Cauchy square root it contributes

\[
r^{1/2}L^{1/2}M^3.
\]

After square root and the outer `l`-sum, the cofactor loss is only

\[
\boxed{r^{1/4}}.
\]

For the gcd branch, at the coprime-to-numerator stage,

\[
\sum_{m_1\sim M}\sum_{0<|h|\ll M}(h,rlm_1^2)
\ll M^2(rlM)^{o(1)},
\tag{15}
\]

so no fixed positive residual power survives from gcd averaging.

The Archimedean partial-summation factor is

\[
\left(1+\frac{|A|}{rLMQ}\right)^{1/2}.
\tag{16}
\]

Thus Irving's proof yields the fixed-cofactor sparse extension

\[
\boxed{
\sum_{q\sim Q}|W^{(r)}_{A,q}|
\ll N^{o(1)}
\left(1+\frac{|A|}{rLMQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}r^{1/4}L^{5/4}M^{3/2}
\right).
}
\tag{17}
\]

### 3.3 Large short-Kloosterman-modulus case

If

\[
rLM^2\ge Q^2,
\]

the second term in (17) already dominates the trivial average, because

\[
\frac{Q^{1/2}r^{1/4}L^{5/4}M^{3/2}}{QLM}
=
\left(\frac{rLM^2}{Q^2}\right)^{1/4}\ge1.
\tag{18}
\]

Hence no extra range hypothesis is hidden here.

---

## 4. Arbitrary fixed numerator and gcd layers

Irving Lemma 3.2 permits any fixed positive integer numerator; numerator primitivity is not a theorem hypothesis.

For completeness, if

\[
g=(A,r),\qquad A=gA_0,\qquad r=gr_0,
\]

then every theorem modulus in (9) is coprime to `r`, so `g` is invertible modulo it and

\[
e_n(A\overline{rlm})
=
e_n(A_0\overline{r_0lm}).
\tag{19}
\]

The conductor ratio is invariant:

\[
\frac{A_0}{r_0LMQ}=rac{A}{rLMQ}.
\tag{20}
\]

Now `(A_0,r_0)=1`. Irving's own final decomposition for common factors of `A_0` with `l,m` leaves the residual factor coprime to the reduced numerator and costs only divisor-many layers. The sparse proof above applies on every such layer. Replacing `r_0` by `r` only enlarges the harmless `r^(1/4)` branch.

Negative `A=-Nh` is handled by complex conjugation/absolute value, so Irving's positive-numerator convention causes no issue.

---

## 5. Type I: no polynomial residual loss

Irving Lemma 3.4 is genuinely Type I: the long-variable coefficient remains literally `1`. Therefore do not encode `r` as a dense long-variable coefficient.

For one theorem modulus `n~Q`, `(r,n)=1`, define

\[
a_n\equiv A\bar r\pmod n.
\]

Then

\[
(a_n,n)=(A,n).
\tag{21}
\]

Reopen the proof of Lemma 3.4 at its preceding pointwise short-Kloosterman estimate (Irving Lemma 3.3). For a Type-I block `LM\asymp X_r`,

\[
|W_n^I|
\ll N^{o(1)}
\left[
(A,n)\left(\frac{X_r}{Q}+L\right)
+Q^{1/2}L
\right].
\tag{22}
\]

The exact divisor identity gives

\[
\sum_{n\sim Q}(A,n)
=
\sum_{d\mid A}\varphi(d)\#\{n\sim Q:d\mid n\}
\ll Q\tau(A)=QN^{o(1)}.
\tag{23}
\]

Only divisors `d\le2Q` can occur; each contributes `O(Q/d)` multiples.

Therefore for `L\le U`,

\[
\boxed{
T_I(r)
\ll N^{o(1)}\left(X_r+Q^{3/2}U\right),
}
\tag{24}
\]

with no fixed positive power of `r`.

This also checks the nonprimitive theorem-modulus layers; no hidden assumption `(A,n)=1` is used.

---

## 6. Vaughan cutoff and fixed-residual theorem

For Type II, orient the two divisor-bounded variables so

\[
L\ge X_r^{1/2},
\qquad M\asymp X_r/L.
\]

From (17), uniformly on

\[
X_r^{1/2}\le L\le X_r/U,
\]

we obtain

\[
T_{II}(r)
\ll N^{o(1)}
\left(
QX_rU^{-1/2}
+r^{1/4}Q^{1/2}X_r^{11/8}
\right).
\tag{25}
\]

Balance the first term with the Type-I `Q^(3/2)U` term:

\[
QX_rU^{-1/2}=Q^{3/2}U.
\]

Hence

\[
\boxed{U=Q^{-1/3}X_r^{2/3}.}
\tag{26}
\]

The resulting fixed-residual estimate is

\[
\boxed{
\sum_{n\sim Q}|S_n^{(r)}(A;X_r)|
\ll N^{o(1)}
\left(
Q^{7/6}X_r^{2/3}
+r^{1/4}Q^{1/2}X_r^{11/8}
+X_r
\right).
}
\tag{27}
\]

### Cutoff and printed source range

Writing `r=N^{\rho+o(1)}` and `Q=N^\beta`,

\[
\log_N U=\frac{1-\beta-2\rho}{3}.
\]

Thus `U\ge1` and Irving's printed lower range `X_r\ge Q^(1/2)` both require

\[
\rho\le\frac{1-\beta}{2}.
\tag{28}
\]

The proposed `/2` ceiling is strictly smaller because

\[
\frac{1-\beta}{2}-\frac{4-7\beta}{2}
=3\beta-\frac32>0
\]
for `\beta>9/16`. Also `U\le X_r^(1/3)` is automatic since `2\beta+2\rho>1`.

Hence the Vaughan cutoff and primary-source range have fixed margin throughout every compact subcell of (1).

---

## 7. Exact residual-family restoration

Restore the residual family only after proving (27). The unique giant prime gives one-count physical factorization, and

\[
|\kappa(r)|\ll N^{o(1)}.
\]

No residual sign cancellation is claimed.

Use

\[
X_r\asymp N^{1/2}/r.
\]

### First branch

\[
\sum_{r\sim R}Q^{7/6}X_r^{2/3}
\ll N^{o(1)}Q^{7/6}N^{1/3}\sum_{r\sim R}r^{-2/3}
\ll N^{o(1)}Q^{7/6}N^{1/3}R^{1/3}.
\]

Therefore

\[
\boxed{F_1=\frac76\beta+\frac13+\frac\rho3.}
\tag{29}
\]

### Second branch

\[
\sum_{r\sim R}r^{1/4}Q^{1/2}X_r^{11/8}
\ll N^{o(1)}Q^{1/2}N^{11/16}\sum_{r\sim R}r^{-9/8}
\ll N^{o(1)}Q^{1/2}N^{11/16}R^{-1/8}.
\]

Hence

\[
\boxed{F_2=\frac\beta2+\frac{11}{16}-\frac\rho8.}
\tag{30}
\]

### Type-I linear branch

\[
\sum_{r\sim R}X_r
\ll N^{1/2+o(1)},
\]

so

\[
\boxed{F_3=\frac12.}
\tag{31}
\]

The first residual family costs only `R^(1/3)`, not `R`. This is the whole source of the binding `/2` improvement.

---

## 8. Prime powers

The prime-to-von-Mangoldt replacement contributes, for each fixed residual,

\[
\ll QX_r^{1/2}N^{o(1)}.
\]

Restoring `r~R` gives

\[
\sum_{r\sim R}QX_r^{1/2}
\ll QN^{1/4}R^{1/2}N^{o(1)},
\]

with exponent

\[
\boxed{F_{pp}=\beta+\frac14+\frac\rho2.}
\tag{32}
\]

Throughout (1), this is strictly below `1`; its ceiling `\rho<3/2-2\beta` is weaker than (1).

---

## 9. Window comparison

The branches require:

\[
F_1<1
\iff
\rho<\frac{4-7\beta}{2},
\tag{33}
\]

while `F_2<1` is automatic throughout the strip and becomes easier as `\rho` increases. `F_3=1/2`. Prime powers are also nonbinding.

The structural ambient restriction

\[
\rho\le 2\beta-1
\]

is weaker on `9/16<\beta<4/7`; equality with the `/2` ceiling would occur at `\beta=6/11<9/16`.

Therefore the maximal explicit strict fixed-power polygon supplied by this exact Irving/Vaughan sparse-support proof is precisely (1).

At the limiting lower wall,

\[
\beta=9/16:\qquad \rho<1/32.
\]

At `\beta=4/7,\rho=0`, `F_1=1`, so the right boundary remains strict.

A separating exact-rational cell is

\[
\beta=113/200,\qquad \rho=1/100.
\]

The dense G486 exponent is

\[
J_1=401/400>1,
\]

whereas the sparse bound gives

\[
F_1=239/240<1.
\]

Thus the `/2` extension is a genuine enlargement, not a notational rewrite of the `/6` theorem.

---

## 10. Material frequencies, smooth weights, sign, and zero mode

### Material frequencies

The Route205 material-frequency count is

\[
H=N^{\beta-1/2+o(1)}.
\]

Every fixed nonzero `h` satisfies the conductor estimate (10). Restoring all material frequencies costs `H`, exactly canceling the inherited Route125/205 `H^{-1}` Poisson prefactor. No additional polynomial family loss appears.

### Smooth/tensor weights

For each fixed `r`, the condition `pr\asymp N^{1/2}` is an `r`-dependent dyadic prime interval of scale `X_r`. Irving's hyperbolic-cutoff Fourier removal, ordinary partial summation, and the hostile-certified Route205 Abel/Mellin separation of the reciprocity factor cost only `N^{o(1)}`. After separation, the Vaughan coefficients remain independent of theorem modulus `n`.

### Signed residual structure

On squarefree support,

\[
\mu(pr)=-\mu(r).
\]

This sign is retained through every fixed-`r` theorem application. G522 then restores the residual shell absolutely. The `/2` gain is **not** attributed to Möbius cancellation.

### Zero/principal component

This argument treats only `h\ne0`. The complete Route125/135 zero/principal term is removed globally before the Route205/216 physical-modulus partition. G522 does not discard a sectorwise zero mode.

---

## 11. Post-freeze comparison with G503 and Routes222/227

After the blind provisional was frozen, G522 opened:

- G503 RESULT, SHA-256
  `3479b7c66a752a07998ecd230c3eb0a4bfd4543037edd74dba892e35ef33be8c`;
- G503 TRACE, SHA-256
  `de61beebe3d08a2933a1cc5880714cd7deda8e2565fae264e679aede1b2caa44`;
- Parent Route222 reopened U1 frontier, SHA-256
  `a73bd819a48116b7db93e5639847e5b4839bd774ae1be0236fa9d2add8c52b00`;
- Parent Route227 maintained frontier, SHA-256
  `b8145e8af40285a6627656046e1f2051adc7ccb47b14036446a227ead4c43500`.

Route222/227 explicitly classify the G503 `/2` region as a one-child strengthening awaiting a fresh blind/source duplicate. G522 supplies that duplicate.

### Agreement

G522 independently matched G503 on:

- the no-`r` first Type-II branch;
- the no-polynomial-`r` Type-I branch;
- cutoff `U=Q^(-1/3)X^(2/3)`;
- restored binding exponent `F_1=7\beta/6+1/3+\rho/3`;
- the strict polygon (1);
- arbitrary fixed numerator and `(A,r)` cancellation;
- material-frequency restoration;
- prime-power exponent;
- unique residual family count;
- sign discipline;
- zero/principal separation;
- fixed-positive-margin requirement.

### One blind-proof sharpening

The frozen G522 provisional retained sparsity by a reparameterization `m'=rm` but did not cancel the common residual in the reciprocal difference before the Weil step. It therefore used a valid but weaker second branch with `r^(1/2)` and restored exponent `\beta/2+11/16+\rho/8`.

G503's literal algebra (13)–(14) exposes the shorter modulus and the stronger `r^(1/4)` branch. G522 independently checked this post-freeze and accepts the sharpening. Since even the weaker provisional branch was nonbinding on the `/2` polygon, this is **not a repair to the claimed window**.

---

## 12. Classification

- G486/G502 `/6` component theorem: **PASS; valid strict subregion**.
- Sparse support can be retained inside Irving Lemma 3.2 proof: **proved source-level extension**.
- Sparse Type-II first branch has no fixed positive `r` power: **proved**.
- Exact sparse second branch `r^(1/4)`: **proved after post-freeze source comparison and independent algebra check**.
- Type I has no polynomial residual loss: **proved by reopening Lemma 3.4 via its gcd-sensitive pointwise input**.
- Vaughan cutoff `Q^(-1/3)X^(2/3)`: **proved admissible on the strict polygon**.
- Full restored exponents (29)–(32): **proved**.
- G503 `/2` strengthening: **HOSTILE PASS**.
- Equality/moving collars: **not certified**.
- Whole residual-free U1: **not proved**.
- Goldbach conjecture: **open**.

## Bottom line

The G503 strengthening survives an independent blind hostile duplicate. The decisive source fact is that the fixed residual is part of the arithmetic phase but does not create a dense new Vaughan variable. In Irving's proof the first Type-II branch keeps the actual `M`-point support, Type I keeps its literal long coefficient `1`, and the exact residual shell then restores with only an `R^(1/3)` cost in the binding branch.

Therefore the hostile-certified component window may be upgraded from

\[
\rho<\frac{4-7\beta}{6}
\]

to

\[
\boxed{
\rho<\frac{4-7\beta}{2}
}
\]

for `9/16<\beta<4/7`, always with fixed positive margins and only on the Route205/216 nonzero structural giant-prime×tiny-residual component.

\[
\boxed{\textbf{G522 verdict: PASS. Goldbach remains OPEN.}}
\]
