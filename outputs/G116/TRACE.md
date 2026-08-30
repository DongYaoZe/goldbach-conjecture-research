# G116 TRACE — hostile full-subpower infrastructure audit

Date: 2026-08-29
Durable child: `goldbach-g116-260829`
Logical session: `s_de97d1b0be0a5d77f93012dd`
Session run: `r_9634a2f7ba29f530ad4c8bc6`
Goal plan id: `4dbef22b7d0b479cb9f167bdfc7a002d`

## Constraints obeyed

- Used Local Shell MCP.
- Started a new durable logical session and a Goal plan.
- Bound that session to `goldbach-g116-260829` with the requested LWS `child-bind-session` command.
- Wrote only under `outputs/G116` in the Goldbach workspace.
- No Lean/lake command.
- No push.
- No reset/clean/destructive workspace operation.
- Computational checks were used only as finite corroboration, not as proof.

## Task

Hostilely audit `PARENT_ROUTE_066_full_subpower_infrastructure_candidate.md` for

`alpha = exp((loglog N)^3)`

and try to locate any hidden step that still needs `alpha=N^eta`, especially:

- low-divisor `S1`;
- the triangular mean;
- Route011 high-k/top blocks;
- nonprimitive sectors;
- counts of `d,b` pairs;
- coefficient lemmas at `D/2` near `alpha`;
- small-`x_m` mass;
- `K=N/alpha` aggregation;
- dyadic block count;
- singular-series factors;
- strict/floor endpoints.

No Elliott--Halberstam input was permitted for this audit.

## Exact inputs and SHA-256

- `00_RESEARCH_PROTOCOL.md`
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G116.md`
  `A03B61DA5C7B508E965581AC1B249D5A5582B9F514D662CD63ACE7318D8AB9BA`
- `tasks/G116_PROMPT.txt`
  `25CB8A2AE2B4E681B8CA98625A8A745EE426633DE9DB4B46DA265ED12F298B8A`
- `synthesis/PARENT_ROUTE_066_full_subpower_infrastructure_candidate.md`
  `E1B8F37C1604437667EE03CE11D2D2C4C12449F713E7D5C0D4D71058F41BE539`
- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
  `56C910CEE7B10DA3CF75C4914817D32ED3BEB73878B788D5B01AA1AEF37E260C`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
  `6BCFFB24AF24B915D092C036DB7788AC6FBA077B092F6ED3F1B73EC0A5CCB63E`
- `synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md`
  `BB1A393FAF9C021ABEABC1D28BFE7AFD3D6D8EB20801C0880E31DC7693F10B5D`
- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`
  `0FE650E62B402D83CC8FD6995CACE5E5C150DB9184B5A9955A16F0279A2BA3D1`
- `outputs/G44/RESULT.md`
  `8606EDBAFC69F3C77F0A08D79C367FDC06FEE3A208B315279C064BF8F668AE4F`
- `outputs/G97/RESULT.md`
  `702C28FD6CF949F4A3E43F1959D7786BF42537517E1899591FF9FD661DF46FB1`
- `outputs/G98/RESULT.md`
  `FF2B34D6AA17157CEC5D2B98153820C1047A6860FE554FC87FAC2FB3AFABAE8A`
- `outputs/G106/RESULT.md`
  `A41B5230F9DFEB10E6A68FA40718DBA8665FF5A2B5C8C2CB2F54FFC9A14D877D`
- `outputs/G106/TRACE.md`
  `B6C9C19A6DBABB157415DD3B601425A827252D1A3DAC23C2D62412E9F1C914E6`
- `outputs/G107/RESULT.md`
  `EB6F22CE27ABBF44B2DC543521B81CB1C85ED95AE90F78F84BFB6A5B6914E353`
- Huang--Li v2 primary TeX
  `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`
  `9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`

G107 was read as a nearby uniformity audit but was not needed for the final proof.

## Primary-source regions checked

From the Huang--Li v2 TeX I read directly:

- Goldston--Yildirim Lemma 1 (`GYlemma`);
- Huang--Li Lemma 2 (`serieslemma`) and its Perron/zero-free-region proof;
- Lemma 3 (`S11`), including the finite-`b` extension;
- Section 3.1 (`S1section`), including:
  - the exact `mu^2` squarefree expansion;
  - the `b>B` tail;
  - removal of `(bd,N)>1`;
  - the modulus `[b^2,d]`;
  - grouping by `z=[b^2,d]` with `tau_3(z)` multiplicity;
  - Cauchy--Schwarz and prime-progression discrepancy.

The key source fact for the subpower descent is that all positive-majorant portions of the Lemma-3/S1 proof remain valid or improve when the `d` cutoff is made smaller. The only source step whose published hypothesis fails at subpower `R` is the coefficient zero-free-region completion; G106 supplies the sharpened version of exactly that step.

## Hostile derivation log

### A. Global scales

Set

`L=log N`, `ell=loglog(3N)`, `alpha=exp(ell^3)`, `K=(N-1)/alpha`.

Recorded the reusable comparisons

- `alpha L^C = o(N/L^A)`;
- `K L^C = o(N/L^A)`;
- `sqrt(N)L^C = o(N/L^A)`;
- `exp(-c ell^(3/2)+C ell)=o(L^-A)`.

These were used to test every allegedly dangerous count rather than merely labeling it `N^o(1)`.

### B. S1

Reconstructed Huang--Li's exact formula before BV.

Checks:

1. large `b` tail stays `N L^4/B`, independent of the exact subpower cutoff;
2. for a bad pair `(b,d)`, if the progression contains a von-Mangoldt-supported term, the common-prime base is unique, giving the robust bound `alpha B L^2` (extra fixed log powers would still be harmless);
3. `alpha B^2<N` eventually, so the intrinsic `[b^2,d]<N` restriction can be dropped after truncation;
4. `Q=alpha B^2=exp(ell^3+O_A(ell))` is far below `sqrt(N)/L^beta` for every fixed BV loss exponent `beta`;
5. pair aggregation is by modulus with `tau_3(q)` multiplicity, not by a raw `alpha B` factor in the BV error;
6. the `n<N` versus main length `N` endpoint costs at most `alpha B L`, hence is negligible;
7. the finite-`b` coefficient tail remains polylogarithmic over `B`;
8. the infinite coefficient is completed by G106 at `R=alpha`.

Conclusion: `S1(alpha)=S(N)N+O_A(N/L^A)`.

### C. Triangular mean

Verified exactly

`k<m/alpha <=> k<=ceil(m/alpha)-1`.

For `x_m>=R0=exp(C_A ell^3)`, used G106 Lemma-1 estimates. The logarithmic correction is only

`log(m/x_m)<=log alpha+O(1)=ell^3+O(1)`.

For `x_m<R0`, the support satisfies

`m<alpha(R0+1)=exp(O_A(ell^3))=N^o(1)`.

A crude `J_N(m)<<L^2`, plus `Lambda<=L` and `S(N)<<L`, makes both the exceptional mean and the missing piece of `S(N)C_mu(N)` negligible to every logarithmic order.

Conclusion: the triangular mean survives without a fixed positive power cutoff.

### D. Global nonprimitive k sector

For `(k,N)>1`, any nonzero von-Mangoldt term in `n≡N mod k` must be a prime power with base dividing `N`; if the gcd contains multiple primes there is no such term. The total possible von-Mangoldt mass per `k` is `O(L)`, and the logarithmic weight is `O(L)`. Thus

`E_np << K L^2 = N exp(-ell^3+O(ell))`.

This is `O_A(N/L^A)` for every fixed `A`.

### E. First attempted break in Route011: G106 does not literally contain U_N

This was the only nontrivial dependency defect found.

Route011's repaired AP main term uses

`U_N(R)=A(N) sum mu(d) h(d) log d`

and

`V_N(R)=A(N) sum mu(d) h(d) log d/d`.

G106 directly gives `V_N` because `h(d)/d=g_N(d)/phi(d)` on squarefree support, but a text search of G106 found no `U_N` proof.

So I independently proved the needed subpower-uniform `U_N` lemma.

Define

`rho(p)=p(p-1)/(p^2-p-1)=1+1/(p^2-p-1)`

and

`F_N(s)=A(N) prod_{p∤N}(1-rho(p)p^-s)`.

Factor

`F_N(s)=zeta(s)^(-1) H_N^U(s)`.

The generic local ratio obeys exactly

`(1-rho(p)p^-s)/(1-p^-s)-1 = -p^-s / ((p^2-p-1)(1-p^-s))`,

so the generic product and derivative converge uniformly already on `Re(s)>=3/4`.

The only growing factors are the same finite `p|N` factors as in G106. On `Re(s)>=1-delta`, G106's product-constraint estimates give poly-`ell` bounds whenever `delta ell=O(1)`.

Perron for `F_N'`, shifted from `1+1/logR` to `1-delta` with

`T=exp(sqrt(c log R))`, `delta~1/sqrt(logR)`,

gives

`U_N(R) << R poly(logR,ell) exp(-c sqrt(logR)) + O(logR)`.

For every `R>=alpha`, this is `O_A(R/L^A)`.

This closes the only missing coefficient family.

### F. Route011 top blocks

Rechecked:

- exact squarefree factorization `b=gc`, `k=gc^2*l`, `q=dgc^2=[d,b^2]`;
- physical interval `(max(0,N-2dH), N-dH]` independent of `g,c`;
- `g,c` tails `N L^3/G` and `N L^3/C`;
- BV modulus `q<=DGC^2`, controlled by choosing the high-block logarithmic threshold `R(A)` large enough;
- one-block nonprimitive sector is at most `D polylog`, hence root-negligible;
- corrected coprime main term retains `(d,N)=1,(c,N)=1`.

Most important top-block check:

If `D>=2alpha`, the exact coefficient is

`H(U(D/2)-U(alpha)) + N(V(D)-V(D/2)) - H(U(D)-U(D/2))`.

If `alpha<D<2alpha`, it is

`N(V(D)-V(alpha)) - H(U(D)-U(alpha))`.

Every nonempty coefficient cutoff is at least `alpha`. The two `-S(N)` constants in each `V` difference cancel exactly. The `U` errors are safe because `H D=N` and, for the lower endpoint, always `H alpha<N` in a nonempty block.

Therefore the estimate is uniform as `D/alpha ->1`; no fixed power separation between `D` and `alpha` is used.

### G. Finite endpoint corroboration

Ran an independent in-memory Python stress test of the exact `U/V` endpoint decomposition with arbitrary coefficients, random integer `N,H`, and nonintegral `alpha`.

Result:

`5000 randomized strict-endpoint U/V decompositions passed`

The test specifically exercised both branches `D>=2alpha` and `alpha<D<2alpha`, strict `d>D?`/`d<D` logic, real alpha, and the `D/2` join. It is corroboration only.

### H. Dyadic aggregation

`K=N/alpha` is almost `N`, but the number of dyadic blocks is only `O(log K)=O(L)`. Applying the per-block result with one or two spare logarithmic powers controls the entire high tail.

The only crude estimate that literally multiplies by `K` is the global nonprimitive sector, already killed by `1/alpha=exp(-ell^3)`.

## Attempted breakpoints and outcomes

1. **S1 raw `(d,b)` volume:** not fatal; only the nonprimitive crude sector sees it, and `alpha polylog` is tiny relative to `N/L^A`.
2. **S1 BV range:** not fatal; `alpha B^2` is subpower and hence deep inside BV.
3. **S1 finite-b coefficient completion:** not fatal after G106.
4. **Triangular small-x mass:** not fatal; it has subpower cardinality.
5. **Global K:** not fatal; the only `K`-linear error carries `1/alpha`, which beats every fixed log power.
6. **Number of high blocks:** only `O(L)`.
7. **Top blocks with `D~alpha`:** the main candidate for failure. No failure after the new `U_N` lemma; the `V_N` constants cancel and `H alpha<N`.
8. **D/2 falling below alpha:** handled by the separate exact branch `alpha<D<2alpha`; no illegal `D/2` coefficient estimate is invoked there.
9. **Singular-series growth:** no fatal multiplication; the dangerous `V_N` constants cancel exactly, and `S(N)<<L` suffices on the tiny exceptional mean range.
10. **Floors/strict endpoints:** no fatal term found.

## Final hostile conclusion

Route066's mathematical conclusion survives, but its dependency description should be amended: G106 does not literally prove the `U_N` estimate used by repaired Route011. G116 supplies that missing lemma with the same actual-contour zero-free-region mechanism.

After that repair, I found no point where the infrastructure needs `alpha=N^eta` rather than

`alpha=exp((loglog N)^3)`.

Status: **subpower infrastructure survives hostile audit; Goldbach still open.**
