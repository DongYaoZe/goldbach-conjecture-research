# G1061 TRACE

Task: `G1061 - Polylog-prime first-order H4 transfer commutator`

## 1. Protocol / durable session

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1061.md` directly.
- Task is not STRICT BLIND.
- Reused the already-bound durable logical session `s_47063ef09122a78aaa519994`; an accidental duplicate local session was cancelled rather than rebound over the durable child.
- Fixed one adversarial sufficiently large even target `N`; no target averaging.
- No Lean/lake. No push. Writes restricted to `outputs/G1061`.

Protocol SHA-256:
`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Task SHA-256:
`928564b94181cfa81da0ff7bb6b25d44a6814ee53a36b58aa77472bc132797af`

## 2. Frozen dependency gate

Read/checked the following frozen project results:

- G609 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`
- G672 `60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`
- G836 `584933a5d4bffcf3143151f40d6cc53a30b77f2a960fcdd92b5d9338c6764e61`
- G947 `d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27`
- G948 `e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450`
- G1004 `3443b1b73ba597fa6dd467b9b5c0309221291067c2dae86d1a9ea881af335f14`

G1063 was inspected only after its completed/frozen result existed, as a consistency check on the later two-prime architecture; it is not needed positively for the G1061 proof. No unfinished sibling theorem is promoted.

No new external theorem is used positively in G1061. New content is elementary exact divisor algebra and deterministic project-state bookkeeping.

## 3. Starting point: G1004 first-order commutator

G1004 already proves the exact matched prime-transfer identity

`C_p = sum_eta sigma_eta log(k_2)(K_p^- - K_p^+) - (log p) sum_eta sigma_eta K_p^+`.

`K_p^-/K_p^+` are complete integrated physical coefficients after removing only the explicit assignment Walsh sign and explicit logarithm. Missing corners are zero.

Important chronology:

- `mu(d)^2` has already been spent and cannot be revived;
- the assignment Walsh sign is the single surviving `mu(e)`;
- reduced Mobius signs, outer `mu(u)`, primitive-collapse sign, kappa/orientation/root-number data remain in the complete coefficient until legitimately used.

G1004 also corrects the earlier broad warning in G947: on a matched reduced state, downstream G681/Route331/345/G708/G729 variables are functions of the common reduced tuple, so the reduced determinant/reflection core is covariant. The unknown is the complete physical coefficient, not the reduced root lattice.

## 4. New completion experiment and proof

The task directory already contained `CHECKER.py`. Its purpose is diagnostic: enumerate physical-style tuples, restore every squarefree divisor term `E|m`, reconstruct `(d,e)`, and compare the divisor sum with `Lambda(m)`.

Re-running/reading it gives:

```text
PASS cases=99361
PASS divisor-recombination maxerr=1.221e-15
PASS composite-q completed zeros=2233
PASS nonzero q>1 completed support is matching prime powers cases=2666
```

The exact proof is simpler than the diagnostic.

Let `m=c-an=kE`. Then `(m,c)=(n,c)=q` because `(a,c)=1`. Since `mu(n)!=0`, `q` is squarefree. For every divisor term with `mu(E)!=0`, define `k=m/E`, `d=(E,c)`, `e=(k,c/d)`. Deterministic target-gcd algebra gives `(d,e)=1` and `de=q`.

The ordinary convolution identity is

`sum_{E|m} mu(E) log(m/E) = Lambda(m)`.

Multiplying by the fixed `mu(n)` gives the physical signed completion.

If `q=p>1` and the completed sum is nonzero, `m=r^j` is a prime power. Since `p=(m,c)` divides `m`, `r=p`. Thus the residue is `mu(n)log p`. With `n=p n_2`, this is `-mu(n_2)log p`.

This exactly matches the sign orientation of the explicit first-order logarithmic defect after descent.

## 5. Why this does not prove the task

The strict H4 packet is not the complete unweighted divisor family. It carries factor/ratio localizers and assignment-dependent parent/support/one-count/kappa/root-number coefficients. Hence the actual sum is a weighted/truncated divisor sum.

G836 already gives the decisive guardrail: once the ratio truncation is removed and all `E|m` states are restored, one has merely undone the H4 factorization and reconstructed the original von Mangoldt coefficient. Inside one strict balanced H4 cell, the completion identity is unavailable as a cancellation theorem.

Therefore the new completion lemma is useful as an obstruction/localization statement, not as H4 closure.

## 6. Boundary and smoothness audit

G1004 proves exact cell restoration:

- internal smooth factor-cell boundaries telescope;
- the residual translation defect is the parent physical weight under the fixed shift `z -> z+2log p`;
- zero extension keeps unmatched parent-support states rather than dropping them.

The smallest allowed shift is `2log2`, a fixed nonzero constant. G609 supplies legal fixed-polylog seminorms but no shrinking translation scale. On the material Fourier band the multiplier `p^{-itau}-p^{itau}` can be O(1). Thus smoothness/Fourier geometry alone does not imply a negative logarithm.

## 7. Prime-tail status

G1004/G948 already delete the large prime tail absolutely using the reciprocal state envelope and

`sum_{p|c,p>=P} 1/p << log|c|/(P log P)`.

For every requested final logarithmic precision one may choose `P=(log N)^B` with `B` fixed sufficiently large. Hence the unresolved first-order theorem only concerns the polylog-prime collar, still including `p=2`.

No sign is spent in this tail deletion.

## 8. Final status

Requested theorem: **OPEN**.

New G1061 exact content:

1. complete target-gcd divisor restoration is compatible with the deterministic `(d,e)` partition;
2. the completed signed block is `mu(n)Lambda(m)`;
3. for `q=p`, nonzero completion forces `m=p^j` and residue `-mu(n_2)log p`;
4. this identifies the explicit first-order log defect as the exact prime-power residue of full completion;
5. the reason it cannot be used to close strict H4 is precisely the physical ratio/parent truncation and coefficient transport.

Weakest sufficient successor: an aggregate fixed-target negative-log bound for `sum_{p|c,p<L^B}(D_p+L_p)` with complete integrated zero-extended physical coefficients and exact sign chronology.

H4 remains OPEN. Binary Goldbach remains OPEN.

## 9. Acceptance / freeze

- Re-ran CHECKER.py: PASS on 99,361 cases; maximum divisor-recombination floating diagnostic error 1.221e-15.
- RESULT frozen read-only before acceptance hash.
- RESULT SHA-256: $hash.
- Scope validation: task artifacts are confined to outputs/G1061; no symlink/reparse-point artifact is present.
- Secret scan: no credential/private-key pattern detected in G1061 artifacts.
- No Lean/lake. No push.
