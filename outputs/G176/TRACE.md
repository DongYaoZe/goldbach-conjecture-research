# G176 TRACE — SSW squarefree/smooth Kloosterman input versus Route089

Date: 2026-08-29  
Durable child: `goldbach-g176-260829`  
Logical session: `s_6cab27d630dd791ab2dca6a8`  
Active run: `r_57cd969f7ee595c81b7faba4`

## 0. Session, isolation, protocol

A NEW Local Shell MCP logical session was started in Goal mode and bound to the requested durable child with

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g176-260829 --session-id s_6cab27d630dd791ab2dca6a8`.

The bind returned

`goldbach-g176-260829 session=s_6cab27d630dd791ab2dca6a8`.

Constraints observed:

- all project writes are confined to `outputs/G176/`;
- only `TRACE.md` and `RESULT.md` were created there;
- no Lean/lake command was used;
- no push/reset/rebase/clean was used;
- no shared `audit/ACTIVITY.jsonl` write was made because the child packet's `outputs/G176`-only rule is stricter;
- all parent routes and prior child outputs were read only.

## 1. Required inputs read

### Protocol and task

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G176.md`

Final task hash before writing:

`1f340f9f9015ed4712ddf3a43dff88fdb38433909a77d1db3c393d98611cdf01`

### Required parent routes

- Route088: `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
  - final hash `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`
- Route089: `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`
  - final hash `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`
- Route090: `synthesis/PARENT_ROUTE_090_high_high_short_factor_second_moment_target.md`
  - final hash `7a01b322984d3dd808ff9b10e51e7f050031274813b412c5ed9716b9a79f0f2b`
- Route093: `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
  - final hash `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`

### Required hostile audits G165–G169

Both `RESULT.md` and `TRACE.md` were read for all five children.

Final RESULT hashes:

- G165 `0e2fbb98d9d68c30717f7733e2b21c1abcbef8c1740048052b090d91a420f89b`
- G166 `e184e4e9eb8daac6855a0fe6b82b9f124233b9b72ac03616fb971ce163249354`
- G167 `08b85fdca345df4623a34fb1f8c5277822b6f23ce23b4a92d480b608c5e6bf74`
- G168 `1e9c7cd4af179a5a2685fa75aafed42f52fee3ac536ad3b349f38fabe040ec77`
- G169 `609be6eff28b0e6ba3056bf9b2b75dba28d99ea7a5101ab34607059db59ab92a`

Key inherited facts retained rather than reproved from slogans:

1. G165/G166 certify Route088's smooth fixed-share Poisson -> Bettin–Chandee off-zero lemma, after explicit amplitude separation and the short-`H` repair.
2. Exact fixed-`g` phase:
   `e((N/g) h bar(c0)/a0)` with `a=g a0`, `c=g c0`, `g|N`, and `g,a0,c0` pairwise coprime on nonzero Möbius support.
3. Natural frequency in the fixed-share interior:
   `H_g ~ AC/(gN)`.
4. Route088 `g=1` exponents:
   `E1=3/20+7(alpha+gamma)/10+max(alpha,gamma)/4`,
   `E2=7(alpha+gamma)/8+max(alpha,gamma)/8`.
   On `alpha=gamma=t`, the binding direct BC threshold is `t<17/33`.
5. G167/G168: the first standard Cauchy/completion after the pre-Cauchy reciprocal phase produces the varying product modulus `q=lcm(a1,a2)`, generically `q~A^2`; current fixed-modulus Kloosterman-sum technology loses the normalization needed for the high-high box.
6. G169: Route090 needs diagonal-order second moment, effectively a full `1/T` relative saving in a power-length lattice; logarithmic averaged Chowla/Elliott savings do not suffice.
7. Route093: only complete smooth two-Möbius shells are currently certified for zero-mode deletion; arithmetic subsectors are not.

## 2. Primary SSW source actually read

Primary publication:

Xuancheng Shao, Igor E. Shparlinski, Laurence P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, Bulletin of the Australian Mathematical Society 113 (2026), 404–416, DOI `10.1017/S0004972725100609`.

Publication metadata verified from Cambridge Core:

- published online 20 November 2025;
- Volume 113, Issue 3, June 2026, pp. 404–416;
- open access.

Primary full text was read through Cambridge Core. The arXiv HTML `2411.12113v1`, dated 18 November 2024, was also read in full. The arXiv v1 has older theorem numbering and a less general smooth formulation; the **published Cambridge version** is used as theorem authority for G176.

Browser session used for the primary read:

`203c935eeea246bbb654db1483ccaedb`.

The published HTML's displayed equations were also inspected from the raw Cambridge HTML so that suppressed math in the browser text snapshot was not guessed.

## 3. Exact SSW statements audited

### 3.1 Published Theorem 2.1

For prime `p`, normalized `s`-dimensional Kloosterman `K_{s,p}`, `s>=2`, even positive `ell`, and

`p^(1/2+2/ell) <= X <= p`,

with

`Q_{s,p}(X)=sum_{n<=X} |mu(n)| K_{s,p}(n)`,

SSW prove

`|Q_{s,p}(X)| <= X^(1/2) p^(1/4)
 (p^(1/2+2/ell)/X)^(1/(2(4ell-3))) p^o(1)`.

At `X=p`, choosing `ell=8` gives

`p^(3/4-1/232+o(1))`.

The proof uses the exact identity

`|mu(n)|=sum_{d^2|n} mu(d)`

and then Lemma 3.3 on Kloosterman sums.

### 3.2 Published Theorem 2.2

Let `K` be a nonexceptional bounded-conductor isotypic trace function modulo **prime** `p`. For `X>=p^(1/2)` and `y>=log X`, define

`R_K(X,y)=sum_{n<=X, P(n)<=y} K(n)`.

Then

`|R_K(X,y)| <= Psi(X,y) y^(1/2) p^beta X^(-gamma+o(1))`,

where, with smooth saddle point `alpha_s=alpha(X,y)`,

`beta=1/(4(1+alpha_s))`,

`gamma=alpha_s^2/(2(1+alpha_s))`.

If `y=X^o(1)` and `log y/loglog X -> infinity`, then `alpha_s=1+o(1)` and the scale is

`Psi(X,y) p^(1/8) X^(-1/4+o(1))`.

### 3.3 Published Lemmas 3.1 and 3.2

For a nonexceptional trace `K` modulo prime `p`, there is a bounded exceptional dilation set `E_F`. The complete product correlation has square-root cancellation, and completion gives, for `Klen<=p`,

`sum_{n<=Klen} K(dn) K(en) << p^(1/2) log p`

uniformly when the dilation ratio avoids `E_F`.

The published source separately records the Pólya–Vinogradov-type incomplete bound

`sum_{n<=Klen} K_{s,p}(dn) << p^(1/2) log p`

for Kloosterman values.

### 3.4 Published Lemma 3.3

For fixed nonzero integer `r`, even `ell`, prime `p`, `D,X<=p`, `X>2p^(1/ell)`, intervals `N_d subset [1,X]`, and bounded arbitrary weights `alpha_d`, SSW prove a Type-I estimate for

`sum_{d<=D} sum_{n in N_d} alpha_d K_{s,p}(d^r n)`.

The bound is

`D X (X^(-1)+p^(1+1/ell)/(D X^2))^(1/(2ell)) p^o(1)`.

The paper explicitly says this ingredient is only known in the required form for Kloosterman sums and is why Theorem 2.1 is not extended to arbitrary trace functions.

## 4. First hostile check: the title does not mean squarefree modulus

This is the main semantic trap.

SSW fix one prime `p` throughout each theorem application. Their squarefree/smooth variable is the **parameter `n` inside `K_{s,p}(n)` or `K(n)`**.

Route088 has

`e((N/g)h bar(c0)/a0)`.

Here `a0` is the denominator/modulus. It is squarefree because `mu(a)!=0`; `c0` is also squarefree and appears inside an inverse modulo `a0`.

Therefore the bare observation

“Route modulus is squarefree, so SSW squarefree theorem applies”

is false. It reverses the theorem's modulus and argument roles.

## 5. Direct pre-Cauchy phase versus Theorem 2.1

For one fixed `g`, suppress smooth separated amplitudes and logarithms. The nonzero piece has schematic shape

`E_g=(gD/A) sum_{a0~A/g} mu(a0)
              sum_{c0~C/g} mu(c0)
              sum_{h~H_g} nu_h
              e_{a0}((N/g)h bar(c0))`.

### 5.1 Composite modulus mismatch

SSW Theorem 2.1 requires one prime `p`. Generic `a0` is squarefree composite and varies over `~A/g` values. There is no theorem in SSW averaging over these moduli.

### 5.2 Function mismatch even when `a0=p` is prime

For fixed prime denominator `p`, the function of `c0` is

`c0 -> e_p(k bar(c0))`.

This is a rational exponential trace function, not the normalized Kloosterman value `K_{s,p}(c0)`. Theorem 2.1's extra power improvement uses Kloosterman-specific Lemma 3.3 and the paper explicitly declines to state that improvement for general trace functions.

### 5.3 Sign mismatch

The Route coefficient is `mu(c0)`, while SSW squarefree averaging is weighted by `|mu(c0)|`.

The inequality

`|sum mu(c) K(c)| <= |sum |mu(c)| K(c)|`

is false in general; oscillatory sums are not monotone under changing signs. Triangle inequality would instead lose all trace cancellation.

Thus Theorem 2.1 cannot be spent pre-Cauchy.

## 6. Finite Fourier completion does not repair Theorem 2.1

For fixed prime `p`, the standard finite Fourier identity converts

`e_p(k bar(c))`

into a Fourier superposition of classical Kloosterman sums. G168 already identified the corresponding coefficient

`A_p(m)=sum_{c~C} mu(c)w(c)e_p(-mc)`.

This coefficient has full Parseval energy:

`sum_m |A_p(m)|^2 ~ p C`

on a nondegenerate interval.

SSW Theorem 2.1 would require an unweighted squarefree argument sum `|mu(m)|K_{s,p}(m)`. It provides no estimate with the arbitrary coefficient `A_p(m)`, and `A_p(m)` is not supported only on squarefree `m`.

Similarly, Lemma 3.3 only permits arbitrary weights on its outer `d` variable; its inner `n` interval is unweighted. The completed Route coefficient does not factor into that theorem interface.

Conclusion: Fourier completion moves the reciprocal phase into Kloosterman sums but moves the Möbius sequence into exactly the arbitrary Fourier coefficient that SSW does not control.

## 7. Legal squarefree-support use after Cauchy

This was the strongest way to make `|mu|` appear without an illegal sign replacement.

For fixed modulus `q`, define

`T_q=sum_{c~C0} mu(c) sum_{h~H} nu_h e_q(k_h bar(c))`.

Cauchy in `c` gives a positive square and turns the support weight into `mu(c)^2=|mu(c)|`.

### 7.1 Squarefree reciprocal-trace estimate

For `(k,q)=1`, use

`|mu(c)|=sum_{d^2|c} mu(d)`.

For small `d`, the inner incomplete reciprocal exponential sum is bounded by completion and the classical Kloosterman Weil bound by `q^(1/2+o(1))`; for large `d`, use the trivial length `C0/d^2`.

Balancing at `D0~C0^(1/2)q^(-1/4)` gives

`sum_{c<=C0} |mu(c)|e_q(k bar(c))
 << C0^(1/2) q^(1/4+o(1))`

for `C0>=q^(1/2+epsilon)`.

For squarefree composite `q`, CRT gives the same power, with `q^o(1)` divisor factors.

This is the analogue of SSW's basic `(1.5)` trace-function bound, now specialized to the exact reciprocal trace.

### 7.2 Cauchy normalization

Expanding the `h`-square and bounding nonzero differences by the preceding estimate gives

`|T_q| << C0 H^(1/2) + C0^(3/4)H q^(1/8+o(1))`.

The first term is the theorem-facing Cauchy diagonal. SSW supplies no cancellation mechanism against it.

For Route088 `g=1`, summing `q=a0~A` and restoring `D/A` gives

first term:

`(D/A)*A*C*H^(1/2)=N H^(1/2)`

because `CD~N`, and

`H=AC/N`.

Hence

`N H^(1/2)=N(AC/N)^(1/2)`.

For every genuine post-root power box `AC=N^(1+delta)` this is

`N^(1+delta/2)`.

Therefore the legal Cauchy route that exposes the positive squarefree indicator is unusable for `o(N/log N)` beyond root, independently of any improvement in the off-diagonal term.

This is an important negative certificate: **keeping the Möbius sign blocks Theorem 2.1; removing it legally by Cauchy creates a fatal high-high diagonal.**

## 8. Post-Cauchy G167 modulus audit

G167's standard dispersion, after Cauchy in a long Möbius variable, produces

`q=lcm(a1,a2)`.

Since `a1,a2` are squarefree, `q` is squarefree. Generic `q~A^2`.

Completion yields Kloosterman sums `S(k,NK;q)` with **modulus `q`**.

SSW does not estimate sums over squarefree moduli `q`; it fixes prime modulus and averages squarefree arguments. CRT factorization of `S(k,NK;q)` produces prime-modulus local factors whose primes vary with `q`; the remaining factors are coupled to the same arguments. There is no SSW theorem averaging this product-modulus family or preserving the outer Möbius signs.

Thus none of G167/G168's `A^2` family-size, sparse-index, or outer-square-root losses disappears.

## 9. The actual positive attachment: published smooth trace proof

The smooth theorem has the right *kind* of phase after one crucial specialization.

### 9.1 Reciprocal phase is an exact bounded-conductor trace

For prime `p` and nonzero `k mod p`,

`K(x)=e_p(k bar(x))`

is a rational exponential trace of bounded conductor.

Its dilation correlation can be checked directly, without relying on a black-box classification. For `d!=1`,

`K(x) overline(K(dx))=e_p(k(1-d^(-1))bar(x))`.

Adding an additive Fourier twist gives a classical Kloosterman sum. Thus the complete correlation is `O(p^(1/2))`; when the Fourier twist is zero it is even a Ramanujan-type sum. The only true degenerate dilation is `d=1`.

So the exact Route reciprocal phase satisfies the correlation input behind the published Theorem 2.2.

### 9.2 Möbius-weighted smooth variant

SSW Theorem 2.2 is printed without `mu(n)`. However its proof can be rerun for

`sum_{n<=X, P(n)<=y} mu(n) K(n)`.

Reason:

1. `mu(n)=0` unless `n` is squarefree.
2. In SSW's canonical smooth factorization `n=ell*m`, the surviving squarefree terms have `(ell,m)=1`, hence
   `mu(n)=mu(ell)mu(m)`.
3. The proof applies Cauchy in `ell`; `mu(ell)` disappears after squaring.
4. After expansion, `mu(m1)mu(m2)` is independent of the correlation variable `ell` and has modulus at most one, so it is discarded when absolute values are taken.
5. Restricting to squarefree smooth `ell,m` only decreases the positive counting functions used in the proof.

Therefore the published smooth proof yields the same upper bound for the signed Möbius-smooth trace. This is a derived lemma, not a verbatim literature statement.

## 10. Extension of that proof to Route's squarefree composite modulus

The published theorem fixes prime modulus. For the **special reciprocal trace** the proof can be extended to squarefree composite modulus because every complete correlation is classical.

Let `q` be squarefree and `(k,q)=1`. For units `x`, define

`K_q(x)=e_q(k bar(x))`.

The complete additive correlation is

`S(r,B;q)=sum_{x mod q,(x,q)=1} e_q(rx+B bar(x))`.

CRT plus prime Weil gives

`|S(r,B;q)| << q^(1/2+o(1))(B,q)^(1/2)`.

In SSW's smooth off-diagonal, after the same factorization, `B` is a unit times

`bar(m1)-bar(m2)`,

so

`(B,q)=(m1-m2,q)`.

The apparent composite-modulus gcd loss is harmless **after the pair sum actually present in the proof**. For an interval of length `M`,

`sum_{m1!=m2<=M}(m1-m2,q)^(1/2)`

is bounded by

`sum_{d|q,d<=M} d^(1/2) * O(M^2/d)`

`<< M^2 sum_{d|q} d^(-1/2)`

`= M^2 q^o(1)`.

The last product is subpower for squarefree `q`.

Therefore the `q^(1/2)` off-diagonal input used by SSW survives at Route's squarefree composite modulus with only `q^o(1)` loss. The diagonal is unchanged. This proves the special composite-modulus extension needed here; it does **not** assert that SSW's general sheaf theorem holds for arbitrary composite moduli.

## 11. Nonprimitive phase factors

Route does not guarantee `(a0,(N/g)h)=1`.

For a squarefree `a0`, put

`r=(a0,(N/g)h)`, `q'=a0/r`.

Then the phase reduces exactly to effective modulus `q'`:

`e_{a0}((N/g)h bar(c0))
 = e_{q'}(((N/g)h/r) bar(c0))`.

Group `a0` by `r`. Since `r` divides `(N/g)h`, divisor sums over `r` cost only `N^o(1)`, while the number/size of remaining moduli decreases by powers of `r`. The `q'=1` states have only divisor-many denominators for each `h`; their trivial contribution after the Route prefactor is `<<(C/g)N^o(1)`, power-small in the high-high exponent range under consideration.

Thus nonprimitive theta/h factors do not destroy the restricted smooth result.

## 12. Exact Route088 normalization of the restricted smooth anatomy

Set

`A0=A/g`, `C0=C/g`, `H_g=AC/(gN)`.

Take `y=C0^o(1)` with `log y/loglog C0 -> infinity`. Then the saddle point tends to one and the signed smooth reciprocal estimate has scale

`C0^(3/4+o(1)) q^(1/8)`

for effective modulus `q<=A0`.

Ignoring only `N^o(1)` divisor/log factors, the dominant primitive contribution is

`(gD/A)`  [Poisson prefactor]

`* (A/g)` [number of reduced moduli]

`* H_g` [nonzero frequency family]

`* (C/g)^(3/4)(A/g)^(1/8)` [signed smooth trace estimate].

Because `D~N/C`,

`(gD/A)(A/g)H_g=A/g`.

Hence

`E_{g,smooth-c}
 << A^(9/8) C^(3/4) g^(-15/8) N^o(1)`.

The `g`-sum is absolutely harmless:

`sum_{g|N} g^(-15/8)=O(1)`

up to the inherited subpower bookkeeping.

The opposite Poisson orientation gives

`E_{g,smooth-a}
 << A^(3/4) C^(9/8) g^(-15/8) N^o(1)`.

This calculation was checked with exact rational arithmetic in Local Shell Python.

## 13. Post-BC exponent region

Write

`A=N^alpha`, `C=N^gamma`.

The two restricted smooth-anatomy inequalities are

`smooth c0: 9alpha/8+3gamma/4 < 1`,

`smooth a0: 3alpha/4+9gamma/8 < 1`.

On the symmetric line `alpha=gamma=t`, both become

`15t/8<1`,

so

`t<8/15`.

Direct Route088 BC is blocked by its first term at

`t=17/33`.

Therefore the new restricted post-BC interval is

`17/33<t<8/15`.

Exact width:

`8/15-17/33=1/55`.

Concrete witness `t=13/25=0.52`:

- Route088 BC first term:
  `3/20+(33/20)(13/25)=126/125>1`;
- Route088 BC second term:
  `(15/8)(13/25)=39/40`;
- SSW-derived smooth reciprocal anatomy:
  `39/40`.

So the derived smooth theorem effectively preserves the good BC second-term exponent while avoiding the bad BC first term on this restricted arithmetic family.

## 14. Why this is not a full Route089 box

The restriction

`P(c0)<=y`

(or its swapped version for `a0`) leaves the rough squarefree complement untouched. Taking `y=C0` would include all `c0`, but SSW's explicit `y^(1/2)` factor destroys the saving; the theorem is useful only for genuinely smooth arguments.

The published squarefree theorem cannot cover the complement because of the modulus/argument/function/sign mismatches already audited.

Therefore no union of the SSW statements checked here covers all squarefree `a0,c0` in a post-BC dyadic exponent box.

## 15. Route093 zero-mode bookkeeping

G176's positive estimate is an **off-zero** statement inherited from the Route088 Poisson coordinate.

Route093 currently certifies deletion only for complete smooth `a,c` shell weights with no arithmetic subsector restriction. The condition `P(c0)<=y` is an arithmetic anatomy restriction, so G176 does not use Route093 to declare its zero mode small.

Consequently the new anatomy may not be deleted from the centered minor as a whole on the basis of current certified bookkeeping. Its zero mode has to remain coupled to the complementary arithmetic states unless a separate partial-subsector zero-mode lemma is proved.

No claim about such a new zero-mode lemma is made in G176.

## 16. Route090 and fixed-target parity remain

The restricted smooth anatomy does not imply Route090's full target

`sum_{b~B,d~D}|M_{b,d}(N)|^2 << N log^C N`.

The nonsmooth complement still carries the four-Möbius linked-shift second moment from G169. Nothing in SSW supplies the missing full `1/T` saving there.

The fixed/small-`d` strips and the `d=1` centered atom are also untouched.

## 17. Hostile conclusion

I tried the following SSW interfaces:

1. direct Theorem 2.1 with the squarefree Route modulus;
2. prime-denominator specialization;
3. replacing `mu` by `|mu|`;
4. finite Fourier completion to Kloosterman sums;
5. Lemma 3.3 Type-I matching;
6. legal Cauchy to expose squarefree support;
7. the G167 product-modulus Kloosterman form;
8. published smooth trace-function Theorem 2.2;
9. the exact reciprocal trace at squarefree composite modulus;
10. nonprimitive phase factors and full `g|N` aggregation.

The first seven do **not** create a full post-BC box. The Cauchy route fails quantitatively at the exact restored diagonal `N sqrt(H)`.

The eighth through tenth do produce one restricted positive result: a `y`-smooth Möbius anatomy can be controlled pre-Cauchy at the reciprocal-phase level, with squarefree composite reduced moduli, yielding the off-zero symmetric collar

`17/33<t<8/15`.

This is a real local advance but not a complete Route089 deletion, not Route090 closure, and not a Goldbach proof.

## 18. Computation checks

Exact-rational Local Shell checks returned:

- `8/15-17/33 = 1/55`;
- at `t=13/25`, BC first exponent `126/125`;
- at `t=13/25`, derived smooth exponent `39/40`;
- fixed-`g` decay exponent `-15/8`.

A separate Cauchy normalization check gave, on the symmetric line:

- at `t=17/33`, full-squarefree Cauchy diagonal exponent `67/66>1`;
- the off-diagonal trace term there has exponent `85/88<1`;
- hence it is precisely the Cauchy diagonal, not the squarefree trace cancellation, that blocks post-root.

## 19. Files / commands discipline

No source file was downloaded into the Goldbach workspace. Primary literature was read through the Local Shell browser and in-memory HTTP inspection. Temporary Local Shell Python scripts were tool-state files outside the project workspace.

No Lean/lake command was run. No push was performed. No project file outside `outputs/G176/` was written.
