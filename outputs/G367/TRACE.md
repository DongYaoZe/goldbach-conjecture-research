# G367 TRACE — spectral/Kuznetsov prime × kappa attack

Date: 2026-08-30
Durable child: `goldbach-g367-260830`
Logical session: `s_1c02ac2dba853a58f13f3595`
Task: `tasks/G367.md`
Status at freeze: completed no-go / theorem-target audit. Goldbach OPEN.

## 0. Scope and protocol

Task: attack the lower-prime residual left by Route139 using reciprocity/completion plus Kuznetsov/Deshouillers–Iwaniec/spectral large sieve, **retaining the signed residual coefficient** `kappa(r)` as long as legally possible. Determine whether the completed dual coefficient becomes usefully sparse or remains modulus-dependent/full-length; either obtain a fixed-power region or a sharp no-go.

Constraints obeyed:

- fixed even Goldbach target `N` throughout; no target/shift averaging substituted;
- no Lean/lake;
- no push;
- only `outputs/G367/TRACE.md` and `outputs/G367/RESULT.md` written;
- Route135 zero mode treated as already closed and not reopened;
- withdrawn DRZ arXiv:2601.00292 v1 not used;
- signs kept until a theorem/Cauchy step explicitly consumes them.

No independent-duplicate blinding restriction was stated in `G367.md`.

## 1. Durable-session setup

Started a fresh Local Shell MCP logical session in Goal mode. The durable LWS task `goldbach-g367-260830` initially existed as a task record without child-dispatch lineage. I repaired only the durable registry lineage under the active Goldbach parent, without browser mutation or prompt replay. Then

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g367-260830 --session-id s_1c02ac2dba853a58f13f3595
```

succeeded.

## 2. Project sources read independently

Read the research protocol and the relevant parent route notes, especially:

- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`;
- `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`.

The Route125 nonzero Poisson phase, after the exact gcd decomposition and Route139 squarefree-core peel, is of the form

\[
 e_{a_0}\!\left(K\overline{pr}\right),
\]

with a fixed adversarial target hidden in `K`, prime `p`, residual squarefree `r` carrying `kappa(r)`, and reduced modulus `a_0` of scale `Q=A/g`.

Route139 already shows that Baker's prime theorem only saves the sufficiently upper prime blocks. The hostile lower edge of Baker's nominal window is `P~Q^(1/2)`, where absolute restoration of `r` gives exponent `alpha+beta` in the primitive layer, hence no saving in the live `alpha+beta>=1` region.

G367 asks whether spectral completion can retain `kappa(r)` cancellation instead of paying the residual family absolutely.

## 3. Primary/external sources read

### 3.1 Baker 2012

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372.

Cached primary text: `outputs/G206/sources/baker_2012.txt`, SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

Exact source statement used only for context: Theorem 2, printed p.352,

\[
\sum_{q\sim Q}\max_{(a,q)=1}\left|\sum_{x<p\le2x}e_q(a\bar p)\right|
\ll_\varepsilon
(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\]

for `Q^(1/2)<=x<=2Q`. Section 3, equation (3.1), printed p.362, gives the corresponding shorter interval proof form.

### 3.2 Deshouillers–Iwaniec spectral large sieve / Kuznetsov interface

The exact D–I statements were checked through Pascadi's primary-source restatements in:

Alexandru Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n^2+1*, arXiv:2404.04239, cached primary TeX `outputs/G304/sources/arxiv_2404.04239/main.tex`, SHA-256 `1681aaeb99d26284ac139a2a9c04b3c203ba842bc3d06e099d1a3eeddada1ca5`.

Relevant exact source labels:

- `thm:large-sieve-general`: D–I large sieve for a **single level** and an arbitrary coefficient sequence;
- `thm:large-sieve-level-avg`: D–I level average, with one coefficient sequence independent of the varying level;
- `prop:kuznetsov`: Kuznetsov trace formula;
- `lem:large-sieve-non-exceptional`: regular-spectrum large sieve;
- `thm:large-sieve-freq-concentration`: Pascadi frequency-concentration refinement;
- `cor:kloosterman-averaging-nc`: resulting Kloosterman modulus-average bound.

The cached TeX has source labels rather than stable journal pagination, so these exact labels/sections are the primary identifiers used below.

The crucial interface fact is explicit in the source discussion: D–I level averaging benefits from the coefficient sequence being independent of the varying level. Modulus-dependent sequences are not free.

### 3.3 Pascadi frequency concentration

Same primary TeX, theorem label `thm:large-sieve-freq-concentration`. For a sequence

\[
a_n=f(n/N)\check\mu(n),
\]

the theorem requires, among other things,

\[
A\gg \|a_n\|_2+
\frac{\sqrt{(a,q)}N}{\sqrt{q+aN}}|\mu|(\mathbb R/\mathbb Z),
\]

and an `X` range controlled by `A^2/I_N(mu)`. The source itself emphasizes that a Fourier expansion can replace `||a||_2` by roughly `sqrt(N)|mu|`, which is a serious loss unless the representing measure is highly concentrated.

### 3.4 Pascadi 2026 non-abelian / level-dependent results

Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445 / GAFA 2026. Cached primary TeX: `outputs/G304/sources/arxiv_2511.08445/main.tex`, SHA-256 `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.

Exact source labels used:

- `thm:MN-bilinear-forms-general` (published theorem numbering recorded in project audits as Theorem 7.8): arbitrary sequences, one fixed complete Kloosterman modulus;
- `cor:MN-bilinear-forms-avg-c` (published numbering recorded as Corollary 7.9): an average over `c~C` with a **fixed divisor `q|c`**, allowing modulus-dependent coefficients dominated by fixed envelopes;
- `thm:large-sieve-comp-lvl`: exceptional-spectrum large sieve for suitably composite levels.

The primary source explicitly states that in the level-average extension where the sequence may depend on the level, a common large divisor is part of the usable structure. This is not present in the hostile `a_0~Q` family in general; the `q=1` stratum remains.

### 3.5 Blomer–Pascadi 2026

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311. Primary TeX: `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Exact source labels:

- `thm:bilinear-forms-balanced-lengths` in the Introduction;
- `thm:bilinear-forms-general` in §5 (`Bounds for bilinear forms with Kloosterman sums`);
- `thm:large-sieve` for the exceptional spectrum.

The general fixed-modulus theorem is

\[
\sum_{m\in I}\sum_{n\in J}\alpha_m\beta_n S(am,n;c)
\ll \|\alpha\|\|\beta\|c^{1+o(1)}H(M,N,c),
\]

with an explicit `H`. Its final term contains

\[
\frac{M^{1/15}+N^{1/15}}{c^{1/15}}.
\]

Therefore if one completed variable has length `M=c`, then `H(M,N,c)>=1`. The theorem cannot supply a positive-power improvement in that full-dual-length geometry.

## 4. Exact completion of the signed r-residual

Fix all Route139 variables except `r`, and write a dyadic signed coefficient

\[
c_r=\kappa(r)W(r/R),
\]

supported in an interval of width `O(R)`. Assume `(r,a)=1` on the inherited support, and put

\[
T_a(L)=\sum_r c_r e_a(L\bar r).
\]

Define the finite Fourier transform

\[
B_a(h)=\sum_r c_r e_a(-hr).
\tag{4.1}
\]

Then exact Fourier inversion on `Z/aZ` gives

\[
\boxed{
T_a(L)=\frac1a\sum_{h\bmod a}B_a(h)S(h,L;a),
}
\tag{4.2}
\]

where

\[
S(h,L;a)=\sum_{x\bmod a\atop(x,a)=1}e_a(hx+L\bar x)
\]

is the classical complete Kloosterman sum.

This identity was finite-checked numerically for several prime moduli; errors were below `1.2e-13` in double precision.

## 5. Exact Parseval size: the sign becomes full energy

If the original interval has width `<a`, there is no aliasing. Parseval gives exactly

\[
\boxed{
\sum_{h\bmod a}|B_a(h)|^2
=a\sum_r|c_r|^2.
}
\tag{5.1}
\]

For a standard nonzero smooth dyadic block, `kappa(r)^2` has positive mean up to polylogarithmic factors, so at the power level

\[
\sum_r|c_r|^2=R^{1+o(1)}.
\]

Hence

\[
\boxed{\|B_a\|_2=(aR)^{1/2+o(1)}.}
\tag{5.2}
\]

The finite check also verified (5.1) numerically to `1.4e-12`.

This is already a no-free-lunch warning: after completion, the signed `kappa` family is not represented by a norm of size `R^0`; it occupies exactly its full Parseval energy.

## 6. Stronger exact support theorem: B_a is almost full support

The completion is worse than merely being indexed by all `h mod a`: it is generically **provably nonzero at almost every frequency**.

Let the nonzero original coefficients lie inside an interval `[r0,r0+D]` with `D=O(R)<a`. Put

\[
P(z)=\sum_r c_r z^{r-r_0}.
\]

Then

\[
B_a(h)=e_a(-hr_0)P(e_a(-h)).
\]

If the dyadic block is not identically zero, `P` is a nonzero polynomial of degree at most `D`. The `a` values `e_a(-h)` are distinct. Therefore `P` can vanish at at most `D` of them. Thus

\[
\boxed{
|\{h\bmod a:B_a(h)\ne0\}|\ge a-D=a-O(R).
}
\tag{6.1}
\]

This is a `proved_lemma`, not a heuristic.

In the lower-prime H5 geometry one has `R<a` on the relevant subranges. Hence the completed coefficient is **almost full dual support**. No sparse-support gain appears merely from retaining the `kappa(r)` signs.

## 7. Why Pascadi frequency concentration does not rescue this

There is a formal Fourier representation

\[
B_a(h)=\int e(h\xi)\,d\mu_a(\xi),
\qquad
\mu_a=\sum_r c_r\,\delta_{-r/a}.
\tag{7.1}
\]

Its total variation is

\[
|\mu_a|(\mathbb R/\mathbb Z)
=\sum_r|c_r|=R^{1+o(1)},
\tag{7.2}
\]

whereas from (5.2), for a coefficient sequence of dual length `N_h~a`,

\[
\|B_a\|_2=(aR)^{1/2+o(1)}.
\]

In the critical spectral scale `q~N_h~a`, Pascadi's `A` condition contains a term of size

\[
\frac{N_h}{\sqrt{q+N_h}}|\mu_a|
\asymp a^{1/2}R,
\]

while the natural `L2` norm is only

\[
a^{1/2}R^{1/2}.
\]

Thus the representing measure forces a loss of

\[
\boxed{R^{1/2+o(1)}}
\tag{7.3}
\]

over the Parseval norm. This is exactly the type of loss Pascadi's source warns about when a Fourier transform is not concentrated strongly enough.

Moreover, `B_a` itself varies with the geometric modulus `a`; the fixed-level frequency-concentration theorem is not a horizontal theorem for an arbitrary family `B_a` varying with `a`.

Conclusion: formal sparsity of the *representing measure* (only `R` atoms) does not translate into useful spectral sparsity of the completed sequence. The atom mass is too large by a square-root factor, while the actual dual support is almost all of `Z/aZ` by (6.1).

## 8. Fixed-modulus complete-Kloosterman theorem test

Suppose after (4.2) one tries to combine the `h` and prime `p` variables using a current arbitrary-coefficient bilinear theorem for complete Kloosterman sums at one fixed modulus `a`.

The `h`-length is the full modulus:

\[
M_h=a.
\]

Blomer–Pascadi's current general theorem has

\[
H(M_h,P,a)\ge \frac{M_h^{1/15}}{a^{1/15}}=1.
\tag{8.1}
\]

So there is **no theorem-level power gain** in this exact completion geometry.

If one merely uses the no-gain scale from the theorem together with (5.2) and the prime `L2` norm `P^{1/2+o(1)}`, then for one modulus the factor `1/a` in (4.2) leaves a scale

\[
(aRP)^{1/2+o(1)}.
\]

Restoring the full modulus family `a~Q` absolutely costs another `Q`, giving

\[
Q^{3/2} (RP)^{1/2}N^{o(1)}.
\tag{8.2}
\]

In the primitive Route139 layer `RP=M`, so at the power level

\[
\boxed{E_{\rm fixed\,mod}=\frac32\alpha+\frac12\beta.}
\tag{8.3}
\]

At the first H5 root point

\[
\alpha=\frac12,
\qquad
\beta=\frac{10}{19},
\]

this is

\[
\boxed{E_{\rm fixed\,mod}=\frac{77}{76}>1.}
\tag{8.4}
\]

Thus even the optimistic no-loss use of the current fixed-modulus bilinear theorem misses the target by a fixed power at the first BC boundary. This is a theorem-attachment no-go, not a lower bound for the original Goldbach sum.

## 9. Horizontal modulus averaging with modulus-dependent coefficients

Standard D–I/Kuznetsov level averaging requires the coefficient sequence to be independent of the varying level/modulus. Here `B_a(h)` depends arithmetically on `a` through its Fourier phases, so that interface fails directly.

Pascadi's 2026 `cor:MN-bilinear-forms-avg-c` is stronger in one respect: the coefficient sequences may depend on `c`, provided they are dominated pointwise by fixed envelopes, and the moduli are all divisible by one fixed `q` carrying suitable factorization information.

For the hostile Route139 modulus family there is a surviving `q=1` layer. Set `q=1` in the source bound. Its first minimum contains a constant term, so the multiplicative saving factor is at least `1`. More importantly, a fixed envelope for

\[
B_c(h)=\sum_{r\sim R}c_r e_c(-hr)
\]

has pointwise magnitude at most `R^{1+o(1)}` and therefore `L2` norm at least the envelope scale

\[
\sqrt C\,R^{1+o(1)},
\]

rather than the exact per-modulus Parseval scale `sqrt(CR)`.

Hence allowing modulus dependence via a fixed envelope pays the same missing square-root residual factor. The `q=1` stratum supplies no common-divisor gain to compensate.

Therefore the current strongest cached modulus-dependent Kloosterman average does **not** convert the `kappa(r)` sign into a beyond-Baker lower-prime saving.

## 10. Reciprocity orientation

For coprime `a` and `pr`, additive reciprocity gives

\[
\boxed{
e_a(K\overline{pr})
=e_{pr}(-K\bar a)\,e\!\left(\frac{K}{apr}\right).
}
\tag{10.1}
\]

The last factor is a smooth archimedean phase and is harmless after standard dyadic separation. The arithmetic reciprocal phase is now modulo `pr`.

This orientation does not solve the problem:

1. completing the original `a`-interval modulo `pr` produces another finite Fourier transform of a short signed interval; when its width is below `pr`, the same polynomial argument as §6 makes the dual support almost full;
2. the Kloosterman geometric modulus is now `pr`, while the modulus family itself carries the prime restriction on `p` and the signed `kappa(r)` coefficient;
3. ordinary Kuznetsov wants a smooth horizontal weight in the geometric modulus. The rough arithmetic selector `c=pr` with coefficient `kappa(r)` is not a free smooth modulus weight;
4. fixing `r` turns the cofactor into a prime-modulus family, but current prime/cofactor modulus theorems then take absolute values or norms before the full `r` family is recombined. Restoring `r` absolutely reproduces the Route139 residual loss.

Thus reciprocity **moves** the modulus dependence; it does not remove it.

## 11. Recombining p and r before completion

One may try to avoid an outer absolute `r` sum by defining the combined coefficient

\[
d_u=\sum_{pr=u\atop p\sim P,\ r\sim R}\kappa(r)\,w(p,r)
\]

and completing in `u` at once. But its finite Fourier transform is precisely

\[
\sum_{p,r}\kappa(r)w(p,r)e_a(-hpr),
\]

which is the original joint prime–`kappa` arithmetic coefficient expressed in frequency space. No published theorem audited here supplies cancellation for this modulus-dependent two-factor Fourier family at the required full dual length. This is a reformulation, not a deletion.

## 12. Exact missing theorem target

A successful spectral continuation of Route139 would need a theorem materially stronger than the current interfaces. One useful abstract target is:

For `Q~A/g`, `P` in the lower Baker range and `R` with `PR~M/(ghv^2)`, prove a fixed-target estimate of the schematic form

\[
\boxed{
\sum_{a\sim Q}
\left|
\frac1a\sum_{h\bmod a}
B_a(h)
\sum_{p\sim P}^{\rm prime} b_p S(h,K_p;a)
\right|
\ll N^{1-\delta}
}
\tag{12.1}
\]

for some fixed `delta>0`, where

\[
B_a(h)=\sum_{r\sim R}\kappa(r)c_r e_a(-hr),
\]

**without** replacing `B_a` by either

- the envelope `|B_a(h)|<=sum_r|c_r|`, or
- an arbitrary full-length sequence controlled only by `||B_a||_2` followed by an absolute modulus sum.

Equivalently, the theorem must exploit the *joint dependence* of `B_a` on `(a,h)` and the multiplicative sign `kappa(r)` before Cauchy/absolute values.

Current D–I/Pascadi/Blomer–Pascadi inputs do not state such a theorem.

## 13. Classification

- completion identity (4.2): `proved_lemma`;
- Parseval identity (5.1): `proved_lemma`, finite-checked;
- almost-full-support theorem (6.1): `proved_lemma`;
- Pascadi frequency-concentration test: `literature + exact parameter audit`, negative;
- Blomer–Pascadi full-dual-length test: `literature + exact theorem-term audit`, negative;
- fixed-modulus exponent `3alpha/2+beta/2` and `77/76` at `(1/2,10/19)`: `proved_lemma` from the stated theorem normalization;
- reciprocity transfer: `proved_lemma` algebraically, but no positive theorem map found;
- complete lower-prime Route139 deletion by current spectral/Kuznetsov machinery: `open / no-go for audited interfaces`;
- Goldbach conjecture: OPEN.

## 14. Final trace conclusion

The key G367 finding is not merely that completion “has full length.” In the short-residual geometry `R<a`, the completed signed residual is **provably almost full support** by an elementary polynomial-zero argument, and its exact energy is `aR` by Parseval. The strongest current frequency-concentration theorem pays `sqrt(R)` for its natural representing measure; the strongest current arbitrary-coefficient complete-Kloosterman theorem has no saving once one variable has length equal to the modulus; and the strongest audited modulus-dependent average degenerates on the hostile common-divisor `q=1` stratum.

Therefore the natural reciprocity/completion + Kuznetsov/DFI/spectral-large-sieve route does not currently improve Route139's lower-prime residual. A new theorem must exploit the joint modulus-dependent signed family before absolute values.
