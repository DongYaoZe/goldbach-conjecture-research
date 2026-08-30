# G364 TRACE — joint prime × signed-κ lower-prime attack

Date: 2026-08-30  
Durable child: `goldbach-g364-260830`  
Logical session: `s_febe7da6e8978afcb6e6bca7`

## 0. Scope and protocol

Task: attack Route139's lower-prime `P<Q` portion in H5, especially
\[
\frac{10}{19}<\beta<\frac{13}{24},
\]
without restoring the residual signed `\kappa(r)` family by absolute values.  Candidate mechanisms requested by the packet: dispersion, reciprocal bilinear estimates, Vaughan/Heath–Brown decompositions, or another pre-Cauchy theorem jointly averaging the prime `p` and residual `r` for every fixed target `N`.

Constraints followed:

- `3xx` resolved as `364` throughout;
- read `00_RESEARCH_PROTOCOL.md` and `tasks/G364.md` before substantive mathematics;
- read cited parent synthesis and primary/current literature independently;
- no sibling RESULT/TRACE was used as an independent duplicate;
- the Baker primary text cached under `outputs/G206/sources/` was read directly, but **G206 RESULT.md and TRACE.md were not read**;
- only `outputs/G364` is written in the Goldbach workspace;
- no Lean / `lake` command;
- no Git push;
- fixed-target quantifiers were preserved; no averaging over Goldbach targets or q-dependent residue substitution was accepted;
- Goldbach remains open.

Because the task explicitly restricts child writes to `outputs/G364`, no shared `audit/ACTIVITY.jsonl` mutation was made.  This TRACE is the child-local audit record.

---

## 1. Durable-session registration recovery

A fresh Local Shell logical session was created:

- session `s_febe7da6e8978afcb6e6bca7`;
- active run `r_2666b74cf9613ebd58aaaf96`;
- Goal plan `a76650e4c9484212988a5b90cdee778e`.

The required first bind

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g364-260830 --session-id s_febe7da6e8978afcb6e6bca7
```

initially failed with `unknown child dispatch`.

The LWS registry was inspected read-only.  `goldbach-g364-260830` existed only as a single orphan row in the `tasks` table:

- state `QUEUED`;
- `lsm_session_id=NULL`;
- `current_worker_id=NULL`;
- no `child_dispatches` row;
- no worker-protocol task;
- no worker, spawn, replacement, action, or other DB record.  An exact task-id scan over every table found no other reference.

After asserting those side-effect-free conditions, that orphan `tasks` row was deleted and the child was recreated through the formal CLI under the established parent `goldbach-main-260828`:

- child key `g364`;
- dispatch `dispatch_8f68723b9f60472b`;
- persisted prompt SHA-256 `f32e51ce818af9a41b07532428ef4fd1e5e837fa4de2eb2aa5bd0850c78bf266`.

The required bind was then rerun and succeeded.  No browser prompt was replayed and no other child state was touched.

---

## 2. Project sources independently read

Observed SHA-256 values:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
be10ca4b3edc77eb879d673bddced9f2afc2c17250c25dfcfea700bd2c918ccf  tasks/G364.md
c657b79a39b6f895a6d102db8f8f39de7267e4984c73eb393d087e7e4397dcfb  tasks/G364_PROMPT.txt
024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153  synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md
0afd56e22095f2274d68b44d7d546e59d872fb3376be4a3f341b595a2bea5b7c  synthesis/PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md
096eeb94449089adec2ffc89ea3d6bb668ac3173b875e4a4b8cfd05fef0d9284  synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md
```

Key imported facts:

### Route135

The complete smooth log-lift is controlled by Bettin–Chandee inside
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20}<1,
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta)<1.
\]
At `\alpha=1/2`, the first live wall is `\beta=10/19`; Route135's zero mode is already closed and was not reopened here.

### Route138

The pre-Poisson factorable-modulus theorem can cross `10/19` on a factorable reduced-modulus component, but it is not a whole-box theorem.  Its usable corridor at `\alpha=1/2` includes roughly `2/5<\beta<3/5` with fixed margins, subject to its factorability and principal/zero-mode interfaces.  G364 does not conflate this component result with the Route139 lower-prime family.

### Route139

For `\kappa=\mu*\mu`, cube-free support gives `m=uv^2` with `u,v` squarefree and coprime and, for squarefree `u>1`,
\[
\kappa(u)=-\frac2{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\]
After gcd/square-part splitting and writing `u=rp`, the nonzero reciprocal phase has a prime variable `p` and signed residual `\kappa(r)`.  Route139 freezes `r`, applies Baker to `p`, then restores `r` absolutely.  Its hostile correction explicitly records this as the reason the result only covers an upper-prime portion.

For exponents
\[
A=N^\alpha,\quad M=N^\beta,\quad g=N^\delta,
\quad h=N^\eta,\quad v=N^\nu,
\quad r=N^\rho,\quad p=N^\tau,
\]
Route139 has
\[
\tau=\beta-\delta-\eta-2\nu-\rho.
\]
The primitive worst layer `\delta=\eta=\nu=0` is sufficient for G364's method obstruction.

---

## 3. Primary literature independently checked

### 3.1 Baker 2012

Source:

R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372.

Primary cached text:

`outputs/G206/sources/baker_2012.txt`  
SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

The exact Theorem 2 statement was read at source lines around 69–73:
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\quad Q^{1/2}\le x\le2Q.
\]
The theorem averages outer moduli and maximizes the numerator separately for each modulus.  It does not contain an additional signed residual variable.

### 3.2 Bettin–Chandee

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234–1262, arXiv:1502.00769.

Cached gzipped primary TeX:

`literature/bettin_chandee_1502.00769_source`  
SHA-256 `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

The source was decompressed in memory only.  Theorem `thm:boundTri` was read directly.  Its variables have independent coefficient sequences in
\[
e\!\left(\vartheta a\bar m/n\right).
\]
This independence is crucial to the product-collapse obstruction described below.

### 3.3 Wright 2026

Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177.

Cached primary TeX:

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`  
SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

Read directly:

- fixed-factor Kloosterman-fraction theorem around lines 119–124;
- unbalanced-convolution Corollary around lines 128–148;
- exact residue hypotheses `|a|\le X/12` (or much smaller in clause (iii));
- outer-modulus discrepancy geometry and Siegel–Walfisz requirement.

### 3.4 Current 2025–2026 sources checked online

Current web verification was used for recent literature that could have changed after the local cache was created.

- É. Fouvry, E. Kowalski, P. Michel, W. Sawin, *Bilinear forms with trace functions*, arXiv:2511.09459.  The author-hosted primary PDF/searchable text gives Definition 1.2 (“gallant groups and sheaves”): the connected simple case has rank at least 2; the finite case requires a quasisimple normal core.  This excludes the rank-one Artin–Schreier inverse kernel `e_q(C/x)`.
- A. Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445, now published in GAFA on 21 Aug 2026.  Object: bilinear forms in complete Kloosterman sums for composite modulus, not the rank-one reciprocal additive kernel.
- Sen Xu and Tianping Zhang, *Bounds on bilinear sums of generalized Kloosterman sums over arbitrary sets*, J. Number Theory 281 (Apr 2026), 373–396, DOI `10.1016/j.jnt.2025.09.027`.  The abstract is highly relevant to arbitrary finite-field sets, but the full theorem statement was inaccessible from the publisher in this run.  Search-indexed snippets are not sufficient for a theorem substitution.  In addition, the setting is a prime finite field/fixed prime modulus rather than the complete squarefree Route139 modulus family with outer `q` average.
- W. D. Banks and I. E. Shparlinski, *Multiple sums with the Möbius function*, Q. J. Math. 77 (2026), arXiv:2506.08787.  Used only as context: their abstract explicitly says binary Möbius analogues remain out of reach.
- A. Dong, N. Robles, D. Zeindler, arXiv:2601.00292: the current e-print note records a missed `L^2` factor that removes the claimed improvement.  The G364 packet explicitly marks it withdrawn/unusable; it was not used.

A ScienceDirect full-text browser attempt for Xu–Zhang returned a publisher access error/403.  No conclusion was inferred from inaccessible theorem text.

---

## 4. Exact Baker lower-prime ledger

Set the primitive layer
\[
\alpha=\frac12,\quad \rho=\beta-\tau,
\quad \frac14\le\tau\le\frac12.
\]
Substitution into Route139's certified exponents gives
\[
E_{B,1}=\frac{11}{20}+\beta-\frac\tau5,
\qquad
E_{B,2}=\frac12+\beta-\frac\tau{12}.
\]
Solving `E_{B,i}<1` yields
\[
\tau>5\beta-\frac94,
\qquad
\tau>12\beta-6.
\]
Together with Baker's length condition this gives
\[
\tau>\max\left(\frac14,5\beta-\frac94,12\beta-6\right).
\]
The two nontrivial thresholds cross at `\beta=15/28`.

Exact endpoint arithmetic was checked independently with Python fractions:

```text
beta=10/19:  tau=1/4, rho=21/76,
              E_B1=39/38, E_B2=917/912.
Baker thresholds: 29/76 and 6/19.

beta=13/24: tau=1/4, rho=7/24,
              E_B1=25/24, E_B2=49/48.
Baker thresholds: 11/24 and 1/2.
```

This isolates the exact lower-prime target.

---

## 5. Sign-preserving multiplicative-Fourier attempt

For primitive squarefree `q` and primitive phase numerator `C`, consider
\[
T_q(C)=\sum_{p\sim P}\alpha_p\sum_{r\sim R_0}\beta_r e_q(C\overline{pr}),
\qquad \beta_r=\kappa(r)\times\text{smooth cutoff}.
\]

The multiplicative Fourier transform of `K_q(x)=e_q(C\bar x)` is a product of local Gauss/Ramanujan sums.  Hence for every character `\chi\pmod q`,
\[
|\widehat K_q(\chi)|\le\sqrt q.
\]
Fourier inversion plus character orthogonality gives, when the dyadic supports are shorter than the primitive modulus,
\[
|T_q(C)|\le\sqrt q\,\|\alpha\|_2\|\beta\|_2.
\]

For prime coefficients `\|\alpha\|_2\ll P^{1/2}\log^{O(1)}N`.  For squarefree residuals,
\[
|\kappa(r)|^2=4^{\omega(r)},
\]
and the standard Euler-product estimate gives
\[
\sum_{r\le R_0}\mu^2(r)4^{\omega(r)}\ll R_0(\log R_0)^3.
\]
Therefore
\[
T_q(C)\ll(qPR_0)^{1/2}\log^{O(1)}N.
\]

Restoring the `q\asymp Q` family gives
\[
Q^{3/2}(PR_0)^{1/2}=N^{3/4+\beta/2}
\]
at `\alpha=1/2`.

This fails as soon as `\beta>1/2`.  In particular:

```text
beta=10/19  -> E_joint=77/76, excess 1/76.
beta=15/28 -> E_joint=57/56, excess 1/56.
beta=13/24 -> E_joint=49/48, excess 1/48.
```

This is a method obstruction, not a theorem of impossibility: the direct joint `L^2` mechanism is insufficient.

A small dependency-free finite check verified only the unit-modulus/Parseval normalization for squarefree `q=6,10,15,21,30,35`; it is a sanity check and carries no analytic proof weight.

---

## 6. Poisson-frequency second moment attempt

The primitive Poisson frequency length is
\[
J\asymp N^{\beta-1/2}.
\]
A second moment over `j`, before taking absolute values in `r`, leads to congruence collisions of the products `pr`.  Because
\[
PR_0=N^\beta>Q=N^{1/2},
\]
the expected/main collision term is already `(PR_0)^2/Q`.  After the Route139 reciprocal `J^{-1}` normalization, the resulting exponent returns to
\[
3/4+\beta/2.
\]
Thus no gain is obtained from plain frequency orthogonality.  A genuine dispersion theorem has to estimate the off-diagonal geometry beyond this elementary product energy.

---

## 7. Quantifying the exact missing residual gain

Postulate a Baker-compatible signed-residual theorem that improves the absolute `R_0` restoration to `R_0^{1-\sigma}` while retaining Baker's `Q,P` exponents.

The resulting primitive exponents are
\[
E_{1,\sigma}=\frac{11}{20}+\beta-\frac\tau5-\sigma(\beta-\tau),
\]
\[
E_{2,\sigma}=\frac12+\beta-\frac\tau{12}-\sigma(\beta-\tau).
\]

On the target corridor, the maximum required `\sigma` across the unresolved lower-prime interval occurs at `\tau=1/4`.  The first term then gives the sufficient condition
\[
\sigma>\frac{\beta-1/2}{\beta-1/4}.
\]
Exact endpoint values:

```text
beta=10/19: first-term sigma > 2/21; second-term sigma > 5/252.
beta=13/24: first-term sigma > 1/7;  second-term sigma > 1/14.
```

So a uniform fixed-margin `R_0^{-1/7-ε}` improvement would be enough for the whole requested corridor.  Square-root residual cancellation `sigma=1/2` would be substantially stronger than necessary.

An especially useful diagnostic is that the direct character method gets exactly halfway at `tau=1/4`: it reduces the first Baker excess from `beta-1/2` to `(beta-1/2)/2`, but does not change its sign.

---

## 8. Failed theorem mappings

### Bettin–Chandee collapse

Reciprocity can collapse `pr` into one inverse variable.  The coefficient then reconstructs the original `\kappa(pr)`/Route135 sequence after prime-peel summation, returning the `beta<10/19` BC polygon.  Keeping `p,r` separate makes the nominal BC numerator depend on the other variable and the modulus; it no longer has an independent coefficient sequence.

### Wright fixed-factor theorem

Wright's fixed denominator factor is literally fixed.  Identifying it with variable residual `r` freezes `r` and recreates the original absolute-restoration loss.

### Wright pre-Poisson AP theorem

Rewriting the affine equation as a product congruence leaves fixed target residue `N`.  Wright's corollary requires a small fixed integer residue, e.g. `|a|<=X/12`; here target `N` is comparable to or exceeds product scale `X`.  Replacing `N` with `N mod q` separately for each outer modulus would make the fixed residue depend on the averaging modulus and is illegal.

### FKMS trace-function theorem

The tempting trace kernel `K(x)=e_q(C/x)` is rank one.  FKMS's gallant-sheaf definition requires a simple connected monodromy group (rank at least 2) or a finite group with quasisimple core.  Thus the theorem excludes this kernel at the hypothesis level.

### Complete Kloosterman-sum theorems

Pascadi / Blomer–Pascadi estimate bilinear forms in complete `S(m,n;c)`.  G364 has one reciprocal additive phase with no complete summation variable.  No legal specialization preserving the fixed target and signed residual was identified.

### Xu–Zhang arbitrary-set candidate

This is the closest current lead, because its publication specifically treats arbitrary-set bilinear finite-field Kloosterman phenomena.  However exact theorem hypotheses were unavailable from primary full text in this run; publisher access failed.  Prime-field/fixed-prime-modulus scope also does not by itself restore the complete squarefree outer-modulus family.  It is recorded as a future audit target, not evidence of a deleted region.

### DRZ 2601.00292

Not used: current author/e-print correction says the missed factor removes the claimed improved bound.

---

## 9. Final classification

### Proved internally

- exact primitive Baker lower-prime threshold as a function of `beta`;
- multiplicative-Fourier sign-preserving `p×r` lemma;
- its exponent `3/4+beta/2` at `alpha=1/2`;
- exact deficits `1/76` to `1/48` across the requested landmarks;
- elementary `j`-second-moment returns the same barrier;
- residual saving needed on top of Baker: `sigma>(beta-1/2)/(beta-1/4)`, hence `2/21` to `1/7`;
- a hypothetical uniform `sigma>1/7` Baker-compatible theorem is quantitatively sufficient for the target corridor.

### Literature-dependent / interface audit

- Baker 2012 Theorem 2;
- Bettin–Chandee trilinear form theorem;
- Wright 2026 fixed-factor and AP-discrepancy theorems;
- FKMS 2025/26 gallant-sheaf definition/theorem;
- Pascadi 2026 complete-Kloosterman setting;
- current Xu–Zhang publication metadata;
- DRZ correction/withdrawal note.

### Open

- any theorem combining Baker's modulus/prime savings with even `R_0^{-1/7-o(1)}` signed residual cancellation uniformly on the full fixed-target Route139 family;
- any certified Xu–Zhang-type extension covering squarefree composite reduced moduli plus outer modulus average with the needed exponent;
- the remaining H5 lower-prime band;
- Goldbach conjecture.

No proof of Goldbach is claimed.

---

## 10. Pre-write scope state

Before G364 output was created, `outputs/G364` was absent.  No Goldbach-project file had been written by this child before creating `RESULT.md` and `TRACE.md`.

`RESULT.md` is now frozen.  SHA-256:

`e5eb6efde223458fc92b532356f009989d0b3a1974ad860e57edc441a39ab99b`

Durable child completion used that exact frozen hash.  `child-spawn-status` returned an empty list (no unresolved spawn transaction), and LWS accepted:

```text
child_task_id: goldbach-g364-260830
durable_task_status: completed
completion_ref: sha256:e5eb6efde223458fc92b532356f009989d0b3a1974ad860e57edc441a39ab99b
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

`RESULT.md` was not modified after hashing.
