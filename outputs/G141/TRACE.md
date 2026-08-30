# G141 TRACE

Date: 2026-08-29  
Durable child: `goldbach-g141-260829`  
Logical session: `s_0ba566f5bda06203325c01a5`

## Scope and protocol

Task: classify the exact coverage obtained by promoting the entire complement `m=N-n` to the arithmetic-progression modulus, using the actual G99/G125 weight and the current Maynard/ABL/Runbo/Wright theorem interfaces.  Required hostile checks: do not confuse a factor of `m` with `m`; keep both shell endpoints; keep the growing residue `N`; keep the actual modulus weight; identify the smallest uncovered sector.

Only `outputs/G141` was written.  No Lean/lake command was used.  No push was performed.

## Durable-session actions

- Started a new logical Local Shell session: `s_0ba566f5bda06203325c01a5`.
- Started Goal-mode plan `d29d0270a7154fb9abd69ec13aeab475`.
- Bound durable child with:
  `PYTHONPATH=src python -m lws child-bind-session goldbach-g141-260829 --session-id s_0ba566f5bda06203325c01a5`.
- Binding returned successfully.

## Governing inputs and hashes

SHA-256:

- `00_RESEARCH_PROTOCOL.md`  
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G141.md`  
  `3A8D160CFD5BAC2F5DB239E496F7C15590370E8E762D04B735BF33D862EA3990`
- `outputs/G125/RESULT.md`  
  `9A08ABB2027D9EFDDA51DCA574959F31105A37EC4264E5D708AE5069B2C6C1BE`
- `outputs/G127/RESULT.md`  
  `FEEC7EB0EFC735FA52B2FC0165256D373808779FB67C195CF652C5D9E39A03F9`
- `outputs/G117/RESULT.md`  
  `7512F473C12460A15927AE80B8B65BD51B16FCC16F7A44A914579846CDCED7AA`
- supporting exact least-prime reduction `outputs/G99/RESULT.md`  
  `D3CE7BC5C90B871090406C3F2C666BE08B9A4C0234306924BD32C526F29A5EAA`

Primary-source files checked:

- Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, local TeX `literature/assing_blomer_li_2005.13915.tex`  
  SHA-256 `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.
- James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, source archive `literature/maynard_2006.08250_source.tar`  
  SHA-256 `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`; extracted `outputs/G127/sources/maynard_III/Uniform.tex` SHA-256 `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.
- Runbo Li, *Primes in arithmetic progressions to large moduli and refinements of Harman's sieve*, arXiv:2602.20917v6 (27 May 2026), local text `outputs/G38/runbo_li_2602.20917.txt`  
  SHA-256 `3BE6CD6BD35CE83582C2336C16E03FE88FA930350202ED0FD5F7963EBA61565B`.
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, local TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`  
  SHA-256 `C6A06C2815985F94BB9EAFDAC9CD02242ACED193CF3DD6FA7073BD679DB28D7F`.

## Exact parent facts rechecked

### G125 whole-complement identity

G125 lines 396-443 give the exact transport.  If `M<m<=2M` and `n` lies in `[N-2M,N-M)` with `n=N (mod m)`, then `N-n=km` and `1/2<k<2`, so `k=1` up to shell endpoints.  This is the only operation in this audit called "whole-complement promotion".  No proper factor `pu`, `u`, `pv`, etc. is substituted for `m` in the coverage sets.

### G99 actual grouped weight

G99 lines 13-62 and 166-247 were re-read.  For squarefree composite `m=pr`, `p=P^-(m)<=alpha`, `r>1`, the two physical least-prime faces combine before absolute values to

`H_alpha(pr)=sum_{u|r} mu(u) B_p(u)`

with the three exact `B_p` regions.  Thus grouping by the full complement gives the one-variable modulus weight used in RESULT, and `|H_alpha(m)|<=tau(m) log N`.

A useful adversarial test is the semiprime case `m=p ell`, `ell>alpha` prime.  Then `B_p(1)=0`, `B_p(ell)=log p`, so `H_alpha(p ell)=-log p`; the explicit residual family is therefore genuinely present and not a zero-weight artifact.

## Primary theorem interfaces checked

### Maynard III and the smooth-modulus baseline

- Intro BV statement, lines 70-74: complete residue supremum, root-minus-log modulus range, arbitrary logarithmic error.
- Maynard III lines 85-89 quote the D.H.J. Polymath strong smooth-modulus theorem in the form `sup_a sum_{q<=x^(1/2+delta), P^+(q)<=x^delta}|E(q,a)| << x/log^A`. I checked the cited primary source online: D.H.J. Polymath, *New equidistribution estimates of Zhang type*, arXiv:1402.0811v3 / Algebra & Number Theory 8 (2014), Theorem 1.1. The primary theorem gives exponent `1/2+7/300` for smooth squarefree moduli with CRT-compatible invertible local residue classes, with constants independent of those classes. Choosing every local class as the reduction of `N` is therefore legal. This strong smooth set is included in the coverage union. The explicit residual semiprimes remain outside it because they have a prime factor `X^(1/2-o(1))`.
- Theorem `WeakEquidistribution`, lines 100-105: two-factor moduli, `Q1<=x^(1/10-3delta)/log^C`, `Q2<=x^(4/10+4delta)log^C`, complete residue supremum, but error `delta*pi(x)+x(loglog x)^2/log^2 x`.
- Theorem `AlmostUniform`, lines 124-133: `Q1Q2Q3=x^(1/2+delta)`, the exact `Q2,Q3` inequalities used in RESULT, and compatible nested residue suprema.  Setting both residue levels equal to reductions of the same integer `N` is literal.
- Type-II propositions 5.1-5.4 were inspected to check that local strong convolution estimates do not by themselves constitute a two-factor strong full-prime theorem.  This agrees with G127's conclusion: the full-prime two-factor theorem remains weak, whereas the strong full-prime statement uses the three-factor residue compatibility.
- The `Minorant` theorem was not counted for G141 because the actual G99 modulus weight is signed; a positive minorant does not estimate the exact signed `Lambda` packet.

### ABL

`PrimeAp` (source lines 166-180) permits `Q<=x^(1/2+delta)`, `|a1|<=x^(1+delta)`, and strong logarithmic saving.  Choosing `a1=N,a2=1` is legal at both endpoints whenever the whole modulus is theorem-sized, because then `X_+,X_-=N(1+o(1))`.

The decisive failure is outer weighting: the theorem sums the AP discrepancy over `q` without arbitrary `lambda_q` (only the stated congruence restriction on `q`).  Proposition `TypeII` (lines 582-604) has arbitrary divisor-bounded `alpha_m,beta_n`, but these multiply a product `mn` *inside the prime-variable convolution*.  They are not coefficients on `q`.  No theorem statement found supplies the actual whole-complement weight `H_alpha(q)`.

### Runbo Li

Theorem 1.1 (local text lines 214-227) was checked directly:

- `Q1^2 Q2 < x^(1-epsilon)`;
- `Q1^7 Q2^12 < x^(4-epsilon)`;
- divisor-bounded separated modulus weights `lambda_1(q1)lambda_2(q2)`;
- **for any fixed nonzero integer `a`**.

Theorem 5.5 (lines 7716-7752) similarly has three separated divisor-bounded modulus weights and again says fixed nonzero `a`.  The paper states that this trilinear construction extends the modulus exponent to `17/32` (lines 7847-7848).  Consequently the geometry/weight technology is real, but it is not a uniform-growing-residue theorem for `a=N`.

### Wright

Corollary 1.1.5 (source lines 128-148) was checked:

- absolute sum over `q` of an unbalanced convolution discrepancy;
- cases (i),(ii) require `1<=|a|<=X/12`;
- case (iii) requires a tiny power of `X`.

Theorem `dispthm` (lines 166-179) allows `1<=|a|<=X/3`.  In the G141 transport the only common representative over all moduli is `N`, while the prime-variable endpoint/scale is at most comparable with `N`; therefore the literal residue bound fails.  A modulus-dependent reduced representative would not be the same theorem.

## Weight insertion audit

A possible false negative was checked: Maynard/BV do not display arbitrary modulus weights.  However they sum **absolute** discrepancies, so the actual divisor-sized weight can be inserted by a standard truncation.

- Low-divisor moduli `tau(m)<=L^K`: pay `L^{K+1}` and request a stronger theorem error.
- High-divisor moduli: use a fixed moment `sum tau(m)^s << M L^{C_s}`, Markov/Holder, and a trivial/Brun-Titchmarsh AP bound.  Choose `K` after `s`.

This works because the theorem error is arbitrary `log^{-A}`.  It does not repair ABL's signed outer sum.

## Endpoint audit

The exact interval is `[X_-,X_+)=[N-2M,N-M)`.  Every cumulative theorem must be run at both endpoints.  In all theorem-sized whole-complement ranges, `M=o(N)`, so both endpoints are `N(1+o(1))`; Maynard's residue is unrestricted and ABL's `|a1|<=X^(1+delta)` condition remains legal.

The difference of two long-interval errors is still `O(N/log^A N)`, not `O(M/log^A N)`.  Strong arbitrary-`A` theorems nevertheless beat the parent route's absolute `N/log N` / `N/log^2 N` margins.  Maynard's weak theorem does not: after converting from `pi` to `Lambda`, its fixed second error term is about `N(loglog N)^2/log N`.

## Smallest theorem-interface residual derivation

For Maynard AlmostUniform, write the parameter exponents as in its theorem.  Since `Q2>X^(40delta)`,

`Q1 Q3 = X^(1/2+delta)/Q2 < X^(1/2-39delta)`.

Also the theorem's other inequalities give pair products strictly smaller in exponent.  A semiprime `m=p ell` represented as `q1 q2 q3` has one factor equal to `1`, so any such tuple has product bounded by one of those pair-products.  Therefore a semiprime of root-log size `X^(1/2)/L^B` cannot lie in the strong three-factor set for fixed `delta>0` and large `X`. It also cannot lie in the Polymath smooth set because its large prime factor is `X^(1/2-o(1))`.

For Maynard WeakEquidistribution, if `p=X^o(1)` and `ell=X^(1/2-o(1))`, no ordering of the two semiprime factors fits simultaneously into the `1/10` and `2/5` factor caps.  Thus the residual begins immediately beyond the BV cutoff, not at a fixed power beyond `1/2`.

## Normalization audit: why the partial escape is analytically redundant in the live range

The most important hostile check was not a theorem hypothesis but the absolute size of a whole-complement shell.  From

`|lambda_alpha(m)| <= tau(m)L` and `Lambda(N-m)<=L`,

`sum_{m~M}|lambda_alpha(m)Lambda(N-m)| <= L^2 sum_{m~M}tau(m) << M L^3`.

Therefore every `M<=N/L^6` shell is already `O(N/L^3)`, below the conservative `N/L^2` cell margin.  The sum over all dyadic shells below that threshold is still of the same order because the geometric shell sizes sum to their largest member.

This means that all root-scale and fixed-power-beyond-root whole-complement sectors discussed in the modern AP theorems are quantitatively harmless even before applying those theorems.  The nontrivial shells begin only when `M>N/L^6`, i.e. `m=N^(1-o(1))`.  No audited theorem has a modulus level remotely near that.

This normalization check is why RESULT distinguishes the "smallest theorem-interface residual" from the "smallest project-relevant residual".

## Claims deliberately not made

- No claim that the whole physical shell equals only an AP discrepancy; a weighted main term remains and must match the centered parent route separately.
- No claim that Maynard's weak two-factor theorem meets the live error margin.
- No use of Runbo's fixed-residue theorem with `a=N`.
- No use of ABL Type II coefficients as if they were modulus weights.
- No use of Wright with a modulus-dependent reduced representative of `N`.
- No claim that a proper factor of `m` is the promoted whole complement.
- No claim that the root-edge semiprime residual is itself quantitatively hard; it is only the first theorem-interface gap and is trivially small in the parent normalization.
- No Goldbach proof claim.

## Final RESULT hash

After the hostile review and ASCII/UTF-8 normalization, `RESULT.md` was frozen and hashed directly from disk with PowerShell `Get-FileHash -Algorithm SHA256`:

`6F174E6226A5F14691C44F82295E60CBC56CF2E8282520E9ABB4BA55DC114BFF`

Durable completion reference: `sha256:6F174E6226A5F14691C44F82295E60CBC56CF2E8282520E9ABB4BA55DC114BFF`.  `RESULT.md` is not modified after this point.

## Durable LWS completion receipt

Executed from `D:/Documents/tools/localshell-web-supervisor` with `PYTHONPATH=src`:

`python -m lws child-complete goldbach-g141-260829 --completion-ref sha256:6F174E6226A5F14691C44F82295E60CBC56CF2E8282520E9ABB4BA55DC114BFF --json`

LWS returned: durable task status `completed`, generation `1`, protocol revision `4`, legacy task state `COMPLETED`, with the exact completion reference above.
