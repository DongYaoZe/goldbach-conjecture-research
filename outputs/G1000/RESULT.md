# G1000 RESULT — quarter-power endpoint for matched exceptional k

Date: 2026-09-01
Target: one fixed adversarial sufficiently large even integer `N`
Durable logical session: `s_8d7f0bd8c497630070480130`
Durable software task: `goldbach-g1000-260901`

## Verdict

\[
\boxed{
\begin{array}{c}
\textbf{THE EXACT GENERIC }K\asymp q_*^{1/4}\textbf{ ENDPOINT IS NOT DELETED.}\\[2mm]
\textbf{FIXED-}r\textbf{ BURGESS HAS AN EXACT POSITIVE DEFECT }1/(4r^2).\\[2mm]
\textbf{A NEW SOURCE-LEGAL SUBPOWER COLLAR IS DELETED WHEN THE ODD CONDUCTOR}\\
\textbf{IS PRIME, AND MORE GENERALLY WHEN A PRIME FACTOR CARRIES ENOUGH OF IT.}
\end{array}}
\]

G940 proved that every fixed `eta>0` deletes the matched actual-conductor factor cells

\[
K\ge q_*^{1/4+\eta}
\]

to arbitrary logarithmic precision. G1000 attacks the remaining exact quarter-power frontier.

The generic endpoint does **not** succumb to logarithmic refinements of Burgess, smooth weighting, the quadratic nature of the exceptional character, or the known exceptional-zero constraints. At

\[
K\asymp q_*^{1/4}
\]

the fixed-`r` Burgess exponent relative to the trivial interval length is exactly

\[
\boxed{q_*^{1/(4r^2)}}
\]

before the usual positive epsilon/logarithmic factors. Hence every fixed `r` is still supercritical.

Moreover, even a fixed polylogarithmic enlargement

\[
K=q_*^{1/4}(\log q_*)^B
\]

cannot produce a fixed logarithmic saving from the Burgess exponent family. Even under an optimistic continuous moving-`r` optimization, the strongest formal exponent is only

\[
-\frac{(B-c)^2(\log\log q_*)^2}{\log q_*}=o(1),
\]

where `c` is the positive logarithmic exponent contributed by the chosen refined prime-modulus theorem.

However, the Kerr--Shparlinski--Yau prime-modulus refinement has an **absolute implied constant for every integer `r>=2`**. This permits a legal moving-`r` argument after CRT splitting when a prime factor carries essentially all of the odd conductor. In particular, if

\[
q_*=q_2p,
\qquad q_2\in\{1,4,8\},
\qquad p\text{ odd prime},
\]

then for every requested fixed `A` there is a fixed `C_A` such that every legal matched cell satisfying

\[
\boxed{
K\ge
q_*^{1/4}(\log q_*)^{1/4}
\exp\!\left(C_A\sqrt{(\log q_*)(\log\log N)}\right)
}
\tag{1000.1}
\]

is

\[
\boxed{
O_A(XY(\log N)^{-A}).
}
\tag{1000.2}
\]

This is a genuine **subpower-collar improvement** over G940 on that special conductor shape.

For a general odd squarefree conductor `q_o=dp` with `p` prime, CRT splitting by the cofactor `d` leaves an exact `d^{1/r}` restoration price. In logarithmic quarter-power coordinates the usable margin becomes

\[
\boxed{
W_d=
\log\frac{K}{q_o^{1/4}}
-\frac34\log d
-\frac14\log\log p
+O(1).
}
\tag{1000.3}
\]

A moving-`r` KSY deletion is available when

\[
W_d\ge C_A\sqrt{(\log p)(\log\log N)}
\tag{1000.4}
\]

and the printed KSY upper-length hypothesis is satisfied. Large composite cofactors can consume the entire endpoint margin, so this does not close the full squarefree-composite corridor.

The sharp generic successor target is therefore any uniform fixed negative conductor-power saving on the literal physical quarter-power cell:

\[
\boxed{
\left|
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right)
\right|
\ll
q_*^{-\delta}
K^{1-\beta_*}(1+\log K)(\log N)^{C_F}
}
\tag{1000.5}
\]

for some fixed `delta>0`, uniformly at `K\asymp q_*^{1/4}` and over all legal external H4 states. Frozen G882 would then turn `q_*^{-delta}` into arbitrary-log saving automatically.

No such full endpoint theorem is presently available.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified physical starting point

Frozen G940 (hash-valid) starts from the repaired G939 matched-residue expression. On a literal physical dyadic factor cell the live one-dimensional factor sum is

\[
S_A(K;m)=
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right),
\tag{1000.6}
\]

where

\[
\log\frac{k^2}{m}=
\log\frac{k}{E_{\rm phys}}.
\tag{1000.7}
\]

Thus `k\asymp K` is a genuine physical factor cell, not an artificial Fourier coordinate.

The G939 smooth-weight ledger is

\[
\boxed{
\|A\|_\infty+
\int|A'(t)|dt
\ll
K^{-\beta_*}(1+\log K)L^{C_F},
\qquad L:=\log N,
}
\tag{1000.8}
\]

and the corresponding same-seminorm absolute envelope is

\[
\boxed{
K^{1-\beta_*}(1+\log K)L^{C_F}.
}
\tag{1000.9}
\]

The factor-side Möbius sign has already been consumed in the exceptional projector pole. The surviving factor cancellation sign is `chi_*(k)`. G1000 applies any character-sum theorem to that sign before positivity and never reuses it afterwards.

A primitive real conductor has

\[
\boxed{
q_*=q_2q_o,
\qquad
q_2\in\{1,4,8\},
\qquad
q_o\text{ odd squarefree},
}
\tag{1000.10}
\]

with primitive real `chi_o mod q_o`. Splitting the at most eight 2-adic classes reduces the physical cell to ordinary consecutive character sums modulo `q_o` without changing the normalized variation by more than an absolute factor.

**Classification:** frozen G939/G940 exact input.

---

## 2. The exact fixed-r Burgess endpoint defect

Primary source used positively in G940 and re-audited here:

D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2.

The current arXiv record on 2026-09-01 remains v2, last revised 8 May 2012, with no correction or withdrawal notice affecting the theorem.

For a cube-free modulus and fixed `r`, G940 source-legally extracted the standard maximal-prefix form

\[
|S(M;H)|
\ll_{r,\varepsilon}
H^{1-1/r}
q^{(r+1)/(4r^2)+\varepsilon/(3r)}.
\tag{1000.11}
\]

At the exact endpoint `H=q^{1/4}`, dividing by the trivial length gives

\[
q^{-1/(4r)}q^{(r+1)/(4r^2)}
=
\boxed{q^{1/(4r^2)}}.
\tag{1000.12}
\]

Thus the generic fixed-`r` Burgess theorem is not merely missing a logarithm. Its conductor exponent has the wrong sign:

\[
\boxed{
\Delta_r=\frac1{4r^2}>0.
}
\tag{1000.13}
\]

The source's positive `q^{\varepsilon/(3r)}` only makes the endpoint less favorable.

This is the precise reason G940 required a fixed `eta>0`.

**Classification:** primary-source literature plus exact proved exponent calculation.

---

## 3. The best audited logarithmic refinements still miss the endpoint

### 3.1 Kerr--Shparlinski--Yau

Current primary source:

Bryce Kerr, Igor E. Shparlinski, Kam Hung Yau, *A refinement of the Burgess bound for character sums*, arXiv:1711.10582v2.

The current arXiv record was checked on 2026-09-01: v2, last revised 7 May 2019; no correction/withdrawal notice. Their theorem states, for prime `p`, any integer `r>=2`, and a nonprincipal character,

\[
\boxed{
|S(M,H;\chi)|
\ll
H^{1-1/r}
 p^{(r+1)/(4r^2)}
(\log p)^{1/(4r)},
}
\tag{1000.14}
\]

with an **absolute implied constant**.

At `H=p^{1/4}` this gives the relative factor

\[
\boxed{
p^{1/(4r^2)}(\log p)^{1/(4r)}}>1
\tag{1000.15}
\]

at the exponent level.

### 3.2 Corrected Small Gál refinement

Current primary source:

Régis de la Bretèche, Marc Munsch, Gérald Tenenbaum, *Small Gál sums and applications*, arXiv:1906.12203v4.

Its theorem explicitly fixes `r>=2` and gives, for prime `p`,

\[
|S(M,H;\chi)|
\ll
H^{1-1/r}p^{(r+1)/(4r^2)}
(\log p)^{\eta_G/(2r)}
(\log_2p)^{3/(2r)},
\tag{1000.16}
\]

where `eta_G≈0.16656`.

The older arXiv:1812.03788 is inadmissible here: its current arXiv page explicitly records a mistake in the proof of its upper bound and points to arXiv:1906.12203 as the corrected paper.

Even the corrected sharper logarithmic factor leaves the same positive conductor power

\[
p^{1/(4r^2)}.
\tag{1000.17}
\]

A further current-status check is Ali Alsetri and Xuancheng Shao, *Burgess-type character sum estimates over generalized arithmetic progressions of rank 2*, arXiv:2509.07765. Their primary source explicitly states that the interval exponent `1/4` remains state of the art, and their own rank-2 GAP theorem still assumes size `p^{1/4+epsilon}`.

Therefore the endpoint failure is an exponent failure, not a missing logarithmic refinement.

**Classification:** current-primary literature audit; no generic endpoint deletion.

---

## 4. A fixed polylogarithmic collar is still insufficient

The prime KSY estimate is the most favorable source for this calculation because it has no `p^\varepsilon` factor. Put

\[
Q:=\log p,
\qquad
H=p^{1/4}(\log p)^B.
\]

Then the logarithm of the KSY bound relative to the trivial interval length is

\[
\boxed{
f_B(r)=
\frac{Q}{4r^2}
-\frac{(B-1/4)\log Q}{r}.
}
\tag{1000.18}
\]

For every fixed `r`, the first term dominates and is positive.

Even if one temporarily ignores source-uniformity and optimizes over real `r`, the minimum for `B>1/4` is

\[
\boxed{
\min f_B(r)
=-\frac{(B-1/4)^2(\log Q)^2}{Q}
=o(1).
}
\tag{1000.19}
\]

So the best possible factor within that optimistic envelope is only

\[
\exp(-o(1))=1-o(1),
\]

not `p^{-delta}`, not `(\log p)^{-A}`, and certainly not the physical `L^{-A}` required after restoration.

Hence

\[
\boxed{
q_*^{1/4}(\log q_*)^B
\text{ for fixed }B
\text{ is still below the useful Burgess deletion frontier.}
}
\tag{1000.20}
\]

This strengthens the simple fixed-`r` no-go: logarithmic endpoint refinements cannot repair the exact quarter-power barrier.

---

## 5. The natural subpower collar scale

Write instead

\[
H=p^{1/4}e^u,
\qquad
Q=\log p,
\qquad
W=u-\frac14\log Q.
\]

For the KSY theorem the relative exponent is exactly

\[
\boxed{
f(r)=\frac{Q}{4r^2}-\frac{W}{r}.}
\tag{1000.21}
\]

Continuous optimization gives

\[
\min f=-\frac{W^2}{Q}.
\tag{1000.22}
\]

To obtain a physical factor `L^{-A}=exp(-A log L)` one therefore needs the scale

\[
\boxed{
W\asymp \sqrt{A(\log p)(\log L)}.
}
\tag{1000.23}
\]

This corresponds to

\[
p^{1/4}(\log p)^{1/4}
\exp\!\left(C_A\sqrt{(\log p)(\log\log N)}\right).
\tag{1000.24}
\]

For the generic cube-free Heath-Brown theorem this remains only a formal barrier calculation, because the quoted constant depends on `r,epsilon` and the theorem carries a positive `q^epsilon`; its statement does not authorize the required `r=r(q)` optimization with controlled constants.

But KSY's prime-modulus theorem does authorize it, which leads to the next component theorem.

---

## 6. New special-conductor subpower deletion

Let

\[
q_o=dp,
\qquad p\text{ prime},
\qquad d\text{ odd squarefree},
\qquad (d,p)=1.
\tag{1000.25}
\]

After the bounded `q_2` split, split `k` by residue classes modulo `d`. On a nonzero class

\[
k=a+dj,
\]

`chi_d(k)=chi_d(a)` is constant, while

\[
\boxed{
\chi_p(a+dj)
=\chi_p(d)\chi_p(j+a\bar d).
}
\tag{1000.26}
\]

Thus each class is a consecutive prime-modulus character sum. Abel summation preserves the G939 normalized weight variation, and summing at most `d` classes gives

\[
\boxed{
\frac{|S_A(K;m)|}{K^{1-\beta_*}(1+\log K)L^{C_F}}
\ll
K^{-1/r}d^{1/r}
 p^{(r+1)/(4r^2)}
(\log p)^{1/(4r)}.
}
\tag{1000.27}
\]

Write

\[
K=q_o^{1/4}e^u,
\qquad
P:=\log p,
\qquad
D:=\log d.
\]

Up to the bounded 2-adic constant, the logarithmic relative exponent becomes

\[
\boxed{
\frac{P}{4r^2}-\frac{W_d}{r},
\qquad
W_d:=u-\frac34D-\frac14\log P.
}
\tag{1000.28}
\]

The term `3D/4` is the exact cost of restoring the cofactor residue classes.

If `0<W_d<=P`, choose

\[
r=\left\lceil\frac{P}{W_d}\right\rceil.
\]

Then

\[
\boxed{
\frac{P}{4r^2}-\frac{W_d}{r}
\le
-\frac{W_d^2}{4P}.
}
\tag{1000.29}
\]

Consequently, after increasing a fixed constant to absorb the smooth-weight and G939/G940 restoration budgets, the cell is arbitrary-log negligible whenever

\[
\boxed{
W_d\ge C_A\sqrt{P\log L},
}
\tag{1000.30}
\]

subject to the printed KSY upper-length condition on the resulting prime-modulus intervals.

### Prime odd conductor

If `d=1`, then `q_o=p`. Frozen G882 gives

\[
q_*\gg_C L^C
\quad\text{for every fixed }C,
\]

so

\[
\frac{\log q_*}{\log L}\to\infty
\]

in the required asymptotic sense. Hence

\[
\sqrt{(\log q_*)(\log L)}=o(\log q_*),
\]

and the moving integer `r` in (1000.29) is legal while the interval remains `p^{1/4+o(1)}` and well inside KSY's upper-length range.

This proves (1000.1)--(1000.2).

### Why this is not the full endpoint theorem

A general primitive real odd conductor may have several large prime factors. If `d` is large, (1000.28) shows that splitting off a prime incurs the cofactor penalty

\[
\boxed{\frac34\log d.}
\tag{1000.31}
\]

For two or more comparably large prime factors this can exceed the entire subpower margin. KSY is prime-modulus only, while the generic cube-free source does not provide the moving-`r` uniformity needed to reproduce (1000.29).

Thus the special theorem is genuine but does not delete the full squarefree-composite G1000 endpoint.

**Classification:** new proved special-subcase component theorem.

---

## 7. Smooth weights and the exceptional exponent give no hidden endpoint gain

The smooth profile (1000.8) supplies controlled Abel summation. It does **not** have a proved uniform zero moment, so it cannot be credited with a new independent cancellation sign.

The synchronized exceptional zero satisfies frozen bounds

\[
1-\beta_*\ll L^{-73/100},
\qquad
\log q_*\ll L^{1/2}.
\tag{1000.32}
\]

At the quarter-power scale,

\[
(1-\beta_*)\log K
\ll
L^{-23/100+o(1)}\to0.
\tag{1000.33}
\]

Therefore

\[
\boxed{
K^{1-\beta_*}=1+o(1),
\qquad
2^{1-\beta_*}=1+o(1).
}
\tag{1000.34}
\]

So `k^{-beta_*}` is asymptotically just the harmonic weight `k^{-1}` on the endpoint cell. It neither oscillates nor supplies a negative conductor power.

---

## 8. The exceptional-zero constraints amplify a gain; they do not create one

Frozen G882 gives

\[
\boxed{
q_*\gg_{A,C}L^C
\quad\text{for every fixed }C.
}
\tag{1000.35}
\]

Hence any already-proved fixed conductor saving `q_*^{-delta}` would immediately absorb every fixed logarithmic restoration cost.

But at the exact endpoint, fixed-`r` Burgess supplies the **positive** defect `q_*^{1/(4r^2)}`. A super-polylogarithmic lower bound for `q_*` cannot reverse the sign of that power.

The full residue contains `1/L'(beta_*,chi_*)^3`, but the maintained source-legal ledger only has

\[
1/L'(\beta_*,\chi_*)\ll1,
\]

not a fixed negative power of `q_*`. There is therefore no hidden arbitrary-log gain from the exceptional derivative factor.

A current primary-literature search through 2026-08-31 found no theorem asserting uniform pointwise cancellation for the exceptional real character in all intervals of exact length `q_*^{1/4}`.

---

## 9. Quadratic structure: what it does and does not buy

The real primitive character is quadratic/Kronecker. This structure is already decisive in G940 because it forces the conductor to be almost cube-free:

\[
q_*=q_2q_o,
\quad q_2\le8,
\quad q_o\text{ squarefree}.
\]

That makes arbitrary fixed Burgess moments available.

But the audited endpoint literature still retains the Burgess `1/4` threshold. The current 2025 published Chu theorem likewise gives the one-dimensional threshold only as `p^{1/4+kappa}` for fixed `kappa>0`.

Bounds for the least quadratic nonresidue or for gaps between nonresidues are existential/extremal and do not imply a uniform weighted estimate for every physical interval in (1000.6).

Thus quadraticity removes the cube-free obstruction, but does not remove the `1/(4r^2)` endpoint defect with presently available pointwise character-sum theorems.

---

## 10. Sharp successor theorem

The full generic endpoint is now isolated to the literal physical sum (1000.6) at

\[
K\asymp q_*^{1/4},
\]

with complete target-sharing coefficients still outside it and with the live `chi_*(k)` sign unspent before the estimate.

The quantitatively weakest clean theorem sufficient for arbitrary-log deletion is:

> **Matched exceptional quarter-power theorem.** There exists a fixed `delta>0` such that, uniformly for every legal matched actual-conductor H4 state and every physical `K\asymp q_*^{1/4}` factor cell,
> \[
> \left|S_A(K;m)\right|
> \ll
> q_*^{-\delta}
> K^{1-\beta_*}(1+\log K)L^{C_F}.
> \]

Frozen G882 then converts this fixed conductor power into every requested power of `L^{-1}`, after paying the fixed-polylog G939/G940 restoration.

This successor theorem must use structure beyond scalar fixed-`r` Burgess: for example a joint theorem coupling the exceptional character with the target-sharing coefficient, or a cube-free moving-`r` theorem with explicit enough uniform constants. It may not average Goldbach targets and may not reuse the Möbius sign already spent in forming the exceptional pole.

---

## 11. Finite diagnostics and provenance

`CHECKER.py` is standard-library only and reports:

```text
G1000 DIAGNOSTIC CHECK PASS
fixed_r_endpoint_defect_checks 99
polylog_collar_no_go_checks 12
ksy_moving_r_envelope_checks 12
exceptional_exponent_flatness_checks 4
crt_prime_cofactor_split_checks 5820
finite checks are diagnostic only
```

It checks the exact endpoint exponent, the fixed-polylog discriminant obstruction, the moving-`r` envelope inequality, exceptional-exponent flatness, and the CRT prime/cofactor split identity. Finite checks are diagnostic only.

Current primary source copies and exact SHA-256 values are recorded in `SOURCE_HASHES.txt`. The principal sources are:

- Heath-Brown, arXiv:1203.5219v2;
- Kerr--Shparlinski--Yau, arXiv:1711.10582v2;
- de la Bretèche--Munsch--Tenenbaum, arXiv:1906.12203v4;
- Chu, arXiv:2501.12325v2;
- the KMT primary TeX used by frozen G882 for the exceptional-conductor lower bound.

The erroneous older arXiv:1812.03788 result is explicitly excluded from positive use.

No target averaging is used. No Lean/lake command is used. No push is performed.

---

## Claim-status ledger

| Claim | G1000 status |
|---|---|
| G940 deletion for every fixed `eta>0` | **frozen proved input** |
| exact physical `k` cell / smooth variation | **frozen G939/G940 input** |
| primitive real conductor `q_*=q_2q_o`, `q_2<=8`, `q_o` squarefree | **frozen/proved input** |
| fixed-r exact endpoint defect `1/(4r^2)` | **PROVED** |
| KSY prime logarithmic refinement | **CURRENT PRIMARY-SOURCE LITERATURE** |
| corrected BMT logarithmic refinement | **CURRENT PRIMARY-SOURCE LITERATURE** |
| old arXiv:1812.03788 theorem usable | **NO — source records proof error** |
| fixed polylog collar repairs quarter-power endpoint | **REFUTED for Burgess exponent family** |
| exceptional `k^{-beta_*}` weight supplies hidden power gain | **NO / asymptotically flat** |
| exceptional-conductor lower bound alone creates cancellation | **NO** |
| prime odd-conductor subpower collar (1000.1) | **NEW PROVED COMPONENT DELETION** |
| `q_o=dp` cofactor ledger (1000.28) | **NEW PROVED EXACT REDUCTION** |
| full squarefree-composite exact `K\asymp q_*^{1/4}` endpoint | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

> **G1000 quarter-power endpoint audit.** On the frozen G939/G940 matched actual-conductor corridor, the exact generic `K\asymp q_*^{1/4}` factor endpoint is not arbitrary-log negligible by any audited fixed-`r` Burgess theorem. The exact relative conductor defect at quarter power is `q_*^{1/(4r^2)}`; improved logarithmic factors do not change its sign, and even a fixed polylogarithmic enlargement of the interval cannot produce a fixed logarithmic saving under the optimal Burgess exponent envelope. The smooth physical weight has only bounded variation and no uniform zero moment; the exceptional exponent is flat because `(1-beta_*)log K=o(1)`; and the super-polylogarithmic exceptional-conductor lower bound only amplifies a negative conductor power once such a power already exists. There is, however, a genuine new special-conductor improvement: using the absolute-constant KSY prime-modulus refinement with a moving integer `r`, CRT splitting proves arbitrary-log deletion above a subpower collar `q_*^{1/4}(log q_*)^{1/4} exp(C_A sqrt((log q_*)(log log N)))` when the odd conductor is prime. More generally, for `q_o=dp`, splitting off the prime `p` incurs the exact cofactor margin `3 log d/4`; large composite cofactors prevent this from closing the full corridor. The weakest clean successor theorem is any uniform fixed negative conductor-power saving `q_*^{-delta}` for the literal smooth quarter-power physical `k` sum before positivity, because frozen G882 would convert it into arbitrary logarithmic deletion. H4 and binary Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
