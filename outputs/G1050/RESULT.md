# G1050 RESULT — reconciliation of the M2 sixth moments and the correct six-cycle target

Date: 2026-09-01
Task: G1050 — Six-cycle/Schatten-6 M2 theorem audit and construction
Status: **RECONCILIATION PASS + SHARPENED SIX-CYCLE SUCCESSOR; THE SIX-CYCLE THEOREM ITSELF REMAINS OPEN.**

## 0. Executive verdict

G994 and G995 are compatible. They study different sixth moments.

On one frozen hard M2 level `d`, let

\[
S_d=\{\bar p_2\pmod d:p_2\in\mathcal P_2\},\qquad n:=|S_d|\asymp P/L,
\]

and, using G867 injectivity on `d>8HP`,

\[
U_d=\{C_dh\bar p_1\pmod d:(h,p_1)\text{ in the physical support}\},
\qquad m:=|U_d|\asymp HP/L,
\]

where `L=log P`, `P=d^{beta+o(1)}`, `H=P^2/d=d^{2 beta-1+o(1)}`, and

\[
\frac47<\beta<\frac7{12}.
\]

Define the unnormalized partial Fourier matrix

\[
K_d(s,u)=e_d(su),\qquad s\in S_d,\ u\in U_d,
\]

and `R_d=K_dK_d^*`. The coefficient-uniform G933 target follows from

\[
\boxed{\|K_d\|_{op}^2\ll dL^{-2}.}
\tag{1050.1}
\]

The conclusions are:

1. **G994's matrix Schatten-6 criterion is valid.** A bound
   \[
   \operatorname{tr}(R_d^3)\ll n m^3L^C
   \tag{1050.2}
   \]
   gives
   \[
   \|K_d\|_{op}^2\le \operatorname{tr}(R_d^3)^{1/3}
   \ll m n^{1/3}L^{C/3},
   \]
   and the ratio to `dL^{-2}` has power exponent
   \[
   \frac{10}{3}\beta-2< -\frac1{18}
   \]
   at the worst M2 endpoint. Thus every fixed logarithmic loss is swallowed by a fixed conductor power.

2. **G995's scalar sixth-moment no-go is also valid.** The same-character mixed positive moment
   \[
   M_6(d)=\frac1{\phi(d)}\sum_\chi |H(\chi)|^2|P_1(\chi)|^2|P_2(\chi)|^2
   \]
   at diagonal strength `M_6\ll A_2B_1B_2L^C` yields only
   \[
   |T_d|\ll P^2L^{-1+O(1)},
   \]
   not `P^2L^{-2}`. To reach the latter through this scalar Hölder architecture one needs an additional `L^{-2}` below diagonal strength in `M_6` itself. Raising the marginal positive moment order does not create a new physical prime-density factor.

3. **The matrix six-cycle theorem may be substantially weaker than G994 stated.** If
   \[
   \operatorname{tr}(R_d^3)
   \ll n m^3 d^{\theta}L^C,
   \tag{1050.3}
   \]
   then (1050.1) still follows whenever
   \[
   \boxed{\theta<6-10\beta.}
   \tag{1050.4}
   \]
   Hence one uniform sufficient target over the whole strict strip is
   \[
   \boxed{
   \operatorname{tr}(R_d^3)
   \ll n m^3 d^{1/6-\varepsilon}L^C
   }
   \tag{1050.5}
   \]
   for any fixed `epsilon>0`. Diagonal scale corresponds to `theta=0` and is stronger than necessary.

4. The weakest direct cubic-trace threshold is simply
   \[
   \boxed{
   \operatorname{tr}(R_d^3)\ll d^3L^{-6}
   }
   \tag{1050.6}
   \]
   before any additional fixed logarithmic restoration budget. Indeed `lambda_max(R_d)^3<=tr(R_d^3)`. A parent theorem may request extra fixed powers of `L^{-1}` in (1050.6) to pay a known restoration ledger.

5. **No proof of (1050.5) or (1050.6) is obtained.** The exact six-cycle expansion shows why the obvious proof attempts fail. The two-equal-row sector is exactly a restricted fourth-moment term. Completing that remaining row family to all residues gives a contribution whose ratio to the needed cubic threshold is
   \[
   d^{7\beta-4+o(1)}L^3,
   \]
   which is polynomially too large for every strict `beta>4/7` and still logarithmically too large at the formal endpoint. Likewise, combining even a hypothetical diagonal-scale Schatten-4 theorem with only the full-Fourier spectral cap `lambda_max<=d` lands at the same `7 beta-4` wall.

Thus the correct six-cycle theorem must use genuinely cubic closed-cycle information. It cannot be manufactured by a scalar diagonal sixth moment, by a fourth moment followed by the trivial Fourier cap, or by opening the six-cycle and completing the two-equal-row sector independently.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency and chronology gate

The following inputs were independently rehashed and found read-only with matching sidecars before positive use:

- G994 RESULT — `783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46`;
- G995 RESULT — `9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b`;
- G933 RESULT — `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- G867 RESULT — `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G936 RESULT — `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`.

The maintained Route421 frontier has SHA-256

`64ee20057addd359bcb675ed451af612b954afecf43119d591d205b01260a32c`.

Task G1050 has SHA-256

`327703a40f0e001abe620e2dd5f1129144a28d7ccbec25ed5d33911efadede27`,

and the research protocol has SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

No new external theorem is used positively in G1050. G936 is used only as frozen project-level literature context: it found no current black box matching the fixed-`d` M2 matrix/covariance interface. All new G1050 claims are finite Fourier algebra, spectral inequalities, and exact exponent bookkeeping. Therefore no new external correction/withdrawal audit is required.

The target `N` is fixed and adversarial throughout. G1050 starts after the legal G867 one-sided `p_2` Cauchy step. No physical Möbius, kappa, root-number, or Buchstab sign erased before that positive step is reconstructed or reused.

---

## 2. Exact matrix packet and why it is stronger than necessary

G933 writes

\[
A_d(x)=\sum_{h,p_1}c_{h,p_1}e_d(C_dh\bar p_1x),
\qquad
E_d=\sum_{h,p_1}|c_{h,p_1}|^2,
\]

and samples only at `x=\bar p_2`:

\[
\mathcal M_d=\sum_{p_2\in\mathcal P_2}|A_d(\bar p_2)|^2.
\]

On `d>8HP`, G867 proves `(h,p_1)->C_dh\bar p_1 mod d` is injective. Hence the physical coefficient vector may be indexed by `u in U_d`; write it as `c=(c_u)`. Then exactly

\[
\mathcal M_d=\|K_dc\|_2^2,
\qquad
E_d=\|c\|_2^2.
\tag{1050.7}
\]

Thus (1050.1) implies the desired G933 full-second-log sampled estimate uniformly for every coefficient vector supported on the physical columns. This is deliberately stronger than the actual factorable-vector theorem. Any failure to prove (1050.1) does not rule out a theorem only for the physical `c_u`.

The sizes are

\[
n\asymp \frac PL,
\qquad
m\asymp \frac{HP}{L}
=\frac{P^3}{dL}.
\tag{1050.8}
\]

Since `H` is a positive power on every strict M2 cell, `m/n\asymp H` is a positive power: the matrix has many more occupied physical columns than inverse-prime sample rows.

---

## 3. Reconciliation theorem: matrix Schatten-6 versus scalar mixed sixth moment

### 3.1 The matrix theorem

Let `lambda_1,...,lambda_n>=0` be the eigenvalues of `R_d=K_dK_d^*`. Then

\[
\|K_d\|_{op}^2=\lambda_{max},
\qquad
\operatorname{tr}(R_d^r)=\sum_j\lambda_j^r.
\]

If for an integer `r>=2`

\[
\operatorname{tr}(R_d^r)
\ll n m^r d^{\theta}L^C,
\tag{1050.9}
\]

then

\[
\|K_d\|_{op}^2
\ll m n^{1/r}d^{\theta/r}L^{C/r}.
\tag{1050.10}
\]

Using (1050.8), the power ratio to `dL^{-2}` is

\[
\boxed{
 d^{(3+1/r)\beta-2+\theta/r+o(1)}.
}
\tag{1050.11}
\]

Therefore the exact power condition is

\[
\boxed{
\theta<2r-(3r+1)\beta.
}
\tag{1050.12}
\]

For `r=2`, `theta=0` requires `beta<4/7` and hence misses the strict M2 strip. For `r=3`, `theta=0` requires `beta<3/5`, which contains the whole M2 strip. More precisely the available excess is

\[
\theta<6-10\beta,
\]

ranging from `2/7` at `beta=4/7` to `1/6` at `beta=7/12`. This proves (1050.4)-(1050.5).

This is the exact sense in which a matrix Schatten-6 theorem is "one moment higher" than additive energy.

### 3.2 The scalar theorem

G995's scalar character packet has

\[
T_d=\frac1q\sum_\chi
\Gamma_d(\chi)H(\chi)P_1(\chi)P_2(\chi),
\qquad q\asymp d.
\]

Cauchy with Gauss Plancherel gives

\[
|T_d|^2\le qM_6(d),
\]

where

\[
M_6(d)=\frac1q\sum_\chi
|H(\chi)|^2|P_1(\chi)|^2|P_2(\chi)|^2.
\]

At diagonal strength

\[
M_6(d)\ll A_2B_1B_2L^C,
\qquad
A_2\asymp H,
\quad B_i\asymp P/L,
\]

we obtain

\[
|T_d|\ll \sqrt{dH}\,\frac P L L^{C/2}
=\frac{P^2}{L}L^{C/2}.
\tag{1050.13}
\]

The desired shell strength is `P^2/L^2`. Thus this scalar route needs

\[
M_6(d)\ll A_2B_1B_2L^{-2}
\tag{1050.14}
\]

before harmless fixed losses: two logarithms below its ordinary diagonal scale.

There is no contradiction with (1050.2). The matrix trace contains three independent copies of the **sampling rows** and three copies of the **frequency columns**, and its cubic root converts the row count to `n^{1/3}`. The scalar moment instead applies Hölder to the one physical linear packet; each prime polynomial contributes its square-root counting density, so the two prime families jointly provide only one factor `L^{-1}`. Extra Hölder copies are not new physical one-count prime families.

### 3.3 Higher marginal positive moments do not fix the density ledger

Within any factorwise Hölder architecture in which every prime polynomial has a diagonal-strength normalized `L^{2k}` norm of size `B_i^{1/2}L^{O(1)}` after the `2k`-th root, the product of the two physical prime factors is always

\[
(B_1B_2)^{1/2}\asymp P/L.
\]

Changing `k` changes no prime-density exponent. Therefore an ordinary same-character positive eighth, tenth, or higher marginal moment cannot create the missing second physical density logarithm unless the moment theorem itself contains a genuinely subdiagonal centered covariance.

This is exactly the G995 no-go, now separated from the matrix Schatten hierarchy.

---

## 4. The exact six-cycle

Put

\[
F_U(t)=\sum_{u\in U_d}e_d(ut).
\tag{1050.15}
\]

Then

\[
R_d(s,t)=F_U(s-t),
\]

so

\[
\boxed{
\mathfrak C_6(d):=\operatorname{tr}(R_d^3)
=
\sum_{s_1,s_2,s_3\in S_d}
F_U(s_1-s_2)F_U(s_2-s_3)F_U(s_3-s_1).
}
\tag{1050.16}
\]

Substituting the physical coordinates `s_i=\bar q_i`, `u_i=C_dh_i\bar p_i` gives the literal six-cycle phase

\[
\boxed{
\begin{aligned}
\mathfrak C_6(d)
=\sum_{q_1,q_2,q_3}
\sum_{(h_i,p_i),\,1\le i\le3}
 e_d\big(&\bar q_1(C_dh_1\bar p_1-C_dh_3\bar p_3)\\
 &+\bar q_2(C_dh_2\bar p_2-C_dh_1\bar p_1)\\
 &+\bar q_3(C_dh_3\bar p_3-C_dh_2\bar p_2)\big).
\end{aligned}
}
\tag{1050.17}
\]

All sums are over the exact physical row/column support for the frozen `d` cell. This is the theorem-facing six-prime/material closed cycle. No sign erased before the G867 Cauchy is present in (1050.17).

Equivalently, using the column Gram and

\[
\widehat{1_S}(k)=\sum_{s\in S_d}e_d(ks),
\]

\[
\boxed{
\mathfrak C_6(d)
=
\sum_{u_1,u_2,u_3\in U_d}
\widehat{1_S}(u_1-u_2)
\widehat{1_S}(u_2-u_3)
\widehat{1_S}(u_3-u_1).
}
\tag{1050.18}
\]

Thus the genuinely off-diagonal part is a **closed triangle of three centered inverse-prime Fourier shifts**. This is structurally consistent with G995's shifted-character conclusion: the useful sixth-order object is a joint translated matrix cycle, not a same-character scalar norm.

---

## 5. Exact row-coincidence decomposition and the fourth-moment wall inside the six-cycle

Since `F_U(0)=m` and `F_U(-t)=conj(F_U(t))`, split (1050.16) according to equality among the three rows. Let

\[
E_{2}^{S,U}:=\sum_{\substack{s,t\in S_d\\s\ne t}}|F_U(s-t)|^2.
\tag{1050.19}
\]

Then exactly

\[
\boxed{
\mathfrak C_6(d)
=n m^3+3mE_{2}^{S,U}+\mathfrak C_{6}^{\mathrm{dist}}(d),
}
\tag{1050.20}
\]

where `C_6^dist` is the sum over pairwise distinct `s_1,s_2,s_3`. The first term is the all-equal row diagonal. The second is the three exactly-two-equal row families. The last term is real because the first two terms and the total trace are real.

This identity exposes a crucial proof-design constraint. Complete additive Parseval gives

\[
\sum_{x\bmod d}|F_U(x)|^2=dm
\]

because `U_d` is a set. Hence, simply completing the second row after fixing the first gives

\[
E_2^{S,U}\le ndm.
\tag{1050.21}
\]

If (1050.21) is inserted positively into the two-equal-row contribution, one gets

\[
3mE_2^{S,U}\ll ndm^2.
\tag{1050.22}
\]

Against the direct cubic threshold `d^3L^{-6}`, its power/log ratio is

\[
\boxed{
\frac{ndm^2}{d^3L^{-6}}
=d^{7\beta-4+o(1)}L^3.
}
\tag{1050.23}
\]

For every fixed `beta>4/7` this diverges by a power. At `beta=4/7` it still diverges logarithmically. Therefore a proof that opens the six-cycle, treats the exactly-two-equal rows by complete Parseval, and estimates the pairwise-distinct cycle separately by absolute values cannot establish the desired theorem.

Equation (1050.23) is the same exponent `7 beta-4` found by G994 in the support-energy obstruction. The fourth-moment wall literally sits as a semidiagonal face of the six-cycle.

A diagonal-scale **restricted** fourth-moment theorem

\[
E_2^{S,U}\ll nm^2L^C
\]

would make the semidiagonal sector acceptable inside (1050.20), but it still would not control `C_6^dist`. Conversely, the full six-cycle trace might in principle be small even if `E_2^{S,U}` is not separately diagonal-scale, because `C_6^dist` is signed and can cancel the semidiagonal excess before the final spectral quantity is formed. Such cancellation must be proved coherently, not assumed.

---

## 6. Why the obvious constructions do not prove the six-cycle theorem

### 6.1 Full-Fourier spectral cap

The normalized `d x d` Fourier matrix is unitary, so every submatrix satisfies

\[
\|K_d\|_{op}^2\le d.
\tag{1050.24}
\]

Also `tr R_d=nm`. Therefore

\[
\operatorname{tr}(R_d^3)
\le d^2\operatorname{tr}R_d
=d^2nm.
\tag{1050.25}
\]

Relative to `d^3L^{-6}`, this is

\[
\boxed{d^{4\beta-2+o(1)}L^4,}
\tag{1050.26}
\]

whose power exponent ranges from `2/7` to `1/3`. Thus the universal Fourier cap is far too weak.

### 6.2 Even perfect Schatten-4 plus the trivial cap is insufficient

Suppose optimistically that one had the diagonal-scale fourth moment

\[
\operatorname{tr}(R_d^2)\ll nm^2L^C.
\tag{1050.27}
\]

Using only `lambda_max<=d`,

\[
\operatorname{tr}(R_d^3)
\le d\operatorname{tr}(R_d^2)
\ll dnm^2L^C.
\tag{1050.28}
\]

The power ratio of (1050.28) to the cubic threshold is again

\[
\boxed{d^{7\beta-4+o(1)}L^{C+3}.}
\tag{1050.29}
\]

Hence a perfect fourth moment followed by a generic spectral cap is still exactly one matrix moment too weak. Genuine cubic information is necessary.

### 6.3 Pointwise reciprocal-prime estimates do not become a six-cycle theorem for free

Frozen G933 already proves that a pointwise homogeneous reciprocal-prime estimate followed by absolute restoration of the full correlation family loses a polynomial `H^2` factor. Applying the same philosophy separately to the edges of (1050.17) only repeats that sign-blind restoration problem. G1050 finds no legal way to multiply three pointwise savings without simultaneously paying the three-cycle correlation population.

No current frozen theorem closes the pairwise-distinct cycle in (1050.20).

---

## 7. The weakest useful successor theorems

There are three nested sufficient statements.

### 7.1 Exact operator theorem

The strongest conclusion and weakest assumption in logical form is simply

\[
\|K_d\|_{op}^2\ll dL^{-2}.
\tag{1050.OP}
\]

This is the actual coefficient-uniform restriction theorem.

### 7.2 Threshold six-cycle theorem

A direct positive cubic-moment sufficient theorem is

\[
\boxed{
\mathfrak C_6(d)=\operatorname{tr}(R_d^3)
\ll d^3L^{-6}.
}
\tag{1050.T6}
\]

If a fixed global restoration costs `L^B`, replace the right side by `d^3L^{-6-3B}` or prove a fixed conductor-power margin.

### 7.3 Near-diagonal six-cycle theorem with allowed power excess

A structurally more natural target, because the unavoidable diagonal floor is `nm^3`, is

\[
\boxed{
\mathfrak C_6(d)
\ll nm^3 d^{1/6-\varepsilon}L^C.
}
\tag{1050.ND6}
\]

for any fixed `epsilon>0`. This still implies (1050.OP) uniformly throughout the whole strict M2 strip. On a compact cell with upper endpoint `beta_1<7/12`, the admissible exponent may be enlarged to any

\[
\theta<6-10\beta_1.
\]

This is strictly weaker than G994's diagonal-scale conjecture and is the sharpest theorem target produced by G1050.

### 7.4 Factorable-vector alternative

Because (1050.OP) is coefficient-uniform, an even weaker theorem may target only the actual factorable physical vector `c_u=a_hb_1(p_1)`:

\[
\|K_dc\|_2^2\ll dL^{-2}\|c\|_2^2.
\tag{1050.FV}
\]

G1050 does not prove (1050.FV). It records it to prevent the matrix theorem from being mistaken for a logically necessary condition.

---

## 8. Finite diagnostics

`outputs/G1050/CHECKER.py` uses only the Python standard library and checks:

1. exact endpoint exponents for the general `(r,theta)` criterion;
2. the `r=2` and `r=3` moment transition;
3. the allowed sixth-moment excess `2/7 -> 1/6`;
4. the exact six-cycle trace formula on small prime moduli;
5. the row-coincidence identity (1050.20);
6. complete Parseval for `F_U`;
7. the finite universal floors `tr R^2>=nm^2` and `tr R^3>=nm^3`;
8. several growing toy inverse-prime matrices, for which the observed `tr R^3/(nm^3)` is `O(1)` while this remains diagnostic only.

No finite computation is used as an asymptotic proof.

---

## 9. Claim ledger

| Claim | G1050 status |
|---|---|
| G994 matrix Schatten-6 is sufficient | **PASS / proved algebraically** |
| G995 scalar diagonal sixth moment gives only one density log | **PASS / proved scale ledger** |
| G994 and G995 contradict | **NO** |
| general matrix moment/excess criterion (1050.12) | **NEW PROVED LEMMA** |
| diagonal-scale S6 is necessary | **NO; stronger than necessary** |
| `d^{1/6-epsilon}`-excess S6 is still sufficient uniformly | **NEW PROVED SUFFICIENT CRITERION** |
| exact six-cycle expansion (1050.16)-(1050.18) | **NEW PROVED ALGEBRA** |
| exact row-coincidence decomposition (1050.20) | **NEW PROVED ALGEBRA** |
| complete-Parseval treatment of two-equal-row face suffices | **NO; exact `7 beta-4` obstruction** |
| diagonal S4 + trivial Fourier cap implies sufficient S6 | **NO; same `7 beta-4` obstruction** |
| ordinary higher same-character positive moments automatically recover second prime-density log | **NO within factorwise diagonal-strength Hölder architecture** |
| six-cycle theorem (1050.T6)/(1050.ND6) proved | **OPEN / NOT PROVED** |
| actual factorable-vector restriction (1050.FV) proved | **OPEN / NOT PROVED** |
| M2 closed | **NO** |
| binary Goldbach | **OPEN** |

---

## 10. Parent-facing conclusion

The M2 moment frontier should not be described as “fourth moment versus sixth moment” without naming the object.

- A **scalar same-character positive sixth moment** is density-diagonal and gives only the already-known one prime-density logarithm.
- A **matrix Schatten-6 moment of the inverse-prime restriction operator** is a different object. Its cubic root exploits the conductor geometry of three sampling rows against three physical frequency columns. Diagonal scale is more than strong enough, and even a `d^{1/6-epsilon}` loss over diagonal scale is still sufficient on the whole strict M2 strip.
- The exact six-cycle contains the old fourth-moment wall as its two-equal-row face. Therefore a successful proof must preserve the genuinely closed three-row cycle; reducing it to a fourth moment plus a generic spectral cap, or treating the semidiagonal face by complete Parseval before the all-distinct cycle is used, returns exactly the `7 beta-4` obstruction.

The sharp successor is therefore the near-diagonal six-cycle theorem (1050.ND6), or the weaker actual-vector theorem (1050.FV). No current frozen project theorem proves either.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
