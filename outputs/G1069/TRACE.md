# G1069 TRACE

Date: 2026-09-02
Task: hostile audit of the I30 q-baseline calibration repair
Durable child: `goldbach-g1069-260901`
Logical session: `s_4907d05ad4fcdeae681e7d7c`

## Scope and protocol

- Read `tasks/G1069.md`, SHA-256 `099a0daadc00ef2e6e24ac2a3f8a8d979e1748c2014d0320423870afa76fc576`.
- Read `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- The task is not marked STRICT BLIND, so the explicitly requested finalized siblings were read with provenance. No unfinished sibling is used positively.
- Fixed one adversarial sufficiently large even target `N`; no target averaging.
- No Lean/lake. No push. Writes restricted to `outputs/G1069`.

## Durable setup

Started durable logical session `s_4907d05ad4fcdeae681e7d7c` in Goal mode.
Goal plan id: `4540348e7fe8456d8213e99cc6a9243d`.
Bound to LWS child:

`goldbach-g1069-260901 session=s_4907d05ad4fcdeae681e7d7c`

The first attempted bind used a wrong date suffix `260902` and was rejected as an unknown child dispatch. The Wave38 status packet was then inspected, which identified the correct durable child id `goldbach-g1069-260901`; binding succeeded.

## Requested audit inputs

All of the following RESULT files were checked read-only and hash-valid before positive use:

- G837 `ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1`
- G949 `52260c100685ea22b766cb418e9358292fe2281f64f958f83fd7b45e96d92040`
- G1007 `0828c3b9b9dad5574d57668527c16849e94507e9b2aedc7266e203f2953524d9`
- G1008 `f271ae18cd0928ec260b183caea1485100677542ba6c7ea9cb8ff39501a66875`

Raw-normalization ancestry checked read-only/hash-valid:

- G649 `01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493`
- G717 `7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063`
- G743 `95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a`
- G748 `86d98e99cc8f8620eb24fc1501af0fcd9c21a8b9b408f8788747c6621ea2d35c`
- G749 `1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c`
- G792 `de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1`

## Primary source

Read the local primary TeX:

`outputs/G616/sources/assing_blomer_li_2005.13915.tex`

SHA-256 `d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`.

Directly re-read Lemma `lem4`: delta-symbol coefficient `1/c`, primitive residue sum, `c << T^(1/2)`, and `Delta_c^(j)(n) <<_j T^(-1/2)|n|^(-j)` on the relevant range.

Current-status check on 2026-09-02:

- arXiv `2005.13915`, *Uniform Titchmarsh divisor problems*, Edgar Assing, Valentin Blomer, Junxian Li, remains available;
- Elsevier lists the published article in *Advances in Mathematics* 393 (2021), Article 108076, DOI `10.1016/j.aim.2021.108076`;
- targeted correction/erratum/withdrawal search found no item affecting the DFI lemma used here.

No other external theorem is positively needed for the new G1069 claims.

## Independent mathematical audit

### 1. Exact q-frame

For

`R_q(d;psi)=q^(-1) sum_{r mod q}^* overline{psi(r)} e_q(-rd)`,

finite additive Parseval gives exactly

`sum_{d mod q} |R_q(d;psi)|^2 = phi(q)/q`.

Hence one-channel d-mean-square is `phi(q)/q^2 = q^(-1+o(1))`, but summing the whole dyadic q family gives

`sum_{Q<=q<2Q} phi(q)/q^2 = log(2)/zeta(2)+o(1)`.

Conclusion: the complete dyadic q frame has constant positive energy, not `Q^-1` total energy.

### 2. Exact and uniform calibration masses

Defined the exact q-dependent channel mass

`m_q=sum_a |lambda_{q,a}|^2`,

payload mass

`D_q=sum_{a,d,k} ||X_{q,a}(d,k)||^2`,

and canonical diagonal mass

`H_Q=sum_{q~Q} m_q D_q`.

With `M_Q=sup m_q` and `Dcal_Q=sum_q D_q`, exactly

`H_Q <= M_Q Dcal_Q`.

G837/G1007 yield the q-coherent transfer

`E_Q << P^o H_Q`,

while blind positive q separation permits `E_Q << Q^(1+o) H_Q`.

Therefore q coherence prevents a blind Q loss; it does not automatically make the independent physical `P^6` output bound into `P^6/Q`.

### 3. Sharp obstruction to reverse calibration

Two exact Hilbert countermodels were retained:

- one active principal q with nonzero d divisible by q has `|R_q(d;1)|` of constant size, ruling out a uniform `E_Q << H_Q/Q` from q/r arithmetic;
- coherent q outputs can cancel while the direct-sum diagonal mass remains positive, so a physical coherent-output bound cannot upper-bound `H_Q` without new structure.

Thus a new calibration theorem is logically necessary.

### 4. Canonical theorem target

The weakest clean q-Hilbert theorem licensing a genuine physical q-channel saving is

`H_Q << P^(6+o(1))/Q`.

The coarser sufficient uniform statement is

`M_Q Dcal_Q << P^(6+o(1))/Q`.

On the top locally coprime packet envelope `M_Q <= Q^(2+o(1))`, this is implied by

`Dcal_Q << P^6 Q^(-3+o(1))`.

The weaker no-tax calibration is only

`Dcal_Q << P^6 Q^(-2+o(1))`.

For `Q=P^(1/2+o(1))`, these become `P^(9/2+o(1))` and `P^(5+o(1))`, respectively.

### 5. Raw/target exponents

Frozen physical raw energy: `P^(6+o(1))`.
Sufficient I30 target: `P^(11/2-2delta+o(1))`.
Raw deficit: `P^(1/2+2delta)`.
A genuinely calibrated top q saving `Q^-1=P^-1/2` reaches `P^(11/2+o(1))`, leaving a separate required `P^(-2delta)` common-k/orbital saving, equivalently `C^-delta` at `C=P^(2+o(1))`.

### 6. Double-count firewall

G743/G748 use the still-coherent common-r/physical-d density together with the q-valuation-cell density to neutralize the repaired character/cusp packet and re-certify the physical `P^6` scale. G749 correctly requires common q to remain coherent. G837 supplies exactly the no-extra-Q weighted-q architecture needed for that normalization.

Therefore that same q/d/q-cell resource cannot subsequently be credited again as a fresh `P^6 -> P^6/Q` saving unless the new calibration theorem above is proved.

Separately, the DFI pointwise square `|Delta_q(F)|^2 << P^-1` is spent when the exact `F=0` one-count is opened into `P^(1+o(1))` positive defect layers. Re-inserting the `F=0` density after that positivity would also double count.

### 7. Sign chronology

The inherited physical positive second moment has already erased Möbius/kappa/root-number signs; none is reused. The DFI common residue phase is still live before the product-character transform, is used exactly once to form `R_q`, and is spent after the q-Hilbert positive estimate. G792 common-base k remains one-count/norm-one and is neither a loss nor a saving.

## Diagnostic checker

Created `outputs/G1069/CHECKER.py`, SHA-256 `4223ec6455c9516574af6cf909071bc984dfea1fc88002bc212503766ea49a77` at creation.

It checks finite principal-character Parseval examples, dyadic convergence toward `log(2)/zeta(2)`, one-active-q sharpness, a reverse-calibration cancellation countermodel, top exponent identities, and DFI defect accounting.

Observed final diagnostic lines:

- `PASS complete-period Parseval: sum_d |R_q(d;1)|^2 = phi(q)/q`
- `PASS dyadic q-frame total positive energy is constant-scale`
- `PASS one-active principal-q sharpness: |R_q(q;1)|^2 is constant, not O(1/q)`
- `PASS coherent output norm does not upper-bound direct-sum diagonal mass`
- `G1069 CHECKER PASS`

Diagnostics are subordinate to the exact proofs in `RESULT.md`.

## Final verdict

PASS / CANONICALIZATION.

G1007 and G1008 are compatible once exact `H_Q` and coarse `M_Q Dcal_Q` are distinguished. G837 is a constant-scale q-Bessel/no-tax theorem. A genuine physical `Q^-1` requires a new structured baseline/defect-restriction theorem. No existing normalization factor may be credited twice.

I30 remains OPEN. Binary Goldbach remains OPEN.
