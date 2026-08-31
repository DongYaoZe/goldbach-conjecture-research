# G654 TRACE — independent target-sieved Möbius BV construction

Date: 2026-08-31  
Durable child: `goldbach-g654-260831`  
Logical session: `s_2c3d761420d0e5afd3ad544b`

## Protocol / durable setup

- Started a new logical Goal session.
- Bound `goldbach-g654-260831` to the session.
- Read `tasks/G654.md` and `00_RESEARCH_PROTOCOL.md`.
- Strict blindness against active G644 was obeyed until `PROVISIONAL.md` was written and frozen read-only.
- No Lean/lake.
- No push.
- All Goldbach workspace writes stayed under `outputs/G654`.

Task SHA-256: `38c6aa14c6aba927107d95b8f378deb53764f920455619a481efe99b7978fbe6`.
Protocol SHA-256: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

## Pre-fence project inputs

Read before G644:

- `synthesis/PARENT_ROUTE_287_hostile_certified_repaired_H4_target_gcd_descent.md`, SHA-256 `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`;
- `outputs/G612/RESULT.md`, SHA-256 `6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe`;
- `outputs/G619/RESULT.md`, SHA-256 `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`;
- Murty--Vatwani primary text/PDF for bare Möbius BV;
- Siebert--Wolke 1971 primary pages 327--341 obtained through the GDZ IIIF manifest/full-text service.

No `outputs/G644/*` file was read before the provisional freeze.

## Independent Siebert--Wolke audit

The primary p.329 scan was decisive. It contains `Satz 1a`, defining

`f_m(n)=f(n)` when `(n,m)=1`, and zero otherwise,

and states the progression theorem uniformly in `m` under

`omega(m)<=A_1 log log x`.

For `f=mu`, the main theorem exponent is beta=1/2. Thus the exact target-sieved Möbius theorem already exists for sparse targets.

Primary pp.329--330 show the target dependence in the Euler factor `G_m`. For Möbius,

`F_c(s,chi)=L(s,chi)^(-1) prod_(p|c)(1-chi(p)p^(-s))^(-1)`.

On the root contour the direct pointwise target product for primorial-like polynomial `c` can be `exp(O(sqrt(log x)/loglog x))`, which is not a fixed log power. Therefore direct removal of the `omega(c)` restriction is not legal for an arbitrary-log theorem.

Pages 334--336 were visually checked. They confirm that the proof spends pointwise control of the `G_m` factor before the later large-sieve/Hölder stages.

## Independent convolution attempt before G644

Defined

`h_c(d)=1` iff every prime divisor of d divides c.

Then exact Dirichlet-series multiplication gives

`f_c=mu*h_c`.

For `(q,c)=1`, the exact progression identity is

`sum_(n<=y,n=a mod q) f_c(n) = sum_d h_c(d) sum_(m<=y/d,m=a*d^-1 mod q) mu(m)`.

The complete reciprocal mass is only polylogarithmic:

`sum h_c(d)/d = prod_(p|c)(1-1/p)^(-1)`.

For `d<=log^C x`, bare Möbius BV at scale `x/d` still reaches the global root-minus-log modulus after increasing the global `B` by `C/2+O(1)`.

The blind obstruction was the mesoscopic family `log^C x<d<x^eta`: its Möbius scale has lost a factor `sqrt d` in the root range, but d is not yet polynomial enough to buy a fixed-power absolute saving. A fixed-depth target-divisor expansion can leave only iterated-log decay for adversarial many-prime targets.

## Blind provisional

Wrote `outputs/G654/PROVISIONAL.md`, then froze it read-only before consulting G644.

SHA-256:

`63561dd366880d798a23e0dc7a058e63564f7d6cc8e11af1023343899d5026da`.

The provisional classified:

- SW sparse-target theorem: literature/PASS;
- exact convolution: proved;
- fixed-polylog divisor transfer: proved component;
- direct all-target SW pointwise extension: fail;
- mesoscopic target-divisor family: open;
- target Euler-factor L2 square-mass observation: candidate route.

## Post-fence G644 comparison

After the provisional freeze, `outputs/G644/RESULT.md` was read. Its SHA-256 was

`cb41b14c42060e5d262c3ac4b9760bbd047541cde021c97c7e67a06babf3cdfa`.

G644 independently found the same SW Satz 1a restriction and the same failure of naive fixed-depth inclusion--exclusion, but supplied a modern theorem not found in the blind phase: Granville--Shao Theorem 2.1.

G654 did not accept that theorem by sibling authority. The published 2018 PDF was copied into `outputs/G654/sources`, converted to text, and checked directly.

Primary Granville--Shao PDF SHA-256:

`c4a8ee0b92dd8e8071148369c4cd2b7223b0a43770dccb951e03007cf0d57f58`.

Extracted text SHA-256:

`b319961ea350339cff5f9cb95c353011b9c1a242ed500dfac1c5a0afe0fbbfe0`.

The primary text explicitly says Theorem 1.1 is inconvenient for f depending on the current x, and Section 2 gives uniform versions. Theorem 2.1 fixes `Q=x^(1/2)log^(-B)x`, takes the given current-scale `f in C`, assumes prime-supported BV on `x log^(-gamma)x <= X <= x` and strong SW on `x^(1/2)<=X<=x`, and outputs centered BV with one fixed lost logarithm.

## Independent verification of the Granville--Shao hypotheses

### Class C

For `f_c(n)=mu(n)1_(n,c)=1`, the local factor is `1-p^-s` for p not dividing c and `1` for p dividing c. Hence generalized von Mangoldt coefficients are `-log p` or `0` on every prime power, so `|Lambda_f(n)|<=Lambda(n)` exactly.

### Uniform reciprocal target tail

Set `delta=1/loglog X`. Rankin gives

`sum_(d>X^(1/2)) h_c(d)/d <= X^(-delta/2) prod_(p|c)(1-p^(-1+delta))^-1`.

Split at `P0=log^2 X`.

- For p<=P0, `p^delta<=e^2`; after finitely many tiny primes the log of the product is bounded by a constant times the harmonic sum through P0, hence `O(loglog X)`, i.e. a fixed log power.
- For p>P0, each factor perturbation is `O(log^-2 X)`, and polynomial target size gives only `O_K(log X/loglog X)` such primes, so their product is `exp(o_K(1))`.

Therefore the tail is

`exp(-log X/(2 loglog X)) log^O(1) X`, super-logarithmically small.

### Target-Mertens

Use `f_c=mu*h_c`. For d<=sqrt X, Murty--Vatwani Proposition 3 at modulus 1 gives arbitrary-log Mertens at the inner length X/d>=sqrt X. Sum with the complete reciprocal target mass. For d>sqrt X use the Rankin tail. Result: raw target-Mertens `sum_(n<=X) f_c(n)<<X log^-R X`, uniform in polynomial c.

### Full SW criterion

For `(q,c)=1`, exact centered convolution:

`Delta(f_c,X;q,a)=sum_d h_c(d) Delta(mu,X/d;q,a*d^-1)`.

For q<=log^D X and d<=sqrt X, the inner q lies well inside Murty--Vatwani at scale X/d; each raw residue sum and hence each centered discrepancy is arbitrary-log small. Tail d>sqrt X is paid by the Rankin bound.

For `(q,c)>1`, remove from c all target primes dividing q. Since every reduced residue and the principal reduced-residue family are already coprime to q, this does not change Delta.

For q>log^D X, use `|f_c|<=1` and the elementary `phi(q)>=sqrt(q/2)`; choosing D large gives the required SW exponent.

### Prime-supported BV

On primes `f_c(p)=-1+1_(p|c)`. Classical prime BV handles `-1_P`. The finite target-prime spike contributes at most

`Q omega(c)+omega(c) sum_(q<=Q)1/phi(q)`.

With `omega(c)<<_K log x`, this is only `x^(1/2)log^O(1)x`, fixed-power below the Granville--Shao near-x scales. The global Q fits the shortest required X after a fixed logarithmic shift in B.

Thus Theorem 2.1 applies uniformly.

## Raw / endpoint / smooth conversion

Granville--Shao gives centered fixed-endpoint BV.

For `(q,c)=1`, the principal reduced-residue sum equals the raw target-Mertens sum with enlarged target `cq`; since `|cq|<=x^(K+1/2)`, the uniform target-Mertens lemma applies. Summing the principal term over q costs only fixed logarithms.

Endpoint maxima are obtained by a fixed-log grid with mesh `x log^-M x`. Gridpoint applications consume only `log^M x`; interval remainders cost `sum_q(H/q+1)`. Choosing M fixed and large gives arbitrary-log control.

Abel summation turns endpoint maxima into compatibility with q-dependent weights having fixed-polylog sup norm plus total variation.

## Route287 attachment

Inherited hostile-certified G619 conditions give

`k2 E1 + a n2 = c2`,
`(E1,c)=1`, `(a,E1)=1`, `(n2,c)=1`.

The residue `c2 * a^-1 mod E1` is reduced because c2 divides c.

Apply the theorem with

`q~E0/d`, `x~Y/(de)`.

The exact root gate is

`E0/d <= (Y/(de))^(1/2) log^-B(Y/(de))`,

equivalent to

`d/e >= (E0^2/Y) log^(2B)(Y/(de))`.

State restoration costs

`sum_(d|c) sum_(e|c/d) 1/(de) <= (sum_(r|c)1/r)^2 <= (1+log|c|)^2`,

so no `tau(c)` is spent.

On `de<Y^eta`, macroscopic H4 balance gives a fixed polynomial relation between the original target c and the descended Möbius length Y/(de); the inherited N^o(1) slope is used only to choose a fixed polynomiality exponent and is not charged to the logarithmic error.

## Final research classification

- target-sieved Möbius maximal BV for polynomial adversarial c: **proved / literature-dependent through Granville--Shao + classical prime BV + Murty--Vatwani**;
- SW Satz 1a sparse-target precursor: **literature**;
- naive fixed-depth target inclusion--exclusion: **refuted as an arbitrary-log architecture**;
- Route287 d/e ratio deletion: **candidate positive component theorem, independently confirmed**;
- complementary H4 survivor: **open**;
- Goldbach: **OPEN**.

No target averaging was used. No physical Möbius sign was reused after a positivity step. No whole-route closure is claimed.
