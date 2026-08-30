# G428 TRACE — later-U1 upper collar / residual-free r=1 attack

Date: 2026-08-30  
Durable child: `goldbach-g428-260830`  
Logical session: `s_99f079762005fbb842cf9e26`  
Run: `r_35cf9768f9f4553dcba6653d`

## 0. Scope and protocol

Task packet: `tasks/G428.md`.

The child was bound to a fresh Goal-mode logical session before substantive work. The task has no independent-duplicate embargo, so relevant already-certified parent routes and supporting child results were permitted as context. Primary theorem statements were still checked directly where used.

Hard discipline maintained:

- fixed even Goldbach target `N` remains adversarial;
- no target averaging is introduced;
- arithmetic signs are retained until a theorem-facing absolute modulus average legally absorbs them;
- no Lean/lake command;
- no push;
- no destructive git operation;
- all child-created project files are under `outputs/G428`;
- the shared `audit/ACTIVITY.jsonl` was not edited because the explicit child write scope says only `outputs/G428`.

Before child writes, `git status -- outputs/G428` was empty. The global workspace already had 3329 dirty/untracked entries from pre-existing/concurrent project work; no global-clean claim is made.

## 1. Sources read

### Task/protocol

- `tasks/G428.md`, SHA-256 `2ac400b1dee86fdad402f8c44cf1f94169405bbd45c060445b0a6e4be7dba7ec`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

### Current project synthesis

- Route175 later-U1 hostile-certified FS27 map, SHA-256 `e4ed9acf6b2355444889157f7f4c0232aa3b16080db046014926afd7b5c58303`.
- Route177 current live obstruction map, SHA-256 `a95383668118bc5c7cdbaf3b0a01306e63d9433b664ce72dcc2ecd90a1d36377`.
- Route162 selector-compressed H5 anatomy, SHA-256 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`.
- Route173 hostile-certified Baker residual absorption, SHA-256 `efc84aee443c92f96350235221ea61a8975b6a7d2118f3ad29577d3a72c669e4`.
- Routes153/156/158, for FS coefficient legality, exact numerator descent and whole-u selector promotion.
- Routes114/115/119, for the earlier Baker theorem map and known ordinary-central gap.

Supporting detailed derivations inspected:

- `outputs/G405/RESULT.md`, Route175 discovery and exact upper-collar deficit.
- `outputs/G417/RESULT.md`, blind hostile duplicate confirming Route175.
- `outputs/G404/RESULT.md`, detailed Baker Lemma-9/10 residual-absorption derivation behind promoted Route173.

No claim is imported merely because it appears in a child result; the formulas used below were rechecked against the primary Baker/Fouvry--Shparlinski statements and exact exponent algebra.

## 2. Primary-source audit

### 2.1 Baker 2012

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351--372, DOI `10.4064/aa156-4-4`.

Local publisher PDF:
`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`, SHA-256
`2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.

Extracted text:
`outputs/G206/sources/baker_2012.txt`, SHA-256
`a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

The PDF was inspected visually at the relevant pages. Source facts used:

- equations (2.24)--(2.25), pp.361--362: Heath--Brown Type-I/Type-II decomposition;
- Theorem-2 setup on p.362: the black-box theorem is stated for `Q^(1/2)<=x<=2Q`;
- Lemma 9 p.363: for `M,N<=q`, primitive numerator,
  `S_II(q,a) << q^(1/8+eps)(MN)^(1/2) J_M(q)^(1/8)J_N(q)^(1/8)`;
- Lemma 10 p.363: `sum_{q~Q}J_K(q) << (K^2 Q+K^4)K^eps`;
- Lemma 11 p.363 follows by Holder;
- proof pp.363--364 separates Type-I Case 1 (`N>Q^(2/5)x^(1/5)`) from Case 2.

This distinction is essential: G428 never applies Baker Theorem 2 where `P>2Q`. It only applies source subarguments with independently checked literal lengths.

### 2.2 Fouvry--Shparlinski 2011

Etienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314, DOI `10.4064/aa150-3-5`.

The publisher PDF was inspected visually.

- Lemma 2.7, printed p.296: for `L,M<=q`, arbitrary fixed inner coefficients,
  `S << ||gamma||_infty q^eps (L M^(1/2)+q^(1/4)L^(1/2)M)`.
- Theorem 3.3, printed p.301:
  `sum_{q~Q} max_{(a,q)=1}|S_q(a;x)| << (Q^(13/10)x^(3/5)+Q^(13/12)x^(5/6))Q^eps`, uniformly for `1<=x<=Q^(3/2)`.

Theorem 3.3 is pointwise in the numerator after the max and averages the genuine modulus family; it never averages the Goldbach target.

### 2.3 Current complete-Kloosterman literature

The current 2026 complete-sum direction was checked as a possible post-completion attachment:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA, published 21 Aug 2026. Theorem 1.1 concerns bilinear forms in complete `S(am,n;c)` at one modulus `c`, with lengths near `sqrt(c)`.
- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, advertises an all-modulus complete-Kloosterman saving, including `c^(-1/32)` at the critical square-root scale.

Neither was imported into a positive estimate because completing the G428 inverse phase introduces a full dual variable and does not literally preserve the varying-prime-modulus + signed-Mobius + material-frequency interface. The negative statement is an interface mismatch, not a claimed impossibility theorem for all spectral technology.

## 3. Starting Route175 geometry

At the primitive squarefree root,

`Q=N^(1/2)`, `P=N^tau`, `R=N^(beta-tau)`.

Route175 gives

`T_U1 << N^o [ Q P R^(1/2) + Q^(5/4) P^(1/2) R ]`.

The upper collar begins at

`h=1-beta`.

Only the first FS27 term fails there, by exponent

`Delta_U=(tau-h)/2`.

For `beta>11/20`, Route162 allows the exact endpoint

`tau=beta`, `r=1`.

This immediately rules out any uniform solution based solely on an `R`-power gain.

## 4. New Baker derivation

### 4.1 Type-II absorption

Write a Heath--Brown Type-II selected-prime block as `p=mn`, with

`M0*N0~P`, `M0<=N0`, and `P^(1/2) <= N0 <= P^(2/3)` at the power scale.

Absorb the complete signed residual into the shorter factor:

`u=r*m`, `U=R*M0`, `V=N0`, `UV=R*P=N^beta`.

The coefficient on `u` is a divisor convolution of the residual `kappa(r)` with a divisor-bounded HB coefficient, hence remains `N^o(1)` after the certified smooth tensor separation. No factorization of `r` is required.

Applying Baker Lemmas 9--10 and Holder yields the four terms

`Q^(9/8)(UV)^(3/4) + Q U^(3/4)V + Q U V^(3/4) + Q^(7/8)UV`.

Put `N0=N^eta`, `tau/2<=eta<=2tau/3`. The hostile exponents are

- `A=9/16+3beta/4`;
- `B<=1/2+3beta/4+tau/6`;
- `C<=1/2+beta-tau/8`;
- `D=7/16+beta`.

Therefore Type II requires

- `beta<7/12`;
- `tau<3-9beta/2`;
- `tau>8beta-4`;
- `beta<9/16`.

On the final G428 region the `D` condition is automatic.

### 4.2 Literal Type-II lengths

The largest possible `V` exponent is `2tau/3`, below `1/2` on the claimed cells. The largest possible `U` exponent is `beta-tau/2`, also below `1/2`. Thus Baker Lemma 9 is source-legal even though the original prime length `P` itself can be greater than `Q`.

### 4.3 Type I

Baker Type-I Case 1 starts when its long factor is greater than `Q^(2/5)P^(1/5)`. Since the Type-I long factor is at least `P^(2/3)`, Case 1 covers all such blocks once `tau>3/7`.

The new lower line derived below satisfies `tau>L_B>=11/24>3/7`, so no Case-2 or black-box Theorem-2 extrapolation is used.

Case 1 gives `Q^(11/10)P^(4/5)` before residual restoration. Restoring `R` absolutely gives exponent

`I=11/20+beta-tau/5`,

hence the exact lower condition

`tau>5beta-9/4 = L_B`.

This dominates the Type-II C lower condition because `L_B-(8beta-4)=7/4-3beta>0` below `7/12`.

### 4.4 New window

The Type-II B upper line is

`U_B=3-9beta/2`.

Thus the exact reopened-Baker window is

`13/24<beta<21/38`, `L_B<tau<U_B`,

because `L_B<U_B` iff `beta<21/38`.

## 5. Exact intersection with Route175

For the first later-U1 band the upper collar is `h<=tau<=d`, with `d=6beta-11/4`.

Exact identities:

- `L_B=h` at `beta=13/24`;
- `U_B=d` at `beta=23/42`;
- `d=beta` at `beta=11/20`;
- `L_B=U_B` at `beta=21/38`.

Therefore:

1. `13/24<beta<23/42`: delete `L_B<tau<=d`;
2. `23/42<beta<11/20`: delete `L_B<tau<U_B`;
3. `11/20<beta<21/38`: delete `L_B<tau<U_B` inside the physical `h<=tau<=beta` collar.

At theorem equality lines no little-o is claimed without additional logarithmic saving.

## 6. Frequency/smooth/prime-power/descent audit

### Material frequencies

Route125 has material frequency length `H=N^(beta-1/2+o(1))` and Poisson prefactor `H^-1`. The theorem is used separately for each `j`; restoring the full material `j` family cancels the prefactor at the fixed-power scale. Smooth Fourier tails beyond `HN^eta` are arbitrary-power small.

### Smooth weights

The hostile-certified G381/Route175 bounded-variation and tensor interface separates the exact Fourier/logarithmic amplitude without making the residual coefficient depend on the outer theorem variables. The HB absorption is then performed on the separated arithmetic coefficient.

### Prime powers

The `Lambda` replacement needed for HB decomposition introduces proper prime powers. Trivial restoration gives `Q R P^(1/2)`, exponent `1/2+beta-tau/2`. On the upper collar this is at most `3beta/2<7/8`, so it is negligible.

### Numerator descent

For `D=(A_j,q)` write `q=Dq'`. The phase descends exactly. On source-good layers all positive `Q` powers improve. On source-bad deep-descent layers use the trivial descended family `(Q/D)PR`; the depth forced by `q'<max(U,V)` and the strict Baker inequalities imply exponent `<1`. Type-I Case 1 only becomes easier with the smaller modulus. Only `N^o(1)` exact divisor layers occur per frequency.

## 7. Fouvry--Shparlinski Theorem 3.3 test

Fixing `r` and restoring it absolutely gives

`R[Q^(13/10)P^(3/5)+Q^(13/12)P^(5/6)]`.

Power exponents:

`F1=13/20+beta-2tau/5`,
`F2=13/24+beta-tau/6`.

`F2=1` exactly on `tau=d=6beta-11/4`.

Hence the theorem has no open upper-U1 coverage after restoring a nontrivial residual family: the first later physical top is `d`, and above `11/20` one has `d>=beta`.

The source condition `P<=Q^(3/2)` is automatic at the original modulus. Under numerator descent, source-bad layers are so deep that the trivial descended family is already power-saving (`beta+2tau/3<1`).

## 8. Exact r=1 audit

At `r=1`, no `R` count remains. Fouvry--Shparlinski Theorem 3.3 yields exponents

`13/20+3beta/5` and `13/24+5beta/6`.

The first is saving for `beta<7/12`; the second is saving only for `beta<11/20`.

Thus the exact local deficit on the actual atom range is

`Delta=(20beta-11)/24`.

A future factor `P^-sigma` on the second FS term must have

`sigma>(20beta-11)/(24beta)`.

The supremum over `11/20<beta<7/12` is `1/21`. This is the sharp clean uniform theorem target isolated by G428 for the residual-free atom.

The reopened Baker Type-II second term `QP^(11/12)` is saving only for `beta<6/11`, below the atom onset. Bettin--Chandee's first arbitrary-coefficient trilinear term maps to `N^(1/2+19beta/20)` and is already critical at `beta=10/19`. Neither reaches `r=1`.

Additive reciprocity moves the difficulty to a prime modulus with a signed `mu(q)` reciprocal sequence. The selector is trivial at `u=p`. No existing audited theorem was found that converts this into the required `P^-1/21` improvement without losing the fixed-target/frequency structure.

## 9. Exact checker

Created `outputs/G428/check_g428.py`.

The first draft accidentally used `65/120=13/24` as a supposedly strict interior sample; its strict-order assertion correctly failed. The sample was changed to `544/1000`, and the final exact-rational checker passes.

Final output in `CHECK_OUTPUT.txt`:

`G428 EXACT CHECKS PASS`

with the reported boundaries `21/38`, `23/42` and residual-free target `P^(-1/21-epsilon)`.

The checker is only an algebraic guardrail; primary-source theorem validity remains literature-dependent.

## 10. Claim classification

- Route175 starting U1 map: hostile-certified project input.
- Baker Lemmas 9--10 / HB decomposition / Type-I Case 1: literature, primary source checked.
- four-term residual-absorbed energy estimate: proved from Baker lemmas + Holder, already consistent with hostile-certified Route173 but re-audited here in the new range.
- new window `13/24<beta<21/38`, `L_B<tau<U_B`: candidate theorem-interface extension.
- exact Route175 intersections: proved algebra.
- frequency/smooth/prime-power/descent restoration: proved from certified interfaces plus direct exponent checks.
- Fouvry--Shparlinski Theorem 3.3 map: literature + proved exponent map.
- residual-free local deficit and uniform `P^-1/21`: proved algebra / open theorem target.
- complete later-U1 upper collar: open.
- Goldbach conjecture: OPEN.

## 11. Files created by G428 before freeze

- `check_g428.py`
- `CHECK_OUTPUT.txt`
- `TRACE.md`
- `RESULT.md`

`RESULT.sha256` is created only during the final freeze step.
