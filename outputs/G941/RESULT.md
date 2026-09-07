# G941 RESULT — middle/upper matched-short complexity compression

Date: 2026-09-01  
Durable logical session: `s_a5792396c9c16d47e936f2ec`

## Verdict

\[
\boxed{
\textbf{POSITIVE HIGH-COMPLEXITY ARBITRARY-LOG DELETION}
\;+
\textbf{EXACT LOW-}h\textbf{ TRUNCATED-DIVISOR COMPRESSION;}
\quad
\textbf{THE LOW-COMPLEXITY CORE REMAINS OPEN.}
}
\]

G941 continues the matched exceptional short-\(v\) branch after G881.  Fix one sufficiently large adversarial even target \(N\), put

\[
L:=\log N,\qquad \ell:=\log L,
\]

and on one maintained H4 physical cell write

\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1,
\qquad u\asymp X,\quad n\asymp Y,
\qquad z:=hvn=un.
\]

G881 deletes, for every requested logarithmic accuracy, the deep collar

\[
h\ge H,
\qquad
H:=\exp(D\ell^2)
\]

with a suitable fixed \(D>0\).  G941 studies the surviving finite/middle block

\[
\boxed{h<H.}
\tag{941.1}
\]

The main new result is that the difficult part of this block is **not** the high-complexity set of product states.  Define the exact physical decomposition count

\[
\boxed{
D_H(z)
:=
\#\big\{(h,v,n):
\text{the matched short physical row is nonzero},
\ h<H,\ hvn=z
\big\}.
}
\tag{941.2}
\]

Every original factor/product/ratio selector, one-count condition, squarefree restriction, primitive-\(g\) mask, exceptional-label condition, endpoint and smooth localizer is included literally in the phrase “physical row is nonzero”.  Thus \(D_H\) is a count of the actual zero-extended physical states, not a relaxed arithmetic model.

G941 proves the elementary second-moment bound

\[
\boxed{
\sum_{z\le Z}D_H(z)^2
\le
Z(1+\log Z)^8.
}
\tag{941.3}
\]

Consequently, for any \(T\ge1\),

\[
\boxed{
\sum_{\substack{z\le Z\\D_H(z)>T}}D_H(z)
\le
\frac{Z(1+\log Z)^8}{T}.
}
\tag{941.4}
\]

On the post-first-projector-residue matched functional, one individual physical triple has absolute cost at most a fixed power \(L^{C_0}\) after the standard material-\(\tau\), tensor, one-count, mask and smooth-localizer restoration.  This is exactly the same fixed-polylog budget used in G881; the exceptional density satisfies \(M^{\beta_*-1}\le1\) for the positive physical integer \(M=c_h-a_hvn\).

Since on the maintained cell \(z=un\ll XY\), (941.4) gives

\[
\left|\mathfrak S^{(1)}_{\lambda,\rm sh}
\big|_{D_H(z)>T}\right|
\ll
XY\,L^{C_0+8}T^{-1}.
\tag{941.5}
\]

Therefore, for every fixed \(A>0\), choosing

\[
\boxed{T_A:=L^{A+C_0+10}}
\tag{941.6}
\]

gives the new arbitrary-log deletion

\[
\boxed{
D_H(z)>T_A
\quad\Longrightarrow\quad
\text{total matched-short contribution }=O_A(XY L^{-A}).
}
\tag{941.7}
\]

Thus, after G881 and G941, the genuinely unresolved middle/upper short exceptional main can be restricted to

\[
\boxed{
h<H,\qquad D_H(z)\le T_A,}
\tag{941.8}
\]

so **each surviving product state \(z\) carries only a fixed-polylogarithmic number of raw physical \((h,v,n)\) states**.  This is a strict improvement over a generic subpower/divisor-state description.

G941 also combines the full primitive-\(g\) physical support of G832 with the low-\(h\) restriction.  On a physically base-admissible fixed \(z\), G832 gives

\[
e=e_0(z)f,\qquad f\mid T(z),
\]

and

\[
a=A_2(z)b,\qquad b\mid A_1(z),
\]

with

\[
H_0(z):=e_0(z)A_2(z),
\qquad
h=e a=H_0(z)fb.
\tag{941.9}
\]

The prime sets underlying \(T(z)\) and \(A_1(z)\) are disjoint: \(T\) consists of optional nonconductor C-only singleton primes, while \(A_1\) consists of optional shared-simple singleton primes.  Hence

\[
m:=fb
\]

determines the pair uniquely:

\[
f=(m,T(z)),
\qquad
b=(m,A_1(z)).
\tag{941.10}
\]

The entire two-dimensional physical singleton cube therefore collapses **exactly** on the low-\(h\) branch to the single truncated divisor variable

\[
\boxed{
H_0(z)<H,
\qquad
m\mid T(z)A_1(z),
\qquad
m<\frac{H}{H_0(z)}.
}
\tag{941.11}
\]

More explicitly, if \(\widetilde{\mathcal A}^{\rm sh}_{h,\lambda,\tau}(z/h)\) denotes the same zero-extended physical amplitude as in G832, then the exact low-\(h\) inner coefficient is

\[
\boxed{
\begin{aligned}
\mathscr I_H(z)
={}&
1_{\rm phys\text{-}base}(z)
\sum_{\substack{m\mid T(z)A_1(z)\\H_0(z)m<H}}
\mu((m,T(z)))\chi_*((m,T(z)))\\
&\times (m,T(z))^{1-\beta_*}
\widetilde{\mathcal A}^{\rm sh}_{H_0(z)m,\lambda,\tau}
\!\left(\frac{z}{H_0(z)m}\right),
\end{aligned}}
\tag{941.12}
\]

up to the common fixed-\(z\) scalar already displayed in G832.  No physical selector has been discarded.  Equation (941.12) is an exact reindexing of the G832 \((f,b)\) sum after imposing \(h<H\).

A first exact consequence is

\[
\boxed{H_0(z)\ge H\quad\Longrightarrow\quad\mathscr I_H(z)=0.}
\tag{941.13}
\]

Thus the product of all forced primitive-\(g\)/shared-double coordinates contained in \(H_0(z)\) must itself be below \(\exp(D\ell^2)\).  In particular, every allowed doubled shared-simple prime and every allowed forced doubled C-only prime is absorbed into a forced product smaller than \(H\); the conductor/deep-shared zero sectors of G832 remain exact zero sectors.

On the remaining low-complexity set (941.8), every nonzero \(m\)-state in (941.12) supports at least one raw physical \((h,v,n)\) triple.  Hence

\[
\boxed{
\#\{m:\text{the term in (941.12) is nonzero}\}
\le D_H(z)\le T_A.
}
\tag{941.14}
\]

So the surviving exceptional coefficient is a **fixed-polylog-state truncated divisor polynomial per product point \(z\)**.

This does not yet prove cancellation.  The remaining core can have \(D_H(z)=1\), in which case there is no internal state pairing to exploit.  The inherited sign chronology also blocks the obvious formal cancellations:

- \(\mu(h)\) is already spent algebraically in
  \[
  \mu(hv)\mu(g_h)=\mu(v)\mu(t_h);
  \]
- at fixed product \(w=vn\), squarefree divisor splits have the same \(\mu(v)\mu(n)\) sign;
- the apparent \(g_h^{-i\tau}\) phase disappears after the affine density is restored at fixed \(z\);
- G832 proves that the optional primitive-\(g\) singleton cube has no free exact Walsh-zero direction.

Therefore the compression (941.12) does **not** create a missing sign or oscillation.  Any further theorem must use actual variation of the physical amplitudes across \(z\), \(v\), or the surviving singleton coordinates.

There is also a useful conductor-scale localization.  The hostile-audited G879 actual-conductor corridor applies on a genuinely Mellin-admissible row when

\[
\log V_h
\ge
C_A^\sharp\big(\ell^2+\log q_*\big),
\qquad
V_h\asymp X/h.
\tag{941.15}
\]

Hence a Mellin-admissible row that truly remains in the finite/middle short complement and satisfies \(h<H=\exp(D\ell^2)\) must obey

\[
\boxed{
\log X
\le
(D+C_A^\sharp)\ell^2
+C_A^\sharp\log q_*+O(1).
}
\tag{941.16}
\]

Thus the unresolved smooth middle/upper short core is confined to a pre-asymptotic actual-conductor window

\[
X\le q_*^{O_A(1)}\exp(O_A(\ell^2)).
\tag{941.17}
\]

Rows with a genuinely non-Mellin hard breakpoint remain outside this comparison and require a separate smoothing/transfer theorem; G941 does not silently put them into the corridor.

The strongest justified conclusion is therefore:

\[
\boxed{
\begin{array}{c}
\text{deep }h\text{ tail: arbitrary-log deleted by G881};\\
\text{low-}h\text{, high-}D_H(z)\text{ collar: arbitrary-log deleted by G941};\\
\text{remaining core: }D_H(z)\le (\log N)^{O_A(1)},\ 
H_0(z)<H,\ 
\text{single truncated }m\text{-sum};\\
\text{cancellation of that low-complexity core: OPEN.}
\end{array}}
\tag{941.18}
\]

\[
\boxed{\text{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting object and sign chronology

G941 uses G881 as the immediate frozen starting theorem.  After the source-legal first projector exceptional residue, the matched finite short functional is

\[
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,\rm sh}
={}&
\int_{\mathbb R}
\sum_h A_{h,\tau}
\sum_v\mu(v)\chi_*(v)
\sum_n\mu(n)\chi_*(n)\\
&\times1_{(c_h-a_hvn,g_h)=1}
(c_h-a_hvn)^{\beta_*-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,n;g_h)
\frac{d\tau}{2\pi},
\end{aligned}
\tag{941.19}
\]

with all physical selectors retained by zero extension and

\[
g_h=(Bh,C)=h t_h,
\qquad
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
\tag{941.20}
\]

G941 first restricts to the exact family being estimated and only then takes absolute values.  No Möbius, character, root-number, kappa or Walsh sign is reused after that positivity step.

The exceptional scalar/material-frequency/localizer restoration is inherited from frozen G881 and costs a fixed \(L^{C_0}\).  No new external analytic theorem is needed for G941's new complexity lemma.

---

## 2. New divisor-moment lemma

Let \(d_k(n)\) denote the ordered \(k\)-fold divisor function.

### G941-A

For every integer \(z\ge1\),

\[
D_H(z)\le d_3(z).
\tag{941.21}
\]

Indeed every surviving physical state is one ordered positive factorization \(z=hvn\); all physical restrictions only delete such factorizations.

Moreover

\[
\boxed{d_3(z)^2\le d_9(z).}
\tag{941.22}
\]

To prove this it is enough to check prime powers.  For \(p^a\),

\[
d_3(p^a)=\binom{a+2}{2},
\qquad
d_9(p^a)=\binom{a+8}{8}.
\]

Set

\[
F(a):=
\frac{\binom{a+8}{8}}{\binom{a+2}{2}^2}.
\]

Then \(F(0)=1\) and

\[
\frac{F(a+1)}{F(a)}
=
\frac{(a+9)(a+1)}{(a+3)^2}
=
1+\frac{4a}{(a+3)^2}
\ge1.
\]

Hence \(F(a)\ge1\) for all \(a\ge0\), proving (941.22) multiplicatively.

Finally,

\[
\sum_{z\le Z}d_9(z)
=
\#\{m_1\cdots m_9\le Z\}
\le
Z\left(\sum_{m\le Z}\frac1m\right)^8
\le
Z(1+\log Z)^8.
\tag{941.23}
\]

Combining (941.21)--(941.23) proves (941.3).

**Classification:** new `proved_lemma`, elementary.

---

## 3. High-complexity collar deletion

Define

\[
\mathcal Z_T:=\{z:D_H(z)>T\}.
\]

By positivity,

\[
\sum_{z\in\mathcal Z_T}D_H(z)
\le
T^{-1}\sum_zD_H(z)^2.
\tag{941.24}
\]

On one maintained dyadic cell, \(u\asymp X\), \(n\asymp Y\), so \(z=un\ll XY\).  Therefore (941.3) gives

\[
\sum_{z\in\mathcal Z_T}D_H(z)
\ll
XYL^8T^{-1}.
\tag{941.25}
\]

For one physical triple in (941.19), the positive integer

\[
M=c_h-a_hvn
\]

satisfies

\[
M^{\beta_*-1}\le1
\]

because \(0<\beta_*<1\).  All Möbius/character/root-number factors have modulus at most one, and the remaining legal restoration is bounded by \(L^{C_0}\).  Thus the contribution supported on \(\mathcal Z_T\) is bounded by (941.5).

Choosing (941.6) proves (941.7).

This argument does not average over targets.  It averages only over the internal product coordinate \(z=un\) while the same adversarial target \(N\) remains fixed throughout.

---

## 4. Full primitive-g support plus the low-h cutoff

Frozen G832 gives the exact physical primitive-\(g\) support.  On a physically base-admissible \(z\),

\[
e=e_0(z)f,
\qquad f\mid T(z),
\tag{941.26}
\]

where \(T(z)\) contains only genuinely optional nonconductor C-only singleton primes.  The shared-simple factor is

\[
a=A_2(z)b,
\qquad b\mid A_1(z),
\tag{941.27}
\]

with every doubled shared-simple prime forced into \(A_2(z)\) and only singleton shared-simple primes optional in \(A_1(z)\).

Since \(h=ea\), define

\[
H_0(z)=e_0(z)A_2(z).
\]

Then (941.9) follows.  The prime supports of \(T\) and \(A_1\) are disjoint by construction, so multiplication gives a bijection

\[
(f,b)
\longleftrightarrow
m=fb,
\qquad
m\mid T A_1.
\tag{941.28}
\]

Under this bijection the low-\(h\) condition is exactly

\[
H_0m<H.
\]

Substituting \(f=(m,T)\) into G832's exact coefficient gives (941.12).  No cancellation or approximation is involved.

**Classification:** new `proved exact compression`, using frozen G832 support identities.

---

## 5. Forced-support corollary

Because \(m\ge1\), every nonzero low-\(h\) state satisfies

\[
H_0(z)<H.
\]

Thus every target prime forced by G832 into \(e_0\) or \(A_2\) contributes to one product which is itself below \(H\).  Any physical base state with \(H_0(z)\ge H\) is deleted exactly before any analytic estimate.

This does not force all optional singleton primes to be small: a large optional singleton may be absent from \(h\) and lie in the complementary physical factor.  G941 makes no stronger claim.

---

## 6. Low-complexity core and exact obstruction

After (941.7), only \(D_H(z)\le T_A\) need be retained.  Since each nonzero term of (941.12) corresponds to at least one physical factorization \(z=hvn\), (941.14) follows.

The resulting state complexity is therefore fixed-polylogarithmic, but this is **not** a cancellation theorem.  In particular a product point with \(D_H(z)=1\) has no internal state sum to cancel.

The known exact no-go facts remain binding:

1. no free \(\mu(h)\) sign survives (941.20);
2. fixed-product squarefree \(v/n\) splits are sign-preserving;
3. the apparent \(g_h^{-i\tau}\) oscillation is consumed by the affine density at fixed \(z\);
4. the optional primitive-\(g\) singleton Walsh factors are nonzero in every direction.

Therefore any theorem that closes the core must use structure not contained in bare state support/counting.

---

## 7. Comparison with the actual-conductor long corridor

Frozen hostile-audited G879 gives the actual-conductor row corridor (941.15).  On a row with \(u\asymp X\) and \(h<H\),

\[
V_h\asymp X/h.
\]

If a genuinely Mellin-admissible row is outside that long corridor, then

\[
\log(X/h)
<
C_A^\sharp(\ell^2+\log q_*)+O(1).
\]

Using \(\log h<D\ell^2\) yields (941.16)--(941.17).

This is a structural confinement only.  G941 does not apply the long contour through a hard breakpoint and does not claim that the extracted matched long residue is zero.

---

## 8. Successor theorem target

After G941 the finite matched-short theorem wall can be stated cleanly:

> Control, at one fixed adversarial target, a family of product points \(z\) for which (i) the forced primitive support satisfies \(H_0(z)<\exp(D\ell^2)\); (ii) the exact inner arithmetic state is the single truncated divisor variable (941.12); (iii) at most \((\log N)^{O_A(1)}\) raw physical states occur at each surviving \(z\); and (iv) on smooth rows the outer length is at most \(q_*^{O_A(1)}\exp(O_A(\ell^2))\) if it lies below the long actual-conductor corridor.

A successor theorem must provide at least one of:

- cancellation in the low-complexity \(z\)-sum using the actual physical localizer variation;
- a short exceptional \(\mu\chi_*\) theorem with these affine/product weights in the pre-asymptotic conductor range;
- a quantitative physical Walsh/localizer bound on the single truncated \(m\)-sum;
- a legal smoothing-transfer theorem that moves non-Mellin breakpoint rows into an analyzable class.

Bare divisor sparsity alone is no longer the main obstruction.

---

## 9. Diagnostic

`outputs/G941/check_g941.py` completed with:

```text
prime-power d3^2<=d9 checks: 3000
second-moment cases: 25; point checks: 3275
(f,b)<->m bijection trials: 1000
synthetic nonzero-m <= raw-state trials: 500
G941 CHECK PASS
```

The script checks only finite instances of the elementary inequalities, the high-complexity tail inequality, the exact disjoint-support `(f,b)<->m` reindexing, the forced-base zero, and the relation between nonzero compressed states and raw physical states.  It is diagnostic only; the infinite statements are proved in Sections 2--6.

---

## 10. Dependency / provenance gate

At the G941 dependency gate the following project inputs were frozen, SHA-256-valid and read-only:

- G881: `63cf7afee5b55a5f0001124d78e9bd8469a4a5814518d6cb685357077d9b9002`;
- G832: `bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6`;
- G879: `b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc`;
- G709: `7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`;
- G733: `67005348cdbfec684419e2852448a1071288b439deafac23eb6d52d1c80ba1a6`.

G941 introduces no new external theorem.  Its new analytic content is elementary divisor-moment counting plus exact reindexing of frozen physical support.  Thus no new primary-source status claim is required.

No target averaging is used.  No Lean/lake command is used.  No push/reset/rebase/clean is used.  G941 writes only under `outputs/G941`.

---

## 11. Claim classification

| Claim | G941 status |
|---|---|
| G881 deep collar `h>=exp(D ell^2)` arbitrary-log negligible | **frozen proved project input** |
| exact physical count `D_H(z)` preserves one-count | **definition / exact** |
| `D_H(z)<=d_3(z)` | **new proved_lemma** |
| `d_3(z)^2<=d_9(z)` | **new proved_lemma** |
| second moment (941.3) | **new proved_lemma** |
| high-complexity collar (941.7) arbitrary-log negligible | **new proved component theorem** |
| G832 physical support `e=e_0 f`, `a=A_2 b` | **frozen proved project input** |
| low-h two-cube to one-variable compression (941.12) | **new proved exact compression** |
| forced base product `H_0>=H` gives zero in G941 survivor | **new exact corollary** |
| low-complexity core has at most fixed-polylog raw states per `z` | **new proved compression** |
| smooth short complement is actual-conductor confined by (941.16) | **proved comparison from frozen G879** |
| low-complexity core arbitrary-log negligible | **OPEN / not proved** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing theorem

> **G941 middle/upper matched-short compression theorem.**  Fix one sufficiently large adversarial even target \(N\).  After G881 deletes the matched short rows with \(h\ge H=\exp(D(\log\log N)^2)\), define \(D_H(z)\) to be the number of exact surviving physical triples \((h,v,n)\) with \(hvn=z\).  Then \(D_H(z)\le d_3(z)\), \(d_3(z)^2\le d_9(z)\), and therefore \(\sum_{z\le Z}D_H(z)^2\le Z(1+\log Z)^8\).  Since one post-projector-residue physical triple has only fixed-polylog absolute cost, every prescribed \(A\) admits a fixed-polylog threshold \(T_A=(\log N)^{O_A(1)}\) such that all product points with \(D_H(z)>T_A\) contribute \(O_A(XY\log^{-A}N)\).  On the complement, full G832 primitive-\(g\) support gives \(h=H_0(z)f b\) with \(f\mid T(z)\), \(b\mid A_1(z)\), disjoint prime supports, so the complete low-\(h\) singleton cube reindexes exactly to one variable \(m=fb\mid T(z)A_1(z)\) with \(H_0(z)m<H\); in particular \(H_0(z)<H\) and at most \(T_A\) raw physical states remain per \(z\).  Smooth rows below the G879 long corridor additionally satisfy \(X\le q_*^{O_A(1)}\exp(O_A((\log\log N)^2))\).  No free Möbius, phase or primitive-\(g\) Walsh cancellation remains, and low-complexity points may be singleton states, so the compressed core is still open.  H4 and binary Goldbach remain open.
