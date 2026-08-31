# G614 TRACE — direct M2 reciprocal-prime theorem attack after Route268

Date: 2026-08-31  
Durable child: `goldbach-g614-260831`  
Local Shell logical session: `s_2023ea31590424951682fcd1`

## 0. Task / protocol discipline

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G614.md`, SHA-256 `0f9ffa0fc7f7222551aa0efd4dc39fe8d9e390e9a9a0c2a83c9ec6c2eee9ab81`.

G614 has no independent-duplicate/blind fence. It asks specifically for a direct reciprocal-prime attack on the hostile-certified M2 Route249/268 survivor, including the possibility of singling out a large prime factor of the squarefree modulus while preserving the complementary CRT phase, second prime, common frequency `j`, and small quotient descendants.

The fresh Goal-mode logical session was successfully bound by

`python -m lws child-bind-session goldbach-g614-260831 --session-id s_2023ea31590424951682fcd1`.

No Lean/lake. No push. All Goldbach-workspace writes are confined to `outputs/G614`.

## 1. Hostile-certified project inputs

### Route249

Read `synthesis/PARENT_ROUTE_249_hostile_certified_repaired_M2_common_frequency_small_quotients.md`, SHA-256
`11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099`.

Inherited scale geometry:

`J=Q/H`, `P^2=QH`, `JP^2=N`.

For a fixed squarefree quotient `m`, after Poisson the exact common frequency is

`j=mk`, `j~J`, `d | N-j p1 p2`.

The full corrected descendant has

`q=a m t c r`, `j=a m k`, `a r | N-j p1 p2`,

and exact gcd identity

`gcd(q/(tc),j)=a m`.

The physical sign is

`mu(t) mu(q/(tc))/phi(m)`

with Poisson amplitude `H/(tc)`.  The extra `c` must remain visible.

### Route268

Read `synthesis/PARENT_ROUTE_268_parent_certified_M2_prime_preserving_short_completion_nogo.md`, SHA-256
`d04908bc6aed23ce5c6a2db2bada2c0feca48a84d58572094d3dec6185552dea`.

Route268 proves the exact prime-preserving transference obstruction: the prime-support dimension `P/log P` is fixed-power larger than the desired `d/P` additive-frequency family, and the exact completion

`S_d(C)=d^{-1} sum_h b^(h) sum_{p~P} a_p S(h,C p^{-1};d)`

keeps the prime inside a Kloosterman argument.  Hence complete-Kloosterman theorems downstream do not become legal merely by formal completion.

### Exact descendant / reciprocal packet inputs

Read:

- `outputs/G600/RESULT.md`, SHA `bb6d64815ad6c8e86156b22d5132357baec264bb4abc390a2fdaa721716ac20a`;
- `outputs/G566/RESULT.md`, SHA `96a92668e57437ada21224912e88eb0881f137922185a5b3412a485e15029129`;
- `outputs/G571/RESULT.md`, SHA `b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624`;
- `outputs/G580/RESULT.md`, SHA `4761e3d790ed46a29bf830daa9e9836c3939d384458e86516a39fe7b5b940505`.

The pre-Poisson fixed-`m` reciprocal packet is, schematically but with the physical families retained,

`C_m = mu(m)/phi(m) sum_{d~Q/m}^{sf} mu(d) sum_{h~H} sum_{u=p1 p2~P^2} W e_d(N h overline{m u})`.

For literal small `m=N^{o(1)}` this is power-equivalent to `d~Q`.

## 2. Scale ledger and required direct saving

Write the M2 scale relative to `Q=N^(1/2)` as

`P=Q^beta`, `H=Q^(2 beta-1)`, `4/7<beta<7/12`.

Thus

`P^2=QH`.

Before the Route125 factor `H^{-1}`, the trivial reciprocal-packet scale is

`Q * H * P^2 = Q^2 H^2`.

The physical target before restoring Route125 is

`Q^2 H (log N)^{-A}`.

Therefore any direct reciprocal-prime attachment must recover one full factor

`H=Q^(2 beta-1)`

(up to logarithms).  This is the normalization against which every theorem below is tested.

## 3. Original Bourgain 2005 source audit

Original paper located:

J. Bourgain, *More on the sum-product phenomenon in prime fields and its applications*, International Journal of Number Theory 1 (2005), 1--32, DOI `10.1142/S1793042105000108`.

The publisher/ResearchGate publisher preview was inspected directly.  The accessible preview confirms the original article and that its Appendix proves new bilinear Kloosterman bounds relevant to rational functions on primes.  However, the publisher full PDF returned HTTP 403 / anti-bot access and the accessible preview did not expose Appendix Theorem A.9 itself.  G614 therefore **does not falsely claim a direct line-by-line rereading of A.9 from the 2005 PDF**.

The exact A.9 interface was independently checked in later primary sources:

1. Qixiang Shen, arXiv:2607.07710v1, primary TeX saved as `outputs/G614/sources/20260701.tex`, SHA
   `303a0f02bf77bab5aa6384884108aaedeb138865e39afdd2daa2d2b731a12acd`.
   Shen explicitly recalls Bourgain A.9: for prime `q`, `(k,q)=1`, fixed `eta>0`,
   `q^(1/2+eta)<X<q`,
   `sum_{p<=X} e_q(k p^{-1}) << X^(1-delta(eta))`.
2. Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), primary extracted text
   `outputs/G206/sources/baker_2012.txt`, SHA
   `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.
   Baker's introduction independently states the same Bourgain range and then proves a stronger explicit general-modulus theorem under a squarefull-part condition.

This source-access limitation does not support any positive theorem use.  The actual G614 no-go below is based on stronger directly read extensions whose hypotheses and powers were available in full.

## 4. Baker 2012 primary theorem: squarefree moduli are already covered

Baker 2012 Theorem 1, primary p.352, writes `q=uv`, `(u,v)=1`, `u` squarefree, `v` squarefull.  If `v<=x^(1/4)` and `0<delta<=1/24`, then

`S_q(a;x) <<_delta x^(1-delta^4/2000)`

for `(a,q)=1` and

`v q^(1/2+delta) <= x <= q^(3/4+delta)`.

For the M2 squarefree reduced modulus, `v=1`.  Thus the composite-squarefree modulus itself is **not** outside the theorem range.  Since throughout M2

`beta-1/2 >= 1/14 > 1/24`,

one may take theorem parameter `delta=1/24` uniformly on compact cells.  The resulting relative `Q`-saving is only

`Q^{- beta/(2000*24^4)}`,

less than `Q^{-1e-8}` in exponent size, while M2 requires `Q^{-(2 beta-1)}` with `2 beta-1>=1/7`.

Hence Baker Theorem 1 is legally attachable to one prime on the primitive squarefree face but power-far too weak after second-prime/frequency/family restoration.

Baker Theorem 2 was also checked.  It gives

`sum_{q~Q} max_{(a,q)=1}|S_q(a;P)| << (Q^(11/10)P^(4/5)+Q P^(11/12))Q^eps`

for `Q^(1/2)<=P<=2Q`.  Fixing `h,p2` and restoring them gives exponents

`Q^(11/10) P^(9/5)` and `Q P^(23/12)`

against the required `Q^2`; both are already supercritical at `beta=4/7`.  Thus the modulus average does not repair M2 either.

## 5. Bourgain--Garaev residue-ring primary theorem

Primary TeX read directly:

`outputs/G451/sources/bourgain_garaev_residue_rings.tex`, SHA
`f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac`.

The paper proves for **arbitrary modulus `m`** a prime-restricted reciprocal-energy theorem:

`J_{2k} < (2k)^k ((N^(2k-1))/m + 1) N^k`

for solutions of

`p1^{-1}+...+pk^{-1} == p_{k+1}^{-1}+...+p_{2k}^{-1} (mod m)`

with primes `pi<=N`.

Its direct double-prime Kloosterman corollary allows arbitrary bounded coefficients `alpha(p),beta(q)` and gives

`|sum_{p<=N1} sum_{q<=N2} alpha(p) beta(q) e_m(a p^{-1}q^{-1})|`

bounded by

`N1 N2 * B_{k1}(N1,m)^(1/(2k1k2)) * B_{k2}(N2,m)^(1/(2k1k2))`

up to the printed `(2k_i)` constants, where

`B_k(N,m)=N^(k-1)m^(-1/2)+m^(1/2)N^(-k)`.

Set `N1=N2=P=Q^beta`, `m~Q`.  Exact optimization over all positive integer moments has unique power-saving choice `k1=k2=1`; it gives

`|double-prime block| <= P^2 Q^{1/2-beta+o(1)} = P^2 H^{-1/2+o(1)}`.

Hence after restoring the `Q` moduli and `H` material frequencies the reciprocal packet is

`Q^2 H^(3/2+o(1))`,

whereas the target is `Q^2 H`.  The exact residual excess is

`H^(1/2)`.

This is the strongest clean coefficient-uniform direct two-prime reciprocal theorem found in the audited primary sources, and it still misses by a fixed power throughout strict M2.

The associated Bourgain general-modulus multilinear lemma requires a theorem-prescribed number `k=k(gamma)` of large anti-concentrated sets.  The literal M2 hard fiber has only the two physical prime factors `p1,p2`; inventing extra independent factors would change the one-count architecture.  Thus this multilinear lemma is not a legal two-prime shortcut.

## 6. Korolev--Changa 2020 arbitrary-modulus square-root theorem

Direct MathNet full-text PDF was opened and Theorem 1 was read from the primary journal copy:

M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, Mat. Zametki 108:1 (2020), 94--101 / Math. Notes 108:1 (2020), 87--93, DOI `10.4213/mzm12693`.

Theorem 1 is for **arbitrary integer modulus `q`**, `(a,q)=1`, and

`q^(1/2+eps) <= X <= q^(3/2)`.

In the first branch, which contains the whole M2 range `beta<7/12<0.649625...`, it gives

`T_q(X) << X q^zeta Delta`,

`Delta=(X q^(-1/2))^(-theta0)`,

with arbitrary fixed `0<zeta<1/100` and

`theta0=(29-5 sqrt(33))/8 = 0.0346483459...`.

Putting `X=P=Q^beta`, and choosing `zeta` below the fixed compact-cell margin, the theorem saves only

`Q^{-theta0(beta-1/2)+o(1)} = H^{-theta0/2+o(1)}`.

Numerically

`theta0/2 = 0.017324172957...`.

Thus after restoring the second prime, the `H` frequency family and the `Q` modulus family, the pre-Route125 packet is at best

`Q^2 H^(2-theta0/2+o(1))`.

Compared with the target `Q^2 H`, the residual excess is

`H^(1-theta0/2+o(1)) = H^(0.982675827...+o(1))`.

So this important theorem closes the **range/interface** question for arbitrary squarefree/composite moduli but is quantitatively far from the M2 normalization requirement.

For historical cross-checks G614 also saved/read:

- M. A. Korolev, arXiv:1911.09981 primary source, extracted TeX SHA
  `2a68259b4f641c23b236d3afa52f344869cb3771ab7ed5179d1d6810df2bbfc2`;
- M. E. Changa--M. A. Korolev, arXiv:1911.12589v2 primary PDF SHA
  `fa6c065c94055f25986640923e979545513602c6a54142a08e2d8b64ec0b6cfd`.

These confirm the older `3/4+eps` arbitrary-modulus stage and the subsequent development toward the 2020 square-root range.

## 7. Large-prime-factor CRT test

Let the squarefree reduced modulus be

`d=r s`, `(r,s)=1`,

and let `x=p1 p2` be a unit.  Exact CRT gives

`e_{rs}(A x^{-1}) = e_r(A s^{-1} x^{-1}) e_s(A r^{-1} x^{-1})`.

The task-local checker verifies this identity in 1,156,624 finite cases.

Fixing `h,p2,r,s`, a Bourgain-type theorem modulo the large prime factor `r` would see

`e_r(B p1^{-1})`

but the complementary CRT factor remains the `p1`-dependent unit-modulus weight

`w_s(p1)=e_s(C p1^{-1})`.

Bourgain A.9 is not stated with arbitrary periodic/Dirichlet/reciprocal weights `w_s(p)`.  Splitting primes by residue classes modulo `s` turns the input into a prime-in-AP reciprocal sum modulo `r`, also not covered by A.9.  Expanding `w_s` in multiplicative/additive characters similarly requires a twisted reciprocal-prime theorem not supplied by A.9.

Therefore **singling out a large prime factor does not legally preserve the theorem interface**.  This is a theorem-shape obstruction, not merely a lost divisor factor.

The 2020 Korolev--Changa theorem avoids this specific CRT problem by working directly modulo the full arbitrary modulus `d`, but its quantitative saving is the tiny `H^{-theta0/2}` just computed.

### Exact conditional prime-factor target

Suppose

`r=Q^(1-sigma)`, `s=Q^sigma`, `0<=sigma<1-beta`,

so that `P<r`.  A future theorem of the form

`sum_{p~P} Lambda(p) w_s(p) e_r(B p^{-1}) << P r^{-Delta}`

uniformly for the exact complementary reciprocal weight and descendant masks would restore a full M2 saving only if

`(1-sigma) Delta > 2 beta-1`.

If instead the theorem is stated as `P^(1-delta_p)`, then the condition is equivalently

`beta delta_p > 2 beta-1`, i.e.

`delta_p > 2-1/beta`.

This required prime-variable relative exponent runs from `1/4` at `beta=4/7` to `2/7` at `beta=7/12`.

## 8. Fixed-N / numerator / descendant ledger

- `N` remains fixed and adversarial throughout.  None of the direct reciprocal-prime theorems averages over `N`.
- On the primitive numerator face `(Nh,d)=1`, the single-prime theorems attach after fixing the second prime because multiplication by `p2^{-1}` preserves primitivity.
- Nonprimitive numerator descent can reduce the modulus, but it does not rescue the primitive face, which already fails by a fixed power.  Hence no whole-route claim can be obtained by appealing to descendant improvement.
- Small literal quotient `m` and polylog/subpower `t,c,a` strata only change logarithmic/subpower factors; they do not erase the `H` versus `H^(1/2)` or `H^(theta0/2)` mismatch.
- The exact full descendant still requires `c` to remain visible: `q=a m t c r`, `j=a m k`, `gcd(q/(tc),j)=am`.
- The common frequency `j` is not an averaging variable supplied by the cited reciprocal-prime theorems.  In the pre-Poisson attack it appears as the physical `h` family and must be restored at full length `H`.
- Physical `mu(d)`, `mu(t)`, and quotient signs are not assigned free cancellation.  The Bourgain--Garaev double-prime bound is coefficient-uniform and survives signs, but still misses by `H^(1/2)`.
- Prime powers coming from a von Mangoldt formulation are power-negligible at these scales; smooth dyadic prime weights are obtainable from the cited cumulative/prime-weighted estimates by ordinary partial summation on separated tensors.  No arbitrary nonseparable prime coefficient is silently inserted into Korolev--Changa.

## 9. Current 2026 literature check

Two very recent primary directions were checked for interface relevance.

1. Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445 / GAFA, published 21 Aug 2026.  It gives strong bilinear **complete-Kloosterman** estimates for composite moduli (for example a `c^(-1/12)` saving for products of two equal-size primes at square-root lengths), but its theorem variables are after complete-Kloosterman formation.  Route268's exact prime-support rank obstruction is precisely the missing prime-preserving map into that interface.  It does not directly estimate the reciprocal-prime packet above.
2. Ali Mohammadi, arXiv:2608.01203v1 (2 Aug 2026), gives bilinear Kloosterman bounds for coordinate boxes in finite fields `F_{p^n}`.  Those variables are boxes, not prime-supported subsets of `Z/dZ`, and the ambient object is a finite field rather than a squarefree composite residue ring.  It does not supply the missing prime-aware transference.

Thus the late-2026 complete-Kloosterman advances do not change the direct reciprocal-prime conclusion.

## 10. Exact checker

Created:

- `outputs/G614/check_g614.py`;
- `outputs/G614/check_g614.txt`.

It verifies:

1. 1,156,624 exact CRT phase identities;
2. `P=Q^beta`, `H=Q^(2beta-1)` and the required direct saving `H`;
3. exhaustive Bourgain--Garaev moment optimization for `k1,k2<=12` on a rational M2 grid, with `k1=k2=1` uniquely power-saving and exact saving `H^(1/2)`;
4. single-prime required exponents `1/4` and `2/7` at the M2 endpoints;
5. Korolev--Changa `theta0` and `theta0/2`;
6. Baker's squarefree Theorem 1 exponent is many orders below the M2 requirement;
7. the conditional large-prime-factor inequality `(1-sigma)Delta>2beta-1`.

Output ends `G614 CHECK PASS`.

## 11. Working classification before final freeze

The direct reciprocal-prime literature **does not produce a new fixed-power M2 deletion** after full physical restoration.

The strongest clean current direct two-prime attachment found is the Bourgain--Garaev arbitrary-modulus bilinear theorem, which leaves an exact `H^(1/2)` excess.  The strongest directly read single-prime arbitrary-modulus square-root-range theorem, Korolev--Changa 2020, leaves `H^(1-theta0/2)` excess.  A large-prime-factor CRT split is not legal for Bourgain A.9 because the complementary modulus induces a forbidden prime-dependent reciprocal weight.

The sharp successor theorem should therefore be formulated as either:

- a squarefree-modulus **two-prime reciprocal average** that saves one full `H` after the exact `d,h,p1,p2` family restoration while retaining the physical outer signs; or
- a CRT-stable weighted one-prime theorem on a large prime factor with `(1-sigma)Delta>2beta-1`, uniform in the complementary reciprocal weight and exact quotient/descendant masks.

No whole M2/U1/H5/Goldbach closure is claimed.

Goldbach remains **OPEN**.

## 12. Final freeze / validation record

Final authoritative freeze and scope audit:

- `RESULT.md` frozen read-only;
- frozen RESULT SHA-256: `808bdae5fe3a49699c8767ba6f6284f31d4ed76bbd281112ae4f6c32227625db`;
- `RESULT.sha256` matches exactly;
- exact diagnostic checker rerun: `G614 CHECK PASS`;
- `git diff --check -- outputs/G614` clean;
- scoped Git status shows only the child-owned untracked directory `outputs/G614/`;
- Local Shell secret scan on `outputs/G614/**`: zero findings;
- exact final ordinary-file set before durable completion:
  `check_g614.py`, `check_g614.txt`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`,
  `sources/00README.json`, `sources/20260701.tex`,
  `sources/changa_korolev_1911.12589.pdf`, `sources/changa_korolev_1911.12589.txt`,
  `sources/korolev_1911.09981.tex`, `sources/korolev_composite_1911.09981.tar.gz`,
  `sources/shen_2607.07710.tar.gz`;
- all Goldbach-workspace writes attributable to G614 are confined to `outputs/G614`;
- no Lean/lake; no push; no reset/clean/rebase/commit.

The publisher-access caveat for Bourgain 2005 remains explicit: the original article and publisher preview were located/read, but Appendix A.9 full text was inaccessible through the publisher gate. No positive G614 theorem depends on pretending otherwise. The negative certificate rests on stronger directly audited Baker / Bourgain--Garaev / Korolev--Changa interfaces.

Parent-facing classification remains:

`SHARP NEGATIVE / NEW RECIPROCAL-PRIME THEOREM TARGET; NO NEW M2 DELETION`.

Goldbach remains OPEN.
