# G357 RESULT — hostile blind rederivation of Route142 universal reduced principal cancellation

## Verdict

**The literal universal Route142 statement is FALSE as written, but its intended Route138/large-`M` application is valid after one explicit scope correction.**

The exact factorization of the reduced AP/Maynard principal term is correct. The Mellin normalization is legal, the coprimality factors exactly, the `kappa=mu*mu` hyperbola argument is correct, repeated prime-square contributions are preserved, G323.A applies uniformly to the long Möbius factor, and all reciprocal modulus/tensor/dyadic family losses are only polylogarithmic.

The first fatal point is the word **universal**. Route142's proof suddenly invokes the Route138 fact

\[
M\ge N^{2/5+\delta_0},
\]

but the headline and Section 3 claim cancellation for *any* reduced squarefree modulus subfamily in a central/macroscopic Route125 box. Central/macroscopic Route125 geometry by itself does **not** force `M` to be long. A fixed-small-`M` box is legal and has a principal term of order `N`, not `N/log^A N`.

The corrected statement is:

> For every fixed `J` and fixed smooth-complexity class, there is
> \[
> E_J=\exp(C_J(\log\log N)^2)
> \]
> such that the Route142 reduced squarefree principal cancellation holds uniformly once
> \[
> \boxed{\sqrt M\gg E_J}
> \]
> (equivalently `M >= exp(O_J((loglog N)^2))`).
> In particular it holds with enormous room in every fixed-margin Route138 box, where `M>=N^{2/5+delta_0}`.

Thus the **current Maynard exterior use of Route142 survives**. What fails is only the stronger claim that the principal can be deleted in every central/macroscopic Route125 box regardless of the `kappa` length.

Goldbach remains **OPEN**.

---

## 1. Starting principal and exact factorization

Write

\[
L=\log N,
\qquad \kappa=\mu*\mu.
\]

A Route125 lifted smooth box is

\[
-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W(a,b,m,f),
\tag{1.1}
\]

with `a~A`, `m~M`, `f~F`, and both additive shares macroscopic. On a reduced modulus,

\[
(a,N)=1,
\qquad mf\equiv N\pmod a,
\qquad b=\frac{N-mf}{a}.
\]

Maynard Proposition 5.3 subtracts exactly the principal

\[
\frac{1}{\phi(a)}
\sum_{(mf,a)=1}\beta_m\alpha_f
\tag{1.2}
\]

from the product-progression sum. After legal tensor separation, one mode has

\[
\beta_m=\kappa(m)(m/M)^{it_m}w_m(m/M),
\qquad
\alpha_f=(f/F)^{it_f}w_f(f/F),
\tag{1.3}
\]

up to a separated modulus factor and the one external logarithmic normalization discussed below.

The factorization is purely algebraic:

\[
(mf,a)=1
\iff (m,a)=1\text{ and }(f,a)=1.
\]

Therefore

\[
\boxed{
P_a=rac1{\phi(a)}K_a(M,t_m)F_a(F,t_f),
}
\tag{1.4}
\]

where

\[
K_a(M,t)=\sum_{(m,a)=1}\kappa(m)(m/M)^{it}w_m(m/M),
\tag{1.5}
\]

and

\[
F_a(F,t)=\sum_{(f,a)=1}(f/F)^{it}w_f(f/F).
\tag{1.6}
\]

No fixed-target additive relation remains inside either factor. The target `N` may still occur as a smooth parameter in the Mellin amplitude and separated modulus weight, but it no longer couples `m` to `f` arithmetically.

This part of Route142 is correct, and squarefreeness of `a` is not needed for (1.4) itself.

---

## 2. Log normalization is legal

On a central/macroscopic box,

\[
ab\gg N L^{-C},\qquad mf\gg N L^{-C},
\]

so

\[
\log(mf)\asymp L.
\]

One may write exactly

\[
\frac{\log b\log f}{\log(mf)}
=L\left(\frac{\log b}{L}\right)
 \left(\frac{\log f}{L}\right)
 \left(\frac{L}{\log(mf)}\right).
\tag{2.1}
\]

The factor outside is only one power of `L`. The three normalized factors are bounded by polylogarithms; if `f=1`, `log f=0`, so there is no singularity.

After putting `b=(N-mf)/a`, derivatives in logarithmic coordinates introduce ratios such as

\[
\frac{mf}{N-mf}.
\]

Because both additive shares are at least `N/L^C`, all fixed-order derivatives cost only `L^{O(1)}`. Hence the normalized coupled weight is a smooth compactly supported function with logarithmic-coordinate derivatives bounded by fixed powers of `L`.

So the raw logarithmic factor is not a defect. In every final estimate one simply asks for one spare logarithm to restore the external `L` in (2.1).

---

## 3. Polylogarithmic Mellin cutoff is sufficient

Let `G_N(u,v,w)` be the normalized coupled weight in scaled variables `(a/A,m/M,f/F)`. Suppose its derivatives of total order `r` are bounded by `L^{C_0 r+C_1}`, as supplied by the macroscopic support.

Repeated integration by parts in logarithmic coordinates gives, schematically,

\[
|\widehat G(t)|
\ll_r L^{C_0r+C_1}(1+|t|)^{-r}
\]

in each Mellin variable. Choose a cutoff

\[
T=L^D
\]

with `D>C_0+10`. Taking the integration-by-parts order sufficiently large in terms of the desired final `J` makes the omitted region `max|t_i|>T` contribute `O(L^{-J})`, even after the crude polynomial cardinality of the original box is restored.

Thus Route142 may legitimately restrict to

\[
|t_a|,|t_m|,|t_f|\le L^D.
\tag{3.1}
\]

On this range all normalized derivatives of the twisted weights remain `L^{O(1)}`. The Mellin transform has `L^{O(1)}` total `L^1` mass after taking enough fixed derivatives. One should integrate the modewise estimate against this `L^1` mass; there is no need to pretend the continuous transform literally consists of only finitely many modes. A finite polylog-size approximation is also possible if desired.

This audit is positive.

---

## 4. Correct long-`kappa` lemma

Assume now that `a` is squarefree. Open

\[
\kappa(m)=\sum_{uv=m}\mu(u)\mu(v).
\tag{4.1}
\]

The coprimality condition factors again:

\[
(uv,a)=1\iff (u,a)=(v,a)=1.
\]

Choose one smooth hyperbola partition

\[
1=\chi(u/v)+\chi(v/u)
\]

with bounded overlap. In the first part `u\ll v`; because `uv\asymp M`,

\[
u\ll\sqrt M,
\qquad
v\asymp X_u:=M/u\gg\sqrt M.
\tag{4.2}
\]

For fixed live `u`, the `v`-weight is a normalized smooth dyadic weight at scale `X_u`. The Mellin twist contributes derivatives bounded by powers of `1+|t_m|`, hence by `L^{O(1)}` under (3.1).

G323.A says that for every squarefree `q<=N`, every normalized smooth dyadic `V`, and

\[
X\ge E_J:=\exp(C_J(\log\log N)^2),
\]

one has

\[
\sum_r\frac{\mu(qr)}rV(r/X)\ll_J L^{-J}.
\tag{4.3}
\]

Replacing `V(x)` by `xV(x)` gives exactly

\[
\sum_r\mu(qr)V(r/X)\ll_J X L^{-J}.
\tag{4.4}
\]

Since `a` is squarefree,

\[
\mu(av)=\mu(a)\mu(v)1_{(v,a)=1}.
\tag{4.5}
\]

Thus (4.4), with `q=a`, bounds the inner `v` sum whenever

\[
X_u\gg\sqrt M\ge E_J.
\tag{4.6}
\]

For each fixed `u`,

\[
\sum_v\mu(v)1_{(v,a)=1}W_u(v)
\ll_J \frac{M}{u}L^{-J-10}.
\]

Summing the outer variable loses only

\[
\sum_{u\ll\sqrt M}\frac{|\mu(u)|}{u}\ll \log M\ll L.
\]

The symmetric half is identical. Hence

\[
\boxed{K_a(M,t)\ll_J M L^{-J}}
\tag{4.7}
\]

uniformly in squarefree `a<=N` and all retained Mellin twists, provided (4.6) holds after requesting spare logarithms.

This is the correct proof of the Route142 `kappa` cancellation.

### Exact threshold

The proof requires only

\[
\boxed{M\ge E_J^2=\exp(O_J((\log\log N)^2)),}
\tag{4.8}
\]

not the much stronger power lower bound of Route138. But it does require *some* long-`M` hypothesis. Central/macroscopic additive-share geometry alone does not supply (4.8).

In every fixed-margin Route138 box,

\[
M\ge N^{2/5+\delta_0},
\]

so (4.8) holds with overwhelming room. Therefore the intended Route138 principal deletion is sound.

---

## 5. Repeated prime powers are retained correctly

The local values are

\[
\kappa(p)=-2,
\qquad
\kappa(p^2)=1,
\qquad
\kappa(p^e)=0\ (e\ge3).
\tag{5.1}
\]

The proof above never writes the false identity `kappa(am)=kappa(a)kappa(m)` across a shared prime. When (4.1) is opened, `u` and `v` are **not** required to be coprime. A prime square in `m` is represented by the legitimate diagonal contribution in which the same prime divides both `u` and `v`.

For example,

\[
\kappa(4)=\mu(2)\mu(2)=1,
\]

whereas

\[
\kappa(2)^2=4.
\]

The smooth hyperbola partition includes the diagonal and therefore keeps this contribution. This requested audit passes.

`outputs/G357/checker.py` verifies the convolution identity and the prime-power local values for a finite range.

---

## 6. The modulus reciprocal mass is harmless

The second tensor factor requires no cancellation:

\[
|F_a(F,t)|\ll F L^{O(1)}.
\]

After absorbing its fixed smooth-complexity loss into spare logarithms, (4.7) gives

\[
|P_a|\ll_J \frac{MF}{\phi(a)}L^{-J}.
\tag{6.1}
\]

For a dyadic block `a~A`, Rosser--Schoenfeld Theorem 15 gives

\[
\frac a{\phi(a)}\ll\log\log(3a).
\]

Hence

\[
\sum_{A<a\le2A}\frac1{\phi(a)}
\le
\sup_{a\sim A}\frac a{\phi(a)}
\sum_{A<a\le2A}\frac1a
\ll\log\log(3N).
\tag{6.2}
\]

This is already more than sufficient. In fact the true dyadic average is bounded more sharply, but no sharper form is needed.

Since a macroscopic product-share box has

\[
MF\ll N
\]

(and `MF=N^{1+o(1)}` in exponent notation), the complete squarefree reduced subfamily satisfies

\[
\sum_{a\in\mathcal A}|P_a|
\ll_J NL^{-J}
\tag{6.3}
\]

under the long-`M` condition (4.8).

Reducedness `(a,N)=1` is needed for the Maynard discrepancy attachment because the residue `N mod a` must be primitive. It is not needed for the algebraic product factorization (1.4). Squarefreeness is used in the direct invocation (4.5); for a more general modulus the same coprime condition could be phrased using `rad(a)`, but that extension is outside the literal task.

---

## 7. Selected-factor, dyadic, and tensor family ledger

No polynomial family loss is hidden in the corrected statement.

1. **Dyadic `(A,B,M,F)` boxes.** Standard decomposition over polynomial ranges contributes at most `L^{O(1)}` cells.
2. **Log normalization.** Restoring (2.1) costs one external `L`.
3. **Mellin/tensor separation.** The retained transform has `L^{O(1)}` `L^1` mass; the tail is arbitrary-log small after choosing the polylog cutoff and enough integrations by parts.
4. **Hyperbola split.** One bounded-overlap smooth partition suffices. If one further dyadically resolves `u`, there are only `O(L)` pieces.
5. **Modulus subfamily.** Equation (6.2) controls even the full dyadic squarefree family absolutely.
6. **Selected Maynard factor scale.** Route138 uses a deterministic selected factorization/scale. There is therefore no pointwise `tau(a)` restoration.
7. **Even without deterministic selection**, a fixed pair of dyadic factor ranges has harmless reciprocal mass: `phi(q1 q2)>=phi(q1)phi(q2)`, so
   \[
   \sum_{q_1\sim Q_1,q_2\sim Q_2}\frac1{\phi(q_1q_2)}
   \le
   \left(\sum_{q_1\sim Q_1}\frac1{\phi(q_1)}\right)
   \left(\sum_{q_2\sim Q_2}\frac1{\phi(q_2)}\right)
   \ll (\log\log N)^2.
   \]

Thus every family count in the *corrected long-`M` theorem* is absorbable by requesting spare powers in G323.A.

---

## 8. First fatal point in the universal claim

Route135 defines a central/macroscopic Route125 box by conditions on the two additive shares and by the square-root lower collar on `A`. It does **not** impose a lower bound on the individual `kappa` scale `M`.

Route142 Section 2 then says, in effect,

> "Because Route138 has `M>=N^{2/5+delta_0}`, every long hyperbola variable is large enough."

That statement proves the lemma in the **Route138** region. It does not prove the preceding universal claim for every central/macroscopic Route125 box.

This is not merely a missing proof. The universal statement is actually false.

---

## 9. Explicit fixed-small-`M` counterexample

Take a fixed refined dyadic `M` cell isolating

\[
m=3,
\qquad \kappa(3)=-2.
\]

Let

\[
A\asymp N^{1/2}
\]

and take as the reduced squarefree modulus subfamily all primes

\[
p\in[A,2A],\qquad p\nmid 3N.
\]

Choose a positive smooth `f`-weight supported inside

\[
\frac N9<f<\frac N8.
\]

Then

\[
\frac N3<mf<\frac{3N}{8},
\qquad
\frac{5N}{8}<N-mf<\frac{2N}{3}.
\]

Thus both additive shares are genuinely macroscopic. Moreover

\[
b=\frac{N-3f}{p}\asymp N^{1/2},
\]

so this is a central Route125 geometry, not an endpoint collar.

For this fixed `m`, the raw AP principal has one sign, and its absolute value for a prime modulus `p` is

\[
Q_p
=
\frac{2}{p-1}
\sum_{\substack{f\in I\\(3f,p)=1}}
\frac{\log((N-3f)/p)\,\log f}{\log(3f)}\,W_f(f).
\tag{9.1}
\]

On a fixed interior plateau of `I=(N/9,N/8)`,

\[
\log((N-3f)/p)\gg L,
\qquad
\frac{\log f}{\log(3f)}\gg1,
\]

and all but `O(N/p)` of the `\asymp N` integers in the interval are coprime to the prime `p`. Therefore

\[
Q_p\gg \frac{NL}{p}.
\tag{9.2}
\]

Rosser--Schoenfeld Corollary 3, printed p.69, gives explicitly

\[
\pi(2A)-\pi(A)>\frac{3A}{5\log A}
\]

for sufficiently large `A`. At most `O(1)` primes in this interval divide the fixed integer `3N`. Hence there are `\gg A/L` admissible reduced prime moduli, and (9.2) yields

\[
\boxed{
\sum_{p\in\mathcal A}Q_p\gg N.
}
\tag{9.3}
\]

After removing the one external logarithm from (2.1), the normalized principal is still `\gg N/L`. Either form contradicts an arbitrary-log estimate `O_J(NL^{-J})`.

So no theorem can say that *every* central/macroscopic reduced squarefree modulus subfamily has a negligible principal solely because of `kappa` cancellation. The `kappa` scale must actually be long.

The finite checker gives the same phenomenon with sharp plateau weights:

- `N=20000`: principal / `N` about `0.0128`;
- `N=80000`: principal / `N` about `0.0128`;
- in both cases the value already exceeds `N/log^2 N` by a wide margin.

The finite computation is corroboration only; (9.1)--(9.3) are the asymptotic refutation.

---

## 10. Independent audit of G323.A use

The use of G323.A in the corrected range is legitimate.

For squarefree `q`,

\[
\mu(qr)=\mu(q)\mu(r)1_{(r,q)=1}.
\]

G323.A derives uniform harmonic cancellation by expanding the coprimality restriction through the semigroup generated by primes dividing `q`. Its two external analytic inputs withstand direct primary-source inspection:

1. Lee--Leong Theorem 1.1 gives, for every fixed `x_0>=e^{363.11}`,
   \[
   |M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x})
   \quad(x\ge x_0).
   \]
   At a scale `X>=exp(C(loglog N)^2)`, this is stronger than any prescribed fixed power of `1/log N` after choosing `C` in terms of the requested exponent.
2. Rosser--Schoenfeld Theorem 15 gives the required uniform bound `q/phi(q)<<loglog(3q)` for the reciprocal mass of the `q`-smooth semigroup.

The polylog Mellin twist simply changes the normalized derivative constant in G323.A and is absorbed by choosing its parameter `C(J,C_W)` larger. There is no average over `a` or over the Goldbach target `N` in this step.

---

## 11. Primary-source ledger

### Lee--Leong

Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4, 26 July 2024.

Local PDF:
`outputs/G357/sources/lee_leong_2208.06141v4.pdf`

SHA-256:
`5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`

Exact input: **Theorem 1.1, printed p.1**. It is an ordinary pointwise Mertens-function estimate; there is no Goldbach-target average and no modulus/residue hypothesis.

### Rosser--Schoenfeld

J. Barkley Rosser and Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64--94.

Local PDF:
`outputs/G357/sources/rosser_schoenfeld_1962.pdf`

SHA-256:
`8e37b06f82e09421bceb2502578c47b61469141f0287e6acedb70e01765ab556`

Inputs used:

- **Corollary 3, printed p.69, (3.8)**: a lower bound for `pi(2x)-pi(x)`, used only to make the small-`M` counterexample asymptotic;
- **Theorem 15, printed pp.71--72, (3.40)--(3.42)**: the explicit `n/phi(n)` upper bound, used for G323.A and the dyadic reciprocal modulus mass.

### Maynard

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1, 15 June 2020.

Local PDF:
`outputs/G357/sources/maynard_2006.08250v1.pdf`

SHA-256:
`561508e19cd9b56a8cbb68be5c238b213f58aa3973dbec3eb201b7834ad56f4c`

Exact locations:

- **Definition 1, printed p.8, (4.1)**: the Siegel--Walfisz coefficient condition;
- **Proposition 5.3, printed p.9**: the Type-II estimate near `x^(1/2)`. Its displayed discrepancy subtracts exactly
  \[
  \frac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)},
  \]
  validating the principal form (1.2), and its residue suprema require primitive residues.

Maynard supplies the centered discrepancy estimate in Route138; it does not supply the principal cancellation proved here under the long-`M` hypothesis.

Relevant pages were rendered and visually inspected under `outputs/G357/sources/rendered/`.

---

## 12. Reusable corrected statement

### Proposition G357.A — long-`kappa` reduced principal cancellation

Fix `J>0` and a fixed class of central/macroscopic Route125 smooth weights whose normalized logarithmic-coordinate derivatives are polylogarithmically bounded. Let `N` be sufficiently large and let `mathcal A` be any subset of squarefree moduli `a~A`, `a<=N`, with `(a,N)=1`. After extracting the one external logarithmic factor and performing a polylogarithmically truncated legal Mellin separation, let

\[
E_J:=\exp(C_J(\log\log N)^2)
\]

be the G323.A threshold after all requested spare logarithms and derivative losses are included, and suppose

\[
\boxed{\sqrt M\ge E_J.}
\]

Equivalently, `M>=exp(C'_J(loglog N)^2)` for a possibly larger constant `C'_J=2C_J`. Then, uniformly in every retained tensor mode,

\[
\sum_{a\in\mathcal A}
\left|
\frac1{\phi(a)}
\sum_{(mf,a)=1}\beta_m\alpha_f
\right|
\ll_J MF L^{-J}.
\]

Restoring the external logarithm and all standard tensor/dyadic families still gives arbitrary logarithmic saving after requesting spare powers. If `MF<<N`, this is `O_J(NL^{-J})` after relabelling `J`.

This proposition applies throughout the fixed-margin Route138 Maynard polygon, where `M` is a fixed positive power of `N` and hence the displayed threshold has overwhelming room.

### No-go addendum

Remove the long-`M` hypothesis and the proposition is false, even for reduced prime moduli `a~sqrt(N)` and a fully macroscopic additive-share box. The fixed `m=3` construction in Section 9 gives principal mass `>>N`.

---

## Goldbach

**OPEN.** G357 does not invalidate the Route138 exterior discrepancy-plus-principal strategy: Route138 lies safely in the long-`M` regime, so its reduced factorable principal is indeed arbitrary-log negligible after tensor separation. G357 only kills the stronger "universal across every central/macroscopic Route125 box" formulation of Route142 and replaces it with the exact long-`kappa` hypothesis required by the proof.
