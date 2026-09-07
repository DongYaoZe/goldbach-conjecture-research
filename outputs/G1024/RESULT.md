# G1024 — Independent end-to-end gate for `a = 1.75105467531`

## Verdict

**PASS, literature-dependent project theorem.**

For the fixed adversarial sufficiently large even target `N`, the source-shrunk third-Buchstab action can be inserted into the already promoted two-Buchstab route without sign reuse or double counting. At

\[
a_0=1.75105467531
\]

the repaired bad-semiprime upper coefficient is rigorously below Runbo Li's published fixed-target lower coefficient `1.9728` by a fixed coefficient margin exceeding

\[
\boxed{4.2486\times 10^{-11}}.
\]

Consequently, for every sufficiently large fixed even `N`, there exist primes `P,q` and `r=1` or a prime such that

\[
\boxed{N=P+rq,\qquad r\le q^{0.75105467531}.}
\]

This is Proposition `(1+1.75105467531)` in the project's notation. It remains very far from binary Goldbach.

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]

G1024 does **not** assume the final theorem statement of G962. The G962 box was only a provisional coordinate hint; the source geometry, source shrink, Buchstab sign chronology, packet freezing, one-count, disjointness, coefficient gain and final interval sign were rechecked here from primary/frozen inputs.

---

## 1. Fixed-target and evidence boundary

Throughout, `N` is one fixed adversarial sufficiently large even integer. There is no averaging over Goldbach targets and no inversion of a target average.

Positive inputs used by G1024 are separated as follows.

### Frozen project inputs

- `outputs/G854/RESULT.md` — AP-specific proper-prime-power deweighting and terminal-survivor cleanup. SHA-256
  `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`.
- `outputs/G959/RESULT.md` — independent interval reconstruction of the repaired Route417 coefficient. SHA-256
  `d8aa90ac9d0e78caa78bd653fbae34f8f42906129b7524408b46e7739124f0d4`.
- `outputs/G959/interval_certificate.py` — frozen Route417 interval engine used for the final numerical sign. SHA-256
  `31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`.
- `outputs/G960/RESULT.md` — promoted source-shrunk two-Buchstab core. SHA-256
  `988b1620eac3984d4b6335545f518d1c3655785b21f79851dc7edd86d1557d52`.
- `synthesis/PARENT_ROUTE_426_promoted_two_Buchstab_1p7510548.md` — promoted parent state. SHA-256
  `87feb55d255e410d2ef988c36e41457c90d4dc38e01090ef8ea262f736d551e9`.

`outputs/G895/RESULT.md` was read as a prior endgame audit, but its theorem statement is not used as a black-box proof of the new endpoint: G1024 redoes the physical count implication and the strict coefficient subtraction below.

### Primary/current literature used positively

- Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, local source archive
  `literature/lichtman_2309.08522_source.tar`, SHA-256
  `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.
  G1024 reads Proposition `MainProp`, the anatomy function `vartheta(t)`, and Proposition `piecewiseeta` directly from the TeX source. The current source-status check at the G1024 gate found no correction/withdrawal affecting these interfaces.
- James Maynard, *Primes in Arithmetic Progressions to Large Moduli II: Well-Factorable Estimates*, local primary text
  `outputs/G38/maynard_2006.07088.txt`, SHA-256
  `2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.
  The current record is the published Memoirs AMS version; no correction affecting the triply well-factorable interface was found at the G1024 gate.
- Kaisa Matomaki and Sebastian Zuniga Alterman, local primary text
  `outputs/G128/matomaki_zuniga_2405.19063.txt`, SHA-256
  `17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.
  This supplies a primary statement of the standard linear-sieve differential system and, on `2<=u<=4`,
  \[
  f(u)/(2e^\gamma)=\log(u-1)/u.
  \]
- Runbo Li, published 2026 fixed-target Goldbach `P_2` theorem, local published PDF
  `outputs/G806/sources/li_2026_published.pdf`, SHA-256
  `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.
  The current publication listing remained live at the G1024 gate and no correction/retraction affecting the `1.9728` theorem was found.

### Explicitly not used as theorem evidence

- G962's final theorem statement is not assumed.
- `synthesis/PARENT_ROUTE_427_candidate_third_Buchstab_1p75105467531.md` is candidate status, not a promoted theorem input.
- No finite computation is used as a substitute for an infinite analytic statement; interval computation below only certifies explicit constants and signs after the analytic reductions are fixed.

---

## 2. Source-shrunk third-prime box

Take the rational box

\[
\mathcal B=\left\{(s,v,w):
\frac{223}{2000}\le s\le\frac9{80},\quad
\frac{997}{10000}\le v\le\frac{1001}{10000},\quad
\frac{947}{10000}\le w\le\frac{951}{10000}
\right\}.
\]

Here the exposed primes satisfy

\[
\ell\asymp x^s,\qquad p\asymp x^v,\qquad q\asymp x^w,\qquad \ell>p>q.
\]

The exact ordering margins are

\[
s_0-\frac19=\frac7{18000},\qquad
s_0-v_1=\frac{57}{5000},\qquad
v_0-w_1=\frac{23}{5000}.
\]

With the Lichtman balance point

\[
\mu=\frac{25}{128},
\]

we have

\[
\mu-(v_1+w_1)=\frac9{80000}>0,
\]

while

\[
s_0+v_0-\mu=\frac{1271}{80000}>0.
\]

Thus `v+w` remains on the increasing branch of the anatomy function whereas `s+v` has crossed the balance point.

For `theta=7/32` and residue exponent `alpha=1`, Lichtman's source anatomy is

\[
\vartheta(t)=
\min\left\{
\frac{1+t}{2},
\frac{32-34t}{39},
\frac{57}{64}-\frac32t
\right\}.
\]

---

## 3. Complete primary-source factor-assignment check

It is not sufficient to compare only the `3^3=27` raw assignments of the three exposed primes to `Q_1,Q_2,Q_3`; Lichtman's Proposition `piecewiseeta` also contains greedy `w` terms and gated nonconsecutive-pair terms.

For ordered `t_1=s,t_2=v,t_3=w`, the complete source formula on this branch is

\[
\begin{aligned}
\vartheta(s,v,w)=\max\{&
\vartheta(s),\vartheta(v),\vartheta(s+v),\vartheta(s+v+w),\\
&w(s,v,w),w(s,w,v),\\
&\psi(\vartheta(s+w),s+2v+w),\\
&\psi(\vartheta(v+w),2s+v+w)
\},
\end{aligned}
\]

where `psi(X,Y)=X` if `X>=Y` and `0` otherwise, and

\[
w(t_1,t_2,t_3)=
\psi\left(
\min\left\{
\frac{66-34t_3}{107},
\frac{153}{256}-\frac{3t_3}{8},
1-2t_2
\right\},
\frac{1+t_1}{2}
\right).
\]

Exact rational checking of all eight corners of `B` gives the unique winner

\[
\boxed{
\psi(\vartheta(v+w),2s+v+w)=\vartheta(v+w),
}
\]

with gap to every other source term at least

\[
\boxed{\frac{127}{8000}}.
\]

The source interpretation is `Q_2=pq`, with the larger exposed prime `ell` placed in `Q_1` or `Q_3` according to the source's two complementary subranges.

This verifies the full source formula, not just a raw-subset heuristic.

---

## 4. Literal epsilon shrink

Lichtman's distribution proposition has strict `epsilon` losses. Fix

\[
\varepsilon=10^{-10}
\]

and use the source-shrunk level

\[
\boxed{\vartheta_*(t)=\vartheta(t)-20\varepsilon.}
\]

Writing the distinguished `Q_2` exponent as `B=t`, the isolated medium factor exponent as `nu`, and total source level as

\[
\Theta=\vartheta(t)-20\varepsilon,
\]

choose total block exponents

\[
A=\nu-2\varepsilon,\qquad
C=\Theta-t-\nu+2\varepsilon.
\]

Direct substitution into the literal `MainProp` inequalities leaves positive source reserves; the three nontrivial recorded reserves are

\[
28\varepsilon,\qquad22\varepsilon,\qquad\frac{247}{8}\varepsilon.
\]

The principal winner gap `127/8000` is vastly larger than the fixed shrink, so no source branch changes.

Define

\[
\Theta_2^*=\vartheta(s+v)-20\varepsilon,
\qquad
\Theta_3^*=\vartheta(v+w)-20\varepsilon.
\]

---

## 5. Old level first covers every physical third prime

A favorable third-layer replacement cannot be inserted before the old second-layer upper coefficient has been reconstructed on the complete physical third-prime family.

With the old two-exposed level put `ell p` into `Q_2`. A third prime with exponent `0<w<v` can be assigned to `Q_1` or `Q_3` provided

\[
\Theta_2^*>s+v+2w.
\]

It suffices to check the stronger endpoint `w=v`. Exact rational arithmetic gives

\[
\vartheta(s+v)-(s+3v)\ge\frac{6357}{40000},
\]

hence after the literal shrink

\[
\boxed{
\Theta_2^*-(s+3v)
\ge\frac{79462499}{500000000}>0.
}
\]

Therefore the old source-shrunk level controls **every** physical third prime before the new box is improved. This is the sign-safety firewall.

The no-medium fallback also has fixed room:

\[
\frac23-\max_{\mathcal B}\vartheta(v+w)=\frac{259}{3750}>0.
\]

---

## 6. Stronger third-prime level

On `B`, put `pq` into `Q_2` and use

\[
\Theta_3^*=\vartheta(v+w)-20\varepsilon.
\]

The source gate is

\[
\Theta_3^*>2s+v+w.
\]

The principal margin is `887/5000`, and after shrink

\[
\boxed{
\Theta_3^*-(2s+v+w)
\ge\frac{88699999}{500000000}>0.
}
\]

The source-shrunk gain is independent of the common shrink:

\[
\boxed{
\Theta_3^*-\Theta_2^*
=\vartheta(v+w)-\vartheta(s+v)
\ge\frac{187}{8000}>0.
}
\]

Thus the third exposed prime supplies a genuine fixed source-legal level increase.

---

## 7. Moving-cutoff freeze

The physical third cutoff is running: one needs `S(A_{ell p q},q)`. Freeze the physical third prime into short multiplicative packets

\[
Y<q\le Y(1+\eta_B),\qquad \eta_B=(\log x)^{-B}.
\]

For a positive third-layer set,

\[
S(\mathcal A_{\ell p q},q)
=
S(\mathcal A_{\ell p q},Y)
-
\sum_{Y\le r<q}S(\mathcal A_{\ell p q r},r).
\]

Because the left side needs a **lower** bound, the frozen first term is lower-sieved and the positive error sum is upper-bounded. This is the unfavorable direction and preserves the physical sign.

After dropping residual conditions only for this upper error estimate, the packet loss has shape

\[
E_{\mathrm{freeze},3}
\ll
\eta_B x+\eta_B x^{s+v+2w+o(1)}.
\]

On `B`,

\[
\boxed{s+v+2w\le\frac{1007}{2500}<1.}
\]

Hence for every fixed `A`, sufficiently large packet exponent `B` gives

\[
E_{\mathrm{freeze},3}\ll_A x(\log x)^{-A}.
\]

For completeness, the analogous second moving-cutoff `+1` exponent obeys

\[
s+2v\le\frac{3127}{10000}<1.
\]

Thus no moving-cutoff error contributes to the fixed main coefficient.

---

## 8. Exact physical sign chronology and one-count

Let `S_{ell p}` denote the positive second Buchstab layer. The bad-semiprime upper-bound chronology is

\[
\boxed{-S_\ell+S_{\ell p}-S_{\ell p q}.}
\]

The old `Theta_2^*` lower terms first reassemble the old second-layer upper linear-sieve coefficient for **all** physical `q`. Only then, on the disjoint box `B`, the larger `Theta_3^*` lower level is inserted. Since `S_{ell p q}` is subtracted, increasing its lower bound decreases the final bad upper coefficient.

No Mobius, Heath--Brown, spectral/kappa, or root-number sign is reused after an absolute discrepancy norm. The gain uses only the still-live physical Buchstab sign displayed above.

After freezing the third cutoff, the residual sieve weight is supported on primes `<Y<q`. Every source modulus therefore has

\[
\ell p q d,\qquad P^+(d)<q<p<\ell.
\]

The largest three prime factors uniquely recover `ell,p,q`; consequently

\[
(\ell,p,q,d)\mapsto \ell p qd
\]

is injective. There is no factor `2`, `3`, or `3!`.

---

## 9. Disjointness from the promoted two-Buchstab core

The promoted G960 retained two-prime core lies under the wall

\[
v\le \mu-s.
\]

The G1024 box starts strictly above this wall:

\[
\boxed{
v_0+s_0-\mu=\frac{1271}{80000}>0.
}
\]

Thus the G960 retained physical core and the G1024 third-prime box are disjoint. Their safe savings may be added without priority conventions or double counting.

The intermediate two-exposed improvement on the G1024 branch is nonnegative, but G1024 takes no new numerical credit for it; this keeps the final subtraction conservative.

---

## 10. Third-layer sieve coefficient

Normalize the standard lower linear-sieve function by

\[
h(u)=\frac{f(u)}{2e^\gamma}.
\]

On `2<u<=4`, the primary linear-sieve formula gives

\[
\boxed{h(u)=\frac{\log(u-1)}u.}
\]

Its derivative is

\[
h'(u)=\frac{u/(u-1)-\log(u-1)}{u^2}.
\]

Putting `t=u-1 in (1,3]`, the numerator is

\[
1+\frac1t-\log t.
\]

This is decreasing in `t` and at `t=3` equals `4/3-log 3>0`; hence `h` is strictly increasing on `[2,4]`.

Define

\[
u_0=\frac{\Theta_2^*-s-v-w}{w},
\qquad
u_1=\frac{\Theta_3^*-s-v-w}{w}.
\]

Exact corner arithmetic gives

\[
2<\frac{132012499}{47550000}
\le u_0\le
\frac{133962499}{47350000}
<
\frac{144949999}{47550000}
\le u_1\le
\frac{145649999}{47350000}<4.
\]

Therefore `h(u_1)-h(u_0)` is uniformly positive.

The source-shrunk outer weight at the first exposed prime is

\[
W_\varepsilon(s)
=
\log\frac{1+s-40\varepsilon}{1-s+40\varepsilon}.
\]

A monotone lower envelope of the third-layer correction is

\[
E_{3,\mathcal B}\ge
4\int_{s_0}^{s_1}W_\varepsilon(s)\frac{ds}{s}
\int_{v_0}^{v_1}\frac{dv}{v}
\int_{w_0}^{w_1}\frac{h(u_1)-h(u_0)}{w^2}\,dw.
\]

`CHECKER.py` uses exact rational arithmetic for all source/support margins and outward `mpmath.iv` arithmetic only for these elementary logarithms. It certifies

\[
E_{3,\mathcal B}\in[
3.0973591954777532721746525998704265939875378741979176391268810937209819,\
3.0973591954777532721746525998704265939875378741979176391268810937210745
]\times10^{-8}.
\]

Hence the strict downward rational truncation

\[
\boxed{
S_3:=\frac{3097359195477}{10^{20}}
=3.097359195477\times10^{-8}
}
\]

is safe.

---

## 11. Safe two-plus-three subtraction

Frozen promoted G960 supplies a two-Buchstab saving strictly exceeding

\[
1.0247342540627665\times10^{-5}.
\]

G1024 deliberately takes the smaller rational constant

\[
\boxed{
S_2:=\frac{25618356351569}{2500000000000000000}
=1.02473425406276\times10^{-5}.
}
\]

By the exact disjointness in Section 9,

\[
\boxed{
S_2+S_3
=
\frac{1027831613258237}{10^{20}}
=1.027831613258237\times10^{-5}.
}
\]

No overlap correction is necessary.

---

## 12. Independent Route417 interval sign at the target

The final coefficient sign is evaluated with frozen G959's independent Route417 interval engine, **not** with G962's root output.

At

\[
\boxed{a_0=1.75105467531}
\]

the old repaired Route417 excess over the Li coefficient is certified as

\[
K_{417}(a_0)-1.9728
\in
[
0.0000102782736166089817096740052399617299386699001664693989931254995410073278,
\]
\[
0.0000102782736465106603552660456583950219686807193138675577769618532687015033
].
\]

Subtracting only the safe disjoint constants gives

\[
K_{417}(a_0)-S_2-S_3-1.9728
\in
[
-4.2515973388290325994760038270061330099833530601006874500458992672232034,
\]
\[
-4.2486071709644733954341604978031319280686132442223038146731298496718560
]\times10^{-11}.
\]

Therefore

\[
\boxed{
1.9728-[K_{417}(a_0)-S_2-S_3]
>4.2486071709\times10^{-11}.
}
\]

The support conditions remain strictly interior at the target. In particular,

\[
\frac1{a_0}<\frac{29}{50},
\qquad
\frac2{a_0}-1>\frac{147}{1280},
\qquad
a_0<\frac{160}{89},
\]

with positive rational margins recorded by `CHECKER.out`.

The coefficient gap is tiny but fixed independently of `N`; this is sufficient once every analytic error is `o(1)` on the normalized coefficient scale.

---

## 13. Deweighting and fixed-target survivor cleanup

The distribution theorem is used only through absolute discrepancy estimates after the relevant analytic signs have been spent. Frozen G854 proves the required AP-specific cleanup without resurrecting any sign.

### Proper analytic prime powers

After the two-dimensional Abel/partial-summation step, replacing `Lambda/log` weights by genuine prime indicators introduces only terms with at least one **proper** prime power. Their total contribution, including the separately treated equality `uv=N`, is

\[
o_A(N(\log N)^{-A})
\]

for every fixed `A` after the fixed-polylogarithmic restoration family is summed.

This does not remove the physical semiprime square `r=q`: when both analytic variables are genuine primes, the square complement is retained and counted once.

### Integer `1` endpoints

The imported `P_2` count may contain `N-P=1`; removing it costs at most one representation. The terminal value `N-rq=1` also costs `O(1)` under the canonical orientation `r<=q`.

### Composite terminal survivors

Because the terminal sieve omits primes dividing the fixed target `N`, a positive composite `m=N-rq` surviving the terminal sieve must have its least prime factor dividing `N`. That prime also divides `rq`, hence it is `r` or `q`. Thus every false composite survivor lies in

\[
\boxed{\{r\mid N\}\cup\{q\mid N\}.}
\]

Frozen G854 bounds these exceptional fixed-target pairs by a power-smaller quantity, hence by `o_A(N log^{-A} N)` for each fixed `A` on the transferred range.

No target average is used in any of these cleanup statements.

---

## 14. Singular-series normalization and Li comparison

Let

\[
C(N)=
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}.
\]

The second product is at least `1`, so `C(N)` is bounded below uniformly by the positive twin-prime Euler product. Consequently every `o(N/log^2 N)` error above is also

\[
o\left(C(N)N/\log^2N\right).
\]

Runbo Li's published fixed-target theorem gives, for every sufficiently large even `N`,

\[
\boxed{
D_{1,2}(N)\ge \frac{1233}{625}C(N)\frac{N}{(\log N)^2}
=1.9728\,C(N)\frac{N}{(\log N)^2}.
}
\]

The `P_2` convention counts at most two prime factors with multiplicity; prime squares are included.

Remove the possible `N-P=1` endpoint and define

\[
D^*_{1,2}(N)=
\#\{P<N:P\in\mathbb P,\ 2\le N-P,\ \Omega(N-P)\le2\}.
\]

Then

\[
D^*_{1,2}(N)\ge D_{1,2}(N)-1.
\]

For `1<a<2`, define the once-counted bad semiprime population

\[
B_a(N)=\#\{(P,r,q):N=P+rq,\ P,r,q\in\mathbb P,\ r\le q,\ r>q^{a-1}\}.
\]

Every composite `P_2` complement has the unique canonical factorization `r<=q`; a square has `r=q` and is counted exactly once. Prime complements correspond to `r=1` and are automatically good. Hence

\[
\boxed{B_a(N)<D^*_{1,2}(N)\Longrightarrow \text{Proposition }(1+a).}
\]

There is no ordered/unordered conversion and no hidden factor `2`.

---

## 15. Strict end-to-end subtraction at `a_0`

The preceding source, sign, one-count and cleanup analysis gives

\[
B_{a_0}(N)
\le
\left(K_{417}(a_0)-S_2-S_3+o(1)\right)
C(N)\frac{N}{\log^2N}.
\]

Section 12 proves the main coefficient is below `1.9728` by more than

\[
\delta_0=4.2486\times10^{-11}.
\]

Because `delta_0` is a fixed positive constant, choose all source shrink, packet, endpoint and compact-support parameters as above and then take the fixed adversarial target `N` sufficiently large that the total normalized `o(1)` upper error is below `delta_0/3`. The `O(1)` endpoint is also below another `delta_0/3` main-scale unit for sufficiently large `N`. Therefore

\[
B_{a_0}(N)
<
\frac{1233}{625}C(N)\frac{N}{\log^2N}-1
\le
D^*_{1,2}(N).
\]

The one-count implication gives

\[
\boxed{
N=P+rq,\qquad P,q\in\mathbb P,\quad r=1\text{ or prime},\quad
r\le q^{0.75105467531}.
}
\]

This conclusion is pointwise in the fixed target `N`.

---

## 16. Sign and chronology ledger

1. **Distribution discrepancies.** Lichtman/Maynard inputs are used through discrepancy estimates. Once an absolute discrepancy norm is taken, no Mobius, Heath--Brown, spectral, kappa or root-number sign from inside that estimate is reused.
2. **Old third-prime reconstruction.** The old source-shrunk `Theta_2^*` level is proved to cover every physical third prime before any favorable-box replacement is inserted.
3. **Physical Buchstab sign.** The only favorable live sign used by the third improvement is the physical chronology `-S_ell + S_{ell p} - S_{ell p q}`.
4. **Moving cutoff.** Freezing `q` carries the packet error in the unfavorable direction: lower-bound frozen main term, upper-bound positive correction.
5. **One-count.** `P^+(d)<q<p<ell` makes `(ell,p,q,d)->ell p q d` injective. No factorial multiplicity is introduced.
6. **Two-/three-prime overlap.** The promoted G960 core and G1024 box are exactly disjoint by the `1271/80000` gap, so `S_2+S_3` is not double counted.
7. **Deweighting.** Proper analytic prime powers are removed only after reaching an absolute discrepancy budget; the physical square semiprime `r=q` remains.
8. **Terminal cleanup.** False composite survivors are deleted as a positive error set before identifying the terminal sieve with the prime-complement count; they are not subtracted again later.
9. **Target discipline.** Every statement is for one fixed sufficiently large even `N`; no target averaging is invoked.

---

## 17. Reproducibility

Files under `outputs/G1024`:

- `CHECKER.py` — exact source geometry plus outward interval certificate for the third saving and final target sign;
- `CHECKER.out` — recorded successful run;
- `RESULT.md` — this self-contained theorem audit;
- `TRACE.md` — chronological evidence/actions ledger;
- `RESULT.sha256` — generated only after the final result is frozen.

The checker terminates with

```text
G1024_DIAGNOSTICS_PASS
finite/interval computations certify constants only; infinite theorem uses analytic source and cleanup arguments
```

No Lean/lake command is used. No push is performed. G1024 writes only under `outputs/G1024` (apart from LWS durable-control metadata in the separate supervisor repository).

---

## Parent-facing conclusion

**G1024 PASS.** The `a=1.75105467531` endpoint survives an independent end-to-end gate that does not assume G962's final theorem statement. The full Lichtman three-prime source formula selects the `Q_2=pq` action on the rational box with gap `127/8000`; literal `20 epsilon` source shrink retains fixed room; the old level first covers every third prime; the physical signs remain `-,+,-`; the running cutoff freezes with arbitrary logarithmic saving; and exact largest-prime support gives one-count. The box is disjoint from the promoted G960 two-Buchstab core. A rigorous lower envelope gives `S3=3.097359195477e-8`; combined with the safe G960 subtraction, frozen G959's independent Route417 engine certifies the repaired bad coefficient at `a=1.75105467531` lies below Runbo Li's published `1.9728` coefficient by more than `4.2486e-11`. Proper-prime-power deweighting, terminal survivors, integer endpoints, singular-series normalization and the canonical semiprime count all remain `o(main)` or exact and therefore fit inside the fixed gap for sufficiently large fixed `N`.

\[
\boxed{\textbf{Proposition }(1+1.75105467531)\textbf{ passes the G1024 gate.}}
\]

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]
