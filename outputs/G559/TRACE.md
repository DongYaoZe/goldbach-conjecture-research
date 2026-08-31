# G559 TRACE — hostile source/ledger audit of G551 fixed-small-m M2 top-frequency reduction

Date: 2026-08-31
Logical session: `s_d9c52462f5f972bc8cbd03be`
Durable child actually registered by Wave22: `goldbach-g559-260831`.

## 0. Protocol / registration / independence

Task: `tasks/G559.md`.

The old project template suggested `goldbach-g559-260830`, but that ID has no dispatch. Registry inspection showed the existing Wave22 child is `goldbach-g559-260831` under parent `goldbach-wave22-260831`; the current session was bound to that existing child. No duplicate dispatch was created.

G559 is explicitly **nonblind**. I therefore read G551 RESULT/TRACE as required, together with the exact projector ancestry and current source guardrails. No sibling beyond the assigned nonblind target was used as an independent substitute proof.

Read/audited:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G559.md`;
- `tasks/G551.md`;
- `outputs/G551/RESULT.md`, SHA-256 `c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22`;
- `outputs/G551/TRACE.md`, SHA-256 `36798295a5b73c2fd23e03e9ee8380a94aed74f5452d39c8ee6db8819d52f911`;
- G517/G535 hostile-certified proper-projector algebra;
- Parent Routes 237 and 239;
- Parent Route132 withdrawn-DRZ guardrail;
- current arXiv/ADS metadata for arXiv:2601.00292 only to check the theorem-status issue.

No Lean/lake. No push. Fixed adversarial even `N` throughout; no target/shift averaging.

## 1. Starting fixed-m component and exact primitive support

G551 starts from the hostile-certified proper-projector coordinate at fixed squarefree `m0>1`:

\[
\mathfrak C_{m_0}
=
\sum_{d\asymp D}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{d,h}(u)
 e_d\!\left(Nh\overline{m_0u}\right),
\quad D=Q/m_0,
\]

with balanced M2 scales

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad U=P^2=QH,
\qquad 4/7<\beta<7/12.
\]

On the retained primitive-numerator layer the inherited support is

\[
(Nh,dm_0)=1,
\qquad (m_0u,d)=1.
\]

In particular

\[
(N,m_0)=1,\quad (N,d)=1,\quad (h,d)=1.
\]

This stronger coprimality has two consequences later: the exact divisor-switching resonance is actually impossible for every admissible fixed `m0`, and the dual zero mode is exactly absent.

## 2. Exact gcd-layer expansion and sign ledger

Retain `(h,d)=1` by Möbius inclusion-exclusion:

\[
1_{(h,d)=1}=\sum_{c\mid(h,d)}\mu(c).
\]

Write

\[
d=cd',\qquad h=ct.
\]

Because `d` is squarefree, `(c,d')=1` and

\[
\mu(d)\mu(c)=\mu(cd')\mu(c)=\mu(d').
\]

Thus the exact `c`-layer coefficient is `mu(d')`; there is no extra fixed-power family loss hidden in the gcd expansion.

The reciprocal phase descends exactly:

\[
e_{cd'}\!\left(Nct\overline{m_0u}\right)
=e_{d'}\!\left(Nt\overline{m_0u}\right).
\]

The material-frequency length becomes

\[
T_c=H/c,
\]

while

\[
d'\asymp D/c.
\]

The physical constraints imply `c\ll H` (indeed `c|h` with `h\asymp H`). Since `D/H=K` is a positive power tending to infinity, this also gives

\[
d'\gg D/H=K\to\infty.
\]

Hence the `d'=1` layer mentioned by G551 is not merely lower-dimensional; it is absent in the actual M2 support for large `N`.

## 3. h-Poisson normalization

For a smooth Route125 material-frequency localizer, Poisson in `t` gives schematically

\[
\sum_t V_{c,d',u}(t/T_c)e_{d'}(At)
=T_c
\sum_{k\equiv \pm A\ (d')}
\widehat V_{c,d',u}(k/K),
\]

where the sign depends only on the Fourier convention and

\[
A=N\overline{m_0u}\pmod{d'}.
\]

The effective dual scale is

\[
\boxed{
K=\frac{d'}{T_c}
=\frac{D/c}{H/c}
=\frac DH
\asymp\frac QH,
}
\]

independent of `c`. The Poisson amplitude is exactly

\[
\boxed{H/c}.
\]

Thus G551's central normalization is correct.

The congruence is equivalently

\[
\boxed{d'\mid N\mp m_0ku.}
\]

The sign is immaterial for every size/count argument below. Both prime factors remain explicit in `u=p1p2` until an optional theorem interface.

Smooth Fourier decay allows truncation at

\[
|k|\le K(\log N)^{C(A)}
\]

with arbitrary-log tail error. It does **not** localize the transform to a single constant-ratio dyadic block around `K`.

## 4. Zero frequency: PASS, stronger than G551 wording

For `k=0`, the Poisson congruence would require

\[
d'\mid N.
\]

But `(N,d')=1` and, from Section 2, `d'>1` throughout the actual support. Hence

\[
\boxed{k=0\text{ is exactly absent on every admissible gcd layer}.}
\]

No `d'=1` residue remains to be budgeted.

## 5. Exact resonance: REPAIR, stronger deletion

G551 treats

\[
N-m_0ku=0
\]

as a power-small resonance and notes it is empty for `m0=3,N=2^j`.

But on the primitive-numerator layer we already have `(N,m0)=1`. Equality would force `m0|N`, impossible for every admissible fixed `m0>1`. Therefore

\[
\boxed{N\mp m_0ku=0\text{ is exactly impossible on the retained layer}.}
\]

The special hostile family `m0=3,N=2^j` is a clean example, not the only case.

## 6. The `U/d'+1` incidence count: PASS

For a soluble nonzero tuple, the congruence

\[
k\equiv \pm N\overline{m_0u}\pmod{d'}
\]

implies `(k,d')=1`. Hence fixing `(d',k)` places `u` in one reduced residue class modulo `d'`:

\[
u\equiv \pm N(m_0k)^{-1}\pmod{d'}.
\]

Enlarging semiprimes to all integers is legal under absolute values, so

\[
\#\{u\asymp U:u\equiv b\pmod{d'}\}
\ll U/d'+1.
\]

Since `U=QH` and `d'\asymp D/c=Q/(m0c)`,

\[
U/d'\asymp_{m_0}cH.
\]

Thus G551's

\[
U/d'+1\ll_{m_0}cH+1
\]

is correct.

## 7. Restoration of the H/c amplitude and all c layers: PASS

For `|k|\le K_0`, one `c`-layer is bounded by

\[
\frac Hc\cdot\frac Dc\cdot K_0\cdot(O_{m_0}(cH)+1).
\]

At `K_0=K=D/H`, the main term is

\[
O_{m_0}(D^2H/c),
\]

and the `+1` term is

\[
O(D^2/c^2)=O(Q^2H\,H^{-1})
\]

after fixed-`m0` normalization, hence power-smaller.

Summing **individual c values** gives the harmonic cost

\[
\sum_{c\ll H}\frac1c\ll\log H.
\]

Therefore

\[
\mathfrak C_{m_0}
\ll_{m_0}Q^2H(\log N)^{O(1)}
\]

is the correct absolute critical scale. The c family is not missing from the count.

Important theorem-statement guardrail: every dyadic `c`-scale can still be critical under absolute counting. A successor theorem written only for the displayed `c=1`, `d\asymp D` incidence is not literally sufficient unless the full `c` family is explicitly included or separately reduced.

## 8. Lower-frequency estimate: PASS, but localization wording must be repaired

Keeping `K_0` symbolic gives

\[
\mathfrak C_{m_0}(|k|\le K_0)
\ll
Q^2H\frac{K_0}{K}(\log N)^C.
\]

Thus:

- if `K_0\le KN^{-eta}`, the contribution is fixed-power negligible;
- more generally, for any requested `A`, choosing `B>A+C` makes
  \[
  K_0\le K(\log N)^{-B}
  \]
  arbitrary-log negligible.

But this does **not** prove that the remaining frequency is literally one dyadic block

\[
k\asymp K
\]

in the usual constant-ratio sense. Frequencies such as

\[
K/(\log N)^B,\qquad K\exp(-\sqrt{\log N}),
\]

are not removed by the fixed-power statement, and for a given arbitrary-log accuracy one retains a polylogarithmic collar. Together with the upper smooth truncation, the correct invariant statement is

\[
\boxed{|k|=K\,N^{o(1)}}
\]

or, at requested log accuracy,

\[
\boxed{K(\log N)^{-B(A)}\lesssim |k|\lesssim K(\log N)^{C(A)}}.
\]

Therefore G551/Route239's wording “only `k\asymp Q/H` remains” is a **REPAIR**, not a literal PASS. The structural reduction remains genuine; the live set is a near-top subpower/polylog collar rather than a single constant-width dyadic band.

## 9. Principal character: G551's vanishing argument is invalid, but the mode is power-small

G551 says the principal `k` sum vanishes because the complete smooth Fourier coefficients have zero mean:

\[
\sum_{k\in\mathbb Z}\widehat V(k/K)=0
\]

for a dyadic physical packet.

This cannot be applied directly after multiplicative character detection. The principal character modulo `d'` is

\[
\chi_0(k)=1_{(k,d')=1},
\]

so its `k` sum is

\[
S_0(d')=
\sum_{(k,d')=1}\widehat V(k/K),
\]

not the unrestricted full mean.

Use Möbius inversion:

\[
S_0(d')=
\sum_{r|d'}\mu(r)
\sum_j\widehat V(rj/K).
\]

Poisson inversion on the inner sum gives

\[
\sum_j\widehat V(rj/K)
=\frac Kr\sum_n V(nK/r).
\]

Because `V` is supported away from zero, this vanishes unless `r\gg K`; for contributing `r`, the number of `n` is `O(r/K)` and the factor `K/r` cancels it. Hence uniformly

\[
\boxed{S_0(d')\ll \tau(d')(\log N)^{O(1)}=N^{o(1)}.}
\]

Restoring the principal-character family absolutely gives at most

\[
\ll QH^2N^{o(1)},
\]

whose ratio to `Q^2H` is

\[
H/Q=N^{\beta-1},
\]

between `N^{-3/7}` and `N^{-5/12}` on M2. Thus the principal mode is safely power-small, but **not because it vanishes identically**.

This is a proof repair with no change to the final obstruction.

## 10. Character interpretation and conductor-square ledger

On the main `c=1` layer,

\[
K=D/H,\qquad P^2=QH,
\]
so exactly

\[
\boxed{KP^2=DQ=m_0D^2\asymp_{m_0}D^2.}
\]

Thus G551's main-layer statement “conductor-square product length” is correct for fixed `m0`.

For a general gcd layer, however, the actual character modulus is

\[
d'\asymp D/c,
\]

while `K` and `P` are unchanged, hence

\[
\boxed{KP^2=m_0c^2(d')^2.}
\]

So the phrase `KP^2\asymp D^2` is a **main-layer shadow only**. The `c>1` layers are not independent conductor-square copies; they must be retained with their `H/c` amplitude and joint c-ledger. This matches G551's qualitative warning, but the corrected successor theorem should display the c-family explicitly.

Also, the factorized character form `K_chi P_{1,chi}P_{2,chi}` is schematic unless the post-Poisson smooth weights have first been legally tensor-separated; the length identity itself does not require such separation.

## 11. Mandatory hostile face m0=3, N=2^j

For `m0=3`, `N=2^j`, the retained primitive support is legal because `(N,3)=1`.

On the prime-conductor slice `d=p\asymp D`:

- `mu(d)=-1` is constant;
- since `p\gg H`, the gcd expansion has only `c=1` (`c=p` cannot divide `h\asymp H`);
- zero dual frequency is impossible;
- exact resonance is impossible;
- the live incidence is
  \[
  p\mid 2^j\mp3kp_1p_2
  \]
  with `k` in the near-top collar `K N^{o(1)}`.

Thus the mandatory hostile face genuinely survives G551's algebraic reductions and does not acquire a hidden modulus-sign cancellation.

## 12. Current theorem-comparison audit needed for the verdict

The structural localization above is algebraic/counting and does not depend on any 2025--26 theorem. Most of G551's no-attachment comparisons are therefore not needed to validate the reduction.

One current-source issue must be corrected: G551 Section 6.4 treats Dong--Robles--Zeindler arXiv:2601.00292 as a usable improved bilinear theorem and computes a deficit from its advertised `1/12` saving. Parent Route132 already forbids this import: the arXiv record/metadata states that a missed `L^2` factor changes `L^5` to `L^7`, so the argument no longer yields the claimed improved bound. I independently checked current metadata on 2026-08-31 and found the same erratum note.

Therefore the DRZ numerical comparison must be removed from the valid theorem ledger. This does **not** weaken G551's no-deletion verdict; it removes an invalid candidate theorem that G551 was already finding insufficient.

No positive theorem attachment is needed for the G559 verdict.

## 13. Corrected weakest theorem target

The exact post-Poisson object is a full gcd-layer family. For each requested `A`, after deleting the lower-frequency range by the proven count and truncating the smooth upper tail, it suffices to prove arbitrary-log saving on

\[
K(\log N)^{-B(A)}\lesssim |k|\lesssim K(\log N)^{C(A)}
\]

uniformly over

\[
c\ll H,\qquad d'\asymp D/c.
\]

A literal sufficient form is

\[
\sum_{c\ll H}\frac Hc
\sum_{d'\asymp D/c}^{sf}\mu(d')
\sum_{p_1,p_2\asymp P}
\sum_{\substack{k\text{ in collar}\\d'|N\mp m_0kp_1p_2}}
\alpha_{c,d',k,p_1,p_2}
\ll_{A,m_0}Q^2H(\log N)^{-A},
\]

with the exact inherited coprimalities and smooth norms.

Equivalently, one may seek a signed same-character covariance theorem on the main layer, but that does not by itself discharge all `c>1` descendants.

## 14. Hostile verdict

Classification of G551 claims:

- fixed-m starting proper-projector coordinate: **PASS**;
- gcd expansion/sign `mu(d)mu(c)=mu(d')`: **PASS / made explicit**;
- Poisson amplitude `H/c`: **PASS**;
- dual length `K=D/H` independent of c: **PASS**;
- incidence `d'|N\mp m0ku`: **PASS**;
- zero dual frequency: **PASS, stronger exact absence**;
- exact resonance power-small: **REPAIR to exact absence on primitive support**;
- `U/d'+1`: **PASS**;
- full c-layer absolute count: **PASS**;
- low-frequency factor `K0/K`: **PASS**;
- “only k~K remains”: **REPAIR to `k=K N^{o(1)}` / polylog collar**;
- principal character vanishes: **FAIL as stated; repaired to power-small**;
- main c=1 `KP^2~D^2`: **PASS**;
- same identity on every c layer: **NO; `KP^2~c^2(d')^2`**;
- G551 DRZ current-theorem comparison: **WITHDRAW / unusable source**;
- whole fixed `m0=3` deletion: **NO / OPEN**;
- primitive M2: **OPEN**;
- Goldbach: **OPEN**.

Overall verdict: **REPAIR/PASS**. The core h-Poisson normalization, incidence count, and fixed-small-m structural narrowing survive hostile audit. The parent-facing statement must replace a literal top dyadic band by a near-top subpower/polylog collar, replace the false principal-vanishing proof by the unit-restricted power-small estimate, strengthen resonance to exact absence, and remove DRZ v1 from the theorem ledger.

## Final artifact integrity

- RESULT SHA-256: `df0f251948f6505a2e79127b1f90a808716574b9da612005de7e8b47e6fcc06b`
- RESULT.sha256 written: PASS.
- RESULT frozen read-only after hashing.
- Pre-freeze git diff --check: PASS.
- Secret scan: PASS, no findings.
- Durable child id corrected/bound as `goldbach-g559-260831`.
