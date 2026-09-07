# G930 TRACE

Date: 2026-09-01 (+08:00)
Logical session: `s_15f2e035677a3e5b308b295e`
Goal plan: `6e0c1ff5b154484186e22482ce4858f0`

## 1. Intake and protocol

Task resumed from the user instruction `continue` after an earlier partial G930 discussion.

Read and retained:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G930.md`.

Objective: start from G876's exact common physical matrix

`sum_d mu(d) W_d (1_{d|N-j p1 p2} - 1/phi(d))`

and seek a direct large-sieve/dispersion/trace estimate using cross-`d` Möbius cancellation before operator norms, with one negative logarithm as the desired target.

Constraints retained throughout:

- one fixed sufficiently large adversarial even `N`;
- no target averaging as a substitute for pointwise control;
- exact one-count and sign chronology;
- no Lean/lake;
- no push;
- writes confined to `outputs/G930`.

A durable Local Shell session and Goal plan were started for the completion phase.

## 2. Dependency gate

The following controlling outputs were checked read-only and hash-valid before positive use/comparison:

- G876: `6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c`;
- G711: `28299184bf3433bd08ef1ca9f6caacf7791670a7adff25ee997928a14a0b1d76`;
- G791: `f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453`;
- G871: `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`;
- G878: `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`;
- G874: `a8d8f6c274473198dc89cb630154fa287135a77167b96083cd8cddf806f73b2f`.

G876 is the actual structural dependency: it supplies the common physical cross-modulus operator before positivity. G791/G711 are used as consistency checks for primitive-conductor induction-lift and fixed-`Omega` chronology. G871/G878 supply diagonal-saturation context. G874 only records already-deleted shell components.

No unfinished sibling is promoted.

No new external theorem is used positively in G930.

## 3. First arithmetic reduction: exact pair CRT covariance

For squarefree legal levels `d,e`, set

`g=(d,e)`, `ell=[d,e]`.

On the uniform reduced-residue space modulo `ell`, exact CRT counting gives

`P(x=N mod d)=1/phi(d)`,

`P(x=N mod d and mod e)=1/phi(ell)`.

Therefore

`K(d,e)=E Delta_d Delta_e = 1/phi(ell)-1/(phi(d)phi(e))`.

For squarefree levels,

`phi(d)phi(e)=phi(g)phi(ell)`,

hence

`K(d,e)=(phi(g)-1)/(phi(d)phi(e))`.

Immediate finding:

`(d,e)=1 => K(d,e)=0` exactly.

This is stronger than the deterministic G876 overlap bound at the centered main-term level: coprime level pairs have no CRT-uniform main covariance at all.

## 4. Shared-gcd Möbius hypothesis corrected

An early possible direction was to seek Möbius cancellation in the common gcd of two levels.

Writing

`d=g a`, `e=g b`

with `g,a,b` pairwise coprime and squarefree gives

`mu(d)mu(e)=mu(g)^2 mu(a)mu(b)=mu(a)mu(b)`.

Thus the common-gcd Möbius sign cancels exactly rather than oscillating.

The signed ideal pair kernel is

`mu(a)mu(b)(phi(g)-1)/(phi(g)^2 phi(a)phi(b))`.

Conclusion: no direct `mu(g)` gain exists. Any noncoprime main-term cancellation must use the residual quotients, not the shared divisor itself.

This correction is explicitly preserved because it materially changes the mechanism target.

## 5. Main new theorem: primitive-conductor diagonalization

The pair kernel suggested grouping all common character conductors.

For odd squarefree `r`, let

`phi*(r)=prod_{p|r}(p-2)`

be the number of primitive Dirichlet characters modulo `r`.

All characters modulo squarefree `g` partition by primitive conductor, so

`phi(g)-1 = sum_{r|g,r>1} phi*(r)`.

Substituting this into the signed pair quadratic form and reordering yields exactly

`E |sum_d mu(d)W_d Delta_d|^2`

`= sum_{r>1} phi*(r)/phi(r)^2 * | sum_{b sf,(b,r)=1, rb in D} mu(b)W_{rb}/phi(b) |^2`.

An independent character derivation was also checked:

1. expand each centered projector into nonprincipal characters modulo `d`;
2. group each character by its unique primitive conductor `r|d`, with induction lift `b=d/r`;
3. factor `mu(d)/phi(d)=mu(r)mu(b)/(phi(r)phi(b))`;
4. average on the common unit group;
5. use orthogonality of distinct induced primitive characters.

Both derivations give the same formula.

Central interpretation:

**cross-`d` Möbius cancellation in a positive CRT-uniform covariance exists only along the character-induction lift `b=d/r` for one fixed primitive conductor `r`.**

The outer primitive sign `mu(r)` disappears after the square.

This is the covariance-level form of G791's linear primitive-character factorization.

## 6. Dyadic primitive `b=1` floor

The hard G876 top level family is an odd squarefree dyadic shell `Q<=d<=2Q`.

If `r=d` lies in this shell, any nontrivial squarefree lift `b>1` is odd, hence `b>=3`, so

`rb>=3Q>2Q`.

Therefore the primitive-conductor coefficient at `r=d` contains only `b=1`:

`B_d(W)=W_d`.

The exact covariance consequently has the positive floor

`sum_d phi*(d)/phi(d)^2 |W_d|^2`.

For odd squarefree `d`,

`d phi*(d)/phi(d)^2 = prod_{p|d}(1-1/(p-1)^2)`.

The infinite product over odd primes is positive because the corresponding reciprocal-square sum converges. Thus there is an absolute `c_*>0` with

`phi*(d)/phi(d)^2 >= c_*/d`.

Hence on the dyadic shell

`E|S_W|^2 >= c_*/(2Q) sum_d |W_d|^2`.

This is the decisive no-go: a positive CRT-uniform dispersion/large-sieve norm has an isolated near-primitive block which cross-level Möbius cannot cancel.

It does not refute the original linear fixed-target sum; it refutes a broad proof architecture in which the new gain is expected to appear only after a positive CRT/character norm.

## 7. Relation to prior project barriers

The result matches and sharpens several frozen observations.

- G876: direct-sum level signs are unitary gauge; G930 now identifies the common-space primitive-conductor diagonalization after levels are physically identified.
- G791: the induction lift `b=d/r` is the only long Möbius direction after grouping characters by primitive conductor; G930 proves this is exactly the positive covariance coordinate.
- G711: fixed `Omega(d)` sectors have constant Möbius sign; G930 shows the primitive `b=1` floor survives such positive sectorization.
- G871/G878: fixed-level centered semiprime variance has a genuine diagonal floor. G930 identifies the cross-level arithmetic location of the corresponding positive floor.

No theorem gain is multiplied across these routes.

## 8. Direct positive mechanisms tested and rejected

### 8.1 Shared-gcd cancellation

Rejected exactly because `mu(g)^2=1`.

### 8.2 Coprime-pair main cancellation

Positive exact fact: the centered CRT main is zero for coprime levels.

But this alone does not close the packet. The noncoprime/diagonal primitive floor remains, and actual coprime prime-product covariance is a distribution error requiring a new theorem.

### 8.3 Arbitrary-weight operator norm

Let `K` be the CRT covariance matrix and `D_mu=diag(mu(d))`. The signed covariance is `W* D_mu K D_mu W`. Since `D_mu` is unitary, `D_mu K D_mu` has the same spectrum as `K`.

Thus a uniform arbitrary-coefficient operator norm cannot gain from Möbius. A theorem must use the special physical coefficient class.

### 8.4 Fixed-`Omega` positive decomposition

Rejected as a Möbius source because `mu(d)=(-1)^Omega(d)` is constant on each sector.

### 8.5 Ramaré / divisor switching

No new proof was needed: frozen G791 already shows the central shell is self-dual under divisor switching and that Ramaré's displayed `1/log` is paid back by the designated-prime one-count partition if positivity erases relative signs.

The new primitive floor shows why these mechanisms cannot remove the top `b=1` block after positive diagonalization.

## 9. Sharp successor theorem

The strongest safe successor is the top near-primitive signed cross-conductor theorem.

Retain `b=1`, so primitive conductor and physical modulus coincide:

`r=d~Q`.

Before primitive-character orthogonality or a positive level norm, prove a fixed negative logarithm for the exact linear physical sum

`sum_{j,p1,p2} A_{j,p1,p2} sum_{r~Q}^{odd sf} mu(r) W_r Delta_r(N-jp1p2)`.

In the G876/G711 normalization, a convenient theorem target is `Q^2 L^{-2-delta}` before the inherited positive logarithmic restoration.

Equivalent routes:

- genuinely non-diagonal relative trace across distinct primitive conductors;
- signed dispersion for the actual coprime physical error plus control of the primitive main floor;
- a direct fixed-target Möbius divisor theorem which stays linear through the level sum;
- a shifted-product theorem strong enough to evaluate the relevant physical correlations with signed error.

A theorem only for long induction lifts cannot close the top shell because `b=1` is isolated.

## 10. Diagnostics

Created `outputs/G930/CHECKER.py` using exact `Fraction` arithmetic.

It verifies:

- pair CRT covariance formula by direct unit-group enumeration;
- exact coprime vanishing;
- equality of direct common-space second moment, pair-kernel quadratic form, and primitive-conductor diagonalization;
- Möbius gauge invariance;
- dyadic `b=1` primitive floor;
- shared-gcd sign cancellation;
- fixed-`Omega` sign constancy;
- the exact primitive density product identity.

Recorded output in `CHECKER.txt`:

```text
PASS pair CRT covariance cases=36
PASS primitive-conductor diagonalization families=3
PASS dyadic b=1 primitive floor modulus-cases=183
PASS shared-gcd Mobius cancellation and fixed-Omega sign cases=81
PASS primitive density factor identity cases=810
G930 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)
```

Finite computation is diagnostic only; the proof is the exact CRT/character algebra in RESULT.md.

## 11. Final mathematical status

Verdict:

`EXACT PRIMITIVE-CONDUCTOR DIAGONALIZATION + SHARP POSITIVE-DISPERSION NO-GO`.

New proved content:

- exact centered CRT pair kernel;
- exact coprime main-term orthogonality;
- exact disappearance of the shared gcd Möbius sign;
- exact primitive-conductor diagonalization of the full signed covariance;
- exact odd-dyadic primitive `b=1` positive floor;
- exact arbitrary-weight common-space gauge obstruction.

Not proved:

- one negative logarithm for the original G930 linear sum;
- a non-diagonal cross-primitive relative trace;
- a shifted prime-product asymptotic with the required error;
- M2;
- binary Goldbach.

Goldbach remains OPEN.

## 12. Administrative completion

At the time this TRACE was first written, `RESULT.md`, `CHECKER.py`, and `CHECKER.txt` had been created and the checker passed. During final reread, three purely typographical LaTeX escape corruptions in RESULT were found and repaired: the `sf` label in (930.4), a form-feed-corrupted `\\frac` in (930.19), and the `\\rm odd\\ sf` label in the successor theorem (930.33). No mathematical content changed. Equation (930.28) was also made notationally explicit by restoring the same squarefree/coprimality conditions on the induction lift as in (930.4).

Final protocol results:

- `CHECKER.py` reran successfully after all repairs.
- Control-character scan: zero illegal controls in `RESULT.md`, `TRACE.md`, `CHECKER.py`, `CHECKER.txt`.
- Conflict-marker scan: none.
- `git diff --check -- outputs/G930`: PASS; pathspec status is the expected untracked child directory `?? outputs/G930/` before integration.
- Secret scan over `outputs/G930/**`: no findings.
- Final `RESULT.md` SHA-256: `b1fe1b7d87901dfb2d6d266e4c3f45433b37b352c2171a4955a081d9c4746924`.
- `RESULT.sha256` written with that hash and verified against the frozen file.
- `RESULT.md` read-only: true.
- Writes were confined to `outputs/G930`; no Lean/lake and no push were used.

Durable plan/session completion is performed immediately after this TRACE update.
