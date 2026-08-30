# G185 TRACE — independent Deng + BC phase-diagram audit

Date: 2026-08-30  
Durable child: `goldbach-g185-260830`  
Logical session: `s_1f8eecfa6fa3640ed2b8cad3`  
Active run: `r_22c434f4fbb0d60c2435f945`

## Scope / constraints

- Bound a fresh Goal-mode logical session to `goldbach-g185-260830`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G185.md` before analysis.
- Writes are confined to `outputs/G185/`.
- No Lean/lake command and no git push/reset/clean/rebase.
- Route095 algebra was treated as untrusted and rederived from the exact Route088 Poisson normalization.

## Project material read

Required routes/audits read directly:

- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
- `synthesis/PARENT_ROUTE_092_polylog_product_endpoint_removal_candidate.md`
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
- `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
- `synthesis/PARENT_ROUTE_095_direct_Deng_Mobius_reciprocal_wings_candidate.md`
- `outputs/G165/RESULT.md`, `outputs/G165/TRACE.md`
- `outputs/G166/RESULT.md`, `outputs/G166/TRACE.md`

For the requested independent zero-mode audit I also read Route091 and G170/G171 after first reconstructing the shell/cumulative distinction from the Euler product.

## Primary Deng 1999 source

Primary source inspected directly from Cambridge:

Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canadian Mathematical Bulletin 42 (1999), 285–290, DOI `10.4153/CMB-1999-034-8`.

A local child-owned copy was cached at `outputs/G185/sources/deng_1999.pdf` with SHA-256

`190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`.

The theorem on p. 285 states, for positive integers `a,q`, `(a,q)=1`, and

`1 <= q <= X/log^(3/4) X`,

uniformly

\[
\sum_{n\le X,(n,q)=1}\mu(n)e_q(a\bar n)
\ll X\,d(q)\left(q^{-1/2}\log^{5/2}X
+q^{1/5}X^{-1/5}\log^{13/5}X\right).
\]

The proof pages were also inspected. The theorem is genuinely arbitrary-modulus, but it is a primitive reciprocal numerator theorem. Smooth dyadic weights may be transferred by partial summation with no `N`-power loss.

---

## 1. Exact Route088 normalization with product-share parameter retained

Use the `d mod a_0` orientation. Put

\[
g=(a,c),\qquad a=ga_0,\quad c=gc_0,\quad N=gN_0.
\]

On nonzero Möbius support, `a,c` are squarefree, hence `g,a0,c0` are pairwise coprime and `(a0,c0)=1`. The exact congruence is

\[
d\equiv N_0\bar c_0\pmod{a_0},
\]

and the nonzero Poisson phase is

\[
e_{a_0}(N_0h\bar c_0).
\]

Write

\[
Q=A/g,\qquad X=C/g.
\]

For retained additive shares `ab~lambda N`, `cd~rho N`, Route092's simultaneous-support scale may be written, at the accuracy needed here,

\[
L_d\asymp \frac{P N}{C},\qquad P=\lambda\rho,
\]

with `P~1` in fixed-share boxes and `P>=log^{-O_K}N` after the fixed-polylog endpoint deletion. Thus

\[
H_g\asymp \frac{Q}{L_d}
\asymp \frac{AC}{gPN},
\qquad
\frac{\widehat F}{a_0}\text{ has natural size }\frac{L_d}{Q}.
\]

The key cancellation in the outer normalization is exact at scale level:

\[
\frac{L_d}{Q}\cdot (\#a_0\asymp Q)\cdot(H_g)
\asymp Q=\frac Ag.
\]

Therefore a pointwise reciprocal-sum theorem must still survive an outer factor equal to the modulus-family scale. The share factor `P` cancels at `N`-power accuracy; when `P>=log^{-O(1)}N` it only changes polylogarithms, block counts, and smooth-derivative constants.

The reflected `b mod c_0` orientation is identical with `(A,C)` interchanged.

---

## 2. Nonprimitive multiplier: exact reduction and a repair to Route095's sketch

For fixed `(g,h,a_0)` put

\[
k=N_0h,\qquad r=(k,a_0),\qquad a_0=rq.
\]

Because `a_0` is squarefree,

\[
(r,q)=1,\qquad (k/r,q)=1.
\]

Moreover, for `(c_0,a_0)=1`,

\[
\boxed{
e_{a_0}(k\bar c_0)=e_q((k/r)\bar c_0).
}
\]

Thus the numerator becomes primitive after exact modulus descent.

The remaining issue is not the phase; it is the extra condition `(c_0,r)=1`. Deng only inserts `(c_0,q)=1`. Route095's sentence “include-exclude over `e|r`, set `c_0=en`, then apply Deng” is not literally complete: after `c_0=en`, `mu(en)=mu(e)mu(n)` only when `(e,n)=1`, so an extra coprimality condition survives.

A clean exact repair uses the `r`-smooth semigroup

\[
\mathcal D(r)=\{d\ge1: p\mid d\Rightarrow p\mid r\}.
\]

For every integer `n`,

\[
\boxed{
\mu(n)1_{(n,r)=1}
=\sum_{\substack{d\mid n\\d\in\mathcal D(r)}}\mu(n/d).
}
\]

This is checked prime-by-prime: for `p|r` the local sum is `1` at exponent zero and `0` at every positive exponent; for `p\nmid r` it is the usual Möbius local factor.

Therefore the restricted reciprocal sum is an exact sum over `d in D(r)` of ordinary Deng-type Möbius sums of length `X/d`, with numerator multiplied by the invertible factor `bar d (mod q)`.

Choose

\[
Y=\frac{X}{q\log^2 N}.
\]

For `d<=Y`, Deng's range `q<=(X/d)/log^{3/4}(X/d)` holds with slack. The semigroup Euler products give, uniformly,

\[
\sum_{d\in\mathcal D(r)}d^{-1}=N^{o(1)},\qquad
\sum_{d\in\mathcal D(r)}d^{-4/5}=N^{o(1)}.
\]

Hence the main part has the same two Deng powers as the unrestricted sum.

For `d>Y`, use the trivial inner bound and Rankin:

\[
\sum_{\substack{d>Y\\d\in\mathcal D(r)}}\frac1d
\ll Y^{-\theta}
\prod_{p\mid r}(1-p^{-(1-\theta)})^{-1}
=Y^{-\theta}N^{o(1)}
\]

for every fixed `0<theta<1`. Thus the coprimality-transfer tail is

\[
\ll X^{1-\theta}q^\theta N^{o(1)}.
\]

This repair is needed for a theorem-level derivation, but it does not change the eventual fixed-power Deng polygon.

---

## 3. Restoring the `a_0` and `h` families

Still in the orientation where `A` is the modulus length and `C` is the Möbius summation length, let `Q=A/g`, `X=C/g`.

After modulus descent `q=Q/r`, Deng gives, up to `N^{o(1)}` and fixed polylogs,

\[
S_1\ll XQ^{-1/2}r^{1/2},
\]
\[
S_2\ll X^{4/5}Q^{1/5}r^{-1/5},
\]
plus the coprimality-transfer tail
\[
S_3\ll X^{1-\theta}Q^\theta r^{-\theta}.
\]

The positive power `r^{1/2}` in the first term is the dangerous multiplier. For fixed `h`, however,

\[
\sum_{a_0\asymp Q}(N_0h,a_0)^{1/2}
\ll Q\sum_{d\mid N_0h}d^{-1/2}
\ll QN^{o(1)}.
\]

Indeed, expand `r^{1/2}` over divisors of the gcd and count multiples of `d` in the dyadic `a_0` interval. The `+1` in that count is still `O(Q/d)` because every contributing `d<=2Q`.

Summing over `h<=H_g` and restoring the Poisson prefactor gives

\[
\boxed{
E_{g,1}\ll XQ^{1/2}N^{o(1)}
=CA^{1/2}g^{-3/2}N^{o(1)},
}
\]

\[
\boxed{
E_{g,2}\ll Q^{6/5}X^{4/5}N^{o(1)}
=A^{6/5}C^{4/5}g^{-2}N^{o(1)}.
}
\]

The repaired coprimality tail contributes

\[
\boxed{
E_{g,3}\ll Q^{1+\theta}X^{1-\theta}N^{o(1)}
=A^{1+\theta}C^{1-\theta}g^{-2}N^{o(1)}.
}
\]

Thus the `g|N` sum does not alter any `N` exponent: the two Deng terms have `g^{-3/2}` and `g^{-2}`, and the transfer tail has `g^{-2}`. Remaining divisor factors are `N^{o(1)}`.

When `H_g<1`, no fictitious sub-unit `h` interval is used: one returns to the smooth Fourier tail, exactly as in the G165 short-frequency repair. This again changes only subpower/polylog aggregation inside a fixed exponent-margin region.

---

## 4. Direct Deng exponent phase diagram

Assume this orientation has the smaller exponent:

\[
A=N^n,\qquad C=N^m,\qquad 0\le n<m,
\]

so Deng's range has a fixed power of slack. The two main normalized exponents are

\[
\boxed{E_{D,1}=m+\frac n2},
\qquad
\boxed{E_{D,2}=\frac45m+\frac65n}.
\]

Therefore direct Deng gives a fixed power saving exactly on the open polygon

\[
\boxed{
n<m,\qquad 2m+n<2,\qquad 4m+6n<5.
}
\]

The reflected orientation gives the same polygon with `alpha,gamma` exchanged. Equivalently, for

\[
m=\max(\alpha,\gamma),\qquad n=\min(\alpha,\gamma),
\]

the direct-Deng region is the displayed symmetric condition.

The coprimality-transfer tail does not shrink this polygon. Its normalized exponent is

\[
E_{tail}(\theta)=m+n-\theta(m-n).
\]

Inside the Deng polygon one always has `n<1/2`. If `m+n<=1`, any small fixed `theta>0` is enough; if `m+n>1`, choose

\[
\frac{m+n-1}{m-n}<\theta<1,
\]

which is possible precisely because `2n<1`. Hence the tail also has a fixed power margin.

All three inequalities are strict. On an equality boundary the theorem's positive powers of `log` and the unavoidable `N^{o(1)}` aggregation prevent promotion to a fixed-power saving.

### Branch geometry

For fixed `n`, the Deng upper boundary is

\[
D(n)=
\begin{cases}
1-n/2,&0\le n\le1/4,\\
5/4-3n/2,&1/4\le n<1/2.
\end{cases}
\]

The two branches meet at

\[
(n,m)=(1/4,7/8),\qquad \sup(m+n)=9/8,
\]

but the boundary itself is not covered.

---

## 5. BC comparison and exact post-root union

In the half-plane `m>=n`, the certified Route088 BC inequalities are

\[
19m+14n<17,\qquad 8m+7n<8.
\]

The first is always stronger there, because

\[
17(8m+7n)<8(19m+14n)
\iff 7n<16m.
\]

So the BC boundary is simply

\[
B(n)=\frac{17-14n}{19}.
\]

The Deng and BC upper boundaries cross at

\[
\boxed{n=27/58,\qquad m=16/29.}
\]

BC first reaches the post-root line `m=1-n` at the strict threshold `n>2/5`. The BC diagonal terminates at

\[
\boxed{n=m=17/33.}
\]

For `s=m+n>=1`, `m>=n`, the union of direct Deng and BC is therefore:

- `0<n<1/4`:
  \[
  1-n\le m<1-n/2;
  \]
- `1/4<=n<27/58`:
  \[
  1-n\le m<5/4-3n/2;
  \]
- `27/58<=n<1/2`:
  \[
  1-n\le m<(17-14n)/19;
  \]
- `n=1/2`:
  \[
  1/2\le m<10/19;
  \]
- `1/2<n<17/33` (the genuine strict-high-high BC wedge):
  \[
  n\le m<(17-14n)/19.
  \]
- `n>=17/33`: no post-root point is covered by either direct Deng or BC.

Every displayed upper boundary is strict.

This corrects the wording in Route095. Deng does enter the **strict post-root** region `m+n>1`, but it never enters the standard **strict high-high** sector `alpha>1/2` and `gamma>1/2`. In that sector the only current covered wedge is BC's narrow central wedge above, and the first symmetric survivor is the boundary point `t=17/33` and everything to its right.

---

## 6. Root line

On the root line `m+n=1` with `0<n<1/2`, direct Deng gives

\[
E_{D,1}=1-n/2<1,
\]
\[
E_{D,2}=4/5+2n/5<1.
\]

Hence every fixed off-center root point with positive smaller exponent has a fixed power saving. At the exact center `n=m=1/2`, Deng loses both its fixed-power orientation slack and its second-term power margin; certified BC gives instead the `N^{39/40+epsilon}` center estimate.

Therefore:

\[
\boxed{
\text{Deng wings + BC genuinely cover the entire open fixed-power root line }
\alpha+\gamma=1,\quad 0<\alpha,\gamma<1.
}
\]

The endpoints `(0,1)` and `(1,0)` are not included. At `n=0`, the first Deng exponent equals `1`, and the shell zero-mode theorem also requires the Möbius shell scale to lie above the promoted subpower cutoff.

Strategically this does not enlarge the post-BV frontier: every off-center root point already has one divisor exponent below `1/2`. But as a theorem-interface statement, the complete smooth root shell is indeed covered.

---

## 7. Product-share polylog endpoints

Route092 deletes the true small-product collars only after exact full-side recombination. On the retained region one may have shares as small as fixed powers of `log^{-1}N`.

For direct Deng, the share dependence appears in

\[
L_d\asymp PN/C,\qquad H_g\asymp AC/(gPN),
\]

but cancels in the outer normalization because `L_d H_g=Q`. Shrinking `P` by a fixed polylogarithm only:

- lengthens the `h` range by a fixed polylogarithm;
- increases smooth-separation derivative constants by a fixed polylogarithm;
- adds fixed powers of `log N` to the already present Deng logarithms.

Therefore every compact cell with a fixed `N`-power margin keeps the same exponent phase diagram all the way to the retained Route092 polylog-share boundary. This does **not** include exponent-transition equality lines, and it does not allow `K=K(N)->infinity`.

The distinction “small product” versus “small factor” is essential: `d=3`, `c~N/3` has `cd~N` and is not a product endpoint.

---

## 8. Independent zero-mode audit: complete shell really is negligible

For the complete smooth `a,c` shell zero mode, after changing to the product coordinate, the arithmetic Dirichlet series is

\[
F_N(s,t)=
\sum_{(a,c)\mid N}
\frac{\mu(a)\mu(c)}{[a,c]a^sc^t}.
\]

Prime-by-prime,

\[
F_{N,p}=1-p^{-1-s}-p^{-1-t}\quad(p\nmid N),
\]

\[
F_{N,p}=1-p^{-1-s}-p^{-1-t}+p^{-1-s-t}\quad(p\mid N).
\]

Thus

\[
F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t),
\]

with the same target-prime finite Euler correction as in Route091.

For a cumulative logarithmic cutoff, `1/s^2 1/t^2` creates the unique singular-series residue. A **smooth shell** instead has entire rapidly decaying Mellin transforms `Uhat(s),Vhat(t)` and no Perron poles. Even polynomial logarithmic factors only differentiate analytic factors; they do not create `1/s` denominators.

Hence, for complete shells `A,C` above the promoted subpower cutoff, both contours may be shifted through the standard shrinking zeta-zero-free rectangles with no crossed residue. The target-prime factor is polynomial in `loglog N` on those actual contours. One obtains arbitrary-logarithmic decay in `A,C`.

The actual Route088 zero-mode amplitude also depends smoothly on the additive product coordinate and on both normalized factor variables. The same compact tensor/Fourier-Mellin separation used for the harder G165/G166 off-zero amplitude applies more easily at `h=0`; at Route092's polylog shares it costs only `log^{O_K}N`. Integrating the remaining product coordinate over length `O(N)` gives

\[
\boxed{M_{0,\mathrm{shell}}=O_B(N/\log^B N)}
\]

for every fixed `B`, after taking spare logarithmic powers.

So Route093's deletion rule survives this independent audit: once the **entire** off-zero shell is bounded (including all nonprimitive `r` and all `g|N`), the complete shell can be deleted as a whole. The direct Deng proof may decompose the off-zero part by `r`, but the pieces are summed back before applying the shell-zero conclusion; no partial arithmetic sector is being deleted.

The cumulative `S(N)N` major is a separate low-boundary completion phenomenon and must not be added to the shell estimate.

---

## 9. Fixed/small-factor exclusions that remain mandatory

The phase diagram above applies to legal complete smooth Route088 `d>1` shells, not arbitrary individual factor strips.

Still excluded:

1. the centered `d=1` atom `S(N) C_mu(N)`;
2. fixed/small `d>1` strips such as the robust `d=3` correlation — these have macroscopic product `cd` and are not removed by Route092;
3. partial arithmetic subsectors of an `a,c` shell (least-prime, fixed `Omega`, primitive-only, prime-modulus-only, etc.);
4. factor shells with `A` or `C` below the promoted subpower scale, including the root endpoints with exponent zero;
5. exponent-transition equality lines, where no fixed power margin survives the `N^{o(1)}` and logarithmic losses.

`b=1` is zero exactly because `log 1=0`.

---

## Interim hostile verdict

- Route095's final `N`-power Deng exponents are correct.
- Route095's short nonprimitive inclusion-exclusion argument is incomplete as written; the missing coprimality can be repaired exactly by the `r`-smooth convolution above, with no phase-diagram loss in the strict fixed-power region.
- Deng + BC does cover the entire **open** fixed-power root line of complete smooth shells.
- Deng does **not** enter strict high-high (`alpha,gamma>1/2`); its post-root wing always has `min(alpha,gamma)<1/2`.
- The strict high-high covered wedge is only the BC wedge ending at `t<17/33`; the equality boundary and all farther high-high points remain open.
- Route092 polylog product-share endpoints do not change these `N` exponents.
- Route093's complete-shell zero-mode deletion is valid and therefore off-zero control really deletes the whole legal shell.
- Fixed/small-factor packets and the centered `d=1` atom remain unresolved.

Goldbach remains open.

## Final verification

- Scoped `git status --short -- outputs/G185` shows only the new child-owned `outputs/G185/` tree.
- Scoped `git diff --check -- outputs/G185` returned clean.
- Final `RESULT.md` SHA-256:
  `3B168EF54A60B2E1B4CD6C7F1964AC436C6A0120575EE91F855BF3DB9A4F9042`.
- Files preserved under the child scope: `TRACE.md`, `RESULT.md`, and the primary-source cache `sources/deng_1999.pdf`.
- No Lean/lake and no push were used.
