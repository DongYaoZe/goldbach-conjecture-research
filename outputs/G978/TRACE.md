# G978 TRACE — coherent unrestricted Ω(r)=7 beta=4/7 endpoint

Date: 2026-09-01  
Durable session: `s_67c1d956a9671c1e275d0195`

## 1. Task and protocol

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G978.md`, SHA-256 `ed23633179871fb9a4570a5f13df0ecd57e53a6bb35584cc2e56f627c1f98344`.

Task: attack the exact unrestricted squarefree `Omega(r)=7` six-dimensional residual-prime scale family at `beta=4/7`, without positive cellwise restoration, and look for a coherent square-function/Mellin/Irving endpoint theorem.  Fixed adversarial even `N`; no target averaging; exact sign/one-count chronology; if closure fails, return the sharp obstruction and successor theorem.

The task is not STRICT BLIND.

A new durable Goal plan was started with six steps: dependency gate; reconstruct exact packet; coherent endpoint attack; literature audit; write RESULT/TRACE; validate/freeze/hash/complete.

## 2. Dependency gate

Frozen/hash-valid results checked before positive use included:

- G482 `282cf9c1ddd9a51c9baae911e9cb4a4c4ba21cc9c8f938a0956425f8d267cc34`;
- G583 `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- G603 `be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044`;
- G635 `ce31e12307500c74de6a9a9efec3d9e9ff699711b186b336a9abebeb2673a621`;
- G721 `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- G775 `4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`;
- G815 `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`;
- G816 `2d82c0ac2a75b93abf491e56df239f7e915c9fa065d7eaf02e0c32c2f91cfb06`;
- G817 `ef6da458cb8833a00fd5019f82699d3804a4ad25bbf486cd67b390dda513883a`;
- G859 `5b3aa09fd20b030e7bbe4c858fd45ceb2e562c91e8210393210e7bf5f847e5f6`;
- G860 `48af6d383691d85477691d881a611e46bf0042875b7d05f9fb4b23851e5e32e0`;
- G911 `e18ff922a54b989a5945c0d7b7a23128230bdb34071ba94603449026ad12f507`;
- G912 `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`;
- G923 `d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`.

No unfinished sibling was used positively.

G911 was the immediate thematic ancestor.  Its endpoint verdict was that scale coherence alone does not bypass the current Vaughan--Irving Type-I interface; it proved constant residual sign, the Irving Type-I outer triangle, and a terminal physical divisor gap, and proposed a pre-triangle residual-averaged successor theorem.

## 3. Exact packet reconstructed

Frozen G815 gives the literal one-copy pre-triangle terminal packet before giant-prime Vaughan:

`H^{-1} sum_h c_h sum_n eta_n sum_r mu(r) sum_{p prime} Gamma_{n,h}(r,p)`

multiplied by

`e_n(-Nh overline{rp}) e(Nh/(rpn))`.

At `beta=4/7`:

- `P=N^(4/7)` hard prime/von-Mangoldt modulus;
- `H=N^(1/14)` material scale;
- `R=N^(1/7)` residual scale;
- `G=N^(5/14)` giant-prime scale;
- `RG=N^(1/2)`.

G815 arithmetic inventory was reread.  Outside the reciprocal phase, every discrete hard-`n` selector is independent of running `n`, except the target-forced `n|N` layer (at most one hard prime).  Root numbers have already been reassembled into the centered reciprocal kernel.  `mu(r)=-1` on the unrestricted squarefree `Omega(r)=7` family.  G583 supplies `C^12` normalized smoothness and

`H^{-1} sum_h |c_h|(1+|h|/H)^3 << 1`.

## 4. First attack: revisit the G911 terminal divisor-gap conclusion

G911 proves that the terminal physical product `rp` has no divisor with exponent strictly between `1/7` and `5/14`.  Initially this was interpreted as preventing ordinary Type II.

Recomputed the direct physical Type-II powers without any Vaughan opening:

- Irving modulus `Q=P=N^(4/7)`;
- `L_1=R=N^(1/7)`;
- `M_1=G=N^(5/14)`.

For Irving fixed-numerator Type II,

`Q L M^(1/2)` has exponent `25/28`;

`Q^(1/2) L^(5/4) M^(3/2)` has exponent exactly `1`.

This is the decisive repair: the divisor gap forbids a **strict interior fixed-power** Type-II factor, but direct `(r,p)` is a legal **boundary Type-II** configuration.  The G911 divisor lemma itself remains valid.

This observation also explains why a logarithmic endpoint replay is meaningful even though there is no interior divisor.

## 5. Coefficient-interface audit

Potential blocker: the physical coefficient is a genuinely joint `(r,p)` one-count array, not a product `alpha_r beta_p`.

Reread frozen G482-A.  It proves from Irving's primary proof that Lemma 3.2 extends verbatim to any bounded joint pair array `gamma_{l,m}` independent of the theorem modulus.  Irving triangles over `l`, Cauchy-squares the modulus average, and the coefficient then occurs only as `gamma_{l,m1} conjugate(gamma_{l,m2})`; factorization is never used.

Thus no illegal factorization is needed.  G815 supplies the missing hard-modulus independence.

The endpoint proof also reread Irving's removal of numerator coprimality rather than charging its `(aQ)^epsilon`.  On the critical second branch the gcd descents `(r,a)=u`, `(p,a/u)=v` carry weights `u^(-5/4)v^(-3/2)`, so the total critical restoration is bounded by `zeta(5/4)zeta(3/2)=O(1)`.  The first branch has a fixed `3/28` power margin and safely absorbs its weaker divisor `N^o(1)` loss.

## 6. Primary Irving proof reread

Primary cached TeX:

`outputs/G483/sources/irving-src/kloost_paper2.tex`

SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Relevant proof facts reread directly:

1. Type-II setup permits bounded coefficient sequences and averages over the modulus.
2. Fixed-numerator Lemma 3.2 first triangles over the `l` variable.
3. For each fixed `l`, Cauchy in the modulus produces a double `m_1,m_2` sum.
4. Additive reciprocity converts the modulus sum into a short reciprocal sum modulo `c=l m_1m_2`.
5. The dense theorem's two power terms arise from diagonal and off-diagonal/Weil branches.

This confirms both the new direct boundary call and the remaining structural fact: recombining six scale cells and then returning to the same proof still triangles over the aggregate residual variable.  A scale partition alone cannot create cancellation there.

## 7. Sparse-support replay

Whole unrestricted residual support from frozen G860:

`A_R << R L^(-1+o(1))`.

Giant-prime support by Chebyshev:

`B_G << G L^(-1)`.

For fixed `r`, use the physical hard prime/von-Mangoldt family.  Weighted Cauchy costs

`(sum_{n~P, prime} Lambda(n)^2)^(1/2) << P^(1/2)L^(1/2)`.

Expanding the giant-prime pair gives:

- diagonal contribution `A_R P B_G^(1/2)L^(1/2)`, power `25/28`, log exponent `-1+o(1)`;
- off-diagonal contribution controlled by a reciprocal sum with modulus `c=r p_1p_2`.

If one simply uses the old sharp-interval Fouvry--Shparlinski completion, the explicit `log c` lies inside the squared moment and costs `+1/2` after the square root.  The raw critical log exponent would then be

`-1 -1 +1/2 +1/2 = -1`,

and the full G635 `+3` restoration would leave exponent `+2`.

This already improves the old G911 comparison benchmark, but a further half-log repair is available from the actual smooth physical weight.

## 8. Primary Fouvry--Shparlinski source reread

Primary cached PDF:

`outputs/G423/sources/fs2011.pdf`, SHA-256 `BF269DB43E53BC028382BED61D7295D4E0C4FC475D06B9A51B7250D443AFD89D`.

Cached text extraction SHA-256:

`e61fe5d62a0a1f3098055b07e1e1e909b0e7db0c3b420dc1b1db5e2ca0da6d72`.

Read §2.1, Lemma 1 and its proof directly.  The proof:

- expands the characteristic function of a remaining sharp interval in Fourier series;
- invokes the complete Kloosterman Weil bound;
- sums the harmonic Fourier tail;
- this is exactly where the displayed `log(2q)` enters.

Therefore replacing the sharp interval characteristic function by the actual normalized smooth hard-modulus profile removes the harmonic tail at proof level; this is not a guessed black-box improvement.

## 9. Smooth hard-n Fourier separation

G815 used multidimensional Abel/Stieltjes because arbitrary interval endpoints were known to be source-legal.  For the endpoint log audit, retain more of the actual smoothness.

On a finite smooth subpartition of the normalized `n/P` box, choose a common smooth cutoff `rho` and write

`F_h(x,y,z)=rho(x) sum_k F_{h,k}(y,z)e(kx)`.

Two integrations by parts in `x` and the frozen `C^12` derivative budget give

`sum_k ||F_{h,k}||_infty << (1+|h|/H)^2`.

The factor `e(kn/P)` is common to the whole `(r,p)` sum and disappears in modulus.  Thus weighted hard-modulus Cauchy sees the same nonnegative smooth profile `rho(n/P)` in every mode.

G583's explicit decay `|c_h|<<(1+|h|/H)^(-12)` implies `H^-1 sum_h |c_h|(1+|h|/H)^j=O(1)` for every fixed `j<=10`; hence the Fourier-separation mass together with the finitely many smooth-completion derivatives has `L^0` fixed-log cost.

This is recorded in RESULT as Lemma G978.A.

## 10. Smooth reciprocal completion

For off-diagonal distinct `p_1,p_2`, completion modulus

`c=r p_1p_2 ~ N^(6/7)`.

Because `r` is squarefree `Omega=7`, `p_1,p_2>r` and are distinct, the generic `c` is squarefree with exactly nine prime factors; hence `tau(c)=2^9`.

The smooth completed reciprocal sum is expanded modulo `c`.  Schwartz Fourier coefficients replace the sharp harmonic series; complete Kloosterman sums use the primary Weil bound.

The critical contribution is `O(c^(1/2))` with no fixed log.

For numerator `b=Nh(p_1-p_2)`, neither giant prime divides `p_1-p_2`.  Since `p_i>|h|` on the material core, a giant prime can divide `b` only through the fixed target `N`.  There are at most two such giant primes in the whole scale box; they form a power-negligible target-exception layer.  On the generic layer `(b,c)|r`.

The smooth-completion gcd descendant has exponent

`P c^(-1/2) R^(1/2) = N^(3/14)`,

strictly below `c^(1/2)=N^(3/7)`.  Zero-frequency/Ramanujan descendants are smaller still.

Thus the power-critical off-diagonal branch has no fixed completion logarithm.

## 11. New raw terminal theorem

With sparse supports and physical hard-`Lambda` weighted Cauchy, the critical log ledger is

- unrestricted residual support: `-1+o(1)`;
- giant-prime support: `-1`;
- hard `Lambda(n)` Cauchy: `+1/2`;
- smooth completion: `0` fixed logs.

Total:

`-3/2+o(1)`.

Hence, after normalized material summation,

`T_term << N L^(-3/2+o(1)) + N^(25/28)L^O(1)`.

This is the main proved G978 component theorem.

## 12. Restoration audit

Frozen G635 gives:

- complete-central linear restoration `B_lin,eq<=3`;
- on one already-fixed global arithmetic `(a,m)` cell, `B_lin,cell=1`.

Therefore:

- full restored terminal bound: `N L^(3/2+o(1))`;
- fixed-global-cell terminal bound: `N L^(-1/2+o(1))`.

Neither is `o(N/L)`.

A future extra coherent factor `L^(-sigma)` is sufficient if:

- full packet: `sigma>5/2`;
- fixed global cell: `sigma>1/2`.

These are sufficient thresholds in the maintained restoration ledger, not universal lower bounds.

## 13. Six-scale square-function / Mellin analysis

G775/G912: exact canonical ordered factorization has six free scale coordinates and `O(L^6)` nonempty cells.

No residual Möbius phase exists across them: `mu(r)=-1` identically.

Pure partition/Mellin bookkeeping does not change the aggregate zero mode.  If recombined and sent into current Irving/G482 proof, the same outer residual triangle occurs.

The ideal root-entropy benchmark associated with `L^6` cells is `L^-3`.  After the new full restored exponent `+3/2`, such a genuine operator-level gain would yield `-3/2` and close with a half-log reserve.

But the scalar inequality for `J` cell outputs is sharp for same-phase outputs, so Plancherel/partition orthogonality alone cannot be called the theorem.  The needed theorem must act on reciprocal operator outputs before the residual triangle.

Minimal successor target recorded in RESULT:

`L^(-5/2-delta)` extra gain at complete-central level, or direct `N L^(-1-delta)` for the fully restored terminal packet.

## 14. Current literature status audit

Web/current checks on 2026-09-01:

- Irving arXiv:1301.6372 remains live; no withdrawal/correction marker affecting the used proof found.
- Fouvry--Shparlinski 2011 remains live at the Institute of Mathematics PAN / Acta Arithmetica; no erratum affecting Lemma 1 found.
- Dong--Robles--Zeindler arXiv:2601.00292 current comments explicitly acknowledge a missing `L^2` in equation (2.53), changing `L^5` to `L^7`; their claimed improved bound does not follow.  Not used positively.
- Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, published GAFA 21 Aug 2026.  Complete-Kloosterman fixed-composite-modulus interface; no direct varying `c=r p_1p_2` zero-mode theorem found.
- Blomer--Pascadi arXiv:2607.24311 current v1.  Strong complete-Kloosterman bilinear bounds for all fixed moduli, critical saving `c^-1/32`; no direct coherent varying-modulus transfer found.
- Wright I arXiv:2604.25177v2 and Wright II arXiv:2608.27732v1 remain comparison sources; their outer absolute modulus averages/equidistribution hypotheses do not state the G978 fixed-target six-scale zero-mode theorem.

No modern theorem was used positively beyond the old primary Irving/Fouvry--Shparlinski proof ingredients.

## 15. Diagnostics

Created `outputs/G978/CHECKER.py` and executed it to `CHECKER.txt`.

Exact rational checks:

- endpoint scales;
- direct Type-II powers `25/28,1`;
- completion modulus `6/7`;
- gcd branch `3/14<3/7`;
- raw interval exponent `-1`;
- raw smooth exponent `-3/2`;
- full smooth exponent `+3/2`;
- fixed-cell exponent `-1/2`;
- successor thresholds `5/2` and `1/2`;
- ideal root entropy `3` leaves full exponent `-3/2`;
- old G859 comparison `22/5`, root-only `7/5`.

Output:

```text
G978_CHECK_PASS
beta= 4/7 H= 1/14 lambda= 1/7 nu= 5/14
direct_TypeII_powers= 25/28 1
completion_modulus_exp= 6/7 generic_gcd_term_exp= 3/14
raw_interval_log_exp= -1
raw_smooth_log_exp= -3/2
full_smooth_log_exp= 3/2
fixed_cell_smooth_log_exp= -1/2
extra_gain_needed_full_strictly_more_than= 5/2
extra_gain_needed_fixed_cell_strictly_more_than= 1/2
ideal_six_scale_root_entropy= 3 => full exponent -3/2
old_G859_unrestricted_positive= 22/5 old_root_only= 7/5
```

Finite diagnostics are not substituted for the analytic proof.

## 16. Final mathematical classification

- direct physical terminal `(r,p)` boundary Type II: **PROVED**;
- joint physical coefficient legality: **frozen G482-A**;
- smooth hard-modulus Fourier separation: **PROVED G978**;
- smooth completion removes interval half-log: **PROVED G978**;
- raw unrestricted terminal theorem `N L^-3/2`: **PROVED COMPONENT**;
- full restored unrestricted endpoint: **OPEN**;
- pure six-scale partition/Plancherel supplies missing gain: **NOT PROVED**;
- minimal complete-central successor in current ledger: **gain `>L^-5/2`**;
- Goldbach: **OPEN**.

No Lean/lake.  No push.  All writes are under `outputs/G978/`.
