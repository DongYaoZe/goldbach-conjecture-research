# G921 RESULT — physical Stage-B prime-indexed BV norm

Date: 2026-09-01  
Durable child: `goldbach-g921-260901`  
Logical session: `s_e0687448a76182d7407ef111`

## Verdict

\[
\boxed{\textbf{POSITIVE: THE PHYSICAL STAGE-B MINOR ARCS CLOSE AT ARBITRARY FIXED LOGARITHMIC PRECISION WITHOUT A LOW-RANK ASSUMPTION.}}
\]

G921 combines the frozen exact physical coefficient extraction of G861 with the frozen prime-indexed variation theorem of G863. The missing quantitative test in G863 can now be evaluated on the actual G861 family.

The result is favorable. On the generic prime-residual Stage-B cell, G861 proves that all literal one-count/support/gcd/fixed-target discrete factors are independent of the hard prime `n`, apart from an optional singleton `1_{n|N}` supported at at most one hard prime. After the exact cross-slope projector and fixed-dimensional smooth separation, the nonexceptional hard-prime dependence is only

\[
\Lambda(n)\,\tau_\rho(n),
\qquad
\tau_\rho(n):=\omega_P(n)t_\rho(n/P),
\tag{0.1}
\]

where `t_rho` belongs to the fixed `C^{12}`/Abel smooth class inherited by G861.

If

\[
P<n_1<\cdots<n_J\le2P
\]

are the hard primes, then for every `C^1` normalized function `theta` on `[1,2]`,

\[
\boxed{
|\theta(n_J/P)|+
\sum_{j<J}|\theta(n_{j+1}/P)-\theta(n_j/P)|
\le
\|\theta\|_\infty+\int_1^2|\theta'(x)|\,dx.
}
\tag{0.2}
\]

Hence G861's smooth seminorm budget directly dominates the exact discrete prime-BV seminorm required by G863.

For the G861 projective decomposition

\[
W_{\rm main}
=
\sum_{d,\rho}\mu(d)a_\rho
U_{d,\rho}(A,p_1)V_{d,\rho}(B,p_2)
\Lambda(n)\tau_\rho(n),
\tag{0.3}
\]

write `F_{A,d,rho}`, `F_{B,d,rho}` for the two short-side Fourier sums. The actual projective-BV mass is

\[
\mathfrak B_E
:=
\sum_{d,\rho}|a_\rho|
\|\tau_\rho\|_{BV(\mathcal P_P)}
\|F_{A,d,\rho}\|_2
\|F_{B,d,\rho}\|_2.
\tag{0.4}
\]

Using (0.2) together with G861's frozen `C^{12}`/Abel normalization and exact G724 Parseval ledger,

\[
\boxed{\mathfrak B_E\ll P(\log N)^{C_E}}
\tag{0.5}
\]

for a fixed exponent `C_E` depending only on the chosen fixed smooth truncation precision `E` and the fixed compact cell.

More explicitly, if

\[
\sum_\rho |a_\rho|\,\mathcal C_1(\omega_Pt_\rho)
\ll L^{S_E},
\qquad
\|F_{A,d,\rho}\|_2,
\|F_{B,d,\rho}\|_2
\ll (P/d)^{1/2}L^{R_E},
\tag{0.6}
\]

where `L=log N` and

\[
\mathcal C_1(\theta):=\|\theta\|_\infty+\int_1^2|\theta'|,
\]

then

\[
\boxed{
\mathfrak B_E
\ll
P L^{S_E+2R_E}
\sum_{d\le D}\frac1d
\ll
P L^{S_E+2R_E+1}.
}
\tag{0.7}
\]

Thus the possibly power-size number of `d` components creates only the harmonic factor `sum 1/d`, not a polynomial rank loss. The vector span/projective rank may be large; the norm that matters is small.

The same estimate controls the complete main-kernel variation. If

\[
K_n^{(E)}(\alpha)
=
\sum_{d,\rho}a_\rho\tau_\rho(n)
H_{d,\rho}(\alpha),
\qquad
H_{d,\rho}=F_{A,d,\rho}(\alpha)F_{B,d,\rho}(-\alpha),
\tag{0.8}
\]

then

\[
\|H_{d,\rho}\|_1
\le
\|F_{A,d,\rho}\|_2\|F_{B,d,\rho}\|_2,
\]

and therefore

\[
\boxed{
\mathcal V_1(K^{(E)};\mathfrak m)
\le \mathfrak B_E
\ll P L^{C_E}.
}
\tag{0.9}
\]

This is exactly G863's Level-1 direct-kernel hypothesis.

Now fix any desired logarithmic saving `A_0>0`. First choose the G861 smooth tensor precision `E` large enough that its separately controlled truncation remainder contributes

\[
\ll P^2L^{-A_0-10}.
\tag{0.10}
\]

G921 does **not** assume a BV theorem for this remainder; it uses G861's already-frozen full incidence/Parseval error estimate. Once `E` is fixed, `C_E` in (0.5) is a fixed exponent. Apply G863 with scalar prime-prefix strength, for example,

\[
B=A_0+C_E+4.
\tag{0.11}
\]

The G863 Abel theorem then gives

\[
\begin{aligned}
|\mathcal E_{\rm minor}^{(E)}|
&\ll
P L^{-B-2}\mathcal V_1(K^{(E)};\mathfrak m)\\
&\ll
P^2L^{-A_0-6},
\end{aligned}
\tag{0.12}
\]

which is stronger than required. Adding the G861 truncation error, the at-most-one-prime target exception, and the already-certified fixed-power-small pieces gives

\[
\boxed{
\mathcal E_{\rm minor}^{\rm physical}
\ll_{A_0}P^2(\log P)^{-A_0}
}
\tag{0.13}
\]

for every fixed `A_0>0` and sufficiently large fixed adversarial even `N`.

No low-rank hypothesis is used. No target averaging is used. No physical Möbius, kappa, or root-number sign is reused after positivity. The conclusion applies to the original/legal G861 coefficient interface rather than to an arbitrary shell-equal replacement.

The result is deliberately **minor-arc only**. G814's major-arc/main-functional guardrail remains separate. G921 does not prove the corresponding physical Stage-B major asymptotic or close Stage B as a whole.

\[
\boxed{\textbf{STAGE-B MINOR-ARC ATTACHMENT: CLOSED. WHOLE STAGE B: OPEN. BINARY GOLDBACH: OPEN.}}
\]

---

## 1. Frozen dependency gate

G921 reads and hash-validates the two requested frozen inputs:

- G861: exact extraction of the physical Stage-B hard-prime-dependent family;
- G863: prime-indexed BV/variation theorem for moving Stage-B kernels.

G814 is used only as a frozen scope guardrail: minor-arc control does not by itself certify the major/main functional.

No new external theorem is invoked directly by G921. The positive scalar prime theorem used by the variation interface is already source-audited inside frozen G863: Vaughan's classical prime exponential-sum estimate. G921's new work is the exact norm attachment between the two frozen internal results.

Fixed adversarial `N` is maintained throughout.

---

## 2. Exact G861 physical decomposition used by G921

On a compact strict prime-residual equality cell, G861 writes the theorem-facing generic coefficient in the form

\[
\begin{aligned}
W_{\rm gen}(A,p_1;B,p_2;n)
={}&\Lambda(n)\omega_P(n)
J_A(A)J_B(B)
T_A(N;A,p_1)T_B(N;B,p_2)\\
&\times 1_{(A,B)=1}1_{(AB,c)=1}
C_A(A,p_1)C_B(B,p_2)\\
&\times
\Psi\!\left(\frac AD,\frac{p_1}G;\frac BD,\frac{p_2}G;\frac nP\right).
\end{aligned}
\tag{2.1}
\]

Its key dependency conclusions are:

1. `J_A,J_B` are exact one-count selectors and contain no `n`;
2. all hard-prime unit/gcd restrictions are automatic except possible `n|N`;
3. `1_{n|N}` has support at most one in the hard-prime box;
4. `(AB,cn)=1` becomes `(AB,c)=1`, hence is `n`-free;
5. `(A,B)=1` has the exact global projector
   \[
   1_{(A,B)=1}=\sum_d\mu(d)1_{d|A}1_{d|B};
   \tag{2.2}
   \]
6. the surviving smooth factor `Psi` is the only generic nontrivial `n` dependence apart from `Lambda(n)omega_P(n)`.

Thus the broad earlier notation `w_n` contains no surviving positive-density discrete hard-prime mask on the generic cell.

For every fixed `E`, G861 has the finite/projective smooth representation

\[
\Psi(x,y,z)
=
\sum_{\rho\le L^{C(E)}}a_\rho
u_\rho(x)v_\rho(y)t_\rho(z)
+O(L^{-E}),
\tag{2.3}
\]

with fixed-polylog total coefficient/smooth-seminorm mass. Tensoring with (2.2) gives the main decomposition (0.3), while its error contribution is already bounded by

\[
P^2L^{-E+O(1)}
\tag{2.4}
\]

in the relevant two-side incidence/Parseval norm.

The short-side exact norms satisfy

\[
\boxed{
\|F_{A,d,\rho}\|_2^2,
\|F_{B,d,\rho}\|_2^2
\ll \frac PdL^{O_E(1)}.
}
\tag{2.5}
\]

---

## 3. Prime-indexed BV lemma

Let

\[
P<n_1<\cdots<n_J\le2P
\]

be any increasing points, in particular the primes in the hard interval. Let `theta in C^1([1,2])`. Then

\[
\boxed{
|\theta(n_J/P)|+
\sum_{j<J}|\theta(n_{j+1}/P)-\theta(n_j/P)|
\le
\|\theta\|_\infty+
\int_1^2|\theta'(x)|\,dx.
}
\tag{3.1}
\]

### Proof

For each consecutive pair, the fundamental theorem of calculus gives

\[
|\theta(n_{j+1}/P)-\theta(n_j/P)|
\le
\int_{n_j/P}^{n_{j+1}/P}|\theta'(x)|\,dx.
\]

The intervals are disjoint and contained in `[1,2]`, so summing gives at most the total variation integral. The terminal value is bounded by the sup norm. This proves (3.1).

**Classification:** `proved_lemma`.

For

\[
\theta_\rho(x)=\omega(x)t_\rho(x),
\qquad
\tau_\rho(n)=\theta_\rho(n/P),
\tag{3.2}
\]

we therefore have

\[
\boxed{
\|\tau_\rho\|_{BV(\mathcal P_P)}
\le \mathcal C_1(\theta_\rho).
}
\tag{3.3}
\]

The inherited fixed `C^{12}` seminorm and G861's Abel/Stieltjes normalization dominate `C_1(theta_rho)`. Thus this is not a new regularity assumption: it is a direct specialization of the smooth budget already certified by G861.

---

## 4. Actual projective-BV mass

From (2.5), for some fixed `R_E`,

\[
\|F_{A,d,\rho}\|_2
\|F_{B,d,\rho}\|_2
\ll
\frac PdL^{2R_E}.
\tag{4.1}
\]

Let `S_E` satisfy the inherited smooth ledger

\[
\sum_\rho |a_\rho|\mathcal C_1(\theta_\rho)
\ll L^{S_E}.
\tag{4.2}
\]

Then by (3.3),

\[
\begin{aligned}
\mathfrak B_E
&:=
\sum_{d,\rho}|a_\rho|
\|\tau_\rho\|_{BV}
\|F_{A,d,\rho}\|_2
\|F_{B,d,\rho}\|_2\\
&\ll
P L^{S_E+2R_E}
\sum_{d\le D}\frac1d.
\end{aligned}
\tag{4.3}
\]

Since

\[
\sum_{d\le D}\frac1d\ll1+\log D\ll L,
\tag{4.4}
\]

we obtain

\[
\boxed{
\mathfrak B_E
\ll P L^{S_E+2R_E+1}
=:P L^{C_E}.
}
\tag{4.5}
\]

This is the requested actual prime-indexed total projective BV mass.

### Why there is no low-rank loss

There may be as many as `D` nonzero `d` labels and polylogarithmically many `rho` labels. G921 never replaces the mass by the raw number of labels. The `d` contribution is weighted by the exact Parseval saving `1/d`, so its absolute restoration cost is only logarithmic. The `rho` contribution is already controlled by the fixed smooth coefficient/seminorm mass.

Therefore neither a bounded rank nor a polylogarithmic rank theorem is required.

---

## 5. Direct complete-kernel variation

For the finite/projective main define

\[
K_n^{(E)}(\alpha)
=
\sum_{d,\rho}a_\rho\tau_\rho(n)H_{d,\rho}(\alpha),
\tag{5.1}
\]

where

\[
H_{d,\rho}(\alpha)
=F_{A,d,\rho}(\alpha)F_{B,d,\rho}(-\alpha).
\tag{5.2}
\]

Since `H_{d,rho}` is independent of `n`,

\[
\begin{aligned}
\mathcal V_1(K^{(E)};\mathfrak m)
&\le
\sum_{d,\rho}|a_\rho|
\|\tau_\rho\|_{BV}
\|H_{d,\rho}\|_{L^1(\mathfrak m)}\\
&\le
\sum_{d,\rho}|a_\rho|
\|\tau_\rho\|_{BV}
\|F_{A,d,\rho}\|_2
\|F_{B,d,\rho}\|_2.
\end{aligned}
\tag{5.3}
\]

Consequently

\[
\boxed{
\mathcal V_1(K^{(E)};\mathfrak m)
\le \mathfrak B_E
\ll P L^{C_E}.
}
\tag{5.4}
\]

This proves the physical G863 Level-1 criterion directly.

It also shows why no separate Hilbert path calculation is necessary after G861: the exact decomposition has pushed all generic hard-prime movement into the scalar smooth coordinate. The short-side vectors themselves are fixed as `n` moves.

---

## 6. Arbitrary fixed logarithmic minor-arc saving

Frozen G863 proves that if

\[
\mathcal V_1(K;\mathfrak m)
\ll P L^C,
\]

then, after choosing a sufficiently strong fixed-polylog scalar prime minor-arc cutoff,

\[
\mathcal E_{\rm minor}\ll P^2L^{-A}
\]

for every prescribed fixed `A`.

G921 now verifies its hypothesis with `C=C_E`.

Fix `A_0>0`.

### Step 1: choose the smooth truncation

G861's error has scale

\[
P^2L^{-E+O(1)}.
\]

Choose fixed `E=E(A_0)` so this is at most

\[
P^2L^{-A_0-10}.
\tag{6.1}
\]

This choice fixes a finite exponent `C_E` in (5.4).

### Step 2: choose the scalar prime strength

Use G863 with

\[
B=A_0+C_E+4.
\tag{6.2}
\]

Its prefix estimate is then strong enough that

\[
\begin{aligned}
|\mathcal E_{\rm minor}^{(E)}|
&\ll
P L^{-B-2}\cdot P L^{C_E}\\
&\ll P^2L^{-A_0-6}.
\end{aligned}
\tag{6.3}
\]

### Step 3: restore exceptional pieces

The optional target mask `1_{n|N}` is supported at at most one hard prime. Its short-side kernel has the natural `P L^{O(1)}` `L^1` cost by the same G724 Parseval/Cauchy ledger, and the one prime contributes an additional `log n=O(L)` factor. Thus

\[
\mathcal E_{n|N}\ll P L^{O(1)}.
\tag{6.4}
\]

For every fixed `A_0`,

\[
P L^{O(1)}=o(P^2L^{-A_0}).
\]

All other pieces that G861 removed before the generic coefficient are already fixed-power negligible, hence also smaller than every fixed logarithmic target for sufficiently large `N`.

Combining (6.1), (6.3), and (6.4) proves

\[
\boxed{
\mathcal E_{\rm minor}^{\rm physical}
\ll_{A_0}P^2L^{-A_0}
\quad\text{for every fixed }A_0>0.
}
\tag{6.5}
\]

**Classification:** `proved theorem from frozen G861 + frozen G863 + elementary BV lemma`.

---

## 7. Chronology and sign audit

G921 introduces no new cancellation from physical signs.

- The hard-prime `Lambda(n)` is the intended prime exponential-sum coefficient in G863.
- Residual Möbius signs have already undergone their physical Gram chronology; G921 does not reuse them.
- Kappa/root-number/reciprocity information already spent in earlier exact reassembly is not invoked again.
- The cross-slope Möbius coefficient `mu(d)` in the exact coprimality projector is restored absolutely through the `1/d` norm ledger; no Möbius cancellation is claimed.
- The target remains one fixed adversarial even `N`; no target averaging occurs.

---

## 8. G814 guardrail: what is not closed

The G921 conclusion is about the **minor integral of the original/legal physical G861 extension**. It does not create a new arbitrary shell replacement.

Frozen G814 proves that agreement on the exact lattice incidence shell alone is insufficient to identify major/minor pieces or the singular-integral main. Therefore G921 does not claim any of the following:

- that Stage-B major arcs are automatically correct;
- that the Route342/G671 physical main matches a newly chosen extension;
- that the whole Stage B is closed;
- that U1 equality or Goldbach is proved.

The new conclusion is narrower and clean:

\[
\boxed{\text{the G813/G863 moving-coefficient obstruction is fully discharged on the physical minor arcs.}}
\tag{8.1}
\]

The next unresolved Stage-B obligation is the major/main-functional attachment under the G814 criterion.

---

## 9. Diagnostic computation

`outputs/G921/CHECKER.py` performs finite diagnostics for three algebraic/norm facts:

1. discrete prime-BV of a smooth sample is bounded by a `C^1` variation proxy;
2. direct kernel variation is bounded by the projective-BV restoration sum;
3. the logarithmic exponent ledger closes for a broad finite grid of requested `A` and restoration exponents `C`.

The recorded run returned:

```text
G921 diagnostics PASS
smooth prime-BV: discrete=1.559580360767, C1-variation proxy=1.862132541087
direct kernel variation=3.640222173374, projective-BV upper=10.211560746662
log ledger checked A=1..30, C=0..40; spare log exponent=6
Finite checks are diagnostic only; Goldbach is not proved.
```

The infinite proof is the displayed argument, not the finite experiment.

---

## 10. Claim-status table

| Claim | G921 status |
|---|---|
| G861 exact moving-family extraction | **frozen/hash-valid input** |
| G863 moving-kernel BV minor theorem | **frozen/hash-valid input** |
| G814 major/main guardrail | **frozen input / scope only** |
| prime-sampled smooth BV lemma (3.1) | **PROVED LEMMA** |
| actual projective-BV mass `B_E << P L^{C_E}` | **PROVED** |
| actual direct kernel variation `V_1 << P L^{C_E}` | **PROVED** |
| power-size `d` cardinality causes a power loss | **NO; harmonic `1/d` mass only** |
| low projective rank required | **NO** |
| optional `n|N` singleton harms fixed-log target | **NO** |
| G861 smooth truncation remainder needs a new BV bound | **NO; handled by its frozen full error norm** |
| physical Stage-B minor arcs | **CLOSED at arbitrary fixed log precision** |
| physical Stage-B major/main attachment | **OPEN / G814 obligation** |
| whole Stage B | **OPEN** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Provenance

Hash-validated project inputs used by G921:

- `tasks/G921.md` — SHA-256 `669D010454B75405C55762FDCC622E347C7B37E1B15B3FD553EAD733F452BD92`.
- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `outputs/G861/RESULT.md` — SHA-256 `7382E5F6385FD0D8ADF5991937FB38C17434AAE2D1404C94728C9E2251B1A8F0`.
- `outputs/G863/RESULT.md` — SHA-256 `47323B01213EFB29C31489DBBA3057DE0C5CEA9D93354946FBDE371D2A642277`.
- `outputs/G814/RESULT.md` — SHA-256 `7C1E8419C993D7DC83414B101F52CE86A6390102E08ED99116BBCEC33C467E11`.

No new external theorem is used positively in G921. G863's frozen theorem already contains its primary-source audit of Vaughan, *The Hardy-Littlewood Method*, 2nd ed., Chapter 3, Theorem 3.1, and its current-source comparison with Helfgott's minor-arc work. G921 imports the frozen G863 theorem as a project result rather than re-expanding that external theorem.

---

## Parent-facing conclusion

G863 left one sharp question: does the exact physical Stage-B family actually have prime-indexed variation `P log^{O(1)}P`? G861, which finished after G863's dependency gate, supplies exactly the missing dependency decomposition.

Once the two are combined, the answer is **yes**. The physical discrete masks do not move with the hard prime; the only generic movement is a smooth scalar `omega_P(n)t_rho(n/P)`. Its discrete variation along the primes is bounded by ordinary continuous total variation. The exact G724/G861 short-side norms then give

\[
\mathfrak B_E,\ \mathcal V_1(K^{(E)})
\ll P(\log N)^{C_E}.
\]

This meets G863's hypothesis with full logarithmic room. For every fixed `A`, the Stage-B physical minor arcs are therefore

\[
\boxed{\ll P^2(\log P)^{-A}}
\]

without any low-rank assumption.

The remaining Stage-B frontier is no longer the moving hard-prime coefficient on the minor arcs. It is the separate **major/main-functional compatibility problem required by G814**.

\[
\boxed{\textbf{Stage-B minor arcs CLOSED; whole Stage B OPEN; binary Goldbach OPEN.}}
\]
