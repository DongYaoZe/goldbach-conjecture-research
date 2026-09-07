# G1081 RESULT — the all-sector identity local density is a reproducing projector, not a source of logarithmic gain

Date: 2026-09-02 (+08:00)
Durable child: `goldbach-g1081-260901`
Logical session: `s_96bab1432b22a39fd82635e6`

## Verdict

\[
\boxed{\textbf{EXACT IDENTITY-PROJECTOR OBSTRUCTION}}
\]

and

\[
\boxed{\textbf{CONSTANT-MEAN LOCAL-DENSITY NO-GO FOR COEFFICIENT-ONLY LOG/K SAVING}}
\]

with the sharpened successor

\[
\boxed{\textbf{UNWEIGHTED PARITY-PRESERVING FOUR-STRUCTURE COVARIANCE}}
\]

but with one important global qualification:

\[
\boxed{\textbf{G1078'S TWO-DELTA TRANSFER GAP STILL BLOCKS PROMOTION TO A SOLE ALL-SECTOR PHYSICAL SURVIVOR.}}
\]

G1081 starts from the independently audited part of the all-sector transform.  Frozen hostile G1078 now certifies that G1018's **local all-sector Ramanujan transform is exact**, but it rejects G1018's claimed aggregate `Q^{-1}` physical deletion because the transformed packet still lives on the independently unfolded two-delta state space.  Thus the on-shell identity coefficient may be analyzed rigorously, while its use as the only global M1 survivor remains conditional on a new transfer theorem.

The central new observation is that the positive coefficient

\[
\rho(c_1,c_2)
:=\frac{\varphi(c_1)}{c_1}\frac{\varphi(c_2)}{c_2}
\tag{0.1}
\]

is not a hidden extra oscillatory weight.  In the **complete physical identity-circle recombination** it is exactly part of the Heath-Brown delta reproducing kernel and collapses to scalar one.

Indeed Heath-Brown's Theorem 1 gives

\[
\delta_n
=c_QQ^{-2}
\sum_{c\ge1}\sum_{a\bmod c}^{*}
 e_c(an)h\!\left(\frac cQ,\frac n{Q^2}\right).
\tag{0.2}
\]

At `n=0`,

\[
\boxed{
1=c_QQ^{-2}
\sum_{c\ge1}\varphi(c)h(c/Q,0).
}
\tag{0.3}
\]

Applying the two physical delta identities independently yields

\[
\boxed{
1=c_Q^2Q^{-4}
\sum_{c_1,c_2\ge1}
\varphi(c_1)\varphi(c_2)
 h(c_1/Q,0)h(c_2/Q,0).
}
\tag{0.4}
\]

Since

\[
\varphi(c_1)\varphi(c_2)
=c_1c_2\rho(c_1,c_2),
\]

we obtain the exact identity

\[
\boxed{
 c_Q^2Q^{-4}
 \sum_{c_1,c_2\ge1}
 c_1c_2\rho(c_1,c_2)
 h(c_1/Q,0)h(c_2/Q,0)
 =1.
}
\tag{0.5}
\]

Therefore, if the physical outer coefficient is retained linearly until exact recombination,

\[
F_Y
=\Omega_Y\,
\mu(q_{1,Y})\mu(q_{2,Y})
\beta_K^\circ(b_{1,Y})
\overline{\beta_K^\circ(b_{2,Y})},
\tag{0.6}
\]

then state by state the complete identity-circle operator gives

\[
\boxed{
\sum_YF_Y\,[\text{full identity-circle local-density operator}]
=\sum_YF_Y.
}
\tag{0.7}
\]

No physical Möbius, kappa, root-number or centered-semiprime sign is spent in (0.7); the circle operator is evaluated exactly before positivity.

This is the sharpest answer to the requested attack on the surviving identity coefficient:

\[
\boxed{\textbf{the local-density layer itself supplies neither a fixed logarithm nor a fixed }K\textbf{ power; after full identity recombination it is the identity normalization.}}
\]

M1 remains **OPEN**. Binary Goldbach remains **OPEN**.

---

## 1. Evidence gate and hostile correction

G1081 is not STRICT BLIND.  At the initial gate G1078/G1079/G1080 were unfinished.  On continuation, G1078 had become frozen/read-only/hash-valid:

```text
1bbdb38021c22dc22eb5b509f0be5ba466512b0b560d2dd5fefa16738d50874d  outputs/G1078/RESULT.md
```

G1079 and G1080 still had no RESULT at that gate.

G1078's hostile verdict is:

- **PASS:** G1018's local all-sector finite-Fourier/Ramanujan transform;
- **FAIL:** G1018's promoted aggregate physical `Q^{-1}` off-identity deletion;
- on a general independently unfolded outer state the geometric `x=r_0` term is
  \[
  W(r_0/R)c_{c_1}(E_1)c_{c_2}(E_2),
  \]
  not `W(r_0/R)phi(c1)phi(c2)`;
- the positive `phi(c1)phi(c2)` identity is valid only when both physical equations `E_1=E_2=0` have been restored, or after the full two-delta identity is recombined.

Thus G1081 deliberately separates:

1. an **exact on-shell / fully recombined identity theorem**, proved here;
2. the still-open unfolded-to-physical transfer required to make that identity theorem the sole global all-sector M1 survivor.

No unfinished sibling result is used positively.

---

## 2. Exact all-sector local identity coefficient

Frozen G1018 identifies, on exact physical support,

\[
W(r_0/R)\varphi(c_1)\varphi(c_2)
=CW(r_0/R)
\frac{\varphi(c_1)}{c_1}
\frac{\varphi(c_2)}{c_2},
\qquad C=c_1c_2.
\tag{2.1}
\]

The product in (2.1) is essential.  If `c_1,c_2` overlap in primes, in general

\[
\frac{\varphi(c_1)}{c_1}
\frac{\varphi(c_2)}{c_2}
\ne
\frac{\varphi(c_1c_2)}{c_1c_2}.
\tag{2.2}
\]

A common circle prime is counted independently in the two primitive numerator conditions.

G1081 does not alter this algebra.  Its new point is to evaluate the **complete pair of identity-circle sums** using the original delta theorem rather than treating (2.1) as a generic positive coefficient.

---

## 3. Primary-source theorem and exact zero-mode evaluation

Positive external input:

D. R. Heath-Brown, *A new form of the circle method, and its application to quadratic forms*, Journal für die reine und angewandte Mathematik 481 (1996), 149–206, Theorem 1.

Primary cached PDF:

```text
1183e4e349e80e8e3c7e0a99dc13d4c234ab609c9fcf1b85a00f4da8519d6814
outputs/G736/sources/heath_brown_circle.pdf
```

The cached extracted text has SHA-256

```text
9b919e2d452bd3a4cd22de57f5e630cf4a9bf139856dd57ab096a795a732df38
```

Theorem 1 states (0.2), with `c_Q=1+O_M(Q^{-M})` for every fixed `M` and the stated smooth/support properties of `h`.

A current-source audit on 2026-09-02 rechecked the De Gruyter Brill publisher record and Oxford institutional record for the article.  The ordinary published article remains listed under DOI `10.1515/crll.1996.481.149`; no correction, withdrawal or retraction affecting Theorem 1 was located.

Now set `n=0`.  Since `delta_0=1`, `e_c(0)=1`, and the number of primitive residue classes modulo `c` is `phi(c)`, Theorem 1 gives (0.3) exactly.  Taking the product of the two independent delta identities gives (0.4), and rewriting `phi(c_i)=c_i phi(c_i)/c_i` gives (0.5).

**Classification:** literature-dependent exact lemma, proved directly from the printed primary theorem.

---

## 4. Scope of the projector statement

Equation (0.5) is a theorem about the **complete unpartitioned circle recombination**.

If the proof architecture partitions the `c_1,c_2` sums into dyadic or smooth cells, an individual cell need not equal one.  However a legal partition of unity has cell projectors whose sum is exactly the full operator (0.5).  Therefore:

- no single cell may be credited with a negative logarithm merely because `rho(c_1,c_2)<1`;
- a genuine cell saving would require additional support geometry or covariance with the physical arithmetic coefficients;
- after all identity circle cells are recombined, the total local-density operator is scalar one.

This is especially important for sign chronology.  The two physical Möbius signs and two centered-semiprime coefficients can remain entirely outside the exact circle evaluation.  They are neither squared nor reused.

---

## 5. Two-dimensional principal resonance

For every positive integer `c`,

\[
\frac{\varphi(c)}c
=\sum_{d\mid c}\frac{\mu(d)}d.
\tag{5.1}
\]

Hence

\[
\boxed{
\rho(c_1,c_2)
=\sum_{d_1\mid c_1}
 \sum_{d_2\mid c_2}
 \frac{\mu(d_1)\mu(d_2)}{d_1d_2}.
}
\tag{5.2}
\]

The mode

\[
(d_1,d_2)=(1,1)
\tag{5.3}
\]

has coefficient exactly `1`.

Thus a weighted four-structure sum

\[
\sum_X\rho(c_{1,X},c_{2,X})F_X
\tag{5.4}
\]

contains the literal unweighted moment

\[
\boxed{\mathcal M_{1,1}=\sum_XF_X}
\tag{5.5}
\]

with coefficient one.  If all proper divisor-conditioned moments are bounded only after absolute values, (5.5) survives untouched.

Any cancellation in (5.2) must therefore be a **coherent covariance** between the principal moment and the proper divisibility-conditioned copies of the same four-structure packet before positivity.  The Möbius signs in (5.2) are circle-local-density algebra, not the two physical Möbius signs; they cannot be conflated with or credited as extra independent parity.

Frozen G1017 found the analogous one-density `d=1` resonance.  G1081 shows that the full two-circle identity normalization explains why that principal resonance is unavoidable: after exact recombination the whole circle operator reproduces the physical identity.

---

## 6. New elementary constant-mean theorem

The local density is not even sparse on natural circle populations.

Summing (5.1),

\[
\begin{aligned}
\sum_{n\le X}\frac{\varphi(n)}n
&=\sum_{d\le X}\frac{\mu(d)}d
   \left\lfloor\frac Xd\right\rfloor\\
&=X\sum_{d\le X}\frac{\mu(d)}{d^2}
 +O\!\left(\sum_{d\le X}\frac1d\right).
\end{aligned}
\tag{6.1}
\]

Because

\[
\sum_{d\ge1}\frac{\mu(d)}{d^2}
=\frac1{\zeta(2)}
\tag{6.2}
\]

is absolutely convergent and

\[
X\sum_{d>X}d^{-2}=O(1),
\]

we have

\[
\boxed{
\sum_{n\le X}\frac{\varphi(n)}n
=\frac{X}{\zeta(2)}+O(\log X).
}
\tag{6.3}
\]

Subtracting the `X` and `2X` versions gives

\[
\boxed{
\frac1X\sum_{X<n\le2X}\frac{\varphi(n)}n
=\frac1{\zeta(2)}+O\!\left(\frac{\log X}{X}\right).
}
\tag{6.4}
\]

Therefore for two independent dyadic circle variables,

\[
\boxed{
\frac1{X^2}
\sum_{X<c_1,c_2\le2X}\rho(c_1,c_2)
=\frac1{\zeta(2)^2}
+O\!\left(\frac{\log X}{X}\right).
}
\tag{6.5}
\]

The limiting constant is

\[
\frac1{\zeta(2)^2}=\left(\frac6{\pi^2}\right)^2>0.
\tag{6.6}
\]

So `rho(c_1,c_2)` does not supply a negative logarithm by support density or average size.

There is also a positive-proportion consequence.  Since `0<=phi(n)/n<=1`, for any fixed

\[
0<\alpha<1/\zeta(2),
\]

(6.4) implies that a positive proportion of `n in (X,2X]` satisfy

\[
\varphi(n)/n\ge\alpha.
\tag{6.7}
\]

Hence a positive proportion of circle pairs have `rho(c_1,c_2)>=alpha^2`.  The identity coefficient is not concentrated on a logarithmically thin support.

**Classification:** internally proved elementary lemma.

---

## 7. Why no coefficient-only fixed log or fixed K power is available

Frozen G1019 proves the elementary pointwise lower bound

\[
\frac{\varphi(c)}c\ge\frac1{2\log_2 c}.
\tag{7.1}
\]

On polynomial-size M1 circle moduli this is `K^{-o(1)}`.  In particular the local density has no uniform fixed `K^{-delta}` suppression.

The new mean theorem gives the complementary statement: on full natural circle populations the average is a positive constant.  Therefore a positive argument that merely replaces the local density by a size bound cannot manufacture a fixed negative logarithm either.

This does **not** rule out a theorem showing that the actual physical four-structure coefficient is negatively correlated with high-density circle states.  Such a theorem would be a new arithmetic covariance theorem.  The point is that the factor `rho` itself supplies no free gain.

Thus G1081's answer to “seek fixed log or K power” is:

\[
\boxed{\textbf{NO FREE LOG/K POWER FROM THE IDENTITY LOCAL-DENSITY COEFFICIENT.}}
\]

---

## 8. Four physical structures remain the only source of identity cancellation

On the exact physical identity locus the arithmetic coefficient is

\[
F_X
=\Omega_X
\mu(q_{1,X})\mu(q_{2,X})
\beta_K^\circ(b_{1,X})
\overline{\beta_K^\circ(b_{2,X})}.
\tag{8.1}
\]

Here `Omega_X` retains the common physical one-count, exact normalized localizers, and every still-live kappa/root-number factor.

The identity-projector lemma removes no physical arithmetic structure.  It says that after full circle recombination the positive local-density layer itself contributes scalar one.  Therefore any saving must come from the joint covariance of the remaining physical structures, not from counting `rho` as a fifth source of cancellation.

Frozen G1019 also shows why replacing the true centered-semiprime coefficients by generic centered arrays is not enough: such a coefficient class contains sparse-row scalar witnesses that recover the raw two-Möbius/Mertens channel.  The literal prime-product anatomy must remain theorem-visible.

---

## 9. G1020 reduces the identity theorem to distinct-semiprime insertion covariance

Frozen G1020 proves a fixed-power deletion of every term touching an internal repeated semiprime prime `p=t`.  Its gain is

\[
K^{-1/2+o(1)}.
\tag{9.1}
\]

After that deletion write

\[
\gamma_K=\beta_K^{\ne}-\lambda_K,
\tag{9.2}
\]

where `beta_K^{ne}` contains only products of two distinct primes.

The centered product is exactly

\[
\begin{aligned}
\gamma_1\overline{\gamma_2}
={}&\beta_1^{\ne}\overline{\beta_2^{\ne}}
-\lambda_1\overline{\beta_2^{\ne}}\\
&-\beta_1^{\ne}\overline{\lambda_2}
+\lambda_1\overline{\lambda_2}.
\end{aligned}
\tag{9.3}
\]

The last term has no semiprime fluctuation and recreates the raw scalar two-Möbius channel if the four terms are split by triangle inequality.

On the actual--actual level G1020 gives

\[
x_1=q_2b_1,
\qquad
x_2=q_1b_2,
\qquad
x_1-x_2=N_0\Delta,
\tag{9.4}
\]

with

\[
\mu(x_1)\mu(x_2)=\mu(q_1)\mu(q_2).
\tag{9.5}
\]

The distinct-semiprime insertion is parity preserving.  Cross-product fusion changes the arguments but supplies no new independent Möbius sign.

Consequently the sharp identity successor is the coherent zero/one/two insertion covariance, not a local-density theorem.

---

## 10. The sharpened identity successor theorem

After full physical identity-circle recombination and the G1020 square deletion, the density factors need not appear in the final theorem statement.

A sufficient identity theorem is:

> **Unweighted parity-preserving M1 insertion-covariance theorem.**  For some fixed `delta>0`, uniformly for one fixed sufficiently large adversarial even `N` and every legal compact strict-M1 physical cell after exact two-delta recombination,
> \[
> \boxed{
> \left|
> \sum_X
> \Omega_X\mu(q_{1,X})\mu(q_{2,X})
> \gamma_K(b_{1,X})
> \overline{\gamma_K(b_{2,X})}
> \right|
> \ll ARK^{2-\delta}N^{o(1)}.
> }
> \tag{10.1}
> \]
> The gain must be extracted before a positive norm or triangle inequality separates either physical Möbius factor or the zero/one/two semiprime-insertion levels.  On the two-insertion level the exact cross-product coordinates (9.4) may be used, but the one- and zero-insertion counterterms must remain coupled.

G1081 does **not** prove (10.1).

The theorem is sharper than the previous weighted local-density target: the full identity-circle density has already been evaluated exactly as the reproducing normalization.

---

## 11. Global qualification: G1078 transfer theorem is still required

It would be incorrect to conclude from Sections 3–10 that (10.1) is already the **sole global all-sector M1 gate**.

Frozen hostile G1078 proves that the G1018 transformed packet is initially an independently unfolded two-delta sum.  For a general unfolded state,

\[
E_i=X_i-q_ir_0
\]

need not vanish, and the geometric `x=r_0` term is

\[
W(r_0/R)c_{c_1}(E_1)c_{c_2}(E_2).
\tag{11.1}
\]

Only after both physical deltas are restored does (11.1) become

\[
W(r_0/R)\varphi(c_1)\varphi(c_2).
\tag{11.2}
\]

Therefore one may not apply (0.5) to a pre-recombination shell, take absolute values on its complement, and then restore the physical one-count for free.

The weakest sufficient **global** package is thus two theorems:

### T. All-sector two-delta transfer

Prove G1078's missing unfolded-to-physical transfer for the nonidentity Ramanujan remainder with a fixed `K` power, preserving both delta expansions, common one-count, both physical Möbius factors, both true centered-semiprime coefficients and all live signs until the gain.

### C. Physical identity covariance

Prove (10.1).

Only after T is established may C be promoted as the sole all-sector arithmetic survivor.

---

## 12. What G1081 proves and does not prove

### Proved / certified

1. G1078 hostile review promotes the **local** all-sector Ramanujan transform and the on-shell identity coefficient.
2. Heath-Brown Theorem 1 at `n=0` gives the exact one-circle identity normalization (0.3).
3. Two copies give the exact two-circle projector (0.5).
4. After complete physical identity-circle recombination, the local-density operator is scalar one.
5. The two-density divisor expansion contains the principal `(1,1)` mode with exact coefficient one.
6. `phi(n)/n` has dyadic mean `1/zeta(2)+O(log X/X)`.
7. The two-circle product density has mean `1/zeta(2)^2+O(log X/X)` and constant-size support on a positive proportion of circle pairs.
8. Hence the identity coefficient supplies no free fixed logarithm or fixed `K` power by positivity/support density alone.
9. Combining frozen G1020 with the projector lemma sharpens the identity theorem to the unweighted parity-preserving coherent insertion covariance (10.1).

### Not proved

1. G1018's aggregate all-sector `Q^{-1}` offidentity physical deletion;
2. the missing G1078 two-delta transfer theorem;
3. that the identity packet is already the sole global M1 survivor;
4. a fixed logarithmic saving for the physical four-structure covariance;
5. a fixed `K` power for (10.1);
6. binary Goldbach.

---

## 13. Diagnostics

`outputs/G1081/check_g1081.py` is diagnostic only.  It checks:

- 5,000 instances of the divisor identity for `phi(n)/n`;
- finite exact summatory rearrangements;
- dyadic mean convergence;
- a finite positive-density sample;
- 3,969 exact centered four-level algebra identities.

Recorded output:

```text
rho_divisor_identity_cases 5000
summatory_rearrangement_checks 7
dyadic_mean_constant_checks 5
positive_density_fraction_at_threshold_0.30 0.9396
centered_four_level_identity_checks 3969
delta_zero_projector: analytic exact consequence of Heath-Brown Theorem 1 at n=0
G1081 CHECK PASS
```

The finite checker does not prove the analytic projector or asymptotic mean; Sections 3 and 6 do.

---

## 14. Claim ledger

| Claim | G1081 verdict |
|---|---|
| one fixed adversarial even `N`; no target averaging | **PASS** |
| G1018 local all-sector Ramanujan transform | **PASS, hostile-certified by G1078** |
| G1018 aggregate all-sector physical offidentity deletion | **FAIL / NOT PROVED by G1078** |
| physical on-shell identity coefficient | **`phi(c1)phi(c2)` exact** |
| normalized density on overlap sectors | **`phi(c1)/c1 * phi(c2)/c2` exact** |
| replace product density by `phi(c1c2)/(c1c2)` | **NO in general** |
| full one-circle identity-density operator | **exactly 1** |
| full two-circle identity-density operator | **exactly 1** |
| local-density divisor principal mode | **`(d1,d2)=(1,1)` with coefficient 1** |
| dyadic mean of `phi(c)/c` | **`1/zeta(2)+o(1)`** |
| dyadic mean of product density | **`1/zeta(2)^2+o(1)`** |
| coefficient alone gives fixed `K` power | **NO** |
| coefficient alone gives a free fixed negative log on full circle populations | **NO** |
| proper divisor modes may cancel principal mode coherently | **POSSIBLE / requires new covariance theorem** |
| G1020 square layer | **fixed-power deleted** |
| cross-product semiprime fusion changes Möbius parity | **NO** |
| sharp identity theorem after recombination | **unweighted coherent insertion covariance** |
| identity theorem proved | **OPEN** |
| G1078 transfer theorem proved | **OPEN** |
| M1 | **OPEN** |
| Goldbach | **OPEN** |

---

## 15. Provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
6e7d7a5d402a6467d665c478aae0c60fd6e0a0a748811437cfc9bef01c143ce5  tasks/G1081.md
d0f32d32f3aeac92aa1074de474ea00dab7fa87ba5f03ac86bad044cda7d5690  tasks/BATCH_29_G1021_G1084_MANIFEST.md
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  outputs/G736/RESULT.md
278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e  outputs/G956/RESULT.md
dc5d86b00a3027ddddb649877597f228b5ff3b067f58557d242b7d8cef1fafef  outputs/G1017/RESULT.md
dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f  outputs/G1018/RESULT.md
13758a89e846565f65adafff6e891692e3c360124c07e3df0f309ed6fac2bb86  outputs/G1019/RESULT.md
810d7d6cf67736884a55579c2806b57688dd610f6ab801085e5694204481da34  outputs/G1020/RESULT.md
1bbdb38021c22dc22eb5b509f0be5ba466512b0b560d2dd5fefa16738d50874d  outputs/G1078/RESULT.md
1183e4e349e80e8e3c7e0a99dc13d4c234ab609c9fcf1b85a00f4da8519d6814  outputs/G736/sources/heath_brown_circle.pdf
```

No Lean/lake was used. No push was performed.

---

## Parent-facing reusable statement

> **G1081 identity-density audit.**  Hostile G1078 now certifies G1018's local all-sector Ramanujan transform but rejects its aggregate physical offidentity deletion because the transformed outer variables remain independently unfolded until both Heath-Brown deltas recombine.  On the exact physical identity locus, however, the surviving coefficient is rigorously analyzable.  Heath-Brown Theorem 1 at `n=0` gives `1=c_Q Q^-2 sum_c phi(c)h(c/Q,0)`; taking two copies gives `1=c_Q^2Q^-4 sum_{c1,c2} c1c2 [phi(c1)/c1][phi(c2)/c2] h(c1/Q,0)h(c2/Q,0)`.  Thus after complete physical identity-circle recombination the positive local-density layer is exactly the delta reproducing identity operator: it does not provide an extra fixed logarithm, `K` power, or sign.  Algebraically its double Euler expansion has a universal `(d1,d2)=(1,1)` four-structure moment with coefficient one.  Independently, `sum_{n<=X}phi(n)/n=X/zeta(2)+O(log X)`, so the two-circle density has constant dyadic mean `1/zeta(2)^2+o(1)` and is not support-sparse.  After frozen G1020 deletes the repeated-semiprime-square layer, the sharp identity theorem is therefore the **unweighted** coherent parity-preserving zero/one/two semiprime-insertion covariance with both physical Möbius factors intact.  Splitting those insertion levels recreates the raw Mertens channel; cross-product fusion preserves Möbius parity.  Globally, however, G1078's missing two-delta transfer theorem must still be proved before this identity covariance can be called the sole all-sector M1 survivor.  M1 and binary Goldbach remain open.
