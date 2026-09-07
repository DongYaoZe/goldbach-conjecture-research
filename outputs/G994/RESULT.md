# G994 RESULT — additive energy is one Schatten moment too weak; a sixth-moment inverse-prime restriction theorem would suffice

Date: 2026-09-01  
Durable child: `goldbach-g994-260901`  
Logical session: `s_816756a574056bc8af5d5c78`

## Verdict

\[
\boxed{\textbf{SHARP ENERGY OBSTRUCTION + MINIMAL SCHATTEN-MOMENT SUCCESSOR; NO M2 CLOSURE.}}
\]

G994 starts from the frozen G933 restricted-Parseval discrepancy

\[
\mathcal M_d=n_2E_d+\mathcal D_d
\]

on one fixed hard M2 level `d`, and asks whether additive energy / large-spectrum information for the inverse-prime sample set can recover the missing second prime-density logarithm.

The answer has two parts.

1. **Ordinary additive energy is intrinsically too low a moment.**  The inverse-prime set
   \[
   S_d:=\{\bar p\pmod d:p\asymp P\text{ prime}\}
   \]
   is not low-energy at diagonal scale.  Since `P<d`, its elements are distinct, and if `n=|S_d|`, then exactly
   \[
   E_+(S_d)-n^2
   \ge \frac{(n^2-n)^2}{d-1}.
   \]
   As `n\asymp P/\log P` and `P^2=dH` at power scale, the off-diagonal energy is already larger than the literal diagonal by a factor at least
   \[
   \frac{n^2}{d}\asymp \frac{H}{(\log P)^2},
   \]
   which is a fixed power on every strict M2 cell.  Thus the phrase “thin inverse-prime difference set” must not be interpreted as a Sidon/near-diagonal additive-energy statement.

2. **The G933 pure `L^2` difference-energy criterion is stronger than random-scale energy and is coefficient-blind impossible on the flat physical support.**  On the G867 large-divisor branch the frequency map
   \[
   (h,p_1)\longmapsto h\bar p_1\pmod d
   \]
   is injective.  Let `U_d` be this occupied set and put
   \[
   m:=|U_d|\asymp \frac{HP}{\log P}
   \]
   in the flat prime-indicator model.  Its difference multiplicity `r_U(k)` satisfies
   \[
   \sum_{k\ne0}r_U(k)^2
   \ge \frac{(m^2-m)^2}{d-1}.
   \]
   But G933's sufficient full-second-log energy target, specialized to flat coefficients, is
   \[
   \sum_{k\ne0}r_U(k)^2
   \ll \frac{dm^2}{n(\log P)^4}.
   \]
   The unavoidable lower floor divided by this target has scale
   \[
   \boxed{
   \frac{m^2n(\log P)^4}{d^2}
   \asymp
   \frac{H^2P^3\log P}{d^2}
   =\frac{P^7\log P}{d^4}
   =d^{7\beta-4+o(1)}\log P.
   }
   \]
   Therefore it diverges for every fixed
   \[
   \frac47<\beta<\frac7{12},
   \]
   and even at the formal lower endpoint `beta=4/7` there is a logarithmic excess.  Hence no theorem depending only on the support geometry / absolute additive energy of `U_d` can prove G933's criterion (933.21).  Actual oscillatory material coefficients could still lower their **weighted** autocorrelation energy; G994 does not rule that out.

The useful positive conclusion is a precise moment escalation.  Write the inverse-prime restriction matrix

\[
K_d(s,u)=e_d(us),
\qquad s\in S_d,\ u\in U_d.
\]

For the actual physical coefficient vector `c_u=a_hb_1(p_1)`, G933's sampled moment is exactly

\[
\mathcal M_d=\|K_dc\|_2^2,
\qquad E_d=\|c\|_2^2.
\]

Thus the full second sampled logarithm follows from

\[
\boxed{\|K_d\|_{op}^2\ll d(\log P)^{-2}.}
\tag{994.OP}
\]

Let `R_d=K_dK_d^*`.  Ordinary additive energy / fourth-moment control corresponds to the Schatten-4 quantity `tr(R_d^2)`.  Its unavoidable power-mean floor is

\[
\operatorname{tr}(R_d^2)\ge n m^2.
\]

Consequently the best possible diagonal-scale Schatten-4 strategy can only imply

\[
\|K_d\|_{op}^2\lesssim m n^{1/2}(\log N)^{O(1)}.
\]

Relative to the desired `d/(log P)^2`, the power exponent is

\[
\boxed{\frac72\beta-2,}
\]

which is `0` at `beta=4/7` and rises to `1/24` at `beta=7/12`.  So **the fourth moment is exactly one moment too weak throughout strict M2**.

By contrast, if one proves the natural diagonal-scale sixth-moment estimate

\[
\boxed{
\operatorname{tr}(R_d^3)
\ll n m^3(\log N)^C
}
\tag{994.S6}
\]

for any fixed `C`, then

\[
\|K_d\|_{op}^2
\le \operatorname{tr}(R_d^3)^{1/3}
\ll m n^{1/3}(\log N)^{C/3}.
\]

At power scale the ratio to `d/(log P)^2` is

\[
d^{\frac{10}{3}\beta-2+o(1)}(\log N)^{O(1)}.
\]

On the full strict M2 interval this exponent ranges from

\[
-\frac{2}{21}
\quad\text{to}\quad
-\frac1{18}.
\]

Therefore (994.S6) gives a **fixed-power margin** over every fixed logarithmic restoration cost and implies G933's full second-log target.  Among integer Schatten moments with a diagonal-scale estimate

\[
\operatorname{tr}(R_d^r)\ll n m^r(\log N)^C,
\]

`r=3` is the first one that can work uniformly: the general power condition is

\[
\left(3+\frac1r\right)\beta<2.
\]

For `r=2` this requires `beta<4/7`; for `r=3` it holds with fixed room all the way through `beta<7/12`.

Thus G994 replaces the vague target “prove small additive energy for inverse primes” by the sharper theorem:

> **M2 inverse-prime six-cycle restriction theorem.**  On every hard G867/G933 level, with the actual inverse-prime row set and the injective physical `(h,p_1)` frequency columns, prove the diagonal-scale sixth singular moment (994.S6), with any fixed polylogarithmic loss, uniformly at one fixed adversarial target `N` and with all physical one-count/localizer restrictions retained.

Equivalently, a singular-value large-spectrum form is enough.  If `lambda_j` are the eigenvalues of `R_d`, (994.S6) gives

\[
\#\{j:\lambda_j\ge d(\log P)^{-2}\}
\ll
\frac{n m^3(\log N)^{C+6}}{d^3}.
\]

Its power exponent is

\[
10\beta-6\in\left(-\frac27,-\frac16\right),
\]

so the right side tends to zero by a fixed power.  Hence no singular value can reach the forbidden threshold.

No theorem proving (994.S6) is established here.  G994 therefore **does not close M2**.  Its contribution is to prove that ordinary additive energy is the wrong normalization, identify the exact coefficient-blind energy floor, and isolate the first matrix moment whose natural diagonal scale is genuinely strong enough.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency and chronology gate

G994 is not STRICT BLIND.  The following positive project inputs were read frozen/hash-valid:

- G933 RESULT SHA-256 `4C47A5B181067E17E8DE53CBEBBED2C3B3E620B4E98ED84ADF952902CF725AF4`;
- G935 RESULT SHA-256 `36DC6B386A97D7F48AF3612BE56A996730C7E6A9F02EA40F7D989709311C14A2`;
- G878 RESULT SHA-256 `4E578F8C328948D680F18EE08266AEF2AB5AE68C5F1651456721A4B5070704F1`;
- G867 RESULT SHA-256 `352A1A01714FC57095709F2E1A99622FB0FD12BDDC85979795307ADB23582BA0`.

Route421 was read as the current maintained parent frontier.  It records that the G933 discrepancy is the live restricted-Parseval/matrix target on the top M2 face.

At the dependency check, sibling G989 had only checker artifacts and no `RESULT.md`; none of its mathematics was used.

No external theorem is used positively in G994.  Every new promoted statement below is elementary finite-group algebra, Cauchy/Parseval, or spectral power-mean reasoning.  Therefore there is no external correction/withdrawal status to audit for a positive theorem attachment.

The Goldbach target `N` is fixed and adversarial throughout.  G994 begins after G867's legal positive `p_2` Cauchy step and never attempts to reuse a Möbius/kappa/root-number sign erased by that chronology.

---

## 2. Frozen G933/G867 packet and scales

On the hard large-divisor M2 branch, G867 gives

\[
d>8HP,
\qquad P<d,
\qquad P\gg H,
\]

and proves that

\[
(h,p_1)\mapsto C_dh\bar p_1\pmod d
\]

is injective; the fixed `C_d` is a unit and may be removed by a residue permutation.

G933 writes

\[
A_d(x)=\sum_{h\asymp H}a_h\sum_{p_1\asymp P}b_1(p_1)e_d(C_dh\bar p_1x),
\]

\[
E_d=\sum_{h,p_1}|a_hb_1(p_1)|^2,
\]

and for the second physical prime set

\[
S_d=\{\bar p_2:p_2\in\mathcal P_2\},
\qquad n:=|S_d|\asymp \frac P{L},
\qquad L:=\log P,
\]

\[
\mathcal M_d=\sum_{s\in S_d}|A_d(s)|^2.
\]

On the top hard level, at power scale,

\[
P=d^{\beta+o(1)},
\qquad H=\frac{P^2}{d}=d^{2\beta-1+o(1)},
\qquad \frac47<\beta<\frac7{12}.
\tag{994.1}
\]

The full second sampled logarithm asked for by G933 is

\[
\boxed{\mathcal M_d\ll \frac{dE_d}{L^2}.}
\tag{994.2}
\]

All fixed polylogarithmic cell/localizer enlargements below are harmless in the power comparisons; they are never silently promoted to negative logarithms.

---

## 3. Exact additive-energy floor for inverse-prime samples

Because `P<d`, distinct primes in the dyadic packet are distinct modulo `d`, hence their inverses are distinct.  Thus `S_d` is an honest set of size `n`.

For `t mod d` define

\[
r_S(t):=\#\{(s_1,s_2)\in S_d^2:s_1-s_2=t\}.
\]

Then

\[
r_S(0)=n,
\qquad
\sum_{t\ne0}r_S(t)=n^2-n.
\]

Cauchy over the `d-1` nonzero differences gives the exact universal lower bound

\[
\boxed{
\sum_{t\ne0}r_S(t)^2
\ge \frac{(n^2-n)^2}{d-1}.
}
\tag{994.3}
\]

Therefore

\[
\boxed{
E_+(S_d)
:=\sum_t r_S(t)^2
\ge n^2+\frac{(n^2-n)^2}{d-1}.
}
\tag{994.4}
\]

At M2 scale

\[
\frac{n^2/d}{1}
\asymp
\frac{P^2}{dL^2}
=\frac{H}{L^2}.
\tag{994.5}
\]

Since `H=d^{2 beta-1+o(1)}` and `beta>1/2`, (994.5) grows by a fixed power.  Hence even the *unweighted inverse-prime set itself* has a large ambient-density difference-energy floor.  This is not special arithmetic structure; it is forced by putting more than about `sqrt(d)` points into a group of size `d`.

**Classification:** new proved lemma / exact finite-group obstruction.

---

## 4. Exact weighted autocorrelation floor

The same point has a coefficient-sensitive form that is useful for G933.

Let the injective occupied frequencies be `u in U_d`, with arbitrary complex coefficients `c_u`, and define

\[
C_c(k):=\sum_{u-v=k}c_u\overline{c_v},
\qquad
E:=C_c(0)=\sum_u|c_u|^2,
\qquad
T:=\sum_uc_u.
\]

Every ordered pair `(u,v)` occurs in exactly one difference class, so

\[
\sum_kC_c(k)=|T|^2.
\]

Hence

\[
\sum_{k\ne0}C_c(k)=|T|^2-E.
\]

Cauchy gives

\[
\boxed{
\sum_{k\ne0}|C_c(k)|^2
\ge
\frac{\bigl||T|^2-E\bigr|^2}{d-1}.
}
\tag{994.6}
\]

Thus a weighted energy theorem can beat the set-energy floor only by using genuine cancellation in the actual physical coefficient total `T`.  Merely knowing the support is thin or injective is insufficient.

G994 does **not** assert that the actual material coefficient has large `T`; no such identity is needed.  Equation (994.6) is a guardrail against coefficient-blind energy arguments.

**Classification:** new proved lemma.

---

## 5. Flat physical support refutes the G933 support-energy criterion

Take the flat model `c_u=1` on the full injective physical support

\[
U_d=\{h\bar p_1:h\asymp H,\ p_1\asymp P\text{ prime}\},
\]

so

\[
m:=|U_d|\asymp \frac{HP}{L},
\qquad E=m,
\qquad C_c(k)=r_U(k).
\]

The universal difference floor is

\[
\sum_{k\ne0}r_U(k)^2
\ge \frac{(m^2-m)^2}{d-1}.
\tag{994.7}
\]

G933's sufficient criterion (933.21), with one full second sampled logarithm, specializes to

\[
\sum_{k\ne0}r_U(k)^2
\ll \frac{dm^2}{nL^4}.
\tag{994.8}
\]

The lower-bound/target ratio is

\[
\begin{aligned}
\frac{m^4/d}{dm^2/(nL^4)}
&\asymp \frac{m^2nL^4}{d^2}\\
&\asymp \frac{H^2P^3L}{d^2}\\
&=\frac{P^7L}{d^4}\\
&=d^{7\beta-4+o(1)}L.
\end{aligned}
\tag{994.9}
\]

At the two formal endpoints,

\[
7\cdot\frac47-4=0,
\qquad
7\cdot\frac7{12}-4=\frac1{12}.
\]

Therefore (994.8) is impossible as a coefficient-uniform/support-only theorem on every strict M2 cell.  The failure is polynomial except at the lower boundary, where a positive logarithm remains.

This does **not** contradict G933: (933.21) was stated as a sufficient criterion for the actual weighted vector, not as a claimed coefficient-uniform theorem.  G994 shows that pursuing it through pure set additive energy is overstrong.

**Classification:** new proved architecture no-go.

---

## 6. Exact partial-Fourier matrix formulation

Let

\[
S_d=\{\bar p_2\},
\qquad
U_d=\{C_dh\bar p_1\},
\]

and define the unnormalized partial Fourier matrix

\[
\boxed{
K_d(s,u):=e_d(us),
\qquad s\in S_d,\ u\in U_d.
}
\tag{994.10}
\]

Place the physical factorable coefficients into the column vector

\[
c_u=a_hb_1(p_1).
\]

G867 injectivity makes this assignment unambiguous.  Then exactly

\[
(K_dc)(s)=A_d(s),
\]

and hence

\[
\boxed{
\mathcal M_d=\|K_dc\|_2^2,
\qquad E_d=\|c\|_2^2.
}
\tag{994.11}
\]

Therefore the uniform operator estimate

\[
\boxed{
\|K_d\|_{op}^2\ll dL^{-2}
}
\tag{994.12}
\]

implies (994.2) immediately.  It is stronger than necessary because G933 only needs the actual factorable physical vector `c`, but it is a clean theorem interface.

The exact centered G933 matrix is

\[
G_d:=K_d^*K_d-nI.
\tag{994.13}
\]

Its off-diagonal entry at columns `u,v` is

\[
\widehat\mu_d(u-v),
\]

where

\[
\mu_d(x)=1_{S_d}(x)-n/d.
\]

Thus G933's `D_d` is exactly `c^*G_dc`.

**Classification:** exact reformulation.

---

## 7. Why additive energy / Schatten-4 is exactly insufficient

Put

\[
R_d:=K_dK_d^*.
\]

It is positive semidefinite of size `n x n`, and every row of `K_d` has squared norm `m`, so

\[
\operatorname{tr}R_d=nm.
\tag{994.14}
\]

If `lambda_1,...,lambda_n>=0` are its eigenvalues, convexity gives, for every integer `r>=1`,

\[
\boxed{
\operatorname{tr}(R_d^r)
=\sum_j\lambda_j^r
\ge n\left(\frac1n\sum_j\lambda_j\right)^r
=n m^r.
}
\tag{994.15}
\]

For `r=2`,

\[
\operatorname{tr}(R_d^2)
=\sum_{s,t\in S_d}
\left|\sum_{u\in U_d}e_d(u(s-t))\right|^2.
\tag{994.16}
\]

This is the natural additive-energy / fourth-singular-moment level.  Even a best-possible diagonal-scale theorem

\[
\operatorname{tr}(R_d^2)\ll nm^2L^C
\tag{994.17}
\]

would give only

\[
\|K_d\|_{op}^2
=\lambda_{max}
\le \operatorname{tr}(R_d^2)^{1/2}
\ll m n^{1/2}L^{C/2}.
\tag{994.18}
\]

Now

\[
m\asymp \frac{HP}{L},
\qquad n\asymp \frac P L.
\]

Ignoring fixed logarithms, the ratio in (994.18) to `dL^{-2}` has power

\[
\frac{H P^{3/2}}d
=\frac{P^{7/2}}{d^2}
=d^{\frac72\beta-2+o(1)}.
\tag{994.19}
\]

At `beta=4/7` the exponent is exactly `0`; at `beta=7/12` it is `1/24`.  The actual log factors worsen the lower endpoint rather than save it.

Hence an ordinary additive-energy theorem, even at its natural diagonal scale, cannot prove the desired restriction norm on any fixed strict M2 cell.

This is stronger than saying “we do not know a sharp energy bound”: **the moment order itself is insufficient.**

**Classification:** new proved moment-order obstruction.

---

## 8. The minimal integer moment that is sufficient

Suppose for some integer `r>=2` one has the natural diagonal-scale moment theorem

\[
\boxed{
\operatorname{tr}(R_d^r)
\ll n m^rL^C.
}
\tag{994.Mr}
\]

Then

\[
\|K_d\|_{op}^2
\le \operatorname{tr}(R_d^r)^{1/r}
\ll m n^{1/r}L^{C/r}.
\tag{994.20}
\]

At power scale,

\[
\frac{m n^{1/r}}d
=d^{(3+1/r)\beta-2+o(1)}.
\tag{994.21}
\]

Therefore `(994.Mr)` beats `d/L^2` uniformly on a fixed beta-cell whenever

\[
\boxed{
\left(3+\frac1r\right)\beta<2.
}
\tag{994.22}
\]

Equivalently,

\[
r>\frac{\beta}{2-3\beta}.
\tag{994.23}
\]

For the full M2 interval:

- `r=2`: threshold is `beta<4/7`; therefore it is exactly insufficient;
- `r=3`: exponent is
  \[
  \frac{10}{3}\beta-2,
  \]
  which ranges from `-2/21` to `-1/18`.

Thus

\[
\boxed{r=3\text{ is the minimal integer Schatten moment sufficient on all strict M2 cells.}}
\tag{994.24}
\]

Any fixed power of `log N` in the sixth-moment theorem is swallowed by the worst fixed-power margin `d^{-1/18}`.

**Classification:** new proved sufficient-criterion / minimal-moment lemma.  The required sixth-moment upper bound itself remains OPEN.

---

## 9. Exact six-cycle form of the successor theorem

Define the column Fourier sum

\[
F_U(t):=\sum_{u\in U_d}e_d(ut).
\]

Since

\[
R_d(s,t)=F_U(s-t),
\]

we have exactly

\[
\boxed{
\operatorname{tr}(R_d^3)
=
\sum_{s_1,s_2,s_3\in S_d}
F_U(s_1-s_2)
F_U(s_2-s_3)
F_U(s_3-s_1).
}
\tag{994.25}
\]

Expanding the three `F_U` factors gives

\[
\boxed{
\sum_{\substack{s_1,s_2,s_3\in S_d\\u_1,u_2,u_3\in U_d}}
 e_d\!\left(
 s_1(u_1-u_3)
+s_2(u_2-u_1)
+s_3(u_3-u_2)
 \right).
}
\tag{994.26}
\]

Substituting the physical coordinates

\[
s_i=\overline{p_{2,i}},
\qquad
u_j=C_dh_j\overline{p_{1,j}}
\]

shows exactly what a successful theorem must see: three inverse-prime sample rows coupled cyclically to three physical material-prime frequency columns **before** a Schatten-4/Cauchy collapse.

The lower bound (994.15) with `r=3` shows that the scale `n m^3` is unavoidable.  Hence (994.S6) asks for the correct diagonal scale up to fixed logarithms; it is not an unrealistically small moment.

This is the parent-useful successor generated by G994.

---

## 10. Singular-value large-spectrum version

Let the eigenvalues of `R_d` be `lambda_j>=0`.  A direct large-spectrum theorem equivalent in strength to (994.S6) is a cubic tail estimate of the shape

\[
\#\{j:\lambda_j\ge T\}
\ll \frac{n m^3L^C}{T^3}.
\tag{994.27}
\]

At the forbidden threshold

\[
T=dL^{-2},
\]

this gives

\[
\#\{j:\lambda_j\ge dL^{-2}\}
\ll
\frac{n m^3L^{C+6}}{d^3}.
\tag{994.28}
\]

The power exponent of the right side is

\[
10\beta-6,
\]

with endpoint values

\[
-\frac27,
\qquad
-\frac16.
\]

Thus the right side is eventually `<1`, proving (994.12).

This singular-value formulation is materially different from a marginal Fourier large-spectrum estimate for `S_d`.  The latter sees one set at a time; (994.27) is a **joint row-column restriction theorem**.

---

## 11. Why inverse-prime Fourier fourth moment alone does not solve the matrix problem

For the centered inverse-prime sampling measure

\[
\mu_d(x)=1_{S_d}(x)-n/d,
\]

its nonzero Fourier coefficients are

\[
\widehat\mu_d(k)=\sum_{s\in S_d}e_d(ks).
\]

Parseval gives exactly

\[
\boxed{
\sum_{k\ne0}|\widehat\mu_d(k)|^2
=dn-n^2.
}
\tag{994.29}
\]

and additive-energy Fourier inversion gives

\[
\boxed{
\sum_{k\ne0}|\widehat\mu_d(k)|^4
=dE_+(S_d)-n^4.
}
\tag{994.30}
\]

Cauchy on the `d-1` nonzero Fourier modes forces

\[
\sum_{k\ne0}|\widehat\mu_d(k)|^4
\ge
\frac{(dn-n^2)^2}{d-1}
\asymp dn^2.
\tag{994.31}
\]

Therefore even an optimal diagonal-scale upper bound `O(d n^2 L^C)` would yield only

\[
\#\{k:|\widehat\mu_d(k)|\ge T\sqrt n\}
\ll \frac{dL^C}{T^4}.
\tag{994.32}
\]

At the natural square-root threshold `T=1`, this allows a positive proportion of all additive frequencies.  So the one-set fourth moment does not make the relevant large spectrum sparse.  This is the additive analogue of G935's square-root-scale joint-spectrum obstruction.

The needed gain must come from the **joint six-cycle geometry** of rows and physical columns, or from an equivalent direct factorable-vector covariance theorem.

**Classification:** exact Parseval identities + proved marginal-large-spectrum no-go.

---

## 12. Relation to G933, G935 and G878

G994 is consistent with but distinct from the earlier frozen obstructions.

- **G933:** identified `D_d` as a covariance of the physical difference spectrum with inverse-prime Fourier coefficients and proposed the strong `L^2` energy criterion (933.21).  G994 proves that criterion cannot be reached coefficient-blind from support additive energy; it is below the flat difference-energy floor.
- **G935:** showed that marginal multiplicative-character large spectra do not control same-character overlap at square-root scale.  G994 finds the additive-matrix analogue: marginal inverse-prime fourth moment is too low a moment, while a joint sixth singular moment has the correct exponent.
- **G878:** showed the same-prime-character fourth moment is genuinely diagonal-saturated and that ordinary positive large sieve loses `H`.  G994 explains why merely moving to additive energy does not lower the difficulty; the first potentially sufficient partial-Fourier moment is one order higher.

These are alternate theorem coordinates, not independent gains to be multiplied.

---

## 13. Finite diagnostics

`outputs/G994/CHECKER.py` uses only the Python standard library and verifies:

1. the exact endpoint exponent ledgers:
   - energy-floor/G933-target ratio exponent `7 beta-4`: `0` to `1/12`;
   - Schatten-4 operator exponent `(7/2) beta-2`: `0` to `1/24`;
   - Schatten-6 operator exponent `(10/3) beta-2`: `-2/21` to `-1/18`;
   - sixth-moment singular-tail count exponent `10 beta-6`: `-2/7` to `-1/6`;
2. exact Cauchy difference-energy floors on small prime-modulus inverse-prime sets and flat physical sets;
3. exact centered inverse-prime Parseval and fourth-moment identities;
4. a tiny partial-Fourier matrix check of the universal moment floors `tr R^2>=n m^2` and `tr R^3>=n m^3`.

The current output begins

```text
G994_CHECKER_PASS
```

and includes flat finite examples such as

```text
finite (10007, 199, 3, 33, 99, 1160, 18858, 6)
```

meaning `d=10007`, prime scale `P=199`, material scale `H=3`, inverse-prime sample size `33`, flat physical frequency size `99`, inverse-sample off-energy `1160`, physical flat off-energy `18858`, and maximum nonzero difference multiplicity `6`.

A separate exploratory diagnostic (not part of the promoted proof) computed the actual partial-Fourier matrix for `d=10007` and `d=50021`.  In both cases the true top singular value squared was already below `d/(log P)^2`, while the Schatten-4 proxy was above it.  This is finite evidence only, but it illustrates exactly the G994 message: **the operator can be good while the additive-energy proxy is too crude.**

No finite computation is used to prove an asymptotic claim.

---

## 14. Claim ledger

| Claim | G994 status |
|---|---|
| G933 restricted-Parseval split / full-second-log target | **frozen/hash-valid input** |
| G867 injectivity of `(h,p_1)->h p_1^{-1}` on hard level | **frozen/hash-valid input** |
| inverse-prime additive-energy floor (994.3)-(994.4) | **NEW PROVED LEMMA** |
| inverse-prime set is near-Sidon at M2 scale | **REFUTED** |
| weighted autocorrelation floor (994.6) | **NEW PROVED LEMMA** |
| support-only G933 energy criterion can hold uniformly | **REFUTED by flat injective support model** |
| exact partial-Fourier matrix formulation (994.10)-(994.13) | **NEW PROVED LEMMA** |
| diagonal-scale Schatten-4/additive-energy method closes M2 | **NO; proved moment-order obstruction** |
| general moment criterion `(3+1/r) beta<2` | **NEW PROVED LEMMA** |
| `r=3` is minimal integer moment sufficient on full strict M2 strip | **NEW PROVED LEMMA** |
| sixth-moment bound (994.S6) itself | **OPEN / NOT PROVED** |
| sixth-moment bound would imply full second sampled log | **PROVED CONDITIONAL SUFFICIENCY** |
| marginal inverse-prime Fourier fourth moment alone suffices | **NO; square-root-scale tail remains dense** |
| M2 closed | **NO** |
| binary Goldbach | **OPEN** |

---

## 15. Parent-facing successor theorem

The sharp G994 successor is:

> **Six-cycle inverse-prime restriction theorem.**  Let `d` be a hard M2 large-divisor level on the G867/G933 top branch.  Let
> \[
> S_d=\{\bar p_2:p_2\asymp P\text{ in the exact physical prime support}\},
> \]
> and let
> \[
> U_d=\{C_dh\bar p_1:(h,p_1)\text{ in the exact physical material-prime support}\}.
> \]
> G867 makes `U_d` injective.  With `K_d(s,u)=e_d(us)`, prove for some fixed `C`
> \[
> \boxed{
> \operatorname{tr}\bigl((K_dK_d^*)^3\bigr)
> \ll |S_d|\,|U_d|^3(\log N)^C.
> }
> \]
> The theorem must be uniform for one fixed adversarial target `N`, retain the actual one-count/gcd/localizer support, and must not recover any sign already erased before G933.  Any fixed logarithmic loss is acceptable.  This bound implies
> \[
> \|K_d\|_{op}^2\ll d(\log P)^{-2}
> \]
> by a fixed power throughout `4/7<beta<7/12`, hence supplies G933's full second sampled logarithm.

A theorem only for `tr((K K^*)^2)` cannot do this; `r=3` is the first integer moment with enough conductor power.

This is a substantially more precise target than “improve additive energy of inverse primes.”

---

## 16. Provenance

Project inputs:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G994.md` — final hash recorded in `SOURCE_MANIFEST.txt`;
- G933 RESULT — `4C47A5B181067E17E8DE53CBEBBED2C3B3E620B4E98ED84ADF952902CF725AF4`;
- G935 RESULT — `36DC6B386A97D7F48AF3612BE56A996730C7E6A9F02EA40F7D989709311C14A2`;
- G878 RESULT — `4E578F8C328948D680F18EE08266AEF2AB5AE68C5F1651456721A4B5070704F1`;
- G867 RESULT — `352A1A01714FC57095709F2E1A99622FB0FD12BDDC85979795307ADB23582BA0`;
- Route421 parent frontier — final hash recorded in `SOURCE_MANIFEST.txt`.

No external literature theorem is used positively.  No Lean/lake command was run.  No push was performed.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
