# G821 STRICT-BLIND PROVISIONAL — joint h x p1 x p2 reciprocal theorem after G794

Date: 2026-09-01 (+08:00)
Blind fence: produced before reading outputs/G795 or any G795 derivative.

## Provisional verdict

**NEW PROVED H-PAYING JOINT RECIPROCAL THEOREM.**  After the G790/G794 coherent primitive-character contraction, do not freeze h.  For every nontrivial divisor shell d>1, the complete physical smooth h-sum with the exact lift mask (h,s)=1 can be Poisson/Fourier transformed first.  The result is a short reciprocal-residue window.  A deterministic divisor-factorization count bounds that window by Q^{1+o(1)} after the physical H^{-1} normalization, uniformly in d.  Since the naive positive restoration is P1 P2 = QH, this pays the **entire missing H=Q^{2 beta-1} power** exposed by G794.

It does **not** by itself produce the additional fixed negative logarithm required to cross the final critical Q^2 boundary.  The transformed wall is a short inverse-product incidence / factorization problem.  Thus this is a repair of the G790 whole-packet restoration defect, not an M2 deletion.

Goldbach remains OPEN.

## 1. Starting packet

Use the frozen G742/G754 coherent pre-h-Poisson packet and the G790 contraction as independently hostile-audited in G794.  On one legal tensor/localizer cell, q=rs with (r,s)=1, s polylogarithmic, r squarefree near Q/s, and the exact lift coefficient is chi*(s)/phi(s).  The physical material-frequency mask is retained literally:

    (h,s)=1.

After primitive-character contraction, for each divisor d|r the reciprocal phase is

    e_d(C_d h overline{p1 p2}),

where

    C_d == overline(r/d) N overline(s) (mod d)

on the inherited unit support.  The shell coefficient is mu(r)/phi(r/d).  The physical block still has the original H^{-1} prefactor.  The balanced M2 scales are

    P1 P2 = Q H,
    H = Q^(2 beta - 1),   4/7 < beta < 7/12.

The legal Route125 tensor expansion gives a smooth one-variable h weight with polylogarithmic derivative budget; the prime coefficients remain one-variable smooth prime localizers.

## 2. Exact mask-aware h transform

Let W be one normalized smooth h-localizer.  For d>1, (C,d)=1, (d,s)=1, and units p1,p2 mod d, put A == C overline(p1 p2) (mod d).  Define

    J_d(A;s) := H^{-1} sum_h W(h/H) 1_(h,s)=1 e_d(A h).

Möbius-expand the lift mask:

    1_(h,s)=1 = sum_{ell|s, ell|h} mu(ell).

Writing h=ell m and applying Poisson to m gives the exact identity

    J_d(A;s)
      = sum_{ell|s} mu(ell)/ell
        sum_{k in Z} W_hat( (H/ell)(k - ell A/d) ).

Hence for every fixed J>=2,

    |J_d(A;s)|
      <<_J sum_{ell|s} 1/ell
             (1 + H |ell A|_d/(ell d))^(-J),

where |x|_d is the least absolute residue mod d.  Because (ell C,d)=1, the residue is nonzero for d>1.

This transform is exact before positivity.  The old lift Möbius sign does not reappear; mu(ell) is the ordinary inclusion-exclusion/Ramanujan sign created by the exact coprimality mask.

## 3. Short reciprocal-window counting lemma

Fix ell|s and define

    rho(p1,p2) = least absolute residue of ell C overline(p1 p2) mod d.

For 1 <= R <= d/2 let M_ell(R) count ordered prime pairs p_i in their legal dyadic boxes with |rho(p1,p2)| <= R.  Then

    M_ell(R)
      << (1 + R P1 P2/d) Q^o(1).

Proof.  Each counted pair gives a nonzero integer rho with |rho|<=R and

    rho p1 p2 == ell C (mod d).

Thus m=rho p1 p2 lies in one fixed arithmetic progression mod d and satisfies |m| << R P1 P2.  There are O(1 + R P1 P2/d) possible integers m.  For each m, the number of representations m=rho p1 p2 with the stated size/prime restrictions is at most the ternary divisor function tau_3(|m|), hence Q^o(1) uniformly on the present ranges.  This proves the lemma.  No prime-distribution theorem and no target averaging is used.

## 4. Joint h x p1 x p2 theorem

Let b_i be the inherited normalized smooth prime coefficients, with their fixed polylogarithmic sup-norm budget.  For d>1 set

    T_d := H^{-1}
           sum_{h,(h,s)=1} W(h/H)
           sum_{p1,p2} b1(p1)b2(p2)
           e_d(C h overline(p1 p2)).

Then uniformly for every legal d|r, d>1,

    T_d << Q^(1+o(1)) L^O(1).

Proof.  Insert the bound from Section 2 and sum first over p1,p2.  For a fixed ell, dyadically group pairs by

    1 + H |rho|/(ell d) ~ 2^j.

The counting lemma with R << 2^j ell d/H gives

    #shell_j << (1 + 2^j ell P1 P2/H) Q^o(1)
              = (1 + 2^j ell Q) Q^o(1),

because P1 P2=QH.  The Poisson kernel contributes at most ell^{-1} 2^{-Jj}.  Therefore, for J>2,

    sum_j ell^{-1} 2^{-Jj} #shell_j
      << Q^(1+o(1)) + O(1/ell).

Summing ell|s costs only s^o(1), hence the stated bound.

Relative to the naive normalized positive bound

    H^{-1} * H * P1 P2 = P1 P2 = QH,

this is the fixed-power saving

    H^{-1} = Q^{-(2 beta-1)}.

So the exact joint h transform pays the entire H-power deficit diagnosed by G794.

## 5. The d=1 shell

The d=1 phase is trivial and is excluded from the preceding theorem.  Its normalized h,p1,p2 size is O(P1 P2)=O(QH), but its coherent-shell coefficient is 1/phi(r).  After summing r~Q/s with lift weight 1/phi(s), its total is

    << Q H L^O(1),

which is power-smaller than the critical Q^2 scale because H<Q.  Thus d=1 does not obstruct the repair.

## 6. Full near-primitive restoration

For d>1 the coherent divisor coefficient mass obeys

    sum_{d|r} 1/phi(r/d) = r/phi(r) = Q^o(1).

Hence one fixed (r,s) packet after H^{-1} is Q^{1+o(1)} L^O(1).  Restoring r~Q/s and the exact lift factor 1/phi(s) gives

    sum_{s<=L^B} 1/phi(s) * (Q/s) * Q^(1+o(1))
      << Q^(2+o(1)) L^O(1),

because sum_s 1/(s phi(s)) converges/bounds uniformly up to the polylog cutoff.

Therefore the G794 missing-H defect is repaired at fixed-power scale.  The output is back at the hostile-certified critical Q^2 boundary, not beyond it.

## 7. What remains open

The Poisson transform localizes the difficult part to

    |rho| << d/H * L^O(1),
    rho p1 p2 == ell C (mod d).

The deterministic factorization bound gives exactly the right Q-scale but only Q^o(1) (and inherited logarithmic budgets), not a negative logarithm.  A successor theorem must extract a fixed logarithm or additional power from this short inverse-product incidence while retaining at least one of the still-live arithmetic signs (conductor mu(r), lift-mask mu(ell), Route125/kappa sign, or cross-shell coherence) before positivity spends it.

No theorem beyond elementary Poisson/Fourier inversion and standard divisor bounds is used positively here, so there is no external-primary-source status issue in the strict-blind provisional.

## 8. Provisional claim ledger

- strict blind from G795 and derivatives before freeze: PASS
- exact coherent phase e_d(C h overline(p1p2)): PASS from permitted frozen ancestry / rederived attachment
- exact lift mask (h,s)=1 retained: PASS
- mask-aware smooth h Poisson identity: PROVED
- short reciprocal-window counting lemma: PROVED
- uniform d>1 joint theorem T_d << Q^(1+o(1)): PROVED
- full missing H power paid: PROVED at fixed-power scale
- d=1 shell harmless globally: PROVED
- complete d-shell coefficient restoration: PASS using exact r/phi(r) identity
- extra fixed negative logarithm beyond Q^2: OPEN
- M2 deletion: NOT PROVED
- binary Goldbach: OPEN
