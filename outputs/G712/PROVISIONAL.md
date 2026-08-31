# G712 PROVISIONAL — strict-blind common-frequency composite-conductor M2 attack

Date: 2026-08-31
Durable child: `goldbach-g712-260831`
Logical session: `s_2d6db62bca37f0303653b9e0`

## Blindness certificate

This provisional was derived and frozen **without reading `outputs/G696` and without reading any synthesis derived from G696**.

Permitted ancestry used before freeze includes the hostile-certified conductor/common-frequency chain Route194, Route201, Route204, Route206, Route237, Route243, Route249; G448, G450, G517/G535, G547, G566/G571, G580; and a direct primary-source check of Assing--Blomer--Li only as a negative theorem-interface comparison. No G696 content was used.

## Provisional verdict

**PROVED NEW EXACT COORDINATE + SHARP NO-GO / CENTERED THEOREM TARGET. No M2 deletion. Goldbach remains OPEN.**

The composite near-primitive conductor family admits a cleaner common-frequency coordinate than the previously separated conductor-lift and primitive-projector descriptions. The exact CRT/sign ledger survives all small quotient, target/numerator-gcd and h-coprimality descendants. However, **absolute divisor switching remains exactly critical**. Factoring a composite conductor through a largest prime does not create a global prime-density logarithm: any one logarithm visible on a fixed largest-prime scale is spent when the unrestricted largest-prime scales are restored by positivity. A useful theorem must therefore be centered and signed across the composite-conductor factorization, not merely a positive Titchmarsh upper bound.

The key exact formulas are as follows.

---

## 1. Primitive-numerator conductor-lift + primitive-projector common frequency

Balanced M2 scales are

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P^2=QH,
\qquad J:=Q/H,
\qquad JP^2=N,
\]

with `4/7<beta<7/12` on a compact strict substrip.

Let the physical squarefree modulus be `q`. Decompose a character modulo `q` by primitive conductor `q/s`, where the near-primitive lift quotient satisfies `s<=L^B`, `L=log N`. The exact induced Gauss law consumes the physical lift Möbius sign; after primitive-character projector reassembly, write

\[
q=smd,
\]

where `m` is the primitive-projector divisor. The exact coefficient of this individual `(s,m,d)` face is

\[
\boxed{
\frac{\mu(d)\mu(m)}{\phi(s)\phi(m)}
}
\tag{P1}
\]

and the reciprocal phase is

\[
 e_d\!\left(Nh\overline{smp_1p_2}\right).
\]

Poisson summation in the material frequency `h` has dual scale

\[
k\asymp d/H
\]

and exact incidence

\[
\boxed{d\mid N-smk p_1p_2.}
\tag{P2}
\]

Define

\[
\boxed{j:=smk.}
\tag{P3}
\]

Then every conductor lift and every projector quotient lies on the same physical scale

\[
\boxed{j\asymp J=Q/H}
\tag{P4}
\]

and

\[
\boxed{d\mid N-jp_1p_2.}
\tag{P5}
\]

On the primitive-numerator support, `(d,k)=1`; since `q` is squarefree,

\[
\boxed{(q,j)=sm.}
\tag{P6}
\]

Thus the conductor lift `s` and primitive-projector divisor `m` are **not separate power-scale coordinates after h-Poisson**. Their product is the common gcd `g=(q,j)`.

For fixed `(q,j)`, put `g=(q,j)`, `d=q/g`, and `m=g/s`. The coefficient (P1) satisfies the exact identity

\[
\boxed{
\frac{\mu(d)\mu(m)}{\phi(s)\phi(m)}
=
\frac{\mu(q)}{\phi(g)}\mu(s).
}
\tag{P7}
\]

Therefore linearly summing all allowed conductor lifts `s<=Y` before positivity gives the exact truncated Möbius selector

\[
\boxed{
\frac{\mu(q)}{\phi(g)}
M_Y(g),
\qquad
M_Y(g):=\sum_{\substack{s\mid g\\s\le Y}}\mu(s).
}
\tag{P8}
\]

If the primitive conductor itself is required to be composite, the selector is instead

\[
\boxed{
M_Y^{\rm comp}(q,g)
:=
\sum_{\substack{s\mid g\\s\le Y\\q/s\text{ composite}}}\mu(s),
}
\tag{P9}
\]

with the exact additional restriction `m=g/s` belonging to the maintained primitive-projector range. Route206 and Route237 permit the tails in `s` and `m` to be compressed to fixed polylogarithmic ranges at arbitrary requested logarithmic accuracy.

This is an exact linear identity; no cancellation is claimed after a positive norm.

---

## 2. Full repaired descendants

Now retain every small target/numerator/h-coprimality descendant. Starting from the individual lift/projector face, let the target/numerator descent and exact h-coprimality expansion produce pairwise squarefree factors

\[
\boxed{q=s\,m\,a\,t\,c\,r,}
\tag{P10}
\]

where:

- `s` is the near-primitive conductor lift;
- `m` is the primitive-projector divisor;
- `a` is the target divisor from numerator gcd descent;
- `t` is the remaining numerator-descent factor;
- `c` is the exact h-coprimality Möbius divisor;
- `r` is the final reduced reciprocal modulus.

Write `h=tcy`. The reduced reciprocal phase is

\[
 e_r\!\left((N/a)y\overline{smp_1p_2}\right).
\]

Poisson in `y`, whose physical length is `H/(tc)`, produces a dual `k` with

\[
k\asymp \frac{J}{asm}
\]

and exact incidence

\[
\boxed{ar\mid N-jp_1p_2,\qquad j:=asmk\asymp J.}
\tag{P11}
\]

Put

\[
\widetilde q:=q/(tc)=asmr.
\]

The corrected G571-style gcd identity becomes

\[
\boxed{(\widetilde q,j)=asm.}
\tag{P12}
\]

On the exact descended support, `a=(\widetilde q,N)`. Consequently

\[
\boxed{
b:=\frac{(\widetilde q,j)}{(\widetilde q,N)}=sm.
}
\tag{P13}
\]

The crucial point is that **the common-frequency tuple determines only `b=sm`, not `s` and `m` separately**.

After the exact h-coprimality Möbius expansion and after factoring out the common Poisson amplitude `H`, the direct coefficient of one `(s,m)` decomposition is

\[
\frac{
\mu(a)\mu(t)\mu(r)\mu(m)
}{tc\,\phi(s)\phi(m)}.
\tag{P14}
\]

Since `\widetilde q=asmr`, squarefreeness gives the exact rewrite

\[
\boxed{
\frac{
\mu(a)\mu(t)\mu(r)\mu(m)
}{tc\,\phi(s)\phi(m)}
=
\frac{\mu(t)\mu(\widetilde q)}{tc\,\phi(b)}\mu(s).
}
\tag{P15}
\]

Hence the complete allowed near-primitive lift family on the exact descendant layer has coefficient

\[
\boxed{
\frac{\mu(t)\mu(\widetilde q)}{tc\,\phi(b)}
K^{\rm comp}_{Y,M}(q,b),
}
\tag{P16}
\]

where

\[
\boxed{
K^{\rm comp}_{Y,M}(q,b)
:=
\sum_{\substack{s\mid b\\s\le Y\\b/s\le M\\q/s\text{ composite}}}
\mu(s).
}
\tag{P17}
\]

Here `Y` is the near-primitive conductor-lift cutoff and `M` the maintained primitive-projector cutoff. Both can be chosen as fixed powers of `log N` after the hostile-certified tail deletions.

Equation (P16) is the correct theorem-facing CRT/sign coefficient. It must not be replaced by an arbitrary bounded weight: such a replacement may erase the exact Möbius cancellation that survives before positivity.

---

## 3. What exact cross-lift cancellation does and does not remove

If for one gcd `b>1` all divisors `s|b` are included, all projector quotients `b/s` are maintained, and every corresponding primitive conductor `q/s` is composite, then

\[
K^{\rm comp}(q,b)=\sum_{s\mid b}\mu(s)=0.
\tag{P18}
\]

Thus some nontrivial common-gcd strata cancel **exactly before positivity**.

This does not delete the composite-conductor packet. The literal hard subfamily

\[
\boxed{a=t=c=s=m=1}
\tag{P19}
\]

has

\[
q=r,\qquad (q,j)=1,
\]

and if `q` is squarefree composite then the selector equals `1`. Its signed common-frequency core is

\[
\boxed{
\sum_{\substack{q\asymp Q\;sf,\ composite\\(q,j)=1}}
\mu(q)\,W(q,j,p_1,p_2)
\mathbf 1_{q\mid N-jp_1p_2}.
}
\tag{P20}
\]

Hence any theorem deleting the whole squarefree composite near-primitive conductor family must in particular control the exact gcd-one composite physical subfamily (P20). Cross-lift Möbius inversion alone cannot remove it.

The normalized Gauss/root-number phase has not been discarded here: primitive-character/Gauss summation was reassembled linearly into the exact reciprocal/projector packet before h-Poisson. Root-number orthogonality therefore supplies no additional free randomness beyond (P16)--(P20).

---

## 4. Absolute divisor switching is exactly critical

For the hard gcd-one subfamily, the common-frequency equation is simply

\[
q\mid N-ju,
\qquad
j\asymp J,
\qquad
u=p_1p_2\asymp P^2=QH.
\]

For fixed `(j,u)`, absolute divisor switching over `q\asymp Q` costs only a divisor-function factor `N^{o(1)}`. But

\[
\boxed{J\cdot P^2=(Q/H)(QH)=Q^2=N.}
\tag{P21}
\]

Therefore the coefficient-blind absolute incidence returns

\[
\boxed{Q^2N^{o(1)},}
\tag{P22}
\]

which is exactly the physical critical scale after the h-Poisson amplitude cancels the inherited `H^{-1}` normalization. It does not supply the additional negative logarithm required by the maintained M2 frontier.

This saturation is independent of whether `q` is prime or composite; restricting to all squarefree composite `q` is not itself a `1/log N`-density restriction.

---

## 5. Largest-prime-factor/Titchmarsh factorization does not give a free global log

For a squarefree composite conductor let

\[
\ell=P^+(q),\qquad v=q/\ell.
\tag{P23}
\]

This is a deterministic one-count factorization with `ell` prime and `ell>P^+(v)`. On a dyadic cell

\[
v\asymp V,\qquad \ell\asymp L_1,\qquad VL_1\asymp Q,
\]

the primality of `ell` can contribute the familiar one-prime density factor `1/log L_1` in a positive counting argument when `L_1` is a fixed positive power of `N`.

But there are `asymp log N` ordinary dyadic choices for a fixed-power largest-prime scale. If the per-cell estimate has no additional decay in `V` or `L_1`, triangle restoration gives schematically

\[
\sum_{L_1\text{-dyads}} \frac1{\log L_1}=O(1),
\tag{P24}
\]

not `O(1/log N)`. The apparent prime-density logarithm is spent restoring the unrestricted largest-prime scale. The sector with subpower/smooth largest prime requires a separate smooth-conductor treatment and supplies no stronger universal density log.

Equivalently, (P23) is only a bijective refactorization of the composite modulus family. It cannot by itself make that family logarithmically sparse.

Thus the strategy

\[
\text{factor }q=v\ell
\to
\text{apply a positive Titchmarsh/Brun--Titchmarsh bound for each }V
\to
\text{sum }V\text{ absolutely}
\]

is **logarithmically saturated**.

A fresh source check of Assing--Blomer--Li's primary Type-II proof also confirms that its moving large modulus variables are summed with smooth weights `gamma(q_1)gamma(q_2)`; its arbitrary coefficient slot lies on other variables. An inserted physical Möbius weight on the moving modulus/cofactor cannot simply be declared source-legal. Recent shifted-prime/large-prime-factor Brun--Titchmarsh results similarly concern different averaged prime/progression configurations and do not provide the exact fixed-target, semiprime/common-frequency, Möbius-modulus theorem here.

No positive modern Titchmarsh theorem is imported by G712.

---

## 6. Sharp centered composite-conductor theorem target

The previous section shows what a useful theorem must add: cancellation **after the local/principal density is centered and before the surviving Möbius sign is erased**.

On the clean hard subfamily, a model centered target is

\[
\boxed{
\begin{aligned}
\mathcal C_{\rm comp}(N):={}&
\sum_{\substack{q\asymp Q\;sf,\ composite}}
\mu(q)
\sum_{j\asymp J}
\sum_{p_1,p_2\asymp P}
W_{q,j}(p_1,p_2)\\
&\times
\left(
\mathbf 1_{q\mid N-jp_1p_2}
-\mathcal M_q(N,j,p_1p_2)
\right),
\end{aligned}
}
\tag{P25}
\]

where `mathcal M_q` is the exact principal/local mean appropriate to the inherited unit and smooth packet, not a guessed scalar. The fixed adversarial target `N` is retained pointwise.

A sufficient theorem, stated **after every fixed Route125/localizer logarithm has been charged**, is: for some fixed `eta>0`, uniformly on compact M2 beta strips,

\[
\boxed{
\mathcal C_{\rm comp}(N)
\ll Q^2(\log N)^{-1-\eta}.
}
\tag{P26}
\]

Equivalently one may seek an arbitrary-log version. Before the exact macroscopic Route125 logarithmic lift is restored, the same theorem should be normalized with one additional negative logarithm.

The largest-prime-factor version of (P26) should sum the canonical factorization `q=v ell` **jointly across the V/ell scales**, retain `mu(v)` (equivalently `mu(q)`), and retain both physical M2 primes plus the common frequency `j`. A theorem that first takes absolute values in `v` or `q`, proves only a fixed-V prime-counting statement, and then sums V cannot meet (P26) by the mechanism audited above.

For the complete descendant packet, replace the clean coefficient `mu(q)` in (P25) by the exact weight (P16), retain the incidence

\[
ar\mid N-jp_1p_2,
\]

and sum `t,c` with their literal harmonic `1/(tc)` weights. The theorem may be uniform over the inherited bounded smooth/tensor localizers, but it may **not** be uniform under arbitrary q-dependent signs that overwrite

\[
\mu(t)\mu(\widetilde q)K^{\rm comp}_{Y,M}(q,b).
\]

---

## 7. Provisional classification

| Claim | G712 provisional status |
|---|---|
| induced Gauss lift sign cancellation | hostile-certified input / exact |
| conductor lift + primitive-projector common frequency `j=smk` | **proved_lemma** |
| primitive gcd identity `(q,j)=sm` | **proved_lemma** |
| exact truncated lift coefficient `mu(q) M_Y((q,j))/phi((q,j))` | **proved_lemma** |
| complete descendant `j=asmk`, `ar|N-ju` | **proved_lemma** |
| corrected descendant gcd `(q/(tc),j)=asm` | **proved_lemma / ancestry-compatible** |
| exact full descendant coefficient (P16)--(P17) | **proved_lemma** |
| full-lift cancellation can remove some `b>1` strata | **proved exact identity** |
| gcd-one composite conductor subfamily survives | **proved exact subfamily** |
| absolute q-divisor switching gains one log | **NO; critical by `JP^2=Q^2`** |
| largest-prime factorization alone gives global `L^-1` | **NO; dyadic restoration saturates** |
| standard positive Titchmarsh/ABL theorem accepts the required Möbius moving-modulus weight | **NO literal source attachment found** |
| centered signed composite-conductor theorem (P26) | **OPEN / sufficient target** |
| whole composite near-primitive conductor family deleted | **NO** |
| M2 / Goldbach | **OPEN** |

## Diagnostic

A finite standard-library checker independently verified 2,607 instances of the coefficient identity (P7) and 26,640 complete descendant gcd/sign instances corresponding to (P12)--(P15). These finite computations are diagnostic only; the identities above are algebraic proofs.

**Goldbach remains OPEN.**
