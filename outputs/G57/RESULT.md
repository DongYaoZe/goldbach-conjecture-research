# G57 RESULT — Route035 survives hostile audit, with two explicit repairs/clarifications

**Status: verified/proved support lemma for the stated canonical ordered physical `Omega=4` sector; not a Goldbach proof and not a Wu-to-Route006 transport theorem.**

No Lean/lake compilation was run. No push was performed. This child wrote only under `outputs/G57/`.

## 1. Executive verdict

I independently re-derived the canonical root-adjacent four-prime deletion in Route035 and tried to break it at every requested point. The central claim survives:

\[
\boxed{
|P_{H,\mathrm{can},\Omega=4}|
\ll_L
\frac{N(\log\log N)^5}{(\log N)^3}
+N^{3/4+o(1)}+N^{1/2+o(1)}
=o\!\left(\frac{N}{(\log N)^2}\right)
}
\]

for each Route011 dyadic block, uniformly in the canonical ordered sector

\[
m=p_1p_2p_3p_4<N,
\qquad
p_1<p_2<p_3<p_4,
\qquad
d=p_1p_2>\alpha=\frac{\sqrt N}{(\log N)^L},
\qquad k=p_3p_4\asymp H.
\]

The extra logarithm is genuinely supplied by a **dimension-two upper sieve for the pair of linear forms**

\[
t,\qquad N-At,\qquad A=p_1p_2p_3,
\]

not by a sign cancellation. There is no hidden dimension-one degeneration when `N` has many small prime divisors: those primes enlarge the singular factor by at most `O(log log N)`.

Two points in Route035 should be stated more precisely.

1. The exact proper-prime local factor is
   \[
   2C_2\prod_{\substack{q\mid AN\\q>2}}\frac{q-1}{q-2},
   \qquad
   C_2=\prod_{q>2}\frac{q(q-2)}{(q-1)^2},
   \]
   when `(A,N)=1`. Route035 displayed only the variable correction product, which is harmless inside `\ll` but is not the full singular factor.
2. The Huang--Li block-mean argument is justified, as written, when its nonempty cutoffs satisfy `log N << log R`; for a whole dyadic block it is enough that `log N << log H` (e.g. `H>=N^delta` for any fixed `delta>0`). It is **not** a theorem from Huang--Li Lemma 1 for arbitrary subpolynomial `H`. The canonical root-adjacent sector is safely inside the valid range because in fact
   \[
   \frac{\alpha}{2}<H<\frac N\alpha=\sqrt N(\log N)^L.
   \]

Neither clarification changes Route035's conclusion.

## 2. Quarter-shell geometry is correct

Assume

\[
p_1p_2>\alpha=\frac{N^{1/2}}{(\log N)^L},
\qquad
p_1\le p_2\le p_3\le p_4,
\qquad
p_1p_2p_3p_4<N.
\]

Since `p_1p_2<=p_2^2`,

\[
p_2>N^{1/4}(\log N)^{-L/2}.
\]

Also

\[
N>(p_1p_2)(p_3p_4)\ge(p_1p_2)p_2^2,
\]

so

\[
p_2<N^{1/4}(\log N)^{L/2}.
\]

Consequently

\[
p_1>\alpha/p_2>N^{1/4}(\log N)^{-3L/2}.
\]

Furthermore

\[
p_3^2\le p_3p_4<\frac N{p_1p_2}<N^{1/2}(\log N)^L,
\]

so

\[
p_3<N^{1/4}(\log N)^{L/2},
\]

and then

\[
p_4<\frac{N^{1/2}(\log N)^L}{p_3}
<N^{1/4}(\log N)^{3L/2}.
\]

Thus every factor lies in

\[
\boxed{
N^{1/4}(\log N)^{-3L/2}
<p_i<
N^{1/4}(\log N)^{3L/2}.
}
\tag{2.1}
\]

The ratio of the endpoints is `(log N)^{3L}`, so there are only `O_L(log log N)` dyadic intervals per prime and

\[
O_L((\log\log N)^4)
\]

four-dimensional boxes.

If a box `p_i in (P_i,2P_i]` intersects the physical region, the intersecting tuple gives

\[
P_1P_2P_3P_4<N,
\]

and every point of the enlarged box has product `<16N`. Route035's box geometry is therefore correct.

## 3. Fixed triple: exact two-linear-form local data

Fix `p_1,p_2,p_3` and put

\[
A=p_1p_2p_3.
\]

The conditions on `p_4` are intersections of interval inequalities:

- its dyadic box;
- `p_4>p_3`;
- `H<=p_3p_4<2H`;
- `Ap_4<N`.

Hence the allowed `p_4` form one interval `J` (up to integer endpoints), not a fragmented set.

Assume first `(A,N)=1`. For

\[
F(t)=t(N-At)
\]

let `rho(q)` be the number of roots modulo a prime `q`. For sufficiently large `N`, all quarter-shell primes are odd, so `A` is odd and `N` is even. Directly:

\[
\rho(2)=1,
\]

and for odd primes

\[
\rho(q)=
\begin{cases}
2,&q\nmid AN,\\
1,&q\mid AN.
\end{cases}
\tag{3.1}
\]

Indeed, for `q\nmid A` the second form has the root `t=N A^{-1}`; it coincides with the root `t=0` exactly when `q|N`. If `q|A` and `(A,N)=1`, then `N-At` is nonzero modulo `q`, leaving only `t=0`.

The corresponding exact singular product is

\[
\begin{aligned}
\mathfrak S(A,N)
&=\prod_q
\left(1-\frac{\rho(q)}q\right)
\left(1-\frac1q\right)^{-2}\\
&=
\boxed{
2C_2\prod_{\substack{q\mid AN\\q>2}}
\frac{q-1}{q-2}
},
\end{aligned}
\tag{3.2}
\]

where

\[
C_2=\prod_{q>2}\left(1-\frac1{(q-1)^2}\right).
\]

This agrees with the standard Selberg-sieve Goldbach/twin-prime root-count model. Vaughan's Selberg-sieve notes, Examples 4--5, explicitly use `A_d=(rho(d)/d)X+R_d`, `|R_d|<=rho(d)`, with generic `rho(p)=2` and `rho(p)=1` at primes dividing the Goldbach target.

### Uniformity on an arbitrary subinterval

Let `X=P_4`. Instead of needing a special short-interval theorem for the possibly truncated `J`, enlarge `J` to the full dyadic interval `(P_4,2P_4]`, of length `X`. For squarefree `d` supported on small sieve primes,

\[
\#\{t\in(P_4,2P_4]:d\mid F(t)\}
=\frac{\rho(d)}d X+O(\rho(d)),
\tag{3.3}
\]

uniformly in the coefficients `A,N`; this is just counting the `rho(d)` CRT residue classes in an interval. The classical Selberg upper-bound sieve applied to (3.3) therefore gives

\[
\#\{t\in J:t\in\mathbb P,\ N-At\in\mathbb P\}
\ll
\frac{P_4}{(\log P_4)^2}
\prod_{\substack{q\mid AN\\q>2}}\frac{q-1}{q-2},
\tag{3.4}
\]

with an absolute implied constant.

There is one routine sieve technicality: if the reflected prime itself is below the chosen sieve level, it is not counted among the numbers coprime to the small-prime product. Taking the sieve level to be any fixed small power of `P_4`, those exceptional reflected primes contribute only `P_4^c` possibilities for some `c<1`, hence are power-negligible compared with `P_4/(log P_4)^2`. The variable `t` itself is `asymp P_4`, so it is above that sieve level. Negative or zero values of `N-At` created only by enlarging the interval can only enlarge the sifted set and do not invalidate the upper bound; the actual physical set has `N-At>0`.

Thus Route035's use of an arbitrary physical subinterval is valid.

## 4. Many small prime divisors of N do not collapse the sieve dimension

The dangerous correction is

\[
\prod_{\substack{q\mid AN\\q>2}}\frac{q-1}{q-2}.
\]

Use the exact identity

\[
\frac{q-1}{q-2}
=
\frac q{q-1}
\left(1+\frac1{q(q-2)}\right).
\tag{4.1}
\]

The second product over **all** odd primes converges. Therefore

\[
\prod_{\substack{q\mid AN\\q>2}}\frac{q-1}{q-2}
\ll
\prod_{q\mid AN}\frac q{q-1}
=\frac{\operatorname{rad}(AN)}{\varphi(\operatorname{rad}(AN))}
\ll\log\log(3AN).
\tag{4.2}
\]

Since `A<N`, this is `O(log log(3N))`.

This also answers the requested dimension-degeneration attack. If `N` is divisible by an initial segment of small primes, those primes have `rho(q)=1` rather than `2`, but the accumulated loss is precisely the factor (4.2). `N` cannot contain all primes out to a power of `N`; primorial growth forbids it. Away from the finite exceptional set `q|AN`, the sieve still has `rho(q)=2`, so the dimension remains 2. There is no lost global logarithm.

The three large prime factors of `A` individually contribute `1+O(1/p_j)`, hence `1+o(1)`, but the coarser uniform `O(log log N)` bound already suffices.

## 5. Proper-prime reflected contribution in one dyadic box

Because every `P_i=N^{1/4}(log N)^{O_L(1)}`,

\[
\log P_i\asymp\log N.
\]

From (3.4), (4.2), and `Lambda(N-At)<=log N`, for each fixed triple

\[
\sum_{\substack{p_4\in J\\N-Ap_4\in\mathbb P}}
\Lambda(N-Ap_4)
\ll
\frac{P_4\log\log(3N)}{\log N}.
\tag{5.1}
\]

For `i=1,2,3`, the elementary dyadic prime bound gives

\[
\#\{p_i\in(P_i,2P_i]\}\ll\frac{P_i}{\log N}.
\]

Since an intersecting box has `P_1P_2P_3P_4<N`, (5.1) yields

\[
\ll
\frac{N\log\log(3N)}{(\log N)^4}
\tag{5.2}
\]

before the Route006 high-divisor coefficient. In the canonical cell `d=p_1p_2` and

\[
|\mu(d)\log d|=\log d\le\log N,
\]

so the actual weighted proper-prime contribution of one box is

\[
\boxed{
\ll\frac{N\log\log(3N)}{(\log N)^3}.
}
\tag{5.3}
\]

No sign cancellation was used.

## 6. Reflected proper prime powers are uniformly power-negligible

Continue with `(A,N)=1`, and suppose

\[
N-Ap_4=\ell^e,
\qquad e\ge2.
\]

Then `ell<=sqrt N`. The shell bounds give the quantitative lower bound

\[
A=p_1p_2p_3
>N^{3/4}(\log N)^{-5L/2}>\sqrt N
\tag{6.1}
\]

for large `N`, so **uniformly `ell<A`**.

Reducing modulo `A`,

\[
\ell^e\equiv N\pmod A.
\]

Because `(A,N)=1`, `ell` is a unit modulo each `p_j`. In the cyclic group `F_{p_j}^*`, the equation

\[
x^e=N\pmod{p_j}
\]

has either no roots or exactly at most

\[
\gcd(e,p_j-1)
\]

roots. CRT therefore gives at most

\[
\prod_{j=1}^3\gcd(e,p_j-1)\le e^3
\tag{6.2}
\]

roots modulo `A`. This explicitly handles the hostile case where `gcd(e,p_j-1)` is large; no bounded-gcd assumption is being made.

Since `ell<A`, each admissible residue class contains at most one positive `ell`. Also `e<=log_2N`. Hence the number of possible reflected proper prime powers per fixed triple is

\[
\sum_{2\le e\le\log_2N}e^3=O((\log N)^4).
\tag{6.3}
\]

Each `ell^e` determines at most one `p_4`.

Even if the prime-density savings on `p_1,p_2,p_3` are discarded completely, an intersecting box has

\[
P_1P_2P_3<\frac N{P_4}
\ll_L N^{3/4}(\log N)^{3L/2}.
\]

After (6.3), both logarithmic weights, and all `O_L((log log N)^4)` boxes, the total remains

\[
N^{3/4}(\log N)^{O_L(1)}(\log\log N)^4
=N^{3/4+o(1)},
\]

which is `o(N/log^B N)` for every fixed `B`.

## 7. The sector `(A,N)>1` is also power-negligible

Suppose a quarter-shell prime `p|A` also divides `N`. Then for every `t`,

\[
N-At\equiv0\pmod p.
\]

If `Lambda(N-At)` is nonzero, the positive reflected value must be a power of `p`. If two distinct prime factors of `A` divide `N`, then the reflected value is divisible by two distinct primes and its von Mangoldt weight is exactly zero.

So only the case of exactly one shared quarter-shell prime matters. Write

\[
N-At=p^e.
\]

Because

\[
p>N^{1/4}(\log N)^{-3L/2},
\]

we have `e=O_L(1)` (indeed `e<=4+o(1)`). For fixed `A,p,e`, the value

\[
t=\frac{N-p^e}{A}
\]

is unique.

An integer `N` has only `O_L(1)` prime divisors in the quarter shell: if there were `r` distinct such divisors, their product, which divides `N`, would be at least

\[
\left(N^{1/4}(\log N)^{-3L/2}\right)^r,
\]

forcing `r<=4+o(1)`.

After choosing the shared prime, only the other two primes inside `A` are free; `p_4` is determined by the equation above. Ignoring prime-density savings, this gives at most

\[
N^{1/2+o(1)}
\]

weighted mass after logarithmic weights and box losses. Thus the fixed-divisor degeneration of the two-form sieve is safely separated and power-negligible.

A quarter-shell prime divisor of `N` that happens to equal the variable `p_4` but does not divide `A` does not create a fixed divisor of both forms. It is covered by the `q|N` local correction in (3.2); even treating such isolated values separately is power-negligible.

## 8. Squarefreeness, coprimality, ordering, and endpoints

The physical factor `mu^2(dk)` forces `m=dk` squarefree. Hence in the canonical `Omega=4` cell the four prime factors are distinct and `(d,k)=1`.

The ordered residual semantics from G54 make `p_1,p_2` the two smallest prime factors and `p_3,p_4` the residual pair. For a **nonnegative upper bound**, discarding any of the following only enlarges the set:

- the strict order restrictions;
- squarefreeness/distinctness after the canonical sector has already been identified;
- the exact product cutoff `Ap_4<N`;
- one-sided endpoint conventions in the dyadic intervals.

When the product and `H` constraints are kept, they merely cut the `p_4` dyadic box to the single interval `J` used above. Thus no endpoint or coprimality condition creates an omitted positive mass of the critical scale.

## 9. All dyadic/polylog losses still leave a little-o

Summing (5.3) over the

\[
O_L((\log\log N)^4)
\]

four-prime boxes gives

\[
\ll_L
\frac{N(\log\log N)^5}{(\log N)^3}.
\tag{9.1}
\]

Adding Sections 6--7 gives

\[
|P_{H,\mathrm{can},\Omega=4}|
\ll_L
\frac{N(\log\log N)^5}{(\log N)^3}
+N^{3/4+o(1)}+N^{1/2+o(1)}.
\]

Since

\[
\frac{(\log\log N)^5}{\log N}\to0,
\]

this is genuinely

\[
\boxed{o(N/\log^2N)}.
\]

There is no hidden Route006 `log d` loss left: it is exactly the one logarithm already restored in going from (5.2) to (5.3).

If one later sums over **all** root-adjacent dyadic `H` blocks, there is still no problem. Order gives

\[
k=p_3p_4\ge p_2^2\ge p_1p_2=d>\alpha,
\]

while `dk<N` gives `k<N/alpha`. Since `H<=k<2H`,

\[
\frac\alpha2<H<\frac N\alpha.
\]

This is only `O_L(log log N)` dyadic `H` blocks. Even paying this additional factor changes (9.1) only to

\[
N(\log\log N)^6/(\log N)^3=o(N/\log^2N).
\]

## 10. Hostile audit of the Route011 block mean

Route011's block mean can be written, after `m=N-n`, as

\[
M_H=\sum_m\Lambda(N-m)\mu(m)J_{H,m},
\]

where

\[
J_{H,m}
=\sum_{\substack{H\le k<2H\\k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m},
\qquad
x_m=\left\lceil\frac m\alpha\right\rceil-1.
\]

If nonempty, this is the difference of two initial sums with cutoffs `R` both comparable to `H` (one is `H-1`, the other is between `H` and `2H`).

Huang--Li Lemma 1 states its zero-free-region estimates under the explicit hypothesis

\[
\boxed{\log N\ll\log R.}
\tag{10.1}
\]

For

\[
F_R(m):=
\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m},
\]

write

\[
\log(k/m)=\log(R/m)-\log(R/k).
\]

Huang--Li's two estimates then give

\[
F_R(m)
=-\mathfrak S(N)
+O\!\left((1+|\log(R/m)|)e^{-c\sqrt{\log R}}\right).
\tag{10.2}
\]

Thus the two copies of `-mathfrak S(N)` cancel in the block difference, leaving

\[
J_{H,m}\ll
\log N\,e^{-c\sqrt{\log H}}
\tag{10.3}
\]

uniformly whenever (10.1) holds for the block cutoffs. Summing against `Lambda` gives

\[
M_H=O_A(N/\log^A N)
\]

for every fixed `A`.

### Exact range supplied by this proof

The Huang--Li lemma as cited does **not** justify (10.3) for an arbitrary subpolynomial `H`. A clean uniform sufficient range is

\[
\boxed{H\ge N^\delta}
\]

for any fixed `delta>0`, equivalently `log N<<log H`. This is the precise limitation of the difference-of-initial-sums proof based on that lemma.

The canonical root-adjacent cell is much stronger than required:

\[
k=p_3p_4\ge p_2^2\ge p_1p_2=d>\alpha,
\]

so `H>alpha/2`, while `H<N/alpha`. Hence

\[
H=N^{1/2}(\log N)^{O_L(1)},
\]

and (10.1) holds with room to spare. The later Route011 assumption `H>=sqrt N(log N)^R` is needed for its **physical Bombieri--Vinogradov step**, not for this global block mean. Route035's use of the small mean in the root-adjacent sector is therefore valid.

## 11. Dimension-one loophole search

The only genuine local dimension collapse occurs if a prime divides **both** `A` and `N`. Then `N-At` has that fixed prime divisor for every `t`, and the admissible two-form singular product vanishes/degenerates. Section 7 removes precisely this case and shows it is power-negligible because `Lambda` forces the reflected value to be a power of the shared quarter-size prime.

When `(A,N)=1`, even the most adversarial primorial-like `N` changes `rho(q)=2` to `rho(q)=1` only at `q|N`. The total correction is `O(log log N)` by (4.2); generic primes continue to contribute two forbidden classes. Therefore no configuration inside the surviving coprime sector turns the required `1/(log P_4)^2` sieve density into `1/log P_4`.

This was the main plausible loophole, and it does not occur.

## 12. Source audit

The external inputs actually needed here are standard and narrow.

1. **Jing-Jing Huang and Huixi Li**, *On a Variant of the Elliott--Halberstam Conjecture and the Goldbach Conjecture*, arXiv:2005.03811. Lemma 1 explicitly assumes `log N << log R` and gives
   the two `mu(d)/phi(d)` initial-sum estimates with error `exp(-c sqrt(log R))`. This is the source controlling Section 10.
2. **Robert C. Vaughan**, *Math 571, Chapter 4: The Selberg Sieve* (2025 lecture notes), Examples 4--5. These notes record the standard twin-prime/Goldbach Selberg-sieve model `A_d=(rho(d)/d)X+R_d`, `|R_d|<=rho(d)`, with `rho(p)=2` generically and `rho(p)=1` when a prime divides the Goldbach target. The present `t(N-At)` calculation is the same CRT mechanism, with the additional exceptional primes `p|A` computed explicitly above.

No unpublished or conjectural sieve theorem is used in the deletion.

## 13. Parent-facing decision

- quarter-shell implication: **verified**;
- `O_L((log log N)^4)` box count and `P_1P_2P_3P_4=O(N)`: **verified**;
- proper-prime two-linear-form upper sieve on the physical `p_4` interval: **verified**, with exact singular factor (3.2);
- local factor under primorial-like `N`: **verified `O(log log N)`**;
- dimension-one degeneration in the coprime sector: **refuted**;
- proper prime powers: **verified power-negligible**, including worst-case `gcd(e,p_j-1)` and `ell<A`;
- `(A,N)>1`: **verified power-negligible after explicit fixed-divisor split**;
- squarefree/coprimality/order/product endpoints: **no obstruction found; all compatible with the upper bound**;
- Route006 `log d` and all dyadic/polylog losses: **fully restored; final bound remains `o(N/log^2N)`**;
- Route011 root-adjacent block mean: **verified in this sector**, with exact Huang--Li proof range clarified to `log N<<log H`;
- canonical ordered physical `Omega=4` deletion claimed by Route035: **verified/proved support lemma**;
- Wu's `Omega=3` cancellation has thereby been transported into Route006: **false/open, unchanged from G54**;
- all noncanonical/unbalanced higher-`Omega` cells are solved: **false/open**;
- binary Goldbach conjecture: **open**.

### Bottom line

Route035 is not the missing Goldbach theorem, but its local analytic claim is sound. Once the canonical ordered root-adjacent `Omega=4` physical cell has legitimately been isolated, a classical two-dimensional upper sieve supplies one more logarithm than the crude four-prime support bound, and every requested contamination is smaller than `N/log^2N`. The remaining bottleneck stays where G54 placed it: the signed Wu-to-Route006 transport and the noncanonical/unbalanced cells, not this canonical four-prime deletion.
