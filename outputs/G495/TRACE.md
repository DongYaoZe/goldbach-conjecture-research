# G495 TRACE

Date: 2026-08-30  
Durable child: `goldbach-g495-260830`  
Logical session: `s_3389f5bc3f0367f271ccabbc`

## Scope / protocol

- Read `tasks/G495.md` and `00_RESEARCH_PROTOCOL.md` first.
- Fixed adversarial `N` throughout.
- Wrote only under `outputs/G495`.
- No Lean/lake commands and no push.
- Goal: compare G475 shifted two-Möbius progression energy with G477 centered semiprime product-difference variance without falsely identifying projections that lose polynomial families.

## Project sources read

1. `tasks/G475.md`, `outputs/G475/RESULT.md`.
   - Recorded the primitive `m=1` scales `Q=N^(1/2)`, `P=N^(beta/2)`, `H=N^(beta-1/2)`, `P^2=QH`, `L=Q/P=P/H`.
   - Recorded G475 residue energy `V_{p,q,A}=sum_b |R_b|^2` and its exact off-diagonal `d_2=d_1+qr` with rational reciprocal phase.
   - Recorded the conditional diagonal-sized energy target and its worst `N^(-1/48)` closure margin.
2. `tasks/G477.md`, `outputs/G477/RESULT.md`.
   - Recorded the exact prime-modulus centered ratio variance and collision condition `h_1 r_1 r_2 ≡ h_2 p_1 p_2 (mod D)`.
   - Recorded the integer shift `h_1r_1r_2-h_2p_1p_2=kD`, `|k|<<H^2`, the principal baseline, and the positive-moment self-diagonal classification.
3. `synthesis/PARENT_ROUTE_194_hostile_certified_repaired_M2_conductor_critical.md`.
   - Used only the certified critical near-primitive conductor normalization and target scale.
4. `synthesis/PARENT_ROUTE_201_certified_M2_primitive_divisor_projector.md` and `outputs/G463/RESULT.md`.
   - Used the exact fact that the `m=1` divisor-projector face is the original primitive M2 reciprocal packet, giving a common single-copy parent kernel.
5. Neighboring task packets G493/G494 were inspected for wave context. Their RESULT files were absent, so no sibling conclusions were imported.

## Primary literature audit

Audited Ayyad--Cochrane--Zheng, *The congruence x1x2 ≡ x3x4 (mod p), the equation x1x2=x3x4 and mean values of character sums*, J. Number Theory 59 (1996), primary author-hosted PDF:

`https://www.math.ksu.edu/~cochrane/research/xyuvmodp.pdf`

Theorem 1 gives, for a four-dimensional interval box avoiding the coordinate planes,

`#(B ∩ V) = |B|/p + O(|B|^(1/2) log^2 p)`.

For the reduced G477 lengths `X,X,P,P`, the square-root error is `XP=QH^2`, exactly the centered self-diagonal/critical collision scale. This was used only as a benchmark: the actual G477 coefficients are prime/product-supported and complex, so the theorem is not claimed as a literal estimate for the target.

A general-modulus product-congruence analogue in the Cochrane--Shi literature was also checked at theorem-shape level; on near-primitive moduli it retains square-root-box scale up to divisor/subpower factors, hence does not create a fixed power at the present lengths.

## Derivation 1: common projector template

Defined the single-copy primitive M2 kernel schematically as

`K(d,y)=mu(d) A(y) e_d(N h / (p1 p2))`, with `y=(h,p1,p2)` and inverse interpreted modulo `d`.

The unrestricted two-copy kernel is `K(d1,y1) conjugate(K(d2,y2))`.

- G475 freezes `y1=y2` and applies an additive residue projector to `(d1,d2)` modulo one prime factor `q~P`.
- G477 freezes `d1=d2=D` and applies a multiplicative ratio projector to `(y1,y2)` modulo `D~Q`, followed by exact principal centering.

This yields the common abstract centered fiber-energy functional but not an arithmetic equivalence.

## Derivation 2: exact G475 compression

Starting from

`d2=d1+q r`, `q~P`, `|r|<<L=Q/P`,

the phase identity was rederived:

`A qbar (d1bar-d2bar) = A r (d1 d2)^bar (mod p)`.

Because `P^2=QH` and `H` is a fixed positive power on compact M2 strips, `P^2 >> Q`. Hence a nonzero difference `Delta=d2-d1=O(Q)` cannot contain two distinct admissible `P`-sized prime factors. On G475 support, `q` is therefore uniquely recoverable from `Delta`, and `r=Delta/q`.

This removes one explicit variable but does not shorten the family: `#q * #r ~ P L = Q`, the same power as the `Delta` range.

## Derivation 3: exact G477 four-variable grouping

Grouped one short frequency and one large prime:

`x=h p1`, `y=p2`.

Since `H << P`, the representation `x=hp` is unique: from `hp=h'p'`, a distinct prime `p` would divide `h'<p`, impossible.

Thus the six-variable collision becomes exactly a weighted four-variable product energy

`x1 y1 ≡ x2 y2 (mod D)`

with `X=HP` and `Y=P`. The integer shift remains

`x1 y1-x2 y2=kD`, `|k|<<XP/Q=H^2`.

## Cross-direction family-loss audit

- G477 -> G475 must release the `d` diagonal to `d2=d1+qr`, paying `L=Q/P=N^((1-beta)/2)` partners per fixed residue line.
- G475 -> G477 must release the M2 tuple diagonal to a ratio fiber. The single-copy tuple count is `HP^2=QH^2`; divided among `Q` ratio classes, the power occupancy is `H^2=N^(2beta-1)`.

Both are polynomial. Their ratio and product are

`L/H^2 = N^((3-5beta)/2)`,
`L H^2 = HP`.

Hence direct equivalence is forbidden by the task's family-preservation requirement.

A second irreversible difference was recorded: fixed `N` remains in G475's rational phase, while G477's positive centered collision cancels `N` exactly.

## Finite checker

A task-local checker was run before final writing and then preserved as `checker.py`. It checks:

- rational exponent identities at both M2 endpoints;
- 1,688 finite coprime instances of the G475 reciprocal-difference identity;
- injectivity of `(q,r)->Delta` in a toy `P^2>Delta` regime;
- uniqueness of `hp`;
- equality of direct six-variable and grouped four-variable weighted G477 collision sums;
- exact centered fiber identity;
- `sqrt(X^2P^2)=XP=QH^2`.

Final checker output:

```text
beta 4/7 L 3/14 H^2 1/7 X 5/14 L/H^2 1/14
beta 7/12 L 5/24 H^2 1/6 X 3/8 L/H^2 1/24
G475 phase checks 1688 Delta injections 10
G477 direct/grouped weighted collision 350 350 alpha support 9
centered identity PASS; collision= 350 T= 0 centered= 350
ACZ scale identity sqrt(volume)=X*P=Q*H^2: PASS
G495 structural checker: PASS
```

Finite checks certify algebra only.

## Final mathematical verdict

- Common parent kernel: YES.
- Common abstract centered projector-energy template: YES.
- Exact arithmetic equivalence G475 <-> G477 without polynomial family loss: NO.
- G475 exact dimensional reduction: `(q,r)->Delta`, no family-size gain.
- G477 exact dimensional reduction: six variables -> four-variable weighted product congruence, shift still `H^2`.
- Audited classical product-congruence square-root theorem: only critical at these lengths, not fixed-power saving and not literal for structured coefficients.
- M2: OPEN.
- Goldbach: OPEN.

## Finalization

- RESULT SHA-256: `805a3c78232575a0ab3d1ed1f403930ee6442baac36d8b9296f0fb74613fbab3`
- RESULT frozen read-only and hash re-verified.
- RESULT.sha256 written under outputs/G495.
- Final restricted scope contains RESULT.md, TRACE.md, checker.py, RESULT.sha256 only.
- Durable completion reference: `sha256:805a3c78232575a0ab3d1ed1f403930ee6442baac36d8b9296f0fb74613fbab3`

