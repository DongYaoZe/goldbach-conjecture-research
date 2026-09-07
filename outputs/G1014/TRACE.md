# G1014 TRACE

Date: 2026-09-01
Durable child: `goldbach-g1014-260901`
Logical session: `s_902be9ea1c284e9037deb1ec`

## Scope and discipline

Fixed one sufficiently large adversarial even target `N` throughout. No target averaging. No Lean/lake. No push. Only `outputs/G1014` is written.

Task: attack the quantitatively repaired I30 top cell after Route423, with (i) no unearned physical `Q^-1`, (ii) G950/G1013 packet-level `h`-weight coherence available, and (iii) fixed-`d` support known to be only critical. Seek one theorem simultaneously calibrating the q channel and supplying transverse power; otherwise give the sharp obstruction and minimal successor theorem.

## Inputs read

1. `tasks/G1014.md` and `00_RESEARCH_PROTOCOL.md`.
2. `synthesis/PARENT_ROUTE_423_I30_wave36_quantitative_repair.md`.
3. `outputs/G1007/RESULT.md`: q coherence removes a blind `Q` tax relative to the q-Hilbert diagonal mass but does not imply physical `P^6/Q`.
4. `outputs/G1008/RESULT.md`: exact q/r Parseval and DFI-defect accounting show both frames are positive-energy neutral after the coordinates they introduce are included. The missing q calibration is a physical one-count / DFI-defect restriction theorem.
5. `outputs/G1009/RESULT.md`: only a discriminant residue class is canonical cellwise; common integer lifts are special and fixed-D blocks have only critical conductor support.
6. `outputs/G1010/RESULT.md`: discriminant-inert labels collapse exactly and cannot increase `D_eff`.
7. `outputs/G1011/RESULT.md`: coprime cross-conductor Gram collapses to a product-modulus quadratic trace at `L~P^4`, `H~P=L^(1/4)` and is self-dual/critical.
8. `outputs/G1012/RESULT.md`: exact cross-conductor relative-trace architecture exists, but complete-discriminant Bessel at product modulus needs effective support `P^(3+rho)`, unavailable physically.
9. `outputs/G1013/RESULT.md`: G950 h-weight coherence passes at packet level; cusp arithmetic selectors must remain inside the arithmetic discriminant kernel until coherent recombination.
10. `outputs/G951/RESULT.md`: Liu quadratic large sieve yields a genuine moving-conductor theorem on fixed-integer-D blocks with top threshold `D_cond,eff >= P^(1+2 eta)` for `C^-eta`, but fixed-d gives only `P^(1+o(1))` support.
11. `outputs/G953/RESULT.md`: weighted fixed-C theorem gives exact factor `C/(H D_eff)` and the same top threshold; arbitrary state-dependent h-vectors saturate Cauchy.

## Primary/current source audit

### Zihao Liu, Explicit quadratic large sieve inequality

Current arXiv record checked on 2026-09-01: arXiv:2505.09637, v2 dated 2026-01-27, journal reference Acta Arith. 223(3):227-252 (2026), no withdrawal marker. The theorem used positively by G951 is a quadratic-character large sieve over primitive quadratic conductors. It acts after one has a coefficient sequence `a_n` (or after G951's exact square-kernel grouping of `h^2-D`). It does not contain the I30 DFI modulus `q`, the physical one-count defect `F=a-b-d`, or a restriction to the physical hypersurface `F=0` before positivity.

### Valentin Blomer and Alexandru Pascadi, Bilinear forms with Kloosterman sums via quadratic characters

Current arXiv record checked on 2026-09-01: arXiv:2607.24311, submitted 2026-07-27, no withdrawal marker found. Theorem 1.1 is a fixed-modulus bilinear theorem for `S(am,n;c)` with arbitrary coefficient sequences and gives a `c^-1/32` saving in the square-root-length critical range. Theorem 1.6 is an exceptional-spectrum large-sieve application at one level `q`. These are strong but their input category is a Kloosterman matrix / fixed automorphic level. They do not sum the physical DFI `q~Q` family while simultaneously retaining the I30 defect restriction and repaired quadratic-discriminant packet. Therefore they cannot be substituted merely by exponent analogy.

## Exact normalization rebuilt

Frozen hostile top physical energy:

`E_phys <= P^(6+o(1))`.

Sufficient target:

`E_target <= P^(11/2-2 delta+o(1))`.

Hence needed total relative saving:

`P^(-1/2-2 delta+o(1))`.

Top DFI scale: `Q=P^(1/2+o(1))`.
Top repaired discriminant conductor: `C=P^(2+o(1))`.
Physical h length: `H=P^(1+o(1))`.

Route423 correction: G837 q-coherence does NOT certify `E_phys -> E_phys/Q`; it only gives constant operator cost relative to its own q-Hilbert diagonal mass. So the entire physical factor `Q^-1=P^-1/2` is still unearned unless a new calibration/restriction theorem compares that diagonal mass to the physical one-count baseline.

If a transverse theorem is applied after a separately positive q calibration, fixed-C/G951 style estimates need actual weighted support beyond the critical ratio `C/H=P`; specifically `D_eff >= P^(1+2 eta)` to gain `C^-eta=P^-2eta`. Fixed-d supplies only `P^(1+o(1))` and is exactly critical.

## New black-box incompatibility/no-go

Consider any proof architecture which uses only the following two black-box facts:

(A) a q-Hilbert theorem of G837 type, controlling the coherent q transform relative to its diagonal input mass with operator norm `P^o(1)`;

(B) a transverse quadratic-character theorem of G951/G953 type, controlling moving C or moving Delta only after a positive square and requiring effective support above the critical `C/H` scale for a fixed power.

Then these two black boxes alone cannot imply either the missing physical `Q^-1` or a fixed transverse power on the actual repaired fixed-d packet.

Reason 1 (q side): for `R_q(d;psi)=q^-1 sum_r^* conj(psi(r)) e_q(-rd)`, exact Parseval gives `sum_{d mod q}|R_q|^2=phi(q)/q`; summing `q~Q` gives total positive frame mass `asymp 1`. Thus the generic q frame is norm-neutral, not `Q^-1`.

Reason 2 (defect side): the DFI pointwise weight has square size `P^-1`, but opening the exact one-count `F=0` creates `P` defect layers, so `sum_F |Delta_q(F)|^2=O(1)`. Generic positive defect control is also norm-neutral.

Reason 3 (transverse side): after G886/G1010 fiber collapse, fixed-d gives at most `D_eff=P^(1+o(1))=C/H` and hence `C/(H D_eff)=P^o(1)`, no fixed power.

The obstructions coexist. Abstractly one may tensor a q-frame near-extremizer with a transverse critical-support vector (or with a single discriminant fiber). The product then saturates the separate positive norm bounds simultaneously up to subpower factors. Therefore multiplying the two black-box estimates cannot create a polynomial gain which neither black box contains. This is an operator-interface no-go, not a statement that the actual arithmetic I30 vector is an extremizer.

Classification: exact Hilbert/Parseval consequence from frozen proved inputs; it rules out black-box composition, not a future structure-sensitive theorem.

## Wildcard theorem search result

No audited current theorem was found whose printed hypotheses simultaneously contain all of:

1. the complete physical `q~Q=P^(1/2)` DFI family;
2. the exact physical one-count / defect relation `F=s_+c_+-s_-c_--d=0` without replacing it by a full positive defect square function;
3. the repaired common-q/common-k two-spectrum packet and coherent cusp recombination;
4. moving quadratic discriminant/conductor transversality at `C~P^2`, `H~P` (or cross-conductor `L~P^4`, `H=L^1/4`);
5. a fixed power saving relative to the physical `P^6` baseline.

Liu supplies item 4 in a restricted fixed-integer-D moving-conductor category but not 1-2. Blomer-Pascadi supplies a strong critical Kloosterman bilinear gain but on the wrong fixed-modulus Kloosterman input category and does not supply 1-2-4 jointly. DFI supplies an exact delta decomposition but its printed pointwise bounds are neutral after the defect dimension is positively opened. The available results therefore cannot be legally spliced into the desired physical gain.

## Minimal successor theorem isolated

The minimal useful new input is not two independent estimates. It is one **physical restriction-relative-trace inequality** before the first positivity that forgets the one-count. One sufficient theorem shape is:

Let `z` denote the full repaired top-cell state excluding the physical defect variable, with exact physical relation `d=d(z)` and actual packet-level h-profile `b_z` lying in the certified `P^epsilon`-rank smooth class. Let `A_{q,z}` denote the exact repaired scalar/q/cusp coefficient before final positivity and let `T_{q,z}(h)` denote the clean quadratic-discriminant kernel after coherent cusp recombination. Then for some fixed `rho>2 delta` prove

`sum_{physical z,k} | sum_{q~Q} A_{q,z} sum_h b_z(h) T_{q,z}(h) |^2`

`<= P^(-1/2-rho+o(1)) * E_phys`,

uniformly for the one fixed adversarial target N.

Equivalently, if normalized to separate the desired factors, prove directly

`<= Q^-1 P^-rho E_phys`

with `rho>2 delta`.

Crucial hypotheses/meaning:

- the sum is restricted to the physical hypersurface before the norm; no ambient positive sum over all defect F is introduced and then discarded;
- q, defect, conductor/discriminant, common k and both spectra remain in one amplitude until the final square;
- no Mobius/kappa/root-number sign erased upstream is reused;
- the theorem may exploit the actual low-rank h-family from G950/G1013, but cusp arithmetic selectors remain inside the discriminant kernel;
- fixed-d cardinality is not counted as if it already gave a power; any transverse gain must be a genuine correlation effect of the joint operator.

A weaker factorized successor is possible only if its q-calibration component itself proves

`H_Q <= Q^-1 P^(6+o(1))`

for the actual physical structured I30 image (not arbitrary q-Hilbert vectors), and its transverse component proves an additional `P^-rho`, `rho>2 delta`, on the resulting weighted image. But this is essentially the same joint restriction statement split into two proven structure-sensitive maps.

## Verdict prepared for RESULT

No existing source-legal wildcard theorem closes the repaired I30 top cell. The sharp new progress is an exact black-box composition no-go: q-frame coherence, DFI pointwise decay, and fixed-d transverse large sieve are all individually positive-norm critical/neutral and can be simultaneously saturated at the abstract operator level. Hence the next theorem must restrict the actual physical image jointly before defect positivity; it must earn both baseline calibration and transverse power from the same arithmetic covariance.

I30 remains OPEN. Goldbach remains OPEN.
