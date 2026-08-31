# G561 TRACE — direct fixed-r prime-pair logarithmic dispersion attack

Date: 2026-08-31
Durable child: `goldbach-g561-260831`
Logical session: `s_db1861dbdfa81f08c5e47836`
Status: independent theorem-facing exploration. Goldbach OPEN.

## 0. Scope and protocol

Assigned task: `tasks/G561.md`.

Goal: attack G550's weakest U1 equality theorem directly, before the final square root in Irving's fixed-residual prime-pair branch. Fixed adversarial even `N` throughout; no target averaging. Project writes are only under `outputs/G561/`. No Lean/lake and no push.

The task is not marked blind, so no `PROVISIONAL.md` fence was required. No current-wave sibling RESULT/TRACE was read.

Read before the investigation:
- `00_RESEARCH_PROTOCOL.md`;
- G550 RESULT/TRACE;
- Routes239/240 maintained U1 frontier.

Primary sources were then independently fetched/cached under `outputs/G561/sources/`:
- A. J. Irving, arXiv:1301.6372, source TeX `sources/irving/kloost_paper2.tex`, SHA-256 `23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`;
- A. Pascadi, arXiv:2511.08445 / 2026 GAFA paper, `sources/pascadi/main.tex`, SHA-256 `89BBB2E677D13D8F1F8A0B6E5F3C95BBAAF9152BB67BB6F628A3D5927330425B`;
- V. Blomer–A. Pascadi, arXiv:2607.24311, `sources/bp/main.tex`, SHA-256 `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`;
- V. Blomer–M. S. Risager–I. E. Shparlinski, arXiv:2411.17823 / JLMS 2025, `sources/brs/Inverses.tex`, SHA-256 `5685A5FCD90F180E36F7270F23B3E79213E73A6B3812AB9C92D488B0193E59F1`.

Fouvry–Shparlinski Lemma 2.1 was independently inspected from the primary IMPAN PDF through the web PDF interface. It contains the Ramanujan part plus the incomplete-Kloosterman square-root term `tau(c) tau((a,c)) log(2c)c^(1/2)`.

## 1. Exact inherited equality packet

On a compact strict substrip

\[
9/16<\beta<7/12,
\qquad L=\log N,
\]
put

\[
\lambda=2\beta-1,
\qquad \nu=3/2-2\beta,
\]
\[
Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=P/Q_0=N^{\beta-1/2},
\]
\[
R=N^\lambda Z,
\qquad G=N^\nu/Z,
\qquad 1\le Z\le L^C.
\]
Then

\[
RG=Q_0,
\qquad R=H^2Z.
\]

The transition modulus is one-count

\[
q=rp,
\]
where `p~G` is the unique giant prime and `r~R` is arbitrary squarefree. The physical `mu(r)` sign stays outside the fixed-r analysis; one-count/kappa selector signs and exact smooth weights are retained inside the fixed-r coefficients. The hostile-certified existing power envelope is

\[
NZ^{-1/4}.
\]

G550 isolated, for fixed `r` and one fixed material/numerator-gcd/smooth cell, the prime-pair off-diagonal before Irving's last square root:

\[
\mathfrak K_r
=
\sum_{\substack{p_1,p_2\sim G\;\mathrm{prime}\\p_1\ne p_2}}
\sum_{n\sim P}^{*}
 w_{r,p_1,p_2,h}(n)
 e_{rp_1p_2}\!\left(A(p_1-p_2)\bar n\right),
\tag{1.1}
\]
with `A=Nh` and `h!=0` material (sign is immaterial under swapping `p_1,p_2`). All inherited weights are bounded/divisor-log and have the certified bounded-variation separation needed for Abel/partial summation. The inherited `h=0` principal mode, nonunit layers, numerator-gcd descents and prime-power replacement errors are not silently recombined with this off-zero component.

Termwise Fouvry–Shparlinski plus prime cardinality gives

\[
\mathfrak K_r
\ll
R^{1/2}G^3 L^{-2+C_{\rm fixed}},
\tag{1.2}
\]
where `C_fixed` denotes the finite fixed source/restoration logarithmic ledger. The G550 successor asks for an **additional** `L^{-2-2eta}` in (1.2), before the square root.

## 2. Exact Gram identity — the main G561 structural sharpening

The pair sum is not a family of unrelated Kloosterman sums.

Before expansion, for fixed `r,h` define the prime-indexed column vectors

\[
v_p(n)
:=b_{r,p,h}(n)e_n(A\overline{rp}),
\tag{2.1}
\]
where the exact single-prime smooth/selector factors are included in `b`. Then the Cauchy energy is identically

\[
\sum_{n\sim P}\left|\sum_{p\sim G\;\rm prime}v_p(n)\right|^2.
\tag{2.2}
\]
Its off-diagonal is exactly (1.1), after additive reciprocity.

Indeed

\[
e_n(A\overline{rp})
=e_{rp}(-A\bar n)e\!\left(\frac{A}{rpn}\right).
\tag{2.3}
\]
Therefore for distinct primes `p_1,p_2`,

\[
e_n(A\overline{rp_1})
\overline{e_n(A\overline{rp_2})}
=
 e_{rp_1p_2}\!\left(A(p_1-p_2)\bar n\right)
 e\!\left(\frac{A}{nrp_1}-\frac{A}{nrp_2}\right).
\tag{2.4}
\]

The finite CRT identity was checked exactly on 50,856 coprime tuples by `checker.py`; `checker.out` records `PASS`. This finite check only validates the algebra, not the desired infinite cancellation.

**Consequence.** The weakest new theorem is more precisely a quasi-orthogonality / off-diagonal large-sieve theorem for the prime-indexed reciprocal vectors `v_p`; it is not fundamentally a pointwise improvement of the Weil/Fouvry–Shparlinski bound for one pair.

## 3. The diagonal is fixed-power harmless

The `p_1=p_2` part of (2.2) has no Kloosterman difficulty. At the outer fixed-r scale its power exponent is

\[
E_{\rm diag}
=\lambda+\beta+\nu/2
=2\beta-1/4.
\]
Throughout the closed endpoint range this is between `7/8` and `11/12`. Hence the Gram diagonal has a fixed power margin and is not the equality obstruction.

The target is genuinely the off-diagonal Gram mass.

## 4. New unconditional component A: very small prime gaps

Fix any constant `B>0` and let

\[
0<|p_1-p_2|\le G L^{-B}.
\]
For each prime `p_1~G`, Brun–Titchmarsh in an interval of length `G/L^B` gives

\[
\#\{p_2\sim G:\ p_2\ {
m prime},\ 0<|p_1-p_2|\le G/L^B\}
\ll_B \frac{G}{L^{B+1}}.
\]
Since `# {p_1~G prime} << G/L`, the close-pair count is

\[
\ll_B \frac{G^2}{L^{B+2}}.
\tag{4.1}
\]

Applying the same legal termwise Fouvry–Shparlinski root bound as in G550 therefore yields

\[
\boxed{
\mathfrak K_r^{\rm close}(B)
\ll
R^{1/2}G^3 L^{-B-2+C_{\rm fixed}}.
}
\tag{4.2}
\]

Thus the close-gap component gains an **arbitrarily large fixed logarithmic power** simply by choosing `B` large. After Irving's square root it gains `L^{-B/2}`. For every requested `eta>0`, choosing `B` larger than the fixed source ledger plus `2+2eta` makes this structural component negligible at the G550 equality target.

This does not solve the full pair family; it removes only a thin near-diagonal strip.

## 5. New unconditional component B: large residual gcd of the prime difference

For distinct primes `p_1,p_2` satisfying the inverse conditions,

\[
(p_1-p_2,p_1p_2)=1.
\]
Thus apart from fixed numerator divisors, the only new arithmetic gcd in the Kloosterman numerator is

\[
(p_1-p_2,r).
\]

Let `D=L^B`. If `(p_1-p_2,r)>=D`, then for some divisor `d|r`, `d>=D`, one has

\[
p_1\equiv p_2\pmod d.
\]
On the compact beta strip, `d<=R=N^{\lambda+o(1)}` is a fixed power below `G=N^{\nu+o(1)}`. Brun–Titchmarsh in progressions gives, for each such `d`,

\[
\#\{(p_1,p_2):p_i\sim G\text{ prime},\ p_1\equiv p_2\pmod d\}
\ll \frac{G^2}{\phi(d)L^2}.
\]
Summing over `d|r`, `d>=D`, and using `tau(r)=N^{o(1)}` and `1/phi(d)<<d^{-1}N^{o(1)}`, gives

\[
\#\{(p_1,p_2):(p_1-p_2,r)\ge D\}
\ll
\frac{G^2}{L^2D}N^{o(1)}.
\tag{5.1}
\]
Hence

\[
\boxed{
\mathfrak K_r^{\rm highgcd}(B)
\ll
R^{1/2}G^3 L^{-B-2+C_{\rm fixed}+o(1)}.
}
\tag{5.2}
\]

Again, for sufficiently large fixed `B`, this component supplies more than the requested `L^{-2-2eta}` pre-root gain.

The same argument also shows that giant primes `p|A=Nh` are negligible: only `O(1)` primes in a fixed positive-power dyadic window can divide the fixed integer `A`. Numerator-gcd layers inside `r` remain exactly the inherited absolutely-summable layers and are not silently discarded.

## 6. Resulting hard prime-pair core

For any sufficiently large fixed `B`, the genuinely live fixed-r off-diagonal may therefore be restricted to

\[
\boxed{
|p_1-p_2|>G/L^B,
\qquad
(p_1-p_2,r)<L^B,
\qquad
(p_1p_2,A)=1,
}
\tag{6.1}
\]
with all exact one-count/smooth/coprimality weights retained.

On this core the Fouvry–Shparlinski root term is genuinely generic: neither an unusually small gap nor a large residual gcd supplies the missing logarithm.

## 7. Classical dispersion / prime-pair large sieve audit

Ordinary Brun–Titchmarsh and BDH are useful for Sections 4–5 because they count prime pairs in short intervals or residue classes. They do **not** improve the generic `c^{1/2}` root term in the incomplete reciprocal sum when (6.1) holds.

Equivalently, the Gram form (2.2) asks for an operator estimate for the columns

\[
n\mapsto b_{r,p,h}(n)e_n(A\overline{rp}).
\]
A classical additive or multiplicative large sieve applied after replacing the reciprocal geometry by independent characters pays the full positive diagonal and does not prove the required `L^{-2-2eta}` off-diagonal saving. This is the same obstruction G550 found in its global positive-Cauchy and separate-character tests, now localized to a fixed-r prime Gram matrix.

## 8. Spectral completion with the material h-family: exact modern-theorem no-go

There is a stronger way to test modern complete-Kloosterman technology than G550's one-variable completion: retain the material frequency `h` as a second complete-Kloosterman variable.

For fixed `r,p_1,p_2`, let

\[
c=rp_1p_2\asymp RG^2\asymp N^{2-2\beta}/Z,
\]
\[
D=c/P\asymp N^{2-3\beta}/Z.
\]
Completing the physical `n~P` interval yields Kloosterman sums schematically

\[
S(k,Nh(p_1-p_2);c),
\qquad |k|\ll D,\quad |h|\ll H.
\tag{8.1}
\]
On primitive numerator layers this is a literal two-variable complete-Kloosterman bilinear form with lengths

\[
M=D,\qquad N_1=H,\qquad D>H.
\]
The exact product identity is

\[
\boxed{DH/c=N^{-1/2}.}
\tag{8.2}
\]
Thus the two complete variables are extremely unbalanced and have geometric product a fixed square-root factor below the modulus.

### Pascadi 2026

The current primary source `thm:MN-bilinear-forms-composite` gives, for squarefree `c` and a squarefree divisor choice `d` (so `f=d`), a bound relative to the Weil-scale bilinear bound containing

\[
\left(\frac{dc}{D H^3}\right)^{1/6}.
\]
But

\[
\frac{c}{D H^3}=N^\nu
\]
(up to the harmless polylogarithmic `Z` normalization), so even the optimistic choice `d=1` leaves the factor

\[
N^{\nu/6}>1.
\]
Hence the literal Pascadi composite-modulus theorem is **worse than Weil** in the G561 `(D,H)` geometry. The favorable `c^{-1/12}` semiprime saving occurs near two square-root-length variables, not here.

### Blomer–Pascadi 2026

Their general all-modulus theorem `thm:bilinear-forms-general` contains the term

\[
(D/c)^{1/15}=P^{-1/15}=N^{-\beta/15}.
\]
To beat the Weil bilinear scale in (8.2), the multiplier would need to be at most

\[
\sqrt{DH/c}=N^{-1/4}.
\]
Since `beta/15<1/4` throughout the entire strip, the displayed black-box theorem is again fixed-power too weak. Their balanced theorem is nontrivial only for lengths above `c^{13/28+epsilon}`, whereas the direct completion ratio is only

\[
\frac{\log D}{\log c}
=\frac{2-3\beta}{2-2\beta}
\in[3/10,5/14].
\]

Therefore retaining `h` does not create a hidden current complete-Kloosterman attachment.

## 9. Varying-modulus spectral average audit

Blomer–Risager–Shparlinski's theorem `thm:Triple Sum` controls

\[
\sum_{m\sim M}\sum_{n\sim N}
\left|\sum_{c\le X} S(m,n;c)\right|
\ll
\big(MNX+(MN)^{2/3}X^{7/6}\big)(MNX)^{o(1)},
\]
and `thm:second` controls the corresponding second moment with **fixed Kloosterman arguments while the modulus varies**.

G561 cannot be inserted literally. Here

\[
c=rp_1p_2,
\qquad b=A(p_1-p_2),
\]
so the modulus and one Kloosterman argument are linked through the same prime pair. For fixed `r`, the change `(p_1,p_2)->(c,Delta)` lies on

\[
(p_1+p_2)^2-\Delta^2=4c/r.
\]
The modulus selector is a sparse prime-product set, not a smooth interval weight, and the second argument `A Delta` moves with that selector. Enlarging to all `c<=X` is not legal inside a signed Kloosterman sum; Cauchy to remove the selector recreates the positive energy that G550 already found supercritical.

Thus current Kuznetsov/spectral modulus averages do not provide the requested logarithm without a new theorem that retains this linked prime-product surface.

## 10. Scalar prime-average comparisons

For fixed `r`, one can forget the pair structure and treat the inner `p`-sum as a standard prime reciprocal sum over modulus `n~P`. This is not strong enough after restoring all `r~R`.

Irving Theorem 1.1 is only nontrivial/source-stated for prime length `x>=Q^{2/3+delta}`; here

\[
G=P^{\nu/\beta+o(1)},
\qquad \nu/\beta\in[4/7,2/3),
\]
strictly below that range after the `9/16` wall. Irving's fixed-numerator Theorem 1.3 reaches down to `Q^{1/2}`, but the residual cofactor makes the literal numerator modulus-dependent unless one reruns the cofactor proof; that architecture is precisely the already-audited Route217/228 fixed-residual method and its critical root branch is what G561 is trying to improve. Baker's scalar average similarly becomes fixed-power too large after the complete `R` family is restored.

So scalar prime theorems do not replace the prime-pair dispersion target.

## 11. Sharpest new theorem statement

After the two unconditional component deletions, a sufficient whole-core theorem can be stated directly as a Gram off-diagonal estimate.

For fixed compact beta strip, fixed `C`, `1<=Z<=L^C`, every exact Route125 numerator-gcd/material/smooth cell, fixed residual `r~R`, and sufficiently large fixed `B`, define

\[
\mathcal O_r
=
\sum_{n\sim P}^{*}
\sum_{\substack{p_1\ne p_2\sim G\;\rm prime\\
|p_1-p_2|>G/L^B\\(p_1-p_2,r)<L^B}}
 v_{p_1}(n)\overline{v_{p_2}(n)}.
\]
A theorem of the form

\[
\boxed{
|\mathcal O_r|
\ll
R^{1/2}G^3 L^{-4-2\eta+C_{\rm fixed}}
}
\tag{11.1}
\]
uniformly in fixed adversarial `A=Nh` supplies the missing `L^{-2-2eta}` over prime cardinality before Irving's square root. Equivalently, after normalizing the fixed source logs, one asks for an extra `L^{-2-2eta}` over (1.2).

This is a **prime-indexed reciprocal Gram quasi-orthogonality theorem with a linked varying-modulus completion**, not a generic pointwise Kloosterman estimate.

## 12. Verdict

G561 does not prove the full U1 equality nucleus. It obtains:

1. an exact Gram/CRT encoding of the G550 prime-pair obstruction;
2. a fixed-power harmlessness certificate for the diagonal;
3. arbitrary-log deletion of the very-close-prime-pair component;
4. arbitrary-log deletion of the large residual-gcd component;
5. a sharper hard core (6.1);
6. an exact no-go for the strongest direct 2026 complete-Kloosterman bilinear maps, even after retaining the h-family;
7. a precise explanation of why current varying-modulus spectral/Kuznetsov averages do not match the linked `(c,b)=(rp_1p_2,A(p_1-p_2))` family;
8. the Gram off-diagonal theorem (11.1) as the weakest clean successor.

Goldbach remains OPEN.

## 13. Freeze / validation record

- `RESULT.md` frozen read-only after final mathematical edits.
- Final `RESULT.md` SHA-256: `1A553D9E2753199268C446579B03A46B9E06E8105215EF9B730ECB86871FC0C2`.
- Required `RESULT.sha256` written with the same digest.
- `checker.py` / `checker.out`: PASS, including 50,856 exact CRT checks and endpoint exponent identities.
- All task-created project artifacts are under `outputs/G561/`; external state mutation is limited to the required LWS durable-session registry/binding/completion operations.
- `git diff --check -- outputs/G561` clean; task-owned text whitespace separately checked without rewriting the frozen result.
- secret scan clean.
- No Lean/lake. No push.
