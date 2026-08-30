# G148 RESULT — mixed subpower-to-one-third whole physical transport survives

Date: 2026-08-29  
Durable child: `goldbach-g148-260829`  
Logical session: `s_3afada0968d9399d2382e48a`

## Verdict

**SURVIVES.** The fixed-power physical alpha-invariance theorem of Route072/G133 extends to the mixed pair

\[
\alpha_0=\exp((\log\log(3N))^3),\qquad \alpha_1=N^{1/3}.
\]

For every fixed `A>0`, for all sufficiently large even `N`, the complete squarefree physical high-divisor scalar satisfies

\[
\boxed{
P(\alpha_1)-P(\alpha_0)
=O_A\!\left(\frac{N}{(\log N)^A}\right).
}
\tag{G148-0}
\]

Here

\[
P(\alpha)
:=-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk),
\tag{G148-1}
\]

with the complete physical (not factor-restricted) squarefree convention. The primitive `(k,N)=1` version differs by the already-audited globally arbitrary-logarithmically small nonprimitive prime-power packet; the proper-prime-power correction used to pass from the original Goldbach convolution to the squarefree model is common to the cutoff comparison and is `O(N^{1/2}(\log N)^3)`.

This mixed theorem is a genuine extension of G133's fixed-power-pair statement, but strategically it is **only a near-exact change of coordinates**. It gives no new estimate for the common packet itself and no sectorwise cancellation. In particular it does not make the negative `eta=1/3` semiprime / smooth-core cells of G128/G138-G140 individually small.

Goldbach remains open.

---

## 1. Exact mixed physical annulus

Since

\[
\log\alpha_0=(\log\log(3N))^3=o(\log N),
\]

we have `alpha0<alpha1` for sufficiently large `N`. Raising the high-divisor cutoff from `alpha0` to `alpha1` deletes precisely the divisors

\[
\alpha_0<d\le\alpha_1.
\]

Therefore, directly from (G148-1),

\[
\boxed{
\begin{aligned}
T_{01}
&:=P(\alpha_1)-P(\alpha_0)\\
&=\sum_{\alpha_0<d\le\alpha_1}
\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk).
\end{aligned}}
\tag{G148-2}
\]

The sign is **plus**: the individual high-divisor term is `-mu(d)log d`, and it is removed when the cutoff is increased.

The endpoint conventions are exact:

- `d=alpha0`, if integral, is already low and is excluded;
- `d=alpha1`, if integral, was high at `alpha0` and becomes low at `alpha1`, so it is included;
- `k<N/d` is strict, equivalently `dk<N`, so `n=N-dk>0`.

There is no floor term and no multiplicity correction. Every physical divisor incidence is already one pair `(d,k)` in (G148-2).

### Primitive / nonprimitive bookkeeping

If one starts from the primitive Route006 scalar, the exact annulus has the extra condition `(k,N)=1`. Restoring the omitted terms is legitimate only globally. G119/G120 show uniformly in the cutoff that a nonprimitive contributing incidence forces `N-dk=p^j` with `p|N`, hence the complete nonprimitive packet is `N^{o(1)}polylog(N)=O_A(N/log^A N)`. G44/G116 also remove this packet blockwise before BV. Thus (G148-2) is the clean exact complete-physical identity, not a pointwise assertion that primitive and unrestricted coefficients coincide.

---

## 2. Low complementary quotient: direct incidence bound

Choose

\[
K_{\rm BV}=\sqrt N(\log N)^R,
\tag{G148-3}
\]

where `R=R(A)` is large enough for both the fixed-power Route011 block theorem at `alpha1` and the G116 subpower theorem at `alpha0`.

For `k<K_BV` and `d<=alpha1=N^{1/3}`, direct absolute values in (G148-2) give

\[
\begin{aligned}
|T_{01}^{\rm low}|
&\le
\sum_{d\le N^{1/3}}\log d
\sum_{k<K_{\rm BV}}\Lambda(N-dk)\\
&\ll N^{1/3}K_{\rm BV}(\log N)^2\\
&\ll N^{5/6}(\log N)^{R+2}.
\end{aligned}
\tag{G148-4}
\]

Hence for every fixed `A`,

\[
\boxed{T_{01}^{\rm low}=O_A(N/\log^A N).}
\tag{G148-5}
\]

No divisor-function factor is missing: the double sum itself counts all admissible `(d,k)` incidences. Grouping by `m=dk` would merely repackage the same incidences.

This argument uses only the **upper** cutoff `alpha1=N^{1/3}`. Therefore the fact that `alpha0` is subpower causes no loss in the low-`k` range.

---

## 3. Source-level check: G116 really supplies the subpower whole physical block

This was the most delicate requested point.

G116's final displayed theorem is phrased for the centered block `E_{triangle,H}`, so accepting that box alone would not be sufficient for G148. However its proof is stronger than that final label:

1. Section 6.1 proves the whole mean block separately:
   \[
   M_H=O_A(N/\log^A N).
   \]
2. Sections 6.2--6.5 start from the **whole physical block**, expand `mu^2(dk)`, truncate `g,c`, apply maximal BV to its prime-progressions, restore the `g,c` tails, bound the nonprimitive block, and evaluate the corrected AP main.
3. Route011 itself, after the G44 repair, explicitly concludes
   \[
   P_H=O_A(N/\log^A N)
   \]
   before recombining with the mean.

Thus G116 is not merely using cancellation between `P_H` and `M_H`: its physical-side argument proves the same separate `P_H` estimate at

\[
\alpha=\alpha_0=\exp((\log\log(3N))^3).
\]

The physical source geometry is exactly

\[
\alpha_0<d<D:=N/H,
\]

with squarefree expansion

\[
b=gc,\qquad k=gc^2\ell,\qquad q=dgc^2=[d,b^2],
\]

and prime interval

\[
\max(0,N-2dH)<n\le N-dH,
\qquad n\equiv N\pmod q.
\]

After removing `(q,N)>1`, the repaired proof retains `(d,N)=1` and `(c,N)=1`. This is exactly the G44 coprimality correction; dropping those conditions would give the wrong AP main.

---

## 4. Subpower coefficient endpoints and the top block

Write

\[
U_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\mu(d)h(d)\log d,
\]

\[
V_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log d}{d}.
\]

G116 proves, uniformly for every `R>=alpha0`,

\[
\boxed{U_N(R)=O_A(R/\log^A N),}
\tag{G148-6}
\]

and G106/Huang--Li Lemma 2 gives

\[
\boxed{V_N(R)=-\mathfrak S(N)+O_A(\log^{-A}N).}
\tag{G148-7}
\]

The attribution matters: G106 directly supplies the strengthened `V_N` coefficient estimate; G116 independently derives the needed `U_N` estimate by the same zeta-zero-free mechanism. Treating both as a verbatim G106 lemma would be inaccurate.

For `D=N/H` the corrected physical AP main is as follows.

If `D>=2alpha0`, it is

\[
H\{U_N(D/2)-U_N(\alpha_0)\}
+N\{V_N(D)-V_N(D/2)\}
-H\{U_N(D)-U_N(D/2)\}.
\tag{G148-8}
\]

If

\[
\alpha_0<D<2\alpha_0,
\]

the partial top block is

\[
\boxed{
N\{V_N(D)-V_N(\alpha_0)\}
-H\{U_N(D)-U_N(\alpha_0)\}.
}
\tag{G148-9}
\]

Every coefficient cutoff appearing in (G148-8) is one of `alpha0,D/2,D`, all at least `alpha0`; in (G148-9) they are `alpha0,D`. Thus (G148-6)--(G148-7) are legal even when `D/alpha0 -> 1`.

Most importantly, the constants `-S(N)` in (G148-7) cancel **inside each V-difference before any error estimate is taken**. The surviving `U_N` terms are safe because

\[
HR\le N\quad(R=D,D/2),
\]

and

\[
H\alpha_0\le N/2\quad(D\ge2\alpha_0),
\qquad
H\alpha_0<N\quad(\alpha_0<D<2\alpha_0).
\]

Hence there is no hidden `H alpha0` blowup in the last subpower blocks.

---

## 5. High complementary quotient: common dyadic blocks with unequal tops

Anchor a common dyadic partition at a number `H_0` satisfying

\[
K_{\rm BV}\le H_0<2K_{\rm BV}.
\]

The extra range `K_BV<=k<H_0` may be absorbed into the low estimate (G148-4), changing only a factor `2`.

For every dyadic interval

\[
I_H=[H,2H),\qquad H=2^jH_0,
\]

define `P_H(alpha)` as the complete whole physical Route011 block, clipped at its natural top. Then exactly

\[
T_{01,H}=P_H(\alpha_1)-P_H(\alpha_0).
\tag{G148-10}
\]

The two top ranges are very different:

\[
K_1\asymp N/\alpha_1=N^{2/3},
\qquad
K_0\asymp N/\alpha_0=N^{1-o(1)}.
\]

This creates no uncontrolled slab.

- Below `K1`, both whole blocks are legal: fixed-power Route011/G44/G133 for `alpha1`, G116 for `alpha0`.
- A block straddling `K1` is a fixed-power partial top block, already covered by the corrected `alpha<D<2alpha` formula.
- For `K1<=H<K0`, the `alpha1` block is empty, so
  \[
  T_{01,H}=-P_H(\alpha_0),
  \]
  a legal whole subpower block.
- The final block near `K0` is a subpower partial top block and is covered by (G148-9).

Ask each block theorem for `A+3` logarithms of saving. There are only `O(log N)` blocks. Therefore

\[
\boxed{
T_{01}^{\rm high}=O_A(N/\log^A N).
}
\tag{G148-11}
\]

Combining (G148-5) and (G148-11) proves (G148-0).

No fixed-power uniformity as `eta->0` has been smuggled in: the lower endpoint is handled by the distinct G116 subpower theorem, while the upper endpoint is the fixed exponent `1/3`.

---

## 6. Strongest packet relation obtained

Define for squarefree `m`

\[
W_{\rm high,\alpha}(m)
=-\sum_{\substack{d\mid m\\d>\alpha}}\mu(d)\log d.
\]

Then

\[
P(\alpha)=\sum_{m<N}\Lambda(N-m)\mu^2(m)W_{\rm high,\alpha}(m).
\]

The mixed transport theorem gives the global identity-to-arbitrary-log accuracy

\[
\boxed{
\sum_{m<N}\Lambda(N-m)\mu^2(m)W_{\rm high,N^{1/3}}(m)
=
\sum_{m<N}\Lambda(N-m)\mu^2(m)W_{\rm high,\alpha_0}(m)
+O_A(N/\log^A N).
}
\tag{G148-12}
\]

This is the strongest clean statement connecting the `eta=1/3` **whole physical packet** to the subpower least-prime packet.

At the subpower cutoff:

- if `m` is squarefree composite and `P^-(m)>alpha0`, then
  \[
  W_{\rm high,\alpha_0}(m)=0
  \]
  exactly;
- if one canonically selects `p=P^-(m)<=alpha0`, writes `m=pr`, and `r>1`, then G108's exact identity gives
  \[
  W_{\rm high,\alpha_0}(pr)
  =-(\log p)
  \sum_{\substack{e\mid r\\e\le\alpha_0/p}}\mu(e)
  +\sum_{\substack{e\mid r\\\alpha_0/p<e\le\alpha_0}}
  \mu(e)\log e.
  \tag{G148-13}
  \]
  In the clean rough-remainder case `P^-(r)>alpha0`, this collapses to `-log p`.

Thus (G148-12) rigorously identifies the endpoint physical scalar with a subpower canonical least-prime / boundary packet. It does **not** say that each endpoint semiprime/Omega cell is paired with one subpower cell; all cross-sector cancellation in (G148-12) remains global.

---

## 7. What remains in the mean / centered part

Physical transport does not remove the Route006 mean.

The exact primitive centered scalar is schematically

\[
\mathcal E_\triangle(\alpha)
=P^*(\alpha)-M_\triangle(\alpha),
\]

and after switching in `m` its pointwise mean kernel is

\[
J_{N,\alpha}(m)
=\sum_{\substack{k\le\lceil m/\alpha\rceil-1\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]

Changing `alpha` therefore changes an **off-divisor mean shell** pointwise. The exact centered cutoff difference is not merely the physical divisor annulus.

At the subpower cutoff, G106/G119/G120 give in the bulk

\[
J_{N,\alpha_0}(m)=-\mathfrak S(N)+O_A(\log^{-A}N),
\]

so the full centered coefficient is

\[
W_{\rm high,\alpha_0}(m)+\mathfrak S(N)\mu(m)+\text{small}.
\]

Consequently a subpower-rough squarefree composite, whose physical coefficient is zero, still carries the centered rough-Mobius coefficient

\[
\mathfrak S(N)\mu(m)+\text{small}.
\]

This is exactly where the rough parity obstruction lives.

Using the separately audited mean asymptotics at `alpha0` and at the fixed cutoff `N^{1/3}`, plus the negligible cutoff-dependent nonprimitive term, one also has globally

\[
\boxed{
\mathcal E_\triangle(N;N^{1/3})
-
\mathcal E_\triangle(N;\alpha_0)
=O_A(N/\log^A N).
}
\tag{G148-14}
\]

But (G148-14) is a **global centered invariance** statement. It supplies no pointwise or factor-restricted centered cancellation.

---

## 8. Is Route070 “the same packet” after transport?

Only in a carefully qualified coarse/global sense.

Route070 takes the subpower (or other admissible) least-prime centered organization and exposes a canonical small prime before regrouping `q=pc` **prior to Cauchy**. Its special coefficient, for the unit centered weight, is of the form

\[
\lambda_0(q)=-\mu(q)\mathbf 1_{P^-(q)\le\alpha}
\]

on the selected least-prime support, with the roughness, squarefree, gcd, dyadic and moving-endpoint selectors retained.

Because of (G148-12) and, after restoring the whole mean, (G148-14), Route070 may legitimately be viewed as a theorem-facing **coordinate system for the same global obstruction** that appears at `eta=1/3`.

It is **not** literally the endpoint packet by itself:

- the displayed `q=pc` family is a selected/coarse subpacket;
- multiple-small-prime boundary pieces must still be included;
- the original whole Route006 mean must be retained and recombined;
- no factor-restricted Route011 estimate is licensed.

So “transport to Route070” is legal only after all complementary pieces are kept. Dropping them would convert a global change of coordinates into an unsupported sector theorem.

---

## 9. Does this provide new analytic power?

No estimate of the common packet is improved.

The proof of (G148-0) uses real analytic input — direct low-`k` support plus two versions of the whole physical Route011 block theorem — so the mixed transport lemma itself is non-tautological. It does **not** use

\[
P(\alpha_1)-P(\alpha_0)=-(S_1(\alpha_1)-S_1(\alpha_0))
\]

as its proof.

Nevertheless its strategic content is still a coordinate change:

\[
P(N^{1/3})=P(\alpha_0)+\text{arbitrary-log error}.
\]

Neither side is thereby shown small or positive. G138 shows that an isolated negative semiprime shell can have a genuine wrong-sign main at the `N/log N` scale or larger after local factors; G139/G140 show that current nonnegative Chen/Buchstab rows have blind signed directions. The global cancellation asserted by (G148-0) may occur precisely between those different sectors.

Therefore one must not infer any of the following:

- semiprime-sector alpha-invariance;
- Omega-layer alpha-invariance;
- least-prime-band alpha-invariance;
- Route070 `q=pc`-sector smallness;
- cancellation after absolute values or Cauchy.

The remaining missing input is still a signed cross-sector / pre-Cauchy theorem of the kind identified in Routes069/070/075/076.

---

## 10. Classification

| Claim | G148 verdict |
|---|---|
| exact mixed physical annulus is `(alpha0,alpha1]` | **proved exact** |
| annulus sign is `+mu(d)log d` | **proved exact** |
| strict `k<N/d` and endpoint conventions | **proved exact** |
| low-`k` mixed annulus is arbitrary-log small | **proved by `N^(1/3) sqrt(N) polylog` incidence count** |
| hidden divisor multiplicity spoils low-`k` bound | **no** |
| G116 supplies only a centered subpower block | **refuted by its physical-side proof; whole `P_H` is separately controlled** |
| G116 `U_N` is merely a quoted G106 lemma | **no; G116 derives it independently** |
| subpower top blocks require `D>=2alpha0` | **false; `alpha0<D<2alpha0` has an explicit separate formula** |
| `V_N` singular-series constant can be estimated termwise | **no; it must cancel first in endpoint differences** |
| `H alpha0` causes a top-block blowup | **refuted** |
| unequal natural tops leave a macroscopic high-`k` gap | **refuted; intervening blocks are whole `alpha0` blocks** |
| mixed physical invariance (G148-0) | **proved from audited inputs** |
| endpoint physical packet equals subpower least-prime packet globally up to arbitrary-log error | **proved as (G148-12)** |
| subpower rough-composite physical packet survives | **no; it vanishes exactly** |
| subpower rough-composite centered parity survives | **yes; `+S(N)mu(m)` in the bulk** |
| exact centered cutoff difference is only the divisor annulus | **false; there is an off-divisor mean shell plus primitive bookkeeping** |
| global centered mixed invariance | **survives with separately audited mean/nonprimitive inputs** |
| Route070 can be identified with the endpoint packet termwise | **no** |
| Route070 can be used as a coarse coordinate for the same global obstruction after full recombination | **yes** |
| transport supplies sectorwise cancellation | **no** |
| transport supplies a new bound for the common packet | **no** |
| Goldbach conjecture | **open** |

## Bottom line

The mixed endpoint is not the place where the argument breaks. The combination of G116's promoted subpower coefficient infrastructure with the repaired whole-physical Route011 theorem is strong enough to bridge all the way from

\[
\alpha_0=e^{(\log\log(3N))^3}
\]

to

\[
\alpha_1=N^{1/3}.
\]

The low quotient annulus is power-small; the high quotient annulus is a sum of differences of legal whole physical blocks, including both unequal top ranges and both partial-top formulas. Therefore the complete `eta=1/3` physical packet and the subpower least-prime physical packet are the same global scalar up to arbitrary-log error.

What the transport **does not** do is resolve the parity problem. The centered mean remains an all-moduli object, rough composites still carry the `S(N)mu(m)` centered obstruction, and the known negative semiprime/Boolean cells cannot be isolated from the global block estimate. The result is a rigorous and useful coordinate bridge, not a new Goldbach estimate.

No Lean/lake command was run. No push was performed. G148 writes only under `outputs/G148/`.
