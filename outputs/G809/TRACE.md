# G809 TRACE — primary-source audit of Bado modern distribution inputs

Date: 2026-09-01  
Durable child: `goldbach-g809-260901`  
Local Shell logical session: `s_3293144e2dcdeda398a78560`  
Owned tree: `outputs/G809` only.

## 1. Assignment and protocol

Read independently:

- `tasks/G809.md`;
- `00_RESEARCH_PROTOCOL.md`.

Hard constraints carried throughout: one adversarial fixed even `N`; no target averaging as a positive substitute; physical signs preserved; no Lean/lake; no push; no writes outside `outputs/G809`; every positive external theorem must be read in a primary source and status-checked.

Bound this logical session to the durable child with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g809-260901 --session-id s_3293144e2dcdeda398a78560
```

The bind command returned the matching child/session pair successfully.

## 2. Provisional project clues, not theorem authority

Before the independent source audit I located project references to Bado and read the following only to identify candidate source names and theorem numbers:

- `synthesis/PARENT_ROUTE_385_candidate_Bado_1plus1p768_breakthrough_gate.md`;
- `outputs/G771/RESULT.md`;
- `outputs/G797/RESULT.md`;
- `tasks/BATCH_25_G796_G843_MANIFEST.md`.

These were treated as navigation clues. No theorem hypothesis in `RESULT.md` was imported from them.

## 3. Primary Bado read

Read the author-uploaded 19-Aug-2026 Bado manuscript itself.

Extracted its positive modern theorem dependencies from the manuscript text:

1. Runbo Li Theorem 1.1: fixed-target `D_{1,2}(N)>=1.9728 C(N)N/log^2 N`.
2. Lichtman Proposition 5.2: Bado Proposition 4.1 baseline and Proposition 4.5 Type-II branch.
3. Lichtman Proposition 3.2: Bado Proposition 4.5 two-large-variable branch.
4. Lichtman modified well-factorable sieve weights / anatomy function.
5. Lichtman Heath–Brown identity and truncation lemmas.

Bado explicitly says that Proposition 4.5 is not a formal application of Lichtman Proposition 6.6; the needed cases are rebuilt from Propositions 5.2 and 3.2. Therefore Prop. 6.6 was classified as not positively imported.

Bado's bibliography did not reveal any direct Pascadi theorem call.

## 4. Lichtman primary-source audit

Read current arXiv `2309.08522` v1, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*.

### 4.1 Proposition 5.2

Recorded the exact relevant legal interface:

- dyadic variables `N M \asymp x`;
- `Q1<N x^{-eps}`;
- `N^2 Q2 Q3^2<x^{1-8eps}`;
- `a^theta N Q1 Q2^5 Q3^2<x^{2-15eps}`;
- `(NQ3/Q2)^{2theta} N Q1 Q2^5 Q3^2<x^{2-15eps}`;
- both convolution sequences `alpha_n` and `beta_m` are 1-bounded;
- `alpha_n` is Siegel–Walfisz and supported on `z0`-rough integers;
- modulus-factor coefficient sequences are 1-bounded;
- supremum over `0<|a|<x^{1+eps}`.

The final residue supremum is the key fixed-target fact: the adversarial Goldbach target can be inserted as `a=N`; no average over even targets is required.

### 4.2 Proposition 3.2

Recorded:

- `N1,N2>=x^{3eps}`;
- `N1 N2 M \asymp x`;
- `Q<=(x/M)^{2/3-3eps}`;
- small grouped coefficient `alpha_m` may be divisor-bounded `tau(m)^{B0}`;
- no arbitrary coefficient is available on the two large rough variables;
- multiplication by `log n1` is explicitly allowed;
- supremum is over every nonzero residue `a`.

This coefficient structure triggered an adversarial check of Bado's Heath–Brown factor provenance; see §7.

### 4.3 Lemmas 4.1 and 4.3

Read both rather than relying on Bado's sentence.

Finding: Bado's Type-II discussion attributes polylogarithmic truncation with arbitrarily large saving to Lemma 4.3. Primary Lemma 4.3 does not provide that tail saving. It says that divisor-function truncation of a rough divisor-bounded Siegel–Walfisz sequence preserves the Siegel–Walfisz property.

Then read Lichtman's proof of Proposition 3.1. There Lichtman first invokes Lemma 4.1 to discard the large-divisor-value tail, and only afterwards uses Lemma 4.3 to preserve the short sequence's Siegel–Walfisz property. This established that the Bado citation conflates two steps.

### 4.4 Definition 1.3 / §6.1

Checked the actual definition of well-factorable sequences and the modified Iwaniec upper/lower weights. Lichtman explicitly uses modified weights that retain the sieve upper/lower property and are well-factorable; the argument does not pretend that the original unmodified weights have this property.

### 4.5 Equation (6.2)

Recorded the anatomy level

`vartheta_alpha(t)=min((1+t)/2, [1-(3/2-2theta)t]/(1+theta), 1-(alpha theta+3t)/2)`.

Specialization at `alpha=1`, `theta=7/32` was checked exactly; see §8.

### 4.6 Lemma 3.3 sign check

The current v1 rendering displays a coefficient sign `(-1)^j` in the Heath–Brown identity. Tested the formula at `k=1`, `n` prime: it gives `-log n`, contradicting `Lambda(n)=+log n`. Thus the display has an apparent source typo. Bado uses `(-1)^{j-1}`, which passes the sanity check. No positivity/sign-reuse step is involved in this correction.

## 5. Runbo Li primary-source audit

Read current arXiv `2405.05727` v4 and checked the 2026 journal manifestation.

Theorem 1.1 is stated for sufficiently large even `N` and gives

`D_{1,2}(N)>=1.9728 C(N)N/(log N)^2`.

The normalization of `C(N)` matches Bado's imported quantity. This is a legal fixed-target lower input.

Status check: the paper is now published in *Mathematical Reports* 28(78), nos. 1–2 (2026), pp. 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`. No correction/withdrawal affecting the theorem was found.

Dependency check inside Li's own paper: the distribution input for Goldbach Theorem 1.1 is attributed to Lichtman. Pascadi is invoked for Li's separate almost-prime-twin Theorem 1.3. This removed the apparent possibility of a hidden Pascadi dependency inside the Bado->Li Goldbach edge.

## 6. Pascadi primary-source audit / no-edge classification

Read current arXiv `2505.00653` v2, *On the exponents of distribution of primes and smooth numbers*. The arXiv status records v2 as correcting a few typos.

For the potentially relevant prime distribution theorem, recorded the fixed-residue quantifier: nonzero `a` is fixed and the implied constant may depend on `a`; the levels include `5/8` for triply-well-factorable weights and `3/5` for upper-bound well-factorable linear-sieve weights.

Consequences:

- this is not directly uniform in the moving adversarial Goldbach residue `a=N`;
- more importantly, Bado does not need it because Li's Goldbach Theorem 1.1 uses Lichtman's distribution result instead.

Classified Pascadi as comparison/no-edge, not a positive G809 input.

## 7. Bado cell checks

### 7.1 Baseline Proposition 4.1

Mapped Bado's scales

- short variable `U=x^rho`;
- `Q1=x^{rho-2eta}`;
- `Q2=x^{1-2rho-10eta}`;
- `Q3=1`.

Substitution in Lichtman Prop. 5.2 yields the principal threshold

`rho>(3+theta)/8=103/256`

and the weaker fourth-condition threshold

`rho>(3-2theta)/(8-6theta)=41/107`.

Bado assumes `rho0>103/256`; coefficient classes are prime indicators, hence 1-bounded and rough/SW. Residue `N` lies in Lichtman's `|a|<x^{1+eps}` supremum because the local analytic scale is Goldbach-sized up to logarithmic factors.

Result: PASS.

### 7.2 Type-II Proposition 4.5

Mapped Bado's modulus factors to Lichtman Prop. 5.2:

- `Q1=x^{nu-2eps}`;
- separate outer prime `Q2=x^s`;
- remaining well-factorable part `Q3=x^{vartheta_*(s)-s-nu+2eps}`.

The resulting principal exponent constraints are exactly Bado's admissibility inequalities. Short coefficient is `1` or `mu`; long grouped coefficient is only divisor-bounded.

Found the printed citation defect described in §4.3.

Constructed local repair: truncate long `beta` at `T=(log x)^C`. On the discarded tail,

`|beta| 1_{|beta|>T} <= T^{-1} tau(v)^{2B}`.

The long interval has `V=x/U>=x^{2/3+eps}`, while the total modulus is at most `x^{153/256+o(1)}`. The fixed margin

`2/3-153/256=53/768`

allows Lichtman Lemma 4.1 to control the divisor tail in progressions; dyadic/modulus summations cost only logarithms. Choose `C` large, discard the tail, divide retained beta by `T`, and absorb the normalization by requesting a stronger `log^{-A}` output from Prop. 5.2.

Result: printed citation incomplete; primary-source local repair available.

### 7.3 Two-large-variable Proposition 4.5

Potential mismatch checked: Lichtman Prop. 3.2 permits no arbitrary coefficients on the two large rough variables. In Heath–Brown `k=3`, Möbius coefficients occur only on truncated `m_i` factors. Their cube-root cutoff is much smaller than the Bado `N^{1/3-eps}` large-variable threshold in the relevant prime scales, so the two genuinely large variables must be `n`-type variables. They carry coefficient 1, with at most the explicitly permitted `log n1`.

The grouped small product carries the divisor-bounded coefficient, precisely where Prop. 3.2 allows it.

Modulus check: Bado level is at most `x^{153/256-c eps}`, while Prop. 3.2 permits essentially `(x/M)^{2/3}` and `M=x^{O(eps)}`. The fixed gap is again `53/768`.

Result: PASS.

## 8. Exact diagnostic arithmetic

Ran a short exact-rational Python diagnostic only; no finite computation is treated as an infinite proof.

Obtained:

- `(3+7/32)/8 = 103/256 = 0.40234375`;
- `(3-2(7/32))/(8-6(7/32)) = 41/107`;
- `2/3-153/256 = 53/768`;
- anatomy balance `mu=25/128`;
- `vartheta(mu)=153/256`.

Also sanity-tested the displayed Lichtman Heath–Brown sign at `k=1`.

## 9. Final mathematical classification

The source audit does not find a fatal modern-theorem mismatch.

Positive imports:

- Runbo Li fixed-target lower bound: PASS;
- Lichtman Prop. 5.2 baseline: PASS;
- Lichtman Prop. 5.2 Type II: legal after inserting the missing Lemma-4.1 tail-removal step;
- Lichtman Prop. 3.2 two-large: PASS;
- Lichtman anatomy and modified well-factorable weights: PASS.

Source-text issues:

- Bado cites Lemma 4.3 for more than it states; repaired locally from Lemma 4.1 + the primary proof pattern of Prop. 3.1;
- Lichtman v1's displayed Heath–Brown sign appears mistyped; Bado uses the correct sign.

Non-imports:

- Pascadi: no edge to Bado's imported Goldbach theorem;
- Lichtman Prop. 6.6: explicitly not used formally.

Therefore G809's verdict is **conditional pass with one explicit local citation repair** at the modern-source/interface level. It does not certify Bado's internal singular-series, Buchstab, one-count, endpoint, or numerical arguments. **Goldbach remains OPEN.**

## 10. Final freeze and pre-completion validation

- `git diff --check -- outputs/G809`: PASS.
- Scoped `git status --short -- outputs/G809`: exactly the child-owned untracked `outputs/G809/` tree.
- Local Shell `secret_scan` on `outputs/G809/**`: zero findings.
- Produced project artifacts are confined to `outputs/G809`: `RESULT.md`, `TRACE.md`, `RESULT.sha256`.
- `RESULT.md` was frozen read-only (`ReadOnly, Archive`).
- Frozen RESULT SHA-256: `a37edfbcaaa8c73b6dece1c38d9db98e714a126bafef46a3943c9c241d271b98`.
- `RESULT.sha256` records that digest and a post-freeze recomputation matched exactly.

The frozen mathematical verdict is unchanged: modern-source/interface **conditional PASS after the explicit Lemma-4.1 Type-II tail repair; Goldbach remains OPEN.**

## 11. Durable completion

LWS completion succeeded:

- child: `goldbach-g809-260901`;
- completion ref: `sha256:a37edfbcaaa8c73b6dece1c38d9db98e714a126bafef46a3943c9c241d271b98`;
- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- generation: `0`;
- protocol revision: `1`.

## 12. Post-completion continuation cleanup

The explicit follow-up requested after durable completion was performed. A fresh Local Shell `secret_scan` over `outputs/G809/**` returned zero findings. `RESULT.md` was not modified; its frozen SHA-256 remains `a37edfbcaaa8c73b6dece1c38d9db98e714a126bafef46a3943c9c241d271b98`. The independent Goal/LSM session is now being closed after this cleanup.
