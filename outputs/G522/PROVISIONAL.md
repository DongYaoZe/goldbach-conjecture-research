# G522 PROVISIONAL — blind sparse-support Irving `/2` extension

Date: 2026-08-31
Durable child: `goldbach-g522-260831`
Logical session: `s_5f9508507861ed880db7f313`

## Blindness fence

This provisional was derived **without reading** `outputs/G503/RESULT.md`, `outputs/G503/TRACE.md`, Parent Route222, Parent Route227, or any synthesis derived from G503. Inputs used before freeze were only the project protocol, Route205, Route216, hostile-certified G486/G502 `/6`, and Irving's primary 2013 source (`kloost_paper2.tex`, especially Lemmas 3.2–3.4 and the Vaughan proof of Theorem 1.3).

## Provisional verdict

**PASS candidate.** Retaining the exact sparse support created by the physical residual improves the hostile-certified fixed-residual Irving deletion from

\[
\rho<\frac{4-7\beta}{6}
\]

to the strict window

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le \rho<\frac{4-7\beta}{2}.
}
\]

The gain is not residual Möbius cancellation. It comes from reopening Irving Lemma 3.2 with the coefficient supported only on multiples of the fixed residual instead of replacing that coefficient by a dense sequence of length `rM`.

This remains an off-zero Route205/216 component theorem only. Goldbach remains open.

---

## 1. The theorem-facing packet

On the structural giant-prime/tiny-residual core,

\[
q_{\rm phys}=pr\asymp N^{1/2},
\qquad r\asymp R=N^{\rho},
\qquad p\asymp x_r\asymp \frac{N^{1/2}}r.
\]

After Route205 additive reciprocity the grouped residual-free Type-III product becomes Irving's averaged modulus

\[
n\asymp Q=N^\beta,
\]

and one fixed nonzero material frequency gives a fixed integer numerator

\[
A=-Nh,
\qquad |A|\ll N^{\beta+1/2+o(1)}.
\]

For each fixed residual, the prime packet is

\[
S_n^{(r)}(A;x_r)
=
\sum_{p\sim x_r\atop p\ {m prime},\ (rp,n)=1}
W_r(p/x_r)e_n(A\overline{rp}).
\]

The grouped coefficient of `n` and the inherited residual coefficient `\kappa(r)` are divisor/log bounded. No sign cancellation in `r` will be used.

The complete material-frequency restoration is unchanged from Route205/G486/G502: the number of material frequencies is

\[
H=N^{\beta-1/2+o(1)},
\]

and it cancels the inherited `H^{-1}` Poisson factor at power scale.

---

## 2. Sparse-support strengthening of Irving Lemma 3.2

Irving Lemma 3.2 states, for arbitrary bounded coefficients and fixed numerator `a`,

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_ε
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon.
\]

In G486/G502, after inserting `r` into the smaller Type-II variable, the printed lemma was legally applied with dense length `rM`, giving factors `r^{1/2}` and `r^{3/2}`. But the actual reindexed coefficient vanishes unless the new variable is a multiple of `r`.

### Sparse Lemma 3.2 extension

Let

\[
W^{(s)}_{a,q}
=
\sum_{l\sim L}\sum_{m\sim M}
\alpha_l\beta_m
1_{(slm,q)=1}
 e_q(a\overline{slm}),
\]
with divisor-bounded coefficients. Then on any average over `q~Q` with `(s,q)=1`, reopening Irving's proof gives

\[
\boxed{
\sum_{q\sim Q}|W^{(s)}_{a,q}|
\ll N^{o(1)}
\left(1+\frac{|a|}{sLMQ}\right)^{1/2}
\left(
QLM^{1/2}
+Q^{1/2}L^{5/4}s^{1/2}M^{3/2}
\right).
}
\tag{S3.2}
\]

The first term has **no** `s^{1/2}` loss, and the second has only `s^{1/2}` rather than `s^{3/2}`.

### Proof-level ledger

Set `m'=sm`. The coefficient in the `m'` variable has

\[
\#\operatorname{supp}\beta^{(s)}\asymp M,
\qquad
\|\beta^{(s)}\|_2^2\ll M N^{o(1)},
\]
not `sM`.

Fix `l` and follow Irving's Cauchy/reordering proof. After expanding the square:

1. the diagonal `m_1=m_2` has only `M` choices, contributing `Q^2M` inside the `l`-fixed square bound;
2. for `m'_i=sm_i`, the completed Kloosterman modulus is
   \[
   c=l s^2m_1m_2,
   \]
   so the Weil square-root term contributes
   \[
   Q L^{1/2}sM^3;
   \]
3. the difference numerator contains `s(m_1-m_2)`. Under the temporary coprimality-to-`a` reduction,
   \[
   (s(m_1-m_2),ls^2m_1m_2)
   =s\,(m_1-m_2,lsm_1m_2).
   \]
   Hence
   \[
   \sum_{m_1}\sum_{0<|h|\ll M}
   (sh,ls^2m_1(m_1+h))
   \ll sM^2N^{o(1)}.
   \]

Thus the fixed-`l` proof yields

\[
W_1(l)^2
\ll N^{o(1)}Q
\left(1+\frac{|a|}{sLMQ}\right)
\left(QM+L^{1/2}sM^3\right),
\]

after the two smaller gcd terms are absorbed. Taking square roots and summing `l~L` gives (S3.2).

If `L(sM)^2\ge Q^2`, the second term on the right of (S3.2) already dominates the trivial average `QLM`, so the estimate remains valid in the range where Irving's proof otherwise switches to the trivial bound.

### Numerator gcd does not destroy the sparse gain

Let `g=(a,s)`, `a=ga_0`, `s=gs_0`. Since `(s,q)=1`, `g` is invertible modulo `q` and

\[
e_q(a\overline{slm})=e_q(a_0\overline{s_0lm}).
\]

Now `(a_0,s_0)=1`, and the conductor ratio is invariant:

\[
\frac{a_0}{s_0LMQ}=\frac{a}{sLMQ}.
\]

Irving's own gcd-removal factorization of `a_0` writes `l=uk`, `m=vj` with `uvc=a_0`. Because `(s_0,a_0)=1`, the transformed second variable remains supported on multiples of `s_0`; its base count is `M/v`, so every transformed sparse bound is no worse than (S3.2), up to the divisor-number factor `N^{o(1)}`. Thus arbitrary fixed numerator is legal.

For G522, `s=r` and

\[
\frac{|A|}{rx_rQ}=N^{o(1)},
\]
so the conductor factor is bounded/subpower uniformly over the full material-frequency range.

---

## 3. Type II with exact sparse residual support

Apply Vaughan to the giant prime variable for each **fixed** residual `r`. In a Type-II block

\[
p=lm,
\qquad LM\asymp x_r,
\]
orient the variables so

\[
L\ge x_r^{1/2}.
\]

Insert `r` into the smaller variable only at the theorem-facing step and use (S3.2). Since `M\asymp x_r/L`,

\[
T_{II}(L;r)
\ll N^{o(1)}
\left(
Qx_r^{1/2}L^{1/2}
+r^{1/2}Q^{1/2}x_r^{3/2}L^{-1/4}
\right).
\]

For Vaughan range

\[
x_r^{1/2}\le L\le x_r/U,
\]
this becomes

\[
\boxed{
T_{II}(r)
\ll N^{o(1)}
\left(
Qx_rU^{-1/2}
+r^{1/2}Q^{1/2}x_r^{11/8}
\right).
}
\tag{TII}
\]

The exact sparse-support gain over G486 is visible here:

- old first term: `r^{1/2}QxU^{-1/2}`;
- new first term: `QxU^{-1/2}`;
- old second term: `r^{3/2}Q^{1/2}x^{11/8}`;
- new second term: `r^{1/2}Q^{1/2}x^{11/8}`.

No residual sign cancellation has been used.

---

## 4. Type I without a polynomial residual loss

For Type I, keep the original `l,m` lengths rather than replacing the short variable by a dense interval of length `rL`.

For each theorem modulus `n~Q` with `(r,n)=1`, put

\[
a_n\equiv A\bar r\pmod n.
\]

Then

\[
(a_n,n)=(A,n).
\]

Reopen the proof of Irving Lemma 3.4 at its pointwise Lemma-3.3 input. For one modulus,

\[
|W_n|
\ll N^{o(1)}
\left(
(A,n)\left(\frac{x_r}{Q}+L\right)
+Q^{1/2}L
\right).
\]

The elementary divisor identity gives

\[
\sum_{n\sim Q}(A,n)
=
\sum_{d\mid A}\varphi(d)\#\{n\sim Q:d\mid n\}
\ll Q\tau(A)=QN^{o(1)}.
\]

(Only `d\le2Q` can occur, and for such `d` the interval contains `O(Q/d)` multiples.) Therefore, uniformly in `r`,

\[
\boxed{
T_I(r)
\ll N^{o(1)}\left(x_r+Q^{3/2}U\right).
}
\tag{TI}
\]

This preserves the fixed adversarial numerator and does not assume `(A,n)=1`.

---

## 5. Vaughan cutoff

Balance the first Type-II term in (TII) against the second Type-I term in (TI):

\[
Qx_rU^{-1/2}=Q^{3/2}U.
\]

Hence choose, separately for each fixed residual,

\[
\boxed{U=Q^{-1/3}x_r^{2/3}.}
\tag{U}
\]

The complete fixed-residual bound is then

\[
\boxed{
\sum_{n\sim Q}|S_n^{(r)}(A;x_r)|
\ll N^{o(1)}
\left(
Q^{7/6}x_r^{2/3}
+r^{1/2}Q^{1/2}x_r^{11/8}
+x_r
\right).
}
\tag{FR}
\]

The cutoff is source-legal in the proposed strict region. Writing `x_r=N^{1/2-\rho+o(1)}`,

\[
\log_N U=\frac{1-\beta-2\rho}{3}.
\]

Thus `U\ge1` requires

\[
\rho\le\frac{1-\beta}{2},
\]
while `U\le x_r^{1/3}` is equivalent to `2\beta+2\rho\ge1`, automatic here. The printed Theorem-1.3 lower range `x_r\ge Q^{1/2}` is the same first inequality. On

\[
\rho<\frac{4-7\beta}{2},\quad \beta>9/16,
\]
there is fixed positive margin because

\[
\frac{1-\beta}{2}-\frac{4-7\beta}{2}
=3\beta-\frac32>0.
\]

---

## 6. Exact residual-family restoration

Now restore the physical residual family absolutely. The giant prime is unique, so each physical modulus has one `p r` representation. Use only

\[
|\kappa(r)|\ll N^{o(1)}
\]

and no Möbius cancellation.

Because

\[
x_r\asymp N^{1/2}/r,
\]
we obtain on `r~R=N^\rho`:

### Branch 1

\[
\sum_{r\sim R}Q^{7/6}x_r^{2/3}
\ll N^{o(1)}Q^{7/6}N^{1/3}R^{1/3}.
\]

Thus

\[
\boxed{J_1=\frac76\beta+\frac13+\frac13\rho.}
\tag{J1}
\]

### Branch 2

\[
\sum_{r\sim R}r^{1/2}Q^{1/2}x_r^{11/8}
\ll N^{o(1)}Q^{1/2}N^{11/16}R^{1/8},
\]
so

\[
\boxed{J_2=\frac12\beta+\frac{11}{16}+\frac18\rho.}
\tag{J2}
\]

### Type-I linear term

\[
\sum_{r\sim R}x_r
\ll N^{1/2+o(1)},
\]
so

\[
\boxed{J_I=\frac12.}
\tag{JI}
\]

The decisive difference from the dense G486 bookkeeping is that the first residual family costs only `R^{1/3}`, not `R`.

---

## 7. Prime powers

Before replacing the giant-prime indicator by `\Lambda`, the proper prime powers in a fixed residual packet contribute, after summing theorem moduli, at most

\[
N^{o(1)}Qx_r^{1/2}.
\]

Restoring `r~R` gives

\[
\sum_{r\sim R}Qx_r^{1/2}
\ll N^{o(1)}QN^{1/4}R^{1/2},
\]
so

\[
\boxed{J_{pp}=\beta+\frac14+\frac12\rho.}
\tag{Jpp}
\]

This is subcritical throughout the proposed `/2` window.

---

## 8. Window calculation

The binding sparse branch is `J_1<1`:

\[
\frac76\beta+\frac13+\frac13\rho<1
\iff
\boxed{\rho<\frac{4-7\beta}{2}}.
\]

The second branch requires

\[
J_2<1
\iff
\rho<\frac{5-8\beta}{2}.
\]

But

\[
\frac{5-8\beta}{2}-\frac{4-7\beta}{2}
=\frac{1-\beta}{2}>0,
\]
so `J_2` is nonbinding. The prime-power ceiling is

\[
\rho<\frac32-2\beta,
\]
which is also weaker throughout `\beta>9/16`. The structural giant×tiny restriction `\rho\le2\beta-1` is weaker as well, since equality with the new ceiling occurs at `\beta=6/11<9/16`.

Therefore the exact strict provisional polygon is

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{2}.
}
\]

At the lower wall `\beta=9/16`, the limiting residual ceiling is

\[
\rho<\frac1{32},
\]

three times the `/6` ceiling `1/96`. At `\beta=4/7,\rho=0`, `J_1=1`; no equality endpoint is claimed.

All claims require fixed positive separation from the displayed boundaries.

---

## 9. Remaining restoration audit

- **Signed Möbius/kappa structure:** retained for each fixed `r`; only after (FR) is proved is the residual family summed absolutely. No sign cancellation is credited.
- **Family count:** unique giant prime gives one-count physical `pr`; residual restoration is the literal dyadic `r` sum above.
- **Numerator/gcd:** arbitrary fixed `A=Nh` is handled inside the sparse Lemma-3.2 proof by cancellation of `(A,r)` plus Irving's own divisor gcd layers; Type I uses the exact sum `\sum_{n\sim Q}(A,n)\ll Q\tau(A)`.
- **Material frequencies:** same Route205 count `H=N^{\beta-1/2+o(1)}`; summing all nonzero material frequencies cancels the inherited `H^{-1}` prefactor, with no polynomial loss.
- **Zero/principal component:** this is only the Route205/216 nonzero-frequency component. Route135 removes the complete zero mode globally before the physical-modulus partition; no local zero is discarded here.
- **Smooth weights:** Irving's Fourier removal of `lm\sim x`, the physical dyadic `pr` cutoff, and the reciprocity Archimedean factor are handled by bounded-variation/partial-summation/Fourier decomposition. Since `|A|/(rx_rQ)=O(N^{o(1)})`, these cost only `N^{o(1)}`.
- **Prime powers:** explicitly restored as `J_pp` above.
- **Component vs whole:** no claim is made for transition/equality collars, the rest of the residual-free U1 anatomy, other U1 components, M1/M2/H4/I30 sectors, or Goldbach as a whole.

---

## 10. Blind provisional classification

- sparse-support Lemma-3.2 extension (S3.2): **proved from Irving's primary proof, modulo standard divisor-bounded `N^{o(1)}` inflation**;
- arbitrary fixed numerator and `(A,r)` layers: **proved by exact cancellation plus Irving gcd decomposition**;
- Type-I no-residual-loss bound: **proved by reopening Lemma 3.4 through its Lemma-3.3 input**;
- fixed-residual bound (FR): **proved from those primary estimates and Vaughan**;
- full residual exponents `J_1,J_2,J_I,J_pp`: **proved by explicit dyadic summation**;
- strict `/2` window: **provisional PASS candidate**;
- equality surfaces: **open/not claimed**;
- Goldbach conjecture: **open**.

## Frozen blind verdict

Before seeing G503/Route222/Route227, the independent verdict is:

\[
\boxed{\textbf{PASS candidate for the strict }\rho<(4-7\beta)/2\textbf{ strengthening.}}
\]

The only plausible repair point left for post-freeze comparison is whether the blinded sibling found a hidden obstruction in the sparse Lemma-3.2 gcd/support restoration or in component-family bookkeeping. No such obstruction was found independently here.
