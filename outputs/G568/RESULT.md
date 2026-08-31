# G568 RESULT — H4 good-arithmetic completed Möbius–prime branch

Date: 2026-08-31
Durable child: `goldbach-g568-260831`

## Verdict

**NEGATIVE THEOREM-ATTACHMENT CERTIFICATE + NEW PRIMITIVE-COLLAPSE LEMMA. No H4 deletion. Goldbach remains OPEN.**

Restrict to the Guo/KMT good arithmetic branch

\[
\rho_C:=\frac{q_0}{(q_0,C)}>\Omega,
\]

where the possible KMT exceptional real-character main cannot occur for any selected target divisor of `C`.

Starting from the exact G552 completed heavy-`d=1` projector,

\[
\mathcal T(C)
=
\sum_{u\asymp X}\mu(u)
\sum_{n\asymp Y}\mu(n)
\sum_{r\mid(Bu,C)}\mu(r)
\Lambda\!\left(\frac Cr-\frac{Bu}{r}n\right)W_{u,n,r},
\tag{568.1}
\]

with

\[
B,X=N^{o(1)},\qquad BXY\asymp C,
\tag{568.2}
\]

G568 proves a useful additional reduction. Put

\[
q=Bu,\qquad g=(q,C),\qquad m=C-qn.
\]

Then `g|m`. For every divisor `r|g` with `mu(r) != 0`,

\[
\gcd\!\left(\frac qr,\frac Cr\right)=\frac gr.
\tag{568.3}
\]

If `r<g` and the corresponding von Mangoldt factor is nonzero, then

\[
\frac mr=p^j
\]

for a prime `p`; because `g/r | m/r`, this forces

\[
\boxed{\frac gr=p^e.}
\tag{568.4}
\]

Thus every nonprimitive divisor-correction term is supported only on a one-prime-power layer. For fixed `(u,r)` there are only `O(log C)` possible exponents, so after the complete `u=N^{o(1)}` and divisor restoration these terms are `N^{o(1)}` and are fixed-power negligible relative to the macroscopic `XY` target.

Consequently the only macroscopic completed face is

\[
\boxed{
r=g=(Bu,C),
}
\tag{568.5}

and it occurs only when `g` is squarefree, because its coefficient is `mu(g)`. Prime powers with exponent at least two inside this primitive face contribute at most `C^{1/2+o(1)}`, again fixed-power negligible. Therefore, up to a fixed-power-negligible error, (568.1) is the prime-supported primitive reflected correlation

\[
\boxed{
\sum_{\substack{u\asymp X\\g=(Bu,C)\ \mathrm{squarefree}}}
\mu(u)\mu(g)
\sum_{n\asymp Y}
\mu(n)
\Lambda\!\left(
\frac Cg-\frac{Bu}{g}n
\right)W_{u,n},
}
\tag{568.6}
\]

where

\[
\gcd\!\left(\frac{Bu}{g},\frac Cg\right)=1.
\tag{568.7}
\]

Equivalently, with

\[
a=\frac{Bu}{g},\qquad c=\frac Cg,
\]

the dominant inner sum is

\[
\boxed{
\sum_{\substack{p\ \mathrm{prime}\\p\equiv c\pmod a}}
(\log p)\,
\mu\!\left(\frac{c-p}{a}\right)\widetilde W_u(p),
\qquad (a,c)=1,\quad a=N^{o(1)}.
}
\tag{568.8}
\]

This is the sharpest completed good-branch theorem interface found by G568.

The good arithmetic hypothesis propagates to every such primitive target: since `g|C`,

\[
(q_0,C/g)\mid(q_0,C),
\]

hence

\[
\boxed{
\frac{q_0}{(q_0,C/g)}\ge
\frac{q_0}{(q_0,C)}>\Omega.
}
\tag{568.9}
\]

So the KMT exceptional main is genuinely absent on every surviving primitive face.

However, **no audited unconditional theorem gives the requested arbitrary-log bound for (568.6) or even for one fixed primitive inner sum (568.8).** The simplest slope-one model is already

\[
\sum_n\mu(n)\Lambda(c-n),
\tag{568.10}
\]

a single fixed-target reflected Möbius–prime correlation. Removing the possible exceptional character does not supply cancellation for this additive correlation.

The main source-level obstructions are:

1. **KMT/Guo good arithmetic is not a global zero-free hypothesis.** It removes the real-character main in the specific progression-Fourier calls whose moduli are tied to the selected shift/target. A Landau–Page conductor may still exist. A new Vaughan/dispersion proof introduces unrelated moduli and cannot simply assume every such `L(s,chi)` is zero-free.
2. **Even if no exceptional conductor existed at all, the fixed reflected Type-II correlation remains.** Zero-density/Siegel–Walfisz estimates control one-variable character/AP sums; they do not estimate the balanced additive coupling `mu(n) Lambda(c-an)`.
3. **`a=N^{o(1)}` is not logarithmically harmless.** A subpower quantity may be larger than every fixed power of `log N`. Thus the H4 statement `B,X=N^{o(1)}` does not put all slopes into a pointwise Siegel–Walfisz range, nor may its dependence be silently absorbed into an arbitrary `log^{-A}N` target.
4. **Assing–Blomer–Li Titchmarsh theorems have the wrong second coefficient.** Their primary theorem handles `Lambda(n) tau(sigma n+f)` and fixed small-conductor character convolutions. Their arbitrary divisor-bounded sequences occur after dispersion/Cauchy in a prime-AP discrepancy theorem; this is not a black-box signed theorem for (568.8).
5. **Lichtman proves shifted-prime Möbius cancellation only after averaging the additive shift.** His primary theorem gives cancellation for all but a tiny exceptional set of shifts `h<=H`. G568 has one adversarial reflected target `c`; varying `u` changes the slope `a`, not an additive shift, and `X=N^{o(1)}` need not even provide a long averaging family.
6. **The current Carella fixed-shift claim is conditional.** The current arXiv version of `2206.12956` explicitly states Theorem 1.1 under its new Hypothesis 2.1, a shifted-prime progression-distribution hypothesis. It is therefore not an unconditional attachment; moreover its geometry is ordinary `p+h`, not the fixed reflection (568.8).
7. **Ordinary circle norms are critical.** For fixed `(u,g)`, (568.6) is the `c`-th Fourier coefficient of a Möbius polynomial and a prime polynomial. Raw `L^2 x L^2` gives only
   \[
   \ll (YC)^{1/2}(\log C)^{O(1)}
   =Y\,N^{o(1)},
   \]
   at the H4 subpower slope scale, not `Y log^{-A}N`. Davenport-type `L^infty` cancellation for the Möbius polynomial paired with an `L^1` prime norm is worse. The good branch cleans the relevant major-arc exceptional main but does not produce the missing coupled minor-arc gain.
8. **First positive dispersion spends the needed sign.** Cauchy/dispersion creates a diagonal of natural completed size. Off-diagonal Kloosterman technology can then be strong, but paying the diagonal nonnegatively leaves no arbitrary-log room. This is an architecture warning, not a lower bound for the true signed sum.

Hence the good arithmetic branch is cleaner than the full G552 completed target, but its analytic core is still a genuinely fixed-target Möbius–prime correlation.

Finally, G568 makes **no physical-cell inference**. Even a future bound for the untwisted completed primitive sum (568.6) would not by itself control the original dyadic `(K,Q)` cell. G552 showed that exact ratio localization requires the Mellin-twisted projectors

\[
\mathcal P_q^{(\tau)}(m)
=
\sum_{kE=m\atop(k,q)=1}
\mu(E)(\log k)(k/E)^{i\tau},
\]

uniformly for `|tau|<=log^D N`; for `tau != 0` the Dirichlet series is

\[
-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)},
\]

which is no longer prime-supported. G568 proves no such ratio-twist stability. Therefore no cancellation from a completed theorem may be assigned to one physical factor cell here.

---

## 1. Exact primitive-collapse lemma

### Lemma 568.A

Let `q,C` be positive integers, `g=(q,C)`, and let `m=C-qn>0`. Define

\[
K_{q,C}(n)=
\sum_{r\mid g}\mu(r)\Lambda(m/r).
\tag{568.11}
\]

For a term with `mu(r) != 0`:

- if `r=g`, then it is primitive and has coefficient `mu(g)`;
- if `r<g` and it is nonzero, then `g/r` is a prime power.

**Proof.** Since `g|q,C`, also `g|m`. For `r|g`,

\[
\gcd(q/r,C/r)=g/r,
\]

and `g/r | m/r`. If `Lambda(m/r) != 0`, then `m/r=p^j` for some prime `p`. Every divisor of `p^j` is a power of `p`, so `g/r=p^e`. This proves the claim. `r=g` is the unique divisor for which the residual gcd equals one. ∎

### Aggregate consequence

If `r<g` survives, the prime `p` is fixed by `g/r`, and

\[
C/r-(q/r)n=p^j.
\]

There are only `O(log C)` exponents `j` and at most one `n` for each. Thus the total nonprimitive mass is bounded by

\[
X\,N^{o(1)}(\log C)^{O(1)}=N^{o(1)}.
\tag{568.12}
\]

The primitive `r=g` term is present only if `mu(g) != 0`, i.e. if `g` is squarefree.

Removing the `p^j`, `j>=2`, part of its `Lambda` weight costs

\[
\ll X C^{1/2+o(1)}=C^{1/2+o(1)}.
\tag{568.13}
\]

By `BXY~C` with `B,X=N^{o(1)}`, both (568.12) and (568.13) are fixed-power negligible relative to `XY` on the heavy H4 bulk.

The G552 boundary atom

\[
1_{C-Bun\mid Bu}\mu(C-Bun)\log(C-Bun)
\]

is absent on the macroscopic bulk and is not silently discarded at endpoints outside that support statement.

---

## 2. Good arithmetic survives primitive collapse

Let the possible global KMT exceptional conductor be `q0`. Guo's primary exceptional-set structure is

\[
\mathcal E_R
=
\{h:q_0/(q_0,h)\le\Omega\}.
\]

G568 assumes `rho_C>Omega`. For every `g|C`,

\[
(q_0,C/g)\mid(q_0,C),
\]

so the residual conductor at `C/g` is at least `rho_C`. Thus all targets occurring in the primitive collapse remain outside the exceptional set.

This is a real positive simplification: **there is no hidden real-character main left to subtract in (568.6).** It does not, however, furnish the cancellation estimate itself.

---

## 3. Why zero-density does not finish the primitive core

One can rewrite the dominant inner sum as

\[
S_{a,c}
=
\sum_{n\asymp Y}\mu(n)\Lambda(c-an)W(n),
\qquad(a,c)=1,\quad a=N^{o(1)}.
\tag{568.14}
\]

or as the prime sum (568.8).

Classical zero-density/Siegel–Walfisz technology controls sums such as

\[
\sum_{m\le z}\Lambda(m)\chi(m)
\]

or prime discrepancies in fixed residue classes. The coefficient

\[
\mu((c-p)/a)
\]

is neither a Dirichlet character in `p` nor a fixed divisor/character convolution.

Opening `Lambda` by Vaughan/Heath–Brown merely relocates the problem. Small-divisor pieces lead to progression sums, but the balanced pieces contain two divisor variables tied by

\[
de+an=c,
\]

with `mu(n)` still signed. They are fixed-target Type-II correlations, not one-variable zero-density sums. The good-branch condition removes a specific KMT character main; it does not eliminate this bilinear additive geometry.

Even the hypothetical stronger assumption “there is no exceptional real zero anywhere in the relevant conductor range” would not turn such a Type-II sum into a known zero-density theorem.

---

## 4. Primary-source theorem ledger

### Klurman–Mangerel–Teräväinen

Primary source: *Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280 / Proc. LMS 127 (2023), cached at `outputs/G238/sources/kmt/`.

Their Parseval/variance results remove all but the most correlated character. In the Möbius specialization (`mainthms.tex`, proof of `cor_mobius`), Landau–Page and Siegel isolate a possible real conductor `q0`, and for moduli not divisible by it they prove strong character-sum bounds. This is exactly the input Guo globalizes.

The theorem remains a progression/short-interval variance theorem for a multiplicative function. It does not contain an additional `Lambda(c-an)` prime selector at one fixed reflected target.

### Guo 2026 v3

Primary source: Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, cached archive from G520.

Section 9 explicitly proves that if `q0` does not divide the relevant modulus, the KMT character main is absorbed; its global exceptional set is exactly governed by `q0/(q0,h)<=Omega`. The outer-uniform progression Fourier theorem is then strong for all nonexceptional shifts.

This validates the G568 branch split. It does not state a pointwise theorem for (568.14); the strong Chowla conclusions retain a growing-shift/translation averaging resource.

### Assing–Blomer–Li

Primary source: Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915.

The Titchmarsh applications treat `Lambda(n) tau(sigma n+f)` and `(chi_1*chi_2)(sigma n+f)`. Their Type-II proposition permits divisor-bounded arbitrary sequences inside an already transformed averaged discrepancy, after Cauchy/dispersion. That proposition is not a direct estimate for the signed fixed-target form (568.14).

### Lichtman

Primary source: Jared Duker Lichtman, *Averages of the Möbius Function on Shifted Primes*, arXiv:2009.08969v2 / QJM 73 (2022).

The paper explicitly describes individual fixed-shift cancellation on primes as a folklore conjecture and proves an averaged-shift theorem. The primary TeX theorem states cancellation for all but `O_K(H(log X)^-K)` shifts under the required growing-shift hypothesis.

No shift average in that theorem is available from a single fixed reflected target `c`; the H4 `u`-family changes slopes rather than translating the prime argument.

### Carella current arXiv version

N. A. Carella, arXiv:2206.12956, current arXiv HTML inspected 2026-08-31. The current text labels its fixed-shift Theorem 1.1 as conditional on Hypothesis 2.1, a new shifted-prime progression distribution assumption. It is therefore not an unconditional closure theorem for G568.

---

## 5. Circle and dispersion ledger

For fixed primitive `(a,c)`, write

\[
M_a(\alpha)=\sum_{n\asymp Y}\mu(n)W(n)e(an\alpha),
\qquad
L(\alpha)=\sum_m\Lambda(m)V(m)e(m\alpha).
\]

Then `S_{a,c}` is a Fourier coefficient of `M_a L`.

Parseval gives

\[
\|M_a\|_2^2\ll Y,
\qquad
\|L\|_2^2\asymp C\log C,
\]

up to inherited smooth/divisor factors. Hence separated Cauchy gives only

\[
|S_{a,c}|\ll (YC\log C)^{1/2}.
\tag{568.15}
\]

Since the H4 slope is subpower and `Y=C N^{-o(1)}`, this is only `Y N^{o(1)}` at fixed-power resolution, not an arbitrary logarithmic saving.

The good branch is useful on the major arcs because there is no exceptional KMT main. But the missing estimate is a **coupled minor-arc / signed Type-II estimate**, not another exceptional-zero cleanup.

Similarly, dispersion after squaring creates a natural self-diagonal. A proof that estimates this positive diagonal independently cannot obtain the desired `log^{-A}` gain; a successful dispersion theorem would have to preserve enough signed off-diagonal cancellation to beat the centered/natural scale. No audited source supplies that theorem for (568.14).

---

## 6. The exact future theorem after G568

The completed good branch no longer needs a divisor sum at its macroscopic level. A sufficient completed theorem is:

> For every fixed `A>0`, uniformly over the legal H4 good-branch tensors, fixed adversarial `C`, `B,X=N^{o(1)}`, and
> \[
> g=(Bu,C),\quad g\ \text{squarefree},\quad
> a=Bu/g,\quad c=C/g,
> \]
> prove
> \[
> \boxed{
> \sum_{u\asymp X}\mu(u)\mu(g)
> \sum_{n\asymp Y}\mu(n)\Lambda(c-an)W_{u,n}
> \ll_A XY(\log N)^{-A}.
> }
> \tag{568.16}
> \]
> The estimate is pointwise in `C`; no target average may be introduced.

The prime-power and nonprimitive divisor corrections can then be restored at fixed-power-negligible cost by Lemma 568.A.

For the **physical dyadic H4 cell**, (568.16) is still insufficient. One additionally needs the ratio-twisted/localized analogue demanded by G552, uniformly over the Mellin-frequency family. G568 does not certify that extra gate.

---

## 7. Finite guardrail

A task-local checker exhaustively tested small `(C,B,u,n)` tuples and verified:

1. the divisor-correction identity in the coordinates `m=C-Bun`, `g=(Bu,C)`;
2. every nonzero nonprimitive `r<g` term satisfies `g/r = p^e` for a single prime `p`;
3. the unique primitive residual-gcd-one divisor is `r=g`;
4. finite enumeration produced 29,346 nonzero divisor cells, including 5,378 nonprimitive cells, with no violation of the prime-power support lemma.

These finite checks certify algebra only, not asymptotic cancellation.

---

## Classification

| Claim | G568 verdict |
|---|---|
| good branch removes the KMT exceptional main for every surviving target divisor | **YES / proved from Guo structure + divisor monotonicity** |
| nonprimitive `r<g` divisor corrections are prime-power sparse | **YES / proved lemma + finite checked** |
| completed macroscopic divisor sum reduces to primitive `r=g` when `g` is squarefree | **YES, modulo fixed-power-negligible prime powers** |
| primitive completed core is (568.8) | **YES / exact change of variables** |
| `B,X=N^{o(1)}` place all slopes in a pointwise SW/polylog range | **NO** |
| KMT/Guo good branch is a global zero-free hypothesis | **NO** |
| ABL directly estimates the primitive core | **NO** |
| Lichtman supplies the fixed adversarial target | **NO; shift average required** |
| Carella 2206.12956 is an unconditional fixed-shift theorem | **NO; current theorem assumes Hypothesis 2.1** |
| separated circle norms give arbitrary-log saving | **NO; critical at power scale** |
| ordinary first-Cauchy dispersion gives arbitrary-log saving | **NO audited theorem; diagonal already natural scale** |
| completed good-branch H4 deletion | **NOT PROVED** |
| physical dyadic H4 deletion | **NOT PROVED; ratio-twist gate also remains** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The good arithmetic branch is materially cleaner than the full completed H4 projector: the exceptional character disappears, and G568 collapses the entire macroscopic divisor correction to one primitive reflected Möbius–prime face per `u`. But this exposes, rather than solves, the true analytic obstruction:

\[
\boxed{
\sum_n\mu(n)\Lambda(c-an),
\qquad (a,c)=1,\quad a=N^{o(1)},\quad c\text{ fixed adversarial}.
}
\]

No audited unconditional zero-density, Titchmarsh, shifted-prime, circle, or dispersion theorem provides arbitrary-log cancellation for this fixed reflected correlation. Absence of the exceptional KMT main is therefore **necessary cleanup, not the missing cancellation theorem**.

**Goldbach remains OPEN.**
