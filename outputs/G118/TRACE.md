# G118 TRACE — transition-strip closure audit

Date: 2026-08-29
Durable child: `goldbach-g118-260829`
Logical session: `s_a9f5d20b86eff03ca26cce1a`

## 1. Session / isolation

- Started a new Local Shell MCP durable logical session in Goal mode.
- Bound it to `goldbach-g118-260829` with LWS `child-bind-session`.
- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G118.md` before substantive mathematics.
- Child isolation respected: the only project writes made by G118 are under `outputs/G118/`.
- No Lean/lake command was run. No push was performed.

## 2. Required prior work and sources read

Read directly:

- `outputs/G99/RESULT.md` — exact least-prime face pairing and squarefree expansion;
- `outputs/G100/RESULT.md` — theorem-interface audit and warning that small base modulus alone does not close the selector/mean problem;
- `outputs/G106/RESULT.md` — hostile audit of the Route061 subpower coefficient lemmas;
- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`;
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`;
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`;
- both repaired Route006 notes, including the exact triangular moving endpoint and the whole-mean convention;
- `outputs/G91/RESULT.md` and `outputs/G108/RESULT.md` as adversarial centering/boundary cross-checks.

Primary-source level checks:

- cached Huang--Li TeX `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, including the prime-AP/BV setup and coefficient lemmas;
- Lichtman's local primary TeX `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, lines around its explicit use of standard linear-sieve weights and the Fundamental Lemma. The displayed form is the usual upper/lower sieve-weight sandwich, with a product main term and a remainder sum that must be controlled separately.

The local project literature audit also records the standard Rosser--Iwaniec fact that the dimension-one lower sieve has positive lower function only for `s>2`.

## 3. Exact transition object rederived

On a squarefree composite complement

`m=N-n=puv`, with `p=P^-(m)<=alpha` and `P^-(uv)>p`, G99's two `p`-faces give the exact transition contribution

\[
T_{\rm tr}(N;\alpha)=
\sum_{p\le\alpha}
\sum_{\alpha/p<u\le\alpha}
\mu(u)\log(pu)
\sum_{\substack{v\ge1\\puv<N\\P^-(v)>p}}
\mu^2(puv)\Lambda(N-puv).
\]

No endpoint replacement is needed. For the transition high divisor `d=pu`, its complementary modulus is `k=v`, and

\[
d>\alpha
\iff pu>\alpha
\iff N-puv<N-\alpha v.
\]

Thus the moving Route006 endpoint is already encoded exactly by `alpha/p<u`; equality `u=alpha/p` is excluded and equality `u=alpha` is allowed.

## 4. Exact squarefree expansion retained

For fixed admissible `p,u`, expand

\[
\mu^2(puv)=\sum_{t^2\mid puv}\mu(t),
\qquad t=gc,
\]

with `g|u`, `(c,pu)=1`. Then `v=gc^2 ell`, and the exact inner sum becomes

\[
\sum_{g\mid u}\mu(g)
\sum_{\substack{c\ge1\\(c,pu)=1\\P^-(c)>p}}\mu(c)
\sum_{\substack{\ell\ge1\\P^-(\ell)>p\\pugc^2\ell<N}}
\Lambda(N-pugc^2\ell).
\]

The primitive AP modulus is therefore

\[
q=pugc^2,
\]

not merely `pu`. Nonprimitive `(q,N)>1` sectors force the standard prime-power degeneration and must be carried separately. This agrees with G99/G100 and was not simplified away in the audit.

## 5. First attempted closure: “base modulus is small, apply BV”

This fails as a logical argument. Even before summing the squarefree `g,c` expansion, a lower sieve for the quotient `v` produces a nonzero main term. Bombieri--Vinogradov estimates the AP remainders around that main term; it does not make the factor-restricted physical packet itself small.

The key question became whether one can exhibit a subpacket with a fixed sign whose sieve main is already larger than the Route064 parent scale. If yes, then physical excision / termwise BV closure is refuted, and any full signed cancellation has to occur between arithmetic sectors or against the original whole mean.

## 6. Sign-definite prime-u subbox

Choose fixed exponents

\[
\frac12<a<b<c<d<1.
\]

For a fixed-power cutoff `alpha=N^eta`, choose them sufficiently close to `1/2` so that, for some fixed `delta>0`,

\[
\frac12>\eta\big((3+\delta)b+d\big).
\]

This is possible for every fixed `eta<1/4`, in particular for the G99 stress value `eta=1/100`. For the G106 cutoff

\[
\alpha=\exp((\log\log N)^3),
\]

the same inequality is eventually automatic at the logarithmic level because `log alpha=o(log N)`.

Restrict to primes

\[
\alpha^a<p\le\alpha^b,
\qquad
\alpha^c<u\le\alpha^d,
\qquad pu\nmid N.
\]

Then `p<u`, hence `P^-(u)>p`; also `alpha/p<u<=alpha`, so every pair lies in the exact transition strip. Since `u` is prime,

\[
\mu(u)=-1,
\]

so this whole physical subbox has one sign.

## 7. Lower sieve + BV on that subbox

For `q=pu`, consider

\[
S(q,p,u)=
\sum_{\substack{v<(N/q)\\P^-(v)>p\\u\nmid v\\\mu^2(v)=1}}
\Lambda(N-qv).
\]

The exact G118 physical subbox is

\[
T_{\rm box}
=-\sum_p\sum_u \log(pu)S(pu,p,u).
\]

Ignore squarefreeness and `u\nmid v` for the moment and lower-sieve `v` by primes `<p` that do not divide `Nq`. Divisibility `e|v` turns the prime variable into the progression

\[
n\equiv N\pmod{qe}.
\]

Take total BV range

\[
Q_0=\frac{N^{1/2}}{(\log N)^B},
\qquad
D_q=Q_0/q.
\]

The lower-sieve parameter satisfies

\[
s=\frac{\log D_q}{\log p}
\ge
\frac{\frac12\log N-(b+d)\log\alpha-B\log\log N}{b\log\alpha}.
\]

For `alpha=N^eta`, the chosen exponent inequality makes `s>2+delta` uniformly. For the subpower cutoff, `s->infinity`. Hence the standard dimension-one lower sieve gives a positive main factor. In the small-eta/subpower regimes the Fundamental Lemma itself can be used with large sieve depth; in the full `eta<1/4` statement one uses the standard Rosser--Iwaniec lower function `f(s)>0` for `s>2`.

The local density product is

\[
V_N(p)=
\prod_{\substack{3\le r<p\\r\nmid N}}
\left(1-\frac1{r-1}\right).
\]

Omitting primes dividing `N` only increases it, and Mertens' theorem gives

\[
V_N(p)\gg \frac1{\log p}.
\]

Maximal Bombieri--Vinogradov controls the aggregate remainders because every sieve modulus satisfies `qe<=Q_0`; grouping repeated factorizations by the total modulus costs only divisor-type multiplicity, absorbed by choosing an arbitrary fixed logarithmic BV saving exactly as in the Huang--Li squarefree expansion. Thus, after summing over the box,

\[
S(q,p,u)
\gg
\frac{N}{\varphi(q)\log p}
\]

at the level needed for the aggregate lower bound, up to an error `o(N)` after all box weights are summed.

## 8. Restoring the exact selector does not kill the lower bound

The lower sieve only imposed roughness. The omitted exact conditions are negligible on this box:

- if the temporary lower sieve only removes primes `<p`, restoring the strict condition `P^-(v)>p` also removes `p|v`, at cost `O((N/q)log N/p)` (or one may include this local condition directly);
- `u|v` costs at most `O((N/q)log N/u)` before summation;
- failure of squarefreeness with a prime `r>p`, i.e. `r^2|v`, costs at most
  \[
  \frac Nq\log N\sum_{r>p}\frac1{r^2}
  \ll \frac Nq\frac{\log N}{p};
  \]
- excluding `p|N` or `u|N` removes a negligible portion of the prime harmonic sums (fixed-power: only `O_eta(1)` such large prime divisors; subpower: their reciprocal contribution is exponentially small in `(loglog N)^3`);
- sieve primes dividing `N` and other nonprimitive sectors force `Lambda(n)` onto prime powers dividing `N`; their total, including the box/divisor multiplicity, is `N^{1/2+o(1)}` or better here.

Because `p,u>=alpha^{1/2+epsilon}` and `alpha^a` dominates every fixed power of `log N` in both the fixed-power and G106 subpower cases, all these corrections are `o(N)` after the logarithmic weight is restored.

## 9. Size of the surviving physical subbox

Standard prime harmonic asymptotics give

\[
\sum_{\alpha^a<p\le\alpha^b}
\frac1{(p-1)\log p}
\asymp \frac1{\log\alpha},
\]

whereas, uniformly for such `p`,

\[
\sum_{\alpha^c<u\le\alpha^d}
\frac{\log(pu)}{u-1}
\asymp \log\alpha.
\]

The factors cancel. Therefore there is a constant `c>0` depending only on the fixed box (and on `eta` in the fixed-power setup) such that

\[
\boxed{T_{\rm box}\le -cN+o(N).}
\]

This is much larger in magnitude than either `N/log N` or `N/log^2 N`.

This theorem does **not** prove that the complete signed transition strip is order `N`: composite-`u` sectors have both signs and could cancel the prime-`u` branch. It proves that no absolute-value argument, physical excision, or “small modulus therefore negligible” argument can close the strip. Any claimed complete negligibility must explain cancellation of this explicit order-`N` branch.

## 10. Primitive main after the exact g,c expansion

If one applies the rough-`ell` sieve to the exact squarefree expansion before absolute values, the primitive local main forces the correlation

\[
\mathcal K_{\rm tr}(N;\alpha)
=
\sum_{\substack{p\le\alpha\\(p,N)=1}}
\frac{V_N(p)}{p-1}
\sum_{\substack{\alpha/p<u\le\alpha\\P^-(u)>p\\(u,N)=1}}
\frac{\mu(u)\log(pu)}{u}
C_{p,u,N},
\]

where

\[
C_{p,u,N}
=
\prod_{\substack{r>p\\r\nmid uN}}
\left(1-\frac1{r(r-1)}\right).
\]

The algebra is exact at the coefficient level:

\[
\varphi(pugc^2)=(p-1)\varphi(u)g\,c\varphi(c),
\]

\[
\sum_{g|u}\frac{\mu(g)}g=\frac{\varphi(u)}u,
\qquad
\sum_{\substack{c\\P^-(c)>p\\(c,puN)=1}}
\frac{\mu(c)}{c\varphi(c)}=C_{p,u,N}.
\]

Thus the squarefree expansion does not erase the least-prime transition; it exposes a signed rough Möbius/Buchstab main. A global asymptotic `T_tr=N K_tr+small` would still require full uniform truncation/tail bookkeeping, so G118 does not claim that unproved statement. The order-`N` prime-u theorem above avoids relying on such a completion and is the rigorous obstruction.

## 11. Whole-mean bookkeeping

The Route006 centered mean is the original **whole**, unfiltered mean. A factor-restricted mean attached only to the prime-u box, or only to `P^-(v)>p`, is a different object. G91 gives a finite counterexample to the general inference that a physically selected sector has a small or vanishing restricted mean; G108 repeats the same warning for the least-prime boundary.

Therefore the safe statement is:

- BV can show that a factor-restricted physical box equals its factor-restricted sieve main plus a small AP discrepancy;
- that sieve main is order `N` on the box just proved;
- one may not subtract it as though it were part of the already-evaluated Route006 whole mean;
- any legal cancellation has to be shown after the original whole mean is retained, and before taking separate absolute values of the transition arithmetic sectors.

## 12. Numerical diagnostic

A first direct finite model was accidentally quadratic and timed out; it wrote no project file and was discarded. A rewritten temporary prefix-sum probe (also no project write) evaluated a simplified local-density model of the signed transition main up to `alpha=300000`. The model remained negative and of constant-scale size rather than tending visibly to zero. This is only a diagnostic and is not used in the proof or final classification.

## 13. Audit conclusion

The requested unconditional “transition strip is negligible because `pu<=alpha^2`” closure is **refuted as a physical/BV excision argument**. The first surviving object is a signed rough Möbius/Buchstab correlation, and an explicit prime-u subbranch already has order-`N` physical mass. Full signed cancellation of the entire strip remains open.
