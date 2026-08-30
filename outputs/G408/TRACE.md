# G408 TRACE — blind hostile duplicate of the broader reduced-complementary-modulus H4 collar

Date: 2026-08-30
Durable child: `goldbach-g408-260830`
Logical session: `s_277385cff6f121a15e7b0583`
Run: `r_577c5cc0f3e96b9e3079221d`

## T00. Protocol / blind fence

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G408.md`;
- Route127 and Route144 synthesis;
- allowed source children `outputs/G344/{RESULT,TRACE}.md`, `outputs/G295/{RESULT,TRACE}.md`;
- pre-G398 `outputs/G374/RESULT.md`;
- primary Murty–Vatwani 2018 PDF `literature/murty_vatwani_chowla.pdf`.

The task explicitly forbids, before freezing this child's `PROVISIONAL.md`, reading:

- `outputs/G398/RESULT.md`;
- `outputs/G398/TRACE.md`;
- `outputs/G398/PROVISIONAL.md`;
- `synthesis/PARENT_ROUTE_164_candidate_H4_reduced_complementary_modulus_collar.md`.

Those files have not been opened. One broad text-search command did expose a few later synthesis *index lines* saying only that Route164/G398 concerns a reduced complementary modulus; no G398/Route164 proof text was read or used. The derivation below is independent.

No Lean/lake. No push.

Primary Murty–Vatwani PDF SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Direct primary checks:

- printed p.114: for every fixed `K`, uniformly for `q <= (log x)^K` and all residue classes,
  \[
  \sum_{n\le x,\ n\equiv a\pmod q}\mu(n)
  \ll_K x\exp(-c_K\sqrt{\log x});
  \]
- Proposition 3, printed p.115: all-residue, endpoint-maximal Möbius Bombieri–Vinogradov through `x^(1/2)/(log x)^B`.

Only the p.114 small-modulus estimate is new in the positive G408 collar argument below; Route127's p.115 use is inherited.

## T01. Exact starting packet

Use the exact pivotal representation of the Route127 derivative Type-II survivor:

\[
q=p^e v h,
\qquad A:=p^e h,
\qquad q=Av,
\]
with

\[
p\le R,\quad e\ge1,\quad R/p<v\le R,\quad (p,v)=1,\quad P^+(h)\le R,
\]
and raw signed weight

\[
(\log p)\mu(v)\mu(d)\mu(m)\log k
\]
inside

\[
dk+Avm=N.
\tag{T1}
\]

The physical slope satisfies `q<=Q_partial=N^{o(1)}` and the Route127 survivor gate is

\[
\frac d{(d,q)}>\sqrt{N/q}\,(\log(N/q))^{-B_\partial}.
\tag{T2}
\]

The pivotal representation is nonunique because `h` may overlap primes already in `p^e v`. We therefore keep the raw representation signs until the one-variable theorem is applied, then pay an explicit reciprocal Euler-product ledger.

## T02. First gcd split: g=(d,m)

On a nonzero Möbius term, `d,m` are squarefree. Put

\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\]

Then `g,D,n` are pairwise coprime and

\[
\mu(d)\mu(m)=\mu(D)\mu(n).
\tag{T3}
\]

Equation (T1) becomes

\[
Dk+Anv=N/g.
\tag{T4}
\]

Hence every nonempty term has `g|N`. Put

\[
M_0:=N/g.
\]

## T03. Forced gcd layers inside D: F then H

Define

\[
F:=(D,A),\qquad D=F D_1,\qquad A=F A_0.
\]

Because `D` is squarefree, `D_1` is coprime to the *whole* `A`, not merely to `A_0`. Since both terms on the left of (T4) are divisible by `F`, solvability forces

\[
F\mid M_0.
\]

Put

\[
M_1:=M_0/F=N/(gF).
\]

Then

\[
D_1k+A_0nv=M_1,
\qquad (D_1,A_0n)=1.
\tag{T5}
\]

Now define the target-forced gcd

\[
H:=(D_1,M_1).
\]

Reducing (T5) modulo `D_1`, multiplication by the unit `A_0n` preserves gcd, so

\[
(D_1,v)=(D_1,M_1)=H.
\tag{T6}
\]

Therefore `H|v`. Since `v` is squarefree, `H` is squarefree and, writing

\[
v=Hw,
\]
we have `(H,w)=1`.

Define

\[
\boxed{
E:=D_1/H
=
\frac{D/(D,A)}{\gcd(D/(D,A),\,N/(g(D,A)))}.
}
\tag{T7}
\]

Also put

\[
C:=M_1/H=N/(gFH).
\]

By exactness of `H`,

\[
(C,E)=1.
\]

Dividing (T5) by `H` gives

\[
\boxed{
Ek+A_0nw=C.
}
\tag{T8}
\]

Since `(A_0n,E)=1`, the collar variable `w` lies in one **reduced** residue class modulo the theorem-facing complementary modulus `E`:

\[
\boxed{
w\equiv C(A_0n)^{-1}\pmod E,\qquad (w,E)=1.}
\tag{T9}
\]

Thus the displayed G408 candidate formula for `E` is independently CONFIRMED.

The sign also simplifies. Since `D=FHE` with pairwise coprime squarefree `F,H,E`, and `v=Hw`,

\[
\mu(v)\mu(d)\mu(m)
=\mu(Hw)\mu(D)\mu(n)
=\boxed{\mu(F)\mu(E)\mu(n)\mu(w)}.
\tag{T10}
\]

The forced `H` sign cancels exactly.

## T04. Second gcd split: freeze the Route127 actual modulus

Equation (T9) alone is not yet enough to apply a one-variable theorem inside the Type-II survivor, because the inherited gate uses `d/(d,q)` and `(g,q)` can still jump with `w`.

Since `g` is squarefree, define

\[
T:=(g,A),\qquad g=Tg_1,\qquad (g_1,A)=1.
\]

Because `g` is coprime to `D`, it is also coprime to `H,E,F`.

Now freeze

\[
J:=(g_1,w),\qquad w=Ju,\qquad G:=g_1/J.
\]

Then `J,G,u` are pairwise coprime in the required way, `J|g_1`, and exactness of `J` gives

\[
(u,JG)=1.
\]

Because `(J,E)=1`, (T8) becomes

\[
\boxed{
Ek+A_0nJu=C,
}
\tag{T11}
\]
and the genuinely free Möbius variable satisfies

\[
\boxed{
u\equiv C(A_0nJ)^{-1}\pmod E,\qquad (u,E)=1.}
\tag{T12}
\]

Its remaining finite-prime exclusions are

\[
(u,pH g_1)=1.
\tag{T13}
\]

Indeed `p\nmid v`, `v` is squarefree, and `J` was the exact gcd with `g_1`.

Now compute the physical actual modulus. Since

\[
(D,q)=FH,
\]
while

\[
(g,q)=TJ,
\]
and `g,D` are coprime,

\[
(d,q)=TJFH.
\]
Therefore

\[
\boxed{
\frac d{(d,q)}
=\frac{gD}{TJFH}
=GE.
}
\tag{T14}
\]

So the second G408 candidate identity is also independently CONFIRMED.

This is the exact point at which the Route127 gate becomes theorem-compatible: after freezing `(F,H,T,J,E,G)`, the actual modulus `GE` is fixed, while `q=AHJu` is monotone in `u`. Since

\[
q^{-1/2}(\log(N/q))^{-B_\partial}
\]
is decreasing throughout the subpower `q` range for sufficiently large `N`, the Type-II gate (T2) is only a lower interval cut in `u`.

All other inherited constraints (`R/p<v<=R`, a dyadic `v~V`, `q<=Q_partial`, positivity `k>=1`) are also interval cuts in `u`.

## T05. Finite exact checker

`outputs/G408/CHECKER.py` checked 145,255 exact finite tuples with even `20<=N<=140`, small primes, prime powers, smooth factors, squarefree `d,m,v`, and exact solutions of (T1).

For every tuple it verified:

1. `F|N/g`;
2. `H|v`;
3. (T8) and the reduced-class conditions;
4. the exact sign identity (T10);
5. the exact factorization (T14).

Output:

```text
OK tuples 145255
```

This is finite algebraic evidence only; the infinite analytic estimate follows next.

## T06. Free length and long/compressed dichotomy

Let one dyadic collar block have

\[
v\asymp V.
\]

After `v=HJu`, define the free length

\[
U:=V/(HJ).
\tag{T15}
\]

For fixed outer variables and fixed `n`, the free variable `u` lies in one reduced residue class mod `E`, obeys (T13), and is intersected only by intervals. The archimedean weight is

\[
\log k
=\log\frac{C-A_0nJu}{E},
\tag{T16}
\]
which is monotone and has endpoint size plus total variation `O(L)` on the physical interval.

Fix final saving exponent `S>0` and modulus exponent `K>0`. Let

\[
t:=\log\log(3N).
\]

Assume the G408 collar hypotheses

\[
\boxed{V\ge \exp(C_{S,K}t^2),\qquad E\le(\log V)^K.}
\tag{T17}
\]

Choose

\[
U_0:=\exp\!\left(\frac12 C_{S,K}t^2\right).
\]

Split:

- **long free length:** `U>=U_0`;
- **compressed free length:** `U<U_0`, so
  \[
  HJ=V/U\ge U_0.
  \tag{T18}
  \]

This split is exhaustive and is the reason a lower bound on the original collar length `V`, rather than directly on `U`, suffices.

## T07. Long branch — remove all finite-prime exclusions without losing exponential decay

Let

\[
B_0:=pH g_1.
\]
Then `(B_0,E)=1`. The exact Dirichlet-convolution identity

\[
\boxed{
\mu(n)1_{(n,B_0)=1}
=
\sum_{rt=n\atop P^+(r)\mid B_0}\mu(t)
}
\tag{T19}
\]
means that the coprime Möbius progression can be expanded over the semigroup generated by the primes dividing `B_0`, with **positive** outer coefficient 1. Thus

\[
\sum_{u\le X\atop u\equiv a(E),(u,B_0)=1}\mu(u)
=
\sum_{r:\,p|r\Rightarrow p|B_0}
\sum_{t\le X/r\atop t\equiv a\bar r(E)}\mu(t).
\tag{T20}
\]

No `2^{omega(B_0)}` loss occurs.

For `X\asymp U`, split the semigroup at `r<=U^{1/2}`.

### Long inner scales

If `r<=U^{1/2}`, then `X/r\gg U^{1/2}`. Since `V<=R` and `log V<=t^3`, while `log U>=c C_{S,K}t^2`, for large `N`

\[
E\le(\log V)^K\le(\log(X/r))^{2K}.
\]

Murty–Vatwani p.114 with the fixed exponent `2K` gives

\[
\ll \frac U r\exp(-c_K\sqrt{\log U}).
\]

The reciprocal semigroup mass is

\[
\sum_{r:\,p|r\Rightarrow p|B_0}\frac1r
=
\prod_{\ell|B_0}(1-1/\ell)^{-1}
\ll \log\log(3B_0)
\ll t^{O(1)},
\tag{T21}
\]
because `B_0<=RN^{1+o(1)}`.

### Semigroup tail

Take

\[
\theta:=1/\sqrt{\log U}\asymp_K 1/t.
\]

Rankin gives

\[
\sum_{r>U^{1/2}\atop p|r\Rightarrow p|B_0}\frac1r
\le
U^{-\theta/2}
\prod_{\ell|B_0}(1-\ell^{-1+\theta})^{-1}.
\tag{T22}
\]

The Euler product is only poly-`t`. Indeed the squarefree kernel of `B_0` has product at most `RN^{1+o(1)}`, hence logarithm `O(L)`. For decreasing weights `p^{-1+theta}`, the worst product constraint is attained by the smallest primes; by Chebyshev/Mertens one may compare to primes `p\ll L`. Since `theta log L=O(1)`,

\[
\sum_{\ell|B_0}\ell^{-1+\theta}\ll\log t,
\]
so

\[
\prod_{\ell|B_0}(1-\ell^{-1+\theta})^{-1}\ll t^{O(1)}.
\tag{T23}
\]

Consequently the tail in (T22) is

\[
\ll t^{O(1)}e^{-c\sqrt{\log U}}.
\]

Combining both ranges,

\[
\boxed{
\max_{a\bmod E}\max_{X'\le 2U}
\left|
\sum_{u\le X'\atop u\equiv a(E),(u,B_0)=1}\mu(u)
\right|
\ll_K U\,t^{O_K(1)}e^{-c_K'\sqrt{\log U}}.
}
\tag{T24}
\]

This is the required finite-prime coprimality removal. It is uniform even though `g_1` can contain many primes; the crucial ledger is the reciprocal/Rankin Euler product, not naive inclusion–exclusion cardinality.

Abel summation against (T16) costs one `L`:

\[
\boxed{
\sum_{u\sim U}^{\text{all inherited cuts}}
\mu(u)1_{(u,B_0)=1}\log k
\ll_K
L U\,t^{O_K(1)}e^{-c_K'\sqrt{\log U}}.
}
\tag{T25}
\]

## T08. Long-branch outer family ledger

For fixed `(p,e,h,g,F,H,J,E,V)`, positivity gives

\[
n\ll \frac{N}{gAV}.
\tag{T26}
\]

Multiplying (T25) by the number of `n` values and using `U/V=1/(HJ)` gives

\[
\ll_K
\frac{NL\log p}{gA HJ}
\,t^{O_K(1)}e^{-c_K'\sqrt{\log U}}.
\tag{T27}
\]

Now restore every family only after the signed `u` theorem has been used.

### Pivotal/smooth/F family

For each `A=p^eh`, the forced `F=(D,A)` is squarefree and `F|rad(A)`. Thus the number of possible `F` is at most `2^{omega(A)}`. Weighted by the reciprocal `1/A`, the entire raw nonunique pivotal/smooth representation has Euler mass

\[
\begin{aligned}
&\sum_{p\le R}\sum_{e\ge1}\sum_{P^+(h)\le R}
\frac{(\log p)2^{\omega(p^eh)}}{p^eh}\\
&\qquad\ll
\left(\sum_{p\le R}\frac{\log p}{p-1}\right)
\prod_{\ell\le R}\left(1+\frac{2}{\ell-1}\right)
\ll (\log R)^3.
\end{aligned}
\tag{T28}
\]

This explicitly pays pivotal nonuniqueness and all `F` choices.

### E, V, and fixed-target divisor families

The condition `E<=(log V)^K` contributes at most `(log R)^K` physical `E` values. There are `O(log R)` dyadic `V` blocks.

The harmonic fixed-target factors satisfy

\[
\sum_{g|N}\frac1g
\sum_{J|g}\frac1J
\sum_{H|N}\frac1H
\ll t^{O(1)}.
\tag{T29}
\]

The actual constraints are stricter (`H|N/(gF)`, `J|g_1`), so (T29) is a legal overcount.

Since `U>=U_0`,

\[
e^{-c_K'\sqrt{\log U}}
\le e^{-c_K'\sqrt{C_{S,K}/2}\,t}
=L^{-c_K'\sqrt{C_{S,K}/2}}.
\]

Choosing `C_{S,K}` sufficiently large absorbs the factor `L`, (T28), `(log R)^{K+1}`, and all poly-`t` factors. Therefore the whole long branch is

\[
\boxed{O_{S,K}(NL^{-S}).}
\tag{T30}
\]

## T09. Compressed branch — large forced HJ has tiny reciprocal divisor mass

Now `U<U_0`, hence `HJ>=U_0` by (T18). Do not use Möbius cancellation; count `u` trivially. From (T26), the `u` count `U` gives the same structural factor

\[
\ll \frac{NL\log p}{gA HJ}.
\tag{T31}
\]

It remains to sum only the compressed fixed-target divisor packet.

Let

\[
\vartheta:=1/t.
\]

Using `1_{HJ>=U_0}<=(HJ/U_0)^vartheta`, and overcounting the exact disjointness constraints, the full `(g,J,H)` harmonic sum is bounded by

\[
U_0^{-\vartheta}
\prod_{\ell|N}
\Bigl(1+O(\ell^{-1+\vartheta})+O(\ell^{-1})\Bigr).
\tag{T32}
\]

As in the long-branch Rankin ledger, the product constraint `prod_{ell|N}ell<=N` and `vartheta log L=1` imply

\[
\prod_{\ell|N}
\Bigl(1+O(\ell^{-1+\vartheta})+O(\ell^{-1})\Bigr)
\ll t^{O(1)}.
\tag{T33}
\]

But

\[
U_0^{-\vartheta}
=
\exp\!\left(-\frac12 C_{S,K}t\right)
=L^{-C_{S,K}/2}.
\tag{T34}
\]

Restoring the same `(p,e,h,F,E,V)` ledgers from (T28) costs only `(log R)^{K+4}t^{O(1)}`. Therefore, for `C_{S,K}` sufficiently large,

\[
\boxed{\text{compressed branch}=O_{S,K}(NL^{-S}).}
\tag{T35}
\]

This is the crucial compressed-length repair: a large original collar `V` cannot be destroyed by the forced gcds `H,J` without paying a correspondingly large reciprocal fixed-target divisor factor.

## T10. Blind theorem statement

Combining (T30) and (T35):

> **Blind G408 reduced-complementary-modulus collar lemma.**  Fix `K>0` and final saving exponent `S>0`. There exists `C_{S,K}` such that, inside the exact Route127 derivative Type-II pivotal representation, the total contribution of all dyadic collar blocks satisfying
> \[
> V\ge \exp(C_{S,K}(\log\log(3N))^2),
> \]
> and
> \[
> E=
> \frac{D/(D,A)}{\gcd(D/(D,A),N/(g(D,A)))}
> \le(\log V)^K
> \]
> is
> \[
> O_{S,K}(N(\log N)^{-S})
> \]
> for every sufficiently large fixed adversarial even `N`.

The proof is pointwise in `N`, preserves the Möbius sign until the one-dimensional theorem is legally applied, restores all pivotal/smooth/gcd/nonuniqueness families, and uses no target/shift averaging.

The exact Route127 actual modulus factors as

\[
\boxed{d/(d,q)=GE}
\]
after the second gcd normalization, where

\[
G=\frac{g/(g,A)}{\gcd(g/(g,A),w)}.
\]

Thus `E` is the theorem-facing **reduced complementary modulus**, while the old Route127 modulus retains the independent `G` factor.

## T11. Scope / no overclaim

This is not a whole-H4 theorem. It removes only blocks with large enough collar `V` and polylogarithmic reduced modulus `E`. The residual may have:

- ultra-short `V<exp(C(loglog N)^2)`;
- reduced complementary modulus `E` larger than every selected fixed power of `log V`;
- other H4 anatomy not represented by this exact pivotal collar.

Goldbach remains OPEN.

## T12. Post-freeze unblinding: G398 / Route164 comparison

Only after `PROVISIONAL.md` was frozen at SHA-256

`8691493CA05D2701CBC9D515B7E7DFA99861A0200F5693F5A37F620177E49AA4`

did G408 read:

- `outputs/G398/PROVISIONAL.md`;
- `outputs/G398/RESULT.md` (SHA-256 `4B1F414CBFCF852D96592A04517A869C9E626B2697A99A67FC58984C3D94A721`);
- relevant `outputs/G398/TRACE.md` passages;
- `synthesis/PARENT_ROUTE_164_candidate_H4_reduced_complementary_modulus_collar.md` (SHA-256 `01177A41E8A825D7FCF3EECAD5129C4B50245DAADD89CBC8E06B08E5101795AE`).

The comparison found **substantive agreement on every requested normalization and analytic branch**.

Notation dictionary:

- G408 `F` = G398/Route164 `c`;
- G408 `H` = G398/Route164 `r`;
- G408 `J` = G398/Route164 `s`;
- G408 `g_1` = G398 `G_0`;
- G408 `G=g_1/J` = G398 `G=G_0/s`.

G398 writes the second fixed gcd as `(g,A_0)` rather than G408's `(g,A)`. These are equal: `F|D` and `(g,D)=1`, hence `(g,F)=1`, so with `A=FA_0`,

\[
(g,A)=(g,A_0).
\]

Thus there is no normalization discrepancy.

Both independent derivations agree on:

1. raw `D=d/g` is not the general theorem-facing v-modulus;
2. `F=(D,A)` is forced into `N/g`;
3. `H=gcd(D/F,N/(gF))` is forced into `v`;
4. the reduced modulus is exactly
   \[
   E=\frac{D/(D,A)}{\gcd(D/(D,A),N/(g(D,A)))};
   \]
5. a second gcd layer with `g` and the free collar variable is essential to make the Route127 projector an interval condition;
6. `d/(d,q)=GE` exactly;
7. finite-prime exclusions are handled by the same Euler-factor convolution `mu 1_(.,B)=1 = mu * rho_B`, not naive inclusion-exclusion;
8. the semigroup is split into a long Möbius-AP part and a Rankin tail;
9. compressed forced gcds are restored by a reciprocal Rankin/Euler product over divisors of fixed `N`;
10. the source-facing collar scale is `exp(C_{S,K}(loglog N)^2)` and the reduced-modulus range is `E<=(log V)^K`;
11. the theorem does not reach `log V=o((loglog N)^2)` with arbitrary-log-in-N saving;
12. Goldbach remains OPEN.

The two proofs use slightly different but equivalent long/compressed cuts. G398 uses `HJ<=sqrt(V)` versus `HJ>sqrt(V)`; G408 uses the fixed threshold `U_0=exp(C t^2/2)` for free length `U=V/(HJ)`. Under `V>=exp(Ct^2)`, each version gives the same two mechanisms and the same order of final threshold.

G408's strengthened checker, rerun after unblinding but without changing `PROVISIONAL.md`, verifies the full second gcd layer and final sign on 145,255 tuples:

```text
OK fully normalized tuples 145255
```

### Hostile conclusion after comparison

No counterexample, missing gcd, forbidden target average, or family-count leak was found in G398/Route164. G408 independently duplicates the new noncoprime `E`-version. Therefore the specific reason Route164 was held at candidate status — lack of an independent hostile duplicate — is now discharged by G408.

Recommended parent status: **promote Route164 reduced-complementary-modulus collar to HOSTILE-CERTIFIED PARTIAL LEMMA**, subject only to the usual scope guardrails stated above. This is not a whole-H4 theorem.

## T13. Final validation and RESULT freeze

Final validation before durable completion:

- `python outputs/G408/CHECKER.py` -> `OK fully normalized tuples 145255`;
- blind `PROVISIONAL.md` remains unchanged at SHA-256 `8691493CA05D2701CBC9D515B7E7DFA99861A0200F5693F5A37F620177E49AA4`;
- owned project files are only under `outputs/G408/`: `CHECKER.py`, `mv.txt`, `PROVISIONAL.md`, `RESULT.md`, `TRACE.md`;
- `git status --short -- outputs/G408` shows only the owned untracked directory;
- `git diff --check -- outputs/G408` is clean;
- no Lean/lake command was run;
- no push was performed;
- Goldbach remains OPEN.

Frozen RESULT SHA-256:

`B8A79A54A48CDAE4F14CCC912AB6090D83ED59F719346D9EE74E7C7C2AFA6710`

`RESULT.md` is now read-only and will not be modified after this freeze.

## T14. Durable completion

LWS accepted the frozen RESULT hash directly:

```text
child_task_id: goldbach-g408-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:B8A79A54A48CDAE4F14CCC912AB6090D83ED59F719346D9EE74E7C7C2AFA6710
```

No prompt replay or spawn reconciliation was required. `RESULT.md` remains unchanged after freeze.
