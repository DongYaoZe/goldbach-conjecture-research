# G458 PROVISIONAL — blind Irving Theorem 1.1 extension of the Route179 first-high fixed-positive-power packet

Date: 2026-08-30

## Blind status

This provisional derivation was completed **without reading** `outputs/G455/**` and without reading any `synthesis/PARENT_ROUTE_196*` file.

Inputs used independently:

- `00_RESEARCH_PROTOCOL.md` and `tasks/G458.md`;
- Route166 and Route179 synthesis notes;
- imported independent Route166 proof base `outputs/I28B/RESULT.md`, `outputs/I29B/{RESULT,TRACE}.md`, and the relevant Poisson/CRT normalization in `outputs/I29D/RESULT.md`;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, primary PDF, especially Theorem 1.1 and its proof.

Goldbach remains OPEN.

## Provisional verdict

**Positive.** On the Route179 first-high fixed-positive-power packet, Irving Theorem 1.1 legally replaces the Bettin–Chandee off-zero bound on the primitive unequal-prime main sector and yields a strictly larger fixed-positive-power polygon.

Write
\[
P=N^\alpha,\qquad S=N^\nu,\qquad \alpha>\frac12,\quad \nu>0.
\]
On every compact strict cell satisfying
\[
\boxed{19\alpha+10\nu<10},
\qquad
\boxed{34\alpha+21\nu<18},
\tag{P.1}
\]
the first-high fixed-positive-power packet is power-saving after the same principal/zero-mode/diagonal/easy-sector deletions inherited from Routes166/179.

The literal three Irving-term inequalities are
\[
15\alpha+10\nu<8,
\qquad
19\alpha+10\nu<10,
\qquad
34\alpha+21\nu<18.
\tag{P.2}
\]
On the post-root half-plane `alpha>1/2`, the first is strictly implied by the second. Irving's theorem-range condition
\[
P\ge (SP)^{2/3}
\iff \alpha\ge2\nu
\tag{P.3}
\]
is automatically satisfied throughout the strict polygon (P.1). The upper theorem range `P<=(SP)^{3/2}` is automatic.

Equivalently, the effective polygon is
\[
\frac12<\alpha<\frac{10}{19},
\qquad
0<\nu<\min\left\{\frac{18-34\alpha}{21},\frac{10-19\alpha}{10}\right\}.
\tag{P.4}
\]
The active boundary switches at
\[
\alpha=\frac{30}{59},\qquad \nu=\frac2{59}.
\tag{P.5}
\]
Thus for `1/2<alpha<=30/59` the third Irving term binds, while for `30/59<=alpha<10/19` the `Qx^(9/10)` term binds.

## 1. Exact Route166 theorem-facing phase

After the Route166 target-gcd normalization and Cauchy in the long reflected cofactor, the unequal-prime main sector has
\[
s_1\equiv s_2\pmod{d_1}
\]
and Poisson period
\[
W=d_1p_1p_2
\]
(up to the subpower low-divisor factors in the fully retained I29D formulation). The material frequency length is
\[
\boxed{H\asymp d_1P^2S/N}.
\tag{P.6}
\]
For nonzero frequency `h`, the exact CRT phase contains
\[
e\!\left(
 hN'\frac{s_1-s_2}{d_1}
 \frac{\overline{p_1s_2}}{s_1p_2}
\right),
\tag{P.7}
\]
plus the already-certified flat phase
\[
e\!\left(\frac{hN'}{d_1p_1p_2s_1}\right).
\tag{P.8}
\]

Fix `d_1,s_2,h` and all smooth/Mellin parameters. Put
\[
\mathfrak q=s_1p_2.
\tag{P.9}
\]
On the primitive layer the phase (P.7) is exactly
\[
e_{\mathfrak q}(a(\mathfrak q)\overline{p_1}),
\tag{P.10}
\]
where the unit `s_2^{-1}` is absorbed into the numerator and the numerator may depend on `\mathfrak q`.

Irving Theorem 1.1 places
\[
\max_{(a,q)=1}
\]
**inside** the modulus average, so such modulus-dependent primitive numerators are legal.

The flat factor (P.8), the fixed-share smooth cutoff, and logarithmic first-high weights are smooth in `p_1` on a dyadic block and have only polylogarithmic/bounded-variation norms. Irving's proof itself removes `log p` by partial summation and removes the dyadic product restriction by Fourier analysis in the Vaughan decomposition; the same dyadic smooth-weight attachment costs only `N^{o(1)}` and does not alter the power polygon.

## 2. `q=s_1p_2`: uniqueness and subset legality

In the claimed region,
\[
\nu<\alpha
\]
with a fixed power gap. Hence the prime scales `s_1~S` and `p_2~P` are disjoint for large `N`.

Therefore the semiprime modulus
\[
\mathfrak q=s_1p_2
\]
has a **unique** representation by one prime on the `S` scale and one prime on the `P` scale. There is no hidden factorization multiplicity.

The products lie in `SP <= q < 4SP`; split this into `O(1)` ordinary dyadic modulus blocks. Our semiprimes form only a subset of all integers `q~Q_I`, where
\[
Q_I\asymp SP.
\]
Since Irving bounds the nonnegative sum of maxima over **all** such moduli, restricting to the semiprime subset is legal.

For the prime variable `p_1`, the main sector has `p_1!=p_2` and `P>>S`, so
\[
(p_1,\mathfrak q)=1.
\]

## 3. Irving primary theorem

Irving Theorem 1.1 states, for `Q^(3/2)>=x>=Q^(2/3)`, that
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{5/4}x^{5/8}+Qx^{9/10}+Q^{7/6}x^{13/18}\right)Q^\varepsilon,
\tag{P.11}
\]
where
\[
S_q(a;x)=\sum_{p\sim x,(p,q)=1}e_q(a\bar p).
\]

For the Route179 attachment,
\[
Q=Q_I\asymp SP=N^{\alpha+\nu},
\qquad x=P=N^\alpha.
\tag{P.12}
\]
The lower theorem range is `alpha>=2nu`; the upper range is automatic.

## 4. Exact material-frequency restoration

The important normalization is that Irving already sums the `s_1,p_2` modulus family and the prime variable `p_1`.

For each fixed `s_2` and nonzero material frequency `h`, apply (P.11). The only polynomial outer families left to restore are

- `s_2`: size `S`;
- material frequencies: `H`;
- the Poisson prefactor from Route166: `L/P^2`, with `L=N/S`.

Thus
\[
\frac{L}{P^2}\cdot S\cdot H
\asymp
\frac{N/S}{P^2}\cdot S\cdot\frac{P^2S}{N}
=\boxed{S},
\tag{P.13}
\]
up to the inherited subpower low-divisor factors.

After Cauchy the natural variance target is `NS`: multiplying by the long-variable length `L=N/S` then gives the square target `N^2`. Therefore it is enough that each Irving term in (P.11) be `N^{1-c}`.

Substituting (P.12), the three Irving powers are
\[
E_1=\frac54(\alpha+\nu)+\frac58\alpha
=\frac{15\alpha+10\nu}{8},
\tag{P.14}
\]
\[
E_2=(\alpha+\nu)+\frac9{10}\alpha
=\frac{19\alpha+10\nu}{10},
\tag{P.15}
\]
\[
E_3=\frac76(\alpha+\nu)+\frac{13}{18}\alpha
=\frac{34\alpha+21\nu}{18}.
\tag{P.16}
\]
Hence `E_i<1` gives exactly (P.2).

No frequency factor is missing: the factor `H` in (P.13) is the full material-frequency family; unlike Bettin–Chandee, Irving is applied separately for each `h`.

## 5. Redundancies and exact polygon

If `alpha>1/2` and
\[
19\alpha+10\nu<10,
\]
then
\[
15\alpha+10\nu
<10-4\alpha<8,
\]
so the first Irving inequality is redundant.

The remaining two boundaries cross when
\[
\frac{18-34\alpha}{21}
=\frac{10-19\alpha}{10},
\]
namely
\[
\alpha=30/59,\qquad \nu=2/59.
\]

Moreover (P.1) with `alpha>1/2` implies `nu<1/21`, hence `alpha>2nu`. Thus the Irving theorem-range condition is safely interior to the claimed polygon.

## 6. Nonprimitive numerator layers

For the main phase, after removing the unit `s_2`, the numerator is schematically
\[
a\equiv hN'\frac{s_1-s_2}{d_1}\pmod{s_1p_2}.
\tag{P.17}
\]
The congruence `s_1≡s_2 (mod d_1)` makes the quotient integral.

### The `p_2` factor

Since `|s_1-s_2|<O(S)<<P~p_2` and `0<|h|<=H<P` throughout the polygon, `p_2` divides neither the difference quotient nor `h`. Hence nonprimitivity at `p_2` can only come from `p_2|N'`.

There is at most one giant prime `p_2>sqrt(N)` dividing `N'`. Fixing that exceptional `p_2` removes an entire `P`-sized prime family. A direct bound on the remaining `p_1,s_1,s_2,h` families after the Poisson factor is
\[
\ll P S^2=N^{\alpha+2\nu+o(1)},
\]
versus the variance target `NS=N^{1+\nu}`. It is power-saving whenever
\[
\alpha+\nu<1,
\]
which is automatic in (P.1).

### The `s_1` factor

For distinct primes `s_1,s_2`, one has `s_1∤(s_1-s_2)`. Thus nonprimitivity at `s_1` comes only from `s_1|hN'`.

- If `s_1|N'`, there are only `O(1/nu)` such primes on the fixed-power `S` block. Descending the phase to modulus `p_2~P` and applying Irving at `Q~P,x~P` gives the worst term `P^(19/10+o(1))`; after restoring `s_2,h` and the Poisson factor this is power-saving under `19alpha<10`, implied by (P.1).
- If `s_1|h`, write `h=s_1h_1`; the frequency count gains the exact factor `1/S`. After descending again to modulus `p_2`, the restored bound has the same requirement `19alpha<10`, again implied by (P.1).

Thus the primitive main layer is not hiding a nonprimitive obstruction.

## 7. Principal, zero mode and easy sectors

No new principal analysis is needed. Route179's weighted Möbius coefficient
\[
b_u(n)=\mu(n)H_R(n)^{-u}
\]
has the certified all-residue maximal BV estimate on the needed macroscopic dyadic blocks, uniformly in `u>=0`. It kills the centered principal packet before the off-zero Irving step, and the complete `u` family has only `O(1)` dyadic mass.

Inherited Route166 easy sectors remain power-small or exactly zero:

- `h=0`: centered hard/mean expansion cancels pointwise after the common small residue is solved;
- `s_1=s_2`: diagonal has the existing fixed-positive-power `S^{-1/2}` saving;
- `p_1=p_2, s_1!=s_2`: hard-hard vanishes in the primitive sector; mean pieces retain a `1/P` density gain;
- `p_i|N'`: at most one giant prime and direct-power small;
- squarefree correction `s|ell`: retains the fixed `S^{-1}`-type shortening and is power-small for fixed `nu>0`;
- floor/completion and fixed-share endpoint errors remain power-small;
- all original low-divisor, Mellin/tensor, and weighted-first-high `u` families are only `N^{o(1)}` and are restored after a fixed Irving power margin is obtained.

## 8. Comparison with the old Route166 polygon

The old fixed-positive-power Bettin–Chandee polygon was
\[
33\alpha+36\nu<17,
\qquad
\alpha+\nu<8/15.
\]

The Irving polygon (P.1) is substantially larger. At `alpha=1/2`, Route166 permits only `nu<1/72`, whereas Irving permits `nu<1/21`. Irving also extends the post-root giant exponent from the old limiting `17/33` toward `10/19` as `nu→0+`.

This is still only a local first-high fixed-positive-power theorem. It does not treat the subpower endpoint, does not cover all fixed-power cells, and does not imply Goldbach.

## Provisional classification

- exact `q=s_1p_2` Irving attachment: `proved_lemma` from the Route166 CRT formula plus Irving Theorem 1.1;
- material-frequency restoration (P.13): `proved_lemma`;
- effective polygon (P.1)/(P.4): `proved_lemma` conditional only on the cited literature theorem and inherited hostile-certified Route166/179 setup;
- principal/easy sectors: inherited hostile-certified inputs;
- Goldbach: `open`.
