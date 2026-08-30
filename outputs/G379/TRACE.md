# G379 TRACE — end-to-end H5 integration audit for the G366 lower-prime component

Date: 2026-08-30
Durable child: `goldbach-g379-260830`
Logical session: `s_e1d1eed8a643aed59747e440`
Active run: `r_15cb1f64d3b059542ff8bfb1`
Write boundary: **only `outputs/G379/`**.

No Lean/lake command is used. No push is performed. Goldbach remains OPEN.

## T00 — protocol / independence / bind

Started a NEW Local Shell MCP durable logical session in Goal mode and bound

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g379-260830 --session-id s_e1d1eed8a643aed59747e440
```

which returned

```text
goldbach-g379-260830 session=s_e1d1eed8a643aed59747e440
```

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G379.md`;
- G366 RESULT/TRACE;
- Routes135/138/141/142/143/146/147;
- G350/G353/G356/G368/G369/G370;
- the primary FS/Baker/Maynard/Bettin--Chandee sources listed below.

G379 is not a blind sibling duplicate; its task explicitly requires G366 and the comparison children. I did **not** read G377/G378 sibling audits.

## T01 — governing H5 hierarchy before G366

Write

\[
A=N^\alpha,\qquad M=N^\beta.
\]

The relevant square-root H5 slice is `alpha=1/2`.

1. Route135 hostile-certifies complete transformed smooth-box deletion strictly inside the BC polygon. At `alpha=1/2`, every fixed-margin box with
   \[
   \beta<10/19
   \]
   is already gone, including zero mode and all nonzero material frequencies.

2. Route138 + hostile coefficient audits give Maynard centered discrepancy on a deterministically selected **reduced factorable modulus** anatomy. At `alpha=1/2` the literal source-margin interval is
   \[
   2/5+3\varepsilon_M<\beta<3/5-3\varepsilon_M.
   \]
   Route142 directly cancels the principal term on every reduced modulus subfamily in the fixed-power H5 geometry. Therefore reduced factorable anatomy is **completely deleted** throughout that fixed-margin Maynard interval. Route141 gives the dual SW orientation but no additional beta range at `alpha=1/2`.

3. Route143 hostile-certifies the full post-descent peeled-prime component with `P>=Q` for
   \[
   10/19<\beta<13/24
   \]
   with fixed margin. This is a component theorem, not a whole M-strip theorem.

4. G350 proves the reduced **nonfactorable** modulus complement has positive density/harmonic mass and is not a sparse error. Route142 kills its principal term, but its centered/nonzero anatomy remains unless another component theorem applies.

Thus G366 can create genuinely new H5 mass deletion only inside the **reduced nonfactorable, nonzero, lower-prime** anatomy. On the reduced factorable branch it is redundant because the whole selected anatomy is already deleted by Route138+142.

## T02 — direct primary audit of Fouvry--Shparlinski

Primary PDF:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

For reliable PDF review, the relevant pages were text-extracted and visually rendered under the owned directory `outputs/G379/sources/`; see `fs_2011_relevant_pages.txt` and the `fs_page_*.png` renders.

The decisive source facts survive direct checking:

### Lemma 2.4, printed p.295
The double reciprocal sum is

\[
\mathcal S(a,q,\beta,L,M,(M_\ell))
=\sum_{\ell\le L,(\ell,q)=1}
\left|\sum_{m\le M_\ell,(m,q)=1}
\beta_m e_q(a\overline{\ell m})\right|.
\]

For arbitrary finite complex coefficients, the bound depends on the coefficient only through `||beta||_infinity`. Thus the second variable is genuinely an arbitrary coefficient slot. Corollary 2.6 keeps the same interface in the q-average.

### Lemma 2.7, printed p.296
Again the coefficient enters only through `||beta||_infinity`.

### Theorem 3.3, printed p.301
For `1<=x<=Q^(3/2)`,

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon.
\]

### Theorem 3.3 proof, printed pp.302--303
The proof uses Vaughan's `W_1,...,W_4`. In the bilinear terms the nonprime coefficient is only divisor-bounded (`|beta_m|<=tau(m)` in the source proof). This confirms the key G366 proof-level premise: a divisor-bounded signed residual coefficient may remain inside the Vaughan/reciprocal estimate rather than being absolutely restored as a full linear R-family.

Therefore the central G366 source interface is **not a false black-box extrapolation**.

## T03 — direct primary audit of Baker / Maynard / Bettin--Chandee

### Baker
Primary publisher PDF:
`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`, SHA-256
`2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.

Theorem 2 is for the reciprocal-prime average with the prime length in the literal range

\[
Q^{1/2}\le x\le 2Q,
\]

and gives the q-average bound with terms `Q^(11/10)x^(4/5)` and `Q x^(11/12)` up to `Q^eps`. Thus strict `p<Q^(1/2)` is outside Baker's theorem.

### Maynard
Primary TeX:
`outputs/G127/sources/maynard_III/Uniform.tex`, SHA-256
`E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1`.

Definition `eq:SiegelWalfisz`, printed p.8, is uniform in the auxiliary coprimality parameter. Proposition `prpstn:Zhang` (Prop.5.3), printed p.9, assumes one divisor-bounded SW coefficient and one divisor-bounded arbitrary coefficient, averages the complete factorable modulus family, and estimates the **centered** product-progression discrepancy. Its exact inequalities are

\[
Q_1^7Q_2^{12}<x^{4-10\varepsilon},
\qquad
x^{2\delta+\varepsilon}Q_1<N_0<x^{1-\varepsilon}/Q_1.
\]

This confirms the Route138 theorem-facing structure and its fixed source margin.

### Bettin--Chandee
Primary TeX:
`outputs/G56/bettin_chandee_primary.tex`, SHA-256
`6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.

Theorem `thm:boundTri` is explicitly for arbitrary coefficient arrays and gives

\[
\|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
+(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right).
\]

This is consistent with the hostile-certified Route135 BC polygon used as the whole-box base region.

## T04 — G366 primitive collar survives the source audit

In the primitive squarefree lower-prime cell put

\[
RP=Q^{1+h},\qquad P=Q^\sigma,\qquad R=Q^{1+h-\sigma}.
\]

G366 keeps the signed residual in the FS arbitrary coefficient slot. For `W4`, it groups

\[
t=rm,
\qquad
\gamma_t=\sum_{rm=t}\kappa(r)\beta_m,
\]

and

\[
|\gamma_t|\le d_4(t)Q^{o(1)}.
\]

The G366 Vaughan ledger gives, for `W2/W3`,

\[
D_1(\ell)=15/8+3h/4+\ell/4,
\]
\[
D_2(\ell)=2+h-\sigma/4+\ell/4,
\]
\[
D_3=7/4+3h/4+\sigma/4,
\qquad
D_4=15/8+h,
\]

and `W4` is saving on

\[
3h<\ell<1-3h.
\]

A Vaughan split exponent `c` can be chosen with

\[
3h<c<\min(\sigma-4h,(1-6h)/2)
\]

precisely under the clean sufficient fixed-margin conditions

\[
\boxed{h<1/12,\qquad 7h<\sigma<1-3h.}
\tag{379.1}
\]

The primary FS coefficient interface needed for these steps is valid. I therefore classify the stated smooth/separated **primitive squarefree G366 collar as surviving G379's direct source audit**.

At `Q=N^(1/2)`, `M=N^beta`, `P=N^tau`, (379.1) becomes

\[
\boxed{1/2<\beta<13/24,
\qquad
L_\beta<\tau<U_\beta,}
\tag{379.2}
\]

where

\[
L_\beta:=7\beta-7/2,
\qquad
U_\beta:=2-3\beta.
\]

Every inequality is used with fixed positive margin.

## T05 — old primitive Baker/FS overlap and exact crossing points

After restoring the residual `r` in the primitive squarefree layer, Baker gives

\[
E_{B,1}=\beta+11/20-\tau/5,
\qquad
E_{B,2}=\beta+1/2-\tau/12.
\]

Together with the theorem floor `tau>=1/4`, Baker is power-saving exactly above

\[
\boxed{
B_\beta:=\max(1/4,\,5\beta-9/4,\,12\beta-6),
}
\tag{379.3}
\]

again with fixed margin from equality. On the current strip,

\[
B_\beta=
\begin{cases}
5\beta-9/4,&\beta<15/28,\\
12\beta-6,&\beta>15/28.
\end{cases}
\tag{379.4}
\]

The old black-box Fouvry--Shparlinski lower-prime thresholds are

\[
F_\beta:=\max(5\beta/2-7/8,\,6\beta-11/4),
\]

and the exact checker verifies

\[
F_\beta\ge B_\beta
\]

throughout `10/19<beta<13/24`. Thus black-box FS contributes no primitive lower-prime cell that Baker does not already cover. FS remains essential on the `P>=Q` upper component through Route143.

Two exact crossings organize the primitive lower-prime partition:

\[
\boxed{U_\beta=B_\beta\iff\beta=17/32,}
\tag{379.5}
\]

and

\[
\boxed{L_\beta=1/4\iff\beta=15/28.}
\tag{379.6}
\]

At the four reference points:

```text
beta=10/19: L=7/38, U=8/19, B=29/76
beta=17/32: L=7/32, U=B=13/32
beta=15/28: L=1/4, U=11/28, B=3/7
beta=13/24: L=7/24, U=3/8, B=1/2
```

These identities are checked exactly in `outputs/G379/checker.py`.

## T06 — disjoint primitive squarefree lower-prime tagged partition

Use the exact prime-peel identity on squarefree `u>1`:

\[
\kappa(u)
=-\frac{2}{\log u}
\sum_{p\mid u}\kappa(u/p)\log p.
\tag{379.7}
\]

For disjoint bookkeeping, the natural universe is the **tagged pair `(u,p)`**, not `u` alone. A given `u` occurs once for every `p|u`. The family multiplicity is only `omega(u)=N^{o(1)}` and there are only `O(log N)` dyadic P-scales, so a fixed power saving survives restoration of all controlled tags. But controlling some tags is not the same as deleting the original u-packet.

Now restrict to the reduced nonfactorable, primitive squarefree root and `P<Q`, i.e. `tau<1/2`.

### A. `10/19<beta<17/32`
One has

\[
L_\beta<B_\beta<U_\beta<1/2.
\]

The disjoint open-limit regions are:

- `tau<=L_beta`: **deep-small survivor**;
- `L_beta<tau<=B_beta`: **new G366-only deletion** (Baker has no power saving yet);
- `B_beta<tau<U_beta`: **G366/Baker overlap**;
- `U_beta<=tau<1/2`: **old Baker-only deletion**;
- `tau>=1/2`: **old Route143 upper/giant component**.

The G366 boundary lines `tau=L_beta,U_beta` are not promoted. The Baker equality `tau=B_beta` has no Baker saving, but because `B_beta<U_beta` here it lies inside G366 and is covered by the G366 theorem with margin from its own boundaries.

### B. `beta=17/32`
The lines meet at

\[
U_\beta=B_\beta=13/32.
\]

There is no open overlap: G366 deletes `L_beta<tau<U_beta`, Baker deletes `tau>B_beta`, and theorem-boundary collars remain at equality.

### C. `17/32<beta<13/24`
Now

\[
L_\beta<U_\beta<B_\beta<1/2.
\]

The disjoint regions are:

- `tau<=L_beta`: **deep-small survivor**;
- `L_beta<tau<U_beta`: **new G366-only deletion**;
- `U_beta<=tau<=B_beta`: **new explicit middle survivor gap**;
- `B_beta<tau<1/2`: **old Baker-only deletion**;
- `tau>=1/2`: **old Route143 upper/giant component**.

Hence G366 materially shrinks the lower-prime obstruction, but does not eliminate it.

## T07 — exact all-small interaction: G366 penetrates tags, not the whole core

Strict all-small means every peeled prime satisfies

\[
P<Q^{1/2},
\qquad \tau<1/4.
\]

Equation (379.6) implies:

- for `10/19<beta<15/28`, the G366 collar reaches into the tagged all-small range `L_beta<tau<1/4`;
- for `beta>=15/28`, it does not reach strict all-small tags at all.

However a stronger exact guardrail prevents overclaiming even in the first range. The equation

\[
\beta/3=L_\beta
\]

has solution

\[
\beta=21/40<10/19.
\]

Therefore throughout the live strip

\[
\boxed{\beta/3<L_\beta.}
\tag{379.8}
\]

Every strict all-small squarefree `u~N^beta` with beta>1/2 has at least three prime factors, hence its smallest prime factor satisfies

\[
\tau_{\min}\le\beta/3<L_\beta.
\tag{379.9}
\]

So **every** all-small u has at least one deep-small prime-peel tag outside the G366 collar. Thus G366 does not completely delete any all-small u-packet merely by summing all its controlled prime tags. This is fully consistent with G356/G370: the all-small prime peel recombines exactly to kappa(u) and the canonical balanced selector remains the honest unresolved object.

## T08 — nonprimitive gcd descent: G366 does not monotonically improve

This is the main negative correction to any naive promotion of G366.

Start from the root `Q=N^(1/2)`, `M=N^beta`, `P=N^tau`. Let the phase numerator share

\[
D=N^\lambda
\]

with the modulus, and descend to

\[
q'=N^{1/2-\lambda}.
\]

Relative to `q'`, the G366 normalized parameters become

\[
h'=\frac{\beta}{1/2-\lambda}-1,
\qquad
\sigma'=\frac{\tau}{1/2-\lambda}.
\]

Translating the three G366 inequalities gives the exact admissible descent ceiling

\[
\boxed{
\lambda<d_G(\beta,\tau):=
\min\left(
\frac12-\frac{12}{13}\beta,
\frac{\tau-7\beta+7/2}{7},
\frac{2-3\beta-\tau}{4}
\right).
}
\tag{379.10}
\]

Positive phase gcd therefore **shrinks** the G366 collar in normalized coordinates; it is false to import the statement “descent only improves” from the old Baker/FS exponent ledger into G366.

For Baker at the descended modulus, the prime theorem requires

\[
\lambda\ge1/2-2\tau,
\qquad
\lambda\le1/2-\tau,
\]

and the two restored exponent conditions require

\[
\lambda>rac{10\beta-9/2-2\tau}{11},
\qquad
\lambda>\beta-1/2-\tau/12.
\]

Thus Baker begins at

\[
\boxed{
d_B(\beta,\tau):=
\max\left(0,\frac12-2\tau,
\frac{10\beta-9/2-2\tau}{11},
\beta-\frac12-\frac\tau{12}\right).
}
\tag{379.11}
\]

Route143's upper-prime branch begins once

\[
P\ge q',
\qquad
\lambda\ge1/2-\tau.
\tag{379.12}
\]

A concrete exact gap occurs at the first BC wall parameters

\[
\beta=10/19,\qquad \tau=1/4.
\]

The checker gives

\[
\boxed{d_G=5/532<d_B=5/209<1/4.}
\tag{379.13}
\]

Hence the descent interval between the G366 ceiling and Baker onset is genuinely not covered by these mechanisms. This single explicit witness is enough to refute a complete nonprimitive G366 promotion.

The phase-gcd divisor family itself costs only `N^{o(1)}` (divisors of the fixed numerator for a fixed frequency), so the issue is theorem geometry, not family count.

## T09 — squarepart and outer gcd layers

The old Baker ledger of G353 has favorable coefficients in the squarepart/gcd exponents and therefore its **own** legal Baker subwindows remain valid after those layers are restored. Route143 is already hostile-certified as a full post-descent upper-prime component and likewise includes its own squarepart/too-giant restoration.

The new G366 proof is different. Its saving is obtained by inserting the signed squarefree residual into a specific FS/Vaughan coefficient slot with the root normalization (379.1). G366 itself explicitly does not restore `g,h,g1,v` or the nonprimitive phase. No primary theorem checked in G379 supplies the missing uniform squarepart restoration for the G366 lower collar. Therefore:

- **G366-new deletion is certified only on its stated primitive squarefree root layer** (`g=h=v=1` in the Route139 normalization, after the precise separated smooth packet);
- lower-prime cells with nontrivial squarepart or other outer gcd anatomy are **not newly deleted by G366**;
- they remain subject only to pre-existing Baker/Route143 coverage where those older full ledgers apply.

This is deliberately conservative and prevents using polynomial squarepart family size against a power saving that was never proved uniform in that parameter.

## T10 — `u=1` endpoint

The prime-peel identity (379.7) is undefined for `u=1`, so this endpoint is split separately. G353 gives the direct dimension estimate

\[
E_{u=1}=\alpha+\beta/2-3\delta/2-\eta/2.
\]

At `alpha=1/2`, even in the worst root layer,

\[
E_{u=1}=1/2+\beta/2<1
\]

for every `beta<1`. Thus `u=1` is harmless throughout the present `10/19<beta<13/24` collar. This deletion does not use G366.

## T11 — factor-selection multiplicity and principal-term ledger

### Maynard modulus factor selection
Route138/G349 uses a deterministic selected factorization of the reduced squarefree modulus. Maynard averages the complete selected `q1,q2` family, so there is no polynomial restoration over all possible factorizations. The complementary “not selected/factorable” anatomy is disjoint by construction.

### Prime-peel selection
The prime peel is not a unique selection. Equation (379.7) is an exact sum over every prime divisor. Therefore all G366/Baker/Route143 statements are best interpreted first on tagged `(u,p)` cells. Restoring controlled tags loses only `N^{o(1)}`/polylog complexity, but does not delete a u-fiber if an uncontrolled tag survives; (379.9) makes this obstruction universal for the strict all-small fiber.

### Principal terms
The complete Route135 zero mode remains globally closed and is not reopened. For anatomy-by-anatomy deletion, however, one must not borrow that global cancellation sectorwise.

Route142 solves precisely this bookkeeping issue on the **reduced** side: after tensor separation, every selected reduced subfamily has principal contribution `O_J(NL^{-J})`. Hence:

- reduced factorable = centered Maynard discrepancy + Route142 principal => complete selected-anatomy deletion;
- reduced nonfactorable = Route142 removes only the principal; the surviving object is centered/nonzero discrepancy/components;
- nonreduced `(a,N)>1` = Route142 does not apply sectorwise. Its principal may participate in the globally closed zero mode, but it is not individually deleted by this anatomy split.

G366 is purely a nonzero peeled-prime component estimate; it creates no new principal term and cannot be promoted into a whole M-strip statement.

## T12 — end-to-end disjoint H5 map at alpha=1/2

All inequalities below mean fixed positive margin from theorem boundaries.

### Region I: beta<10/19
**Whole transformed smooth box deleted** by Route135. No G366 input needed.

### Region II: 10/19<beta<3/5 — reduced factorable modulus anatomy
**Whole selected reduced factorable anatomy deleted** by Route138+142. Route141 is redundant in beta at alpha=1/2. This includes squarepart and all prime-peel subanatomies because the theorem is applied before that secondary component split.

### Region III: 10/19<beta<13/24 — reduced nonfactorable anatomy
Principal: **deleted** by Route142.

Nonzero discrepancy/components:

- `u=1`: **deleted** by direct dimension bound;
- `u>1`, primitive squarefree root:
  - upper/giant `tau>=1/2`: **Route143**;
  - lower `tau<1/2`: use the exact partition T06;
- nonprimitive phase: only the union of the descended G366 range (379.10), descended Baker range (379.11), and Route143 upper range (379.12) is certified; explicit gaps exist;
- nontrivial squarepart / G366-unrestored outer gcd layers: **survive as G366 obligations**, except where older Baker/Route143 ledgers separately cover them;
- strict all-small canonical core: **survives**; every u has a deep-small tag by (379.9), and G356/G368--G370 show no current selector-aware whole-core theorem.

### Region IV: 13/24<=beta<3/5
The reduced factorable anatomy remains deleted by Maynard+Route142, but the G366 and Route143 `beta<13/24` component theorems no longer provide a fixed-margin prime-peel extension. The reduced nonfactorable centered discrepancy is therefore a major survivor (aside from any narrower old theorem cells checked separately).

### Region V: theorem boundaries
The whole-box/component endpoint lines

\[
\beta=10/19,\quad \beta=13/24,\quad \beta=3/5,
\quad \tau=L_\beta,\quad \tau=U_\beta
\]

and the analogous descended G366 equalities are not promoted without another theorem. The line `tau=B_beta` is only a Baker saving boundary: it is still covered by G366 when `beta<17/32`, while at `beta=17/32` it coincides with `U_beta` and for `beta>17/32` it lies on the surviving middle-gap boundary.

## T13 — comparison with G350/G356/G368--G370

- **G350:** its positive-density reduced nonfactorable complement remains real. G379 removes its principal by Route142 and some of its primitive tagged lower/upper prime components, but not its entire centered discrepancy.
- **G356/G370:** their all-small recombination survivor is untouched as a whole. G379 sharpens this: every strict all-small u has a deep-small tag below G366 by (379.9).
- **G368:** the missing selector-aware joint four-linear theorem remains relevant to the all-small survivor; G366 does not supersede the `beta<8/15` conditional benchmark.
- **G369:** the Maynard selected-factor separability obstruction remains. It concerns monetizing the canonical all-small split, not the already-deleted physical-modulus factorable branch.

## T14 — exact checker

`outputs/G379/checker.py` uses `fractions.Fraction` throughout and verifies:

1. exact crossings `17/32`, `15/28`, and `21/40`;
2. the piecewise Baker threshold;
3. black-box FS lower-prime threshold never beats Baker in the live strip;
4. `beta/3<L_beta` throughout `10/19<beta<13/24`;
5. the reference threshold values at `10/19`, `17/32`, `15/28`, `13/24`;
6. the explicit nonprimitive gap `5/532<5/209` at `(beta,tau)=(10/19,1/4)`.

Live output ends with

```text
ALL ASSERTIONS PASSED
```

## T15 — classification

- FS Lemma 2.4 arbitrary coefficient slot: **PRIMARY-SOURCE VERIFIED**.
- FS Theorem 3.3 / Vaughan divisor-bounded coefficient architecture: **PRIMARY-SOURCE VERIFIED**.
- G366 primitive squarefree collar (stated smooth/separated model): **SURVIVES G379 DIRECT SOURCE + EXPONENT AUDIT**.
- whole primitive lower-prime window from G366 alone: **NO**.
- genuinely new primitive deletion after old Baker/FS: **YES**, exact regions in T06.
- black-box FS adds primitive lower cells beyond Baker: **NO** in `10/19<beta<13/24`.
- all-small whole core deleted by G366: **NO; exact guardrail (379.9)**.
- nonprimitive G366 descent monotonically improves: **FALSE; explicit gap (379.13)**.
- squarepart/full gcd restoration for G366 collar: **NOT CERTIFIED**.
- `u=1`: **SEPARATELY PROVED NEGLIGIBLE**.
- reduced factorable anatomy: **COMPLETE in Maynard fixed-margin polygon via Route138+142**.
- reduced nonfactorable principal: **DELETED by Route142**.
- reduced nonfactorable centered discrepancy: **PARTIALLY DELETED by component theorems; SURVIVES overall**.
- whole `10/19<beta<13/24` M-strip: **NOT DELETED**.
- Goldbach conjecture: **OPEN**.

## T16 — provenance hashes

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
98B721E5DDB5CDEF36BEEC3B627BB4AA8497734780D6696CDBD22EA961029766  tasks/G379.md
7514F0E1BD20F9E5E12DC01A5C4A0085B5A325BB499DC75FF68B99E439590022  outputs/G366/RESULT.md
68735C887FA1307939B70961380C329327D0945A3FD88173D8FEEBE120A3E186  outputs/G366/TRACE.md
024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153  Route135
0AFD56E22095F2274D68B44D7D546E59D872FB3376BE4A3F341B595A2BEA5B7C  Route138
F1576AB16F0A4007E9391C473F292651574E4682B9994F4B26A22DD6D1845710  Route141
0B5046D487566198056E9E4F948A5F3BE1BA3037F5C94AE55FE8D0F838283FBB  Route142
4732DD05FD1855BC1EDE46A6A1ED5A10A8A992F1318A6E3B10FA56E6C453835B  Route143
4EB7DB6D5BC2797A7943B3E6583C537F444C19FE9B583CE12BC1B755C3242853  Route146
D62F1D43F267A0E5CAB57BFF36BDDE1E3D77F9AF456BA6F9843F77AAD9C1561A  Route147
5677588D992529D53A0B77D8D051156F69EFE58BEF20663D5FD4E87BB769C307  G350 RESULT
5B851C76BF852784DBCC8D4B9D1FDF4739B4DC2A0B4B3B8A21947EE5C32B0FB8  G353 RESULT
2F38C9BBC01FC58F61364855346269407B81CA0CE31E4CBBB8DB5B4229E8ADCC  G356 RESULT
328E7E866B99F8B8A3851276C294CB4508F9D53569FB2754AD7FB90D9DE11192  G368 RESULT
97AAC0B6920878541AF8A5A66B81E6E34EA15AD17ADA377ACC907505E6BD3FD4  G369 RESULT
40519E65747C87C7F4F035B8D4D632BE9E6ABD2C0F97DC298FC9176D22215713  G370 RESULT
DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF  FS 2011 primary PDF
2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA  Baker 2012 primary PDF
E7C53EAF47783EC05F6A589A677038831CFD131E17DE91E9B8AB81AD87133DE1  Maynard primary TeX
6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E  Bettin-Chandee primary TeX
```

## T17 — freeze / final validation

`RESULT.md` was frozen read-only after the final boundary correction.

Final SHA-256:

`C015392F9ECFC5C56A43FF270FE602CC8F5A319E45E56E020A68E626A318C774`

Recorded in `outputs/G379/RESULT.sha256` and immediately rehashed unchanged.

Final pre-completion validation:

- exact rational checker: PASS;
- `git diff --check -- outputs/G379`: clean;
- `git status --short -- outputs/G379`: only `?? outputs/G379/`;
- reparse-point count under owned tree: `0`;
- obvious secret-marker scan: no findings;
- all deliberate Goldbach-workspace writes are under `outputs/G379`;
- no Lean/lake command; no push;
- RESULT remains read-only after freeze.

## T18 — durable completion

`child-complete goldbach-g379-260830` succeeded with:

- `durable_task_status = completed`;
- `legacy_task_state = COMPLETED`;
- `completion_ref = sha256:C015392F9ECFC5C56A43FF270FE602CC8F5A319E45E56E020A68E626A318C774`.

`child-spawn-status` returned `[]`; no unresolved spawn had to be reconciled. The frozen RESULT was not modified after hashing.
