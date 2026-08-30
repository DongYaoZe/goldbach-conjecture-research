# G478 TRACE — subpower lift-twist compression inside near-primitive M2

Date: 2026-08-30  
Durable child: `goldbach-g478-260830`  
Logical session: `s_65c6058c31e79fd21326757b`

## 0. Protocol and scope

Read independently:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G478.md`, SHA-256 `59b71efef8dc27be0121507547b9f853fd1d8f1d47b928f9112b5a1dc11a882d`.
- Route194, SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`.
- G448 RESULT, SHA-256 `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`.
- G450 RESULT, SHA-256 `84a0760370fdabe80361f65775894b81fe0a09b94597c1f298c842cafea6e548`.

Primary-source checks:

- D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2. Local text SHA-256 `fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`. The introduction prints the standard Burgess bound
  \[
  \sum_{M<n\le M+T}\chi(n)
  \ll_{\varepsilon,k}
  T^{1-1/k}r^{(k+1)/(4k^2)+\varepsilon}
  \]
  for nonprincipal characters, with arbitrary fixed `k>=2` when the modulus is cube-free (or `k<=3` in general). The mean-value theorem in the same source requires a fixed positive-power lower length `T>=r^{1/(2k)+epsilon}` in the relevant cases.
- Robert C. Vaughan, *Math 571 Chapter 5: The Large Sieve* (2025), Theorem 4. Local text SHA-256 `35d4afb3260b4b1ea8134b62c3d45f8cf137d419d1908288cc47d5f3ce9ff91d`. It states the primitive-character multiplicative large sieve with weight `q/phi(q)` and conductor term `N+Q^2`.

No H5 theorem is transferred into M2. Fixed adversarial `N` is retained. No target average is introduced. No Lean/lake and no push.

## 1. Starting point from Route194/G448

Balanced residual-free M2 has
\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
U=P_1P_2=N^\beta=QH.
\]
In Q-scale,
\[
H=Q^{2\beta-1},\qquad U=Q^{2\beta}.
\]

After exact conductor decomposition, write the squarefree modulus as
\[
q=rs,
\]
where `r` is the primitive conductor and `s` is the lift quotient. On the primitive numerator layer,
\[
\mu(q)\tau_q(\chi;A)
=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*),
\]
so the lift coefficient is `chi*(s)/phi(s)`, not `mu(s)chi*(s)/phi(s)`.

A dyadic lift/conductor block has
\[
s\asymp S,\qquad r\asymp R_c:=Q/S.
\]
G448 already proved, in its first regime `S<=Q^(1-beta)`, the triangle-over-lifts estimate
\[
\mathfrak G(S)
\ll Q^2H S^{-3/2}N^{o(1)}.
\]
G478 asks whether summing the lift twists before Cauchy yields additional cancellation.

## 2. Pull the subpower lift inside the h-polynomial

For fixed `r` and primitive `chi=chi* mod r`, the exact lift-dependent h-sum is
\[
H_\chi^{(s)}
=\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)},
\]
with normalized smooth coefficients `a_h` of polylogarithmic size/variation.

For `S<=Q^(1-beta-epsilon)` (and hence in particular for every subpower `S=Q^o(1)`), one has
\[
S<P_i\asymp Q^\beta.
\]
Thus no prime in either `P_i` box can divide `s`, and therefore the exact prime-polynomial restrictions are independent of `s`:
\[
P_{i,\chi}^{(s)}=P_{i,\chi}.
\]
This is crucial: all nontrivial lift dependence is contained in `chi(s)/phi(s)` and `H_chi^(s)`.

For a bounded dyadic localizer `W_r(s)` encoding `rs~Q`, define
\[
\boxed{
L_{r,\chi}(S)
:=\sum_{s\asymp S\atop s\text{ squarefree},\ (s,r)=1}
\frac{W_r(s)\chi(s)}{\phi(s)}H_\chi^{(s)}.
}
\tag{T2.1}
\]
Expanding the h-sum gives
\[
L_{r,\chi}(S)
=\sum_{s\asymp S}\sum_{h\asymp H\atop(s,h)=1}
\frac{W_r(s)a_h}{\phi(s)}\chi(s)\overline{\chi(h)},
\tag{T2.2}
\]
with `(sh,r)=1` automatically enforced by Dirichlet-character zero extension plus `(s,r)=1`.

## 3. Exact lift-twist orthogonality: the energy is purely diagonal

Sum (T2.2) over all characters modulo fixed `r`; the primitive subset is bounded by this positive all-character energy. Orthogonality gives
\[
\sum_{\chi\bmod r}|L_{r,\chi}(S)|^2
=\phi(r)
\sum_{s_1,h_1,s_2,h_2}
\frac{W_r(s_1)\overline{W_r(s_2)}a_{h_1}\overline{a_{h_2}}}
{\phi(s_1)\phi(s_2)}
1_{s_1h_2\equiv s_2h_1\ (r)},
\tag{T3.1}
\]
where every pair satisfies `(s_i,h_i)=1`.

On dyadic supports there is an absolute constant `C0` with
\[
|s_1h_2-s_2h_1|\le C_0SH.
\]
If
\[
C_0SH<R_c,
\tag{T3.2}
\]
then the congruence is a literal integer equality
\[
s_1h_2=s_2h_1.
\]
But both fractions `s_i/h_i` are reduced because `(s_i,h_i)=1`; equality of reduced positive fractions forces
\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\tag{T3.3}
\]
Thus the character energy is purely diagonal.

Since `R_c=Q/S`, condition (T3.2) is
\[
C_0S^2H<Q.
\tag{T3.4}
\]
At power scale the boundary is exactly
\[
S=Q^{1-\beta},
\]
because
\[
S^2H=Q^{2(1-\beta)}Q^{2\beta-1}=Q.
\]
Hence every strict G448 first-regime block, and a fortiori every subpower lift block, has the diagonal property with fixed margin.

### The retained `(h,s)=1` is essential

This condition is not a nuisance to discard. It is exactly what makes the fractions `s/h` reduced. Without it, nontrivial scalar multiples can satisfy `s_1h_2=s_2h_1`, and the pure diagonal statement fails. The finite checker records an explicit example.

## 4. Exact inverse-phi square mass

The diagonal energy contains
\[
\sum_{s\asymp S}\frac1{\phi(s)^2}.
\]
A self-contained mean-value argument gives
\[
\boxed{
\sum_{s\asymp S}\frac1{\phi(s)^2}\ll S^{-1}.
}
\tag{T4.1}
\]
Indeed, put
\[
g(n)=\left(\frac n{\phi(n)}\right)^2.
\]
The multiplicative local factor satisfies
\[
g(p)=1+a_p,\qquad a_p=\frac{2p-1}{(p-1)^2}=O(1/p).
\]
Expanding `g(n)=sum_{d|n}a(d)` with multiplicative `a`, one has
\[
\sum_d\frac{|a(d)|}{d}<\infty
\]
because `a_p/p=O(1/p^2)`. Therefore
\[
\sum_{n\le X}g(n)\ll X.
\]
On `s~S`, `1/phi(s)^2=g(s)/s^2`, proving (T4.1).

Consequently, after normalizing the fixed Route125 logarithms into an external `L^C`,
\[
\sum_{\chi\bmod r}|L_{r,\chi}(S)|^2
\ll \phi(r)\frac HS L^C.
\tag{T4.2}
\]
Multiplying by the exact large-sieve weight and summing `r~R_c`,
\[
\boxed{
\sum_{r\asymp R_c}\frac r{\phi(r)}
\sum_{\chi\bmod r}^{*}|L_{r,\chi}(S)|^2
\ll R_c^2\frac HS L^C.
}
\tag{T4.3}
\]
No `N^{o(1)}` divisor-function loss is needed in this lift energy.

## 5. Combine with the semiprime large sieve

Let
\[
D_\chi:=P_{1,\chi}P_{2,\chi}
=\sum_{n\asymp U}c_n\chi(n).
\]
Ordered prime factorization and normalized localizers give
\[
\sum_n|c_n|^2\ll U L^C.
\]
Vaughan's primitive multiplicative large sieve yields
\[
\sum_{r\asymp R_c}\frac r{\phi(r)}
\sum_{\chi\bmod r}^{*}|D_\chi|^2
\ll (R_c^2+U)U L^C.
\tag{T5.1}
\]
Hence, since `r~R_c`,
\[
\sum_{r\asymp R_c}\frac1{\phi(r)}
\sum_{\chi}^{*}|D_\chi|^2
\ll R_c^{-1}(R_c^2+U)U L^C.
\tag{T5.2}
\]

The exact Gauss coefficient satisfies `|tau_r(chi*)|=sqrt(r)`, so
\[
\frac{\sqrt r}{\phi(r)}
=\left(\frac r{\phi(r)}\right)^{1/2}
\left(\frac1{\phi(r)}\right)^{1/2}.
\]
Cauchy applied **after** the complete lift sum therefore gives
\[
\mathfrak G(S)
\ll
\left(R_c^2\frac HS\right)^{1/2}
\left(R_c^{-1}(R_c^2+U)U\right)^{1/2}L^C.
\tag{T5.3}
\]

In the same strict first regime,
\[
R_c^2\ge U
\iff S^2H\le Q,
\]
so
\[
\mathfrak G(S)
\ll R_c^{3/2}\sqrt{HU/S}\,L^C.
\]
Using `R_c=Q/S` and `U=QH`,
\[
\boxed{
\mathfrak G(S)
\ll Q^2H\,S^{-2}L^C.
}
\tag{T5.4}
\]

This is the main G478 gain. It improves G448's triangle-over-lifts factor `S^{-3/2}` to
\[
\boxed{S^{-2}}
\]
by monetizing the `chi(s)` twist before Cauchy.

No Pólya--Vinogradov or Burgess estimate is needed for the positive result.

## 6. Physical Route125 consequence: polylog compression

Restore the exact Poisson prefactor `H^{-1}`. Since `Q^2=N`, (T5.4) gives one physical block
\[
\boxed{
\mathcal B(S)
\ll N S^{-2}L^{C_*},
}
\tag{T6.1}
\]
where `C_*` is a fixed bookkeeping exponent covering the physical Route125 logarithm, smooth tensor norms and harmless fixed dyadic factors.

For any requested fixed `A>0`, choose fixed
\[
\boxed{B>\frac{A+C_*}{2}.}
\tag{T6.2}
\]
Then every dyadic lift block with
\[
S\ge L^B
\]
has size `O_A(NL^{-A})`, and summing the geometric `S^{-2}` tail preserves that scale. Therefore the entire near-primitive family may be reduced, at arbitrary logarithmic accuracy, to
\[
\boxed{1\le s\le (\log N)^B.}
\tag{T6.3}
\]
There are only `O((log N)^B)` literal lift values.

This is a genuine reduction from the qualitative `s=N^{o(1)}` wall of Route194 to a polylogarithmic twist family.

For a polynomial block `S=Q^delta` inside the strict first regime, G478 gives the stronger fixed-power gain
\[
\mathfrak G(S)\ll Q^2H Q^{-2\delta}L^C,
\]
versus G448's `Q^{-3delta/2}` in that regime. Route194 already deletes such blocks, so the strategic value is chiefly the logarithmic compression.

## 7. Why pointwise character-sum tools do not reduce polylog lifts to finitely many

After (T6.3),
\[
S\le L^B,
\qquad
r=Q L^{-O(1)}.
\]
Thus `S=r^{o(1)}`.

### Burgess

Heath-Brown's source prints, for cube-free modulus `r` and fixed integer `k>=2`,
\[
\sum_{M<n\le M+T}\chi(n)
\ll T^{1-1/k}r^{(k+1)/(4k^2)+\varepsilon}.
\]
Relative to the trivial size `T`, this is nontrivial only when
\[
\boxed{
\frac{\log T}{\log r}>rac{k+1}{4k}+O(\varepsilon),
}
\tag{T7.1}
\]
and `(k+1)/(4k)>1/4`. The residual lift length has `log T/log r=o(1)`, so no fixed `k` is source-legally nontrivial. Heath-Brown's mean-value theorem likewise requires a fixed positive-power length `T>=r^{1/(2k)+epsilon}`, which a polylog interval does not satisfy.

The arithmetic weight `1/phi(s)` and the exact `(h,s)=1` dependence do not improve the theorem interface: after standard divisor expansion they lead to character intervals no longer than the original `S`.

### Pólya--Vinogradov

The classical scale `sqrt(r) log r` is vastly larger than the trivial polylog lift length, so it cannot improve a pointwise polylog lift sum.

### Pretentious refinements

No pretentious character-sum theorem is imported positively. Any further uniform compression would need a theorem that controls primitive characters on polylogarithmic intervals with the exact `1/phi(s)` twist and the retained h-coprimality, including all exceptional/pretentious characters. Such a result is not among the audited inputs. This is a bounded interface statement, not a literature impossibility theorem.

## 8. Endpoint / no-free-lunch ledger

- `s=1`: (T5.4) has no asymptotic gain and the expression is exactly the primitive Route194 joint Gauss moment. This face remains indispensable.
- fixed `s=2,3,...`: the `S^{-2}` factor is only a constant; no logarithmic or fixed-power deletion follows.
- `S->infinity` slowly: the gain is real. At `S=(log N)^B` it gives `(log N)^(-2B)` before bookkeeping.
- `S=Q^(1-beta)`: `S^2H=Q`; the strict CRT-to-literal-equality argument loses its margin at the theorem boundary. G478 claims the new estimate only with strict margin (all subpower blocks are far inside). G448's original piecewise conductor theorem remains available at and beyond the transition.
- the exact `s`-dependent h-coprimality is preserved throughout and is actually what forces pure diagonal lift energy.
- the Goldbach target `N` appears only through the inherited unit phase `overline{chi(N)}` in this estimate. No average over targets occurs.

## 9. Successor theorem target after G478

A future near-primitive theorem no longer needs to handle an arbitrary `N^{o(1)}` lift range. For every desired logarithmic accuracy it suffices to handle the exact finite/polylog twist family
\[
1\le s\le L^B
\]
uniformly, including
\[
\frac{\chi^*(s)}{\phi(s)},
\qquad
(h,s)=1,
\]
and, most importantly, the primitive face `s=1`.

A fixed positive-power theorem for the primitive joint Gauss moment which is stable under these polylog twists would still close the balanced residual-free M2 component when combined with Route194/G478. G478 does not prove that theorem.

## 10. Exact checker

`outputs/G478/checker.py` verifies:

- the Q-scale identity tying `S^2H=Q` to the G448 first-regime boundary;
- the algebraic `Q^2 H S^-2` gain;
- a finite exact CRT-to-literal-diagonal sample under retained `(s,h)=1`;
- an explicit failure of diagonal uniqueness when coprimality is removed;
- the fixed-k Burgess nontriviality threshold `>1/4`;
- the polylog tail inequality.

`checker.txt` ends with `ALL G478 EXACT CHECKS PASSED`.

## 11. Classification

- exact conductor starting identity / lift coefficient `chi(s)/phi(s)`: **hostile-certified project input (Route194/G448)**;
- lift-before-Cauchy reorganization: **exact algebra**;
- pure-diagonal lift×h character energy under `S^2H<<Q`: **proved lemma**;
- inverse-phi square mass `sum 1/phi(s)^2 << 1/S`: **proved lemma**;
- semiprime multiplicative large sieve: **primary-source literature**;
- improved block estimate `Q^2 H S^-2 L^C`: **proved component theorem**;
- arbitrary-log compression to `s<=log^B N`: **proved consequence**;
- pointwise Burgess/PV deletion of residual polylog lifts: **NO, source ranges miss**;
- finite fixed lift family automatically negligible: **NO**;
- primitive `s=1` face removed: **NO**;
- complete M2 deletion: **NO**;
- Goldbach conjecture: **OPEN**.

Goldbach remains OPEN.
