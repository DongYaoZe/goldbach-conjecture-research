# G962 TRACE — third-Buchstab source-legal extension

Date: 2026-09-01
Task: `tasks/G962.md`
Target: one fixed adversarial sufficiently large even `N`
Write scope: `outputs/G962` only
Durable child: `goldbach-g962-260901`
Logical session: `s_59392f895543155df4763cf2`

## 1. Intake and durable setup

- Read `tasks/G962.md` and `00_RESEARCH_PROTOCOL.md` directly.
- Confirmed this is not a STRICT BLIND packet. Unfinished siblings may therefore be inspected only with explicit status/provenance; they cannot be used positively.
- Started durable logical session `s_59392f895543155df4763cf2` in Goal mode.
- Bound child successfully from the LWS repository:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g962-260901 --session-id s_59392f895543155df4763cf2
```

- Created five-step Goal plan: bind, read, analyze, write, verify.

## 2. Initial dependency gate

Checked G957--G961. At the initial gate all five had no `RESULT.md`.

Relevant frozen inputs identified:

- G851: repaired source transfer, hash-valid/read-only.
- G856: repaired full-support coefficient architecture, hash-valid/read-only.
- G898: frozen second-layer candidate improvement, hash-valid/read-only; used only for scope comparison, not as a premise of the new third-layer proof.

`outputs/G901/RESULT.md` existed but was not read-only/hash-valid. It was explicitly classified provisional and not allowed as a positive premise. Some early orientation was compared against it, but every load-bearing G962 statement was subsequently reconstructed from the primary Lichtman source and frozen G851/G856.

## 3. Primary-source reads

### Lichtman

Local source archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`

Extracted/read `primesAPGold2.tex`, especially:

- Proposition 5.2, lines 1176--1194: three-block well-factorable convolution estimate with `Q1,Q2,Q3`, 1-bounded modulus coefficients, growing residue supremum, and four literal inequalities.
- anatomy definition, lines 1353--1367.
- Proposition `piecewiseeta`, lines 1370--1394: top-three-prime source level.
- proof of the top-three formula, lines 1544--1605, including consecutive subset cases, two nonconsecutive gated cases, and two greedy cases.
- modified Iwaniec linear sieve weights, lines 1610--1630.
- standard sieve functions, line 1738.

Current web status check on 2026-09-01 opened `https://arxiv.org/abs/2309.08522`; submission history still showed only v1, 30 Aug 2023. No later version/withdrawal was displayed.

### Maynard

Read local primary text:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`

Relevant portions checked:

- definition of triply well-factorable weights and `Q1Q2Q3` decomposition;
- Proposition 5.1 / Section 8 well-factorable convolution machinery;
- Proposition 5.2 proof and separation/smoothing interface.

Current web status check found the AMS publication `Memoirs AMS` volume 306 (2025), no. 1543. A targeted correction/withdrawal search surfaced no correction affecting the used interface.

## 4. First mathematical issue: exact third sign

Before optimizing source geometry, wrote the physical third Buchstab identity for a positive second layer:

\[
S_{\ell p}(p)=S_{\ell p}(z)-\sum_{z\le q<p}S_{\ell p q}(q).
\]

The final bad-semiprime upper bound has chronology

\[
-\;S_\ell + S_{\ell p}-S_{\ell p q}.
\]

Therefore the third-layer improvement must be a **stronger lower bound** for `S_{ell p q}`, not another upper bound and not an unsigned anatomy bonus.

This fixed the direction of every later coefficient comparison.

## 5. Source formula reconstruction

Set spectral exponent `kappa=7/32`, Goldbach residue exponent `alpha=1`. The anatomy is

\[
\vartheta(t)=\min\{(1+t)/2,(32-34t)/39,57/64-3t/2\},
\]

with balance point `mu=25/128`.

For ordered exposed exponents `s>v>w` and `s<=mu`, specialized the primary source's full three-prime formula:

\[
\max\{\vartheta(s),\vartheta(v),\vartheta(s+v),\vartheta(s+v+w),w(s,v,w),w(s,w,v),
\psi(\vartheta(s+w),s+2v+w),
\psi(\vartheta(v+w),2s+v+w)\}.
\]

Also enumerated the raw atom placements: each of `ell,p,q` can enter `Q1,Q2,Q3`, giving `3^3=27` placements. Grouping by the exact exposed subset in `Q2` gives counts `8,4,4,4,2,2,2,1` for the eight subsets.

Important correction during analysis: a naive comparison of only the eight `theta(subset-sum)` values is not enough, because the source formula also has two greedy `w` terms and gated nonconsecutive terms. `verify_core.py` was expanded to check the **complete** source formula. This closed the enumeration rather than silently ignoring possible stronger source cases.

## 6. Rational box search

Sought a box with:

1. `1/9<s`, `s>v>w`;
2. `v+w<25/128` so `theta(v+w)` lies on the increasing first branch;
3. `s+v>25/128` so the old two-prime `theta(s+v)` has already crossed the balance point;
4. the gated term `psi(theta(v+w),2s+v+w)` is active;
5. old `theta(s+v)` covers all physical third primes before improvement;
6. lower-sieve parameters stay in the elementary `2<u<4` range;
7. new total level remains below the no-medium `2/3` wall with fixed margin.

Selected:

```text
s in [223/2000, 9/80]
v in [997/10000, 1001/10000]
w in [947/10000, 951/10000]
```

Exact margins from the checker:

```text
s0-1/9 = 7/18000
s0-v1 = 57/5000
v0-w1 = 23/5000
mu-(v1+w1) = 9/80000
(s0+v0)-mu = 1271/80000
```

## 7. Two-prime and three-prime source comparison

For the direct two-exposed branch, checked the four `Q2` subsets `empty`, `ell`, `p`, `ell p`. On all corners the winner is `theta(s+v)`, separated from the other direct choices by at least

`619/40000`.

For the raw three-prime subset values the winner is `theta(v+w)` with gap at least

`127/8000`.

Then checked the primary source's complete eight-term formula. The same winner remains:

\[
\psi(\vartheta(v+w),2s+v+w)=\vartheta(v+w),
\]

and the minimum gap to every other source term is again

`127/8000`.

This identifies the source action as `Q2=pq`, with `ell` alternating between `Q1` and `Q3` according to the medium exponent.

## 8. Global-consistency check before using the new level

The third Buchstab identity may not be improved only on favorable `q` while ignoring the rest. First proved the old level handles **all** `0<w<v`.

With `Q2=ell p`, the third prime goes into `Q1` or `Q3`. Coverage follows from

\[
\vartheta(s+v)>s+v+2w.
\]

Used the stronger `w<v` sufficient condition

\[
\vartheta(s+v)>s+3v.
\]

Exact worst margin on the box:

`6357/40000`.

Hence every physical third-prime term can first be evaluated at the old level, and the old lower terms can reassemble the old upper linear-sieve coefficient before any new gain is inserted.

For the new `Q2=pq` level, the `ell`-in-`Q1` / `ell`-in-`Q3` overlap gate is

\[
\vartheta(v+w)>2s+v+w.
\]

Exact margin:

`887/5000`.

No-medium reserve:

`2/3-max theta(v+w)=259/3750`.

## 9. One-count check

Third-layer modulus is `ell p q d` with every prime factor of `d` smaller than `q`. Therefore the largest three prime factors uniquely recover `ell,p,q`. The raw source factorization does not create a physical representation multiplicity.

No factor `2`, `3`, or `6` is inserted.

## 10. Sieve-function coefficient derivation

Normalized `Phi=F/(2e^gamma)`, `phi=f/(2e^gamma)` and used

\[
(u\Phi(u))'=\phi(u-1).
\]

For fixed residual exponent `D`, differentiated

\[
\frac{\Phi(D/w)}w
\]

to obtain

\[
-\frac{\phi((D-w)/w)}{w^2},
\]

which matches the third Buchstab lower term and fixes the `w^{-2}` factor.

Defined

\[
u_0=(\vartheta(s+v)-s-v-w)/w,
\]

\[
u_1=(\vartheta(v+w)-s-v-w)/w.
\]

Exact checker ranges:

```text
u0: 10561/3804 <= u0 <= 10717/3788
u1: 2899/951 <= u1 <= 2913/947
```

and `2<u0<u1<4` with a strict interval separation.

Proved analytically that `h(u)=log(u-1)/u` is increasing on `[2,4]`; interval arithmetic is not used for this qualitative sign.

## 11. Explicit coefficient lower bound

For first-prime exponent `s`, outer local support has

\[
1/2\le L\le(1+s)/2,
\]

with weight

\[
\log((1+s)/(1-s)).
\]

The full selected box is present whenever

`a<=160/89`.

Derived the explicit lower envelope

\[
4\log\frac{1+s_0}{1-s_0}
[h(u_{1,min})-h(u_{0,max})]
\log\frac{s_1}{s_0}
\log\frac{v_1}{v_0}
(1/w_0-1/w_1).
\]

Created `outputs/G962/verify_core.py` using exact `Fraction` arithmetic for all rational source margins and `mpmath.iv` only for final elementary logarithms.

First version checked only raw subset candidates. Before accepting the result, added the complete source `w` and `psi` terms and reran. Final checker SHA before RESULT freeze:

`eb8da134bcecd67a89b4af45058e7cd5720dd48606067d87d05da5a32d177f6b`.

Recorded output to `checker.txt`, SHA:

`60f2f6e7f21c74d20409f6517e5e56e6931937cc373b1363d8a579371329d703`.

Final interval:

```text
[0.0000000309735920194113331936929508487954867601642945672487120603945205999852509958,
 0.0000000309735920194113331936929508487954867601642945672487120603945205999861723671]
```

Thus `E3_core>3.09e-8`.

## 12. Why no new global exponent was printed

Rechecked G957--G961 immediately before writing the final result. All still lacked `RESULT.md`.

The task's intended two-prime optimizer is G961. Without its exact coefficient and cell ledger, G962 cannot know whether a future global integral has already credited a logically equivalent source decomposition. Printing `K2opt-E3` as a final theorem would therefore risk double counting.

Final policy:

- promote the third-layer **component theorem**;
- expose the exact additive successor interface;
- do not invent a numerical `a3` root.

## 13. Files written before validation

Only under `outputs/G962`:

- `RESULT.md`
- `TRACE.md`
- `verify_core.py`
- `checker.txt`

No Lean/lake command was run. No push was performed.

## 14. Final validation/freeze

Pending at the moment this section was drafted. The terminal validation receipt, RESULT hash, read-only status and durable-completion receipt are appended below after those operations succeed.
