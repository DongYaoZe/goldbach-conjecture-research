# G588 PROVISIONAL — blind explicit numerical U1 transition normalization

Date: 2026-08-31
Durable child: `goldbach-g588-260831`
Blindness status at freeze: **STRICT BLIND**. I have not read `outputs/G583`, Route257, Route259, Route260, or any synthesis derived from those items.

## Verdict before unblinding

I obtain a fully numerical logarithmic normalization on a deliberately frozen **central additive-share** Route125/216 transition packet, but that cut does **not** cover the entire maintained transition packet.

For the concrete normalization below, the critical unrestricted-residual transition contribution satisfies

\[
\boxed{
\mathcal T_{\rm cent}(Z)
\ll
N Z^{-1/4}(\log N)^{52}+N^{1-c_\beta}
}
\tag{P.1}
\]

on every fixed compact substrip of `9/16<beta<7/12`. If the residual is further restricted to a deterministic one-count product of `J` primes in prescribed fixed positive-power windows, then

\[
\boxed{
\mathcal T_{J,\rm cent}(Z)
\ll_J
N Z^{-1/4}(\log N)^{51-J}+N^{1-c_\beta}.
}
\tag{P.2}
\]

At exact transition equality `Z=1`, `J=52` reaches only `O(N/log N)`, while

\[
\boxed{J=53}
\]

gives the explicit bound `O(N/log^2 N)+N^{1-c_beta}`, hence `o(N/log N)`.

These are intentionally conservative numerical exponents, not claimed minimal.

The crucial coverage audit is negative:

\[
\boxed{
C_0^{\rm cent}=52\text{ is certified only for the chosen fixed central-share cut, not for the whole maintained Route125/216 transition packet.}
}
\tag{P.3}
\]

The maintained Route125 smooth-box framework permits additive shares as small as a fixed negative power of `log N`. A fixed share cut such as `[1/3,2/3]` excludes those polylogarithmic endpoint-share cells. Their normalization constants depend on the endpoint-share exponent and derivative/truncation conventions, which are not numerically frozen in the pre-G583 project record. Therefore a whole-packet numerical `C0` cannot be inferred from (P.1).

Goldbach remains OPEN.

---

## 1. Exact transition geometry

Write

\[
L=\log N,
\quad Q=N^{1/2},
\quad P=N^\beta,
\quad \frac9{16}+\eta_\beta\le\beta\le\frac7{12}-\eta_\beta,
\]

with fixed `eta_beta>0`, and

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta,
\qquad
\lambda+\nu=\frac12.
\]

On the lower transition collar use the hostile-certified anatomy

\[
q=pr,
\qquad
R=N^\lambda Z\asymp r,
\qquad
G=N^\nu Z^{-1}\asymp p,
\]

where `p` is the unique giant prime and `r` is arbitrary squarefree. The Route205 Irving orientation is

\[
L_{I}=R,
\qquad M_I=G,
\qquad Q_I=P.
\]

If `rho=lambda+delta`, then the binding Irving exponent is exactly

\[
E_2=\frac\beta2+\frac34-\frac\rho4
=1-\frac\delta4,
\]

hence the exact power gain is

\[
N^{-\delta/4}=Z^{-1/4}.
\]

The other Irving branch has a fixed positive power margin on the compact beta strip and is not allowed to determine the logarithmic equality ledger.

---

## 2. Concrete central additive-share cut

I freeze the additive-share localizer by requiring

\[
\boxed{
\frac13\le \frac{ab}{N}\le\frac23,
\qquad
\frac13\le\frac{mf}{N}\le\frac23.
}
\tag{P.4}
\]

Since `ab+mf=N`, the two conditions are equivalent up to endpoints. On residual-free U1, the relevant `a,m` scales are fixed positive powers (`a` near `N^{1/2}`, the grouped prime/Vaughan scale near `P=N^beta`), so `b` and `f` are also fixed positive powers. Consequently

\[
\frac{\log b\log f}{\log(mf)}\ll L,
\]

with an absolute exponent `+1` and no share-dependent power of `L` on this cut.

This is a **normalization choice**, not an assertion that the maintained packet is central. Route135 permits both additive shares down to `N/L^C`, i.e. normalized shares down to `L^{-C}` for fixed `C`. Such cells are outside (P.4) for large N. This distinction is preserved throughout the provisional.

---

## 3. Frozen smooth/dyadic partition regularity

Choose once and for all a nonnegative `C^infinity` bump `psi` supported in `[1/2,2]`, equal to one on `[3/4,3/2]`, and form the standard multiplicative dyadic partition from rescalings of `psi`. For the numerical ledger fix derivative order

\[
D=200+2J.
\]

All constants involving derivatives up to order `D` depend only on this fixed bump and on fixed `J`; they do not contribute powers of `L`.

I allow, deliberately pessimistically, **at most eight independent dyadic scale indices** in one complete normalization:

1. lifted `a` scale;
2. lifted `b` scale;
3. lifted `m`/grouped U1 scale;
4. lifted `f` scale;
5. transition residual `r` scale;
6. giant prime `p` scale;
7. grouped Vaughan product `n` scale;
8. one transition/share shell index.

Each ranges through at most `C L` dyadic values over a polynomial N-range. Therefore the total number of cells is bounded by

\[
C_D L^8.
\]

I charge

\[
\boxed{B_{\rm dyad}=8.}
\tag{P.5}
\]

This overcounts several dependent indices; it is an explicit safe upper bound. Positive/negative frequencies and finitely many endpoint conventions are constants and are absorbed in `C_D`.

---

## 4. Complete grouped Vaughan coefficient

Use the exact asymmetric Vaughan identity with

\[
U=P^{2/5},\qquad V=P^{5/8}.
\]

On `n~P`, the `C,D` pieces vanish and the Type-I `A` piece has fixed power saving. The only critical packet is the complete grouped `B` coefficient

\[
B(n)=\sum_{dmk=n\atop d\le U,\,m\le V}\mu(d)\Lambda(m).
\]

Exactly,

\[
|B(n)|\le \tau(n)\log n.
\]

Using

\[
\sum_{n\le x}\tau(n)^2\ll x(\log x)^3,
\]

one gets

\[
\sum_{n\sim P}|B(n)|^2\ll P L^5
\]

and hence the weighted Cauchy cost

\[
\boxed{L^{5/2}.}
\tag{P.6}
\]

I do **not** hide smooth/gcd weights inside an `eta_n=tau_3(n)L^{O(1)}` coefficient. Those weights are kept in the explicit partition/Abel/gcd ledgers below. This is what makes (P.6) genuinely numerical.

---

## 5. Primary Fouvry–Shparlinski / Irving source logs

Primary sources directly read before this provisional freeze:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, especially Lemma 3.2 and proof;
- E. Fouvry and I. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), Lemma 2.1.

Fouvry–Shparlinski Lemma 2.1 contains the exact square-root term

\[
\tau(c)\tau((a,c))\log(2c)c^{1/2}.
\]

In the transition application after Irving's Cauchy,

\[
c=r p_1p_2.
\]

### Unrestricted squarefree residual

After the final Irving square root, the explicit completion logarithm costs `L^{1/2}`. The divisor factors reduce to one first moment of `tau(r)`, for which

\[
\sum_{r\sim R}\tau(r)\ll RL.
\]

Thus the critical source cost is

\[
\boxed{L^{3/2}.}
\tag{P.7}
\]

for unrestricted residuals.

### Prescribed-J prime residual

If

\[
r=t_1\cdots t_J
\]

with one-count distinct primes in prescribed windows, then `tau(r)=2^J` is a constant for fixed J. The residual first-moment `+1` disappears, leaving only

\[
\boxed{L^{1/2}.}
\tag{P.8}
\]

from the exact completion logarithm.

The Fouvry–Shparlinski totient/Ramanujan term belongs to a fixed-power-smaller Irving branch and is not charged to the binding equality exponent.

---

## 6. Numerator-gcd restoration

Irving's final support-removal writes the fixed numerator into gcd states. On the critical second branch the transformed lengths carry weights

\[
u^{-5/4}v^{-3/2}.
\]

Hence

\[
\sum_{u\ge1}u^{-5/4}\sum_{v\ge1}v^{-3/2}<\infty.
\]

Equivalently, after splitting the O(1) giant primes that divide the material numerator, one has `v=1` and

\[
\sum_{u|K}u^{-5/4}\le\zeta(5/4).
\]

Those exceptional giant-prime sectors are fixed-power smaller because a fixed polynomial-size integer has only O(1) prime divisors in a fixed positive-power interval.

Route125's outer gcd `g` also restores with absolute convergence: the hostile-certified off-zero powers are `g^{-9/5}` and `g^{-15/8}`, against at most `tau(g)`.

Therefore the binding critical ledger has

\[
\boxed{B_{\rm gcd}=0.}
\tag{P.9}
\]

No target average and no cancellation of a Möbius sign is credited here.

---

## 7. Material-frequency truncation

Let

\[
H\asymp QP/N.
\]

Freeze the material range as

\[
\boxed{0<|h|\le H L^8.}
\tag{P.10}
\]

The Route125 Poisson normalization contributes `H^{-1}`. If a theorem-facing bound is used uniformly in each h, restoring the enlarged material family therefore costs at most

\[
\boxed{L^8,\qquad B_{\rm freq}=8.}
\tag{P.11}
\]

For the omitted tail, the fixed `C^D` Poisson weight gives

\[
\frac1H\sum_{|h|>HL^8}(1+|h|/H)^{-D}
\ll_D L^{-8(D-1)}.
\]

With `D=200+2J`, this is far below every fixed logarithmic target used here. Thus no symbolic `O(1)` remains in the frequency truncation.

---

## 8. Abel/tensor mass

Do not invoke an unfrozen `L^{O(1)}` Fourier/Mellin tensor. On the central cut, all ordinary dyadic bump weights have O(1) normalized variation. The only N-dependent oscillatory smooth factor after additive reciprocity is

\[
e\!\left(\frac{Nh}{rpn}\right).
\]

For the material range (P.10), every logarithmic derivative in a normalized arithmetic coordinate is bounded by

\[
C(1+|h|/H)\ll L^8.
\]

I permit **four successive Abel/partial-summation removals**—one more than the three obvious theorem-facing coordinates `r,p,n`—to cover the coupled share/localizer coordinate conservatively. Hence the total coefficient-mass/variation loss is at most

\[
(L^8)^4=L^{32}.
\]

Thus

\[
\boxed{B_{\rm sep}=32.}
\tag{P.12}
\]

The exact factor `1/log(mf)` may instead be separated by

\[
1/\log(mf)=\int_0^\infty (mf)^{-t}\,dt.
\]

On (P.4), `mf` is a fixed positive fraction of N, so the integral has mass `O(1/L)` up to fixed derivative moments. It therefore creates no positive logarithmic exponent. The macroscopic numerator `log b log f` leaves the single Route125 lift logarithm charged below.

---

## 9. Prime density and Route125 lift

The unique giant-prime support supplies, in Irving's critical off-diagonal after the square root,

\[
L^{-1}
\]

because the prime pair count is `O(G^2/L^2)` on the compact beta strip.

The Route125 lifted coefficient contributes one macroscopic positive logarithm:

\[
\frac{\log b\log f}{\log(mf)}\ll L.
\]

Thus, in the binding exponent ledger,

\[
\boxed{(+1)+(-1)=0.}
\tag{P.13}
\]

The cancellation is only between these two explicitly identified factors; it does not erase the Fouvry–Shparlinski completion logarithm.

---

## 10. Numerical C0

Combining the binding unrestricted-residual costs:

- Fouvry–Shparlinski/Irving critical source: `3/2`;
- grouped Vaughan L2: `5/2`;
- dyadic/family count: `8`;
- material frequency: `8`;
- Abel/tensor mass: `32`;
- numerator/Route125 gcd: `0`;
- Route125 lift minus giant-prime density: `0`;

we obtain

\[
\boxed{
C_0^{\rm cent}
=\frac32+\frac52+8+8+32
=52.
}
\tag{P.14}
\]

This proves (P.1) under the frozen central normalization.

For a prescribed-J-prime residual, replace the source `3/2` by `1/2` and add the residual support-density gain `-J`. Therefore

\[
\boxed{
C_J^{\rm cent}
=\frac12+\frac52+8+8+32-J
=51-J.
}
\tag{P.15}
\]

At `Z=1`:

- J=52 gives exponent `-1`, only `O(N/L)`;
- J=53 gives exponent `-2`, hence `O(N/L^2)=o(N/L)`.

So one explicit sufficient fixed value is

\[
\boxed{J=53.}
\tag{P.16}
\]

Because `lambda>0` uniformly on every compact strict beta strip, the prescribed residual can be split into 53 fixed positive-power prime windows, for instance 53 ordered windows centered near exponent `lambda/53` with small fixed disjoint perturbations and one deterministic one-count rule. The polylogarithmic Z factor may be assigned to one designated window without changing its fixed-positive-power nature.

No assertion of minimality is made.

---

## 11. Exact coverage audit — the central cut is only a subset

There are two separate subset issues.

### 11.1 Additive-share subset

The maintained Route125 smooth-box theorem covers polylog-macroscopic shares, schematically

\[
\frac{ab}{N},\frac{mf}{N}\ge L^{-C}
\]

for fixed C, together with the corresponding opposite-share condition. Our frozen choice (P.4) keeps only shares in `[1/3,2/3]`.

For every fixed `C>0`, the allowed share `L^{-C}` is eventually below `1/3`, so the maintained packet contains legal share cells not covered by (P.4). Therefore the implication

\[
C_0^{\rm cent}=52
\quad\Longrightarrow\quad
C_0^{\rm whole}=52
\]

is invalid.

To normalize the whole maintained packet numerically, one must also freeze the actual endpoint-share exponent C and track how derivative/conductor/Abel bounds deteriorate as the share approaches `L^{-C}`. The pre-G583 sources leave this as qualitative polylogarithmic deterioration.

### 11.2 Prescribed-J residual subset

The transition anatomy permits arbitrary squarefree `r~R`. The subfamily

\[
r=t_1\cdots t_J
\]

with every prime forced into one prescribed fixed power window is only a structural component. Examples outside it include:

- `r` itself prime;
- highly unbalanced products of two primes;
- squarefree products of many tiny primes.

The full `L^{-J}` gain is available precisely because the prime windows are prescribed. If one attempts to cover arbitrary J-prime residuals by allowing all possible factor-scale allocations, there are roughly logarithmically many scale choices per free factor (at worst `L^{J-1}` in a crude dyadic enumeration), which can erase almost all of the formal `L^{-J}` support gain. In any case arbitrary squarefree residuals are not covered by a fixed-J decomposition.

Thus (P.2) is a real component theorem normalization, not a whole-transition theorem.

---

## 12. Blind classification before comparison

The independently established pre-comparison conclusions are:

1. **proved_lemma / literature-dependent:** exact transition power `NZ^{-1/4}` from the Route205/216 Irving attachment.
2. **proved numerical normalization on the chosen central cut:** `C0_cent=52` under the explicitly frozen partition/truncation/Abel conventions above.
3. **proved numerical prescribed-component ledger:** `C_J_cent=51-J`; `J=53` is sufficient for little-oh at equality.
4. **proved coverage warning:** the fixed central additive-share cut is a strict subset of the maintained polylog-macroscopic Route125/216 transition packet.
5. **proved coverage warning:** prescribed-J prime residuals are a strict subfamily of arbitrary squarefree residuals.
6. **open:** a single explicit numerical `C0` for the entire maintained transition packet without first freezing all endpoint-share conventions.
7. **open:** equality for the unrestricted squarefree residual family.
8. **Goldbach:** OPEN.

The next step, only after this file is frozen and hashed, is to read G583 and the forbidden Route257/259/260 chain and classify PASS/REPAIR/FAIL against this independent ledger.
