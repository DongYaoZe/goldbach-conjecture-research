# G1020 TRACE

Date: 2026-09-01
Durable child: `goldbach-g1020-260901`
Durable logical session: `s_63364c87fba0a829762f23f9`

## Scope and protocol

- Read `00_RESEARCH_PROTOCOL.md` directly. SHA-256:
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Read `tasks/G1020.md` directly. SHA-256:
  `873bbc4882462723637ae8e14a26edc97cf1c9c7d8d3b2562d6f3aa2ab7bd3c7`.
- G1020 is not STRICT BLIND.
- Fixed one sufficiently large adversarial even target `N`; no target averaging.
- No Lean/lake command.
- No push.
- Task-owned writes only under `outputs/G1020`.

## Durable-session chronology

The child had already been bound by LWS to durable session

`s_63364c87fba0a829762f23f9`.

An attempted bind from a newly started temporary logical session was rejected by LWS with the expected anti-replay error:

`child already belongs to a different durable LSM session; replacement workers must reuse the existing logical session`.

The existing G1020 logical session was then resumed with takeover. No child binding was overwritten.

## Frozen dependency gate

Directly hash-checked and read-only at the G1020 gate:

```text
G563  584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36
G623  69baab4badfb397505fef847c1f6ca8ac50b700b7bab03f5f78a9904e75c130e
G678  54976b7e58c124baf65da0c4bb326d084aebfbeec4d75a7fb3c2040ea1157022
G841  2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b
G842  549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8
G956  278f3864671521caef12f26ee8d0939ac1eacbc1206745c054518d70098b695e
G1017 dc5d86b00a3027ddddb649877597f228b5ff3b067f58557d242b7d8cef1fafef
G1018 dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f
G1019 13758a89e846565f65adafff6e891692e3c360124c07e3df0f309ed6fac2bb86
```

All were `readonly=True` when checked.

### What each dependency was used for

- **G563:** exact M1 affine high-R geometry, true prime-window semiprime coefficient, and explicit note that internal `p=t` remained undeleted.
- **G623:** hostile-audited row counts, own/cross-unit cleanup, no-shared-semiprime-prime repair, pointwise divisor/factorization bounds.
- **G678:** low-gcd/low-excess maintained core and determinant anatomy.
- **G841:** exact obstruction showing generic raw affine Möbius power estimates contain a Mertens/zeta-hard channel.
- **G842/G956:** relative-trace ancestry and positive-local-density small-shell core.
- **G1017:** high local-prime and short-Delta reductions plus the warning that scalar centering must remain coherent.
- **G1018:** all-sector Ramanujan trace, deletion of every non-identity circle descendant, and all-sector identity density `phi(c1)/c1 * phi(c2)/c2`.
- **G1019:** exact no-go for generic centered-array reductions and termwise centered expansion.

No unfinished sibling was used positively.

## Attack log

### A. Post-determinant character / ratio transform

Checked against frozen G694/G710 ancestry during the exploratory phase. The determinant-ratio character is exactly flat on physical support, so no claim of new character cancellation was made.

**Disposition:** rejected as already-certified tautology.

### B. Root-number / fresh-character reuse

Checked against G843/G671 ancestry during the exploratory phase. Fresh detector characters collapse to a coherent scalar on physical support; normalized root numbers reassemble/cancel according to their exact chronology and cannot be reused after positivity.

**Disposition:** rejected as already spent / exact reassembly.

### C. Scalar or termwise centered expansion

G1019 sharpened the G841 warning: expanding

`(beta1-lambda1)(beta2-lambda2)`

and triangle-bounding the four pieces recreates the naked `lambda1 lambda2 mu(q1)mu(q2)` channel.

**Disposition:** forbidden as a Mertens-safe architecture.

### D. Internal semiprime collision `p=t`

Repository search confirmed that G563 and hostile G576 explicitly retained this layer. No later M1 result found in the maintained ancestry had removed it.

This became the first new G1020 target.

#### Exact coefficient split

Defined

`beta = beta_ne + beta_square`

where `beta_square` is supported on `n=p^2`, and

`gamma = beta_ne - lambda`.

Then exactly

`beta^circ = gamma + beta_square`.

Every centered pair term except `gamma1 conjugate(gamma2)` is supported on a square value on at least one physical row.

#### Square-hit counting lemma

For one fixed physical affine row

`b_j = b_* + r_* j`

of length `J`, let `M` be the number of square values.

For two square hits separated by `Delta`,

`r_* Delta = y_2^2-y_1^2=(y_2-y_1)(y_2+y_1)`.

For fixed `Delta`, at most `tau(|r_*Delta|)` hit pairs occur. Since all legal arguments are polynomial-size in `N`, this is `N^{o(1)}`. Therefore

`C(M,2) <= sum_{Delta<J} tau(|r_*Delta|) << J N^{o(1)}`,

so

`M << J^(1/2) N^{o(1)}`.

On the G623 `e` layer, `J_e asymp K e`, outer count is `AR/e^2`. Thus pair states with at least one square are

`<< (AR/e^2) (Ke)^(3/2) N^{o(1)}
 = AR K^(3/2) e^(-1/2) N^{o(1)}`.

Restoring subpower `e` gives

`AR K^(3/2+o(1))`.

**Classification:** new proved fixed-power component deletion; relative gain `K^(-1/2+o(1))`.

### E. All-sector local-prime truncation

G1018 changes the identity density to

`rho(c1,c2)=phi(c1)/c1 * phi(c2)/c2`.

Applied the G1017 elementary high-prime Euler-tail bound separately to both factors. For

`delta_Z(c)=prod_{p|c,p<=Z}(1-1/p)`,

`|phi(c)/c-delta_Z(c)| <= log(c)/(Z log 2)`.

Because all density factors are in `[0,1]`,

`|rho-delta_Z(c1)delta_Z(c2)|
 <= (log c1+log c2)/(Z log 2)`.

Taking `Z=K^theta` gives a pointwise `K^(-theta+o(1))` gain before the inherited positive envelope is restored.

**Classification:** proved all-sector extension of the frozen G1017 component reduction.

### F. Cross-product Möbius fusion after square deletion

After removing `p=t`, every actual semiprime value in `beta_ne` is a product of two distinct primes, hence squarefree with Möbius value `+1`.

On the maintained unit/no-share packet define

`x1=q2*b1`, `x2=q1*b2`.

Exact checks:

- determinant:
  `x1-x2=q2*b1-q1*b2=N0*Delta`;
- gcd:
  own/cross units and `(b1,b2)=1` imply
  `(x1,x2)=(q1,q2)`;
- signs:
  `mu(x1)=mu(q2)`, `mu(x2)=mu(q1)`;
  therefore `mu(x1)mu(x2)=mu(q1)mu(q2)`.

**Classification:** new proved exact normal form.

### G. Hostile interpretation of the fusion

The sign identity shows the semiprime insertion has even Möbius parity. Absorbing the distinct semiprime into the opposite modulus is an exact relabeling, not fresh sign cancellation.

The centered survivor is

`gamma1 conjugate(gamma2)`

with

`gamma=beta_ne-lambda`.

Its exact four insertion levels are:

1. two actual semiprime insertions;
2. first-side insertion only;
3. second-side insertion only;
4. zero insertions.

The two-insertion level has the crossed-product normal form. The zero-insertion level is the raw affine Möbius/Mertens channel. Separating the levels by triangle inequality before a gain destroys the only possible compensation.

**Classification:** exact theorem-design obstruction; no impossibility claim for a genuinely coupled insertion theorem.

## Final mathematical classification

### New proved content

1. `p=t` internal semiprime-square layer is fixed-power deletable:
   `<< AR K^(3/2+o(1))`.
2. The G1017 local-prime truncation extends to G1018's all-sector product density with the same fixed-power strength.
3. On the distinct-semiprime actual--actual layer,
   `x1=q2b1`, `x2=q1b2` are squarefree crossed products with
   `x1-x2=N0 Delta`, `(x1,x2)=(q1,q2)`, and unchanged Möbius product sign.
4. Cross-product fusion is parity preserving, not a free cancellation source.

### Still open

A fixed power (or even a fixed logarithmic saving) for the final coherent all-sector, large-separation, low-excess, distinct-semiprime insertion covariance while retaining both physical Möbius factors, both true centered semiprime structures, common one-count and fixed target until the gain is secured.

M1 remains OPEN. Binary Goldbach remains OPEN.

## Finite diagnostics

Created `outputs/G1020/CHECKER.py` using stdlib only.

Recorded output in `outputs/G1020/CHECKER.txt`:

```text
square_hit_divisor_budget_checks 4000
cross_product_mobius_normal_form_checks 12000
centered_square_split_checks 10000
G1020_DIAGNOSTICS_PASS
```

The checker validates only finite exact algebra. It is not evidence for the infinite asymptotic theorem.

## External-source discipline

No new external theorem is used positively by G1020.

All positive non-elementary analytic inputs are frozen project results. New G1020 proofs use only elementary integer factorization, Möbius/squarefree algebra, Euler products, and the standard divisor bound already used throughout the project.

No correction/withdrawal claim about external literature is introduced.

## Final verification

- `CHECKER.py`: PASS on all recorded diagnostics.
- UTF-8/trailing-whitespace check: PASS.
- Owned-file scope before hash: `CHECKER.py`, `CHECKER.txt`, `RESULT.md`, `TRACE.md` only.
- Local Shell secret scan on `outputs/G1020/**/*`: no findings.
- Final `RESULT.md` SHA-256:
  `810d7d6cf67736884a55579c2806b57688dd610f6ab801085e5694204481da34`.
- `RESULT.sha256` written under `outputs/G1020`.
- RESULT freeze/read-only and durable child completion were performed after the hash entry.
- Final freeze check: `RESULT.md readonly=True`, SHA-256 still `810d7d6cf67736884a55579c2806b57688dd610f6ab801085e5694204481da34`.
- `lws child-complete goldbach-g1020-260901` returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, with the same hash as `completion_ref`.
