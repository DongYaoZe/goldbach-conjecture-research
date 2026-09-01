# G881 RESULT — matched short exceptional deep-short theorem

Date: 2026-09-01  
Durable child: `goldbach-g881-260901`  
Durable logical session: `s_7ae35944456ea16378a29cbe`

## Verdict

\[
\boxed{
\textbf{POSITIVE NONTRIVIAL DEEP-SHORT-}v\textbf{ ARBITRARY-LOG DELETION;}
\quad
\textbf{THE MIDDLE/UPPER SHORT BRANCH REMAINS OPEN.}
}
\]

G881 attacks the synchronized matched exceptional short-`v` branch at fixed adversarial even target `N`.  It does **not** introduce a fictitious third `v` pole.  Instead it exploits a geometric fact that the earlier crude short-state count did not use quantitatively: on the target-sharing split

\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1,
\]

a genuinely short `v` forces the target-supported divisor `h=u/v` to be large.  Large target divisors have a strongly decaying **reciprocal divisor tail** once rows are restored with their actual `v`-length `X/h`.

Write

\[
L:=\log N,\qquad \ell:=\log L.
\]

On one maintained heavy H4 tensor/factor cell with

\[
u\asymp X,\qquad n\asymp Y,
\qquad B,X=N^{o(1)},
\qquad BXY\asymp C,
\qquad Y=N^{\delta+o(1)}\quad(\delta>0\text{ fixed}),
\]
consider the globally synchronized matched exceptional label

\[
\xi=\eta=\chi_*,
\qquad
r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}.
\]

After the already source-legal first projector exceptional residue has been isolated, keep the short `v` family finite exactly as in G661/G709.  For every prescribed `A>0`, there is a fixed constant

\[
D_A=D(A,\text{fixed H4 smooth/tensor/one-count budget})>0
\]

such that, with

\[
\boxed{H_A:=\exp\!\big(D_A\ell^2\big),}
\tag{881.1}
\]

the complete matched-short contribution of physical rows satisfying

\[
\boxed{h\ge H_A}
\tag{881.2}
\]
is

\[
\boxed{O_A\!\left(XY L^{-A}\right).}
\tag{881.3}
\]

Since `u>=X` on the representative dyadic cell,

\[
v\le \frac{X}{H_A}
\quad\Longrightarrow\quad
h=\frac uv\ge H_A.
\]

Therefore G881 obtains the explicit deep-short-`v` deletion

\[
\boxed{
1\le v\le X\exp\!\big(-D_A(\log\log N)^2\big)
\quad\Longrightarrow\quad
O_A(XY\log^{-A}N)
}
\tag{881.4}
\]
for the whole matched short exceptional functional on that range, after the standard fixed-log restoration.

This is a genuinely growing range whenever

\[
X/H_A\longrightarrow\infty.
\]
In particular it is compatible with the hostile-certified subpower H4 geometry, whose possible logarithmic `X` scale is much larger than `\ell^2`; G881 does **not** claim that every physical H4 cell has `X>H_A`.

The proof is elementary after the exceptional scalar is isolated.  The main new lemma is

\[
\boxed{
\sum_{\substack{h\mid\operatorname{rad}C\\h\ge H}}
\frac1h
\ll
H^{-1/\ell}L^{C_1}
}
\tag{881.5}
\]
with an absolute fixed `C_1` for `C\le N`.  Choosing `H=H_A` turns the factor `H^{-1/\ell}` into `L^{-D_A}`.  This is the missing gain that the earlier bound `V_*\tau(\operatorname{rad}C)` could not see.

No Möbius, kappa, root-number, exceptional-character, or Walsh sign is reused after taking absolute values.  The primitive-`g` support reductions of G755 and G783/G832 only shrink the set summed in (881.5), so the theorem is compatible with the exact forced-conductor, forced-doubled-prime, and singleton-prime support.

The complement remains open.  G881 does **not** prove arbitrary-log cancellation for rows with

\[
h<H_A,
\qquad\text{equivalently roughly}\qquad
v\gtrsim X/H_A,
\]
while they are still below the separate long-`v` theorem range.  It also does not prove any exact cancellation of the surviving finite primitive-`g` singleton cube.

\[
\boxed{\text{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting object: finite `v`, one synchronized exceptional label

G661 and the strict-blind Route332 duplicate establish that a physical short-`v` transform is a finite Dirichlet polynomial.  Thus no third `v` pole may be inserted into the short branch.

After the global exceptional-label synchronization of G709, the matched branch has one primitive real character `chi_*`, conductor `q_*`, and simple real zero `beta_*`, with

\[
r_h^*=q_* /(q_*,c_h)\in\{1,2\}.
\tag{881.6}
\]

On a nonzero coherent row write

\[
u=hv,
\qquad
 g_h=(Bh,C)=h t_h,
\qquad
 t_h=(B,C/h),
\qquad
 a_h=B/t_h,
\qquad
 c_h=C/(h t_h).
\tag{881.7}
\]

The exact physical sign chronology is

\[
\boxed{
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
}
\tag{881.8}
\]

Hence no independent `mu(h)` sign is available later.

If the first projector exceptional contour crossing is legally performed, G661's exact short functional is

\[
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,\rm sh}
={}&
\int_{\mathbb R}
\sum_{h\in\mathcal H_{\rm coh}}
A_{h,\tau}
\sum_{v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\chi_*(v)\\
&\times\sum_n
\mu(n)\chi_*(n)
1_{(c_h-a_hvn,g_h)=1}
(c_h-a_hvn)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,n;g_h)
\frac{d\tau}{2\pi},
\end{aligned}
\tag{881.9}
\]

where

\[
A_{h,\tau}
=
\frac{q_*}{\varphi(q_*)}
\rho_{\rm proj}^*(\tau)
\sigma(r_h^*)\mu(h)\mu(g_h)g_h^{-i\tau}
\chi_*(-a_h),
\tag{881.10}
\]

and

\[
\rho_{\rm proj}^*(\tau)
=-\frac{L'(\beta_*-2i\tau,\chi_*)}{L'(\beta_*,\chi_*)}.
\tag{881.11}
\]

Every factor/product/ratio selector, one-count coefficient, squarefree restriction, endpoint, and smooth physical localizer remains literally in `W`, extended by zero outside the original support.

G709's equivalent fixed-product coordinate is

\[
z=hvn=un,\qquad R(z)=C-Bz,
\]
with the exact phase restoration

\[
(h t_h)^{-i\tau}
\left(\frac{R(z)}{h t_h}\right)^{\beta_*-i\tau-1}
=(h t_h)^{1-\beta_*}R(z)^{\beta_*-i\tau-1}.
\tag{881.12}
\]

G881 proves the new deletion most transparently **before** this many-to-one `z` compression, where the actual row length `X/h` is visible.

---

## 2. Exceptional scalar and physical localizer cost are only fixed-polylogarithmic

The proof below intentionally obtains its saving from row geometry, not exceptional-character cancellation.  It only needs all scalar/localizer restoration outside the `(h,v,n)` count to cost a fixed power of `L`.

### 2.1 `q_*/phi(q_*)`

Elementarily,

\[
\frac{q_*}{\varphi(q_*)}
=\prod_{p\mid q_*}(1-1/p)^{-1}
\le
\prod_{p\mid q_*}(1+1/p)^2.
\]

Moreover

\[
\prod_{p\mid q_*}(1+1/p)
=\sum_{d\mid\operatorname{rad}q_*}\frac1d
\le 1+\log q_*.
\]

The synchronized H4 scale has `log q_* << L^{1/2}`, hence

\[
\boxed{q_*/\varphi(q_*)\le L^{O(1)}.}
\tag{881.13}
\]

### 2.2 Projector residue scalar

Two primary-source facts were read directly for G881.

1. **Tao--Teräväinen**, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, arXiv `2107.02158v4`.  In the printed local Siegel-zero argument their `sieve.tex` gives
   \[
   \frac{L'}{L}(s,\chi_*)=\frac1{s-\beta_*}+O(\log q_*),
   \qquad
   L(s,\chi_*)\gg|s-\beta_*|,
   \]
   and therefore
   \[
   \boxed{1/L'(\beta_*,\chi_*)\ll1.}
   \tag{881.14}
   \]
   G881 uses only this local analytic consequence, not their global Gowers-uniformity theorem.

2. **Benli--Goel--Twiss--Zaman**, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, current arXiv `2410.06082v3`, last revised 2026-01-08.  Their primitive-character Phragmen--Lindelof lemma gives the required polynomial upper bound for `L(s,chi_*)` near `beta_*-2i tau`.  The Cauchy argument already audited in frozen G784 then yields, on every material fixed-polylog range `|tau|<=L^{D_tau}`,
   \[
   \boxed{|L'(\beta_*-2i\tau,\chi_*)|\le L^{O_{D_\tau}(1)}.}
   \tag{881.15}
   \]

Combining (881.14)--(881.15),

\[
\boxed{|\rho_{\rm proj}^*(\tau)|\le L^{O(1)}}
\tag{881.16}
\]
through the retained material range.

The normalized smooth Fourier/tensor setup already gives a fixed-polylog seminorm and frequency-restoration budget.  G608 separately makes the sufficiently large `|tau|` tail arbitrary-log negligible **before** exceptional isolation.  Thus G881 may work on a fixed `|tau|<=L^{D_tau}` band and charge all remaining scalar, mask, localizer, and `tau` restoration to

\[
\boxed{L^{C_0}}
\tag{881.17}
\]
for one fixed `C_0` depending only on the chosen physical cell budget and requested truncation design.

This section creates no cancellation; it only prevents the exceptional residue scalar from overwhelming the geometric saving.

---

## 3. One `(h,v)` matched-residue row costs only `Y` up to fixed logs

Fix a physical matched row inside the retained material range.  On the support of (881.9),

\[
M:=c_h-a_hvn
\]
is a positive integer.  Since `0<beta_*<1`,

\[
\boxed{M^{\beta_*-1}\le1.}
\tag{881.18}
\]

All Möbius and character factors in (881.9) have modulus at most one, the gcd mask is a `0/1` selector, and the literal smooth weight is covered by the fixed budget (881.17).  The physical `n` interval contains `O(Y)` integers.  Consequently, **after first restricting to the deep-short family and then taking absolute values**, one fixed `(h,v)` row contributes at most

\[
\boxed{O(YL^{C_0})}
\tag{881.19}
\]
after the fixed `tau`/tensor restoration.

This is an important simplification relative to the pre-residue bound in G677.  There is no surviving `P_1^{(tau)}(c-an)` divisor weight in (881.9); the projector has already been replaced by its exceptional density.  Hence no `tau(a_hv)` tax is needed in the proof of G881.

For completeness, even on the pre-residue projector one has `(a,c)=1`, so if `d|c-an`, then automatically `(d,a)=1`; the stronger divisor-switch estimate in frozen G608 removes that gcd tax.  G881 does not need this auxiliary observation for (881.19).

---

## 4. Actual `v`-length restoration gives a reciprocal `h` weight

Assume the representative outer dyadic support is

\[
X\le u=hv\le2X.
\tag{881.20}
\]

Fix `h`.  The allowed integers `v` lie in

\[
X/h\le v\le2X/h.
\]

If the row is populated then `h<=2X` because `v>=1`.  Therefore

\[
\#\{v:X\le hv\le2X\}
\le \frac Xh+1
\le \frac{3X}{h}.
\tag{881.21}
\]

No coprimality or squarefree condition is relaxed in the actual sum; (881.21) merely bounds the zero-extended physical set by all integers in the interval.

Combining (881.19) and (881.21), the total contribution of any set of target-supported divisors `h` is bounded by

\[
\ll
XYL^{C_0}
\sum_h\frac1h.
\tag{881.22}
\]

This is the key difference from the earlier crude count

\[
V_*\tau(\operatorname{rad}C).
\]

The physical dyadic relation `u=hv` turns a large target-sharing divisor into an actual reciprocal length factor `1/h` **before positivity is applied across `h`**.

---

## 5. New elementary reciprocal-divisor tail lemma

### G881-A — target-divisor Rankin tail

Let `C<=N`, `L=log N`, `ell=log L`, and assume `ell>=2`.  For every `H>=1`,

\[
T_C(H)
:=
\sum_{\substack{h\mid\operatorname{rad}C\\h\ge H}}
\frac1h.
\]

Then

\[
\boxed{
T_C(H)
\le
H^{-1/\ell}L^{20}
}
\tag{881.23}
\]
for all sufficiently large `N`.  The exponent `20` is deliberately coarse and absolute.

### Proof

Set

\[
\theta:=1/\ell.
\]

Rankin's trick gives

\[
\begin{aligned}
T_C(H)
&\le
H^{-\theta}
\sum_{h\mid\operatorname{rad}C}h^{-1+\theta}\\
&=
H^{-\theta}
\prod_{p\mid C}(1+p^{-1+\theta}).
\end{aligned}
\tag{881.24}
\]

Using `log(1+x)<=x`, it remains to bound

\[
\Sigma:=\sum_{p\mid C}p^{-1+\theta}.
\]

Split at `p=L^2`.

For `p<=L^2`,

\[
p^\theta\le(L^2)^{1/\ell}=e^2,
\]
so

\[
\sum_{\substack{p\mid C\\p\le L^2}}p^{-1+\theta}
\le
e^2\sum_{2\le n\le L^2}\frac1n
\le e^2(1+2\ell).
\tag{881.25}
\]

For `p>L^2`, the condition `ell>=2` gives `theta<=1/2`, hence

\[
p^{-1+\theta}\le p^{-1/2}<L^{-1}.
\]

The number of such prime divisors is at most

\[
\frac{\log C}{\log(L^2)}
\le
\frac{L}{2\ell}.
\]

Therefore

\[
\sum_{\substack{p\mid C\\p>L^2}}p^{-1+\theta}
\le \frac1{2\ell}.
\tag{881.26}
\]

Equations (881.25)--(881.26) imply

\[
\prod_{p\mid C}(1+p^{-1+\theta})
\le
\exp\!\left(e^2(1+2\ell)+\frac1{2\ell}\right)
\le L^{20}
\]
for sufficiently large `N`.  Substitution into (881.24) proves (881.23).

**Classification:** `proved_lemma`, elementary; no prime number theorem or external divisor theorem is used.

---

## 6. Deep-short arbitrary-log deletion

Restrict (881.9) to the physical rows satisfying

\[
h\ge H.
\]

By (881.22) and G881-A,

\[
|\mathfrak S^{(1)}_{\lambda,\rm deep}(H)|
\ll
XYL^{C_0+20}H^{-1/\ell}.
\tag{881.27}
\]

Now choose

\[
H=H_A=\exp(D_A\ell^2).
\]

Then

\[
H_A^{-1/\ell}
=
\exp(-D_A\ell)
=L^{-D_A}.
\tag{881.28}
\]

Taking, for example,

\[
D_A>A+C_0+21
\]
gives

\[
\boxed{
\mathfrak S^{(1)}_{\lambda,\rm deep}(H_A)
=O_A(XYL^{-A}).
}
\tag{881.29}
\]

The finite number/fixed-log family of H4 tensor, frequency, label-preserving principal-mask, and one-count subdivisions is already included in `C_0`; requesting finitely more logarithms therefore promotes (881.29) to the complete matched-short deep collar.

Finally, on `X<=u<=2X`,

\[
v\le X/H_A
\Longrightarrow
h=u/v\ge H_A,
\]
which proves (881.4).

### Sign chronology

The exact signs

\[
\mu(v),\ \mu(n),\ \mu(t_h),\ \sigma(r_h^*),
\]
and the character factors are retained in (881.9) until the deep-short subfamily `h>=H_A` has been isolated.  G881 then takes an absolute bound for that subfamily and **never reuses any of these signs afterward**.  The saving in (881.29) is therefore geometric, not sign-based.

---

## 7. Primitive-`g` support reductions are fully compatible and only help

G755 hostile-certifies the fixed-`z` primitive-`g` compression.  Put

\[
d=(B,C).
\]

If `d` is not squarefree, the primitive coherent short exceptional cell is exactly zero.  When it is squarefree, every squarefree primitive row is

\[
h=e a,
\qquad
 g_h=d e,
\qquad
 t_h=d/a,
\]
with the shared-prime `a` cube aggregated by literal zero extension.

G755 further forces the exceptional-conductor part of `e` from `z`; G783 and its strict-blind duplicate G832 restore the physical squarefree factorization and force every doubled eligible target prime into the primitive-`g` state.  Only singleton nonconductor target primes remain optional.

G881 does not relax any of these facts.  Its tail estimate uses the **larger** superset

\[
\{h:h\mid\operatorname{rad}C,\ h\ge H_A\}.
\]

Intersecting that set with

- the G755 whole-cell conductor gates,
- the forced conductor part of `e`,
- the G783/G832 doubled-prime forcing,
- the cubefree `z` gate,
- the exact singleton optional cube,
- every original physical selector,

can only decrease the absolute sum.  Hence (881.29) survives all promoted primitive-`g` reductions without any additional loss.

G881 deliberately does **not** use the Walsh multiplier of the remaining singleton cube as a cancellation theorem; G783/G832 show that no uniform Walsh contraction is presently available.

---

## 8. Why this is a real advance over the previous short-state sparsity bound

G661/G677 bounded the number of target-sharing states with `v<=V_*` by

\[
O\!\left(V_*\tau(\operatorname{rad}C)\right).
\]

That estimate sees only the number of possible target divisors and therefore leaves a generic subpower divisor factor which cannot be paid by an arbitrary prescribed logarithm.

G881 instead uses the exact dyadic relation `u=hv` **before taking positivity**.  A large `h` does not merely represent one state; it forces the allowed `v` interval to have length `O(X/h)`.  Summing these actual lengths produces

\[
X\sum_{h\ge H,\ h\mid\operatorname{rad}C}\frac1h,
\]
whose tail is logarithmically tiny once `log H >> ell^2`.

Thus G881 turns “few possible short states” into a genuine arbitrary-log theorem on a nontrivial deep-short collar.

---

## 9. Exact remaining short frontier

The theorem does not close the full matched short branch.

After deleting the deep collar, every surviving row satisfies

\[
\boxed{h<H_A.}
\tag{881.30}
\]

Since `u>=X`, this implies

\[
\boxed{v>X/H_A}
\tag{881.31}
\]
within the short branch.  The unresolved object is therefore a **middle/upper finite short packet**: `v` is too large for the reciprocal-`h` tail to be arbitrary-log, but may still be too short for the separate actual-conductor long-contour theorem.

Primitive-`g` support has already removed non-squarefree cells, forced conductor states, forced doubled target primes, and all impossible `z` valuations.  The remaining difficulty is not raw state count.  It is cancellation in the exact finite physical coefficient on the surviving singleton-prime/localizer packet.

A successor theorem must do at least one of:

1. prove signed cancellation in the finite `v` polynomial uniformly for `h<H_A`;
2. prove a physical transfer theorem controlling the singleton primitive-`g` localizer Walsh spectrum;
3. enlarge the long actual-conductor corridor far enough to overlap (881.31);
4. produce an exact recombination with another retained exceptional main.

No such theorem is proved here.

---

## 10. Dependency and chronology audit

At the G881 dependency gate on 2026-09-01:

- G608, G661, G677, G705, G709, G733, G755, G783, G832 and G784 were SHA-256-valid and read-only;
- G824, which was unfinished at dispatch, had subsequently become frozen/hash-valid, but G881 did not need or use it;
- G830 still had no `RESULT.sha256` and its `RESULT.md` was not read-only, so it remained unfinished and was **not used positively**.

This chronology obeys the packet restriction on G824/G830.

No result of an unfinished sibling is used in the proof of (881.29).

---

## 11. Primary-source provenance used positively

### Tao--Teräväinen

Terence Tao and Joni Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, arXiv `2107.02158`, current arXiv version `v4`, last revised 2023-11-09; published / linked by arXiv to JEMS.

Directly read cached primary source:

`outputs/G784/sources/tt_sieve.tex`

SHA-256:

`C5D099FA00638E27E4AD3AD6702EE328322E36E5BE392539953BD447E99B2D93`.

Used only for the local displayed implication (881.14).

### Benli--Goel--Twiss--Zaman

Kübra Benli, Shivani Goel, Henry Twiss, Asif Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv `2410.06082`, current version `v3`, last revised 2026-01-08.

Directly read cached primary source:

`outputs/G784/sources/benli_src/main-arxiv-v3.tex`

SHA-256:

`01059A1A6BAADF97F740F2DFDF5651B4ADD5A796F35C38AC7484EBDAD4B4012F`.

Used for the primitive-character Phragmen--Lindelof upper bound underlying (881.15).  The current arXiv status was rechecked online on 2026-09-01; no later revision or withdrawal was present.

No other external theorem is used positively in the new reciprocal-tail deletion.

---

## 12. Diagnostic

`outputs/G881/check_g881.py` verifies on finite test ranges:

- the Rankin inequality
  \[
  T_C(H)\le H^{-\theta}\prod_{p\mid C}(1+p^{-1+\theta});
  \]
- the dyadic row-count inequality
  \[
  \#\{v:X\le hv\le2X\}\le3X/h;
  \]
- the implication `v<=X/H => h=u/v>=H` on exact integer states;
- the elementary density inequality `M^(beta-1)<=1` for representative `0<beta<1`.

The diagnostic completed with:

- 38,336 Rankin-tail checks;
- 62,248 dyadic row-count checks;
- 592,396 exact deep-short implication checks;
- 2,495 density checks;
- 4,465 pointwise Euler-split checks.

Final output: `G881 CHECK PASS`.

Finite computation is diagnostic only; the infinite theorem is proved in Sections 3--6.

---

## 13. Claim classification

| Claim | G881 status |
|---|---|
| short physical `v` transform has no third pole | **hostile-certified inherited structural theorem** |
| one synchronized matched exceptional label `chi_*` | **hostile-certified inherited structure** |
| `1/L'(beta_*,chi_*) << 1` | **primary-source dependent certified input** |
| shifted projector numerator fixed-polylog on material `tau` | **primary-source dependent proved scalar input** |
| per `(h,v)` post-projector-residue absolute cost `<< Y L^{C_0}` | **proved_lemma from exact physical formula** |
| actual `v`-length restoration `#v_h << X/h` | **proved_lemma** |
| reciprocal target-divisor tail (881.23) | **new proved_lemma** |
| deep-short collar (881.4) arbitrary-log negligible | **new proved component theorem** |
| primitive-`g` forced-support reductions remain compatible | **proved by support monotonicity from frozen G755/G783/G832** |
| whole matched short branch arbitrary-log negligible | **OPEN / not proved** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing theorem

> **G881 matched-short deep-collar theorem.**  On a maintained heavy H4 cell at fixed adversarial even target `N`, let `u=hv` with `h=(u,rad C)` and let `chi_*` be the synchronized primitive matched exceptional character.  Keep the physical short `v` block finite and legally isolate only the first projector exceptional residue.  After the standard fixed-polylog material-frequency, tensor, one-count and label-preserving-mask restoration, every prescribed `A>0` admits a fixed `D_A` such that all matched short rows with `h>=exp(D_A(log log N)^2)` contribute `O_A(XY log^{-A}N)`.  Equivalently the entire physical range `v<=X exp(-D_A(log log N)^2)` is arbitrary-log negligible.  The proof takes positivity only after isolating this deep collar and uses the actual `X/h` row length together with the elementary reciprocal-divisor Rankin tail; it uses no Möbius/character/Walsh cancellation.  G755/G783/G832 forced primitive-`g` support only reduces the summed set.  The surviving middle/upper finite short packet `h<exp(D_A(log log N)^2)` remains open.  H4 and binary Goldbach remain open.
