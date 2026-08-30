# G395 TRACE — ultra-smooth H5 core after good-prime selector compression

Date: 2026-08-30
Durable child: `goldbach-g395-260830`
Logical session: `s_e2d7a92a95ef7e81a04e20e8`
Active run: `r_25e5c2bd36372a50fa4965a6`
Write boundary: **only `outputs/G395/`**.

No Lean/lake command is used. No push is performed. Goldbach remains OPEN.

## T00 — protocol / bind / exact task

Started a NEW Local Shell MCP durable logical session in Goal mode and bound

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g395-260830 --session-id s_e2d7a92a95ef7e81a04e20e8
```

successfully.

The G395 object is deliberately narrower than the old generic all-small problem. Work at

\[
Q=A=N^{1/2},\qquad M=N^\beta,
\qquad \frac{10}{19}<\beta<\frac{15}{28},
\]

on the primitive squarefree `u~M` survivor left after Route153 plus the theorem-good-prime selector, under

\[
\boxed{P^+(u)\le N^a,\qquad a:=3\beta-\frac32,}
\tag{T00.1}
\]

with fixed positive margins. The task asks whether this forced ultra-smoothness produces a Maynard-admissible physical-modulus factorization or another theorem-good multifactor reciprocal block.

The research protocol requires a positive route to remain a candidate until adversarially duplicated; therefore the final analytic promotion status below is `candidate_breakthrough`, even though the new combinatorial identity and exponent ledger are proved internally from the cited source interfaces.

## T01 — certified inputs read independently

Project inputs:

- `PARENT_ROUTE_153_certified_direct_FS_Lemma24_signed_residual.md`;
- `outputs/G385/RESULT.md` (exact theorem-good-prime selector);
- `outputs/G380/RESULT.md`, `G381/RESULT.md`, `G382/RESULT.md` (direct FS source/weight/component integration);
- `outputs/G356/RESULT.md`, `G368/RESULT.md`, `G369/RESULT.md`, `G370/RESULT.md`, `G387/RESULT.md` (balanced-factor and selector barriers / conditional FS transfer);
- later arithmetic attachments G383/G384/G389 for scope comparison only.

G395 has no blind-sibling prohibition.

Primary sources independently checked:

1. Fouvry--Shparlinski, *On a ternary quadratic form over primes* (Acta Arith. 150.3, 2011), cached PDF
   `outputs/G355/sources/fouvry_shparlinski_2011.pdf`, SHA-256
   `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.
   Relevant pages were independently extracted/rendered under `outputs/G395/sources/`.
2. Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, primary TeX
   `outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256
   `E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.

## T02 — exact primary FS interface

Printed p.295, FS Lemma 2.4 considers

\[
\mathfrak S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\substack{\ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{m\le M_\ell\\(m,q)=1}}
\beta_m e_q(a\overline{\ell m})
\right|,
\tag{T02.1}
\]

where:

- `(a,q)=1`;
- `L,M<=q`;
- `1<=M_ell<=M` may vary with the outer variable;
- `(beta_m)` is one arbitrary finite complex sequence; only its sup norm enters the estimate.

The three branches include

\[
q^{1/4}M^{3/4}J_L(q)^{1/4}.
\]

Using Lemma 2.3 and Hölder, printed Corollary 2.6 gives

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}\mathfrak S
\ll
\|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right),
}
\tag{T02.2}
\]

for `L,M<=Q`. The source explicitly notes that the full Lemma 2.4 gives further estimates.

G381 already hostile-audited the exact Route125 smooth-weight issue: bounded variation in the inner variable plus Abel summation turns the exact post-Poisson amplitude into the source's permitted moving cutoff `M_ell`, while keeping one fixed arithmetic inner coefficient sequence. G395 reuses exactly this source feature, but with a **composite first-crossing outer divisor** rather than a peeled prime.

## T03 — why the ultra-smooth core has many prime factors

Since `u~N^beta` is squarefree and every prime factor is `<=N^a`,

\[
\omega(u)\ge \left\lceil \frac\beta a+o(1)\right\rceil.
\tag{T03.1}
\]

Exact checkpoints:

\[
\beta=\frac{10}{19}:
\quad a=\frac3{38},\qquad \frac\beta a=\frac{20}{3},
\]

so at least seven primes are forced at the wall.

The equality `beta/a=6` occurs at

\[
\beta=\frac9{17}.
\]

For every fixed interior cell `beta<15/28`,

\[
\frac\beta a>5,
\]

so in fact **at least six** prime factors are forced; five factors become possible only in the endpoint limit

\[
\beta\to\frac{15}{28},\qquad a\to\frac3{28},\qquad \frac\beta a\to5.
\]

This sharpens the task's qualitative “near 15/28 at least five” statement.

## T04 — new exact random-permutation first-crossing selector

This is the main new lemma.

Fix any threshold `Y>1`. Let squarefree

\[
u=\prod_{i=1}^k p_i.
\]

Choose a uniformly random permutation of its `k` prime factors. Multiply successive primes until the running product first exceeds `Y`. Let that first-crossing prefix product be `d` and let `e=u/d`.

For a squarefree divisor `d|u`, put

\[
s:=\omega(d),
\]

and define

\[
\boxed{
c_Y(d):=\#\{p\mid d: d/p\le Y<d\}.
}
\tag{T04.1}
\]

### Lemma G395.A — exact first-crossing probability

For `e=u/d`, the probability that the random first-crossing prefix is **exactly the set of primes of d** is

\[
\boxed{
\lambda_Y(d,e)
=
\frac{c_Y(d)}{s\binom{s+\omega(e)}s}.
}
\tag{T04.2}
\]

In particular

\[
\boxed{
\lambda_Y(d,e)
=
\underbrace{\frac{c_Y(d)}s}_{d\text{-only}}
\underbrace{\binom{s+\omega(e)}s^{-1}}_{e\text{-only for fixed }s}.
}
\tag{T04.3}
\]

and

\[
\boxed{
\sum_{de=u\atop(d,e)=1}\lambda_Y(d,e)=1.
}
\tag{T04.4}
\]

### Proof

If `d` is the selected first-crossing prefix and its last prime is `p`, then necessarily

\[
d/p\le Y<d.
\]

Conversely, if a prime `p|d` satisfies this condition, then every earlier partial product in **any** ordering of the other `s-1` primes of `d` is at most `d/p<=Y`, and appending `p` crosses `Y`. Thus there are

\[
c_Y(d)(s-1)!(k-s)!
\]

prime permutations selecting `d`: choose the crossing prime in `c_Y(d)` ways, order the other `d` primes in `(s-1)!` ways, and order the complementary primes in `(k-s)!` ways. Dividing by `k!` gives (T04.2). Every prime permutation has one and only one first crossing, proving (T04.4). QED.

This is not a probabilistic approximation: the probabilities are deterministic exact rational weights and form an exact partition of unity.

## T05 — exact separated kappa identity

On squarefree support `(d,e)=1`,

\[
\kappa(u)=\kappa(d)\kappa(e),
\qquad \kappa=\mu*\mu.
\]

Combining with G395.A gives

\[
\boxed{
\kappa(u)
=
\sum_{s\ge1}
\sum_{de=u\atop(d,e)=1}
A_{Y,s}(d)B_s(e),
}
\tag{T05.1}
\]

where

\[
\boxed{
A_{Y,s}(d)
:=
\kappa(d)\,1_{\omega(d)=s}\frac{c_Y(d)}s,
}
\tag{T05.2}
\]

and

\[
\boxed{
B_s(e)
:=
\kappa(e)\binom{s+\omega(e)}s^{-1}.
}
\tag{T05.3}
\]

The ultra-smooth restrictions `P^+(d),P^+(e)<=N^a` are one-variable restrictions and may simply be inserted into (T05.2)--(T05.3).

Coefficient sizes are harmless:

\[
0\le c_Y(d)/s\le1,
\]

and

\[
|A_{Y,s}(d)|\le |\kappa(d)|\le\tau(d)=N^{o(1)},
\qquad
|B_s(e)|\le|\kappa(e)|\le\tau(e)=N^{o(1)}.
\tag{T05.4}
\]

The number of possible `s` is at most `O(log N)`. Thus the exact selector has been converted into only logarithmically many **fully separated one-variable coefficient pairs**.

This is the structural gain that the older deterministic balanced selector did not supply.

## T06 — choose a theorem-good first-crossing threshold

Return to G395's support and put

\[
a=3\beta-\frac32,
\qquad
\Delta:=5-9\beta>0.
\]

Choose

\[
\boxed{
\eta:=\frac\Delta4,
\qquad
T:=a+\eta,
\qquad
Y:=N^T.
}
\tag{T06.1}
\]

Because every prime divisor of `u` is at most `N^a`, a first-crossing prefix `d` satisfies exactly

\[
\boxed{
N^T<d\le N^{T+a}.
}
\tag{T06.2}
\]

Thus if

\[
d\asymp N^\lambda,
\]

then

\[
\boxed{
a+\eta<\lambda\le2a+\eta.}
\tag{T06.3}
\]

Now the direct-FS third-branch power-saving window for a general outer integer of length `D=N^lambda` and residual `E=N^(beta-lambda)` is exactly

\[
\boxed{
a<\lambda<2-3\beta.}
\tag{T06.4}
\]

Indeed Corollary 2.6 gives physical exponents

\[
E_1=\frac58+\frac34\beta-\frac14\lambda,
\qquad
E_2=\frac12+\frac34\beta+\frac14\lambda,
\tag{T06.5}
\]

and `E1,E2<1` is precisely (T06.4).

The first-crossing interval lies strictly inside (T06.4):

\[
T-a=\eta=\frac\Delta4,
\]

while

\[
(2-3\beta)-(T+a)=\frac{3\Delta}{4}.
\tag{T06.6}
\]

Hence the raw exponent saving, before `N^{o(1)}` and Fourier-cutoff slack, is uniformly at least

\[
\boxed{
\delta_{\rm raw}(\beta)
\ge \frac{\Delta}{16}
=\frac{5-9\beta}{16}>0.
}
\tag{T06.7}
\]

The residual `e=u/d` has exponent

\[
\beta-(2a+\eta)\le \rho<\beta-T,
\tag{T06.8}
\]

and exact checking shows both endpoints lie strictly in `(0,1/2)` throughout G395. Thus both FS lengths obey `D,E<Q=N^(1/2)` with fixed margin.

Moreover `T>a`, so `d` cannot be a single prime: the chosen theorem-good block is genuinely composite/multifactor. The residual also remains nontrivial with a fixed power length.

## T07 — explicit checkpoint geometry

At the first BC wall

\[
\beta=10/19,
\]

\[
a=3/38,
\quad
\Delta=5/19,
\quad
\eta=5/76,
\quad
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

with raw FS margin at least

\[
5/304.
\]

At `beta=9/17`,

\[
a=3/34,\quad T=5/34,\quad \lambda\le4/17,
\]

and the margin is at least `1/68`.

In the endpoint limit `beta->15/28`,

\[
a\to3/28,
\quad
T\to17/112,
\quad
\lambda\le29/112,
\]

while

\[
2-3\beta\to11/28,
\]

and the raw margin stays positive, tending to

\[
5/448.
\]

So this is not a vanishing-width trick at `15/28`: the multifactor block retains a fixed theorem margin all the way to that limiting beta boundary (though the beta equality itself remains governed by the parent transition-collar convention).

## T08 — exact `(d,e)=1` restoration

The separated identity is supported on disjoint prime sets, hence `(d,e)=1`. FS Lemma 2.4 does not itself impose `(ell,m)=1`, and the inner coefficient must not depend on the outer variable.

Use the exact Möbius identity

\[
1_{(d,e)=1}=\sum_{c\mid d,e}\mu(c).
\tag{T08.1}
\]

For fixed `c`, write

\[
d=c\ell,\qquad e=cm.
\]

The reciprocal phase becomes

\[
e_q(K\overline{c^2\ell m}),
\]

and on `(c,q)=1` the fixed factor `\bar c^2` is absorbed into the primitive numerator. The one-variable coefficient restrictions are updated by fixing the factor `c`.

Under Corollary 2.6 the first term scales as

\[
L^{1/2}M^{3/4},
\]

so replacing both lengths by `1/c` gains `c^{-5/4}`. The second term gains `c^{-7/4}`. Hence

\[
\sum_c c^{-5/4}<\infty,
\]

and the full gcd family is absolutely summable. No polynomial family loss is introduced.

Thus the coprimality coupling does **not** recreate the old selector obstruction.

## T09 — exact Route125 weight / outer composite divisor interface

For a fixed dyadic `(D,E)` first-crossing cell, fixed modulus `q`, material frequency `j`, and outer divisor `d`, the exact Route125 Poisson amplitude is a smooth/BV function of the inner variable `e`; the Fourier kernel is independent of `e` after the reciprocal phase is exposed.

Apply G381's source-derived bounded-variation/Abel lemma in the inner variable. The weighted inner sum is bounded by a polylogarithmic BV norm times a maximizing partial sum

\[
\left|
\sum_{e\le M_d}
B_s(e)e_q(K\overline{de})
\right|,
\]

where the maximizing endpoint `M_d` is exactly the outer-dependent cutoff allowed in primary FS Lemma 2.4.

The arithmetic inner sequence

\[
\boxed{B_s(e)}
\]

is independent of the outer `d`, of `q`, and of `j`. This is the decisive legality condition.

Now take the outer absolute sum. Since

\[
|A_{Y,s}(d)|\le N^{o(1)},
\]

one may enlarge the selected first-crossing outer support inside its dyadic interval to the complete integer outer interval at only `N^{o(1)}` cost, exactly as Route153 enlarged the peeled-prime outer set only after the signed inner absolute value was formed.

Therefore the fact that `d` is composite is not a problem: **FS Lemma 2.4 never requires its outer variable to be prime.** Prime-ness belonged only to the earlier Route153 decomposition that manufactured a useful outer variable.

The threshold predicate `c_Y(d)` and `omega(d)=s` live solely in the outer coefficient and can be discarded after the inner absolute value. Ultra-smoothness of `e` is an inner one-variable support restriction.

## T10 — fixed N, frequencies, and theorem family counts

The primitive phase has

\[
e_q(Nj\overline{de}),
\qquad (Nj,q)=1.
\]

Primary FS is uniform/maximal over the primitive numerator. Hence the adversarial Goldbach target `N` remains fixed; no average over N is introduced.

The squarefree/q-sign restrictions can be enlarged only after q-level absolute values, as in G381.

The nonzero Poisson prefactor and material frequency count satisfy at power scale

\[
\frac{N}{AM}\cdot\frac{AM}{N}\asymp1.
\]

Choose the material-frequency extension exponent smaller than the fixed raw margin (T06.7); the remaining smooth Fourier tail is arbitrary-power small by repeated integration by parts. Dyadic D/E cells, the `s`-family, BV/Mellin pieces and gcd-c values cost at most `N^{o(1)}` or an absolutely convergent sum.

Therefore, for every fixed beta cell in the stated interval, the new exact decomposition plus primary FS gives some fixed

\[
\delta_\beta>0
\]

such that the primitive squarefree **nonzero ultra-smooth packet** satisfies schematically

\[
\boxed{
\mathcal C_{\rm ultra}^{\rm prim,sqfree,nonzero}(N;\beta)
\ll N^{1-\delta_\beta}.
}
\tag{T10.1}
\]

Before subpower/BV/frequency slack one may take any margin below `(5-9beta)/16`.

Because this is a new positive component/anatomy bridge, G395 records (T10.1) as a **candidate_breakthrough pending independent hostile duplication**, not yet as a parent-certified theorem.

## T11 — robustness to a small selector boundary collar

Suppose the good-prime selector leaves the slightly enlarged cap

\[
P^+(u)\le N^{a+\xi}
\]

rather than the literal `N^a`, with

\[
0\le\xi\le\Delta/4.
\]

Keep the same crossing threshold `T=a+Delta/4`. Then

\[
\lambda\le T+a+\xi,
\]

and even at `xi=Delta/4`,

\[
(2-3\beta)-(T+a+\xi)=\Delta/2.
\]

Thus the first-crossing FS block remains strictly theorem-good and the lower raw margin `Delta/16` survives. This gives useful room for a fixed prime-boundary collar, provided the parent selector compression is stated with a compatible fixed exponent slack.

G395 does not silently promote arbitrary `o(1)` boundary conventions; it records this explicit robustness budget.

## T12 — does ultra-smoothness force Maynard-admissible physical-modulus factorability?

No.

The Route125 physical modulus is the independent variable

\[
q\sim Q=N^{1/2}.
\]

The hypothesis `P^+(u)<=N^a` concerns the product variable `u`, not `q`. It imposes **no divisor condition on q**. In particular prime `q~N^(1/2)` coprime to `uN` remains legal. Hence no deterministic argument from the ultra-smooth anatomy of `u` can force the physical modulus into Maynard's factorable modulus class.

So the positive mechanism is not Route138-style Maynard factorability.

## T13 — hostile Maynard alternative: use `u` itself as the modulus

One might apply reciprocity/rearrangement and reduce the fixed equation modulo `u`, obtaining schematically

\[
qb\equiv N\pmod u.
\]

Then the total Maynard modulus exponent is `beta`, so

\[
\delta=\beta-1/2>0,
\]

while the physical sequence contains the `q` variable of exponent `1/2`.

Primary Maynard Props.5.1--5.4 were checked directly.

### Proposition 5.1
It requires its SW sequence length exponent to be at most

\[
1/2-3\delta<1/2.
\]

The physical `q` length is exactly `1/2`, so Prop.5.1 fails immediately throughout strict H5.

### Proposition 5.2
Its upper sequence bound is likewise

\[
<1/2-3\delta,
\]

(up to an additional factor), so the same obstruction applies.

### Proposition 5.3
Put the two modulus factors at exponents `rho` and `beta-rho`. The determinant condition requires

\[
12\beta-5\rho<4,
\]

hence

\[
\rho>\frac{12\beta-4}{5}.
\]

The lower sequence condition for the physical `N_0=N^{1/2}` requires

\[
2(\beta-1/2)+\rho<1/2,
\]

i.e.

\[
\rho<\frac32-2\beta.
\]

These inequalities coexist only if

\[
\beta<\frac{23}{44}.
\]

But

\[
\frac{10}{19}>\frac{23}{44},
\]

so Prop.5.3 has no legal factorization anywhere in the G395 strip.

### Proposition 5.4
Take the arithmetic `mu(q)` variable as its one arbitrary factor, of exponent `1/2`. Even taking the distinguished modulus factor `R` as large as the full modulus `N^beta`, the source ceiling

\[
R/x^{4\delta}
\]

has exponent at most

\[
\beta-4(\beta-1/2)=2-3\beta<1/2.
\]

Thus the arbitrary q-factor is already too long. Prop.5.4 also has a three-smooth-factor architecture not naturally present here.

Therefore **none of Maynard Props.5.1--5.4 is forced into applicability by the ultra-smooth `u` anatomy**. This independently validates that the successful route is the multifactor FS block above.

## T14 — relation to G356/G370/G387 selector obstruction

The old balanced factorization chose one deterministic pair `(d,e)` based on the complete prime anatomy of `u`. Its selector `Xi(d,e)` was a genuinely coupled two-variable predicate. G387 showed that existing FS exponents would be strong enough if that selector admitted low FS row-cutoff complexity, but did not find such a decomposition.

G395 avoids that obstruction rather than solving the canonical selector directly:

- it averages over **all random-permutation first crossings**;
- the exact deterministic expectation weight has the closed form (T04.2);
- for fixed `s`, that weight factors exactly as a d-only factor times an e-only factor;
- the threshold is fixed at `Y=N^T`, not at the moving `u^(1/3)` / `u^(2/3)` canonical boundary.

Thus the stronger ultra-smooth hypothesis converts the coupled balanced-selector problem into a separated FS coefficient problem.

No endpoint `d=1/e=1` is introduced: the crossing threshold satisfies `T>a>0`, so every selected d exceeds `N^T`; (T06.8) also gives e a positive fixed-power size. Hence the G370 full-factorization endpoint objection is not triggered.

## T15 — integration with Route153 + good-prime selector

Route153/G382 gives tagged fixed-power deletion on every prime scale

\[
\tau>a=3\beta-3/2
\]

in `10/19<beta<15/28` after Baker/Route143 integration. G385's exact theorem-good-prime selector promotes this to whole-u deletion whenever `u` contains at least one theorem-good prime divisor.

The selector-compressed primitive squarefree survivor is therefore exactly the ultra-smooth branch in G395:

\[
P^+(u)\le N^a
\]

up to the reserved theorem-boundary collar.

G395's first-crossing identity and FS estimate target **that entire no-good-prime branch at once**. Consequently, conditional on independent hostile certification of the new G395 bridge, the primitive squarefree nonzero `u` anatomy in the fixed-margin strip

\[
\boxed{10/19<\beta<15/28}
\]

has no remaining `u`-fiber survivor after Route153 + G385 + G395.

This is still **not a whole H5 strip theorem**:

- G395 is primitive squarefree only;
- nonprimitive/gcd and squarepart layers require their own certified attachments;
- sectorwise principal/zero terms are not estimated here; the global Route135 zero-mode theorem is not reused illicitly to delete a selected principal sector;
- theorem boundaries remain collars unless another theorem supplies its own margin;
- no statement about all other Route125 anatomies is inferred.

Goldbach remains OPEN.

## T16 — finite/exact checker

`outputs/G395/checker.py` uses exact `Fraction` arithmetic and a dependency-free squarefree finite checker. It verifies:

1. `a`, `Delta`, `eta`, `T`, and all reference rational values;
2. on dense rational grids in `10/19<beta<15/28`, the entire first-crossing lambda interval lies inside the FS third-branch window;
3. residual exponent lies in `(0,1/2)`;
4. the raw FS margin is exactly bounded below by `(5-9beta)/16`;
5. the explicit robustness budget for `P^+(u)<=N^(a+xi)` with `xi<=Delta/4`;
6. prime-factor-count thresholds (`7` at `10/19`, crossover `beta=9/17`, `5` only at the endpoint limit);
7. the Maynard Prop.5.1/5.2/5.3/5.4 no-go inequalities;
8. for 3023 squarefree finite examples `31<=u<5001` with threshold `Y=30`, the exact first-crossing weights sum to one;
9. the separated formula (T04.3);
10. exact reconstruction of `kappa(u)` from the weighted factorizations.

Live output ends with

```text
finite squarefree first-crossing identities checked: 3023
ALL ASSERTIONS PASSED
```

These finite checks are algebra/combinatorics guardrails, not evidence for Goldbach itself.

## T17 — classification

- Ultra-smooth prime-factor-count lemma: **proved_lemma**.
- Exact first-crossing probability / partition-of-unity Lemma G395.A: **proved_lemma**, finite independently checked across 3023 examples.
- Exact separated kappa identity (T05.1): **proved_lemma**.
- Primary FS Lemma 2.4 / Corollary 2.6 coefficient and cutoff interface: **literature, primary checked**.
- Whole first-crossing lambda interval lies in the FS third-branch window with raw margin `(5-9beta)/16`: **proved exponent lemma**.
- `(d,e)=1` restoration via convergent Möbius gcd expansion: **proved_lemma**.
- Exact Route125 BV/Abel transfer to composite outer d: **literature-dependent derived attachment using hostile-certified G381 interface**.
- Primitive squarefree nonzero ultra-smooth anatomy deletion (T10.1): **candidate_breakthrough / literature-dependent candidate theorem pending hostile duplication**.
- Ultra-smoothness forces Maynard factorability of physical q: **FALSE**.
- Using u as Maynard modulus makes Props.5.1--5.4 legal: **NO; exact source-inequality no-go**.
- Route153 + G385 + G395 closes the primitive squarefree nonzero u-anatomy in `10/19<beta<15/28`: **CONDITIONAL on hostile promotion of G395's new attachment**.
- Whole H5 strip / Goldbach: **OPEN**.

## T18 — provenance hashes

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
1D0F5198694DD3C117604CC57ABD31174E6EFCD486A690A5F556ECA452FAC5A7  tasks/G395.md
02DD9B8B361CC7A6B11B870A7DD49BED8679894AE67D02E0A7F67393CFB2A025  Route153
6B1EAC92B741BE068E9671E20CD185F000CF1358A10D09BBE1E972546F43BB4C  G385 RESULT
C763B78F0B62417A76E487C764120DEFCE6BE0F4D2174ADEB76D75FB55ED0AF9  G381 RESULT
30DC44218EFB3B2DF5FF92A95413E29FA446B4BB346CE0ED49B5F1960BB5CC48  G382 RESULT
20DF242AF9B7FDD8E8992EC35D8BE2011AC6D9E57690652778B8756808E7CA36  G387 RESULT
97AAC0B6920878541AF8A5A66B81E6E34EA15AD17ADA377ACC907505E6BD3FD4  G369 RESULT
DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF  FS 2011 primary PDF
E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1  Maynard primary TeX
```

## T19 — freeze / final validation

`RESULT.md` was frozen read-only after the final formula and checkpoint audit.

Final SHA-256:

`B51A3733CF3378DEB25146D4C83C887C5A719A577F6CAEECB18919FE4EBFB719`

Recorded in `outputs/G395/RESULT.sha256` and immediately rehashed unchanged.

Final pre-completion validation:

- exact rational/combinatorial checker: PASS;
- `git diff --check -- outputs/G395`: clean;
- owned tree is the only deliberate Goldbach-workspace write scope for this child;
- reparse-point count under owned tree: `0`;
- obvious secret-marker scan: no findings;
- no Lean/lake command; no push;
- RESULT is read-only after freeze.

## T20 — durable completion

`child-spawn-status goldbach-g395-260830` returned `[]`; no unresolved spawn required reconciliation.

`child-complete goldbach-g395-260830` succeeded with:

- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `completion_ref = sha256:B51A3733CF3378DEB25146D4C83C887C5A719A577F6CAEECB18919FE4EBFB719`.

The frozen RESULT was not modified after hashing.
