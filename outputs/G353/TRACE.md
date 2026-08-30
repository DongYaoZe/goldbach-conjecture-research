# G353 TRACE — algebra/gcd audit of Route139 through repeated-prime layers

Date: 2026-08-30
Status: completed arithmetic audit; Goldbach OPEN.

## Sources read independently

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G353.md`.
- Current project synthesis: Routes 125, 135, 136, 137, 138, and both Route139 notes.
- Route125 primary child `outputs/G273/RESULT.md` only to recover the exact Poisson/gcd formula and the fact that `g=(a,m)|N`; G353 is not designated an independent duplicate of G273.
- Primary external source: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), cached text `outputs/G206/sources/baker_2012.txt` and PDF. Definition of `S_q(a;x)` is on printed p.351. Theorem 2 is on printed p.352. Section 3 (printed pp.362–363) works with the shortened interval `S_q(a;x,beta)` and equation (3.1).

No target averaging is used anywhere below. `N` remains one fixed adversarial even integer.

## 1. Exact local-prime decomposition

Assume `a` is squarefree and `kappa(m)=(mu*mu)(m) != 0`, hence `m` is cube-free. Put

`g=(a,m)`, `a=g a0`.

Since `a` is squarefree, `g` is squarefree. For each prime `p|g`, the exponent of `p` in `m` is either 1 or 2. Define

- `p|g1` iff `v_p(m)=1`,
- `p|h` iff `v_p(m)=2`.

Then uniquely

`g=h g1`, `(h,g1)=1`.

Every prime of `m` outside `g` has exponent 1 or 2. Put it into `u` in exponent-1 case and into `v` in exponent-2 case. Then uniquely

`m=h^2 g1 u v^2`,

where `h,g1,u,v` are squarefree and

`h,g1,u,v,a0`

are pairwise coprime. The last assertion follows because primes of `a0` divide `a` but not `m`, while the other four factors partition the prime support of `m` by exponent/location.

Because `kappa` is multiplicative and

`kappa(p)=-2`, `kappa(p^2)=1`, `kappa(p^e)=0` for `e>=3`,

we have exactly

`kappa(m)=kappa(h^2) kappa(g1) kappa(u) kappa(v^2)=kappa(g1)kappa(u)`.

Thus the algebra asserted in Route139 is correct.

Also, from the original equation `ab+mf=N`, any common divisor `g|(a,m)` divides `N`. Hence `g|N`. This is crucial for the family ledger: `g` is a divisor family of a fixed integer, not a polynomial-length free family.

## 2. Exact squarefree prime peel and u=1

For squarefree `u>1`, if `w=omega(u)`, then `kappa(u)=(-2)^w` and for each `p|u`,

`kappa(u/p)=(-2)^(w-1)=-kappa(u)/2`.

Since `sum_{p|u} log p=log u`,

`kappa(u)=-(2/log u) sum_{p|u} kappa(u/p) log p`.

This is exact and prime-only. No prime-square term is introduced.

The formula is undefined at `u=1`; this layer must be split before applying the peel. There `kappa(u)=1` and

`m=h^2 g1 v^2=g h v^2`.

For a dyadic block with `A=N^alpha`, `M=N^beta`, `g=N^delta`, `h=N^eta`, the Route125 Poisson prefactor and nonzero frequency length cancel after the inner estimate. A direct absolute count of the remaining `a0,v` family gives

`Q V ~ (A/g) * (M/(g h))^(1/2)`,

hence exponent

`E_{u=1}=alpha+beta/2-3delta/2-eta/2`.

All `g,h,g1` coefficients/families cost only `N^{o(1)}` (see §4). Therefore at the square-root collar `alpha=1/2`, every `beta<1` gives a power saving for this `u=1` off-zero layer. In particular it is harmless throughout the Route139 H5 range near `beta≈0.53`. It is not legitimate to feed `u=1` into the logarithmic peel.

## 3. Nonprimitive phase descent

After writing `u=r p`, the Route125 nonzero phase is

`e_{a0}( (N/g) j * overline(h r p v^2) )`.

Set `c=h r v^2`. By the pairwise coprimalities, `(c p,a0)=1`. Let

`K0=(N/g)j`,
`d=(K0,a0)`,
`a0=d q`.

Multiplication by the unit `overline(c)` does not change the gcd with `a0`, so the phase numerator has gcd exactly `d` with `a0`. Since `a0` is squarefree, `(d,q)=1`, and exact gcd extraction gives

`(K0/d,q)=1`.

Reducing the inverse of `p` modulo `a0` modulo `q`, one obtains the exact identity of phases

`e_{a0}( K0 overline(c) overline(p) )
 = e_q( a' overline(p) )`,

where

`a' ≡ (K0/d) overline(c) (mod q)`, `(a',q)=1`.

Thus Baker must be applied at the **descended modulus** `q=a0/d`, not automatically at `a0`.

For fixed `g,j`, `d|K0=(N/g)j`; hence the number of possible `d` is at most `tau(K0)=N^{o(1)}`. The fixed target `N` is not averaged. Baker's `max_{(a,q)=1}` absorbs the dependence of `a'` on all fixed outer variables and on `q`.

If `q=1`, the phase is identically 1. But then `a0=d|K0`, so for each `g,j` only divisor-many `a0` occur. In a peeled dyadic `v,r,p` block the trivial cost is

`V R P = M/(g h V)`,

up to logarithms, i.e. exponent `beta-delta-eta-nu`; it is power-saving in the relevant `beta<1` H5 collar. So `q=1` is a separate degenerate but harmless arithmetic layer there.

## 4. Exact family counts

Write

`g=N^delta`, `h=N^eta`, `v=N^nu`, `r=N^rho`, `p=N^tau`, `d=N^sigma`.

Since `g=h g1`, the exponent of `g1` is `delta-eta`, with `0<=eta<=delta`.

Physical size relation:

`m = g h v^2 r p`,

so

`beta=delta+eta+2nu+rho+tau`.

The descended modulus exponent is

`lambda=alpha-delta-sigma`,
`q ~ N^lambda`.

Family restoration:

1. `g`: because `g|N`, no polynomial `N^delta` count is restored. Summing over `g|N` costs `N^{o(1)}`.
2. `h,g1`: for each actual pair they are uniquely determined by the exponent of each prime of `g` in `m`. Reversing the sum gives squarefree coprime `h g1|N`. Including `|kappa(g1)|=2^{omega(g1)}`,
   `sum_{h g1|N,(h,g1)=1} |kappa(g1)| <= 4^{omega(N)}=N^{o(1)}`.
3. `v`: a free squarefree family of length `V`; absolute restoration costs `V=N^nu`.
4. `r`: after the prime peel, `r` is squarefree and `|kappa(r)|=2^{omega(r)}<=tau(r)`. Thus
   `sum_{r~R}|kappa(r)| << R log R`,
   so restoration costs `N^{rho+o(1)}`.
5. `d`: for each fixed `g,j`, `d|(N/g)j`, hence divisor-many: `N^{o(1)}`. Its **size** still changes the descended modulus and therefore the Baker exponent.
6. Poisson frequency `j`: Route125 gives frequency length `J~AM/(gN)` and prefactor `gN/(AM)`. After applying the prime theorem for each fixed `j`, summing `j` absolutely cancels this prefactor. This is cancellation-after-theorem, not a Cauchy-first positive replacement.

The coprimalities `(p,rh g1 v)=1` are inherited from the squarefree partition. Baker itself only requires `(p,q)=1`, which holds because `p|u` and `(u,a0)=1`. If one enlarges the prime sum to all `(p,q)=1`, the finitely many primes dividing the fixed outer product can be subtracted; their cost is lower-dimensional in the H5 collar.

## 5. Baker primary statement and exact mapping

Baker 2012 defines on printed p.351

`S_q(a;x)=sum_{x<p<=2x,(p,q)=1} e_q(a overline p)`

for primes `p`, with `(a,q)=1`.

Theorem 2, printed p.352, states

`sum_{q~Q} max_{(a,q)=1}|S_q(a;x)|
 << (Q^(11/10)x^(4/5)+Q x^(11/12)) Q^epsilon`

for

`Q^(1/2) <= x <= 2Q`.

The averaging variable is the modulus `q`; there is no target variable. Thus fixed adversarial `N` is legal after the primitive descent. The theorem already takes a maximum over the primitive numerator.

Section 3, printed pp.362–363, introduces

`S_q(a;x,beta)=sum_{x<p<=(1+beta)x} e_q(a overline p)`

for fixed `beta in (0,1]` and proves the same displayed average bound (3.1). This supports fixed multiplicative shortening. The published theorem is nevertheless an unweighted prime sum; a fully arbitrary smooth weight `W(p/P)` is a derived interface and should not be cited as literal Theorem 2 without either a maximal/partial-summation lemma or a rerun of the proof. This is a secondary theorem-interface caveat; the exponent failure below already occurs for the unweighted dyadic theorem.

## 6. Correct d-aware Baker exponent ledger

For one dyadic `(g,h,v,r,d)` block, after restoring `v,r`, using the descended modulus `q`, and using

`rho=beta-delta-eta-2nu-tau`,

Baker's two terms have exponents

`E1 = 11 alpha/10 + beta - 21 delta/10 - eta - nu - 11 sigma/10 - tau/5`,

`E2 = alpha + beta - 2 delta - eta - nu - sigma - tau/12`.

Equivalently, before eliminating `rho`, setting `sigma=0` reproduces Route139's displayed fixed-block formulas

`11alpha/10+4beta/5-19delta/10-4eta/5-3nu/5+rho/5`,

`alpha+11beta/12-23delta/12-11eta/12-5nu/6+rho/12`.

So those formulas are algebraically correct for a fixed primitive-numerator block. The problem is the subsequent choice of `rho`.

Baker's theorem is available only when, at power scale,

`lambda/2 <= tau <= lambda`,
`lambda=alpha-delta-sigma`.

Both `E1,E2` **decrease as tau increases**, equivalently both increase with `rho`. Therefore:

- `p~q` (`tau=lambda`) is the **best** Baker block;
- `p~q^(1/2)` (`tau=lambda/2`) is the **worst** Baker block.

At the top endpoint `tau=lambda`,

`E1_top = 9alpha/10 + beta - 19delta/10 - eta - nu - 9sigma/10`,

`E2_top = 11alpha/12 + beta - 23delta/12 - eta - nu - 11sigma/12`.

At the bottom endpoint `tau=lambda/2`,

`E1_bot = alpha + beta - 2delta - eta - nu - sigma`,

`E2_bot = 23alpha/24 + beta - 47delta/24 - eta - nu - 23sigma/24`.

Moreover

`E1_bot-E2_bot=lambda/24 >=0`.

Thus the worst structural layer is indeed

`delta=eta=nu=sigma=0`,

i.e. `g=h=g1=v=d=1`: squarefree `m=u` with primitive phase numerator. All gcd overlap, repeated-prime square part, and nonprimitive descent improve the exponent. In that structural sense Route139's claim that primitive squarefree `m` is worst is correct.

But in that worst layer, the **worst r-family** is the largest Baker-window residual, `p~Q^(1/2)`, and there

`E1_bot=alpha+beta`.

The Route125 nonzero regime is precisely `alpha+beta>=1` (otherwise the nonzero frequencies are rapidly negligible), so Baker gives no power saving at the lower endpoint. This refutes any interpretation of (139.2) as a bound for the entire Baker prime window.

## 7. Correct primitive upper-prime subwindow

In the primitive layer, for a prime exponent `tau`,

`E1=11alpha/10+beta-tau/5`,
`E2=alpha+beta-tau/12`.

Hence power saving requires, with fixed margin,

`tau > T1 := 11alpha/2 + 5beta - 5`,
`tau > T2 := 12(alpha+beta-1)`,

in addition to `alpha/2<=tau<=alpha`.

So the actually certified Baker portion is the upper subwindow

`max(alpha/2,T1,T2)+epsilon < tau <= alpha-epsilon`

whenever nonempty.

At `alpha=1/2`:

- `beta=10/19`: `T1=29/76`, `T2=6/19`; the lower Baker endpoint `tau=1/4` has `E1=39/38>1`, while the upper portion `tau>29/76` is saving.
- `beta=53/100`: the threshold is `tau>2/5`; bottom `E1=103/100`, while top exponents are `49/50` and `593/600`.
- `beta=13/24`: `T2=1/2`; the top block has `E2=1`, so the strict saving window closes.

Thus `beta<13/24` at `alpha=1/2` is the condition that a **top-prime Baker subwindow exists**. It is not a theorem for all peeled primes in `Q^(1/2)<=P<=Q`.

Nonprimitive descent changes the relevant theorem window to

`q^(1/2)<=P<=2q`, `q=a0/d`,

not the original `a0` window. For `d>1` the window shifts downward. The exponents above show positive `sigma` helps once the correct descended window is used.

## 8. Finite exact verification

`outputs/G353/exact_audit.py` was run successfully. It checked:

- 45,453 pairs `(a,m)` with `a<=180` squarefree and `m<=500` on `kappa` support;
- exact reconstruction `g=hg1`, `m=h^2 g1 u v^2` and all pairwise coprimalities;
- exact `kappa(m)=kappa(g1)kappa(u)`;
- 67,710 exact prime-peel coefficient relations `-2 kappa(u/p)=kappa(u)`;
- 2,249,590 exact primitive-modulus phase descents over fixed even targets `N in {60,84,120,180,420}` and frequencies `1<=j<=7` whenever `g|N`;
- 153,764 degenerate `q=1` phase cases;
- exact rational exponent endpoint identities, including `E1_bot=39/38` at `(alpha,beta)=(1/2,10/19)` and `E2_top=1` at `(1/2,13/24)`.

All checks passed.

## Verdict

- **PROVED LEMMA:** Route139's cube-free/common-gcd decomposition, pairwise coprimalities, `kappa` factorization, and squarefree prime-only peel are correct.
- **PROVED LEMMA:** `u=1` is a separate layer and is trivially power-saving in the square-root H5 collar.
- **PROVED LEMMA:** nonprimitive numerators descend exactly via `d=((N/g)j,a0)` to primitive modulus `q=a0/d`; `d` is divisor-many but changes the theorem scale.
- **PROVED/REFINED LEDGER:** primitive squarefree `m` with primitive phase is genuinely the worst structural Baker layer after all `g,h,g1,v,d` families are restored.
- **REFUTED AS A WHOLE-WINDOW CLAIM:** evaluating only `p~Q` does not control the full Baker range `Q^(1/2)<=p<=Q`. The bottom r-layer has `E1=alpha+beta` in the primitive case and is non-saving in the active Route125 region.
- **VALID NARROWED CLAIM:** the `13/24` endpoint at `alpha=1/2` describes the existence/closure of an upper-prime Baker subwindow, not deletion of the entire prime-window component.

Goldbach remains OPEN.
