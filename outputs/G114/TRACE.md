# G114 TRACE — adversarial alpha optimization

Date: 2026-08-29  
Durable child: `goldbach-g114-260829`  
Logical session: `s_3c260a5fc6a6f0b410dd0d36`  
Active run: `r_7234923c970b3018cb317d07`  
Write scope: **only `outputs/G114`**.  
No Lean/lake. No push.

## 1. Durable-session setup

Started a fresh Local Shell logical session in Goal mode with objective restricted to G114.  Bound the requested child from the LWS repository with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g114-260829 --session-id s_3c260a5fc6a6f0b410dd0d36
```

The command returned the requested child/session binding.  Goal plan steps were: bind; mandatory reading; independent audit; write `TRACE.md` + `RESULT.md`; hash and mark complete.

## 2. Mandatory project reading

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G114.md`;
- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`;
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`;
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`;
- `synthesis/PARENT_ROUTE_065_alpha_tradeoff_parity_density.md`;
- `outputs/G87/RESULT.md`;
- `outputs/G90/RESULT.md` and source-interface portions of `outputs/G90/TRACE.md`;
- `outputs/G100/RESULT.md` and source-interface portions of `outputs/G100/TRACE.md`;
- `outputs/G106/RESULT.md`.

Also reopened Route006/Route010 passages fixing the two comparison budgets:

- global joint-margin scale `N/log N`;
- local/dyadic conservative scale `N/log^2 N` (Route010's explicit witness constant does not alter the logarithmic exponent).

## 3. Primary-source checks

### 3.1 Huang–Li

Reopened

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`.

The source itself contains the original fixed-power use of the Goldston–Yıldırım-type coefficient input and explicit exponentially small zero-free-region terms, e.g. the displayed factor involving

`exp(-c_1 sqrt(log(N/alpha)))`

in its proof.  I did **not** relabel the later Route061/G106 subpower strengthening as a theorem quoted from Huang–Li.  The strengthened coefficient estimate

`(log R)^C (loglog N)^C exp(-c sqrt(log R))`

is the reconstructed route input that G106 hostile-audited.  G114 uses it only with that provenance.

### 3.2 Runbo Li

Reopened cached primary text

`outputs/G38/runbo_li_2602.20917.txt`

(arXiv:2602.20917v6 in the cached text).  The introduction explicitly says that from that point `a in Z\{0}` is fixed.  Theorem 1.1 states divisor-bounded bilinear modulus weights and the inequalities

`Q1^2 Q2 < x^(1-eps)`,
`Q1^7 Q2^12 < x^(4-eps)`,

with arbitrary `x/(log x)^A` error, but for **fixed nonzero residue `a`**.

This fixed-residue qualifier is fatal for the Goldbach use where the progression residue is the varying even integer `N~x`.

### 3.3 Assing–Blomer–Li

Reopened

`literature/assing_blomer_li_2005.13915.tex`.

Checked the Type-II/PrimeAP interface: it permits modulus around the root scale and a large residue parameter (`|a_1|` up to `x^(1+delta)` in the cited Type-II formulation), and its PrimeAP architecture can generate arbitrary log savings after choosing the auxiliary conductor parameter as a log power.  However the controlled coefficients are its specific multiplicative / prime-AP / Titchmarsh structures, not the exact Goldbach complement coefficient `mu(r) 1_{P^-(r)>p}` with the Route064 selector and endpoint.

### 3.4 Maynard III

Read directly from

`literature/maynard_2006.08250_source.tar`, member `Uniform.tex`,

without extracting files into the workspace.  Confirmed:

- genuine `sup_(a,q)=1` uniformity on the stated objects;
- arbitrary `x/(log x)^A` savings;
- the prominent factor scales near `x^(1/10)` and `x^(2/5)` in the weak/full-prime architecture;
- the paper's Type-II/Triple machinery has tightly specified factorization and coefficient hypotheses.

Thus the `p~x^(1/10), u~x^(2/5)` root split is a genuine numerical near-match, but the exact least-prime rough/squarefree Möbius quotient is not automatically one of the permitted prime weights.

### 3.5 Wright

Reopened

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

The primary `BCimprovement` theorem has `M << N^2` and a fixed denominator factor `R`; the unbalanced-convolution corollary gives arbitrary log AP saving in its permitted multiplicative ranges and in some cases permits a residue growing with `X`.  This confirms that the G100 numerical short-factor near-hit is real **on that multiplicative convolution side**.  It does not license moving the Goldbach complement factor `p | (N-n)` into a prime-side product `mn`.

### 3.6 G90 spectral inputs

Used G90's already completed primary-source audit for MQW/Pascadi/Blomer–Pascadi.  G90 records that MQW's theorem fixes the modulus `q` (uniformity means valid for each fixed `q`, not a modulus average), and that Pascadi's proved horizontal improvement concerns the Archimedean exceptional spectrum rather than the missing finite-place scalar dependence.  G114 therefore does not reuse G90's local power savings as if they were complement-side Möbius–prime estimates.

## 4. Independent algebra for a general cutoff

Set

`L=log N`, `L2=loglog N`, `L3=logloglog N`, `a=log alpha`.

From Route064 least-prime pairing, the surviving physical derivative is at most

`log p <= a`,

so the pointwise shortening relative to an original `log N` is `L/a`.

From the Route065 unit-weight upper-sieve model, for fixed `p`

`U_p << N/(p a)`.

Using Mertens' prime reciprocal estimate,

`sum_{p<=alpha} 1/p = loglog alpha + O(1) = log a + O(1)`,

therefore

`U_0(alpha) << N log(a)/a`.

Consequently a theorem normalized against this envelope must save a factor

`F_global ~ L log(a)/a`

for the global `N/L` budget and

`F_local ~ L^2 log(a)/a`

for the local `N/L^2` budget.

### The crucial independent hostile check

The actual paired physical coefficient is `log p`, not unit weight.  Mertens' weighted prime estimate gives

`sum_{p<=alpha} log(p)/p = log alpha + O(1) = a + O(1)`.

Thus if `p`-blocks are bounded separately and recombined by absolute values,

`(N/a) sum_{p<=alpha} log(p)/p ~ N`.

This destroys the tempting but invalid idea of multiplying a derivative gain and a rough-density gain as independent bonuses.  On that absolute recombination architecture the required cancellation is again roughly `log N` globally and `log^2 N` locally, independent of `alpha` at first order.

This check is the main new adversarial point of G114.

## 5. Standard errors as functions of alpha

Route061 gives, after the G106 audit, a coefficient-core relative error at worst endpoint `R~alpha`

`delta_coeff << a^C L2^C exp(-c sqrt(a))`.

For one cutoff function to support every fixed log saving after finite polylog losses, G106 requires

`sqrt(a)/L2 -> infinity`, equivalently `a/L2^2 -> infinity`.

For `alpha=N^{eta(N)}` this becomes

`eta(N) L / L2^2 -> infinity`.

Low-side squarefree expansion with cutoff `B=L^K` has moduli

`[b^2,d] <= alpha B^2`.

Thus all requested subpowers lie far inside maximal BV.  For a fixed power, a clean uniform window is `eta<1/2` with fixed slack.  The same `eta<1/2` is also forced by the trivial treatment of the triangular complementary endpoint `m << alpha^2` if it must be `o(N/L^2)`.

Other errors checked:

- large `b`: `N L^4/B`, killed by large `K`;
- noncoprime: `alpha B L^O(1)`, negligible for fixed `eta<1` and all listed subpowers;
- proper prime powers / nonprimitive pieces: `N^(1/2)L^O(1)`, negligible for both budgets.

No hidden standard error prefers the very small `exp(L2^3)` cutoff once `exp(L/L2)` is allowed.

## 6. Candidate calculations

Derived the following asymptotic table before writing RESULT:

1. `alpha=N^eta`, fixed `0<eta<1/2`:
   - `a=eta L`;
   - derivative `eta L`;
   - unit rough mass `~ N L2/(eta L)`;
   - required unit saving `~L2/eta` globally and `~L L2/eta` locally.

2. `alpha=N^{eta(N)}`:
   - same formulas with `log(eta L)` replacing asymptotic `L2`;
   - G106 all-log condition `eta L/L2^2 -> infinity`.

3. `alpha=exp(L/L2)`:
   - `a=L/L2`;
   - `log a=L2-L3`;
   - unit mass `~N L2(L2-L3)/L ~ N L2^2/L`;
   - required factor `~L2^2` globally, `~L L2^2` locally.

4. `alpha=exp(L2^3)`:
   - `a=L2^3`;
   - `log a=3L3`;
   - unit mass `~3N L3/L2^3`;
   - required factor `~3L L3/L2^3` globally, `~3L^2 L3/L2^3` locally.

For all four, absolute recombination after restoring `log p` reverts the required factor to approximately `L` / `L^2`.

## 7. Independent Runbo root calculation

Ran a short inline Python algebra check (no file written) for the favorable orientation

`Q1=u=x^upsilon`, `Q2=p=x^pi`, `pi+upsilon=1/2`.

The theorem inequalities become

`2 upsilon + pi < 1`,
`7 upsilon + 12 pi < 4`.

Substituting `upsilon=1/2-pi` gives

`1-pi<1` and `7/2+5pi<4`,

hence exactly

`0 < pi < 1/10`.

The tool output returned `Runbo root: 0 < pi < 1/10`.

This is why the best present **geometry-facing** cutoff is `alpha=N^(1/10-epsilon)` rather than a deep subpower.  It is not a theorem application because the fixed-residue and exact-selector interfaces fail.

## 8. Variable-side anti-cheating checks

I explicitly rejected all of the following potential shortcuts:

1. **Runbo fixed residue -> Goldbach growing residue.** Not legal.
2. **Wright/FR short multiplicative factor -> complement least prime.** Not legal; `p` divides `N-n`, not the prime-side product.
3. **MQW fixed-modulus `x^(-1/20)` -> rough Möbius–prime saving.** Not the same object or variable side.
4. **G100/Route033 post-Cauchy `x^(-7/2000)` -> G114 saving.** Wrong side; explicitly excluded.
5. **Pascadi level averaging -> finite-place Goldbach scalar gain.** G90 primary audit says this is an unproved extension, not a stated theorem.
6. **Unit rough density times derivative shortening.** Invalid after `log p` is restored and `p`-blocks are summed absolutely.
7. **Changing alpha changes the full centered scalar size.** Route064 alpha-invariance says the cutoff reorganizes the obstruction; it does not by itself remove it.

## 9. Final optimization decision

Three notions were separated:

- Standard-error only: push a fixed `eta` as high as possible below `1/2`.
- Current theorem geometry: `alpha=N^(1/10-epsilon)` is the closest interface because Runbo's root inequality has the exact `1/10` ceiling and Maynard's useful factorization also lives near `1/10` / `2/5`.
- Future theorem requiring `p=N^{o(1)}`: among the two explicit subpower choices, `exp(L/L2)` strictly dominates `exp(L2^3)` on the unit rough-density tax while remaining G106/BV-safe.

No current theorem passes all semantic interfaces, so **there is no proved alpha regime that closes the parent obstruction**.

## 10. Artifacts and hash

Created only under the permitted directory:

- `outputs/G114/RESULT.md`
- `outputs/G114/TRACE.md`

After writing `RESULT.md`, computed independently with PowerShell `Get-FileHash -Algorithm SHA256`:

`B3DAE17742B6926A5BDB10F522F47B916F25B3C8A2705D84E6A16B684511F228`

No Lean/lake command was issued.  No git push was performed.

## 11. Durable completion

Ran LWS child completion with completion reference sha256:B3DAE17742B6926A5BDB10F522F47B916F25B3C8A2705D84E6A16B684511F228.  LWS returned durable_task_status: completed and legacy state COMPLETED.

