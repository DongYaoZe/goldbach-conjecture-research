# G472 TRACE — dense divisibility / deterministic modulus splitting against Route200 Type III

Date: 2026-08-30
Durable child: `goldbach-g472-260830`
Logical session: `s_131eba8ff145ab28822d25f5`

## Task and protocol

Target the certified Route200 residual-free U1 weighted balanced Type-III reciprocal cell

\[
T_q(K)=\sum_{d,\ell,k\asymp T}
 a_d b_\ell c_k\,e_q(K\overline{d\ell k}),
\qquad T=P^{1/3},
\]

with
\[
P=N^\beta,\quad Q=N^{1/2}=P^\rho,\quad
\rho=\frac1{2\beta},\quad \frac9{16}<\beta<\frac7{12},
\]
so
\[
\frac67<\rho<\frac89.
\]
The reduced Route200 packet has primitive squarefree `q~Q` and primitive numerator after the already-performed gcd descent. Thus every divisor of `q` is coprime to `K` and to `d\ell k`; no modulus factor can disappear by a further numerator gcd descent or by dividing a physical inverse variable.

Only `outputs/G472` was written. No Lean/lake and no push.

## Project sources read

- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`.
- `synthesis/PARENT_ROUTE_202_main_Vaughan_cutoff_conservation_lemma.md`.
- `synthesis/PARENT_ROUTE_203_wave16_postacceptance_live_map.md`.
- `outputs/G442/RESULT.md` (exact post-9/16 balance target).
- `outputs/G451/RESULT.md` (literal asymmetric Vaughan balanced Type-III packet).
- neighboring G466--G474 task packets only, to understand division of labor.

No task-imposed sibling blinding rule exists for G472.

## Primary literature checked

### D. H. J. Polymath, *New equidistribution estimates of Zhang type*

arXiv:1402.0811; Algebra & Number Theory 8 (2014), 2067--2199.

Exact interfaces used:

1. Definition 2.1: `i`-tuply `y`-dense divisibility and the controlled factorization property.
2. Definition 2.6(iii): Type III requires three **smooth** coefficient sequences at scales `N1,N2,N3`, one arbitrary rough coefficient sequence `alpha` at scale `M`, pairwise conditions
   \[
   N_iN_j\gg x^{1/2+\sigma},
   \]
   individual conditions
   \[
   x^{2\sigma}\ll N_i\ll x^{1/2-\sigma},
   \]
   and modulus range `Q \ll x^{1/2+2 varpi}` over a densely-divisible modulus family.
3. Theorem 2.8(v):
   \[
   \sigma>\frac1{18}+\frac{28}{9}\varpi+\frac29\delta,
   \qquad \varpi<\frac1{12},
   \]
   implies the singly densely-divisible Type-III estimate.
4. Section 7: the proof itself factors a densely-divisible modulus `d=rs`; dense divisibility is already consumed internally to optimize the diagonal/off-diagonal balance. This is not a statement that an arbitrary external factor of the modulus can simply be discarded.

### Heath-Brown / ternary divisor comparison

D. R. Heath-Brown, *The divisor function d_3(n) in arithmetic progressions*, Acta Arith. 47 (1986), 29--56, was checked at bibliographic/interface level. Its classical ternary-divisor exponent is far below the Route200 modulus exponent and does not provide a missing deterministic factor-split interface. The later Polymath dense-modulus theorem is the stronger source relevant here.

## 1. First correction: the balanced Polymath ceiling is 4/7, not 2/3

Put the Polymath ambient variable at the literal Route200 prime scale `x=P`, with the three smooth factors all at `P^(1/3)` and no positive-power rough fourth factor.

The three pair-product and individual conditions permit at most
\[
\sigma<\frac16.
\]
Indeed the equal triple is exactly on all three `sigma=1/6` balance boundaries.

Theorem 2.8(v), even granting `delta -> 0`, then gives
\[
\varpi<\frac9{28}\left(\frac16-\frac1{18}\right)=\frac1{28},
\]
so the actual balanced-triple modulus ceiling is
\[
\boxed{Q<P^{4/7-o(1)}}.
\]

The often-quoted `P^(2/3)` comes only from the coarse independent condition `varpi<1/12`; it cannot be simultaneously realized with the balanced `P^(1/3)^3` Type-III length conditions.

Hence Route200's
\[
Q=P^\rho,\qquad 6/7<\rho<8/9,
\]
is separated from the literal published balanced Type-III range by an enormous fixed power.

## 2. Favorable dense-divisibility grant

To make the no-go stronger, all split arguments below grant the most favorable possible dense-divisibility inheritance: whenever `q=q1 q2` is selected, assume the complementary factor `q2` is itself in exactly the densely-divisible class required by the theorem, with no degradation of the `delta` parameter.

This is stronger than ordinary single dense divisibility guarantees. Thus failure below is not caused by inability to inherit dense divisibility.

## 3. CRT leaves a live q1 phase

For `(q1,q2)=1`, `(d\ell k,q)=1`,
\[
 e_{q_1q_2}(K\overline{d\ell k})
 =e_{q_1}(K\overline{q_2}\,\overline{d\ell k})
  e_{q_2}(K\overline{q_1}\,\overline{d\ell k}).
\]
Therefore applying a theorem only to `q2` does not reduce the original packet to a bare `q2` Type-III sum: it leaves a joint periodic multiplier in the product `d\ell k` modulo `q1`.

Because the reduced numerator is primitive, this first factor cannot descend away. Because the inverse variables are coprime to `q`, `q1` cannot be a multiplicative divisor of any physical variable.

## 4. Absorbing q1 as the sole rough Polymath factor: exact contradiction

Write
\[
q_1=P^\eta,\qquad q_2=P^{\rho-\eta}.
\]
The most optimistic legal interpretation of multiplicatively absorbing `q1` is to use it as the one rough `alpha` factor in Polymath Type III. The ambient scale becomes
\[
x'=P^{1+\eta},
\]
while the three smooth Route200 factors remain `P^(1/3)`.

The binding pair-product condition gives
\[
\sigma\le \sigma_{\max}(\eta)
=\frac{1-3\eta}{6(1+\eta)}.
\]
Already obtaining positive `varpi` in Theorem 2.8(v) requires
\[
\sigma_{\max}(\eta)>\frac1{18}
\iff \boxed{\eta<\frac15}.
\]

Optimizing `varpi` at this `sigma_max`, still with `delta->0`, gives the largest complementary modulus on the original `P` scale:
\[
\boxed{q_2<P^{(4+\eta)/7-o(1)}}.
\]
But the actual complementary factor has exponent `rho-eta`, so legality requires
\[
\rho-\eta<\frac{4+\eta}{7}
\iff
\boxed{\eta>\frac{7\rho-4}{8}}.
\]
Since `rho>6/7`,
\[
\frac{7\rho-4}{8}>\frac14.
\]
Thus any such split would need simultaneously
\[
\boxed{\eta>1/4\quad\text{and}\quad \eta<1/5,}
\]
a contradiction.

This proves an exact black-box no-go for every deterministic split in which the discarded modulus factor is inserted as Polymath's one rough multiplicative coefficient.

## 5. “Absorb q1 into one physical variable” has two meanings; both fail

### 5.1 Literal multiplicative absorption is impossible on inverse support

Since `(q,d\ell k)=1`, no positive divisor of `q` divides `d`, `ell`, or `k`. Replacing, for example, `d` by `q1 d` changes the integer being summed. If `q1` is then summed as a new factor, this is exactly the rough-alpha model of Section 4 and is impossible by the parameter contradiction above.

If `q1` is fixed, the sequence `n=q1 d` is supported only on multiples of `q1`; it is not one of the smooth coefficient sequences allowed by Definition 2.6(iii).

### 5.2 Congruence parametrization / shortening is even worse

One may impose a residue modulo `q1` and write schematically
\[
d=c+q_1m,
\qquad m\asymp P^{1/3-\eta}.
\]
This is an affine shifted inverse variable, not a multiplicative smooth factor, so it already lies outside the theorem.

Even granting the fictitious favorable model in which this behaves like a genuine smooth factor of length `P^(1/3-eta)`, the ambient triple product becomes `P^(1-eta)`. The optimized Polymath ceiling for `q2` on the `P` scale is then
\[
P^{(8-11\eta)/14}.
\]
Requiring `P^(rho-eta)` below this gives
\[
\boxed{\eta>\frac{14\rho-8}{3}}.
\]
At the smallest Route200 `rho=6/7` this already says `eta>4/3`, impossible. Thus even the fictitious multiplicative shortening model cannot bridge the scale.

## 6. Divisor switching creates an exact 3/7--4/7 mirage

Return temporarily to the progression-side model `n~P`, `n=a (mod q)`. Write
\[
n-a=qm.
\]
Since `q=P^rho`, the quotient has length
\[
m\asymp P^{1-\rho}.
\]
Now take the largest balanced-Polymath complementary modulus
\[
q_2=P^{4/7},\qquad q_1=P^{\rho-4/7}.
\]
Then exactly
\[
\boxed{q_1m=P^{3/7}.}
\]
This is numerically striking: it produces the same `3/7 x 4/7` balance that G442 identifies at the hostile top.

But it is not a legal Type-III factorization. The identity is
\[
n=a+q_2(q_1m),
\]
so `q1 m` is the **progression quotient**, not an independent multiplicative factor of the convolution `d*ell*k`. The original full-modulus condition is equivalent to retaining
\[
q_1\mid \frac{n-a}{q_2}.
\]
Dropping this condition changes the packet. Keeping it leaves a `q1`-periodic selector on the quotient and therefore restores exactly the information from the discarded modulus factor.

Thus divisor switching reveals a useful balance identity but does not produce a legal black-box Polymath Type-III sum. A theorem that treats the triple convolution jointly with this quotient-divisibility selector would be a genuinely new four-variable / mixed-modulus theorem.

## 7. Completion modulo q2 does not erase q1

The best standard way to separate the leftover `q1`-phase is multiplicative Fourier expansion.

For prime `r=q1`, on units modulo `r`,
\[
g(n)=e_r(A\bar n)
\]
has character coefficients
\[
c_\chi=\frac1{r-1}\sum_{u\ne0}e_r(A\bar u)\overline{\chi(u)}.
\]
After `v=u^{-1}`, every nonprincipal coefficient is a normalized Gauss sum of magnitude
\[
|c_\chi|=\frac{\sqrt r}{r-1},
\]
while the principal coefficient has magnitude `1/(r-1)`. Hence
\[
\boxed{\sum_\chi |c_\chi|\asymp \sqrt r.}
\]

This is the optimal standard separable completion: each mode contributes
\[
\chi(d)\chi(\ell)\chi(k).
\]
But the Polymath Type-III theorem requires all three of these sequences to be smooth; multiplying them by a positive-conductor character modulo a positive-power `q1` leaves the literal coefficient class.

If one ignores that interface failure and triangle-sums the modes, the exact l1 cost is `q1^(1/2+o(1))`. For the minimal `q1` needed merely to reduce from `rho>=6/7` to the original `P^(4/7)` theorem scale, `eta>=2/7`, this is at least `P^(1/7)`, vastly larger than the `P^(-1/42)` hostile-top gain Route200 seeks.

Composite squarefree `q1` only introduces the corresponding product-character bookkeeping; no deterministic completion makes the factor disappear for free.

## 8. Rebasing Polymath at the full Route125 ambient scale N also fails

One might try to avoid the modulus mismatch by taking Polymath's ambient variable to be `x=N`, since `q=N^(1/2)` is then exactly at the square-root level, and use the Route125 complementary physical variable as the rough fourth coefficient.

This fails before any modulus issue. The three balanced prime-decomposition factors have sizes
\[
N^{\beta/3},N^{\beta/3},N^{\beta/3},
\]
so any pair has product
\[
N^{2\beta/3}<N^{7/18}<N^{1/2}.
\]
Definition 2.6(iii) requires every pair to exceed `x^(1/2+sigma)` for some positive `sigma`. Thus the full-`N` rebasing is impossible.

## 9. Dense divisibility is already used inside the published theorem

Section 7 of Polymath factors its theorem modulus `d=rs` at an optimized scale before Cauchy--Schwarz. The resulting theorem still has the global Theorem-2.8(v) parameter restriction above. Therefore repeating the statement “q is densely divisible, so split q again” does not create an independent second modulus saving. Any external split must still account for the complementary phase/congruence, and the explicit tests above show where it returns.

For G472 the no-go was proved granting the strongest favorable inheritance for `q2`, so this is not merely a complaint about whether one-dense divisibility passes to arbitrary divisors.

## 10. What remains potentially new

The exact failures isolate theorem classes that would actually be new and useful:

1. a Type-III theorem allowing a positive-power periodic/character twist simultaneously on all three smooth factors while retaining a strong `q2` average;
2. a four-variable theorem for the switched relation
   \[
   d\ell k-a=q_2 t,
   \quad t\text{ carrying a dense }q_1\text{-divisibility selector};
   \]
3. a genuinely joint theorem on the original full modulus `q=P^(6/7..8/9)` rather than a deterministic factor split;
4. modern complete-Kloosterman / trace-function bridges, which are assigned separately to G473/G474.

No legal Polymath/Heath-Brown black-box subfamily deletion beyond `beta=9/16` was obtained.

## Reproducibility

`outputs/G472/checker.py` verifies with exact rational arithmetic:

- `rho in (6/7,8/9)`;
- the exact balanced Polymath ceiling `4/7`;
- the rough-alpha split conditions `eta<1/5` and `eta>(7rho-4)/8>1/4`;
- the optimistic shortening contradiction;
- the divisor-switch identity `(1-rho)+(rho-4/7)=3/7`;
- failure of full-`N` pair balance.

It checks 1,000 strict rational beta cells and prints `ALL ASSERTIONS PASSED`.

## Status

- exact Polymath theorem/interface transcription: **literature / primary checked**;
- balanced `4/7` ceiling: **proved derivation from Theorem 2.8(v)**;
- rough-alpha deterministic split no-go: **proved lemma**;
- affine shortening model no-go: **proved stronger optimistic no-go**;
- `3/7 x 4/7` divisor-switch identity: **proved lemma**;
- divisor-switch identity is itself a legal Type-III bridge: **NO**;
- completion removes q1 at no cost: **NO**;
- nonempty post-9/16 subfamily theorem from these deterministic splits: **NO**;
- Goldbach conjecture: **OPEN**.

## Freeze / completion metadata

`RESULT.md` was frozen read-only after finalization.
SHA-256: `d16c9904f5fcacf8382e60a938e72045af0277a5c3ba26aff1059f64f2a64b9f`.
`checker.py` rerun after freeze: 1,000 strict rational beta cells, all assertions passed.
Project-side writes are confined to `outputs/G472/`.
