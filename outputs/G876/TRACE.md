# G876 TRACE — cross-block/cross-modulus centered-Kloosterman theorem search

Date: 2026-09-01 (+08:00)  
Task: `tasks/G876.md`  
Durable child: `goldbach-g876-260901`  
Logical session: `s_5092c0cdd0ffdf4b63945ba2`

## T1 — protocol and durable fence

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G876.md` before substantive work.

Applied throughout:

- fixed adversarial even `N`;
- no target averaging;
- preserve physical Möbius/kappa/root-number and one-count chronology;
- no sign is reused after a positive norm;
- unfinished siblings are not positive evidence;
- no Lean/lake;
- no push;
- writes confined to `outputs/G876`;
- finite computations are diagnostic only;
- Goldbach remains OPEN unless a complete independently audited proof is obtained.

Started durable logical session `s_5092c0cdd0ffdf4b63945ba2`, entered Goal mode, and bound LWS child id `goldbach-g876-260901`.

## T2 — dependency chronology

Read frozen G844 as the controlling starting point.

Also read the maintained M2 frontier Route401 and the Wave34 partial frontier Route405.

Task G876 explicitly stated that G824 and G830 were unfinished at dispatch. At G876's own dependency gate:

- `outputs/G824/RESULT.md` was now read-only and its SHA sidecar matched:
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`;
- `outputs/G830/RESULT.md` was still writable and did not match a valid frozen sidecar.

Therefore G824 was allowed to be read as frozen comparison evidence. It was not needed positively in the G876 proof. G830 was excluded and not used positively.

Frozen/hash-valid project evidence used:

```text
1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94  G844 RESULT
28299184bf3433bd08ef1ca9f6caacf7791670a7adff25ee997928a14a0b1d76  G711 RESULT
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  G679 RESULT
f4efb7787116f53e3b554da7ce8398e488db8e23c85025280867d1cb649e982a  G821 RESULT
b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9  G828 RESULT
```

No new external theorem is used positively. Literature-dependent claims about vector/large-sieve criticality are imported only through the frozen G679/G711 audit.

## T3 — starting G844 block

G844 gives the exact centered incidence

`Delta_{d,C}(x,y)=1_{xy=C mod d}-1/phi(d)`

and its complete two-dimensional additive Fourier transform

`K^o_{d,C}(a,b)=S(a,Cb;d)-c_d(a)c_d(b)/phi(d)`.

It also proves the exact reconstruction

`B_{d,C}(u,v)=d^-2 <U_d,K^o_{d,C}V_d>`

and the flat nonzero singular spectrum `d` of `K^o`.

G844's direct Blomer--Pascadi attempt fails because a full prime Fourier vector must be restored and positive short-block restoration costs at least a fixed power. G876 did not repeat that block architecture.

## T4 — pull the block back before taking a norm

On the unit group `U_d`, define the physical centered matrix

`A_{d,C}(x,y)=1_{xy=C}-1/phi(d)`.

Let `P_C` be the inversion/permutation operator

`(P_C f)(x)=f(C x^-1)`

and `Pi_0` the constant projection. Exact row inspection gives

`A_{d,C}=P_C-Pi_0=P_C(I-Pi_0)`.

Since `P_C` is unitary and fixes constants,

`A^*A=I-Pi_0`.

Hence the normalized G844 Kloosterman block is a partial unitary: singular values one with multiplicity `phi(d)-1`, zero on the constant direction.

This rederives the G844 spectrum in the physical residue basis and makes the cross-level sign issue transparent.

Classification: exact proved linear algebra.

## T5 — direct-sum Möbius sign is a gauge

For squarefree `d`, `mu(d)=+/-1`. On the orthogonal direct sum of level spaces,

`oplus_d mu(d) W_d d^-1 K_d^o`

is obtained from

`oplus_d W_d d^-1 K_d^o`

by left multiplication with the block-diagonal unitary `oplus_d mu(d) I_d`.

Therefore inserting the physical Möbius sign changes no singular value, no operator norm, and no Schatten norm.

This is stronger and more precise than saying that a modulus-by-modulus absolute value loses `mu(d)`: **even one global direct-sum Hilbert norm cannot see it.** The sign becomes meaningful only if different modulus blocks are first identified through common physical coordinates.

Classification: new exact proved no-go lemma.

## T6 — whole blocks avoid the G844 short-block restoration loss, but not the M2 wall

Keeping each entire `K_d^o` block avoids the artificial `d^(5/12)` short-frequency restoration factor from G844. However the block operator norm is exactly the trivial normalized value one.

For fixed `j`, global direct-sum Cauchy gives

`|sum_d mu(d)d^-2 <U_d,K_d^o V_d>|`

`<= (sum_d ||U_d||^2/d)^(1/2)(sum_d ||V_d||^2/d)^(1/2)`.

Parseval converts each quotient to the physical prime coefficient `l2` norm. Thus the number of moduli is still paid positively; no new logarithm appears.

The block-restoration defect is therefore bypassed algebraically, not converted into an M2 saving.

## T7 — exact common physical-space compression

Let `P_1,P_2` be the physical prime index sets and `R_{i,d}` the maps reducing those coefficients modulo `d` onto the unit residues.

For fixed legal `j`, put

`C_d=N*j^-1 mod d`

and define

`A_common=sum_d mu(d)W_d R_{1,d}^* A_{d,C_d} R_{2,d}`.

The matrix entry at physical primes `(p1,p2)` is exactly

`sum_d mu(d)W_d (1_{p1p2=N*j^-1 mod d}-1/phi(d))`

`=sum_d mu(d)W_d (1_{d|N-jp1p2}-1/phi(d))`.

This is the central new G876 identity. It keeps every modulus and the full Fourier blocks coherent until after they have been returned to common physical coordinates.

No additive block partition or moduluswise positivity occurs.

Classification: new exact proved common-space operator identity.

## T8 — descendant compatibility

The same pullback works statewise on corrected G789/G791 descendants by replacing the clean target/frequency pair by its exact descended pair, schematically

`N -> N_A`, `j -> vg ell`,

and retaining all external scalar weights in `W_d`.

No physical sign is duplicated. The transform is used once and then inverted once.

Classification: exact coordinate attachment.

## T9 — exact cross-level Gram

Taking the Hilbert--Schmidt norm after common-space assembly gives exactly

`||A_common||_HS^2`

`=sum_{p1,p2}|sum_d mu(d)W_d Delta_d(N-jp1p2)|^2`.

Expanding gives the cross-level covariance

`sum_{d,e}mu(d)mu(e)W_d conj(W_e) sum_{p1,p2}Delta_d Delta_e`.

Thus one global Cauchy retains the Möbius phases inside a single square, but it does not create a gain. Proving the norm small is a second-moment theorem for the same signed divisor shell.

This identifies exactly where a future cross-level relative trace would have to improve on positive direct sums.

Classification: new exact Gram identity / no-free-lunch lemma.

## T10 — deterministic pairwise level overlap

For two legal moduli `d,e`, simultaneous incidences are equivalent to one incidence modulo `lcm(d,e)`.

On a dyadic prime box of scale `P`, the integer product varies over an interval of length `O(P^2)`. Therefore one residue class modulo `l=[d,e]` contains at most

`O(1+P^2/l)`

possible product integers. Each product has only divisor-bounded ordered prime factorization multiplicity. Hence

`# common prime-pair incidences << (1+P^2/[d,e]) N^{o(1)}`.

For `d,e~Q`, `P^2=QH`, this becomes

`<<(1+H(d,e)/Q)N^{o(1)}`.

This gives real pairwise geometric near-orthogonality when the gcd is small. But positive summation of the leading `1` over all level pairs costs `Q^2`; the deterministic overlap estimate alone does not yield the missing log.

Classification: new deterministic proved lemma.

## T11 — multiplicative-character coordinate audit

The physical centered matrix has the exact character expansion

`1_{xy=C}-1/phi(d)=1/phi(d) sum_{chi != chi0} chi(xy C^-1)`.

Therefore the common-space Kloosterman operator is a unitary coordinate of the same nonprincipal same-character covariance studied in G679/G711.

The material geometry obeys

`J P^2=Q^2`.

A tempting idea was that a global character large sieve over all levels might gain a prime-density logarithm while avoiding G844 blocks. The frozen G679/G711 normalization ledger was rechecked before promoting that idea.

The normalized semiprime coefficient does have

`sum |c_u|^2 << P^2/(log P)^2`,

so its square root supplies one true `1/log P`. But unlike prime conductor slices, the full squarefree composite conductor family has no `1/log Q` sparsity. The inherited Route125 macroscopic physical weight is `asymp L` and spends the available prime-density logarithm. Frozen G711 already certifies that the resulting positive vector-large-sieve architecture is critical, not log-saving.

Therefore the apparent extra-log shortcut was rejected before RESULT freeze.

## T12 — comparison with G821/G828

G821 independently pays the full missing material `H` by keeping `h,p1,p2` jointly, but reaches the same logarithmic wall.

G828 turns the joint reciprocal packet into a level-`d` spectral coefficient and isolates either a per-level centered semiprime variance or a signed cross-level substitute.

G876's common-space Gram identifies the cross-level substitute exactly: a future theorem must control the off-diagonal level covariance before direct-sum positivity. A generic spectral basis change cannot do this automatically because the physical common-space norm is already basis-free.

No G821/G828 statement is reused as a second independent saving.

## T13 — G824/G830 chronology conclusion

G824 was unfinished at G876 dispatch but frozen/hash-valid by G876's dependency gate. Its final result gives a literal joint Bettin--Chandee insertion and a component deletion, while its top collar remains power-supercritical. This is compatible comparison evidence only and is not used to prove G876.

G830 remained nonfrozen and was excluded.

## T14 — exact diagnostics

Created `outputs/G876/CHECKER.py`.

It verifies finite instances of:

1. G844 centered Fourier/Kloosterman reconstruction;
2. common physical-space pullback equals the direct centered divisor formula;
3. the exact cross-modulus Hilbert--Schmidt Gram expansion;
4. invariance of centered block Frobenius norm under squarefree `mu(d)` sign;
5. the lcm product-value overlap bound.

Successful run:

```text
PASS centered Fourier/Kloosterman reconstruction cases=22 maxerr=4.572e-15
PASS common-space pullback + exact cross-modulus Gram identity HS2=14.444444444444
PASS block-sign gauge: centered block norms invariant under squarefree mu(d)
PASS lcm-overlap product-value bound
ALL G876 EXACT DIAGNOSTICS PASS
```

Finite calculations are diagnostic only.

## T15 — mathematical conclusion before freeze

New exact content proved by G876:

- normalized G844 centered block is a partial unitary in the physical residue basis;
- cross-level Möbius signs are completely invisible to any orthogonal direct-sum operator/Schatten norm;
- whole-block treatment avoids G844's positive short-block restoration deficit but does not create a new saving;
- all levels can be pulled exactly into one common physical prime matrix before positivity;
- that matrix is exactly the centered Möbius divisor covariance;
- its Hilbert--Schmidt norm is exactly the positive second moment of the signed divisor shell;
- pairwise level overlaps are bounded by `1+P^2/[d,e]` times divisor multiplicity.

No unrestricted `L^-delta` theorem is obtained. Generic positive vector large sieve remains at the frozen G711 critical logarithmic boundary.

M2 remains OPEN. Binary Goldbach remains OPEN.

## T16 — files created

Task-owned files before closeout:

- `outputs/G876/RESULT.md`;
- `outputs/G876/TRACE.md`;
- `outputs/G876/CHECKER.py`.

Closeout validation, RESULT freeze/hash, scope check, secret scan and durable-complete evidence are appended below before completion.

## T17 — completion verification

Closeout timestamp: 2026-09-01 14:23:47 +08:00

Pre-freeze validation completed:

- CHECKER.py: PASS;
- git diff --check -- outputs/G876: PASS;
- template-token scan: PASS;
- strict UTF-8 decode / U+FFFD scan: PASS;
- scope check reports only ?? outputs/G876/ for this task scope;
- Local Shell secret scan over outputs/G876: zero findings.

RESULT.md was then frozen read-only. Frozen SHA-256:

`	ext
6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c  RESULT.md
`

RESULT.sha256 was written with that digest. A final post-freeze checker/hash/read-only/scope/secret verification is run after this TRACE append and before durable completion.

No task-owned file was written outside outputs/G876. No Lean/lake. No push. Goldbach remains OPEN.
## T18 — durable completion

Durable closeout timestamp: 2026-09-01 14:39:40 +08:00

LWS command:

`	ext
python -m lws child-complete goldbach-g876-260901 --completion-ref sha256:6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c --json
`

Returned:

`json
{
  "child_task_id": "goldbach-g876-260901",
  "durable_task_status": "completed",
  "completion_ref": "sha256:6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
`

This append changes TRACE only. Frozen RESULT.md remains untouched and read-only. A final checker/hash/scope/secret verification follows.