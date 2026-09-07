# G1059 RESULT — strict-blind matched quarter-power H4 endpoint

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N`  
Durable child: `goldbach-g1059-260901`  
Logical session: `s_de043f3b3fd38b6ff3bbebf5`

## Verdict

\[
\boxed{
\begin{array}{c}
\textbf{AT THE EXACT PHYSICAL SCALE }K\asymp q_*^{1/4},\\[1mm]
\textbf{FIXED-}r\textbf{ BURGESS HAS NO CONDUCTOR-POWER SAVING,}\\[1mm]
\textbf{BUT THE SPECIAL H4 EXCEPTIONAL CHARACTER HAS A UNIFORM}\\
\textbf{CONDUCTOR-LOG SAVING }(\log q_*)^{-1/100}. 
\end{array}}
\]

More precisely, on the frozen G939 repaired matched actual-conductor corridor, let `chi_*` be the synchronized primitive real exceptional character of conductor `q_*`, with simple exceptional zero `beta_*`. For every literal smooth physical factor cell `k\asymp K` with

\[
K\asymp q_*^{1/4},
\]

G1059 proves the row estimate

\[
\boxed{
\left|
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right)
\right|
\ll_A
(\log q_*)^{-1/100}
K^{1-\beta_*}(1+\log K)(\log N)^{C_F}.
}
\tag{1059.1}
\]

The new saving is obtained before positivity, using only the still-live `chi_*(k)` sign. It uses no target averaging and does not reuse a Möbius, kappa, Buchstab, parity, or root-number sign.

The mechanism is special to the synchronized exceptional character:

1. Granville--Soundararajan Theorem 1.4 says that an order-two character sum as large as `x/\mathcal N`, with `\mathcal N\le(\log x)^{1/100}`, forces many zeros into a disk about `1` of radius `\asymp \mathcal M\log q/(\log x)^2`, once `\mathcal M\gg \mathcal N^8`.
2. Benli--Goel--Twiss--Zaman Corollary 1.1, combined with the H4 exceptional depth and the G939 actual-conductor bound, leaves only the one simple exceptional zero in a substantially larger disk about `1`.
3. At `x\asymp q_*^{1/4}`, the two facts contradict each other if `\mathcal N\le(\log q_*)^{1/100}`. Hence the partial sum gains `(\log q_*)^{-1/100}`, and Abel summation transfers the same relative gain to the literal G939 physical weight.

This is a genuine endpoint improvement over the G1000 conclusion that no useful generic Burgess endpoint estimate is known. It does **not** contradict G1000's central exponent calculation: ordinary fixed-`r` Burgess still has the exact positive relative defect

\[
\boxed{q_*^{1/(4r^2)}}.
\tag{1059.2}
\]

The logarithmic saving in (1059.1) is far too weak to close the H4 component. The complete G879/G939 physical restoration costs a fixed positive power of `\log N`, whereas every fixed power of `\log q_*` is only iterated-logarithmic on this corridor because

\[
\log q_*=O_A((\log\log N)^4).
\tag{1059.3}
\]

Therefore (1059.1) does not imply `O_A(XY(\log N)^{-A})` after full restoration.

The clean sufficient successor remains any fixed conductor-power saving `q_*^{-\delta}` at the literal quarter-power cell. More sharply, the weakest abstract sufficient gain `E(q_*,N)` is one satisfying

\[
\boxed{
\frac{-\log E(q_*,N)}{\log\log N}\longrightarrow+\infty
}
\tag{1059.4}
\]

uniformly along the synchronized exceptional corridor strongly enough to dominate the fixed restoration exponent. A fixed `q_*^{-\delta}` satisfies this because frozen G940/G999 give `q_*\gg_C(\log N)^C` for every fixed `C`.

A post-blind audit also finds a substantive range defect in G1001: its claimed `(\log\log N)^{-1/8}` character-sum gain applies Granville--Soundararajan Theorem 1.4 beyond that theorem's explicit hypothesis `\mathcal N\le(\log x)^{1/100}`. The available exceptional-conductor lower bound `q_*\gg_C(\log N)^C` does not imply `(\log\log N)^{1/8}\le(\log q_*)^{1/100}`; on the G939 corridor `\log q_*\ll(\log\log N)^4`, the opposite inequality holds at the endpoint scale for large `N`. Thus G1001's stated `1/8` gain is not promoted by G1059. Its qualitative zero-repulsion mechanism is sound, but the source-legal uniform gain certified here is `(\log q_*)^{-1/100}`.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. STRICT-BLIND gate and provenance

Before `outputs/G1059/PROVISIONAL.md` was written, G1059 obeyed the task fence literally:

- read only `00_RESEARCH_PROTOCOL.md`, G939, G940, G999, and primary character-sum / zero-repulsion sources;
- did **not** read G1000, G1001, Route430, or Route433;
- did **not** perform a broad repository search.

The strict-blind conclusion was frozen in `PROVISIONAL.md` before any forbidden comparison source was opened. The blind phase already found the endpoint `(\log q_*)^{-1/100}` mechanism independently.

Frozen/hash-valid positive project inputs used in the theorem are

```text
832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364  outputs/G939/RESULT.md
819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6  outputs/G940/RESULT.md
fa7678d06c9ad455ef606eeb1d1a805ea0d0b69641b37017a19c7ba7a537d034  outputs/G999/RESULT.md
```

All three were read-only at the G1059 audit.

After the provisional boundary, G1000, G1001, Route430, and Route433 were read for comparison. They are explicitly post-blind evidence, not inputs to the independent discovery.

Protocol/task hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
7b4e0118aeda75d53e81a222ce76adc0adfb6231edce1d08a2b87bb133609f22  tasks/G1059.md
```

No target average is used.

---

## 2. Certified physical starting point and chronology

Frozen G939 repairs the Fourier chronology of the matched exceptional third residue. Only after the residue-specific central/far `tau` bands are controlled is the full Fourier line restored, and the derivative expansion becomes a **literal physical** factor sum.

For one legal external matched state, the relevant row is

\[
S_A(K;m)
=
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right),
\tag{1059.5}
\]

where the ratio coordinate is exactly the physical one,

\[
\log\frac{k^2}{m}=\log\frac{k}{E_{\rm phys}}.
\tag{1059.6}
\]

G939 supplies uniformly on each smooth dyadic cell

\[
\boxed{
\|A\|_\infty+\int|A'(t)|\,dt
\ll
K^{-\beta_*}(1+\log K)(\log N)^{C_F}.
}
\tag{1059.7}
\]

The same-seminorm unsigned envelope is

\[
K^{1-\beta_*}(1+\log K)(\log N)^{C_F}.
\tag{1059.8}
\]

The exact physical sign chronology is unchanged from G939/G940. The factor-side Möbius sign has already been consumed in creating the exceptional pole. G1059 uses only `chi_*(k)` in the character-sum estimate. After Abel summation establishes (1059.1), the row is put inside an absolute value and the remaining target-sharing, one-count, localizer, parity/mask and conductor families are restored positively. No sign is used twice.

**Status:** frozen exact input and chronology.

---

## 3. Exact Burgess endpoint obstruction

Heath-Brown's current primary source, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2, gives for a primitive character modulo a cube-free modulus, fixed integer `r`, and suitable `H`, the standard estimate

\[
|S(M;H)|
\ll_{r,\varepsilon}
H^{1-1/r}q^{(r+1)/(4r^2)+\varepsilon}.
\tag{1059.9}
\]

G940/G999 source-legally use the maximal-prefix form needed for weighted Abel summation. At the exact endpoint

\[
H=q^{1/4},
\]

the ratio to the trivial length is

\[
H^{-1/r}q^{(r+1)/(4r^2)}
=q^{-1/(4r)}q^{(r+1)/(4r^2)}
=\boxed{q^{1/(4r^2)}}.
\tag{1059.10}
\]

Thus every fixed `r` leaves a positive conductor power. The ordinary Burgess family therefore cannot produce even a fixed negative power of `\log q` at exact quarter power merely by sharpening logarithmic factors.

This part agrees with post-blind G1000 and is an exact exponent calculation, not a heuristic impossibility theorem for all future methods.

**Status:** primary-source literature + proved algebraic obstruction.

---

## 4. Exceptional H4 scales on the actual-conductor corridor

Put

\[
\mathcal L:=\log N,
\qquad
\ell:=\log\mathcal L=\log\log N,
\qquad
\delta_*:=1-\beta_*.
\]

Frozen G939 gives on the matched actual-conductor corridor

\[
\boxed{
\delta_*\ll_A\mathcal L^{-73/100},
\qquad
\log q_*\ll_A \ell^4.
}
\tag{1059.11}
\]

Hence

\[
\delta_*\log q_*\to0.
\tag{1059.12}
\]

For all sufficiently large synchronized conductors, `q_*>400000` and

\[
\beta_*>1-\frac1{10\log q_*},
\]
so the explicit Deuring--Heilbronn theorem below applies.

Frozen G940/G999 additionally give the ineffective but asymptotically sufficient lower bound

\[
\boxed{
q_*\gg_{A,C}\mathcal L^C
\quad\text{for every fixed }C>0.
}
\tag{1059.13}
\]

This lower bound is used only in the successor-theorem discussion. It is not needed to manufacture the endpoint logarithmic saving.

---

## 5. Primary Deuring--Heilbronn exclusion disk

G1059 directly audited the current primary source

K. Benli, S. Goel, H. Twiss, A. Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3.

The arXiv record checked on 2026-09-01 lists v3, last revised 2026-01-08, and a related Proc. AMS DOI; no later version or withdrawal is listed.

Their Corollary 1.1 states that for `T>=4`, `q>400000`, and a real exceptional zero `beta_1>1-1/(10 log q)` of

\[
\mathscr L_q(s)=\prod_{\chi\bmod q}L(s,\chi),
\]

every **other** zero `rho=beta+i gamma` with `beta>1/2`, `|gamma|<=T` satisfies

\[
\beta<1-
\frac{
\log\!\left(
\dfrac{1/16}{(1-\beta_1)(10\log q+\log T+107)}
\right)
}{10\log q+\log T+107}.
\tag{1059.14}
\]

Take `q=q_*`, `beta_1=beta_*`, and `T=4`. From (1059.11),

\[
\log\frac1{\delta_*(10\log q_*+O(1))}
\ge
\frac{73}{100}\ell-O_A(\log\ell),
\]
so for sufficiently large `N`, every other zero in the relevant low-height strip satisfies

\[
\boxed{
1-\Re\rho
\gg_A
\frac{\ell}{\log q_*}.
}
\tag{1059.15}
\]

In particular, since `log q_*<<_A ell^4`, one may record the weaker but convenient conductor-only form

\[
1-\Re\rho\gg_A(\log q_*)^{-3/4}.
\tag{1059.16}
\]

The standard exceptional zero itself is simple. Therefore a disk

\[
|s-1|<c_A\frac{\ell}{\log q_*}
\tag{1059.17}
\]

with a sufficiently small fixed `c_A>0` contains at most the one zero `beta_*`.

**Status:** current-primary literature + proved H4 scale attachment.

---

## 6. Granville--Soundararajan forces a conductor-log saving at quarter power

G1059 directly audited the current primary source

A. Granville, K. Soundararajan, *Large character sums: Burgess's theorem and zeros of L-functions*, arXiv:1501.01804v2.

The arXiv record checked on 2026-09-01 lists v2, last revised 2017-06-20, with no later version or withdrawal.

Their Theorem 1.4 says the following. Let `chi mod q` be primitive of order `k`,

\[
\exp(\sqrt{\log q})\le x\le\sqrt q,
\qquad
|S(x,\chi)|=x/\mathcal N,
\qquad
1\le\mathcal N\le(\log x)^{1/100}.
\tag{1059.18}
\]

There is an absolute constant `c>0` such that whenever

\[
\frac12\log x\ge\mathcal M\ge(c\mathcal N)^{2k^2},
\tag{1059.19}
\]

the disk centered at `1` of radius

\[
\boxed{
R_{GS}=\frac{\mathcal M\log q}{(\log x)^2}
}
\tag{1059.20}
\]

contains at least `\mathcal M/400` zeros of `L(s,chi)`, counted with multiplicity. For order two, the exponent in (1059.19) is exactly `8` and the disk is centered at `1` with no phase shift.

Now take `chi=chi_*` and any

\[
x\asymp q_*^{1/4}
\tag{1059.21}
\]

with fixed implied constants. The source range in (1059.18) is automatic for sufficiently large `q_*`.

Assume for contradiction that

\[
|S(x,\chi_*)|\ge \frac{x}{(\log x)^{1/100}}.
\tag{1059.22}
\]

Writing `|S|=x/\mathcal N`, this gives exactly the source-legal range

\[
\mathcal N\le(\log x)^{1/100}.
\]

Choose

\[
\mathcal M=C_0\max\{1,\mathcal N^8\},
\tag{1059.23}
\]

where `C_0` is a fixed absolute constant large enough to dominate the source constant in (1059.19) and to ensure `\mathcal M/400>1`. Since

\[
\mathcal N^8\le(\log x)^{8/100},
\]
we have for large `q_*`

\[
\mathcal M\le\tfrac12\log x.
\]

Because `log x\asymp log q_*`, the forced zero disk has

\[
R_{GS}
\ll
(\log q_*)^{8/100}
\frac{\log q_*}{(\log q_*)^2}
=
\boxed{(\log q_*)^{-23/25}}.
\tag{1059.24}
\]

But from (1059.16) the Deuring--Heilbronn exclusion radius for every zero other than `beta_*` is

\[
\gg_A(\log q_*)^{-3/4}.
\tag{1059.25}
\]

Since

\[
-\frac{23}{25}< -\frac34,
\]
we have

\[
R_{GS}=o\!\left((\log q_*)^{-3/4}\right).
\]

Thus, for sufficiently large `N`, the Granville--Soundararajan disk lies strictly inside a disk containing at most the one simple zero `beta_*`, while Theorem 1.4 forces more than one zero there. Contradiction.

Therefore, uniformly for fixed-factor quarter-power points,

\[
\boxed{
\left|\sum_{n\le x}\chi_*(n)\right|
\ll_A
\frac{x}{(\log q_*)^{1/100}},
\qquad x\asymp q_*^{1/4}.
}
\tag{1059.26}
\]

The exponent `1/100` here is not claimed optimal. It is the explicit source-legal amplitude ceiling printed in Granville--Soundararajan Theorem 1.4. G1059 deliberately does not extrapolate beyond it.

**Status:** new proved lemma from two directly audited primary theorems and frozen H4 scale bounds.

---

## 7. From prefixes to the literal weighted physical cell

A dyadic physical cell `k\asymp K`, `K\asymp q_*^{1/4}`, is supported in a bounded union of intervals whose endpoints are all fixed multiples of `K`. For every such endpoint, (1059.26) applies. Hence differencing two prefix sums gives

\[
\boxed{
\sup_{I\subset[cK,CK]}
\left|\sum_{n\in I}\chi_*(n)\right|
\ll_A
\frac{K}{(\log q_*)^{1/100}}.
}
\tag{1059.27}
\]

Let

\[
A(k)=(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right).
\]

Abel summation with (1059.7) and (1059.27) yields

\[
\begin{aligned}
|S_A(K;m)|
&\ll
\frac{K}{(\log q_*)^{1/100}}
\left(\|A\|_\infty+\int|A'|\right)\\
&\ll_A
(\log q_*)^{-1/100}
K^{1-\beta_*}(1+\log K)(\log N)^{C_F},
\end{aligned}
\]

which is (1059.1).

This is a relative saving against the same physical seminorm envelope used by G939/G940. The one-count remains literal and untouched: the estimate is uniform in each legal external state and no external state is duplicated into an averaging ensemble.

**Status:** proved component row estimate.

---

## 8. Why the endpoint log saving does not close H4

Frozen G939/G999 show that after the row estimate, restoring the target-sharing `h` family, tensor/Fourier labels, parity/mask data, localizers, one-count data, and the residue repair costs at most

\[
(\log N)^{C_{\rm rest}(A)}
\tag{1059.28}
\]

for one fixed finite exponent at any requested fixed final accuracy `A`.

The G1059 endpoint gain gives only

\[
(\log q_*)^{-1/100}.
\]

By the upper bound (1059.3), this is at best an iterated-logarithmic factor; it cannot dominate a positive power of `\log N`. In particular

\[
(\log N)^{C_{\rm rest}}
(\log q_*)^{-1/100}
\not\ll_A
(\log N)^{-A}
\]

uniformly from the maintained hypotheses.

Thus G1059 improves the scalar endpoint row but does **not** delete the full endpoint H4 component.

---

## 9. Post-blind audit of G1000 and G1001

Only after `PROVISIONAL.md` was frozen did G1059 read G1000/G1001 and Route430/433.

### 9.1 G1000

G1000 correctly identifies the fixed-`r` Burgess defect `1/(4r^2)`, the failure of fixed polylogarithmic collars in the generic Burgess exponent family, and a special prime-conductor moving-`r` subpower collar. Those conclusions survive.

However, its broad sentence that known exceptional-zero constraints do not create endpoint cancellation is too pessimistic for the **special synchronized H4 character**. G1059 shows that combining large-sum-forces-zeros with Deuring--Heilbronn does create the logarithmic factor (1059.26). This does not provide G1000's desired arbitrary-log deletion and does not supply a fixed negative conductor power.

### 9.2 G1001

G1001 independently identifies the same qualitative mechanism: Deuring--Heilbronn plus Granville--Soundararajan. It claims

\[
|S(x,\chi_*)|\ll x(\log\log N)^{-1/8}
\]

on fixed sub-quarter corridors by taking the Granville--Soundararajan zero-count parameter `\mathcal M\asymp\log\log N`, which would allow `\mathcal N\asymp(\log\log N)^{1/8}` from the lower condition `\mathcal M\gg\mathcal N^8`.

The missing source condition is the one printed in Theorem 1.4 itself:

\[
\boxed{\mathcal N\le(\log x)^{1/100}.}
\tag{1059.29}
\]

The statement in G1001 that `(\log\log N)^{1/8}` lies below this ceiling is not implied by its conductor bounds. On the actual G939 corridor, with `x\asymp q_*^{1/4}` and

\[
\log q_*\ll_A(\log\log N)^4,
\]
one has

\[
(\log x)^{1/100}
\ll_A
(\log\log N)^{1/25},
\]
which is asymptotically **smaller** than `(\log\log N)^{1/8}`. Thus the `1/8` amplitude range exceeds the theorem's explicit hypothesis.

The newer Kerr--Klurman--Thorner character corollary retains the same amplitude ceiling `\mathcal N\le(\log x)^{1/100}`; at the fixed exponent `x\asymp q_*^{1/4}`, its improved geometric localization does not remove this obstruction.

Therefore G1059 does not promote G1001's `(\log\log N)^{-1/8}` theorem. The source-legal conclusion available uniformly at the exact endpoint is (1059.26).

**Status:** post-blind hostile correction.

---

## 10. Sharp obstruction and weakest sufficient successor

The endpoint state is now more precise than “Burgess fails.” The literal scalar physical character sum enjoys a small special-character gain, but the gain is only conductor-logarithmic:

\[
\boxed{
\text{known source-legal relative gain at }K\asymp q_*^{1/4}:
\quad (\log q_*)^{-1/100}.
}
\tag{1059.30}
\]

The maintained physical restoration needs a gain whose logarithm is large on the `\log\log N` scale. If a successor theorem gives a uniform relative factor `E(q_*,N)`, the exact asymptotic sufficient condition is that for every requested fixed accuracy and its corresponding fixed restoration exponent,

\[
E(q_*,N)(\log N)^{A+C_{\rm rest}(A)+2}\to0.
\tag{1059.31}
\]

A convenient target-independent formulation is (1059.4):

\[
-\log E(q_*,N)\,/\,\log\log N\to\infty.
\]

The cleanest sufficient theorem is therefore still a fixed conductor-power saving

\[
\boxed{
|S_A(K;m)|
\ll
q_*^{-\delta}
K^{1-\beta_*}(1+\log K)(\log N)^{C_F}
}
\tag{1059.32}
\]

for some fixed `\delta>0`, uniformly over all legal external matched states at `K\asymp q_*^{1/4}`. Because `q_*\gg_C(\log N)^C` for every fixed `C`, (1059.32) would pay every fixed restoration cost.

More generally, a subpower factor such as

\[
\exp\!\left(-c\sqrt{(\log q_*)(\log\log N)}\right)
\]

would also suffice along the synchronized conductor scale since `\log q_*/\log\log N\to\infty`; a fixed power of `\log q_*` never suffices.

No theorem of the required full generic strength is established here.

---

## 11. Diagnostics

`outputs/G1059/CHECKER.py` is standard-library only and records finite algebraic diagnostics:

```text
G1059 DIAGNOSTIC CHECK PASS
burgess_endpoint_defect_checks 99
g1001_source_range_counterchecks 6
gs_vs_dh_exponent_check 1
finite checks are diagnostic only
```

It checks:

1. the exact fixed-`r` Burgess quarter-power defect `1/(4r^2)` for `2<=r<=100`;
2. the exponent mismatch behind the G1001 source-range defect;
3. the strict exponent separation `23/25>3/4` used to place the Granville--Soundararajan disk inside the Deuring--Heilbronn exclusion disk.

Finite checks are diagnostic only; Sections 3--7 contain the proof.

---

## 12. Primary-source audit

Primary/current sources used positively:

1. **D. R. Heath-Brown**, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2. Directly read from the preserved current v2 text. The current record remains v2, revised 2012-05-08. Used only for the exact generic endpoint obstruction.
2. **A. Granville and K. Soundararajan**, *Large character sums: Burgess's theorem and zeros of L-functions*, arXiv:1501.01804v2. Current arXiv record checked 2026-09-01: v2, last revised 2017-06-20. Theorem 1.4 was read with its full range, including `\mathcal N\le(\log x)^{1/100}` and the order-two exponent `8`.
3. **K. Benli, S. Goel, H. Twiss, A. Zaman**, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3. Current arXiv record checked 2026-09-01: v3, last revised 2026-01-08; related Proc. AMS DOI `10.1090/proc/17450`. Corollary 1.1 was read directly with constants `10,1,107,1/16`.
4. **B. Kerr, O. Klurman, J. Thorner**, *Zeros of L-functions and large partial sums of Dirichlet coefficients*, arXiv:2408.03938v1. Read post-blind as an audit source only. Its character corollary still assumes `\mathcal N\le(\log x)^{1/100}` and therefore does not repair the G1001 range defect.

No correction or withdrawal affecting the positively used statements was found in the current source records checked on 2026-09-01.

---

## 13. Claim-status ledger

| Claim | G1059 status |
|---|---|
| G939 full-line physical `k` reconstruction | **frozen proved input** |
| physical one-count / sign chronology | **preserved exactly** |
| fixed-`r` Burgess endpoint defect `1/(4r^2)` | **PROVED** |
| generic fixed-`r` Burgess gives a negative conductor power at `K=q_*^(1/4)` | **NO** |
| BGTZ low-height exclusion disk around `1` | **CURRENT PRIMARY-SOURCE + PROVED H4 ATTACHMENT** |
| GS order-two large-sum-forces-zeros theorem | **CURRENT PRIMARY-SOURCE** |
| endpoint prefix saving `(log q_*)^-1/100` | **NEW PROVED LEMMA** |
| weighted literal physical endpoint cell has same relative saving | **NEW PROVED COMPONENT ESTIMATE** |
| endpoint fixed conductor-power saving `q_*^-delta` | **NOT ESTABLISHED / OPEN** |
| endpoint arbitrary-log H4 deletion | **NO / OPEN** |
| G1000 claim that no generic Burgess endpoint deletion exists | **PASS** |
| G1000 broad statement that exceptional-zero constraints create no endpoint cancellation | **TOO STRONG; repaired by (1059.26)** |
| G1001 `(loglog N)^-1/8` theorem under cited GS Thm. 1.4 | **SOURCE-RANGE GAP / NOT PROMOTED** |
| fixed power of `log q_*` sufficient for full H4 restoration | **NO** |
| fixed `q_*^-delta` successor sufficient | **YES** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing statement

> **G1059 strict-blind matched quarter-power theorem and audit.** Start from the frozen G939 repaired matched actual-conductor residue at one fixed adversarial even target, where the literal physical factor cell `k\asymp K` carries the still-live primitive real exceptional sign `chi_*(k)` before positivity. At the exact scale `K\asymp q_*^(1/4)`, fixed-`r` Burgess is genuinely non-saving: its relative conductor exponent is exactly `+1/(4r^2)`. Nevertheless the synchronized exceptional zero creates a special logarithmic endpoint gain. G939 supplies `1-beta_* << (log N)^(-73/100)` and `log q_* << (loglog N)^4`. The current Benli--Goel--Twiss--Zaman explicit Deuring--Heilbronn theorem then leaves only the simple exceptional zero in a disk about `1` of radius `>> (loglog N)/log q_*`, hence at least `>> (log q_*)^(-3/4)`. If an order-two prefix sum at `x\asymp q_*^(1/4)` were as large as `x/(log q_*)^(1/100)`, Granville--Soundararajan Theorem 1.4, within its explicit amplitude range, would force more than one zero into a disk of radius `<< (log q_*)^(-23/25)`, strictly inside that Deuring--Heilbronn exclusion disk. This contradiction proves `S(x,chi_*) << x/(log q_*)^(1/100)`. Differencing prefixes and Abel summation through the G939 physical variation bound gives the same relative `(log q_*)^-1/100` saving for every literal quarter-power physical cell. The saving is genuine but only iterated-logarithmic and cannot pay the fixed positive powers of `log N` in the complete H4 restoration, so no endpoint component deletion follows. Post-blind, G1059 also finds that G1001's claimed `(loglog N)^-1/8` gain exceeds the explicit Granville--Soundararajan hypothesis `mathcal N <= (log x)^(1/100)` and is therefore not promoted; Kerr--Klurman--Thorner retains the same amplitude ceiling. A fixed `q_*^-delta` endpoint gain, or any uniform factor whose negative logarithm dominates `loglog N`, remains sufficient. H4 and binary Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
