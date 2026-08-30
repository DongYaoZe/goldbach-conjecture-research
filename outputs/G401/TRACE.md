# G401 TRACE — blind maximal-range optimization of exact first-crossing divisor selectors

Date: 2026-08-30
Durable child: `goldbach-g401-260830`
Logical session: `s_72c845fdbf2a302a31204081`
Active run: `r_8db4a51e092bc84b8e197926`
Write boundary: **only `outputs/G401/`**.

No Lean/lake command was used. No push was performed. Goldbach remains OPEN.

## T00 — protocol, bind, and blind fence

Read first:

- `tasks/G401.md`, SHA-256 `e408451b50e95a8368cb62aac9b9ee6cc209be1bce8858e5bf59a43c2ba90e12`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Started a new Local Shell MCP durable logical session in Goal mode and successfully bound

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g401-260830 --session-id s_72c845fdbf2a302a31204081
```

The task imposed an explicit blind fence: before freezing G401's own `PROVISIONAL.md`, do **not** read

- `outputs/G395/RESULT.md`;
- `outputs/G395/TRACE.md`;
- any `outputs/G400/*`;
- any synthesis route derived from G395.

This fence was obeyed. The pre-freeze inputs actually read were only the allowed sources:

- Route153, SHA-256 `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`;
- Route162, SHA-256 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`;
- G381 RESULT, SHA-256 `c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9`;
- G386 RESULT, SHA-256 `470f9acf96b174a99876c6ea0cc0eee9e6e0b3d1e8d991adf773acbc5de15b3c`;
- G387 RESULT, SHA-256 `20df242af9b7fdd8e8992ec35d8be2011ac6d9e57690652778b8756808e7ca36`;
- primary Fouvry–Shparlinski 2011 PDF, SHA-256 `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`;
- extracted primary text, SHA-256 `4f95dcf7284f77c7a7b933b9520500f1d08e3d661b300b6f1ed8dd03eea6d578`.

Only after the blind provisional was frozen read-only were G395/G400 opened for comparison.

## T01 — starting T0 geometry

At the primitive squarefree Route162 H5 root,

\[
Q=A=N^{1/2},\qquad u\asymp M=N^\beta,
\]

and the T0 ultra-smooth survivor satisfies

\[
\mu^2(u)=1,
\qquad
P^+(u)\le N^{a+o(1)},
\qquad
\boxed{a=3\beta-\frac32}.
\]

For `beta<4/7`, Route153's two hostile-certified Fouvry–Shparlinski orientations overlap to form the continuous theorem-good factor-length interval

\[
\boxed{a<\tau<b},
\qquad
\boxed{b=\frac32-2\beta}.
\]

The problem is to partition each physical `u` exactly into factor pairs `u=de` that are legal theorem-facing FS variables, without leaving a joint selector coefficient `Xi(d,e)`.

## T02 — primary Fouvry–Shparlinski interface independently rechecked

Primary source:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Printed p.294, Lemma 2.3 gives

\[
\boxed{
\sum_{q\sim Q}J_K(q)
\ll (K^2Q+K^4)K^\varepsilon.
}
\]

Printed p.295, Lemma 2.4 studies

\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|,
\]

with:

- `(a,q)=1`;
- `L,M<=q`;
- arbitrary row cutoffs `1<=M_ell<=M`;
- one finite complex sequence `beta_m` depending only on the inner variable.

Its three branches include

\[
q^{1/4}L^{3/4}J_M(q)^{1/4}
\quad\text{and}\quad
q^{1/4}M^{3/4}J_L(q)^{1/4}.
\]

Printed pp.295–296, Corollary 2.6, from the third branch and Lemma 2.3:

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}S
\ll
\|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
}
\]

Applying the same Lemma-2.3/Hölder step to the second branch gives the certified companion

\[
\boxed{
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
}
\]

The primary outer variable `ell` is an arbitrary integer, not a prime. This is crucial: a composite first-crossing divisor is literally allowed after the inner signed absolute value is formed.

G381 was also re-read before the blind freeze. Its bounded-variation/Abel theorem-facing interface is exactly what is needed for the full Route125 transformed weight: for fixed `(q, outer, j)`, analytic dependence on the inner variable is converted into the source-permitted moving cutoff `M_ell`, while the arithmetic inner sequence remains fixed.

## T03 — blind exact symmetrized first-crossing selector

Fix a threshold

\[
Y=N^T,
\qquad 0<T<\beta.
\]

Let squarefree

\[
u=\prod_{i=1}^k p_i,
\qquad k=\omega(u).
\]

For each permutation of the prime factors, multiply successive primes until the running product first exceeds `Y`. Let the first-crossing prefix be `d` and put `e=u/d`.

For a divisor `d|u`, define the one-variable crossing count

\[
\boxed{
C_Y(d)=1_{d>Y}\#\{p\mid d:d/p\le Y\}.
}
\]

Write

\[
r=\omega(d),\qquad s=\omega(e),\qquad r+s=k.
\]

### Exact permutation count

A prime permutation selects exactly `d` iff its last selected prime is one of the `C_Y(d)` admissible primes, the remaining `r-1` primes of `d` occur before it in arbitrary order, and all `s` primes of `e` occur afterwards in arbitrary order. Hence the exact number of selecting permutations is

\[
\boxed{C_Y(d)(r-1)!s!}.
\]

Dividing by `k!` gives

\[
\boxed{
w_Y(d,e)=C_Y(d)\frac{(r-1)!s!}{(r+s)!}.}
\tag{T03.1}
\]

Every permutation has exactly one first crossing, so these weights form an exact partition of unity over the factor pairs selected by the rule.

### Beta-integral separation

Use

\[
\frac{(r-1)!s!}{(r+s)!}
=
\int_0^1 z^{r-1}(1-z)^s\,dz.
\]

Therefore for every squarefree `u>Y`,

\[
\boxed{
1
=
\int_0^1
\sum_{de=u}
C_Y(d)z^{\omega(d)-1}(1-z)^{\omega(e)}\,dz.
}
\tag{T03.2}
\]

Since squarefree `u=de` with disjoint prime sets has

\[
\kappa(u)=\kappa(d)\kappa(e),
\]

we get the exact coefficient identity

\[
\boxed{
\kappa(u)
=
\int_0^1
\sum_{de=u}
\kappa(d)C_Y(d)z^{\omega(d)-1}
\kappa(e)(1-z)^{\omega(e)}\,dz.
}
\tag{T03.3}
\]

For every fixed `z`, the `d` and `e` factors are one-variable coefficients. Thus the deterministic two-variable selector obstruction from G386/G387 disappears exactly, with no `N^rho` selector-complexity loss.

Uniform coefficient bounds are harmless:

\[
C_Y(d)\le\omega(d),
\qquad
|\kappa(n)|\le\tau(n),
\]

hence every fixed-z coefficient has sup norm `N^{o(1)}`. The z-integral has total measure one.

`outputs/G401/checker.py` literally enumerated prime-factor permutations on several squarefree examples and thresholds and verified (T03.1) and the exact partition of unity.

## T04 — blind optimization of a general first-crossing threshold

Under T0,

\[
P^+(u)\le N^{a+o(1)}.
\]

At first crossing the product before the final prime is at most `N^T`, and the final prime is at most `N^{a+o(1)}`. Hence

\[
\boxed{T<\log_N d\le T+a+o(1).}
\tag{T04.1}
\]

Since `de=u~N^beta`,

\[
\boxed{
\beta-T-a-o(1)
\le\log_Ne<\beta-T.
}
\tag{T04.2}
\]

To force **every** selected d and e into the continuous FS good union `(a,b)`, it is necessary and sufficient, up to fixed theorem collars, that

\[
T>a,
\qquad T+a<b,
\qquad \beta-T-a>a,
\qquad \beta-T<b.
\]

Use the exact identities

\[
\beta-b=a,
\qquad
b-a=3-5\beta,
\qquad
\beta-2a=3-5\beta.
\]

All four constraints reduce to

\[
\boxed{a<T<3-5\beta.}
\tag{T04.3}
\]

The interval is nonempty iff

\[
3\beta-\frac32<3-5\beta
\iff
\boxed{\beta<\frac9{16}}.
\tag{T04.4}
\]

Thus `9/16` is already the exact maximal endpoint for a uniform one-stage first-crossing divisor interval using only the current continuous Route153 FS union.

The midpoint maximizes the minimum geometric margin:

\[
\boxed{T_*=\frac34-\beta.}
\tag{T04.5}
\]

Then

\[
T_*+a=2\beta-\frac34,
\]

and the complement interval is identical:

\[
\beta-(T_*+a)=T_*,
\qquad
\beta-T_*=T_*+a.
\]

So both factors lie in the same symmetric envelope

\[
\boxed{
T_*<\log_N d,\log_Ne\le T_*+a+o(1).
}
\tag{T04.6}
\]

The equal outside-boundary slack is

\[
\boxed{
T_*-a
=b-(T_*+a)
=\frac94-4\beta
=4\left(\frac9{16}-\beta\right).
}
\tag{T04.7}
\]

## T05 — blind legal split between the two FS orientations

Split selected dyadic d-cells at

\[
\delta=\log_ND=\frac\beta2.
\]

### Lower half

For

\[
T_*\le\delta\le\beta/2,
\]
use the published-third-branch Route153 interval

\[
I_3=(a,2-3\beta).
\]

The exact raw exponent margin is

\[
\Delta_3
=rac14\min\left\{
\delta-a,
(2-3\beta)-\delta
\right\}.
\]

### Upper half

For

\[
\beta/2\le\delta\le T_*+a,
\]
use the companion second-branch interval

\[
I_2=(4\beta-2,b).
\]

Its margin is

\[
\Delta_2
=rac14\min\left\{
\delta-(4\beta-2),
b-\delta
\right\}.
\]

Across the symmetric selected envelope the outside-boundary distance is

\[
m=\frac94-4\beta,
\]

whereas the overlap-side distance at `beta/2` is

\[
n=2-\frac72\beta.
\]

For every `beta>1/2`, `m<n`. Hence every selected cell has a legal branch with

\[
\boxed{
\Delta_{\rm FS}\ge\frac m4
=\frac9{16}-\beta.
}
\tag{T05.1}
\]

Equivalently the full root estimate is

\[
\boxed{
\mathcal T_{T0}(N)
\ll N^{\beta+7/16+o(1)}.
}
\tag{T05.2}
\]

Thus every fixed-margin T0 cell is power-saving throughout

\[
\boxed{\frac{10}{19}<\beta<\frac9{16}.}
\]

The split cell around `beta/2` may be subdivided once; this costs only polylogarithmically.

## T06 — exact `(d,e)=1` restoration

The physical split of squarefree `u` uses disjoint prime sets. When rewritten as an independent pair sum, impose

\[
1_{(d,e)=1}
=
\sum_{c\mid d,e}\mu(c).
\]

For fixed c, write

\[
d=c\ell,
\qquad e=cm.
\]

The reciprocal phase becomes

\[
e_q(K\bar c^2\bar\ell\bar m),
\]

and on reciprocal support `(c,q)=1`, `\bar c^2` is absorbed into the primitive numerator.

Once c is fixed, the crossing count, squarefree/tiny support, omega-powers, and kappa factors remain one-variable coefficient conditions. Both theorem lengths shrink by c. In either Corollary-2.6 orientation the two terms gain respectively

\[
c^{-5/4}
\quad\text{and}\quad
c^{-7/4},
\]

up to divisor-subpower coefficients, so the complete c-family is absolutely summable. No positive-power gcd-family restoration occurs.

## T07 — exact Route125 weight and coefficient architecture

For a fixed `(D,E)` cell, modulus q, material frequency j, and outer factor d, the exact post-Poisson analytic amplitude is a bounded-variation function of the inner factor e with polylogarithmic norm on the central/macroscopic Route125 support.

By the hostile-certified G381 Abel interface, the weighted inner sum is bounded by a polylogarithmic BV norm times a maximizing partial sum

\[
\left|
\sum_{e\le M_d}
\beta_z(e)e_q(K_j\overline{de})
\right|,
\]

where `M_d` is precisely the outer-dependent terminal cutoff permitted in primary Lemma 2.4.

For fixed z, the arithmetic inner coefficient

\[
\beta_z(e)
=
\mu^2(e)1_{P^+(e)\le N^{a+o(1)}}
\kappa(e)(1-z)^{\omega(e)}1_{e\sim E}
\]

is independent of outer d, q, and j. The d-side coefficient is bounded by `N^{o(1)}` and is removed only after the inner signed absolute value. Hence no coupled selector is reintroduced by the exact Route125 analytic weight.

## T08 — physical lengths and frequency ledger

For `beta<9/16`,

\[
T_*+a<b<1/2.
\]

Therefore every selected factor obeys

\[
D,E<Q=N^{1/2}
\]

with fixed margin, satisfying the literal FS source condition `L,M<=q` on the primitive layer.

The material Poisson frequency scale is

\[
H\asymp N^{\beta-1/2+o(1)}.
\]

The Route125 Poisson prefactor is `H^{-1}` at power scale. Thus restoration of the complete material j-family costs no fixed power. The high-frequency tail is arbitrary-power small by repeated integration by parts, exactly as in G381.

The FS theorem is maximal/uniform in the primitive numerator, so the Goldbach target N remains fixed and adversarial. No averaging over N is introduced.

## T09 — blind sharp wall and no-divisor obstruction

At

\[
\beta=\frac9{16},
\]

\[
a=\frac3{16},
\qquad
b=\frac38,
\qquad
T_*=a,
\qquad
T_*+a=b.
\]

The selected interval touches both strict theorem boundaries and the power margin (T05.1) is zero. Equality is therefore not certified by existing fixed-margin FS statements.

More strongly, the wall is intrinsic to every divisor-selector architecture using only the current bilinear Route153 good-divisor union.

For every fixed

\[
\beta>\frac9{16},
\]

we have

\[
\frac\beta3<a,
\qquad
\frac{2\beta}{3}>b.
\]

For sufficiently large N choose three distinct primes

\[
p_1,p_2,p_3=N^{\beta/3+o(1)}
\]

in fixed relative prime intervals so that

\[
u=p_1p_2p_3\asymp N^\beta.
\]

All three primes lie below the T0 cap `N^a` by a fixed power, so this is a genuine primitive squarefree T0 fiber. Every proper nontrivial divisor has exponent either

\[
\beta/3+o(1)<a
\]

or

\[
2\beta/3+o(1)>b.
\]

Thus **there is no theorem-good divisor at all**. Hence no threshold, variable threshold, oracle divisor choice, or other divisor-selector can cover the entire T0 family beyond `9/16` using only the current Route153 bilinear FS interfaces.

At equality the one-prime divisors lie at a and the two-prime divisors at b, exactly the no-margin boundaries.

## T10 — blind multi-stage / frozen-factor no-go

Could one freeze one of the three approximately equal factors and apply a certified bilinear FS theorem to the remaining two? Restoring the frozen `N^{beta/3}` family yields the following representative physical exponents:

- Corollary-2.6 third-branch terms:
  \[
  E_{6,1}=\frac58+\frac34\beta,
  \qquad
  E_{6,2}=\frac12+\frac{11}{12}\beta;
  \]
- fixed-q Corollary 2.5(a), after q-family restoration:
  \[
  E_5=\frac12+\frac{23}{24}\beta;
  \]
- first Lemma-2.4 / two-Cayley-energy leading term:
  \[
  E_1=\frac9{16}+\frac56\beta.
  \]

At `beta=9/16` these equal

\[
\frac{67}{64},
\qquad
\frac{65}{64},
\qquad
\frac{133}{128},
\qquad
\frac{33}{32},
\]

all strictly larger than one. They worsen as beta increases.

Therefore freezing one polynomial factor family before one existing certified FS call cannot cross the wall. Obtaining successive independent FS savings after multiple Hölder/absolute-value stages would be a **new multilinear theorem**, not an already-certified interface.

## T11 — blind checker and provisional freeze

Before any G395/G400 material was read, `outputs/G401/checker.py` used exact rational arithmetic and literal prime-factor permutation enumeration to verify:

1. the exact permutation count `C_Y(d)(r-1)!s!`;
2. exact grouped selector mass one;
3. the Beta-integral factorial identity;
4. general threshold feasibility `a<T<3-5beta`;
5. feasibility iff `beta<9/16`;
6. the symmetric threshold identities;
7. the branch split and uniform margin `9/16-beta`;
8. the exact wall data at `beta=9/16`;
9. the three-equal-prime exponent obstruction beyond the wall;
10. the frozen-third existing-FS exponents are all >1 at and beyond the wall.

The blind proof was then written to `outputs/G401/PROVISIONAL.md` and frozen read-only **before** opening G395/G400.

Blind provisional SHA-256:

`2528cf14ea3e5e67f205d93f3efa2a0bd059c8fa1fd26a6821cdb6bd9a0e1bec`

The hash was recorded in `PROVISIONAL.sha256` and the file's read-only flag was verified true.

## T12 — post-freeze comparison with G395 and G400

Only after the freeze were the previously forbidden children read.

### G395

- RESULT SHA-256 `b51a3733cf3378deb25146d4c83c887c5a719a577f6caeecb18919fe4ebfb719`;
- TRACE SHA-256 `79cad2bb6a2b3ef6fc6b0fbeefcdedaefeac0e1a4d02b231cb6c8b28c4f86981`.

G395 independently derived the exact same first-crossing permutation probability in the equivalent form

\[
\lambda_Y(d,e)
=
\frac{C_Y(d)}{r\binom{r+\omega(e)}r}.
\]

Its separation is obtained by fixing `r=omega(d)`. G401's Beta-integral formula is exactly equivalent because

\[
\boxed{
C_Y(d)\frac{(r-1)!s!}{(r+s)!}
=
\frac{C_Y(d)}{r\binom{r+s}{r}}.
}
\]

G395 used a threshold optimized so that the published third FS branch alone covers the first post-BC strip; no contradiction with G401 was found.

### G400

- RESULT SHA-256 `b28be4998b92fb8d04302a1b46179d9ed70c33ddea3cee9210adc43c138e5758`;
- frozen blind PROVISIONAL SHA-256 `6356e1c856f4d499ffcc18663d91f0c158c65894049b20d971e1da324c506f0d`;
- TRACE SHA-256 `c39cac523ca92ee07db3786db1b93592a49d55c2018527cbc40d240ad020dd7f`.

G400 was itself a blind hostile duplicate. Before reading G395 it independently derived:

- the same exact permutation selector;
- the same symmetric threshold `T=3/4-beta`;
- the same branch split;
- the same root exponent `beta+7/16`;
- the same T0 frontier `beta<9/16`.

Thus the positive G401 mechanism and exponent frontier are multiply independently corroborated after the required blind fence.

G401 additionally records the sharp no-good-divisor obstruction beyond `9/16` and the explicit existing-FS frozen-third no-go.

## T13 — post-freeze Route156 numerator-descent completion

After comparison, G401 read the hostile-certified

`synthesis/PARENT_ROUTE_156_certified_direct_FS_nonprimitive_descent.md`,
SHA-256 `6063f27aadf8689e874076f247881931bfc2f5903516e69e480faec722eda0bb`.

For a material frequency phase

\[
e_q(K_j\overline{de}),
\]

Route156 makes the exact numerator-gcd descent

\[
h=(K_j,q),
\qquad
q=hq',
\qquad
K_j=hK_j',
\]

so

\[
(K_j',q')=1,
\qquad
\boxed{e_q(K_j\overline{de})=e_{q'}(K_j'\overline{de}).}
\]

For good descent layers with `D,E<=q'`, applying the same FS estimates at scale `Q/h` only gains negative h-powers, and exact h values divide `K_j`, so only `N^{o(1)}` layers occur.

The certified large-descent complement is

\[
T_{\rm bad}
\ll M\max(D,E)N^{o(1)}.
\]

For G401's symmetric envelope,

\[
\max(D,E)\le N^{T_*+a+o(1)}
=N^{2\beta-3/4+o(1)}.
\]

Thus

\[
\boxed{
T_{\rm bad}
\ll N^{3\beta-3/4+o(1)}.
}
\tag{T13.1}
\]

This is power-saving for `beta<7/12`; in particular throughout the entire G401 range `beta<9/16`. At the wall itself its exponent is `15/16`.

Hence arbitrary exact numerator-gcd descent does not shrink the G401 T0 beta frontier. The final result may be stated for the complete nonzero-frequency numerator family on the primitive-squarefree T0 root, subject to the same Route156 scope guardrail.

## T14 — final checker state

After the blind freeze the checker was extended only with post-freeze consistency tests:

- the Beta-integral selector is exactly equal to the G395/G400 fixed-omega formula;
- Route156's large-descent exponent `3beta-3/4` is saving through `beta<9/16`.

Final checker output:

```text
Exact permutation/Beta selector identity: PASS
General T feasibility iff beta<9/16: PASS
Symmetric T=3/4-beta gives interval (T,T+a] with uniform source margin 9/16-beta: PASS
beta=9/16 is exact no-margin wall; 3-equal-prime divisor obstruction beyond wall: PASS
Frozen-third multi-stage use of certified FS bounds is >N at beta>=9/16: PASS
Route156 large-descent complement exponent 3beta-3/4 is saving through beta<9/16: PASS
Beta-integral selector equals fixed-omega(d) separation exactly: PASS
ALL G401 CHECKS PASSED
```

## T15 — final classification before RESULT freeze

- exact prime-permutation first-crossing count: **proved lemma**;
- Beta-integral separabilization: **proved lemma**;
- equivalence with fixed-omega separation: **proved identity / post-freeze independent corroboration**;
- primary FS Lemmas 2.3–2.4 / Corollary 2.6: **literature, independently checked**;
- composite outer divisor legality: **primary-source interface fact**;
- G381 exact analytic weight transfer: **hostile-certified imported interface**;
- coprimality restoration: **proved lemma**;
- general threshold feasibility iff `beta<9/16`: **proved lemma**;
- symmetric threshold root bound `N^{beta+7/16+o(1)}`: **proved exponent theorem from certified interfaces**;
- arbitrary numerator descent via Route156: **certified attachment + G401 exponent check**;
- T0 deletion for fixed-margin `10/19<beta<9/16`: **positive independently corroborated component/anatomy theorem**;
- equality `beta=9/16`: **genuine no-margin wall, not certified**;
- no divisor-selector extension beyond wall using current bilinear FS interfaces: **proved by three-nearly-equal-prime T0 obstruction**;
- freeze-one-factor existing-FS multi-stage repair: **proved method-specific no-go**;
- genuinely new multilinear theorem beyond wall: **open**;
- whole H5 through `9/16`: **NO**; Route162 has other U1/M1/M2/etc shapes above the first strip;
- Goldbach conjecture: **OPEN**.
