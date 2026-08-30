# Parent Route 063 — centered p-dilation pairing concentrates the derivative at the small modulus

Date: 2026-08-29

Status: **diagnostic divisor-supported centered algebra only.** Route064 restores the full off-divisor Route006 mean and shows that the apparent `log r` survivor here cancels in the complete centered kernel, leaving a singular-series Möbius coefficient plus short boundary weight. The identities in this route remain useful locally, but this route must not be cited as the full `E_triangle` target. Goldbach remains open.

## 1. Unique-small-prime sector

Assume the subpower or fixed-power Route059 setup and take a squarefree complement

\[
m=pr,
\qquad p\le\alpha<P^-(r),
\qquad r>1.
\tag{1.1}
\]

Thus `p` is the unique prime factor of `m` at or below `alpha` and every nontrivial divisor of `r` is high.

For one fixed complement `m`, the Route006 centered summand associated with a complementary modulus `k|m` and high divisor `d=m/k>alpha` has coefficient

\[
C_m(k)
=
\mu(m)\mu(k)\log\frac{k}{m}
\left(1-\frac1{\varphi(k)}\right).
\tag{1.2}
\]

This is the portion of the centered scalar where the physical indicator `1_{k|m}` is present together with its matching `1/phi(k)` subtraction. The full Route006 mean also has terms with `k\nmid m`; those are deliberately not included in the present divisor-supported packet.

## 2. Pair k=h and k=ph

For every nontrivial divisor `e|r`, put

\[
h=r/e.
\]

The two high divisors `e,pe` correspond to the complementary moduli

\[
k_1=ph,
\qquad k_2=h.
\]

Let

\[
c_k:=1-\frac1{\varphi(k)}.
\]

A direct sign calculation gives

\[
C_m(h)=\mu(e)\log(pe)c_h,
\]

\[
C_m(ph)=-\mu(e)\log e\,c_{ph}.
\]

Hence the exact centered dilation pair is

\[
\boxed{
C_m(h)+C_m(ph)
=
\mu(e)\left[
\log p\,c_h
+\log e\,(c_h-c_{ph})
\right].
}
\tag{2.1}
\]

Because `(p,h)=1`,

\[
\varphi(ph)=(p-1)\varphi(h),
\]

so

\[
\boxed{
c_h-c_{ph}
=-\frac{p-2}{(p-1)\varphi(h)}.}
\tag{2.2}
\]

Thus for `h>1` the full derivative survives only through the suppressed factor `1/phi(h)`; the unsuppressed part has coefficient merely `log p`.

## 3. The exceptional terminal pair h=1

When `h=1`, we have `e=r` and the pair is

\[
k=1,\quad k=p.
\]

But

\[
c_1=1-1=0.
\]

This is simply the exact identity `D_1=0`: the physical term at modulus one is identical to its mean.

Therefore (2.1) becomes

\[
\boxed{
C_m(1)+C_m(p)
=-\mu(r)\frac{p-2}{p-1}\log r.
}
\tag{3.1}
\]

The large derivative has **not** disappeared after centering. It is concentrated at the smallest nontrivial complementary modulus `k=p`.

For large `p`, the factor `(p-2)/(p-1)=1+O(1/p)`; even for fixed odd `p` it is a positive constant. Thus this is genuinely a `Theta(log r)` coefficient.

## 4. All remaining h>1 pairs sum to only a short-log term plus a tiny rough correction

Since `r` is squarefree and alpha-rough, write

\[
Q(r):=
\sum_{h|r}\frac{\mu(h)}{\varphi(h)}
=
\prod_{q|r}\left(1-\frac1{q-1}\right).
\tag{4.1}
\]

Also put

\[
A(r):=
\sum_{h|r}
\frac{\mu(h)}{\varphi(h)}\log\frac rh.
\tag{4.2}
\]

The product derivative gives exactly

\[
\boxed{
A(r)
=Q(r)
\sum_{q|r}
\frac{q-1}{q-2}\log q.
}
\tag{4.3}
\]

Now sum (2.1) over all pairs with `h>1` and `e>1`. Since `mu(e)=mu(r)mu(h)`, the `log p` piece is

\[
\log p\cdot
\mu(r)
\sum_{\substack{h|r\\1<h<r}}
\mu(h)c_h.
\]

Using `sum_{h|r}mu(h)=0`, this equals

\[
\boxed{
\log p\,[-\mu(r)Q(r)-c_r].
}
\tag{4.4}
\]

and is therefore `O(log p)` pointwise.

The derivative-correction piece over `h>1` is

\[
-\frac{p-2}{p-1}\mu(r)\,[A(r)-\log r].
\tag{4.5}
\]

Because every `q|r` satisfies `q>alpha`,

\[
1-Q(r)
\ll \sum_{q|r}\frac1q,
\]

and (4.3) gives

\[
A(r)-\log r
\ll
\log r\sum_{q|r}\frac1q
+
\sum_{q|r}\frac{\log q}{q}.
\tag{4.6}
\]

Using

\[
\omega(r)\le\frac{\log N}{\log\alpha}
\]

and `q>alpha`, the right side is at most

\[
\ll
\frac{(\log N)^2}{\alpha\log\alpha}
\tag{4.7}
\]

up to harmless absolute constants. For the candidate subpower choice

\[
\alpha=\exp((\log\log N)^3),
\]

(4.7) is smaller than every negative power of `log N`.

Hence the total divisor-supported centered coefficient satisfies

\[
\boxed{
\sum_{\substack{k|m\\m/k>\alpha}}
C_m(k)
=
-\mu(r)\frac{p-2}{p-1}\log r
+O(\log p)
+O_A(\log^{-A}N)
}
\tag{4.8}
\]

for every fixed `A`, under the subpower alpha choice. The large derivative is therefore asymptotically concentrated at `k=p`.

For a fixed-power alpha, (4.6) is still small when `r` is alpha-rough, but the short term `log p` may be a fixed fraction of `log N`; the qualitative concentration remains valid.

## 5. Resulting arithmetic obstruction

Summing the leading term (3.1) over the unique-small-prime sector gives the concrete shifted correlation

\[
\boxed{
\mathcal C_p(N;\alpha)
:=
\sum_{\substack{r<N/p\\P^-(r)>\alpha\\r\text{ squarefree}}}
\mu(r)\Lambda(N-pr)\log r,
}
\tag{5.1}
\]

with the Route006 moving endpoint and positivity restrictions inserted as appropriate. The leading centered-divisor contribution is essentially

\[
-\frac{p-2}{p-1}\mathcal C_p(N;\alpha).
\tag{5.2}
\]

This is not an ordinary primes-in-AP problem. It is a fixed-shift Möbius–prime correlation along the linear form

\[
N-pr.
\]

The fact that `p` is small does not remove the Möbius parity of the alpha-rough variable `r`.

Averaging (5.1) over `p<=alpha` produces a short-long bilinear shifted Möbius–prime form, which is a sharper possible target for modern dispersion/Kloosterman or Möbius-orthogonality methods than the old balanced-semiprime root cell.

## 6. Scope: this is not yet the full E_triangle

The full mean in Route006 contains pairs `(m,k)` with `k\nmid m`. Route063 only combines the **divisor-supported centered packet** where `k|m` and the physical term is present.

Therefore (4.8) does not assert

\[
E_\triangle=\sum_p \mathcal C_p+\text{small}.
\]

To obtain such a formula one must also organize the off-divisor mean. Globally that mean is already known to be

\[
-\mathfrak S(N)C_\mu(N)+\text{small},
\]

but factor-restricting it can recreate shifted Möbius correlations. This is the same centering discipline emphasized in G91 and Route059.

The safe conclusion is narrower: **the p-dilation physical gain does not survive centering uniformly; the first unsuppressed derivative is a small-modulus rough Möbius–prime correlation.**

## 7. Why this is useful even as a no-go correction

The old square-root hyperbola left an open family involving balanced/off-balanced semiprime divisors near the root. Routes059–063 reorganize the obstruction as follows:

1. rough composite physical high coefficients vanish exactly;
2. exposing one small prime permits p-dilation pairing;
3. all nonterminal centered pairs reduce to `log p` plus `1/phi(h)` corrections;
4. the full derivative is forced into `k=p`, where `p` is subpower/small;
5. the remaining analytic target is (5.1), not a generic root-semiprime AP theorem.

Thus failure of the hoped-for full-log gain is itself informative: it identifies the precise centered parity survivor.

## 8. Classification

- centered pair identity (2.1)–(2.2): **proved exact**;
- `D_1=0` terminal degeneration: **proved exact**;
- large derivative survives at `k=p`: **proved exact**;
- remaining `h>1` short-log sum (4.4): **proved exact**;
- rough correction (4.5)–(4.7): **proved bound**;
- derivative concentration formula (4.8): **candidate proved lemma, pending hostile audit of constants/uniformity**;
- shifted correlation (5.1) is controlled by ordinary BV because `p` is small: **refuted / wrong theorem interface**;
- current literature controls the p-averaged version sufficiently for Goldbach: **open**;
- full Route006 mean is included in (4.8): **no**;
- Goldbach conjecture: **open**.

## Bottom line

Subpower hyperbola plus p-dilation does not simply delete the derivative after centering. Instead, it transports almost the entire derivative to the smallest complementary modulus `p`; all other divisor-supported centered pairs have only short-log or alpha-rough Euler-factor corrections. Within the divisor-supported centered packet, the resulting explicit survivor is the rough shifted Möbius–prime correlation `C_p(N;alpha)` with a `log r` weight. Route064 shows that once the entire off-divisor mean is restored, this `log r` is canceled and the full centered coefficient becomes a short physical boundary term plus `mathfrak S(N) mu(m)`. Thus the present route is a diagnostic of derivative migration, not the final centered obstruction.