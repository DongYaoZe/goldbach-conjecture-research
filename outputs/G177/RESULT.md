# G177 RESULT — SSW squarefree/smooth averages do **not** cover a Route089 high-high factor box

Date: 2026-08-29  
Durable child: `goldbach-g177-260829`  
Logical session: `s_fcbbd23f755c10113e9ab88d`

## Executive verdict

**Classification: `negative_certificate`. No new Route089 factor box is certified. No Goldbach closure.**

I independently audited the current formal 2026 Shao–Shparlinski–Wijaya (SSW) paper against the exact Route088/089 reciprocal phase, including the journal-only trace-function extension that is absent from arXiv v1. The strongest hostile conclusion is:

> SSW's title is dangerously suggestive for this project, but its "square-free" variable is the **Kloosterman argument**, while its modulus is a **fixed prime**. The squarefree theorem uses the positive indicator `|mu(n)|`, not the signed Möbius weight `mu(n)`. After Route089's natural Cauchy/completion step, the generic modulus is instead the squarefree **composite** `q=lcm(a1,a2)~A^2`, and the Fourier/determinant indices are not squarefree unit-weight variables. Before Cauchy, the reciprocal phase is indeed a legitimate rational trace function for a prime denominator, but SSW's general-trace theorem is the **smooth-number** theorem and therefore has the wrong support/sign.

Consequently

\[
\boxed{
\text{complete Route089 high-high factor boxes covered by current SSW}=\varnothing.
}
\]

The closest genuinely legal signed-Möbius input is not SSW's new theorem but the older Korolev–Shparlinski fixed-prime trace-function theorem explicitly cited by SSW. It handles

\[
\sum_{c\le C}\mu(c)e_p(r/c)
\]

for `C>=p^{1/2+epsilon}`, but only with a `loglog p/log p` saving. Restoring the Route088 Poisson prefactor, the `h`-family and the whole **prime-denominator** family gives only

\[
\boxed{
\mathcal E_{a\ {m prime}}(A,C)
\ll AC\frac{\log\log A}{(\log A)^2}N^{o(1)}.
}
\]

On `A=C=N^t` this is `N^{2t}loglog N/log^2 N`; it is useful at the exact root `t=1/2` but fails for every fixed `t>1/2`, and in any event it is merely a thin prime-denominator arithmetic slice, not a complete factor box. The Route088 direct Bettin–Chandee bridge is already much stronger around the root.

---

## 1. Current-source correction: the journal paper is stronger than arXiv v1

The current primary source is

Xuancheng Shao, Igor E. Shparlinski, Laurence P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, **Bull. Aust. Math. Soc. 113 (2026), 404–416**, DOI `10.1017/S0004972725100609`.

Cambridge lists online publication on 20 November 2025. The arXiv record `2411.12113` still has only v1 from 18 November 2024.

This distinction matters. The formal journal version explicitly formulates the **smooth-number** result for general nonexceptional bounded-conductor trace functions. Therefore the negative audit may **not** say that a reciprocal phase `e_p(r/c)` is outside the trace-function technology. It is not.

However, the journal article equally explicitly says that the key Type-I lemma behind its **squarefree** theorem is only available in the required form for Kloosterman sums, so Theorem 2.1 is not extended to arbitrary trace functions.

---

## 2. Exact theorem-interface table

| Route089 feature | SSW squarefree Theorem 2.1 | SSW smooth trace Theorem 2.2 | Verdict |
|---|---|---|---|
| modulus | fixed prime `p` | fixed prime `p` | Route denominator varies over squarefree composites; post-Cauchy `q=lcm(a1,a2)` is generically composite |
| averaged integer | Kloosterman argument `n` | positive `y`-smooth trace argument `n` | Route's critical squarefree variable is often the denominator/modulus; completion indices are not squarefree unit weights |
| arithmetic weight | `|mu(n)|` | indicator of smooth integers | neither is signed `mu(n)` |
| object | normalized Kloosterman sum | general nonexceptional trace function | reciprocal `e_p(r/c)` matches only the trace column, not squarefree theorem |
| short range | `n>=p^(1/2+2/ell)` | roughly starts at square-root scale under paper's hypotheses | symmetric completed Fourier length is exactly `sqrt(q)`; squarefree theorem misses it |
| arbitrary coefficients | no theorem of the needed completed bilinear form | no signed-Möbius arbitrary coefficient theorem | completed Möbius Fourier coefficients retain full `L^2` energy |
| modulus average | none | none | cannot restore the full varying `a`/`q` family without triangle/Cauchy losses |

Every possible direct identification misses at least one non-negotiable hypothesis.

---

## 3. Pre-Cauchy Route object: fraction is a trace, but the sign/modulus still kill SSW

On the favorable primitive `g=(a,c)=1` part of a smooth fixed-share `d>1` packet, Route088 gives

\[
\mathcal E(A,C)
\asymp
\frac DA
\sum_{a\asymp A}\mu(a)
\sum_{c\asymp C}\mu(c)
\sum_{0<|h|\lesssim H}
\nu_h(a,c)
 e\!\left(Nh\frac{\bar c}{a}\right),
\qquad H=\frac{AC}{N}.
\tag{3.1}
\]

For **prime** `a=p` and `(Nh,p)=1`,

\[
c\mapsto e_p(Nh/c)
\]

is a rational exponential trace function of bounded conductor. Thus a blanket statement "SSW is about Kloosterman sums, Route089 has a fraction, so it is irrelevant" would be false.

The actual failures are:

1. SSW Theorem 2.1 sums normalized Kloosterman sums against `|mu(c)|`, not the reciprocal trace against `mu(c)`.
2. SSW Theorem 2.2 allows the reciprocal trace, but sums it over positive smooth integers rather than with signed Möbius weight.
3. Route's denominator `a` is not restricted to primes; the full squarefree Möbius family contains semiprimes, near-primes and factor-rich composites.
4. Neither SSW theorem averages over these varying moduli.

The journal trace-function extension therefore creates a **real but nonmatching** interface, not a new Route089 box.

---

## 4. Squarefree means `|mu|`, not Möbius parity

SSW's squarefree sum has the form

\[
Q_{s,p}(X)=\sum_{n\le X}|\mu(n)|\,\mathrm{Kl}_{s,p}(n).
\]

Its proof uses

\[
|\mu(n)|=\sum_{d^2\mid n}\mu(d).
\]

The `mu(d)` inside this inclusion–exclusion is a square-divisor coefficient. It is **not** the parity sign of the original squarefree integer. There is no legal step converting this theorem into

\[
\sum_{n\le X}\mu(n)\,K(n)
\]

with the same bound merely because both vanish on nonsquarefree integers.

This distinction is exactly the distinction Route089 cannot afford to lose.

---

## 5. After Cauchy/completion the modulus becomes the wrong squarefree object

Cauchy in one Möbius variable and expansion produces

\[
q=\operatorname{lcm}(a_1,a_2)=\frac{a_1a_2}{(a_1,a_2)}.
\]

On the generic coprime squarefree pairs,

\[
\boxed{q=a_1a_2\asymp A^2},
\]

so `q` is squarefree **composite**. Completion in the residue variable gives

\[
\sum_c W(c/C)e\!\left(NK\frac{\bar c}{q}\right)
=
\frac Cq\sum_k\widehat W(kC/q)S(k,NK;q),
\tag{5.1}
\]

with

\[
R\asymp\frac qC\asymp\frac{A^2}{C},
\qquad
L\asymp\frac{A^2C}{N}.
\tag{5.2}
\]

SSW does **not** say: "if the modulus is squarefree, average Kloosterman sums modulo it." It says the opposite structural thing: **fix a prime modulus and average its argument over squarefree integers**.

Thus the most tempting title-level identification reverses the roles of modulus and argument.

CRT does not repair this. Factoring a composite reciprocal character into local prime-modulus characters leaves a product depending on the same `c`, with a modulus family varying with `a`; SSW has no theorem controlling that product while retaining the outer Möbius sign.

---

## 6. The completed indices also do not satisfy SSW's squarefree theorem

In (5.1), the Fourier variable `k` is an unrestricted dual integer with smooth Fourier coefficient. The other index is

\[
K=h_1a_2/r-h_2a_1/r,
\]

which is a sparse determinant difference, not a squarefree sequence.

There is no structural reason for either index to be squarefree. Decomposing one of them artificially into squarefree/nonsquarefree parts only bounds the selected component and leaves the complement.

SSW Theorem 2.1 is also not an arbitrary-coefficient bilinear estimate. Hence it cannot simply be applied to the sparse determinant coefficient sequence produced by the Route Cauchy step.

SSW Lemma 3.3 does allow one bounded outer coefficient in a Type-I Kloosterman sum, but it is still a **fixed-prime-modulus** theorem. Generic Route moduli (5.1) are composite. Prime moduli occur only in diagonal/high-overlap states, not in the relative-open generic pair family `q~A^2`.

---

## 7. Interval-length stress: the natural symmetric Fourier length is exactly excluded

On the symmetric high-high line

\[
A=C=N^t,
\]

one has generically

\[
q\asymp A^2,
\qquad
R=\frac{A^2}{C}=A=\sqrt q.
\]

SSW Theorem 2.1 requires, for a fixed even `ell`,

\[
X\ge q^{1/2+2/\ell}.
\]

Therefore the natural dual length `R=sqrt(q)` is **below every fixed-ell admissible range**.

At the first post-BC symmetric endpoint `t=17/33`, the longer determinant span is

\[
L=q^{9/17}.
\]

If one grants several false favorable hypotheses — pretend `q` is prime, pretend every determinant value is squarefree, erase the sparse/arbitrary coefficients — the optimal SSW Theorem 2.1 saving at length `q^(9/17)` is only

\[
q^{-0.014719\ldots}.
\]

The G167 restored post-Cauchy interface needs a fixed-modulus saving stronger than `q^{-1/4}` at the double-root calibration merely to cross the `N^1` scale. So even this fantasy near-root use is much too weak.

There is one instructive counter-calibration. At the entirely non-Route full length `X=q`, SSW with `ell=8` saves

\[
q^{-59/232}=q^{-0.25431\ldots},
\]

which is slightly stronger than `q^{-1/4}`. Were such a full-length squarefree prime-modulus object actually present, the G167 root baseline would formally become

\[
N^{9/8-59/464}=N^{463/464}.
\]

So the correct diagnosis is **interface irrelevance at the actual Route geometry**, not "SSW can never be numerically strong."

---

## 8. Normalization trap: SSW Kloosterman sums are normalized

For the classical two-dimensional case at prime modulus `p`, SSW uses normalized Kloosterman trace values, schematically

\[
\mathrm{Kl}_{2,p}(u)=p^{-1/2}S(1,u;p).
\]

The exact finite Fourier identity is therefore

\[
e_p(r\bar c)
=
\frac1p\sum_m S(m,r;p)e_p(-mc)
=
\frac1{\sqrt p}\sum_m \mathrm{Kl}_{2,p}(mr)e_p(-mc).
\tag{8.1}
\]

A proposed completion argument that quotes an SSW bound for normalized `Kl` and forgets the restoring factor `p^{1/2}` is invalid by a full square-root power. This normalization must be restored before comparing with the `N/log N` or power-saving Route targets.

Likewise, completing the signed Möbius `c`-sequence creates Fourier coefficients

\[
A_p(m)=\sum_c\mu(c)w(c)e_p(-mc),
\]

with exact Parseval energy

\[
\sum_{m\bmod p}|A_p(m)|^2
=p\sum_c|\mu(c)w(c)|^2\asymp pC.
\]

For `C~p`, `||A_p||_2~p`: the Möbius sign has become essentially full Fourier energy. SSW's unit squarefree theorem does not control this arbitrary coefficient family.

---

## 9. The direct signed-Möbius reciprocal theorem still does not extend Route089

The obvious loophole is Korolev–Shparlinski 2020, which directly proves for a nonexceptional bounded-conductor trace function modulo a fixed prime `p`, and `X>=p^(1/2+epsilon)`,

\[
\sum_{n\le X}\mu(n)K(n)
\ll
X\frac{\log\log p}{\log p}
\]

(up to the theorem's fixed-`epsilon` constant).

This includes `K(c)=e_p(r/c)` when `r not congruent 0 mod p`. Smooth dyadic `c` weights can be recovered by prefix differences/partial summation in the root geometry, so I do **not** reject this theorem on a technical interval-weight excuse.

But after restoring every Route factor on the prime-denominator slice,

\[
\frac DA
\times
\frac{A}{\log A}
\times H
\times
C\frac{\log\log A}{\log A}
=
AC\frac{\log\log A}{(\log A)^2},
\]

because `D=N/C` and `H=AC/N`.

Hence, symmetrically,

\[
\mathcal E_{a\ {m prime}}
\ll
N^{2t}\frac{\log\log N}{(\log N)^2}N^{o(1)}.
\]

This is below `N/log N` at `t=1/2`, but not for any fixed `t>1/2`. It certainly does not reach the first post-BC collar `t>17/33`.

More importantly, it says nothing about the composite squarefree denominator majority of the Route factor box. Stronger older fixed-prime power-saving trace results can improve this thin prime slice but do not change that structural failure.

Even a fictitious extension of the Korolev–Shparlinski logarithmic theorem to **all** squarefree composite denominators, followed by triangle aggregation in `a`, would give only

\[
AC\frac{\log\log A}{\log A};
\]

at `AC~N` this is still larger than `N/log N` by `loglog A`. A useful full theorem must therefore exploit cancellation across the varying modulus/Möbius family, not merely repeat a fixed-modulus estimate.

---

## 10. Strongest fully legal covered object

The answer depends on what counts as a Route089 **box**.

### Complete physical factor box

For a smooth dyadic/fixed-share factor box containing the full squarefree Möbius denominator family,

\[
\boxed{\text{none}.}
\]

SSW supplies no such theorem in any strict high-high relative-open region.

### Thin arithmetic subfamily

A fixed/varying **prime denominator** with `(Nh,p)=1` admits the signed Korolev–Shparlinski reciprocal-trace estimate; after restoring the outer prime family it gives (9.1). At the exact double root this is a legitimate `o(N/log N)` arithmetic slice.

But this is **not** a new Route089 factor box, does not include composite denominators, and is strategically dominated near the root by the already-certified direct Route088 Bettin–Chandee power saving.

The SSW smooth trace theorem also legally estimates positive smooth-number reciprocal-trace sub-sums at fixed prime modulus, but those are not signed Möbius sub-sums and cannot be substituted for the Route term.

---

## 11. What remains required

G177 reinforces the theorem shape already isolated by G167/G168 rather than opening a new region. A genuinely relevant future input would need one of:

1. a direct pre-Cauchy reciprocal-fraction/trace theorem that retains the signed Möbius coefficient and works uniformly over the varying squarefree composite denominator family;
2. a modulus-averaged theorem over structured composite moduli such as
   \[
   q=\operatorname{lcm}(a_1,a_2)
   \]
   that gains cancellation across the modulus-pair family instead of triangle-summing fixed-modulus estimates;
3. a different global high-high recombination (possibly with the Route085 centered atom) that avoids converting Möbius parity into full Fourier/Cauchy energy.

A theorem merely saying "Kloosterman sums cancel when their **argument** runs over squarefree/smooth integers modulo a fixed prime" does not address this obstruction.

All Route088 `h=0` local lattice mains, post-Cauchy degenerate/diagonal pieces, transition/endpoints, and the exact `d=1` centered atom remain in the appropriate global ledger. Nothing in G177 authorizes their deletion.

**Goldbach remains open.**
