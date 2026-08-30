# G395 RESULT — first-crossing divisor selector deletes the primitive ultra-smooth residual

Date: 2026-08-30
Durable child: `goldbach-g395-260830`

## Verdict

**Candidate breakthrough: proved exact combinatorial selector + primary-source-compatible Fouvry--Shparlinski attachment, pending independent hostile duplication. Goldbach remains OPEN.**

Work on exactly the selector-compressed residual requested by G395:

\[
Q=A=N^{1/2},\qquad M=N^\beta,
\qquad \frac{10}{19}<\beta<\frac{15}{28},
\]

with primitive squarefree

\[
u\asymp N^\beta
\]

and

\[
\boxed{
P^+(u)\le N^a,
\qquad
a:=3\beta-\frac32,
}
\tag{G395.1}
\]

using fixed positive margins.

The main conclusion is positive and differs from the old generic all-small problem:

> the ultra-smooth hypothesis permits an **exact random-permutation first-crossing divisor partition of unity whose expected weight separates into one d-variable coefficient and one e-variable coefficient**. With a fixed crossing threshold chosen below, every selected divisor pair lies strictly inside the already-certified Fouvry--Shparlinski Lemma-2.4 third-branch region.

Thus no new Maynard theorem or stronger reciprocal exponent is needed for this primitive squarefree nonzero residual. The new ingredient is the exact selector/combinatorial redistribution.

Because this is a new positive anatomy bridge, the research protocol requires hostile duplication before parent promotion. The combinatorial identities and exponent calculations below are proved; the final Route125 attachment is recorded as `candidate_breakthrough` until independently audited.

---

## 1. Ultra-smoothness forces many prime factors

Since `u` is squarefree and every prime divisor is at most `N^a`,

\[
\omega(u)\ge \left\lceil\frac\beta a+o(1)\right\rceil.
\tag{G395.2}
\]

At the first BC wall,

\[
\beta=\frac{10}{19},\qquad a=\frac3{38},\qquad \frac\beta a=\frac{20}{3},
\]

so at least seven prime factors are forced.

The equation `beta/a=6` occurs at

\[
\boxed{\beta=9/17.}
\]

For every fixed interior cell `beta<15/28`, one has `beta/a>5`, so in fact at least **six** prime factors are forced. Five factors become possible only in the endpoint limit `beta -> 15/28`, where `beta/a -> 5`.

This abundance is enough to build a theorem-good composite block without choosing a canonical balanced factorization.

---

## 2. Exact first-crossing partition of unity

Fix a threshold `Y>1`. Write squarefree

\[
u=\prod_{i=1}^k p_i.
\]

Take a uniformly random permutation of its prime factors and multiply them in that order until the running product first exceeds `Y`. Let the first-crossing prefix product be `d` and let `e=u/d`.

For a squarefree divisor `d|u`, put

\[
s:=\omega(d)
\]

and

\[
\boxed{
c_Y(d):=\#\{p\mid d:d/p\le Y<d\}.}
\tag{G395.3}
\]

### Lemma G395.A — exact separated first-crossing weight

For `e=u/d`, the probability that the first-crossing prefix is exactly `d` is

\[
\boxed{
\lambda_Y(d,e)
=
\frac{c_Y(d)}{s\binom{s+\omega(e)}s}.
}
\tag{G395.4}
\]

Hence, for fixed `s`,

\[
\boxed{
\lambda_Y(d,e)
=
\underbrace{\frac{c_Y(d)}s}_{d\text{-only}}
\underbrace{\binom{s+\omega(e)}s^{-1}}_{e\text{-only}}.
}
\tag{G395.5}
\]

Moreover

\[
\boxed{
\sum_{de=u\atop(d,e)=1}\lambda_Y(d,e)=1.
}
\tag{G395.6}
\]

### Proof

If `p` is the last prime of the first-crossing prefix, then necessarily `d/p<=Y<d`. Conversely, whenever `p|d` has this property, any ordering of the other `s-1` primes of `d` stays below `Y` before the last step, because every earlier partial product is at most `d/p`.

Thus exactly

\[
c_Y(d)(s-1)!(k-s)!
\]

of the `k!` prime permutations select `d`. Dividing gives (G395.4). Every permutation has one unique first crossing, giving (G395.6). QED.

The word “random” is only a derivation device: (G395.4) is an exact deterministic rational weight.

---

## 3. Exact separated kappa factorization

On squarefree support `(d,e)=1`,

\[
\kappa(u)=\kappa(d)\kappa(e),
\qquad \kappa=\mu*\mu.
\]

Therefore Lemma G395.A gives the exact identity

\[
\boxed{
\kappa(u)
=
\sum_{s\ge1}
\sum_{de=u\atop(d,e)=1}
A_{Y,s}(d)B_s(e),
}
\tag{G395.7}
\]

where

\[
A_{Y,s}(d)
=
\kappa(d)1_{\omega(d)=s}\frac{c_Y(d)}s,
\tag{G395.8}
\]

and

\[
B_s(e)
=
\kappa(e)\binom{s+\omega(e)}s^{-1}.
\tag{G395.9}
\]

The ultra-smooth restrictions `P^+(d),P^+(e)<=N^a` are one-variable restrictions. Also

\[
|A_{Y,s}(d)|\le\tau(d)=N^{o(1)},
\qquad
|B_s(e)|\le\tau(e)=N^{o(1)}.
\tag{G395.10}
\]

Only `O(log N)` values of `s` occur.

This is the crucial difference from the G356/G370 canonical balanced selector: there is **no remaining two-variable selector coefficient** after fixing `s`.

---

## 4. Force every first-crossing block into the certified FS window

Set

\[
\Delta:=5-9\beta>0,
\qquad
\eta:=\frac\Delta4,
\qquad
T:=a+\eta,
\qquad
Y=N^T.
\tag{G395.11}
\]

Because every prime factor is at most `N^a`, the first-crossing divisor satisfies

\[
\boxed{
N^T<d\le N^{T+a}.
}
\tag{G395.12}
\]

Write

\[
d\asymp N^\lambda,\qquad e\asymp N^{\beta-\lambda}.
\]

Then

\[
\boxed{
a+\eta<\lambda\le2a+\eta.}
\tag{G395.13}
\]

Now apply the **published third branch** of Fouvry--Shparlinski Lemma 2.4 / Corollary 2.6 with the composite `d` as the outer integer variable and `e` as the arbitrary signed inner coefficient variable.

Primary source: Fouvry--Shparlinski, *On a ternary quadratic form over primes* (2011), Lemma 2.4 printed p.295 and Corollary 2.6 printed pp.295--296. The source permits an arbitrary outer integer variable; it does **not** require that variable to be prime.

At `Q=N^(1/2)`, the two physical exponents are

\[
E_1=\frac58+\frac34\beta-\frac14\lambda,
\qquad
E_2=\frac12+\frac34\beta+\frac14\lambda.
\tag{G395.14}
\]

Thus the direct-FS window is exactly

\[
\boxed{
a<\lambda<2-3\beta.}
\tag{G395.15}
\]

The entire first-crossing interval lies strictly inside it. Indeed

\[
T-a=\frac\Delta4,
\]

and

\[
(2-3\beta)-(T+a)=\frac{3\Delta}{4}.
\tag{G395.16}
\]

Therefore the raw theorem exponent has uniform margin at least

\[
\boxed{
\delta_{\rm raw}(\beta)
\ge\frac{5-9\beta}{16}.
}
\tag{G395.17}
\]

The complementary exponent

\[
\rho=\beta-\lambda
\]

also stays strictly in `(0,1/2)`, so both FS lengths are `<Q` with fixed margin.

Because `T>a`, the selected outer divisor contains at least two prime factors: this is genuinely a **multi-factor reciprocal block**, not a disguised good-prime peel.

---

## 5. Exact checkpoint values

At `beta=10/19`,

\[
a=3/38,\quad
\Delta=5/19,\quad
\eta=5/76,\quad
T=11/76,
\]

and

\[
\boxed{
11/76<\lambda\le17/76,
\qquad
23/76\le\rho<29/76,
}
\]

with raw margin at least

\[
\boxed{5/304.}
\]

At `beta=9/17`,

\[
a=3/34,\qquad
T=5/34,\qquad
\lambda\le4/17,
\]

and the raw margin is at least `1/68`.

In the limit `beta -> 15/28`,

\[
a\to3/28,\quad
T\to17/112,\quad
\lambda\le29/112,
\]

while the FS upper boundary tends to `11/28`; the raw margin tends to the still-positive value

\[
\boxed{5/448.}
\]

So the mechanism does not collapse as beta approaches `15/28` from below.

---

## 6. The coprimality coupling is summable

The exact factorization has `(d,e)=1`. To avoid putting an outer-dependent restriction into the inner FS coefficient, use

\[
1_{(d,e)=1}=
\sum_{c\mid d,e}\mu(c).
\tag{G395.18}
\]

For fixed `c`, write `d=c\ell`, `e=cm`. The reciprocal phase absorbs the fixed invertible factor `\bar c^2` into the primitive numerator.

In Corollary 2.6, replacing both lengths by `1/c` gains

\[
c^{-5/4}
\]

in the first term and `c^{-7/4}` in the second. Hence the complete c-family converges absolutely.

Therefore gcd restoration costs no positive power and does not recreate a coupled selector.

---

## 7. Exact Route125 weight remains legal

The direct-FS Route153 attachment was hostile-certified in G381 using a bounded-variation/Abel formulation of primary Lemma 2.4.

The same argument applies here. For fixed `(q,d,j)`, the exact post-Poisson Route125 amplitude is a bounded-variation function of the inner variable `e`. Abel summation reduces it to a maximizing inner partial sum

\[
\left|
\sum_{e\le M_d}
B_s(e)e_q(Nj\overline{de})
\right|,
\]

and the maximizing endpoint `M_d` is precisely the moving cutoff allowed by the primary source.

Crucially,

\[
\boxed{B_s(e)}
\]

is one fixed arithmetic sequence independent of the outer `d`, modulus `q`, and frequency `j`.

After this signed inner absolute value is formed, the outer coefficient `A_{Y,s}(d)` has only `N^{o(1)}` size and the selected outer support may be enlarged to the complete integer dyadic interval. Hence composite `d` is fully compatible with Lemma 2.4.

The Poisson prefactor and material nonzero-frequency count cancel at power scale, as in Route153/G381. Smooth high-frequency tails are arbitrary-power small. The primitive numerator maximum preserves the fixed adversarial Goldbach target `N`; no target average is introduced.

Accordingly, for every fixed-margin beta cell in G395 there is a fixed `delta_beta>0` such that the primitive squarefree nonzero ultra-smooth packet satisfies the candidate estimate

\[
\boxed{
\mathcal C_{\rm ultra}^{\rm prim,sqfree,nonzero}(N;\beta)
\ll N^{1-\delta_\beta},
}
\tag{G395.19}
\]

with raw analytic margin available below `(5-9beta)/16` before subpower/BV/frequency slack.

**Protocol status:** `candidate_breakthrough`, pending independent hostile source/interface duplication.

---

## 8. Boundary robustness

There is explicit room for a small fixed good-prime-selector collar. If instead of (G395.1) one has

\[
P^+(u)\le N^{a+\xi},
\qquad
0\le\xi\le\Delta/4,
\]

keep the same threshold `T=a+Delta/4`. Then the first-crossing upper exponent is at most

\[
T+a+\xi,
\]

and its distance from the FS upper boundary remains at least

\[
\Delta/2.
\]

Thus the lower raw margin `(5-9beta)/16` survives. This is an explicit fixed-margin robustness statement, not an unchecked `o(1)` claim.

---

## 9. Maynard is not the mechanism

### Physical Route125 modulus

Ultra-smoothness is a condition on `u`; the physical Route125 modulus

\[
q\asymp N^{1/2}
\]

is independent. Prime moduli `q` coprime to `uN` remain legal. Therefore the small-prime structure of `u` does **not** force a Maynard-admissible factorization of the physical modulus.

### Trying `u` as the Maynard modulus

Primary Maynard Props.5.1--5.4 were independently checked.

If the total modulus exponent is beta, then `delta=beta-1/2>0`, while the physical `q` sequence has exponent `1/2`.

- **Prop.5.1:** its sequence upper bound is `1/2-3delta<1/2`; impossible.
- **Prop.5.2:** same obstruction.
- **Prop.5.3:** writing one modulus factor exponent as `rho`, the determinant inequality needs
  \[
  \rho>(12\beta-4)/5,
  \]
  while the sequence lower condition needs
  \[
  \rho<3/2-2\beta.
  \]
  These coexist only for `beta<23/44`, but
  \[
  10/19>23/44.
  \]
  Hence no G395 cell is legal.
- **Prop.5.4:** its one arbitrary factor would have to accommodate the `mu(q)` length `N^(1/2)`, but even the most favorable source ceiling has exponent at most
  \[
  2-3\beta<1/2.
  \]

Thus none of Maynard's four main factorable-modulus propositions is forced by this anatomy.

---

## 10. What changed relative to the old balanced all-small obstruction

G356/G370 used a deterministic balanced pair and inherited a genuinely coupled selector `Xi(d,e)`. G387 showed that the published FS exponents themselves were strong enough if that selector could be represented with low row-cutoff complexity, but that representation was missing.

G395 does **not** tensorize the old canonical selector. Instead it replaces it by an exact symmetrized first-crossing identity. The expectation over all prime permutations gives the closed formula (G395.4), and that formula factors exactly after fixing `s=omega(d)`.

The ultra-smooth hypothesis is precisely what makes the fixed threshold useful: no single prime can overshoot the theorem-good divisor window.

No factorization endpoint is reintroduced. Both `d` and `e` have positive fixed-power length throughout the selected range, so the G370 `d=1/e=1` no-free-lunch endpoint does not occur in this support.

---

## 11. Integration consequence

For

\[
10/19<\beta<15/28,
\]

Route153/G382 controls every tagged prime scale `tau>a`, and G385's exact theorem-good-prime selector deletes every whole squarefree `u`-fiber containing at least one such good prime.

The remaining primitive squarefree anatomy is exactly the ultra-smooth branch

\[
P^+(u)\le N^a
\]

apart from reserved theorem-boundary collars.

G395 targets this entire branch at once. Therefore, **if an independent hostile audit promotes (G395.19)**, then Route153 + G385 + G395 leave no primitive squarefree nonzero `u`-fiber survivor in the fixed-margin strip

\[
\boxed{10/19<\beta<15/28.}
\]

This is not a whole H5-strip theorem. G395 does not silently absorb:

- nonprimitive numerator/gcd layers;
- squarepart layers;
- nonreduced physical-modulus anatomy;
- selected sectorwise principal terms;
- theorem equality lines.

The globally closed Route135 zero mode is not reused as a sectorwise principal estimate here.

---

## 12. Reproducibility

`outputs/G395/checker.py` uses exact rational arithmetic and finite squarefree enumeration. It verifies:

- every exponent inequality above on dense rational grids;
- all breakpoint/reference values;
- prime-count thresholds;
- the boundary robustness budget;
- the Maynard no-go inequalities;
- the exact first-crossing partition for 3023 squarefree examples with a finite threshold;
- exact factorization of the selector weight;
- exact reconstruction of `kappa(u)`.

Its final output is

```text
finite squarefree first-crossing identities checked: 3023
ALL ASSERTIONS PASSED
```

Primary FS page extracts/renders used for the independent source audit are retained under `outputs/G395/sources/`.

---

## Final classification

| Statement | G395 verdict |
|---|---|
| ultra-smooth support forces many primes | **proved lemma** |
| exact random first-crossing probability formula | **proved lemma** |
| first-crossing weights separate after fixing `omega(d)` | **proved lemma** |
| exact separated `kappa(u)` identity | **proved lemma** |
| every selected divisor lies in FS third-branch window | **proved exponent lemma** |
| raw uniform FS margin at least `(5-9beta)/16` | **proved exponent lemma** |
| `(d,e)=1` costs a polynomial family | **NO; convergent Möbius expansion** |
| composite selected divisor is legal in FS Lemma 2.4 | **YES; primary interface allows arbitrary outer integers** |
| exact Route125 weight can be transferred by BV/Abel | **derived from hostile-certified G381 source interface** |
| primitive squarefree nonzero ultra-smooth packet is power-saving | **candidate breakthrough pending hostile duplication** |
| ultra-smoothness forces Maynard factorability of physical modulus | **NO** |
| using `u` as modulus makes Maynard Props.5.1--5.4 applicable | **NO** |
| Route153 + G385 + G395 closes primitive squarefree nonzero anatomy on `10/19<beta<15/28` | **conditional on G395 hostile promotion** |
| whole H5 strip | **NOT proved** |
| Goldbach conjecture | **OPEN** |

**Goldbach remains OPEN.**
