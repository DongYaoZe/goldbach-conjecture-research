# G118 RESULT — the transition strip is not a BV-negligible physical sector

Date: 2026-08-29  
Durable child: `goldbach-g118-260829`  
Logical session: `s_a9f5d20b86eff03ca26cce1a`

**Status: rigorous obstruction / first surviving correlation.** The least-prime transition strip cannot be discarded merely because its base modulus satisfies `pu<=alpha^2`. Classical Bombieri--Vinogradov plus the linear sieve controls its progression **error around a factor-restricted sieve main**, but that main is not small: an explicit sign-definite prime-`u` subbox has physical mass of order `N`. The full signed transition strip may still cancel after summing all `u`-parity sectors and comparing with the original whole Route006 mean; no such cancellation is proved here. Goldbach remains open.

No Lean/lake command was run. No push was performed. All G118-created project files are under `outputs/G118/`.

## 1. Executive verdict

G99 isolates the exact least-prime transition strip

\[
\boxed{
\frac\alpha p<u\le\alpha,
\qquad p=P^-(N-n)\le\alpha.
}
\tag{1}
\]

For a squarefree complement

\[
N-n=puv,
\qquad P^-(uv)>p,
\]

the physical transition packet is

\[
\boxed{
\mathcal T_{\rm tr}(N;\alpha)=
\sum_{\substack{p\le\alpha\\p\ {m prime}}}
\sum_{\substack{\alpha/p<u\le\alpha\\P^-(u)>p}}
\mu(u)\log(pu)
\sum_{\substack{v\ge1\\puv<N\\P^-(v)>p}}
\mu^2(puv)\Lambda(N-puv).
}
\tag{2}
\]

The tempting argument is that `pu<=alpha^2`, so for `alpha=N^{1/100}` or the G106 subpower cutoff all base moduli lie safely inside Bombieri--Vinogradov. That argument is incomplete for a structural reason, not merely a technical one.

> **G118 obstruction theorem.** Let either
> \[
> \alpha=N^\eta,\qquad 0<\eta<\frac14,
> \tag{3}
> \]
> (in particular the G99 value `eta=1/100`), or
> \[
> \alpha=\exp((\log\log N)^3).
> \tag{4}
> \]
> Then there are fixed exponent intervals inside (1), with both `p` and `u` prime, on which the exact physical transition packet has one sign and
> \[
> \boxed{
> \mathcal T_{\rm prime\text{-}u,box}(N;\alpha)
> \le -cN+o(N)
> }
> \tag{5}
> \]
> for some fixed `c>0` (depending on the chosen box and, in (3), on `eta`). The estimate retains `P^-(v)>p`, `mu^2(puv)`, the strict moving endpoint, and the primitive/nonprimitive split.

Thus the transition strip is **not** an absolutely negligible physical sector. It contains order-`N` pieces. Since the parent Route064 scale is at most order `N/log N`, an argument that excises the transition strip by absolute value, or that identifies “BV-sized modulus” with “small physical packet”, is refuted.

What remains open is different and more delicate: whether the **complete signed** sum (2), after all composite-`u` sectors are included and the **original whole Route006 mean** is retained, has enough cancellation. The first surviving arithmetic object is the rough Möbius/Buchstab correlation displayed in Section 6 below.

---

## 2. Exact strip, endpoint and squarefree expansion

### 2.1 Exact least-prime face coefficient

G99 proves, and G100 independently checks, that after canonically writing

\[
m=N-n=pr,
\qquad p=P^-(m),
\qquad r=uv,
\]

the two physical faces

\[
(d,k)=(pu,v),
\qquad
(d,k)=(u,pv)
\]
combine to

\[
\mu(u)B_p(u),
\]

where

\[
B_p(u)=
\begin{cases}
0,&u\le\alpha/p,\\
\log(pu),&\alpha/p<u\le\alpha,\\
\log p,&u>\alpha.
\end{cases}
\tag{6}
\]

Equation (2) is precisely the middle line of (6), with the least-prime and squarefree selectors retained.

The moving Route006 endpoint introduces no approximation. In the transition strip the high divisor is `d=pu` and the complementary modulus is `k=v`; hence

\[
pu>\alpha
\iff
N-puv<N-\alpha v.
\tag{7}
\]

Therefore the strict lower boundary in (1) is exactly the strict triangular endpoint. Equality `u=alpha/p` is excluded, while `u=alpha` belongs to the strip.

### 2.2 Exact squarefree/roughness expansion

For fixed `p,u`, G99's squarefree expansion gives

\[
\begin{aligned}
&\sum_{\substack{v\\P^-(v)>p}}
\mu^2(puv)\Lambda(N-puv)\\
&\quad=
\sum_{g\mid u}\mu(g)
\sum_{\substack{c\ge1\\(c,pu)=1\\P^-(c)>p}}
\mu(c)
\sum_{\substack{\ell\ge1\\P^-(\ell)>p\\pugc^2\ell<N}}
\Lambda(N-pugc^2\ell).
\end{aligned}
\tag{8}
\]

The exact progression modulus is

\[
\boxed{q=pugc^2=[pu,t^2],\qquad t=gc.}
\tag{9}
\]

Thus G118 does **not** replace the exact modulus by `pu`. The point of the obstruction theorem is stronger: one already finds a large signed packet before needing the entire `g,c` family, and the omitted exact squarefree restrictions can be restored at negligible cost on a suitably chosen prime-`u` box.

If `(q,N)>1`, nonzero `Lambda(N-q ell)` is confined to the usual prime-power degeneration. Those terms are separated rather than silently put into the primitive BV main.

---

## 3. A sign-definite prime-u box

Choose fixed real numbers

\[
\frac12<a<b<c<d<1.
\tag{10}
\]

For the fixed-power case `alpha=N^eta`, choose them sufficiently close to `1/2` that, for some fixed `delta>0`,

\[
\boxed{
\frac12>\eta\big((3+\delta)b+d\big).
}
\tag{11}
\]

Such a choice exists for every fixed `eta<1/4`, because the right side tends to `2eta` as `a,b,c,d` tend to `1/2` from above. For `eta=1/100` there is enormous slack. For the subpower cutoff (4), the corresponding logarithmic inequality holds automatically for large `N` because `log alpha=o(log N)`.

Now restrict (2) to

\[
\alpha^a<p\le\alpha^b,
\qquad
\alpha^c<u\le\alpha^d,
\tag{12}
\]

with **both `p,u` prime** and `pu` coprime to `N`.

The geometry is exact:

1. `b<c`, so `p<u`, hence `P^-(u)=u>p`;
2. `a>1/2`, so
   \[
   \alpha/p\le\alpha^{1-a}<\alpha^{1/2}<u;
   \]
3. `d<1`, so `u<=alpha`.

Thus every pair in (12) belongs to the transition strip. Moreover

\[
\mu(u)=-1.
\tag{13}
\]

Hence the complete physical subbox has a fixed negative sign:

\[
\mathcal T_{\rm box}
=-
\sum_{p\ {m in}\ (12)}
\sum_{u\ {m in}\ (12)}
\log(pu)\,S(pu;p,u),
\tag{14}
\]

where

\[
S(q;p,u):=
\sum_{\substack{v<N/q\\P^-(v)>p\\u\nmid v\\\mu^2(v)=1}}
\Lambda(N-qv).
\tag{15}
\]

Every summand in (15) is nonnegative. There is no cancellation hidden inside (14).

---

## 4. Classical BV plus a lower linear sieve makes the box large, not small

### 4.1 Sieve level

Let

\[
Q_0:=\frac{N^{1/2}}{(\log N)^B},
\qquad
D_q:=\frac{Q_0}{q},
\tag{16}
\]

with `B` a sufficiently large fixed constant. Temporarily sieve the quotient `v` by primes below `p` that are coprime to `Nq`. If `e|v`, then

\[
n=N-qv\equiv N\pmod{qe}.
\tag{17}
\]

Every sieve modulus `qe` is at most `Q_0`, so maximal Bombieri--Vinogradov is available after grouping repeated factorizations by their total modulus. The multiplicity is divisor-type and is absorbed by choosing an arbitrary fixed logarithmic BV saving, exactly as in the standard Huang--Li squarefree-modulus bookkeeping.

The dimension-one lower-sieve parameter is

\[
s_q:=\frac{\log D_q}{\log p}.
\]

Using (12),

\[
s_q
\ge
\frac{
\frac12\log N-(b+d)\log\alpha-B\log\log N
}{b\log\alpha}.
\tag{18}
\]

For `alpha=N^eta`, (11) gives

\[
s_q>2+\delta
\tag{19}
\]

uniformly. For the subpower cutoff, `s_q->infinity`.

The standard Rosser--Iwaniec lower sieve therefore has a strictly positive lower main factor (`f(s)>0` for `s>2`). In the `eta=1/100` and subpower ranges the sieve depth is in fact so large that the Fundamental Lemma form already gives the same conclusion with room.

### 4.2 Local roughness density

For primitive progressions the local sifting factor is

\[
V_N(p):=
\prod_{\substack{3\le r<p\\r\nmid N}}
\left(1-\frac1{r-1}\right).
\tag{20}
\]

The prime `2` and primes dividing `N` belong to the standard nonprimitive/prime-power bookkeeping. Omitting factors with `r|N` only increases (20). Mertens' theorem gives

\[
\boxed{V_N(p)\gg\frac1{\log p}.}
\tag{21}
\]

Consequently, after summing over the box and using maximal BV for the aggregate remainders, the relaxed rough quotient satisfies the lower main estimate

\[
S_{\rm rough}(q;p)
\ge
c_0\frac{N}{\varphi(q)\log p}
+\text{aggregate BV error},
\tag{22}
\]

with `c_0>0` depending only on the fixed sieve slack. The sum of the weighted BV errors over (12) is `o(N)` after taking the BV logarithmic exponent sufficiently large.

### 4.3 Restoring `P^-(v)>p` exactly

If the temporary sieve used primes `<p`, the missing condition `p\nmid v` costs, trivially,

\[
\ll \frac Nq\frac{\log N}{p}.
\tag{23}
\]

Alternatively one can include the local `p` condition directly, which multiplies the main by `1+O(1/p)`. Either way the exact strict condition `P^-(v)>p` is restored with negligible aggregate loss because `p>=alpha^a`.

### 4.4 Restoring squarefreeness and `u\nmid v`

The exact selector `mu^2(puv)=1` requires `u\nmid v` and squarefree `v`. The loss from `u|v` is at most

\[
\ll \frac Nq\frac{\log N}{u}.
\tag{24}
\]

If `v` is divisible by `r^2` for some prime `r>p`, then

\[
\sum_{r>p}
\#\{v<N/q:r^2|v\}
\ll
\frac Nq\sum_{r>p}\frac1{r^2}
\ll
\frac N{qp}.
\tag{25}
\]

After the trivial `Lambda<=log N` bound, (23)--(25), summed with the weight `log(pu)` over (12), are

\[
o(N),
\tag{26}
\]

because `p,u>=alpha^{1/2+epsilon}` and `alpha^a` dominates every fixed power of `log N` in both (3) and (4).

### 4.5 Nonprimitive sectors

We excluded `p|N` and `u|N`. Their contribution to the relevant prime harmonic sums is negligible:

- in the fixed-power case, `N` has only `O_eta(1)` prime factors as large as `alpha^a`;
- in the subpower case,
  \[
  \sum_{\substack{r|N\\r\ge\alpha^a}}\frac1r
  \ll
  \frac{\log N}{\alpha^a\log\alpha}
  =o((\log N)^{-A})
  \]
  for every fixed `A`.

If a sieve divisor shares a prime with `N`, then `n=N-qv` is divisible by that prime; nonzero `Lambda(n)` is confined to its prime powers. Summed over the present subpower/fixed-small-power box and divisor multiplicities, this contributes `N^{1/2+o(1)}` (indeed substantially less in the chosen fixed-power boxes), hence is `o(N)`.

Therefore (22) survives with the **exact** selector (15) at aggregate scale.

---

## 5. Summing the box gives order N

The two standard prime harmonic estimates needed are

\[
\sum_{\alpha^a<p\le\alpha^b}
\frac1{(p-1)\log p}
\asymp
\frac1{\log\alpha},
\tag{27}
\]

and, uniformly for `p` in its interval,

\[
\sum_{\alpha^c<u\le\alpha^d}
\frac{\log(pu)}{u-1}
\asymp
\log\alpha.
\tag{28}
\]

For example, the PNT gives more explicitly

\[
\sum_{\alpha^a<p\le\alpha^b}
\frac1{p\log p}
=
\left(\frac1a-\frac1b+o(1)\right)\frac1{\log\alpha},
\tag{29}
\]

while writing `p=alpha^beta` with `beta in [a,b]` gives

\[
\sum_{\alpha^c<u\le\alpha^d}
\frac{\log(pu)}u
=
\left(
\int_c^d\frac{\beta+t}{t}\,dt+o(1)
\right)\log\alpha.
\tag{30}
\]

The exclusions `p|N` and `u|N` do not alter these main orders. Since

\[
\varphi(pu)=(p-1)(u-1),
\]

inserting (22), (27), and (28) into (14) yields

\[
\boxed{
\mathcal T_{\rm box}(N;\alpha)
\le -cN+o(N)
}
\tag{31}
\]

for some `c>0`. This proves the obstruction theorem stated in Section 1.

Two implications must be kept separate:

1. **proved:** the transition strip contains a sign-definite physical subpacket of order `N`;
2. **not proved:** the entire signed transition strip is order `N`, because other squarefree composite `u` have both Möbius signs and may cancel (31).

The first implication is already enough to refute every termwise/absolute/BV-excision closure of the strip.

---

## 6. The first surviving correlation after exact squarefree expansion

The `g,c` expansion (8) makes clear what a legitimate BV/fundamental-lemma treatment would have to cancel.

On the primitive main, for squarefree `u` with `P^-(u)>p`,

\[
\varphi(pugc^2)
=(p-1)\varphi(u)\,g\,c\varphi(c).
\tag{32}
\]

Therefore

\[
\sum_{g|u}\frac{\mu(g)}g
=\frac{\varphi(u)}u,
\tag{33}
\]

and the primitive `c`-sum is

\[
\sum_{\substack{c\ge1\\P^-(c)>p\\(c,puN)=1}}
\frac{\mu(c)}{c\varphi(c)}
=
C_{p,u,N},
\tag{34}
\]

where

\[
\boxed{
C_{p,u,N}:=
\prod_{\substack{r>p\\r\nmid uN}}
\left(1-\frac1{r(r-1)}\right)>0.
}
\tag{35}
\]

The rough `ell`-sieve contributes the factor (20). Thus the natural primitive sieve main is governed by

\[
\boxed{
\mathcal K_{\rm tr}(N;\alpha)
:=
\sum_{\substack{p\le\alpha\\(p,N)=1}}
\frac{V_N(p)}{p-1}
\sum_{\substack{\alpha/p<u\le\alpha\\P^-(u)>p\\(u,N)=1}}
\frac{\mu(u)\log(pu)}{u}
C_{p,u,N}.
}
\tag{36}
\]

Equation (36) is the **first surviving correlation**. The coefficient reduction (32)--(35) is exact. Turning the entire (2) into a global asymptotic `N K_tr + small` would additionally require uniform truncation and tail control over all `g,c` together with the exact nonprimitive bookkeeping; G118 does not assume that unproved completion.

The prime-`u` box theorem proves something stronger for obstruction purposes: a definite portion of the physical packet corresponding to one sign of the inner Möbius factor already has order `N`, so any eventual smallness of the full (36) would have to come from genuine cancellation with composite-`u` sectors.

This is a Buchstab/parity correlation, not an ordinary prime-AP discrepancy.

---

## 7. Why the original whole mean does not remove the obstruction automatically

Route006 centers the physical high sum against the **whole unfiltered mean**

\[
M_\triangle=
\sum_k\frac{\mu(k)}{\varphi(k)}
\sum_{n<N-\alpha k}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\tag{37}
\]

After switching to `m=N-n`, Route064 evaluates the entire mean kernel, not a least-prime- or factor-restricted submean. This distinction is essential.

If one fixes the prime-`u` box and applies BV/linear sieve, one obtains schematically

\[
\text{physical box}
=
\text{factor-restricted sieve main}
+
\text{small AP discrepancy}.
\tag{38}
\]

The main in (38) is order `N` by (31). It is **not** legal to subtract a newly defined factor-restricted mean and identify that with a piece of (37). G91 explicitly shows that physical sector restriction and mean restriction do not commute; G108 gives the same warning for least-prime boundary packets. The Route006/Huang--Li mean has no pointwise divisor condition after the progression constraint is removed.

Therefore a legal closure has only two options:

1. keep the original whole mean and prove that the complete signed transition arithmetic cancels against the other physical sectors at the required scale; or
2. derive, from scratch, an exact decomposition of the whole mean into matching arithmetic packets and prove the corresponding packet main cancellation.

Classical BV by itself supplies neither cancellation.

This is precisely why the inequality `pu<=alpha^2` is not enough.

---

## 8. Fixed-power versus G106 subpower cutoff

### Fixed power

For `alpha=N^eta`, the order-`N` box argument works for every fixed

\[
0<\eta<1/4.
\]

At `eta=1/100`, the sieve level is far beyond the lower-sieve positivity threshold. Thus the original G99 transition geometry is not only BV-compatible; it contains a very robust large sieve main.

For `eta>=1/4`, this particular proof no longer gives a uniform `s>2` prime-`u` box while keeping all moduli under classical BV. That does **not** prove negligibility there; it only marks the limit of this lower-sieve obstruction argument. The G118 parent route uses much smaller cutoffs.

### Subpower

For

\[
\alpha=\exp((\log\log N)^3),
\]

we have

\[
\frac{\log D_q}{\log p}\to\infty
\]

on every fixed box (12). The Fundamental Lemma therefore has overwhelming room, and all selector-restoration errors contain powers of `alpha^{-a}` that beat every fixed logarithm.

So lowering the hyperbola to the G106-valid subpower scale does **not** make the transition packet physically small. It makes its AP distribution easier while leaving a large arithmetic main that still has to cancel somewhere.

This is consistent with Route064's alpha-invariance warning: changing `alpha` reorganizes parity mass rather than destroying it.

---

## 9. Classification

| Claim | G118 verdict |
|---|---|
| Exact transition interval is `alpha/p<u<=alpha` | **proved / inherited exact G99 identity, independently checked at endpoint level** |
| Moving Route006 endpoint produces an extra transition error | **refuted; it is exactly equivalent to `pu>alpha`** |
| Base transition modulus satisfies `pu<=alpha^2` | **true** |
| Therefore the physical transition strip is BV-negligible | **refuted as an inference** |
| Exact squarefree expansion may replace the modulus by `pu` | **false; exact modulus is `pugc^2`** |
| `P^-(v)>p` may be dropped harmlessly | **false in general; it creates the rough sieve main** |
| `mu^2(puv)` may be dropped harmlessly | **false in general; exact restoration was audited** |
| Fixed-power `eta=1/100`: prime-u transition subbox has one sign and size `>>N` | **proved via classical BV + lower linear sieve** |
| More generally every fixed `eta<1/4` admits such a box | **proved with exponent choice (11)** |
| G106 subpower cutoff admits such a box | **proved; Fundamental Lemma has increasing depth** |
| Squarefree and `u\nmid v` corrections destroy the box main | **refuted; aggregate loss is `o(N)`** |
| Nonprimitive sectors can be folded into the primitive BV main | **no; separated as prime-power degeneracies** |
| A factor-restricted centered mean is automatically a piece of Route006's whole mean | **refuted / illegal bookkeeping** |
| Entire signed transition strip is `o(N/log N)` | **open** |
| Entire signed transition strip is known to be order `N` | **not proved; composite-u cancellation remains possible** |
| First surviving correlation after exact expansion | **(36), a signed rough Möbius/Buchstab main** |
| Goldbach conjecture | **open** |

---

## 10. Provenance

Directly read for this audit:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G118.md`;
- `outputs/G99/RESULT.md`;
- `outputs/G100/RESULT.md`;
- `outputs/G106/RESULT.md`;
- `synthesis/PARENT_ROUTE_061_subpower_hyperbola_zero_free_extension.md`;
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`;
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`;
- repaired Route006 exact-triangle / signed-scalar notes;
- `outputs/G91/RESULT.md` and `outputs/G108/RESULT.md` for independent centering warnings;
- Huang--Li cached primary TeX `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`;
- Lichtman's local primary TeX `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, specifically its explicit Fundamental-Lemma / linear-sieve-weight implementation.

Standard external inputs used as literature facts are the classical maximal Bombieri--Vinogradov theorem, the dimension-one Rosser--Iwaniec lower linear sieve (`f(s)>0` for `s>2`), the Fundamental Lemma of sieve theory, the prime number theorem/Mertens estimates, and elementary divisor/squarefull tail bounds.

---

## Bottom line

The transition strip is **not** a harmless small-modulus residue. Small `pu` makes its prime progressions distributable; it does not make their factor-restricted main term small. Classical BV plus the lower linear sieve actually proves the opposite on an explicit branch: when `p` and `u` are primes in separated intervals just above `alpha^{1/2}`, the exact transition contribution has one sign and magnitude `cN+o(N)`.

Therefore the parent route may not delete the transition strip, take absolute values over its factor packets, or silently re-center it. Any successful closure must exhibit genuine signed cancellation of the rough Möbius/Buchstab main (36), including cancellation of the order-`N` prime-`u` branch, while preserving the original whole Route006 mean.

That cancellation is not supplied by classical Bombieri--Vinogradov or the Fundamental Lemma. It is the first surviving correlation left by G118.