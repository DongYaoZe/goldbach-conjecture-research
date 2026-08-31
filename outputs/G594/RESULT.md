# G594 RESULT — independent audit of fixed `m=3`, power-of-two 2-adic localization

Date: 2026-08-31
Durable child: `goldbach-g594-260831`
Logical session: `s_5181034bc8c2721c05f27896`

## Verdict

**PASS WITH THE G577 ENDPOINT REPAIR, PLUS ONE FURTHER ARITHMETIC/THEOREM-INTERFACE SIMPLIFICATION. No fixed-`m=3` M2 deletion. Goldbach remains OPEN.**

Starting independently from hostile-certified Route243, the Route255 arithmetic localization is correct:

\[
 m_0=3,\qquad N_0=2^j,
\]

\[
Q=N_0^{1/2},\qquad H=N_0^{\beta-1/2},\qquad P=N_0^{\beta/2},
\qquad U=P^2=QH,
\]

\[
D=Q/3,\qquad K=D/H,
\qquad \frac47<\beta<\frac7{12}.
\]

After the exact `h`-coprimality expansion, write

\[
d=cd',\qquad h=ct.
\]

Squarefreeness gives the exact physical sign

\[
\boxed{\mu(d)\mu(c)=\mu(d')},
\]

Poisson amplitude `H/c`, dual scale `K=D/H` independent of `c`, and exact incidence

\[
\boxed{d'\mid 2^j\mp 3kp_1p_2}.
\tag{594.1}
\]

All `c` descendants are retained. The live dual family is the repaired near-top polylog/subpower collar, not one literal constant-ratio dyadic block.

The independent audit confirms:

1. every soluble tuple has
   \[
   \boxed{(kp_1p_2,d')=1};
   \]
2. exact resonance `2^j=\pm3kp_1p_2` is impossible;
3. for every live nonzero `k`,
   \[
   \boxed{v_2(2^j\mp3kp_1p_2)=v_2(k)};
   \tag{594.2}
   \]
4. after the literal `+1` progression endpoint and all `c` layers are restored, every high-`v_2` tail is still arbitrary-log negligible;
5. the odd/bounded-`v_2` survivor remains conductor-square critical.

G565's original endpoint remainder is indeed too small. The correct all-`c` absolute ledger contains harmless remainders of scale

\[
\boxed{DH^2(\log N_0)^{O(1)}+DH(\log N_0)^{O(1)}}.
\tag{594.3}
\]

This is exactly the repair recorded by G577 and does not change Route255's structural conclusion.

The current Wright 2608.27732v1 primary TeX was independently unpacked and read. Its nearly-balanced convolution theorem requires real dyadic coefficient sequences, fixed divisor-function bounds, the longer coefficient sequence to be Siegel--Walfisz, and gives arbitrary-log discrepancy in

\[
\boxed{N_1^{34}X^{-17+\varepsilon}\le Q_1\le N_1X^{-\varepsilon}},
\qquad 1\le |a|\le X,
\tag{594.4}
\]

where `X=M_1N_1`.

On the favorable main layer `c=1`, `v_2(k)=0`, the Route255 packet has

\[
M_1=3K=X^{1/2-\delta},\qquad
N_1=U=X^{1/2+\delta},\qquad
X=N_0,
\]

with

\[
\boxed{\delta=\beta-\frac12\in\left(\frac1{14},\frac1{12}\right)}.
\]

At square-root modulus `Q_1\asymp X^{1/2}`, (594.4) forces

\[
34\delta+\varepsilon<\frac12,
\qquad\text{hence}\qquad
\boxed{\delta<\frac1{68}}.
\tag{594.5}
\]

There is no overlap.

### New simplification from this audit

Fix a surviving 2-adic layer

\[
t=v_2(k),\qquad k=2^t k_0,
\]

and write

\[
2^t=N_0^\tau,\qquad c=N_0^\gamma.
\]

The exact divided incidence is

\[
d'\mid 2^{j-t}\mp3k_0p_1p_2.
\tag{594.6}
\]

Its natural binary-convolution product scale is **exactly the descended target**:

\[
\boxed{
X_t=(3K/2^t)U=N_0/2^t=2^{j-t}.
}
\tag{594.7}
\]

The residue in Wright's theorem is therefore the legal endpoint `a=\pm X_t`; endpoint size is not an obstruction here. The modulus is

\[
Q_{t,c}\asymp d'\asymp D/c\asymp N_0^{1/2-\gamma}.
\]

Substituting the exact Route255 lengths into Wright's lower-modulus condition gives

\[
U^{34}X_t^{-17+\varepsilon}\le Q_{t,c}
\]

if and only if, at exponent level,

\[
\boxed{34\delta+17\tau+\gamma+\varepsilon\le\frac12.}
\tag{594.8}
\]

Since `tau,gamma>=0`, the **most favorable Wright layer is exactly `t=0,c=1`**. Thus once (594.5) fails there by the fixed margin `delta>1/14`, every positive-`t` layer and every nontrivial `c` descendant fails automatically. The 2-adic descent and `h`-gcd descent can only make the current Wright comparison worse, never better.

This monotonic criterion is a useful parent-facing simplification: a future Wright-type attachment need only be tested on the odd `c=1` layer first. Failure there certifies failure on the full Route255 descendant family. Conversely, success on `c=1,t=0` would still not by itself restore all descendants unless the theorem range and coefficient factorization are uniform enough.

---

## 1. Independent derivation from Route243

Route243 supplies, for a fixed admissible squarefree proper quotient `m_0>1`, the exact post-coprimality Poisson coordinate. Specialize to `m_0=3` and `N_0=2^j`.

The physical modulus is `3d` and is squarefree. Therefore

\[
(d,6)=1.
\tag{594.9}
\]

Expand

\[
1_{(h,d)=1}=\sum_{c\mid(h,d)}\mu(c).
\]

Writing `d=cd'`, `h=ct`, squarefreeness gives `(c,d')=1` and

\[
\mu(cd')\mu(c)=\mu(c)^2\mu(d')=\mu(d').
\]

No sign is discarded. Poisson in `t` has amplitude `H/c`; because the physical `t` length is `H/c` and the modulus is `d'\asymp D/c`, its dual scale is

\[
\frac{D/c}{H/c}=\frac DH=K.
\]

The exact dual congruence is (594.1), with either Fourier sign.

**Classification:** `proved from hostile-certified Route243 input`.

---

## 2. Unit support and local arithmetic

Let `r` be a prime divisor of `d'`. By (594.9), `r` is odd and `r!=3`.

If `r` divided one of `k,p_1,p_2`, then the product term in (594.1) would vanish modulo `r`, forcing

\[
2^j\equiv0\pmod r,
\]

impossible for odd `r`. Therefore

\[
\boxed{(kp_1p_2,d')=1}.
\tag{594.10}
\]

Modulo `3`,

\[
2^j\mp3kp_1p_2\equiv2^j\equiv\pm1\pmod3,
\]

so the entire difference is also prime to `3`.

The resonance equation

\[
2^j=\pm3kp_1p_2
\]

would imply `3|2^j`, hence is impossible.

These are support simplifications only; none supplies analytic cancellation.

**Classification:** `proved_lemma`.

---

## 3. Exact two-adic identity

Let `k!=0`, set

\[
t=v_2(k),\qquad k=2^t k_0,
\]

with `k_0` odd. Since the live collar has

\[
|k|=K N_0^{o(1)}=N_0^{1-\beta+o(1)}<N_0
\]

by a fixed power, `t<j` for large targets. The primes `p_i\asymp P` are odd. Hence

\[
2^j\mp3kp_1p_2
=2^t\left(2^{j-t}\mp3k_0p_1p_2\right),
\]

and the parenthesis is even plus/minus odd, therefore odd. This proves (594.2) and the exact reduced incidence (594.6).

A finite diagnostic checked 357,632 sample tuples for both Fourier signs; the proof is the factorization above, not the computation.

**Classification:** `proved_lemma`; finite check only `finite_verified` diagnostic.

---

## 4. Literal `+1` endpoint and full `c` restoration

Fix an arbitrary-log upper Fourier cutoff

\[
|k|\le K L^{C_0},\qquad L=\log N_0.
\]

For the subfamily `2^T|k`,

\[
\#\{k:|k|\le KL^{C_0},\ 2^T|k\}
\ll \frac{KL^{C_0}}{2^T}+1.
\tag{594.11}
\]

For one `c` layer, the Route243 absolute incidence ledger is

\[
\frac Hc\cdot\frac Dc\cdot \#\{k\}
\left(\frac{U}{D/c}+1\right)
\]

up to fixed powers of `L`. Since `U=QH=3DH`,

\[
\frac{U}{D/c}\asymp cH.
\]

Insert (594.11) and `K=D/H`. The four literal terms are

\[
\frac{D^2H}{c\,2^T}L^{C_0},
\qquad
\frac{D^2}{c^2\,2^T}L^{C_0},
\qquad
\frac{DH^2}{c},
\qquad
\frac{DH}{c^2}.
\tag{594.12}
\]

Summing `c\ll H` gives

\[
\boxed{
\mathcal C_3(v_2(k)\ge T)
\ll
D^2H\,2^{-T}L^{C_1}
+D^2\,2^{-T}L^{C_2}
+DH^2L^{C_3}
+DHL^{C_4}.
}
\tag{594.13}
\]

The third and fourth terms come from the literal integer-count `+1` endpoint and must not be dropped.

Relative to the target `D^2H`,

\[
\frac{DH^2}{D^2H}=\frac HD=N_0^{\beta-1+o(1)},
\]

whose exponent ranges from `-3/7` to `-5/12`, and

\[
\frac{DH}{D^2H}=D^{-1}=N_0^{-1/2+o(1)}.
\]

Thus both endpoint terms are fixed-power negligible. Given any `A`, choose `2^T=L^{B(A)}` with `B(A)` larger than the fixed logarithmic losses. Then

\[
\boxed{
\mathcal C_3(v_2(k)\ge T)
\ll_A D^2H L^{-A}.
}
\tag{594.14}
\]

This is the corrected high-2-adic deletion.

**Classification:** `proved_lemma`; G565's smaller endpoint display is `repaired`.

---

## 5. Bounded-`v_2` survivor

After (594.14), one may restrict to

\[
0\le t<T_A=O_A(\log\log N_0).
\]

The `t=0` layer has constant density in every long `k` collar, so it cannot be removed by the density argument. For a fixed `t`, the short factor length is `K/2^t`, hence

\[
(K/2^t)P^2=3D^2/2^t.
\]

For bounded/polylogarithmic `2^t`, this changes the conductor-square product length by only a logarithmic factor. In particular `t=0` is exactly conductor-square.

The low-`t` shift `j -> j-t` therefore does not produce a fixed power. It only gives a finite/polylogarithmic family of copies of the same fixed-target geometry.

**Classification:** structural reduction `proved`; analytic deletion `open`.

---

## 6. Wright 2608.27732v1 primary-source audit

The current source archive cached by G577 was independently unpacked under

`outputs/G594/sources/wright/`.

The TeX source has SHA-256

`9ff5963ea621d44d980bd8d07a2994e93e9e0f66ef2a3e69c5a33efc28b24769`.

Wright's theorem labelled `FRch` (Theorem 2.2 in the paper's numbering) says: if `alpha_m`, `beta_n`, `M`, `N`, `X` are as in the preceding Fouvry--Radziwill theorem, then for every fixed `epsilon>0` and `A>0`, the multiplicative-convolution discrepancy has arbitrary logarithmic saving uniformly for

\[
N^{34}X^{-17+\varepsilon}\le Q\le NX^{-\varepsilon},
\qquad 1\le|a|\le X.
\]

The inherited coefficient hypotheses, stated immediately above in the same primary TeX, are:

- `alpha_m` and `beta_n` are **real**;
- they are supported on dyadic intervals `[M,2M]`, `[N,2N]`;
- for one fixed integer `k>=1`,
  \[
  |\alpha_m|\le\tau_k(m),\qquad |\beta_n|\le\tau_k(n);
  \]
- the longer theorem-facing sequence `beta` is **Siegel--Walfisz**.

Thus G565's abstract shorthand `delta<1/68` is not the whole theorem, while G577's source repair is correct.

**Classification:** `literature`, primary source directly checked.

---

## 7. Exact Wright comparison, including `t` and `c`

### 7.1 Favorable odd main layer

At `t=0,c=1`, take

\[
M_1=3K=N_0^{1-\beta+o(1)},
\qquad
N_1=U=N_0^{\beta+o(1)},
\]

so

\[
X=M_1N_1=N_0.
\]

Set `delta=beta-1/2`. Then

\[
M_1=X^{1/2-\delta+o(1)},
\qquad
N_1=X^{1/2+\delta+o(1)}.
\]

Since `d'\asymp D\asymp X^{1/2}`, Wright's lower range requires

\[
X^{34\delta+\varepsilon}\le X^{1/2+o(1)},
\]

which is (594.5). The physical M2 interval has `delta>1/14`, so there is no overlap.

### 7.2 Every bounded-`v_2` / `c` descendant is worse

For fixed `t`, the exact divided target is

\[
N_t=2^{j-t}=N_0/2^t.
\]

Take the short factor to be `3k_0`, whose length is `3K/2^t`. Then

\[
X_t=(3K/2^t)U=N_t,
\]

proving (594.7). The residue is `a=\pm N_t=\pm X_t`, exactly allowed by Wright's `|a|<=X` endpoint. Since `d'` is odd, `(a,d')=1`.

Let

\[
2^t=N_0^\tau,\qquad c=N_0^\gamma.
\]

Then

\[
X_t=N_0^{1-\tau},
\qquad U=N_0^\beta,
\qquad Q_{t,c}\asymp N_0^{1/2-\gamma}.
\]

Wright's lower condition becomes

\[
N_0^{34\beta-17(1-\tau)+\varepsilon}
\le N_0^{1/2-\gamma},
\]

or exactly the exponent criterion (594.8):

\[
34\delta+17\tau+\gamma+\varepsilon\le1/2.
\]

This proves monotonicity in both `t` and `c`.

At the formal deepest `c\asymp H=N_0^\delta` and `t=0`, the criterion becomes `35delta<1/2`, i.e. `delta<1/70`; positive `t` makes it still stricter. But this refinement is only diagnostic because the main odd `c=1` layer already fails by a wide fixed margin.

**Classification:** `proved from the primary theorem statement`.

---

## 8. Coefficient-hypothesis audit

Wright does **not** attach automatically to the full Route243 packet even if the exponent range were hypothetically enlarged.

A stripped binary packaging would take

\[
\alpha_m\text{ on }m=3k_0,
\qquad
\beta_n\text{ on }n=p_1p_2.
\]

The easy parts are:

- the `k_0` support can be split into dyadic/subdyadic pieces at logarithmic cost;
- bounded smooth short coefficients are fixed-divisor-function bounded;
- a bare semiprime representation coefficient has a fixed divisor-function majorant;
- complex separable weights, if present, can be split into real/imaginary parts at constant cost.

The certified Route243 parent, however, only supplies a coupled smooth localizer across `c,d',k,p_1,p_2`; it does not by itself prove a bounded-mass factorization into **modulus-independent** pairs `alpha_m beta_n`. Nor does G594 import without proof the full Siegel--Walfisz statement for the exact inherited long semiprime weight with every auxiliary coprimality.

Therefore the coefficient interface for a **positive full-Route255 Wright attachment remains open**. This does not affect the present negative comparison: the exponent condition already fails on the easiest stripped `c=1,t=0` model.

A useful clarification is that the 2-adic localization itself introduces no new theorem-facing coefficient pathology. For fixed `t`, it merely restricts the short variable to one fixed arithmetic subfamily and replaces the target by `2^{j-t}`. The unresolved coefficient issue is inherited from the coupled Route243 localizer, not created by the power-of-two descent.

**Classification:** stripped coefficient bounds `proved`; full coefficient attachment `open`.

---

## 9. Relation to G565--G577

The direct Route255 evidence is G565 and G577. G566--G576 mostly address parallel Route/H4/U1/M1/I30 questions and are not mathematical premises of the fixed-`m=3` audit. Their opening verdicts were checked so that no unrelated claim was silently imported.

G594 independently confirms the direct chain as follows:

- G565 automatic unit support: **PASS**;
- G565 resonance absence: **PASS**;
- G565 exact `v_2` identity: **PASS**;
- G565 high-`v_2` density mechanism: **PASS**;
- G565 displayed endpoint remainder: **REPAIR required**;
- G577 corrected all-`c` endpoint ledger: **PASS**;
- G577 bounded-`v_2` survivor remains critical: **PASS**;
- G577 Wright source range and `delta<1/68` main-layer comparison: **PASS**;
- G577 warning that full coefficient attachment is not automatic: **PASS**.

New in G594 is the combined descendant criterion (594.8), which shows in one formula that positive `v_2(k)` and positive `c` can only worsen the present Wright theorem interface.

---

## 10. Classification table

| Claim | G594 classification |
|---|---|
| Route243 fixed-small-`m` Poisson coordinate | hostile-certified input |
| sign `mu(d)mu(c)=mu(d')` | proved from squarefreeness |
| automatic `(kp1p2,d')=1` | `proved_lemma` |
| resonance | absent / `proved_lemma` |
| exact `v2(2^j∓3kp1p2)=v2(k)` | `proved_lemma` |
| literal all-`c` endpoint ledger (594.13) | `proved_lemma` |
| G565 smaller endpoint remainder | repaired |
| high-`v2` tail arbitrary-log negligible | `proved_lemma` |
| odd/bounded-`v2` survivor | structurally critical / analytic `open` |
| Wright theorem range (594.4) | `literature`, source-checked |
| Wright main-layer threshold `delta<1/68` | proved from source statement |
| combined descendant criterion `34delta+17tau+gamma<1/2` | `proved_lemma` |
| Wright residue endpoint on fixed `t` layer | legal: `|a|=X_t` |
| full Route255 coefficient factorization/SW attachment | `open` |
| current Wright theorem deletes fixed `m=3` M2 | NO |
| fixed `m=3` M2 | OPEN |
| Goldbach | OPEN |

---

## 11. Provenance

Core project sources:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G594.md`, SHA-256 `378afaba9518c0e0dd6a8c74c550eafc09820d787f6ab4da93fb84ade3610f70`;
- Route243, SHA-256 `810e612796e112c59d042662e88a7f4e759b0786876514d43923fc55213a659b`;
- Route255, SHA-256 `15de21e70e8aaed4d24b122be87ee95bba4beef4ce781a79b721a86f7e14a029`;
- G565 RESULT, SHA-256 `a19b9b50681bdebf3e7aa93eee6217ada020c3c58787e1c17e89733186132dfc`;
- G577 RESULT, SHA-256 `0373c7aaef9d3ce4cb471051e954775fd17be6642f70c6b86febb37a7dc961af`.

The G566--G576 RESULT hashes were recorded in TRACE for audit provenance; their unrelated route conclusions were not imported as premises.

Primary literature independently inspected:

Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1. Source archive SHA-256 `493e1e72fd66dce080f5e24cef7f358ae729e270bb65bec53b568f117477eee8`; independently extracted TeX SHA-256 `9ff5963ea621d44d980bd8d07a2994e93e9e0f66ef2a3e69c5a33efc28b24769`.

No withdrawn/corrected DRZ result was used. No target averaging was introduced. No Lean/lake was run. No push was performed.

## Bottom line

Route255 survives independent G594 audit after the already-known G577 endpoint repair. The power-of-two target gives exact unit support, no resonance, exact 2-adic descent, and arbitrary-log deletion of all high-`v_2(k)` layers. It does **not** shrink the constant-density odd/low-`v_2` conductor-square core.

The cleanest new parent-facing observation is

\[
\boxed{34\delta+17\tau+\gamma+\varepsilon\le1/2},
\]

for a Wright-II attachment to a layer with `2^t=N^tau` and `c=N^gamma`. Thus the odd `c=1` layer is the unique most favorable current-theorem comparison; its failure at `delta>1/14` immediately certifies failure of every descendant.

**Fixed `m=3` M2 remains OPEN. Goldbach remains OPEN.**
