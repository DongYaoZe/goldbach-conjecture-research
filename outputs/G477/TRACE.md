# G477 TRACE

Date: 2026-08-30

## Scope

Task: expand the exact Route194 primitive Gauss-character moment before separate Cauchy, classify the first diagonal/off-diagonal, determine whether the diagonal is physical/principal/positive-moment, and seek a centered fixed-gain identity or a no-free-lunch certificate.

Hard write scope: only `outputs/G477/`.

No Lean/lake. No push.

## Durable session

- logical session: `s_df70c952cfda57ffb5392cef`
- run: `r_c9654e31d55c02c1d78f8865`
- durable child: `goldbach-g477-260830`
- Goal mode used.

## Sources read

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G477.md`.
3. `synthesis/PARENT_ROUTE_194_hostile_certified_repaired_M2_conductor_critical.md`.
4. Immediate/current M2 context Routes190/191/193 and Route125/162 normalization/anatomy.
5. `outputs/G446/RESULT.md`, `outputs/G448/RESULT.md`, `outputs/G450/RESULT.md`, all certified inputs to Route194 or its no-free-lunch map.
6. Route125 normalization and later certified H5 context were inspected only to confirm the physical `H^{-1}`, `U=QH`, squarefree M2 and component scope.

No unrequested later sibling result was used as a theorem input.

## Main derivation

### 1. Exact primitive prime-modulus Fourier packet

For prime `q~Q`, kept the Gauss variable `x` inside

`Z_chi = tau_q(chi) overline{chi(N)} H_chi P1_chi P2_chi`.

Grouped tuples by the multiplicative ratio

`xp1p2 / (Nh)`.

This gives a residue function

`C_q(t)=sum A e_q(t N h overline{p1p2})`

and exact identity

`(q-1)^(-1) sum_{chi != chi0} Z_chi = C_q(1)-mean C_q`.

The mean is exactly `-T/(q-1)`, hence is the principal-character correction.

### 2. Principal ledger

The principal mean contributes at physical scale

`H^-1 * Q * (HU/Q) = QH = U = N^beta`,

power-saving for `beta<7/12`.

Thus the diagonal sought by the task cannot be the principal term.

### 3. Coupled positive moment

Expanded `sum_{chi != chi0}|Z_chi|^2` before replacing Gauss sums by their magnitudes.

After nonprincipal orthogonality the two Gauss variables obey a coupled congruence. Summing them exactly gives arithmetic-pair kernel

`q[(q-1) 1_{h1 r1 r2 == h2 p1 p2 (mod q)} - 1]`.

Equivalent centered variance:

`V_q = q(D_q-|T|^2/(q-1))`.

The fixed target `N` cancels exactly in this positive moment.

### 4. Diagonal/off-diagonal

Full congruence is

`h1 r1 r2-h2 p1 p2=kq`, `|k| << H^2`.

At `k=0`, M2 scale separation `H<<P_i` makes the large primes coprime to both h variables. Unique factorization forces `h1=h2` and equality of semiprime products; disjoint boxes give identity, overlapping boxes allow only permutation. Square diagonal is excluded by primitive squarefree M2.

`k!=0` is the genuine shifted product-difference off-diagonal.

### 5. Classification

The `k=0` self diagonal does not exist in the original linear packet. It is created by squaring. It is neither Poisson zero nor principal character.

But if centered off-diagonal signs are discarded, its positive-moment scale is critical:

- tuple L2 mass `L~HU=QH^2`;
- per-q self diagonal in the primitive Gauss moment `~Q^2 L=Q^3H^2`;
- character Cauchy gives `QH` per q;
- Q moduli give `Q^2H`;
- `H^-1` restores `Q^2=N`.

This is the no-free-lunch certificate.

### 6. Not a lower bound

Checked algebraic uniform-ratio example with one equal-weight atom in every nonzero residue. It has a nonzero self diagonal but exact centered variance zero. Therefore the self diagonal is not a lower bound for the true joint moment. A centered off-diagonal theorem remains logically possible.

### 7. Composite squarefree primitive extension

Used primitive orthogonality

`Phi_q(c)=sum_{d|q,c=1 mod d} mu(q/d) phi(d)`.

Hence the primitive moment is a divisor-centered collision sum. The full `d=q` collision is the same ratio congruence; proper divisors are inclusion-exclusion centering terms. Subpower conductor lifts retain this power geometry, while polynomial lifts are already deleted by Route194.

## Checker

Created `outputs/G477/coupled_gauss_check.py`.

It verifies:

- prime character/Gauss completion;
- centered linear identity;
- Parseval centered variance;
- exact coupled Gauss kernel;
- integer k=0 diagonal classification;
- uniform-ratio cancellation counterexample to diagonal lower-bound language;
- critical power ledger.

Draft-time final run: PASS.

## Final theorem target

A sufficient prime-modulus centered theorem is

`sum_{q~Q prime} V_q << Q^3 H^2 N^{-2 eta}`

for some fixed eta>0, uniformly for legal M2 localizers. This gives the original block `O(N^(1-eta))` after q-Cauchy and H^-1.

Full Route194 needs the analogous near-primitive conductor-uniform version.

No such fixed-power gain is proved in G477.

## Final classification

- exact centered identity: proved lemma;
- diagonal = physical main term: refuted;
- diagonal = zero/principal: refuted;
- diagonal = positive-moment artifact: yes;
- positive-moment architecture without centered offdiag cancellation: fixed-power critical;
- diagonal lower bound for joint moment: no;
- new centered fixed-power theorem: open;
- M2: open;
- Goldbach: OPEN.

## Finalization

- `RESULT.md` frozen read-only.
- SHA-256: `f8d6c016ab58837aea4b5bf030ab88fc4be89bb459b62d78000a8897a4ace02f`.
- `RESULT.sha256` written after freeze.
- Final checker and write-scope verification performed after freeze.
