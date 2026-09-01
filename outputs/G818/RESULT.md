# G818 RESULT — unrestricted squarefree Ω(r)=7 scale extension survives, but the exact hard-modulus Irving interface still blocks every new deletion claim

Date: 2026-09-01
Durable child: `goldbach-g818-260901`
Logical session: `s_534d1c69684cc814f5ce8b28`

## Executive verdict

\[
\boxed{\textbf{BLOCKING CELL. NO NEW UNCONDITIONAL }\Omega(r)=7\textbf{ DELETION RANGE IS CERTIFIED BY G818.}}
\]

G818 independently rebuilt the part of G775 that passes from seven prescribed prime windows to the **unrestricted squarefree residual family**

\[
r\asymp R,\qquad \Omega(r)=7,
\]

and hostilely rechecked the Irving theorem attachment that G775 inherited from G721.

The result splits cleanly.

### What survives

For

\[
P=N^\beta,\qquad H=N^{\beta-1/2},\qquad
R=H^2=N^\lambda,\qquad
G=N^\nu,
\]
with

\[
\lambda=2\beta-1,\qquad
\nu=\frac32-2\beta,\qquad
\lambda+\nu=\frac12,
\]
all **internal seven-prime scale bookkeeping** is valid uniformly:

1. every squarefree `r` with `Ω(r)=7` has one unique ordered factorization
   \[
   r=\pi_1\cdots\pi_7,\qquad \pi_1<\cdots<\pi_7;
   \]
2. assigning dyadic indices `k_j=\lfloor\log_2\pi_j\rfloor` gives an exact disjoint canonical scale partition;
3. nonempty cells satisfy
   \[
   k_1+\cdots+k_7=\log_2 R+O(1),
   \]
   hence there are only
   \[
   \boxed{O((\log N)^6)}
   \]
   cells;
4. this includes cells with one or more `\pi_j=N^{o(1)}`; no positive fixed lower exponent for an individual residual prime is needed;
5. after compressing each cell back to the aggregate residual variable `r`, the Type-I/II power geometry depends only on the total scale `R`, not on the seven internal prime scales.

Thus the **canonical partition, subpower-prime, one-count and entropy parts of G775 pass**.

### What does not survive

The decisive G721/G775 use of Irving still lacks a legal equality-specific hard-modulus interface. On the maintained one-copy equality packet the exact coefficient is typed as

\[
\boxed{
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
}
\tag{0.1}
\]

where the complete physical `w_n` retains the exact one-count/support/localizer/gcd/target-conditioned data and is allowed to move with the running hard prime modulus `n\asymp P`.

Irving's fixed-numerator Type-II proof requires the theorem-facing coefficient array to be **independent of the averaged modulus**. After Cauchy in the modulus, a genuinely moving array produces

\[
\gamma_{n,\ell,m_1}\overline{\gamma_{n,\ell,m_2}}
\]

inside the reciprocal `n`-sum, while Irving's source estimate applies after the fixed coefficients have been pulled outside that sum. The G482 bounded-pair extension has the same guardrail: a bounded joint pair array is permitted only when it is independent of the theorem modulus.

No frozen equality-specific result currently proves that the full `w_n` in (0.1) has a finite/polylogarithmic projective separation with source-admissible `n`-coordinates. In particular:

- G776 proposed such a low-projective-rank repair for a related Stage-B packet;
- frozen hostile audit G813, which completed while G818 was running, **rejected that promotion** precisely because the moving one-count/support/target-conditioned family had not been decomposed;
- G815 and G816 are the direct projective-separation / weighted-Irving successor tasks, but at the G818 freeze they do not supply a frozen `RESULT.md` and are not used as evidence.

Therefore the unrestricted `Ω(r)=7` scale partition cannot repair the earlier theorem-interface gap. It merely creates `O((\log N)^6)` copies of the same unresolved moving-modulus problem.

### Parent-facing range statement

The two ranges must be kept distinct:

1. **Conditional exponent envelope, if a legal equality-specific Irving interface is later proved:**
   \[
   \boxed{K\Subset(9/16,4/7).}
   \]
   On every such compact set, all `Ω(r)=7` scale cells, including subpower-factor cells, have uniform fixed-power margins and the `O((\log N)^6)` entropy is harmless.

2. **New unconditional deletion range certified by G818 itself:**
   \[
   \boxed{\varnothing.}
   \]
   This means only that the G775 extension cannot presently be promoted through Irving; it is not an impossibility theorem for the component by every conceivable method.

A fully explicit interior blocking cell is given in §7. It has comfortable Type-I and Type-II fixed-power margins, so the failure cannot be blamed on endpoints, subpower residual primes, or scale entropy.

The exact endpoint `\beta=4/7` is also **not certified**. G772's logarithmic endpoint calculation concerns a prescribed-seven-window packet, is conditional on the same missing G721 interface, and uses window-specific logarithmic density that cannot simply be transferred to unrestricted `Ω(r)=7`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Exact unrestricted seven-prime one-count partition

Fix one adversarial even integer `N`. Let

\[
\mathcal R_7(R)
=
\{r\asymp R:r\text{ squarefree},\ \Omega(r)=7\}.
\]

Every `r\in\mathcal R_7(R)` has exactly seven distinct prime divisors. Ordering them increasingly gives a unique tuple

\[
\pi_1<\pi_2<\cdots<\pi_7,
\qquad r=\pi_1\cdots\pi_7.
\tag{1.1}
\]

Define

\[
k_j=\lfloor\log_2\pi_j\rfloor.
\tag{1.2}
\]

Then each `r` belongs to exactly one ordered dyadic cell

\[
2^{k_j}\le\pi_j<2^{k_j+1},
\qquad j=1,\ldots,7,
\tag{1.3}
\]

with the strict prime ordering retained when several `k_j` are equal. Hence there is no `7!` representation loss and no overlap between cells.

Since `r\asymp R`, multiplying (1.3) gives

\[
2^{k_1+\cdots+k_7}\asymp R,
\]
so

\[
k_1+\cdots+k_7=\log_2R+O(1).
\tag{1.4}
\]

The number of nonnegative ordered integer 7-tuples with a prescribed sum `S=O(\log N)` is `O(S^6)`. Therefore

\[
\boxed{\#\{\text{nonempty canonical scale cells}\}=O((\log N)^6).}
\tag{1.5}
\]

This is the exact entropy statement needed to replace G775's informal “polylogarithmically many internal scales”.

**Classification:** proved elementary one-count/entropy lemma.

---

## 2. Subpower residual prime factors cause no new power obstruction

The partition (1.2) has no lower restriction `k_j\gg\log N`. Thus it includes, for example,

\[
\pi_1=\exp(o(\log N))=N^{o(1)}
\]

and any fixed number of such small residual factors.

For one fixed canonical cell, define the aggregate residual coefficient

\[
a_{\mathbf k}(r)
=
\mu(r)
1_{\Omega(r)=7}
1_{r\text{ squarefree}}
1_{r\text{ lies in cell }\mathbf k}
\times(\text{all inherited residual-side selectors}).
\tag{2.1}
\]

The crucial point is that the Irving power calculation after grouping uses the **total residual length**

\[
r\asymp R=N^\lambda,
\]
not the individual `\pi_j` lengths. The internal seven-prime factorization is not reopened inside Irving. Hence a factor `\pi_j=N^{o(1)}` does not alter the theorem lengths `L,M,Q` or any of the exponent inequalities below.

All internal scale entropy contributes at most the factor (1.5), which is swallowed by any fixed positive power saving.

**Classification:** proved uniformity of the conditional exponent ledger with respect to internal seven-prime scales.

---

## 3. Primary Irving source: the exact coefficient guardrail

Primary source read directly:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, cached TeX

`outputs/G483/sources/irving-src/kloost_paper2.tex`,

SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

A fresh arXiv check on 2026-09-01 showed the current record as v2, last revised 2013-01-29; no withdrawal marker was present on the current arXiv page.

Irving §3 starts with bounded coefficients `\alpha_\ell,\beta_m` in

\[
W_{a,q}
=
\sum_{\ell\sim L,m\sim M\atop (\ell m,q)=1}
\alpha_\ell\beta_m
 e\!\left(\frac{a\overline{\ell m}}q\right).
\tag{3.1}
\]

For fixed positive `a`, Lemma 3.2 gives

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\varepsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\varepsilon.
\tag{3.2}
\]

The proof fixes `\ell`, applies Cauchy over `q`, expands the `m`-square, and reaches an incomplete reciprocal `q`-sum. The fixed product

\[
\beta_{m_1}\overline{\beta_{m_2}}
\]

is outside that `q`-sum. This source order is essential.

If the coefficient is instead an arbitrary moving array

\[
\gamma_{q,\ell,m},
\]
then the expansion contains

\[
\gamma_{q,\ell,m_1}\overline{\gamma_{q,\ell,m_2}}
\]

inside the `q`-sum. Neither Irving's Lemma 3.2 nor its proof supplies a coefficient-blind estimate for that weighted reciprocal family.

Frozen G482 legitimately extends the separated `\alpha_\ell\beta_m` coefficients to an arbitrary bounded **joint pair array** `\gamma_{\ell,m}`, because after fixing `\ell` the pair coefficient is still independent of `q`. It explicitly does not cover `\gamma_{q,\ell,m}`.

For Type I, Irving's source is even more rigid: the long-variable coefficient is `1` (up to ordinary source-safe partial summation of smooth factors).

**Classification:** primary-source theorem-interface check; PASS and binding.

---

## 4. Exact equality coefficient and why G775's import is invalid

The maintained equality chronology keeps one-copy physical data in the joint coefficient

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p).
\tag{4.1}
\]

Frozen G747 proved that G721 did not construct an equality-specific separation of the complete `w_n` before using Irving with `n` as averaged modulus. The earlier Route205/G482/G484 separation belonged to a different residual-free packet and cannot simply be imported.

For G818, replacing a prescribed seven-window residual selector by the canonical unrestricted selector (2.1) does not improve this situation. The new selector itself is independent of `n`, but multiplication by an `n`-independent selector does not remove the pre-existing `n`-dependence of `w_n`:

\[
1_{\mathcal R_{7,\mathbf k}}(r)\,w_n(h,r,p)
\]

still moves with `n` unless an additional theorem proves otherwise.

The equality hard-`n` Vaughan reassembly is a separate issue. Frozen G529 provides the algebraic reassembly of the grouped hard variable to a genuine `\Lambda(n)` family plus a fixed-power-negligible safe piece. G720 uses that legal reassembly. This removes the artificial outer hard-prime coefficient `\eta_n`; it does **not** prove that the remaining inner physical `w_n(h,r,p)` is independent of `n`.

Likewise, genuinely smooth compact Route125 factors can be tensorized/Abel-restored at fixed-polylog cost. But hostile G813 correctly emphasizes that no frozen result proves the **complete moving discrete one-count/support/target-conditioned family** is exhausted by those smooth factors.

Therefore the following step remains unavailable:

\[
w_n(h,r,p)
\stackrel{?}{=}
\sum_{j\le (\log N)^C}
 t_j(n;h)\,v_j(r,p;h)
+\mathrm{Err},
\tag{4.2}
\]

with controlled projective norm and theorem-admissible `t_j`. Without (4.2), the Irving application is not legal.

**Classification:** blocking theorem-interface defect inherited by every canonical `Ω(r)=7` cell.

---

## 5. Conditional Type-II geometry is uniform over all seven-prime cells

Assume only for this section that a legal separation such as (4.2) has been supplied, so each Irving-facing pair array is independent of the running hard modulus.

Apply Vaughan's identity to the giant prime variable `p\asymp G`. Let the smaller synthetic Type-II factor have scale

\[
s=N^\delta,
\qquad \eta\le\delta\le\nu/2,
\]
for a fixed small `\eta>0`, and group

\[
\ell=rs,
\qquad L=N^\theta,
\qquad \theta=\lambda+\delta,
\]

\[
M=G/s=N^{1/2-\theta}.
\]

Then `LM=RG=N^{1/2}`. Irving's two powers are

\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4,
\tag{5.1}
\]

and the savings from the physical `N` scale are exactly

\[
\boxed{
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}=\frac\delta4.
}
\tag{5.2}
\]

Moreover

\[
\frac\nu2-\lambda
=\frac74-3\beta>0
\]
throughout `\beta<7/12`. Thus on every compact subinterval of `9/16<\beta<4/7` one may choose fixed `\eta>0` so that every Type-II cell has a fixed power margin.

Nothing in (5.1)--(5.2) depends on the seven internal prime-factor scales of `r`.

**Classification:** conditional exponent lemma; arithmetic correct, theorem attachment blocked by §4.

---

## 6. Conditional Type-I frontier is still β=4/7

For a Type-I Vaughan factor `d\le U=N^\eta`, group

\[
\ell=rd.
\]

Then

\[
L\le N^{\lambda+\eta},
\qquad LM=N^{1/2}.
\]

The dangerous source term is

\[
P^{3/2}L
\le
N^{3\beta/2+\lambda+\eta}
=N^{7\beta/2-1+\eta}.
\tag{6.1}
\]

Hence it is fixed-power below `N` exactly when

\[
\eta<2-\frac{7\beta}{2}.
\tag{6.2}
\]

For every compact

\[
K\Subset(9/16,4/7)
\]
there is a fixed positive choice of `\eta` satisfying both Vaughan admissibility and (6.2). All fixed polylogarithmic losses, including the `O((\log N)^6)` canonical scale entropy, are then harmless.

For every fixed `\beta>4/7`, even the formal limiting choice `\eta\to0` has exponent excess

\[
\boxed{E_I-1=\frac{7\beta-4}{2}>0.}
\tag{6.3}
\]

Thus the current Irving/Vaughan architecture is genuinely fixed-power supercritical above `4/7` even after the missing modulus interface is hypothetically repaired.

At the exact endpoint `\beta=4/7`, every fixed `\eta>0` gives `E_I=1+\eta`; an endpoint proof would require a separate logarithmic/subpower Vaughan ledger. G818 does not supply one.

**Classification:** conditional exponent theorem and endpoint guardrail.

---

## 7. Explicit blocking cell at β=17/30

To show that the missing Irving interface is not an endpoint artifact and not caused by tiny residual primes, fix

\[
\boxed{\beta_0=\frac{17}{30}}.
\]

Then

\[
P=N^{17/30},
\qquad
H=N^{1/15},
\qquad
R=N^{2/15},
\qquad
G=N^{11/30}.
\tag{7.1}
\]

Choose the canonical seven-prime cell in which all residual primes lie at the balanced positive-power scale

\[
\pi_j\asymp N^{2/105},
\qquad j=1,\ldots,7,
\tag{7.2}
\]
with `\pi_1<\cdots<\pi_7`. Thus `\pi_1\cdots\pi_7\asymp N^{2/15}=R`. There are no subpower factors in this cell.

Take

\[
\eta=\frac1{120}.
\]

The exact rational diagnostics are:

- Type-II first-branch minimum margin:
  \[
  \frac1{40};
  \]
- Type-II second-branch minimum margin:
  \[
  \frac1{480};
  \]
- Type-I margin:
  \[
  1-\left(\frac{7\beta_0}{2}-1+\eta\right)
  =\frac1{120};
  \]
- proper giant-prime-power exponent:
  \[
  2\beta_0-\frac14=\frac{53}{60}<1.
  \]

These identities are checked in `outputs/G818/CHECKER.py` / `CHECKER.txt`.

Therefore **every power inequality is comfortably favorable** on this explicit interior, balanced, positive-power seven-prime cell. Yet the exact theorem-facing coefficient remains

\[
\gamma_{n,h,\mathbf k}(\ell,m),
\]
with no frozen proof that it is independent of `n` or admits a legal separation of the form (4.2). Irving's Cauchy step would leave

\[
\gamma_{n,h,\mathbf k}(\ell,m_1)
\overline{\gamma_{n,h,\mathbf k}(\ell,m_2)}
\]
inside the hard-prime reciprocal sum.

Thus this cell is a literal **blocking theorem-interface cell**:

\[
\boxed{
\beta=17/30,\quad
\pi_j\asymp N^{2/105},\quad
\text{all power margins positive, but Irving is not legally attached.}
}
\tag{7.3}
\]

This proves that neither canonical scale entropy nor subpower residual factors are the reason G818 cannot promote G775.

---

## 8. Principal centering, prime powers and sign chronology

These are not new obstructions.

### 8.1 Principal centering

The exact nonprincipal hard-prime kernel is

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\]

The `1/(n-1)` correction loses a full hard-modulus factor and is fixed-power below the `N/\log N` target after the physical residual/giant families are restored. It may be separated before the Irving discussion.

### 8.2 Proper powers from Λ

Replacing the giant prime indicator by `\Lambda/\log` introduces proper prime powers. The inherited exponent is

\[
\beta+\lambda+\frac\nu2
=2\beta-\frac14.
\tag{8.1}
\]

It is `<1` throughout the relevant strict strip, in particular `53/60` on the blocking cell.

### 8.3 Hard primes dividing N

Since `|h|\ll H(\log N)^B\ll P` and `n\asymp P`, an active hard prime cannot divide `h`. If `n|Nh`, then `n|N`; the exact nonprincipal reciprocal component is already zero on this exceptional layer in the maintained root-number reassembly. In any case there are only `O(1)` such hard primes on a fixed positive-power box.

### 8.4 Signs

G818 uses the physical `\mu(r)` sign only as part of the exact one-copy coefficient before the theorem interface. No Möbius, `\kappa`, or root-number sign is reused after a positive norm/absolute value has erased it. The blocking conclusion does not claim any cancellation from those signs.

---

## 9. Why G776/G813 do not supply the missing repair

G776 contains two real structural observations:

1. on a Stage-B incidence, a conspicuous reciprocal hard-`n` phase collapses exactly;
2. genuinely smooth compact factors admit fixed-polylog tensor expansions.

But frozen hostile audit G813 concludes that G776 did not prove that **all** remaining hard-`n` dependence of the exact physical weight belongs to that smooth class. In particular, the moving one-count/support/target-conditioned family remained unseparated.

That finding is directly relevant to G818. The desired G721/G775 repair is even more literal: Irving needs the exact one-copy Vaughan pair coefficient to be independent of the averaged modulus, or separated into a controlled sum of such arrays. A theorem about smooth subfactors or about an on-shell Gram phase does not establish this one-copy statement.

Therefore G818 treats G776 as a useful partial idea but **not** as a proven hard-modulus separation.

The correct successor remains one of:

### A. Equality-specific projective separation

Prove, before Irving, that each normalized one-copy cell has

\[
\Gamma_{n,h}(r,sm)
=
\sum_{j\le J_*}
 t_j(n;h)\,v_j(r,s,m;h)
+\mathrm{Err},
\]
with `J_*=(\log N)^{O(1)}` (or otherwise `N^{o(1)}` with a quantitatively harmless norm), source-admissible scalar `n` factors, Type-I-compatible long-variable separation, and an error already below the physical target.

### B. Weighted Irving theorem

Prove a version of Irving's fixed-numerator Type-I/II average that directly accepts the **actual** modulus-dependent physical arrays, with the same power terms up to controlled logarithmic losses.

At G818 freeze neither package is frozen as proved.

---

## 10. Exact β=4/7 endpoint and unrestricted Ω=7

The endpoint must not be imported from G772.

G772 gives a candidate logarithmic endpoint computation for a **prescribed-seven-window** residual packet and is itself conditional on the G721 theorem interface. Its crucial ledger explicitly retains the seven prescribed prime-window density factors.

The unrestricted family

\[
\Omega(r)=7
\]
contains configurations with arbitrarily unbalanced internal prime scales, including subpower factors. The canonical partition in §1 controls this family combinatorially, but (1.5) is an **entropy cost**, not seven independent density gains. Therefore G772's prescribed-window `L^{-7}` ledger is not a legal black-box endpoint theorem for G818.

Consequently

\[
\boxed{\beta=4/7\text{ remains OPEN for unrestricted }\Omega(r)=7\text{ in this architecture}.}
\]

No impossibility theorem is claimed: a future legal modulus interface plus a fresh unrestricted logarithmic density/Vaughan audit might still settle it.

---

## 11. Claim-status table

| Claim | G818 status |
|---|---|
| unique ordered factorization of squarefree `Ω(r)=7` | **PROVED** |
| exact canonical dyadic scale partition | **PROVED** |
| number of nonempty scale cells `O((log N)^6)` | **PROVED** |
| cells with `N^{o(1)}` residual primes are included | **PROVED** |
| internal prime scales alter Irving power exponents | **NO / proved they do not after aggregate-r compression** |
| conditional Type-II ledger from G775/G721 | **PASS** |
| conditional Type-I frontier `beta<4/7` | **PASS** |
| proper giant-prime powers | **fixed-power negligible** |
| principal-centering correction | **fixed-power negligible** |
| hard-prime Vaughan reassembly to genuine `Lambda(n)` | **frozen project input; does not solve inner `w_n`** |
| Irving Lemma 3.2 accepts arbitrary `n`-dependent pair arrays | **NO / source proof refutes this inference** |
| G482 bounded-pair extension accepts `n`-dependent arrays | **NO; modulus independence is required** |
| G776 supplies a frozen legal hard-modulus separation | **NO; hostile G813 rejects promotion** |
| exact equality `w_n` has proven polylog projective separation | **OPEN** |
| explicit balanced blocking cell at `beta=17/30` | **PROVED** |
| conditional unrestricted `Ω=7` envelope if interface repaired | **`KSubset(9/16,4/7)`** |
| new unconditional G818 deletion range | **EMPTY** |
| unrestricted endpoint `beta=4/7` | **OPEN** |
| `beta>4/7` within this Irving/Vaughan architecture | **fixed-power Type-I supercritical** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Provenance

Frozen/hash-checked project inputs used directly:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G818.md` — `5919e8cf190546c7278121033d567bdd60e901714022e478aaf5a9eedd710489`;
- G775 RESULT — `4cccbb22bc7ab27fb5b7932af30e2865084793de836b971b8602ebba32d5c329`;
- G747 RESULT — `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`;
- G813 RESULT — `d2672bddf56e7ceb2eb3830899939c18080182d1fc3a1bf1f917c044d73d77d8`;
- G482 RESULT — `282cf9c1ddd9a51c9baae911e9cb4a4c4ba21cc9c8f938a0956425f8d267cc34`;
- G529 RESULT — `d43d10e76f39a1ee8682da9e005960b54852c26732f836f9f200284bd52a1f26`;
- G720 RESULT — `ef1308095a32a1b2b6a8fa9cad88e1d7b40ce2a25137410e8d84e10275494248`;
- hostile-certified Route301 — `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`.

Primary external source used positively for the theorem-interface statement:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2;
- cached TeX SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`;
- current arXiv record checked 2026-09-01: v2, last revised 2013-01-29, no withdrawal marker surfaced.

No provisional G814/G815/G816/G817 result is used positively. G813 was read only after its `RESULT.md` was frozen read-only and accompanied by `RESULT.sha256`.

`outputs/G818/CHECKER.py` is a diagnostic exact-rational check only. It does not substitute for the source/theorem-interface proof.

No target averaging. No Lean/lake. No push.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
