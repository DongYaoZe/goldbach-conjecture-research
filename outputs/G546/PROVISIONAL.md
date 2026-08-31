# G546 PROVISIONAL — blind derivation of proper-projector M^-2 tail compression

Date: 2026-08-31
Status: **BLIND PROVISIONAL: PASS on the stated M^-2 mechanism, with exact scope guardrails. Goldbach OPEN.**

This file was written and will be frozen **before** reading G536 or synthesis/PARENT_ROUTE_231*, Route233, or Route234.

## 1. Starting block and scales

Use only the hostile-certified proper-projector algebra from G535/G517 and the pre-G536 M2 scale map:

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P=N^{\beta/2},\qquad P^2=QH,
\qquad 4/7<\beta<7/12.
\]

For one dyadic proper quotient `m~M`, write
\[
q=dm,\qquad d\asymp D:=Q/M.
\]
The exact signed proper-projector block is
\[
\mathfrak C(M)
=
\sum_{m\asymp M}^{sf}\frac{\mu(m)}{\phi(m)}
\sum_{\substack{d\asymp D\\(d,m)=1}}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W_{dm,h}(p_1p_2)
 e_d\!\left(Nh\overline{mp_1p_2}\right),
\tag{1}
\]
with all inherited unit/squarefree/coprime masks retained. The nonprimitive-lift aggregate is the negative of the sum of these proper faces; G546 estimates only this proper-projector coordinate and does not infer primitive-M2 deletion.

For a fixed smooth localizer piece, Mellin/Fourier separation of the compactly supported Route125 weight reduces (1), at polylogarithmic cost, to a product-localized model. Hard dyadic endpoints may be handled by Abel/partial summation. No power of N is spent in this separation.

## 2. Group v=m p1 p2 before Cauchy

Define linearly, before any positive moment,
\[
b_v
:=
\sum_{\substack{mp_1p_2=v\\m\asymp M,\ p_i\asymp P}}
\frac{\mu(m)}{\phi(m)}\,c(m,p_1,p_2),
\tag{2}
\]
where `c` contains the separated one-variable localizers and all exact squarefree/coprime masks that do not depend on d.

In the small/medium range derived below,
\[
M\le (Q/H)^{1/3}=N^{(1-\beta)/3},
\]
while
\[
P=N^{\beta/2}.
\]
Uniformly for `4/7<=beta<=7/12`,
\[
\frac\beta2-\frac{1-\beta}{3}=\frac{5\beta-2}{6}\ge\frac17.
\]
Hence `M<<P` by a fixed power. Therefore m cannot contain a P-scale prime. For a fixed v, the two P-scale prime factors are determined up to swapping; the representation multiplicity in (2) is O(1), not a divisor-function-sized family.

Since `1/phi(m) << M^{-1}(log log N)^{O(1)}` on `m~M`, and prime/log weights contribute only powers of log N,
\[
\boxed{
\|b\|_2^2
\ll
\frac{P^2}{M}(\log N)^{C_0}
=
\frac{QH}{M}(\log N)^{C_0}.
}
\tag{3}
\]
Squarefree/coprime masks only decrease this norm. This grouping is essential: taking Cauchy in m first loses the extra `M^{-1/2}` in (3) and does not produce the claimed final `M^{-2}`.

The v-support has length
\[
X\asymp MP^2=MQH.
\tag{4}
\]

## 3. Exact character expansion and Gauss normalization

On the retained primitive-numerator/unit layer, `(Nh,d)=1` and `(v,d)=1`. With
\[
\tau_d(\chi):=\sum_{x\bmod d}\chi(x)e_d(x),
\]
finite character orthogonality gives exactly
\[
 e_d(Nh\bar v)
=
\frac1{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\overline{\chi(Nh)}\chi(v).
\tag{5}
\]
For nonunits the right side vanishes; the inverse phase is used only on the exact unit support.

Now let chi mod d be induced by primitive chi* mod r, with squarefree
\[
d=rc,\qquad (r,c)=1.
\]
Then the exact induced Gauss formula is
\[
\boxed{
\tau_d(\chi)=\mu(c)\chi^*(c)\tau_r(\chi^*).
}
\tag{6}
\]
For primitive `r>1`, `|tau_r(chi*)|=sqrt(r)`; for `r=1`, the unique primitive/principal character has `tau_1=1`. In particular the principal character modulo squarefree d has `tau_d(chi_0)=mu(d)`.

Combining the outer `mu(d)` in (1) with (6),
\[
\mu(d)\tau_d(\chi)
=
\mu(r)\chi^*(c)\tau_r(\chi^*).
\tag{7}
\]
Thus the imprimitive lift c carries the decisive factor `1/phi(c)` and the Gauss size is `sqrt(r)`, not `sqrt(d)`. A crude replacement of every imprimitive Gauss sum by `sqrt(d)` followed by an all-character large sieve would create a false family loss; the exact conductor normalization must be retained.

For fixed c and `R=D/c`, set
\[
H_{\chi^*,c}=\sum_{h\asymp H,(h,c)=1}a_h\overline{\chi^*(h)},
\quad
B_{\chi^*,c}=\sum_{v\asymp X,(v,c)=1}b_v\chi^*(v).
\tag{8}
\]
Their L2 coefficient norms are at most the unfiltered norms.

## 4. Primitive large sieve at each exact conductor

Vaughan's multiplicative large sieve for primitive characters gives, for an interval of length L,
\[
\sum_{r\le R}\frac r{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\left|\sum_n a_n\chi^*(n)\right|^2
\ll (L+R^2)\sum_n|a_n|^2.
\tag{9}
\]
Applying Cauchy at fixed c, using `sqrt(r)/phi(r)=r^{-1/2}(r/phi(r))` on `r~R`, yields
\[
|\mathfrak C_c(M)|
\ll
\frac1{\phi(c)}R^{-1/2}
(H+R^2)^{1/2}(X+R^2)^{1/2}
\|a\|_2\|b\|_2
(\log N)^{C_1}.
\tag{10}
\]
Here `||a||_2^2 << H(log N)^{C_1}`.

The all-character expansion is therefore harmless **only after** decomposition by exact conductor and use of (6); principal and imprimitive characters are included in (10), with the conductor-one part treated by the same limiting/trivial bound.

## 5. Sum over the imprimitive character lift c

Since `X>=H`, put
\[
c_X:=D/X^{1/2},\qquad c_H:=D/H^{1/2}.
\]
Ignoring only polylogarithmic factors from `1/phi(c)`, the scalar factor in (10) is
\[
F(c)
\asymp
D^{-1/2}c^{-1/2}
(D^2/c^2+H)^{1/2}(D^2/c^2+X)^{1/2}.
\tag{11}
\]
Split into three ranges.

1. `c<=c_X`: both conductor-square terms dominate, so
   \[
   F(c)\ll D^{3/2}c^{-5/2},
   \]
   summing to `O(D^{3/2})`.
2. `c_X<c<=c_H`: only X dominates, so
   \[
   F(c)\ll D^{1/2}X^{1/2}c^{-3/2},
   \]
   summing to `O(X^{3/4})`, which is `O(D^{3/2})` if `X<=D^2`.
3. `c>c_H`: both sequence lengths dominate, so
   \[
   F(c)\ll D^{-1/2}(HX)^{1/2}c^{-1/2},
   \]
   summing to `O((HX)^{1/2})`. In the M2 scales this is also `O(D^{3/2})` whenever `M^3H<=Q`, because
   \[
   HX=M QH^2,\qquad D^3=Q^3/M^3,
   \]
   and `M^3H<=Q` implies `M^2H<=Q`, hence `HX<=D^3`.

Thus the full all-character/conductor family satisfies
\[
\boxed{
\sum_c |\mathfrak C_c(M)|
\ll
D^{3/2}\,H^{1/2}\,\|b\|_2(\log N)^{C_2}
}
\tag{12}
\]
provided
\[
\boxed{
X=MQH\le D^2=(Q/M)^2,
\quad\text{i.e.}\quad M^3H\le Q.
}
\tag{13}
\]
This condition also implies `H<=D^2`.

## 6. Exact M^-2 algebra

Insert (3) into (12):
\[
\mathfrak C(M)
\ll
D^{3/2}H^{1/2}
\left(\frac{QH}{M}\right)^{1/2}
(\log N)^{C}
.
\]
Since `D=Q/M`,
\[
\boxed{
\mathfrak C(M)
\ll
Q^2H\,M^{-2}(\log N)^C.
}
\tag{14}
\]
This identifies the four exact M factors:

- `D^{3/2}=(Q/M)^{3/2}` from Gauss normalization plus the two primitive large sieves;
- `M^{-1/2}` from the grouped v-coefficient norm;
- together they give `M^{-2}`.

There is no hidden dyadic-M family beyond `O(log N)` cells.

The legal small/medium range is
\[
\boxed{
M\le T:=(Q/H)^{1/3}=N^{(1-\beta)/3}
}
\tag{15}
\]
with a fixed-power inward margin when theorem boundaries are required.

## 7. Large-M absolute handoff and overlap

Direct absolute values in (1) give
\[
\boxed{
\mathfrak C(M)
\ll
\frac{Q^2H^2}{M}(\log N)^{C_3}.
}
\tag{16}
\]
Indeed the m-family contributes `sum_{m~M}1/phi(m)=polylog`, the d-family has length `Q/M`, the h-family length H, and the prime-pair family length `P^2=QH`.

Relative to the unnormalized theorem-facing scale `Q^2H`, (16) saves once `M>>H`. The two ranges overlap by a fixed power throughout the full M2 beta interval, because
\[
\frac TH=N^{(1-\beta)/3-(\beta-1/2)}
=N^{(5/2-4\beta)/3},
\]
and at the hostile endpoint `beta=7/12` the exponent is exactly
\[
\boxed{1/18>0}.
\tag{17}
\]
Hence there is no gap between the `M^-2` range and the direct absolute-value range.

## 8. Dyadic summation and strongest tail threshold

Because all losses above are polylogarithmic after the O(1) representation-multiplicity observation, for every requested A there is a B(A) such that
\[
\sum_{M\text{ dyadic},\ M>(\log N)^B}\mathfrak C(M)
\ll_A Q^2H(\log N)^{-A}.
\tag{18}
\]
For `M<=T`, sum (14), dominated by the first dyadic M. For `M>=T`, (16) already gives fixed-power saving because `T/H>=N^{1/18}` at the worst endpoint.

After the inherited Route125 nonzero-frequency prefactor `H^{-1}` is restored, (14), (16), and (18) become respectively
\[
H^{-1}\mathfrak C(M)\ll Q^2M^{-2}(\log N)^C,
\]
\[
H^{-1}\mathfrak C(M)\ll Q^2\frac HM(\log N)^C,
\]
and
\[
\sum_{m>(\log N)^B}H^{-1}\mathfrak C_m
\ll_A Q^2(\log N)^{-A}.
\tag{19}
\]

## 9. Guardrails

- `d=1` / modulus-one occurs only in the large-M end and is covered directly; `e_1=1` is not treated as oscillatory.
- The principal character modulo squarefree d has `tau_d(chi0)=mu(d)` and is included. Its contribution is smaller than the target under `M^3H<=Q`.
- Nonunit `(Nh,d)>1` or `(v,d)>1` layers are not silently absorbed. G546 applies to the retained proper-projector primitive/unit block; other gcd layers require their prior certified descent.
- `h=0` is not part of the dyadic nonzero-frequency block `|h|~H`; zero/principal frequency must remain a separate Route125/zero-mode component.
- The localizer separation is performed before grouping/Cauchy and costs only polylogarithmic factors.
- Fixed small m is not asymptotically deleted. For `m=3`, `M^{-2}` is only a constant factor, while G535's exact `q=3p,s=3` atom has coefficient tending to 1/2. No log or power saving follows.
- No target N averaging is used; N is fixed and appears only as a unit character twist.

## Blind provisional verdict

**PASS**, subject to post-freeze comparison with G536/Routes231,233,234.

The strongest independently certified statement is not deletion of every proper face, but the tail theorem:
\[
\boxed{
\forall A\ \exists B(A):\quad
m>(\log N)^{B(A)}
\Longrightarrow
\text{proper-projector tail}=O_A(Q^2H(\log N)^{-A})
}
\]
before Route125 `H^{-1}`, uniformly through `beta<=7/12`, while every fixed/small m face, in particular `m=3`, remains a live constant-strength theorem coordinate.

Goldbach remains OPEN.
