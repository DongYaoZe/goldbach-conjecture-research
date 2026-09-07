# G898 TRACE — second Buchstab correction beyond `a_*`

Date: 2026-09-01
Logical session: `s_8e3f376b65d7c86f05bebc79`
Task: `G898`
Goldbach status throughout: OPEN.

## 0. Protocol and scope

Read `tasks/G898.md` and `00_RESEARCH_PROTOCOL.md` before mathematical work.

Hard constraints observed:

- one fixed adversarial sufficiently large even target `N`;
- no target-average substitution;
- preserve physical one-count and outer Buchstab sign;
- never recover Heath--Brown/Mobius/root-number signs after absolute discrepancy norms;
- external positive theorem interfaces read from primary/current sources;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G898`;
- RESULT to be frozen and hashed only after validation.

Current task SHA-256 at completion stage:

`83d9e3bab56337165209cefea16876b9ec598069eb8160be8125dfbe97faae58`.

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

## 1. Starting reconstruction

Read frozen G856 in full.

Starting theorem:

- repaired support `1/2 <= L < 29/50`;
- first correction
  `Delta(L)=4 int [h(vartheta(s)/s-1)-h(L/s-1)] ds/s^2`;
- global coefficient `K(a)`;
- interval root `1.7510558011<a_*<1.7510558012`;
- repaired fixed-target endgame already supplied by G850/G851/G854/G856.

Input hashes recorded in RESULT.

Initial question: can a second Buchstab/anatomy layer reduce the positive coefficient further without asking for a distribution theorem outside the frozen source interfaces?

## 2. First source scan: multi-prime anatomy

Read primary local archive

`literature/lichtman_2309.08522_source.tar`

SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Relevant source observations:

1. Proposition 5.2 (TeX 1176--1194) is uniform over growing residue `0<|a|<x^(1+eps)` and has three modulus blocks.
2. Section 6 factorization gives both the one-prime anatomy `vartheta(t)` and a stronger `vartheta(t1,t2,t3)` support formula.
3. Modified Iwaniec upper/lower weights inherit the needed well-factorability.
4. The source's later Goldbach/twin-prime section visibly contains iterated `F`/`f` Buchstab integrals, confirming that a second anatomy layer should naturally produce an upper-sieve `F` correction rather than another copy of the first `h` correction.

An early exploratory idea was to invoke the full `vartheta(t1,t2,t3)` function directly.  This was rejected as too quick: the source's displayed multi-prime support theorem is not automatically the fixed-`N` prime-prime convolution transfer proved in G850/G851.  G898 therefore searched for a narrower region that can be reconstructed directly from Proposition 5.2/3.2.

## 3. Sign audit of the second layer

The physical outer identity remains

`S_terminal = S_initial - sum_ell S_ell(ell)`.

For a lower auxiliary cutoff `y<ell`,

`S_ell(ell)=S_ell(y)-sum_{y<=m<ell} S_{ell m}(m)`.

Therefore

`-S_ell(ell)=-S_ell(y)+sum_m S_{ell m}(m)`.

Important correction to intuition:

- the auxiliary `m` terms are **positive refill terms** in the final upper-bound chronology;
- `m` is not a second physical assignment of a survivor;
- improving the final upper bound requires a **smaller upper bound** for these refill terms.

This fixed the sign target before any positivity/discrepancy norm was used.

## 4. Narrow source-legal rectangle found

Search around the anatomy balance point `25/128` found a useful rational rectangle:

`s in [393/2000,79/400] = [0.1965,0.1975]`,

`t in [389/2000,39/200] = [0.1945,0.195]`.

Here `t<25/128<s`, so exactly

`vartheta(t)=(1+t)/2`,

`vartheta(s)=57/64-3s/2`.

Exact rational margins later persisted in CHECKER:

- `min(vartheta(t)-vartheta(s))=11/8000`;
- `min(vartheta(t)-2s-t)=3/400`;
- `min(vartheta(s)-s-2t)=11/1600`.

The first proves a strict potential saving.  The latter two turned out to be exactly the factor-placement coverage inequalities for the improved and baseline transfers.

## 5. Baseline two-exposed transfer reconstruction

For auxiliary modulus `ell*m*d`, first reproduce total level `Theta0=vartheta(s)`.

In a medium HB cell isolate `U=x^nu` and use Lichtman Proposition 5.2 with `Q2=ell`.

The explicit smaller prime `m` can be put into:

- `Q1=m*d1` if `nu-2eps >= t`;
- `Q3=m*d3` if `nu <= Theta0-s-t+2eps`.

The cases overlap if `Theta0>s+2t`.  Exact rectangle margin is `11/1600`, so source epsilons can be chosen afterward.

The remaining d factor is split by modified-weight well-factorability.  Coefficients `m*d_i` are 1-bounded because `P^+(d_i)<m` makes the product representation injective.

After this placement, the principal source inequalities are exactly the same `vartheta(s)` inequalities already proved in G850/G851.

## 6. Improved two-exposed transfer reconstruction

Switch the distinguished block to `Q2=m` and target total level

`Theta1=vartheta(t)=(1+t)/2`.

Now place the explicit larger prime `ell` in:

- `Q1=ell*d1` if `nu-2eps >= s`;
- `Q3=ell*d3` if `nu <= Theta1-s-t+2eps`.

Coverage is `Theta1>2s+t`, with exact worst margin `3/400`.

Again the explicit-prime products are injective because all d-primes are `<m<ell`.

Since `t<25/128`, the first anatomy facet is active.  The other source inequalities have positive endpoint room; a sufficiently small fixed source epsilon closes all four Proposition-5.2 hypotheses.

This was the decisive step: a full new multi-prime theorem is unnecessary merely to beat `a_*`.

## 7. No-medium and inherited repairs

In no-medium HB cells, reuse the G850/G851 structure: two large variables, all other factors in `M=x^O(eps)`.

Improved total level is at most

`vartheta(39/200)=239/400=0.5975`,

well below the Proposition-3.2 `2/3-O(eps)` limit.

The map `(ell,m,d)->ell*m*d` is injective because `ell,m` are the two largest prime factors of the modulus.

Rechecked inherited interfaces:

- physical coprimality with N;
- separated parent ranges;
- two HB logs;
- divisor tails;
- unit atoms;
- prime-power removal;
- dead-sign firewall after absolute discrepancy norms.

No new obstruction arose.

## 8. Moving `m` cutoff

A possible dependence of the upper-sieve weight on individual `m` was isolated.

Freeze `m` on multiplicative packets `Z<m<=Z(1+eta_B)`.

Because these are positive auxiliary upper terms,

`S(A_{ell m},m) <= S(A_{ell m},Z)`.

The positive overcount is a short sum over one more prime `p`.

Crude one-count estimate per `(ell,m,p)`:

`#A_{ell m p} << x/(ell m p)+1`.

Summing a packet and then `O(eta_B^-1)` packets gives

`O(eta_B*x + eta_B*x^(s+2t+o(1)))`.

On the rational rectangle `s+2t<0.588`, so the second term is power-saving; choose `eta_B=log^-B x` after the desired final saving.  Thus packet freezing is elementary and non-circular.

## 9. Exact normalization lemma

To avoid guessing the second-correction factor, normalized

`Fbar=F/(2e^gamma)`, `fbar=f/(2e^gamma)`.

Primary source gives `Fbar(u)=1/u` on `[1,3]`; G856's `h` is `fbar` on `(2,4]`.

For fixed outer `s`, put `D_s=vartheta(s)-s`.

From `(u fbar(u))'=Fbar(u-1)`, direct differentiation gives

`d/dt [ fbar(D_s/t)/t ] = -Fbar(D_s/t-1)/t^2`.

This identity exactly explains the baseline lower-sieve refill integral.

Baseline auxiliary upper parameter:

`v0=(vartheta(s)-s-t)/t`.

Improved parameter:

`v1=(vartheta(t)-s-t)/t`.

Exact corner checks show `1<v0<v1<3` throughout the rectangle.

Since `Fbar=1/u`, improved `Fbar(v1)` is smaller.  Multiplying the refill reduction by the existing G856 outer density `4 ds/s` yields

`C2 = 4 int int [1/(vartheta(s)-s-t)-1/(vartheta(t)-s-t)] dt ds/(s t)`.

This repaired an earlier provisional normalization that had been written schematically with an unnecessary `2e^-gamma` factor.  The persisted RESULT uses only the normalized exact formula.

## 10. Exact reduction of C2

On the rectangle,

`A(s)=57/64-5s/2`, `C(s)=1-2s`.

The t-integral has an elementary logarithmic antiderivative, reducing C2 to one smooth s-integral.  This enabled a rigorous one-dimensional interval certificate.

High-precision diagnostic before certification:

`C2 = 0.00000280671097259801272130780691382294272186668473352187940822488...`.

## 11. Interval-arithmetic bug found and repaired

First interval implementation used SymPy `lambdify` with `t0=389/2000` and `t1=39/200` embedded inside the expression.

This silently turned the non-dyadic rationals into binary floating constants.  The resulting tiny interval was centered near

`0.000002806710972590504...`,

about `7.5e-18` away from the independent 100-digit direct integral.  Because the interval did not enclose the true diagnostic value, it was rejected.

Repair:

- make `T0,T1` symbolic parameters;
- pass them to the interval function as exact rational intervals `iv.mpf(num)/den`;
- differentiate symbolically with T0,T1 still symbolic;
- widen every Simpson-panel derivative interval outward.

Independent cross-checks with 100-digit `quad`, `quadts`, `quadgl`, and the original nested double integral all agreed to the displayed precision.

Final rigorous C2 enclosure:

`[0.00000280671097259801270966336999660796501092861527153824289387586311951613394717,`

` 0.00000280671097259801298362796337973986039721672499404340002897523216247841880169]`.

Width about `2.73965e-22`.

This debugging episode is retained because the task explicitly requires finite diagnostics to be separated from proof and because the initial interval implementation would otherwise have looked deceptively rigorous.

## 12. New global coefficient

The rectangle lies above every first-layer lower wall because

`2*(29/50)-1=4/25=0.16 < 0.1965`.

Hence C2 is available uniformly for all `1/2<=L<29/50`.

New local coefficient:

`B2(L)=4/L-Delta(L)-C2`.

Global integral:

`K2(a)=K(a)-C2*[-log(a-1)]`.

G856's coarse local positivity estimate exceeds `2.5599`; subtracting `C2<3e-6` leaves a large positive margin, so K2 is strictly decreasing.

## 13. Root certification

CHECKER independently recomputes G856's exact six reversed one-dimensional integrals and combines them with the new C2 interval.

At `a=1.7510557131`:

`K2-1.9728` is certified in

`[2.6889999051e-10, 3.0947650826e-10]`.

At `a=1.7510557132`:

`K2-1.9728` is certified in

`[-6.4404715965e-10, -6.0347064163e-10]`.

Therefore

`1.7510557131 < a2 < 1.7510557132`.

G856 has `a_*>1.7510558011`, hence strict separation

`a_*-a2 > 0.0000000879`.

High-precision diagnostic root only:

`a2 ~= 1.7510557131325512586589580727827692234663...`.

Not used as theorem data.

## 14. Current source-status checks

Fresh web/source checks on 2026-09-01:

- Lichtman arXiv:2309.08522 currently lists only v1, submitted 30 Aug 2023; no later arXiv correction/withdrawal listed.
- Romanian Academy Mathematical Reports 2026 contents still list Runbo Li's published article; author's current page also lists the publication.
- Bado title still appears as an Aug-2026 ResearchGate preprint.  It is not used as an established theorem input.

## 15. Late-arriving sibling conflict check

G893--G897 were absent at G898 startup and were not used to construct the proof.  Before freeze they had all arrived frozen/hash-valid, so a read-only contradiction check was performed.

Hashes:

- G893 `1814b7a30b91b2ec7c06ff495eec72c798152b1fd620675640538d1476ffc5f2`;
- G894 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f`;
- G895 `ce31d9e1342ff51cda13863dd5eb48b210f1a021d9863f61c28f89b2461ad515`;
- G896 `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf`;
- G897 `5ae195491bd765ff02e26d792e06f329eb1e2ded9bca620e9179b048ea40fc5a`.

Conflict result:

- G893 independently PASSes the repaired support and same `a_*` bracket.
- G895 independently PASSes the end-to-end `a>a_*` theorem gate.
- G896 independently interval-certifies the same root.
- G897 reconstructs the earlier `(1+1.768)` theorem without G856.
- G894 says **REPAIR, not FAIL**.  It finds an omitted local condition `sigma(L)<L/3` and a quantifier issue: source epsilons must be rechosen on each fixed compact subrange rather than reused at the open `L=29/50` wall.

G898 explicitly inherited both G894 repairs.  `sigma(L)<L/3` holds for all `L<29/50` because `2L-1<L/3` iff `L<3/5`, and the new `(s,t)` box is fixed a positive distance from every source branch wall.  The new theorem is stated for fixed `a>50/29`, with source epsilons chosen after that compact margin.

The late siblings are evidence only, not premises of the new two-exposed transfer.

## 16. Claim classification before freeze

Proved internally / source-dependent:

- rational rectangle branch and factor-placement inequalities;
- baseline and improved two-exposed-prime source fit on the rectangle;
- no-medium source fit;
- exact sieve-function normalization and sign;
- C2 formula and positivity.

Finite verified:

- C2 interval;
- K2 root bracket.

Conservative promotion label:

`candidate improvement / internally proved lemma pending hostile duplicate`.

Reason: the fixed-target two-exposed-prime transfer is new to this child even though it is reconstructed from already audited primary interfaces.  A separate independent duplicate is appropriate before parent theorem promotion.

Binary Goldbach remains OPEN.

## 17. Completion checklist

Planned final checks after RESULT/TRACE writing:

- run `CHECKER.py`;
- scan RESULT/TRACE for conflict markers and trailing whitespace;
- verify only `outputs/G898` changed in scope;
- secret scan;
- freeze RESULT read-only;
- compute and write `RESULT.sha256`;
- verify declared hash equals actual;
- mark Goal steps complete and finish durable logical session;
- if an LWS child dispatch exists, durable child-complete with the RESULT hash; otherwise record that no pre-existing child dispatch was present rather than manufacturing one after the fact.

No Lean/lake and no push.

## 18. Final freeze / durable record

Final checker run: PASS.

Final format scan: `format_bad=0`.

Scoped Git status before freeze: only `?? outputs/G898/` for this child; unrelated concurrent sibling/worktree changes were observed but not modified.

Secret scan before freeze: no findings.

`RESULT.md` was then set read-only and hashed.

Final RESULT SHA-256:

`546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0`

`RESULT.sha256` declares the same hash and the post-write verification matched.  Final G898 files are exactly:

- `CHECKER.py`;
- `RESULT.md` (read-only);
- `RESULT.sha256`;
- `TRACE.md`.

An LWS registry check after freeze returned `NO_G898_DISPATCH`.  The initial attempt to bind `goldbach-g898-260901` had likewise returned `unknown child dispatch`.  Therefore no after-the-fact LWS child assignment was manufactured.  Durable completion is carried by the active Local Shell logical session / Goal plan for G898, which is finished after this trace entry.
