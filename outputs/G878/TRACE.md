# G878 TRACE

Date: 2026-09-01
Durable child: `goldbach-g878-260901`
Logical session: `s_92fa54891238ae7abc292554`

## Assignment

Objective: formulate and attack the same-prime-character mixed fourth/cross-fourth moment equivalent to frozen G828 variance, retaining both prime factors jointly; compare ordinary large sieve, spectral reciprocity, and multiplicative energy; target a fixed negative logarithm at `P^2=dH`.

Hard protocol maintained throughout: fixed adversarial even `N`; no target averaging; no Lean/lake; no push; write only `outputs/G878`; no physical sign is reused after positivity.

## Dependency chronology

1. Read `tasks/G878.md` and `00_RESEARCH_PROTOCOL.md` first.
2. Read frozen/hash-valid G828. Extracted exact target
   `V_d = phi(d)^(-1) sum_{chi != chi0} |P1(chi)P2(chi)|^2`.
3. Read frozen/hash-valid G844 for the independent warning that a centered Kloosterman basis change has no generic operator-norm gap.
4. Checked dispatch-warning siblings:
   - G824 had become read-only/hash-valid before the G878 dependency gate; it was eligible but no positive theorem from it was needed.
   - G830 had no final matching `RESULT.sha256`; it was not used positively.
5. After the G878 fourth-moment derivation was already obtained, read unfinished G869 only as provisional consistency evidence. No G869 claim is imported positively.

## Main derivation

### A. Mixed-to-self reduction

For `P_i(chi)=sum_p b_i(p)chi(p)`, Cauchy over the same nonprincipal character family gives

`V_d(b1,b2) <= sqrt(M4o(d;b1) M4o(d;b2))`.

Thus one uniform same-weight nonprincipal fourth-moment theorem suffices for all physical mixed cells. No prime variable was frozen or separated inside the character sum.

### B. Exact diagonal lower floor

Because every hard M2 cell has `P<d`, distinct physical primes cannot be congruent modulo `d`. Character orthogonality therefore gives

`S2o = sum_p |b(p)|^2 - |sum_p b(p)|^2/phi(d)`.

Cauchy over the `phi(d)-1` nonprincipal characters gives

`M4o >= phi(d)/(phi(d)-1) * S2o^2`.

For nondegenerate prime-indicator weights, `S2o ~ P/log P`, because the principal correction is smaller by the fixed power `P/d`. Therefore

`M4o >> P^2/log^2 P`.

This proves a real diagonal saturation: in unweighted prime normalization one cannot demand `P^2 L^{-B}` with `B>2+o(1)`.

### C. Shifted-product energy

Expanding all characters and using multiplicative orthogonality yields the exact weighted congruence energy. Since all products are `asymp P^2`, every congruent quadruple has

`p1 p2 - q1 q2 = k d`, `|k|=O(P^2/d)=O(H)`.

Writing the weighted shift sum as `E_k`,

`V_d = sum_k E_k - |T1T2|^2/phi(d)`.

The `k=0` term is only direct/swapped prime pairings by unique factorization and has diagonal size `O(P^2/log^2 P)`.

For positive prime indicators, the principal all-character term is

`|T1T2|^2/phi(d) ~ P^4/(d log^4 P) = P^2 H/log^4 P`.

Hence a centered upper bound `V_d << P^2 L^{-B}` requires the aggregate `0<|k|=O(H)` family to reproduce this principal term with relative error `L^{4-B+O(1)}/H`. Even a logarithmic centered target is therefore a fixed-power relative asymptotic problem in the uncentered shifted-product coordinate.

### D. Ordinary multiplicative large sieve

Group prime products by the integer `n=p1p2`, with coefficient `c_n`. Product support has length `O(P^2)` and unique factorization gives `sum |c_n|^2 << P^2/log^2 P` up to fixed logarithms.

The standard character mean-value bound gives after division by `phi(d)`:

`M_all << (1+P^2/d) P^2/log^2 P ~ H P^2/log^2 P`.

Thus the generic multiplicative large sieve loses exactly the material factor `H`. Centering after that positive estimate cannot recover it.

### E. Primary-source large-value comparison

Checked cached primary text of Matomäki–Teräväinen, *Products of primes in arithmetic progressions*, arXiv:2301.07679v3, and rechecked the current arXiv record on 2026-09-01.

- Lemma 3.6: ordinary character mean value.
- Lemma 3.8: Halász–Montgomery type large-value input with a `q^(1/2+2 eps) R` branch.
- Proposition 5.2 assumes prime length `N >= q^(2/3+kappa)`.

M2 has `P=d^(beta+o(1))`, `4/7<beta<7/12<2/3`, so Proposition 5.2 does not attach. The large-value lemma alone still leaves a fixed-power ambient loss at fourth-moment scale. No theorem from this source is used positively in the G878 proof.

### F. Spectral reciprocity comparison

G828 has already spent the exact level-`d` Kuznetsov transform and reduced the packet to `V_d`. Multiplicative character orthogonality is another exact Plancherel coordinate. A further formal unitary transform cannot itself reduce the norm. Any successful spectral reciprocity input must evaluate the restricted prime shifted-product family with a main term/error or preserve a live cross-level physical sign before positivity.

## Final theorem target

The clean local successor is

`phi(d)^(-1) sum_{chi != chi0} |sum_{p~P} b(p) chi(p)|^4 << P^2 L^{-B}`

for some fixed `B>0`, all hard squarefree `d`, and the actual smooth prime weight class, uniformly at `P^2=dH`.

By the diagonal lower bound, the natural ceiling in prime-indicator normalization is `B<=2+o(1)`. Equivalent two-prime formulation: prove the aggregate shifted-product asymptotic with error `O(P^2 L^{-B})` while retaining both prime factors jointly.

## Status

- Exact mixed/self reduction: proved.
- Exact second moment and fourth-moment lower floor: proved.
- Shifted-product equivalence and zero-shift diagonal: proved.
- Ordinary large-sieve `H` loss: proved.
- Current prime fourth-moment upper bound at any fixed negative log: not proved.
- M2: OPEN.
- Goldbach: OPEN.
