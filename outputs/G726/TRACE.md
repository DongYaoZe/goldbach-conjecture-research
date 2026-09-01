# G726 TRACE

Date: 2026-08-31  
Durable child: `goldbach-g726-260831`  
Logical session: `s_379b079e610b449af85939b2`

## 1. Task acquisition and durable binding

User supplied only `G726`, continuing the established Goldbach child-worker protocol.

Started a new durable Local Shell logical session in Goal mode. The first attempted LWS bind used the inherited old date suffix `goldbach-g726-260830` and was correctly rejected because that dispatch did not exist. I then read the actual task packet and Wave32 manifest rather than guessing. The manifest records Wave32 parent `goldbach-wave32-260831`; binding

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g726-260831 --session-id s_379b079e610b449af85939b2
```

succeeded.

No write outside `outputs/G726` was performed.

## 2. Protocol and task

Read first:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G726.md`
- `tasks/BATCH_23_G714_G745_MANIFEST.md`

Task objective:

> Construct a signed character large-sieve or bilinear covariance over distinct hard-prime moduli and observable slopes for deterministic `J=7` cells. Carry the nonuniform affine singular-series local main explicitly. Seek cancellation across character modes/moduli before squaring; positive independent-modulus large sieve is known to be critical. Target one extra fixed logarithm.

Hard constraints followed:

- fixed adversarial even Goldbach target `N`;
- no target averaging;
- preserve physical Möbius/`kappa`/root-number chronology and one-count structure;
- no reuse of a sign after positivity;
- no Lean/lake;
- no push;
- unfinished sibling material may be planning evidence only, never promoted;
- Goldbach remains OPEN absent a complete independently audited proof.

## 3. Maintained frontier read

Read:

- `CURRENT_FRONTIER.md`
- `synthesis/PARENT_ROUTE_367_wave31_full_breakthrough_frontier.md`
- `synthesis/PARENT_ROUTE_335_hostile_certified_U1_linear_and_literal_diagonal_barriers.md`
- `synthesis/PARENT_ROUTE_342_hostile_certified_U1_affine_arithmetic_centering.md`
- `synthesis/PARENT_ROUTE_359_hostile_certified_U1_stageA_constant_projection.md`

Key maintained facts extracted:

1. `J=7` is exactly logarithmically critical; any fixed extra `L^{-sigma}`, `sigma>0`, in the fully restored original signed linear packet would suffice.
2. Per-modulus nonprincipal Gauss/root-number reassembly is exact:
   `K_n(x)=e_n(-Nx)+1/(n-1)`.
3. The affine prime-pair problem has a nonuniform singular-series arithmetic main which uniform principal centering does not remove.
4. Stage A contains a nonzero constant material projection `sum_c (A_P(c)-1)X_c`.
5. G706 warns that after the same-hard-prime live incidence is imposed, the reciprocal phase collapses to the slow factor `e(-Nk/(q1q2))`.
6. Positive one-sided slope-prime dispersion has an exact diagonal (G707).

This fixes the G726 target: any useful cross-modulus theorem has to act before the known positive direct-sum/diagonal reductions and cannot silently erase the affine arithmetic main.

## 4. Detailed project inputs

Read self-contained frozen results:

- `outputs/G646/RESULT.md`
- `outputs/G673/RESULT.md`
- `outputs/G688/RESULT.md`
- `outputs/G706/RESULT.md`
- `outputs/G707/RESULT.md`

The strongest formulas used in the final result are reproduced/proved there or in G726:

- per-modulus root-number reassembly;
- `J=7` log threshold;
- affine relation `A p1-B p2=c n`;
- low Ramanujan coherence `c_d(cn)=c_d(c)` for `d<n`;
- constant material projection;
- exact reciprocal phase collapse on the live same-modulus incidence.

## 5. Provisional unfinished Wave30 evidence

The maintained frontier explicitly allowed unfinished G687 only as provisional planning evidence. I inspected:

- `outputs/G687/checker.py`
- `outputs/G687/fs2011.txt`

The checker indicated a Fouvry--Shparlinski 2011 reattachment attempt and some favorable local exponent arithmetic. No G687 RESULT exists and no G726 promoted claim depends on it.

The local primary-source text is:

E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011).

Theorem 3.3 was read directly. It was not used positively in G726.

## 6. Current primary-source raid

Because G726 is a niche current theorem-interface question, I performed a fresh web primary-source search.

### 6.1 Conrey--Iwaniec--Soundararajan

Read the arXiv primary text:

J. B. Conrey, H. Iwaniec, K. Soundararajan, *Asymptotic Large Sieve*, arXiv:1105.1176.

Relevant introduction formulas read directly:

- classical primitive-character large sieve `(1.4)/(1.5)`;
- hybrid large sieve `(1.6)`;
- bilinear consequence `(1.7)--(1.9)`.

Use in G726: theorem-interface comparison only. The physical `B_n` coefficient is modulus-dependent and the standard large-sieve interface squares before the desired cross-modulus sign can be exploited.

### 6.2 Blomer--Pascadi 2026

Found and read the arXiv primary text:

V. Blomer, A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026).

Read directly:

- abstract;
- Theorem 1.1;
- discussion of the square-root critical range.

The paper proves a fixed-power improvement for bilinear forms

`sum alpha_m beta_n S(am,n;c)`

and records a `c^{-1/32}` saving in the square-root range.

Initial observation: pairing two hard primes gives `c=n1*n2 ~ P^2`, hence `sqrt(c)~P`. This looked potentially breakthrough-level because any fixed power is much stronger than the missing fixed logarithm.

The rest of G726 therefore focused on whether the **literal physical character/root-number cross kernel** really becomes a Kloosterman kernel modulo `n1 n2`.

## 7. Independent exact derivation: distinct-modulus CRT kernel

Start from the hostile-certified but elementary per-modulus kernel

`K_n(x)=e_n(-Nx)+1/(n-1)`.

Take distinct hard primes `p,q` and residues `x_p,x_q`. Let `u (mod pq)` be their CRT lift.

Then

`K_p(x_p) conjugate(K_q(x_q))`

expands into four terms. The only fully oscillatory term is

`e_p(-N u)e_q(N u)`.

Direct exponent addition gives

`-Nu/p + Nu/q = N(p-q)u/(pq)`,

hence exactly

`e_p(-Nu)e_q(Nu) = e_{pq}(N(p-q)u)`.

Therefore the full mixed kernel is

- one linear additive character modulo `pq`;
- two one-factor linear additive characters;
- one constant.

There is no inverse variable `bar(u)`.

Complete unit summation therefore gives Ramanujan sums, not Kloosterman sums.

This was the decisive algebraic result. The attractive Blomer--Pascadi scale match is not a legal theorem attachment merely from CRT pairing of hard moduli.

## 8. Character-side tensor interpretation

The same result was re-expressed before additive reassembly.

The cross-modulus root-number transform is the tensor product of the two one-modulus multiplicative Fourier transforms:

`sum_{chi != 1 mod p, psi != 1 mod q} epsilon(conj chi) conjugate(epsilon(conj psi)) chi(x_p) conjugate(psi(x_q))`.

CRT can relabel `(chi,psi)` as a character modulo `pq`, but this does not create new orthogonality: it is the same tensor basis under an isomorphism.

Therefore a route

`separate character transforms -> CRT relabel -> positive norm`

cannot be credited with a new fixed logarithm.

This does **not** rule out coefficient-specific signed cancellation across moduli. It rules out obtaining that cancellation from character algebra alone.

## 9. Arithmetic local main audit

The task explicitly required the affine local main to be retained.

For bounded nonzero affine parameter `c0`, the Ramanujan factor is `c_d(c0*n)`. For `d<n` and `(d,n)=1`,

`gcd(d,c0*n)=gcd(d,c0)`.

Since a Ramanujan sum depends only on the gcd with the modulus,

`c_d(c0*n)=c_d(c0)`.

Thus low affine arithmetic modes are coherent across the hard prime `n`.

The hostile-certified finite constant material projection

`A_P(c0)-1`

contains no hard-character variable. Character Fourier analysis can only rewrite the physical signed volume `X_c0`; it cannot algebraically remove this constant coefficient.

Conclusion: even a perfect nonprincipal hard-character theorem still leaves the Stage-A zero mode unless it also proves a signed estimate for `X_c0` or identifies an exact opposite physical component.

## 10. Why the Blomer--Pascadi theorem remains a near-match

Theorem strength is not the issue. Its square-root-range fixed-power saving would overwhelm the required fixed-log gain.

The missing exact step is a legal transformation that creates a common unit variable with both `v` and `bar(v)` in the phase while:

- retaining the deterministic prescribed-`J=7` one-count;
- retaining modulus-dependent physical slope coefficients;
- keeping the fixed Goldbach target;
- separating/restoring the affine arithmetic zero mode;
- paying only polylogarithmic restoration.

No such transformation was derived.

Any future attempt using Poisson/completion/reciprocity should explicitly identify the zero frequency. G726's arithmetic-main calculation shows why deleting that zero mode by hand would be invalid.

## 11. Exact diagnostic

Created `outputs/G726/check_g726.py` and persisted output in `checker.txt`.

Current output:

```text
one-modulus Gauss/root-number cases 326 maxerr 3.000e-15
distinct-modulus CRT kernel cases 3504 maxerr 2.038e-15
complete CRT/Ramanujan cases 40 maxerr 0.000e+00
low-mode coherence cases 4928 maxerr 2.802e-15
critical-scale identity sqrt(P^2)=P: PASS
ALL G726 CHECKS PASS
```

Finite checks are diagnostic only; the promoted CRT and coherence identities are proved algebraically in `RESULT.md`.

## 12. Provenance hashes read during task

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
283C9A316B0B617F55EA60C8978E6A54B85DAD9D0BF40A45012302B49BFCEA1A  tasks/G726.md
71EBCFEBED4A2437010CFA94F821495FE9D895D76F27E4F35839EB8F674F7379  tasks/BATCH_23_G714_G745_MANIFEST.md
950708F5A50BAD6DCBAFF5C6E3D47C84E3F05C16AB5FD51092A68101ECC61E96  CURRENT_FRONTIER.md
479AEEEFD0D4617CFA02CD473ADE18264F1D3DCFED48AC42046AE72EFCFCE0BA  synthesis/PARENT_ROUTE_367_wave31_full_breakthrough_frontier.md
23FBB678664406A11E56480769496C16910031E36268B59924E23C53CFF0AE25  synthesis/PARENT_ROUTE_335_hostile_certified_U1_linear_and_literal_diagonal_barriers.md
A7C16BCE35D6D4105D7A165FC2A2B7A4A879748606B9CCCE4D67625A2A6EA30D  synthesis/PARENT_ROUTE_342_hostile_certified_U1_affine_arithmetic_centering.md
893601C5C3D8F9DCD51E9AEA9FF29AB45609D50D194F70C1F901329740F4E625  synthesis/PARENT_ROUTE_359_hostile_certified_U1_stageA_constant_projection.md
993A90F3961877EC06DF354CF6101CD951FFA5D8E6D4B3D13CFF2F48CE1ECFC0  outputs/G646/RESULT.md
D6D3512DB4B8EEE38A91C421B6BA19D92FBE327687A1EDAF0E4A7BFEFAAC376E  outputs/G673/RESULT.md
5B9CF7AAA42903E550531C00D2E99EF80BA033515E0F629F509CDC56A33287F0  outputs/G688/RESULT.md
B0BFA0D3D3ACD0F5D95F2DB67884E7FFFC25268BCCFC69C1589A6D49AF879611  outputs/G706/RESULT.md
5B4610DD40D2212C42ACDEEF7484939498996F1AD74E983F6867C5CA8769B045  outputs/G707/RESULT.md
1401A1F4BE3F61704354CA82A9F17B0C57C3E2C7FEB96035C1A1DF0D6E6E4A89  outputs/G687/checker.py
EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6  outputs/G687/fs2011.txt
```

## 13. Result status

Final mathematical status:

- new exact distinct-hard-prime CRT tensor lemma: PROVED;
- literal cross kernel is additive/Ramanujan rather than Kloosterman: PROVED;
- low affine arithmetic main is coherent in hard prime: PROVED / hostile-certified constant projector retained;
- 2026 Blomer--Pascadi critical theorem: strong near-match, NOT legally attached;
- new fixed-log signed hard-prime/slope covariance: NOT PROVED;
- prescribed `J=7` deletion: OPEN;
- U1 equality: OPEN;
- Goldbach: OPEN.

Completion actions (hash, read-only freeze, scope validation, secret scan, durable complete) are recorded after finalization below / in the durable task registry.

## 14. Completion gate

- diagnostics: PASS (`checker.txt`)
- secret scan of `outputs/G726/**`: PASS, zero findings
- scope validation: only `outputs/G726/` is the G726 project write subtree; `git status --short -- outputs/G726` reports the subtree as untracked and no source/shared path is part of this child output
- `RESULT.md` SHA-256: `d6e580979688c8519b58c885d506831ddef7360000a442f7ed4ee6c46c1e1e83`
- `RESULT.md` read-only freeze: TRUE
- `RESULT.sha256`: written
- completion ref: `sha256:d6e580979688c8519b58c885d506831ddef7360000a442f7ed4ee6c46c1e1e83`
