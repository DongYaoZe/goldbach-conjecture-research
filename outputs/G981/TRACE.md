# G981 TRACE — unified A0/post-4/7 pretrace theorem

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g981-260901`  
Logical session: `s_26cd3ddadd387e00192904de`  
Goal plan: `12bbc13821e7420c950a2f198dc712ca`

## T00 — task and protocol

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G981.md`.

Task objective: use G924's common pre-Cauchy covariance behind Stage-A `A0` and the post-`4/7` Irving wall, and either prove one fixed-target theorem which controls both or isolate the sharp missing theorem.

Protocol constraints maintained throughout:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging;
- preserve physical one-count and Möbius/kappa/root-number chronology;
- no sign reuse after positivity;
- external positive theorem use only after primary-source audit;
- no Lean/lake;
- no push;
- all writes confined to `outputs/G981`.

Started/resumed Local Shell logical session `s_26cd3ddadd387e00192904de` and Goal plan `12bbc13821e7420c950a2f198dc712ca`.  Durable task `goldbach-g981-260901` was bound to this session.

## T01 — frozen dependency gate

Frozen/hash-valid project inputs checked and used:

- G857/G858 — exact equality-specific hard-variable Abel/Stieltjes separation;
- G912 — unrestricted squarefree `Omega(r)=7` partition commutes with that interface;
- G917 — literal physical A0 scalar;
- G919 — standard resonant major arcs reconstruct A0;
- G923 — exact reciprocity and physical `q=rp` one-count orientation;
- G924 — common pre-Cauchy origin and `H^{-1/2}` sufficient scale;
- later G980, once frozen/hash-valid, — exact full hard-prime completion and its `NH^{1/2}` norm obstruction.

At the initial dependency gate G974--G980 had not yet returned.  They were not used to generate the first derivation.  On continuation, G974 and G980 were frozen/hash-valid and used as comparison/cross-check evidence.  G975/G976/G977/G979 had RESULT text but no final hash-valid freeze at the G981 comparison gate and were not used positively; G978 had no returned RESULT.

## T02 — common pretrace packet

From G923, after exact additive reciprocity the terminal packet is schematically

`H^{-1} sum_h c_h sum_{q phys} b_{q,h} sum_{n~P} Lambda(n) e_q(Nh n^{-1})`,

with

`Q=q~N^(1/2)`, `P=N^beta`, `H=P/Q=N^(beta-1/2)`.

G857/G858 was reread at the coefficient level.  The important legal interface is stronger than a generic bounded-coefficient slogan:

- no nonexceptional discrete selector involving the running hard `n` survives outside the reciprocal kernel;
- physical residual one-count/Vaughan/gcd data is independent of the running hard variable;
- remaining `n` dependence is scalar or bounded-variation smooth data and is removed exactly by Abel/Stieltjes superposition.

This permits Vaughan factorization of the hard `Lambda(n)` before a theorem call without silently creating an arbitrary three-variable hard mask.

## T03 — first candidate and hostile correction

The first exploratory completion suggested the following attractive route:

1. Vaughan-factorize the hard prime `n=uv`;
2. complete one factor;
3. combine the physical `h` family with the other factor;
4. hope to apply Blomer--Pascadi's `q^{-1/32}` critical Kloosterman saving.

The coefficient-energy calculation was genuinely favorable, but the initial `q^{-1/32}` attachment was **wrong**.

The Blomer--Pascadi primary TeX was reread directly.  Its headline `c^{-1/32}` saving is explicitly for two additive intervals of length about `sqrt(c)`.  After the exact G981 grouping, both theorem-facing additive coordinates range over the complete residue system modulo `q`.  Sparse support cardinality does not reduce their containing additive interval length.

Therefore the apparent global `N^(63/64)` bound was rejected before RESULT freeze.  This hostile correction is a central part of the final conclusion, not a cosmetic edit.

Frozen G980 subsequently provided an independent cross-check: its full-prime completion audit also finds no source-level full-vector Blomer--Pascadi saving.

## T04 — hard-Vaughan scale choice

Read Irving's primary source directly:

`outputs/G483/sources/irving-src/kloost_paper2.tex`.

Verified:

- Vaughan uses `U=V<=x^(1/3)`;
- Type I may be restricted to short factor `L<=U`;
- Type II has `U<=L<=x/U` and `LM~x`;
- the Type-II product support `lm~x` may be removed by Fourier analysis;
- Type-I lemma has
  `sum_{q~Q}|W_{a,q}| << (LM+Q^(3/2)L)(aQ)^eps`.

Choose the hard-prime Vaughan cutoff

`U0=H`.

This is admissible because `H<=P^(1/3)` on the entire U1 strict strip.

Type-I dangerous power becomes

`Q^(3/2)H = N^(beta+1/4)`,

which is at most `N^(5/6)` at the hostile top `beta=7/12`.  Thus the old reoriented Type-I power obstruction is gone; this does not yet estimate Type II.

## T05 — exact one-factor completion

For a Type-II cell orient the factors so

`H <= U <= sqrt(P)`, `UV~P`, `V<=P/H=Q~q`.

After the legal smooth/product support separation, write one atom

`T_q=(1/H) sum_{h,u,v} A_q(h,u) B_q(v) e_q(Nh (uv)^-1)`.

Define

`Bhat_q(k)=sum_v B_q(v)e_q(-kv)`.

Finite Fourier inversion gives exactly

`T_q=(1/(Hq)) sum_{h,u,k} A_q(h,u) Bhat_q(k) S(k,Nh u^-1;q)`.

Using exact symmetry `S(a,b;q)=S(b,a;q)`, define the ratio-residue vector

`Gamma_q(z)=sum_{h,u: Nh u^-1 = z (q)} A_q(h,u)`.

Then

`T_q=(1/(Hq)) sum_{z,k mod q} Gamma_q(z) Bhat_q(k) S(z,k;q)`.

This is the final G981 pretrace normal form.

## T06 — coefficient norms and the real half-material gain

Since `V<=q`, Parseval gives

`||Bhat_q||_2^2 << qV N^o(1)`.

For `Gamma_q`, split target gcd `d_q=(N,q)` at `D=N^(1/8)`.

Bad `d_q>D` moduli:

- count `<<(Q/D+1)N^o(1)` by summing divisors of fixed `N`;
- trivial normalized packet `<<P N^o(1)` per `q`;
- total `<<N^(beta+3/8+o(1))`, at most `N^(23/24+o(1))` at beta `7/12`.

Good `d_q<=D` moduli:

A collision in `Gamma_q` obeys

`q/(N,q) | h1 u2 - h2 u1`.

Truncate actual Poisson material to `|h|<=H(log N)^B`; the tail is arbitrary fixed-log small using the certified `C^12` decay.  On every compact `K subset (9/16,7/12)`,

`H sqrt(P)(log N)^B < N^(3/8-kappa_K) < q/(N,q)`.

Therefore every collision is the literal integer equality

`h1 u2 = h2 u1`.

Elementary reduced-ratio counting proves multiplicative energy

`#{h1u2=h2u1} << H U log(2 min(H,U))`.

Hence

`||Gamma_q||_2^2 << H U N^o(1)`.

This is the genuine G981 gain.  Relative to G980's direct full-hard-prime completion it improves the per-q coefficient ledger by exactly `H^(-1/2)`.

## T07 — neutral full-residue operator

Read Blomer--Pascadi primary source directly:

`literature/blomer_pascadi_2607.24311/main.tex`, SHA-256
`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The general complete-vector Lemma 5.1 gives

`Kloosterman bilinear <= q^(1+o(1)) ||alpha||_2 ||beta||_2`

when both containing intervals are complete length `q`.

Applying it to `(Gamma_q,Bhat_q)` gives

`|T_q| << (1/(Hq)) * q * sqrt(HU) * sqrt(qV) * N^o(1)`.

Since `UV=P=Hq`, this simplifies exactly to

`|T_q| << q^(1+o(1))`.

Positive restoration over `q~Q` is therefore only

`N^(1+o(1))`.

This is the neutral line, not `o(N/log N)`.

## T08 — why the BP headline cannot be substituted

The primary source says the balanced `q^{-1/32}` saving is at additive interval length `sqrt(q)`.

G981's coordinates after exact completion are:

- ratio residue `z mod q`: full additive diameter `q`;
- Fourier frequency `k mod q`: full additive diameter `q`.

Partitioning both into `sqrt(q)`-length additive blocks and restoring positively costs `q^(1/2)` after Cauchy, turning the block operator exponent into

`31/32 + 1/2 = 47/32 > 1`.

G980 independently checked the unequal-length BP Theorems 5.2, 5.5 and 5.7 and found no source-level full-vector saving.  Thus no current BP theorem closes the final operator.

## T09 — genuine operator obstruction

The neutral `q` norm cannot be improved uniformly for arbitrary full vectors.  On clean prime moduli, and similarly primitive sectors of squarefree moduli, multiplicative characters diagonalize the complete Kloosterman matrix.  Primitive nonprincipal Gauss sums have magnitude `sqrt(q)`, producing Kloosterman singular value `q`.

Therefore the successor must exploit the **specific physical vectors**:

- the ratio pushforward of the actual `(h,u)` family;
- the additive Fourier transform of the Vaughan factor;
- or coherent cancellation across the physical `q=rp` family.

A coefficient-uniform full-vector `q^(1-delta)` operator theorem is impossible.

## T10 — relation to A0

G981 does not estimate G917's A0 scalar after Stage A.

Instead, G924's logic is retained exactly: if the new coefficient-specific pretrace operator receives any strict saving strong enough for the final restoration, then the original unsplit physical packet is already small before the singular-series/Stage-A decomposition, and A0 need never be created for that packet.

The present neutral `N^(1+o(1))` bound is insufficient for that bypass.  Hence A0 remains open in the maintained decomposition.

## T11 — finite diagnostics

Created:

- `outputs/G981/CHECKER.py`;
- `outputs/G981/CHECKER.txt`.

The checker verifies only finite/algebraic diagnostics:

- exact one-factor completion on composite modulus 35;
- exact Kloosterman symmetry and ratio grouping;
- multiplicative-energy collision lifting in a finite model;
- Type-I top exponent `5/6`;
- bad target-gcd top exponent `23/24`;
- neutral full-vector scale;
- BP critical additive length `sqrt(q)`;
- naive square-root-block restoration exponent `47/32>1`.

Diagnostic output:

```text
G981_DIAGNOSTICS=PASS
exact_completion_and_ratio_grouping=PASS
multiplicative_energy_lift=PASS
typeI_cutoff_H_top_exponent=5/6
bad_target_gcd_top_exponent=23/24
full_vector_operator_scale=NEUTRAL_q
BP_headline_critical_length=sqrt(q)
naive_sqrtq_block_restore_exponent=47/32>1
```

Finite checks are not used as proof of an infinite statement.

## T12 — provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
641bdec60ad76006617b96956864dab48417cfed6daff00569d563dfb3ac8e3a  tasks/G981.md
acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  outputs/G924/RESULT.md
d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69  outputs/G923/RESULT.md
e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616  outputs/G980/RESULT.md
04ee918ddbda38afd7feb2c9d839015ecc2a904e842aac05827f06abca885889  outputs/G857/RESULT.md
62572c7698d43f8f00a927d3c7c8678613ac815e6e888b05e32e0d714b25667f  outputs/G858/RESULT.md
e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31  outputs/G912/RESULT.md
4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  outputs/G917/RESULT.md
2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da  outputs/G919/RESULT.md
77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400  literature/blomer_pascadi_2607.24311/main.tex
23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e  outputs/G483/sources/irving-src/kloost_paper2.tex
```

## T13 — final mathematical status before closeout

Promoted within G981:

- exact hard-prime Vaughan / one-factor completion normal form;
- safe Type-I power ledger with cutoff `H`;
- target-gcd sparse deletion;
- exact good-gcd multiplicative-energy rigidity;
- genuine `H^{-1/2}` recovery relative to G980 direct completion;
- exact neutral `N^{1+o(1)}` full-vector obstruction;
- source-level rejection of the false `q^{-1/32}` full-vector attachment;
- coefficient-specific sparse-ratio/full-Fourier pretrace theorem as the minimal successor.

Not promoted:

- any post-`4/7` deletion;
- any fixed negative logarithm for the neutral operator;
- any direct estimate of G917 A0;
- U1 closure;
- binary Goldbach.

Goldbach remains OPEN.

## T14 — closeout

Closeout actions are appended after validation/freeze:

- UTF-8 / syntax / whitespace checks;
- secret scan;
- scope check;
- RESULT read-only freeze;
- SHA-256 sidecar;
- durable child completion;
- Goal plan/session completion.
