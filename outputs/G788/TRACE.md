# G788 TRACE — varying-modulus Burgess replacement on the high projector

## T0 — task identity and scope

- Task packet: `tasks/G788.md`.
- Durable child: `goldbach-g788-260901`.
- LocalShell logical session: `s_932ac39096c4e34db483f863`.
- Bound with `lws child-bind-session goldbach-g788-260901 --session-id s_932ac39096c4e34db483f863`.
- Authorized write scope: `outputs/G788/**` only.
- No Lean/lake. No push/reset/rebase/clean.
- Fixed adversarial even target `N`; no averaging in `N` except explicit comparison/no-go literature checks.

Initial output directory did not exist and was created only after task/protocol inspection.

## T1 — protocol and inherited frozen inputs

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G788.md`;
- `outputs/G719/RESULT.md`, `outputs/G719/TRACE.md`;
- `outputs/G737/RESULT.md`, `outputs/G737/TRACE.md`.

Verified final inherited RESULT files are read-only and hashes match their recorded frozen identities:

```text
e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d  outputs/G719/RESULT.md  readonly=True
9a7fa05cca7ea971cafcff53fc16ec3649e30641cc56d4b29b031c582694777c  outputs/G737/RESULT.md  readonly=True
```

No unfinished sibling result was promoted to theorem status.

Inherited facts used:

1. `Q=N^(1/2)`, `K=N^kappa`, `A=Q/K`, `R=Q K^(-o(1))`, hostile `kappa<=1/12`.
2. Physical row geometry `q_i=q0+a0 j_i`; pair relation `q2-q1=a0 Delta`.
3. Double detector product map to characters modulo `L=lcm(q1,q2)` has uniform fibers and normalized exact conductor mass `phi*(d)/phi(L)`.
4. Fresh low product-conductor collar `d<=L K^-rho` has mass `<<K^-rho N^o(1)`.
5. On exact physical support all detector character evaluations equal `1`, so the restored high projector has mass `1-O(K^-rho N^o(1))` and is almost identity.
6. Formal fixed-modulus Burgess exponents can be favorable but the physical fixed-character `A`-interval is absent.

## T2 — first search question

Question: can a known average/varying-modulus character theorem supply cancellation before the high projector becomes flat?

Candidate classes examined:

- fixed-character Burgess;
- multiplicative character large sieve / almost-all modulus short sums;
- sparse-modulus additive large sieve;
- quadratic/fixed-order reciprocity large sieve;
- current 2026 Kloosterman-to-character technology.

The working constraint was strict: the theorem must attach to the physical graph `a0 -> q_i(a0)` without duplicating a state, averaging the target `N`, or replacing signed arithmetic weights by a positive norm and later reusing their signs.

## T3 — new Hilbert-space obstruction

For a fixed physical modulus state `s`, define normalized detector-pair measure

`mu_s = 1/(phi(q1)phi(q2))`

and high set `H_s` = pairs whose product conductor exceeds `L K^-rho`.

Let `M_hi(s)=mu_s(H_s)`.

For arbitrary unit phases `z_s(chi1,chi2)` define

`T_s(F)=E_mu[1_H F z]`.

Cauchy gives

`|T_s(F)| <= sqrt(M_hi) ||F||_2`.

This is exact: choose

`F=1_H conjugate(z)/sqrt(M_hi)`.

Then `||F||_2=1` and `T_s(F)=sqrt(M_hi)`.

Therefore

`||T_s||=sqrt(M_hi)`.

On physical support, G737 gives `z=1` and

`M_hi=1-O(K^-rho N^o(1))`,

hence

`||T_s||=1-O(K^-rho N^o(1))`.

Classification: **proved elementary lemma**.

Interpretation: the high obstruction is a rank-one coherent line, not a small exceptional character set. It uses essentially all high-conductor characters with aligned physical phase.

## T4 — direct-sum no-go

For a family of physical states, form

`H = direct_sum_s L2(X_s,mu_s)`

and block-diagonal `T=direct_sum_s T_s`.

Then exactly

`||T||=sup_s ||T_s||`.

So any architecture that independently fixes a modulus fiber, takes a positive `L2`/absolute-value estimate there, and only afterwards sums over physical states has norm `1-o(1)` on the generic high core.

Exact guaranteed K-saving of this method class:

`K^0`.

Important quantifier: this is **not** an impossibility theorem for every conceivable cross-modulus method. It rules out the fiberwise-positive architecture. A new theorem may still exploit arithmetic correlation between different `s` before positivity.

## T5 — moving-modulus occupancy

For fixed nonzero `j`,

`q(a0)=q0+j a0`

is injective, hence a fixed modulus gets at most one physical `a0`.

For a fixed row pair,

`q2-q1=a0 Delta`

determines `a0`. In the wider row-restored setting, G719 gives at most divisor-many `N^o(1)` states.

Thus any theorem requiring an interval inside a fixed character/modulus fiber sees physical inner length `1` (or `N^o(1)`), not `A`.

This is the exact reason formal Burgess cannot attach.

## T6 — primary literature: KST almost-all-modulus short sums

Primary source read on arXiv HTML:

- Oleksiy Klurman, Igor E. Shparlinski, Joni Teräväinen,
  *On Artin's conjecture on average and short character sums*,
  BLMS 57 (2025), 2429–2443,
  DOI `10.1112/blms.70103`, arXiv `2412.13355`.

Theorem 1.2 interface checked directly:

- `x,y>=3`;
- `3<=lambda<=log y/(loglog y)^2`;
- lower size condition on `y`;
- for all but `O(x^0.49)` natural `q<=x`, uniformly over primitive `chi mod q`,
  `|sum_{a<=y} chi(a)| << y/(log y)^(lambda log 2 -1)`.

The same source's proof writes an explicit multiplicative large-sieve moment over `q` and primitive characters with a common inner sequence.

Adversarial comparison at `x~Q`:

`K<=Q^(1/6)` implies `A=Q/K>=Q^(5/6)`.

Therefore an exceptional set of `Q^0.49` moduli would occupy fraction

`Q^(0.49-5/6)=Q^(-103/300)<=K^(-103/50)`

of the physical `A` states if attachment were otherwise valid.

Conclusion: exceptional density is not the obstruction. The theorem's fixed-`q` interval interface is. Each physical `q(a0)` receives one `a0`, so no theorem input interval exists.

Also, the displayed KST good-modulus saving is logarithmic/subpower, not a generic fixed `K^-delta` by itself.

Classification: literature comparison/no-go only; not used to average the target.

## T7 — primary literature: sparse additive large sieve

Read directly from project-cached primary TeX:

`literature/baker_munsch_shparlinski_2103.12659_clean/main.tex`.

Title: Roger C. Baker, Marc Munsch, Igor E. Shparlinski,
*Additive energy and a large sieve inequality for sparse sequences*.

The general quantity has the form

`sum_j sum_{a mod m_j,*} |sum_n a_n e(a n/m_j)|^2`

with one common coefficient sequence `a_n`; improvements depend on additive energy of the modulus sequence.

No legitimate transformation was found that turns the M1 all-order Dirichlet high packet on graph-supported singleton physical states into this interface while retaining the signed one-count structure.

If arbitrary modulus-dependent coefficient vectors are allowed instead, the object is a direct sum and the coherent-line norm obstruction applies.

Classification: no black-box `K^-delta`; physical generic saving remains `K^0` from this attempted interface.

## T8 — fixed-order reciprocity count

For squarefree hard-core `L`,

`X(L) = product_{p|L} C_{p-1}`.

For fixed integer `m`, the number of characters with `psi^m=1` is exactly

`prod_{p|L} gcd(m,p-1)`.

By the uniform detector-pair product map, normalized detector-pair mass of this sector is

`prod gcd(m,p-1) / phi(L)`.

Bound:

`<= m^(omega(L))/phi(L)`.

For fixed `m` and hard-core `L=N^(1-o(1))`, this is `N^(-1+o(1))`.

Thus quadratic/cubic/quartic/other fixed-order reciprocity sectors are negligible compared with high-projector mass `1-o(1)`.

No assertion is made uniformly for `m` growing with `N`.

Classification: exact elementary counting lemma.

## T9 — primary fixed-order/current sources

Checked primary bibliographic/source interfaces:

1. Zihao Liu, *Explicit quadratic large sieve inequality*, Acta Arithmetica 223 (2026), 227–252, DOI `10.4064/aa250722-27-1`, published online 19 May 2026. Publisher abstract states it is an explicit Heath-Brown large sieve for **quadratic characters**.
2. Valentin Blomer, Leo Goldmakher, Benoit Louvel, *L-functions with n-th order twists*, arXiv `1112.1650`, IMRN 2014. The abstract identifies a large sieve for fixed `n`-th order characters.
3. Project-cached Blomer–Pascadi `literature/blomer_pascadi_2607.24311/main.tex`, title *Bilinear forms with Kloosterman sums via quadratic characters*. Its abstract gives new bilinear Kloosterman savings through quadratic-character structure.
4. Project-cached Wright `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, title *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*.

None supplies a proved all-order Dirichlet-character cross-fiber inequality for the M1 coherent section as a direct black box.

No claim of literature exhaustiveness is made; the conclusion is that the audited standard/current candidate interfaces do not attach.

## T10 — sign and one-count hostile audit

The task explicitly forbids sign reuse after a positive norm.

G788 follows this by treating all Möbius, kappa-decomposition, root-number, and inherited arithmetic signs as part of a signed fiber coefficient/vector `W_s`.

The Hilbert norm calculation is used only negatively: it proves that positivity alone leaves a norm-one coherent direction. It is **not** followed by a claim that the discarded signs later cancel.

Likewise, the physical map `a0 -> q(a0)` is kept one-count. No `a0` is copied into multiple points of a fixed modulus interval.

## T11 — desired theorem interface isolated

A future successful theorem needs an estimate schematically like

`| sum_{a0~A} E_{character-pairs in H_{a0}} W(a0,...;chi1,chi2) |`
` <= K^-delta * natural signed envelope`

with `q_i(a0)=q0+a0 j_i` varying **inside** the oscillatory expression.

It must act before replacing `W` by absolute values or independent fiber `L2` norms.

Equivalent target: decorrelate the coherent section

`u_{a0}=1_{H_{a0}}/sqrt(M_hi(a0))`

across different physical moduli by a genuine arithmetic identity/covariance.

Potential mechanisms such as full-order reciprocity or a transformation to a proven Kloosterman bilinear/trilinear form remain speculative; none is claimed here.

## T12 — finite diagnostic checker

Created `outputs/G788/check_g788.py`.

It checks:

- exact conductor-mass partition for sample squarefree `L`;
- exact attainment of the high evaluation norm `sqrt(M_hi)`;
- exact fixed-order torsion count `prod gcd(m,p-1)` by brute enumeration for small squarefree `L`;
- injectivity of `q0+j*a0` for nonzero `j`;
- exponent identity `0.49-5/6=-103/300` and conversion to `K^-103/50` at `K<=Q^(1/6)`.

Run output:

```text
conductor_mass_and_coherent_norm PASS
fixed_order_torsion_count PASS
moving_modulus_graph_occupancy PASS
almost_all_exception_exponent PASS -0.3433333333333334
ALL_G788_DIAGNOSTICS_PASSED
```

Finite checks are diagnostic only.

## T13 — exact saving classification

- low fresh conductor collar: inherited `K^-rho N^o(1)`;
- fixed-order character sector: `N^-1+o(1)` normalized mass for each fixed order bound;
- KST exceptional-modulus set: comparison fraction `<=K^-103/50` if an attachment existed, but it does not;
- fixed-character Burgess on the physical graph: `K^0`;
- standard character large sieve after faithful fiberization: `K^0`;
- sparse additive large sieve as a black box: `K^0` for generic all-order high projector;
- high projector plus any fiberwise positive `L2`: exact guaranteed `K^0` because operator norm is `1-o(1)`.

The no-go scope is deliberately limited to these architectures. A genuine cross-modulus signed theorem remains possible and is exactly what M1 requires.

## T14 — provenance hashes before final freeze

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
cef32a2edeb1cfac5495b123d511cb0a2d11d5f01b834bb5df316cd7b96fea15  tasks/G788.md
e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d  outputs/G719/RESULT.md
de477ba418dbe3330a487e4d69c1daa4339f38020b476ac4da45c62d7a0dfc35  outputs/G719/TRACE.md
9a7fa05cca7ea971cafcff53fc16ec3649e30641cc56d4b29b031c582694777c  outputs/G737/RESULT.md
a1dc6e002df4eaa2dca594045af8dee282cb9056e221c9595b96359af9ebbc99  outputs/G737/TRACE.md
15069f1b90187e9ba22dffe189e5ba07d14d4bc3e6da7b451a7d82957c320bd9  literature/baker_munsch_shparlinski_2103.12659_clean/main.tex
77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400  literature/blomer_pascadi_2607.24311/main.tex
c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f  literature/wright_2604.25177/b-c_with_fixed_R_4.tex
21c3deef012fb2dba967a6fa97fc2223351e5e9874b29a3a18d418b651bf74a8  outputs/G788/check_g788.py
618be1e499555859c1fa008c9742a888d9d47da533f8ed868ea31b6b23088da3  outputs/G788/RESULT.md  (draft before final freeze; final hash rechecked below)
```

Final freeze/hash/scope/secret/durable-completion evidence will be appended after those operations. The frozen RESULT will not be modified after freeze.

## T15 — frozen RESULT and pre-completion validation

Final repository validation before durable completion:

- `python outputs/G788/check_g788.py`: PASS (`ALL_G788_DIAGNOSTICS_PASSED`);
- UTF-8 text hygiene scan: no control characters or trailing whitespace in RESULT/TRACE/checker before freeze;
- `RESULT.md` frozen read-only;
- final RESULT SHA-256: `618be1e499555859c1fa008c9742a888d9d47da533f8ed868ea31b6b23088da3`;
- `RESULT.sha256` contains the same digest;
- scoped `git status --short -- outputs/G788` reports only the new G788 output tree;
- scoped `git diff --check -- outputs/G788`: clean;
- scope: all research-output writes are under `outputs/G788` only (the LWS registry binding/completion metadata are supervisor infrastructure, not project research outputs);
- pre-freeze secret scan on `outputs/G788`: no findings;
- no Lean/lake; no push/reset/rebase/clean.

The frozen RESULT is not modified after this point.

## T16 — durable completion

`lws child-complete` succeeded for `goldbach-g788-260901`:

- durable task status: `completed`;
- completion ref: `sha256:618be1e499555859c1fa008c9742a888d9d47da533f8ed868ea31b6b23088da3`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

The frozen RESULT hash is rechecked below and remains unchanged through completion.
