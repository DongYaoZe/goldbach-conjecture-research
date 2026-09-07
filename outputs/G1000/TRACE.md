# G1000 TRACE — quarter-power endpoint for matched exceptional k

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N`
Durable logical session: `s_8d7f0bd8c497630070480130`
Durable software task: `goldbach-g1000-260901`
Write boundary: only `outputs/G1000/`

No target averaging. No Lean/lake. No push. Physical one-count and sign chronology are preserved. The factor-side Möbius sign used in the exceptional pole is not reused; the only live one-dimensional cancellation sign in the G940 factor cell is `chi_*(k)`, and once a character-sum estimate is applied it is not spent again.

## T00 — task and dependency gate

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G1000.md`. G1000 is not STRICT BLIND.

Frozen/hash-valid positive inputs:

- `outputs/G940/RESULT.md`, SHA-256 `819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6`;
- `outputs/G939/RESULT.md`, SHA-256 `832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364`;
- `outputs/G882/RESULT.md`, SHA-256 `d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311`.

All three are read-only and match their sidecars.

G940 proves arbitrary-log deletion for every fixed `eta>0` when

\[
K\ge q_*^{1/4+\eta},
\]

and leaves the exact quarter-power endpoint open.

## T01 — exact physical endpoint object

On the repaired G939/G940 matched actual-conductor corridor, after the residue-band chronology repair and full Fourier-line reconstruction, a legal dyadic factor cell is a literal physical `k\asymp K` sum

\[
S_A(K;m):=
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right),
\tag{T01.1}
\]

where `m=g_hM_h(v,x)` and

\[
\log\frac{k^2}{m}=\log\frac{k}{E_{\rm phys}}.
\]

The normalized smooth-weight variation is frozen G939 input:

\[
\|A\|_\infty+\int |A'(t)|dt
\ll
K^{-\beta_*}(1+\log K)L^{C_F},
\qquad L:=\log N.
\tag{T01.2}
\]

The same-seminorm absolute envelope is

\[
K^{1-\beta_*}(1+\log K)L^{C_F}.
\tag{T01.3}
\]

A primitive real conductor has the exact factorization proved in G940

\[
q_*=q_2q_o,
\qquad q_2\in\{1,4,8\},
\qquad q_o\text{ odd squarefree},
\tag{T01.4}
\]

and after at most eight 2-adic residue classes the live sign is an ordinary primitive real character `chi_o` modulo `q_o` on consecutive integers.

**Classification:** frozen exact/proved project input.

## T02 — primary Burgess source and the exact fixed-r endpoint defect

Direct primary source retained locally: D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2, SHA-256 `6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`.

The current arXiv record was checked on 2026-09-01: v2, last revised 2012-05-08; no later correction/withdrawal is listed.

For cube-free modulus, fixed integer `r`, and fixed source epsilon, G940 source-legally extracted

\[
\max_{h\le H}|S(M;h)|
\ll_{r,\varepsilon}
H^{1-1/r}
q^{(r+1)/(4r^2)+\varepsilon/(3r)}.
\tag{T02.1}
\]

At the exact quarter-power length `H=q^{1/4}`, divide by the trivial length `H`. The conductor exponent is

\[
-\frac1{4r}+\frac{r+1}{4r^2}
=\boxed{\frac1{4r^2}}.
\tag{T02.2}
\]

Thus even before the positive `q^{\varepsilon/(3r)}` loss,

\[
\frac{|S|}{H}
\ll q^{1/(4r^2)+\varepsilon/(3r)},
\tag{T02.3}
\]

which is supercritical for every fixed `r`.

This is the exact generic Burgess endpoint defect. Taking a larger but still fixed `r` makes the positive exponent smaller, never negative.

**Classification:** primary-source literature + exact algebraic exponent ledger.

## T03 — logarithmic refinements do not change the quarter-power exponent

### Kerr–Shparlinski–Yau

Direct current primary source: Bryce Kerr, Igor E. Shparlinski, Kam Hung Yau, *A refinement of the Burgess bound for character sums*, arXiv:1711.10582v2. Local source `sources/ksy/Burgess.tex`, extracted from the current arXiv source archive.

The current arXiv record was checked on 2026-09-01: v2, last revised 2019-05-07; no correction/withdrawal notice. Their theorem for prime `p`, any integer `r>=2`, and nonprincipal `chi mod p` is

\[
|S(M,H;\chi)|
\ll
H^{1-1/r}p^{(r+1)/(4r^2)}(\log p)^{1/(4r)},
\tag{T03.1}
\]

with an absolute implied constant, under the printed upper-length condition.

At `H=p^{1/4}` the relative bound is

\[
\boxed{
p^{1/(4r^2)}(\log p)^{1/(4r)}
}
\tag{T03.2}
\]

and is not a saving.

### Corrected de la Bretèche–Munsch–Tenenbaum refinement

Direct current primary source: Régis de la Bretèche, Marc Munsch, Gérald Tenenbaum, *Small Gál sums and applications*, arXiv:1906.12203v4. Local source `sources/small_gal/sGs.tex`.

The current arXiv record was checked on 2026-09-01: v4, last revised 2020-07-10. Its Burgess theorem explicitly begins `Let r>=2 be fixed` and, for prime `p`, gives

\[
|S(M,H;\chi)|
\ll
H^{1-1/r}p^{(r+1)/(4r^2)}
(\log p)^{\eta_G/(2r)}(\log_2p)^{3/(2r)},
\tag{T03.3}
\]

where `eta_G≈0.16656`.

The older arXiv:1812.03788 is **not used**: its current arXiv page explicitly says the proof of the upper bound of Theorem 1 contains a mistake and points to arXiv:1906.12203 as the correction.

At exact quarter-power, (T03.3) still contains the same positive factor

\[
p^{1/(4r^2)}
\tag{T03.4}
\]

for every fixed `r`. The improved logarithms cannot change its sign.

**Classification:** current-primary literature audit; no endpoint deletion.

## T04 — modern 2025 source still has the `1/4+kappa` threshold

Direct current primary source: Rena Chu, *Estimates for short character sums evaluated at homogeneous polynomials*, arXiv:2501.12325v2 / J. Lond. Math. Soc. 112 (2025), Paper e70351. Local current v2 TeX is retained under `sources/chu/`.

The arXiv record was checked on 2026-09-01: v2, revised 2025-12-22, aligned with the published version. The paper states that in dimension one it recovers Burgess up to the usual epsilon-type factor, and its main short-box corollary remains nontrivial for side lengths `p^{1/4+kappa}` with fixed `kappa>0`.

A current-literature search through 2026-08-31 found no primary theorem for a fixed real/quadratic character giving pointwise cancellation at exact interval length `q^{1/4}`. Searches targeted quadratic/real characters, exceptional/Siegel-zero characters, exact quarter-power character sums, and logarithmic Burgess refinements. As an additional current check, Ali Alsetri and Xuancheng Shao, *Burgess-type character sum estimates over generalized arithmetic progressions of rank 2*, arXiv:2509.07765, explicitly state in their primary source that the exponent `1/4` for interval Burgess estimates remains state of the art; their own rank-2 GAP theorem likewise assumes size `p^{1/4+epsilon}`. A current source archive is retained under `sources/alsetri_shao/`.

**Classification:** literature comparison/current-status audit, not a positive premise.

## T05 — fixed polylog collars cannot repair the endpoint, even in an optimistic moving-r envelope

Use the prime-modulus KSY shape, because it is more favorable than the generic cube-free source and has no `q^epsilon` loss. Put

\[
Q:=\log p,
\qquad
H=p^{1/4}(\log p)^B.
\]

From (T03.1), the logarithm of the relative bound is

\[
f_B(r)=
\frac{Q}{4r^2}
-\frac{(B-1/4)\log Q}{r}.
\tag{T05.1}
\]

For every fixed `r`, the first term dominates any fixed logarithm and is positive for sufficiently large `p`.

Even if one optimistically allows `r` to vary continuously and ignores every integrality/proof-uniformity issue, when `B>1/4` the minimum is

\[
\boxed{
\min_{r>0} f_B(r)
=-\frac{(B-1/4)^2(\log Q)^2}{Q}
=o(1).
}
\tag{T05.2}
\]

Hence the best formal relative factor is only `exp(-o(1))=1-o(1)`, not even a fixed negative power of `log p`, and certainly not `L^{-A}`.

Equivalently, demanding `f_B(r)<=-A\log Q` leads to the quadratic discriminant

\[
(B-1/4)^2(\log Q)^2-AQ\log Q<0
\tag{T05.3}
\]

for sufficiently large `p`. No real `r` can satisfy it.

Therefore

\[
\boxed{
H=p^{1/4}(\log p)^B
\text{ with fixed }B
\text{ cannot reach a logarithmic endpoint saving through the Burgess exponent family.}
}
\tag{T05.4}
\]

`CHECKER.py` verifies this ledger on representative parameters. Finite diagnostics only.

**Classification:** proved algebraic no-go for the Burgess exponent family.

## T06 — exact optimistic collar scale needed for an `L^{-A}` gain

More generally write

\[
H=p^{1/4}e^u.
\]

For KSY define

\[
W:=u-\frac14\log Q.
\tag{T06.1}
\]

The relative exponent is exactly

\[
f(r)=\frac{Q}{4r^2}-\frac{W}{r}.
\tag{T06.2}
\]

If `W>0`, continuous optimization gives

\[
\min f=-\frac{W^2}{Q}.
\tag{T06.3}
\]

To pay a physical arbitrary-log target `L^{-A}=exp(-A log L)`, not merely a power of `log p`, the optimistic envelope therefore requires

\[
\boxed{
W\gtrsim\sqrt{A\,Q\log L}.
}
\tag{T06.4}
\]

Thus the natural Burgess-family collar scale is

\[
\boxed{
H
\approx
p^{1/4}(\log p)^{1/4}
\exp\!\big(C_A\sqrt{(\log p)(\log L)}\big),
\qquad L=\log N.
}
\tag{T06.5}
\]

This is subpower in `p` whenever `log p/log L -> infinity`, exactly the regime supplied for `q_*` by frozen G882, but it is much larger than every fixed polylogarithmic collar.

For generic cube-free `q_o`, Heath-Brown's quoted theorem has constants depending on `r,epsilon` and a positive `q^epsilon` factor, so (T06.5) is **not** promoted from that source by letting `r=r(q)` grow.

**Classification:** exact formal/optimistic barrier calculation; not yet a full corridor theorem.

## T07 — source-legal new subpower deletion when a prime factor carries almost all odd conductor

KSY is stronger in one respect relevant to G1000: its printed theorem has an absolute implied constant for every integer `r>=2`. This permits a source-legal moving-`r` argument for a prime modulus.

Factor the odd squarefree conductor as

\[
q_o=d p,
\qquad p\text{ prime},
\qquad (d,p)=1.
\tag{T07.1}
\]

After the bounded `q_2` split, split the physical `k` interval further by residues `a mod d`. On a nonzero class `k=a+dj`, `chi_d(k)=chi_d(a)` is constant and

\[
\chi_p(a+dj)
=\chi_p(d)\chi_p(j+a\bar d).
\tag{T07.2}
\]

Thus each class is an ordinary consecutive prime-modulus character sum. Summing the at most `d` classes and using Abel summation with the same variation seminorm yields, up to the bounded `q_2` factor,

\[
\frac{|S_A(K;m)|}{\text{absolute envelope}}
\ll
K^{-1/r}d^{1/r}
 p^{(r+1)/(4r^2)}
(\log p)^{1/(4r)}.
\tag{T07.3}
\]

Write

\[
K=q_o^{1/4}e^u
\]

(the bounded `q_2` only changes `u` by `O(1)`) and put `P=log p`, `D=log d`. Then (T07.3) has logarithmic relative exponent

\[
\boxed{
\frac{P}{4r^2}-\frac{W_d}{r}+O(1/r),
\qquad
W_d:=u-\frac34D-\frac14\log P.
}
\tag{T07.4}
\]

The `3D/4` term is the exact cofactor-density price.

Assume `0<W_d<=P` and choose

\[
r=\left\lceil\frac{P}{W_d}\right\rceil.
\tag{T07.5}
\]

Then

\[
\frac{P}{4r^2}-\frac{W_d}{r}
\le -\frac{W_d^2}{4P}.
\tag{T07.6}
\]

Therefore, after increasing a fixed constant to absorb the `O(1/r)`, the smooth-weight seminorm and the frozen fixed-polylog G939/G940 restoration, every cell satisfying

\[
\boxed{
W_d\ge C_A\sqrt{P\log L}
}
\tag{T07.7}
\]

is arbitrary-log negligible, provided the KSY printed upper-length condition for each residue-class interval is also satisfied.

In the particularly clean subcase `d=1`, i.e. the odd exceptional conductor itself is prime, frozen G882 gives

\[
\frac{\log q_*}{\log L}\to\infty
\]

in the fixed-power sense needed here, so `sqrt((log p)(log L))=o(log p)` and the choice (T07.5) has `r->infinity` but remains in the theorem's allowed integer range. The KSY upper-length condition is automatic on this `p^{1/4+o(1)}` corridor. Consequently, for every requested fixed `A`, there is a fixed `C_A` such that

\[
\boxed{
q_o=p\text{ prime},\quad
K\ge
q_*^{1/4}(\log q_*)^{1/4}
\exp\!\big(C_A\sqrt{(\log q_*)(\log L)}\big)
\Longrightarrow
\mathfrak T^*_{\mathrm{matched},K}=O_A(XYL^{-A}).
}
\tag{T07.8}
\]

This is a genuine new **subpower-collar deletion**, strictly stronger than G940's `q_*^{1/4+eta}` threshold on that special conductor shape.

It does **not** solve the full G1000 corridor because a primitive real odd conductor can be an arbitrary odd squarefree composite. When `d` is large, the exact `3 log d/4` loss in (T07.4) can dominate the available quarter-power collar. No theorem found removes this cofactor price while keeping moving-`r` uniformity.

**Classification:** new proved special-subcase component theorem, primary-source dependent on KSY; exact CRT algebra and Abel restoration proved here/from frozen G939.

## T08 — smooth weights provide transfer, not a new endpoint sign

The physical weight is smooth, but (T01.2) shows only bounded normalized variation. Abel summation transfers a prefix character estimate with fixed-polylog loss; it does not insert a vanishing moment or a new oscillatory phase.

There is no project theorem saying the physical ratio localizer has mean zero uniformly in `(h,v,x,m)`. Hence smoothness cannot be credited as an independent endpoint cancellation.

**Classification:** exact no-free-gain ledger.

## T09 — the exceptional exponent is asymptotically flat on the quarter-power cell

Frozen G882/G940 give

\[
\delta_*:=1-\beta_*\ll L^{-73/100},
\qquad
\log q_*\ll L^{1/2}.
\tag{T09.1}
\]

At `K=q_*^{1/4+o(1)}`,

\[
\delta_*\log K
\ll L^{-73/100}L^{1/2+o(1)}
=L^{-23/100+o(1)}\to0.
\tag{T09.2}
\]

Therefore

\[
\boxed{
K^{1-\beta_*}=1+o(1)
}
\tag{T09.3}
\]

and across a dyadic cell

\[
2^{1-\beta_*}=1+o(1).
\tag{T09.4}
\]

So `k^{-\beta_*}` is effectively the harmonic `k^{-1}` weight at this scale. The exceptional depth does not create an additional decaying conductor power or oscillation.

`CHECKER.py` verifies the exponent arithmetic on representative scales.

**Classification:** proved consequence of frozen exceptional-depth bounds.

## T10 — why the exceptional zero does not convert zero Burgess gain into arbitrary logs

Frozen G882 supplies

\[
q_*\gg_{A,C}L^C
\quad\text{for every fixed }C.
\tag{T10.1}
\]

This is extremely useful only after one has a **negative fixed conductor power** `q_*^{-delta}`: then it pays every fixed power of `L`.

At the exact quarter-power endpoint, however, fixed-r Burgess supplies the opposite sign `q_*^{+1/(4r^2)}`. The super-polylog lower bound (T10.1) cannot turn a positive conductor power into `L^{-A}`.

The full residue also contains `1/L'(beta_*,chi_*)^3`. Frozen G939 has only the source-legal bounded reciprocal

\[
1/L'(\beta_*,\chi_*)\ll1,
\]

not a negative fixed power of `q_*`. No extra endpoint saving is available from this factor in the maintained ledger.

A current literature search found no theorem saying that the existence of the synchronized exceptional zero forces uniform pointwise cancellation in all length-`q_*^{1/4}` intervals of the exceptional character itself.

**Classification:** exact sign/exponent obstruction + literature no-attachment.

## T11 — quadraticity does not remove the known `1/(4r^2)` defect

`chi_*` is primitive real, hence quadratic/Kronecker locally. This special structure is already used to obtain the almost-cube-free conductor (T01.4), which is what makes the generic G940 Burgess theorem legal for arbitrary fixed `r`.

The strongest audited logarithmic refinements for prime moduli remain Burgess-exponent bounds and do not replace the `1/4` threshold by an exact endpoint theorem. KSY itself notes that its improvements are logarithmic refinements; the current 2025 Chu paper still describes `p^{1/4+kappa}` as the nontrivial short-sum threshold in the one-dimensional Burgess regime.

Results about the least quadratic nonresidue or gaps between quadratic nonresidues are existential/extremal statements, not uniform weighted interval-correlation estimates, and do not attach to (T01.1).

**Classification:** current-literature compatibility audit / no endpoint theorem.

## T12 — exact generic obstruction and minimal successor theorem

For the full squarefree-composite odd conductor, the maintained endpoint obstruction is therefore:

\[
\boxed{
K\asymp q_*^{1/4},\qquad
S_A(K;m)=
\sum_{k\asymp K}\chi_*(k)(\log k)k^{-\beta_*}F(\log(k^2/m)),
}
\tag{T12.1}
\]

with only fixed-polylog smooth-weight variation and one synchronized exceptional character.

Every fixed-r generic Burgess theorem leaves the positive endpoint defect

\[
\boxed{q_*^{1/(4r^2)+o_r(1)}}.
\tag{T12.2}
\]

The weakest clean successor theorem that would close this corridor is not a full arbitrary-log estimate. It is enough to prove **any fixed negative exceptional-conductor power** uniformly on the literal physical endpoint cells:

\[
\boxed{
|S_A(K;m)|
\ll
q_*^{-\delta}
K^{1-\beta_*}(1+\log K)L^{C_F}
}
\tag{T12.3}
\]

for some fixed `delta>0`, uniformly for `K\asymp q_*^{1/4}` and all legal external H4 states, before positivity.

Indeed G882's (T10.1) would immediately convert (T12.3), after the fixed-polylog G939 restoration, into `O_A(XYL^{-A})` for every fixed `A`.

A direct arbitrary-log endpoint theorem would also suffice, but (T12.3) is the quantitatively weaker and cleaner target.

Any successful theorem must use structure beyond the scalar fixed-r Burgess family: e.g. the synchronized exceptional-zero/target-sharing coefficient jointly with `k`, or a genuinely uniform moving-r cube-free theorem with enough explicit dependence to beat the composite-conductor endpoint. It may not average the Goldbach target and may not reuse the spent Möbius sign.

**Classification:** exact open theorem target.

## T13 — finite diagnostics

`CHECKER.py` is Python-standard-library only. It reports:

```text
G1000 DIAGNOSTIC CHECK PASS
fixed_r_endpoint_defect_checks 99
polylog_collar_no_go_checks 12
ksy_moving_r_envelope_checks 12
exceptional_exponent_flatness_checks 4
crt_prime_cofactor_split_checks 5820
finite checks are diagnostic only
```

These checks validate algebra/finite CRT identities only; the infinite estimates are proved by the source theorems and arguments above.

## T14 — pre-freeze verdict

**PARTIAL POSITIVE SPECIAL-SUBCASE DELETION + NEGATIVE GENERIC ENDPOINT CERTIFICATE.**

1. The exact generic `K\asymp q_*^{1/4}` endpoint is **not deleted**.
2. Fixed-r Burgess has the exact positive defect `1/(4r^2)` at the endpoint.
3. Logarithmic Burgess refinements cannot fix that defect; every fixed polylog collar remains insufficient, even under an optimistic continuous-`r` envelope.
4. Smoothness and the exceptional exponent are asymptotically flat and create no new sign.
5. The exceptional-conductor lower bound amplifies a negative conductor power if one exists, but creates none.
6. A new source-legal KSY moving-`r` argument deletes a subpower collar when a prime factor carries essentially all of the odd conductor; in particular it gives (T07.8) when `q_o` is prime.
7. General odd squarefree composite `q_o` remains blocked; splitting off a prime incurs the exact cofactor cost `d^{1/r}`, or `3 log d/4` in the quarter-power exponent ledger.

H4 remains OPEN. Binary Goldbach remains OPEN.
## T15 — completion gates and byte cleanup

Administrative continuation on 2026-09-01 after the mathematical verdict was stable.

- Refreshed `SOURCE_HASHES.txt` after adding the Alsetri--Shao 2025 primary source archive and extracted TeX.
- Reran `CHECKER.py`: all five diagnostic suites PASS.
- Git scope check: only `outputs/G1000/` is new for this child; `git diff --check -- outputs/G1000` PASS.
- Local Shell secret scan over `outputs/G1000/**`: PASS, zero findings.
- Authored-text byte gate initially found one form-feed byte in RESULT caused by a `\frac` escaping typo and NUL bytes in `checker.txt` caused by PowerShell `Tee-Object` encoding. Both were repaired without changing mathematical content; three Markdown header trailing spaces were also removed.
- Post-repair gate: zero authored control bytes, zero trailing whitespace, zero NUL bytes in text/source artifacts, zero reparse points, zero unfinished markers.
- RESULT content is now final. Next operation freezes it read-only and writes/verifies the SHA-256 sidecar; RESULT will not be edited afterward.
## T16 — durable completion receipt

LWS durable software task `goldbach-g1000-260901` completed successfully with:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- generation: `0`;
- protocol revision: `1`;
- completion ref: `sha256:4e99c7b6914df761ab16e405ec3aba37e0b0491439e2a24351e034a254d3911f`.

This completion reference matches the frozen read-only `RESULT.md` and `RESULT.sha256`.

