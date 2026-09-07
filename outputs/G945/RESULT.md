# G945 RESULT — projector-only pole-centered fixed-master reflection core

Date: 2026-09-01
Durable child: `goldbach-g945-260901`
Logical session: `s_f719df3be05cfd422d39e6bc`

## Executive verdict

\[
\boxed{\textbf{NEW EXACT FIXED-MASTER / CHARACTER-CANCELLATION REDUCTION + SECOND POLE DELETION; CORE STILL OPEN}}
\]

G945 starts from the hostile-certified unmatched projector-only survivor of G831/G883.  The explicit exceptional projector singular model has already been removed to arbitrary fixed logarithmic precision, leaving the pole-centered fixed-reflection core

\[
\mathcal U_{\rm proj}^{\circ}
=
\int
\sum_h \mathcal B_{h,d,\tau}
\sum_{v,n}
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{*,\tau}^{\circ}(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi},
\tag{945.1}
\]

where

\[
\eta_d=\chi_*\psi_d,\qquad d>1,\qquad (d,q_*)=1,
\tag{945.2}
\]

and `chi_*` is the unique synchronized primitive real exceptional label when it exists.  All physical masks, root/localizer data, one-count constraints, and the surviving outer sign `mu(t_h)` are contained in `mathcal B,W` exactly as in G831/G883.

G945 obtains three new exact reductions.

### 1. One fixed master affine reflection

Write

\[
u=hv,
\qquad
g_h=(Bh,C)=h t_h,
\qquad
a_h=B/t_h,
\qquad
c_h=C/(h t_h).
\tag{945.3}
\]

Then with

\[
\boxed{z:=hvn=un},
\qquad
\boxed{R_C(z):=C-Bz},
\tag{945.4}
\]

one has the exact identity

\[
\boxed{
g_h(c_h-a_hvn)=C-Bhvn=R_C(z).}
\tag{945.5}
\]

Hence every projector-only descendant is sampled from the same fixed adversarial master affine reflection `R_C(z)=C-Bz`; the state dependence is only in the deterministic divisor `g_h` and the physical coefficient measure:

\[
\boxed{
Q_{*,\tau}^{\circ}(c_h-a_hvn)
=
Q_{*,\tau}^{\circ}\!\left(\frac{R_C(z)}{g_h}\right).
}
\tag{945.6}
\]

For fixed `(h,v)`, as `n` varies the master reflected value lies on the physical sparse progression

\[
\boxed{R_C(hvn)\equiv C\pmod{Bhv}=C\pmod{Bu}.}
\tag{945.7}
\]

No target averaging is introduced.

Grouping by `z` is exact.  Define, with literal zero extension for every physical selector,

\[
\mathfrak A_{h,d,\tau}(z)
:=
1_{h\mid z}
\sum_{vn=z/h}
\mu(v)\mu(n)\eta_d(vn)
W_{h,v,\tau}(n).
\tag{945.8}
\]

Then (945.1) is exactly

\[
\boxed{
\mathcal U_{\rm proj}^{\circ}
=
\int
\sum_h \mathcal B_{h,d,\tau}
\sum_z
\mathfrak A_{h,d,\tau}(z)
Q_{*,\tau}^{\circ}\!\left(\frac{C-Bz}{g_h}\right)
\frac{d\tau}{2\pi}.
}
\tag{945.9}
\]

This regrouping changes no tuple multiplicity: every original `(h,v,n)` contributes once to the unique `z=hvn` coefficient.

### 2. The exceptional projector character cancels exactly against the moving label

The source projector `chi_*` is physically coherent on every projector-only row.  Frozen G785/G831 give

\[
\frac{q_*}{(q_*,c_h)}\in\{1,2\},
\qquad
(a_h,c_h)=1.
\tag{945.10}
\]

For a primitive quadratic character of conductor

\[
q_*=2^\nu q_{\rm odd},\qquad \nu\in\{0,2,3\},
\]

condition (945.10) is exactly strong enough for the affine reflection to be a character eigenmap.  There is a unit sign `epsilon_h` such that for every integer `w`,

\[
\boxed{
\chi_*(c_h-a_hw)=\varepsilon_h\chi_*(w).
}
\tag{945.11}
\]

For odd conductor this follows prime-by-prime from `p|c_h`, `p\nmid a_h`.  For conductor `4`, coherence forces `2|c_h`; for conductor `8`, it forces `4|c_h`; the same exact 2-adic identities as in the hostile-certified H4 reflection audit apply.  Nonunits vanish on both sides, so (945.11) is pointwise on all integers.

Now set `w=vn=z/h`.  Since

\[
\eta_d(w)=\chi_*(w)\psi_d(w),
\]

one gets the exact cancellation

\[
\boxed{
\chi_*(c_h-a_hw)\eta_d(w)
=
\varepsilon_h\,1_{(w,q_*)=1}\,\psi_d(w).
}
\tag{945.12}
\]

Thus the exceptional character itself is absent from the raw projector correlation after the fixed-reflection identity is used.  This is stronger than merely saying that the moving label `eta_d` is nonexceptional.

Indeed, writing

\[
Q_{*,\tau}(M)=\chi_*(M)\mathcal P_1^{(\tau)}(M),
\tag{945.13}
\]

(945.12) gives

\[
\boxed{
\mu(v)\eta_d(v)\mu(n)\eta_d(n)
Q_{*,\tau}(M)
=
\varepsilon_h\mu(v)\mu(n)
1_{(vn,q_*)=1}\psi_d(vn)
\mathcal P_1^{(\tau)}(M),
}
\tag{945.14}
\]

with `M=c_h-a_hvn`.

The coefficientwise exceptional centering is

\[
Q_{*,\tau}^{\circ}(M)
=Q_{*,\tau}(M)-c_\tau M^{\beta_*-i\tau-1}.
\tag{945.15}
\]

G831 already proves that the complete physical contribution of the explicit `c_tau M^{...}` model is `O_A(\mathfrak S_{\rm proj}L^{-A})` for every fixed `A`.  Therefore (945.14) may be used in the centered core modulo that already-certified error:

\[
\boxed{
\mathcal U_{\rm proj}^{\circ}
=
\mathcal U_{\rm ordproj}
+O_A(\mathfrak S_{\rm proj}L^{-A}),
}
\tag{945.16}
\]

where `mathcal U_ordproj` is the exact physical packet obtained from (945.1) by replacing the arithmetic factor with the right side of (945.14).

This does not reuse any sign after positivity: the cancellation (945.12) is exact algebra before the G831 absolute restoration of the already-deleted pole model.

### 3. A second, ordinary principal-density model is also arbitrary-log deletable

After (945.14), the remaining projector is the ordinary primitive ratio-twisted projector

\[
\mathcal P_1^{(\tau)}(m).
\]

Frozen G567 gives its exact ordinary local pole density

\[
\boxed{
\mathfrak p_\tau(m)
=m^{i\tau}
\left(
\frac{\log m}{\zeta(1+2i\tau)}
+
\left(\frac1\zeta\right)'(1+2i\tau)
\right),
}
\tag{945.17}
\]

with the removable central value

\[
\boxed{\mathfrak p_0(m)=1.}
\tag{945.18}
\]

Define the ordinary pole-centered projector

\[
\boxed{
\mathcal R_\tau(m)
:=\mathcal P_1^{(\tau)}(m)-\mathfrak p_\tau(m).
}
\tag{945.19}
\]

At the central frequency,

\[
\boxed{\mathcal R_0(m)=\Lambda(m)-1.}
\tag{945.20}
\]

The `mathfrak p_tau` part of (945.14) is also arbitrary-log negligible on the projector-only physical packet.

For fixed legal `(h,v,d,tau)`, the coefficient in the macroscopic `n` variable is

\[
\mu(n)\psi_d(n)1_{(n,q_*)=1}
\tag{945.21}
\]

up to a fixed unit factor from `v`.  Its Dirichlet series is

\[
\boxed{
\frac{1}{L(s,\psi_d)}
\prod_{p\mid q_*}
(1-\psi_d(p)p^{-s})^{-1},
}
\tag{945.22}
\]

because `(d,q_*)=1`.  The finite Euler factors in (945.22) are nonzero for `Re(s)>0` and do not create a near-one pole.

Since `d>1` in a genuinely projector-only mask descendant, `psi_d` is a primitive real nonprincipal label distinct from `chi_*`.  Moreover the common modulus containing `chi_*` and `psi_d` has logarithm `O_A(sqrt(log N))`, inherited from the synchronized conductor box.  The current primary Benli--Goel--Twiss--Zaman Corollary 1.1 (arXiv:2410.06082v3, revised 2026-01-08; published PAMS 154 (2026), 509--525) gives the same Deuring--Heilbronn repulsion used in hostile-certified G831.  At the H4 scales this gives a nonexceptional zero displacement

\[
1-\Re\rho\gg_A\frac{\log\log N}{\sqrt{\log N}}.
\tag{945.23}
\]

Frozen G609 supplies the needed mixed physical seminorms and independent polylogarithmic Mellin height.  Multiplication by the explicit density (945.17) costs only a fixed power of `log N` on the material `tau` range.  Therefore the same one-variable contour argument used by G831 gives, uniformly for each fixed physical `(h,v,d,tau)` block,

\[
\sum_n
\mu(n)\psi_d(n)1_{(n,q_*)=1}
\mathfrak p_\tau(c_h-a_hvn)
W_{h,v,\tau}(n)
\ll_A
Y_{h,v}L^{-A}
\tag{945.24}
\]

for every requested fixed `A`, after reserving spare logarithms for the material `tau` integration and the physical restoration.

The quadratic-mask restoration costs the exact G734 `l^1` factor `D_+/phi(D_+)`, not a divisor-count multiplicity; `v,h` are restored by the inherited physical one-count.  Hence

\[
\boxed{
\mathcal U_{\rm ord\ pole}
=O_A(\mathfrak S_{\rm proj}L^{-A})
\quad\text{for every fixed }A.
}
\tag{945.25}
\]

Combining (945.16) and (945.25), the projector-only centered branch is reduced to

\[
\boxed{
\begin{aligned}
\mathcal U_{\rm proj}^{\rm hard}
={}&
\int
\sum_{h,d}
\widetilde{\mathcal B}_{h,d,\tau}
\sum_{v,n}
\mu(v)\mu(n)
1_{(vn,q_*)=1}\psi_d(vn)\\
&\qquad\qquad\times
\mathcal R_\tau(c_h-a_hvn)
W_{h,v,\tau}(n)
\frac{d\tau}{2\pi},
\end{aligned}
}
\tag{945.26}
\]

up to `O_A(\mathfrak S_{\rm proj}L^{-A})` for every fixed `A`.

In the fixed-master coordinate `z=hvn`, define

\[
\mathfrak M_{h,\tau}(z)
:=
1_{h\mid z}
\sum_{vn=z/h}
\mu(v)\mu(n)W_{h,v,\tau}(n).
\tag{945.27}
\]

Then the sharpest G945 survivor is

\[
\boxed{
\begin{aligned}
\mathcal U_{\rm proj}^{\rm hard}
={}&
\int
\sum_{h,d}
\widetilde{\mathcal B}_{h,d,\tau}
\sum_z
1_{(z/h,q_*)=1}
\psi_d(z/h)
\mathfrak M_{h,\tau}(z)\\
&\qquad\qquad\times
\mathcal R_\tau\!\left(\frac{C-Bz}{g_h}\right)
\frac{d\tau}{2\pi}
+O_A(\mathfrak S_{\rm proj}L^{-A}).
\end{aligned}
}
\tag{945.28}
\]

This is the requested fixed-master projector-only theorem interface.

---

## 1. Dependency gate and scope

The following positive project inputs were verified read-only and hash-valid before use:

```text
G831  5a3353b3ef6439ab003c7d1352b603e3dcc017136778fa63d89154051e8df517
G883  a4c983658cc3993610ce61d2d4ed85aee9a71f5ea420132cc3692bf8c3a2001a
G785  008a687a9c4c9d6738e55b424af99f3e1b477f1308346d8a416f3f882390b98f
G734  e07837449a555f658af52bf5c13e7da4e476cff5a7404c1828f899d0b94eb8cf
G609  40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364
G567  bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66
```

G945 does **not** import the G834/G885 ordinary-H4 Liouville master-reflection theorem into the unmatched exceptional packet.  Those results concern a different post-Cauchy/common-discriminant arithmetic sequence.  The fixed-master identity (945.5) is rederived directly from the projector-only target-sharing coordinates.

The Goldbach target remains one fixed adversarial sufficiently large even `N` throughout.

---

## 2. Exact sign chronology

The target-sharing signs obey

\[
\boxed{
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h),
\qquad g_h=h t_h,
}
\tag{945.29}
\]

on the physical nonzero squarefree support.  Thus there is no independent `mu(h)` sign.

The legal G945 chronology is:

1. impose the exact physical squarefree/gcd/root/localizer support;
2. split the primitive character labels and fix one projector-only mask descendant `d`;
3. use the exact reflection eigenmap (945.11) and character cancellation (945.12);
4. use G831 only for the already-isolated exceptional pole model;
5. subtract the ordinary projector density (945.17) exactly;
6. use the nonexceptional `mu psi_d` one-variable contour only on that explicit smooth density;
7. restore the physical outer family absolutely;
8. do **not** reuse `mu(v)`, `mu(t_h)`, the mask sign, or any other sign after that positivity.

The hard remainder (945.28) retains the two Möbius signs before any future positive estimate.

---

## 3. Why the new reduction does not close the core

The remaining coefficient `mathcal R_tau` has both its distinguished exceptional pole and its ordinary principal projector pole removed.  This is a real analytic simplification, but it is not an arithmetic cancellation theorem.

At `tau=0`,

\[
\mathcal R_0(M)=\Lambda(M)-1,
\]

so the fixed-master hard core contains

\[
\sum_{v,n}
\mu(v)\mu(n)\psi_d(vn)
\bigl(\Lambda(c_h-a_hvn)-1\bigr)
W_{h,v,0}(n),
\tag{945.30}
\]

with the exact coprimality/root/localizer selectors attached.  The smooth `-1` component is already of the type deleted in Section 3, so the genuinely difficult arithmetic is still the prime-weighted fixed reflection.

The full ratio-Fourier reconstruction does not require a theorem at the single point `tau=0`: frozen G609 deletes an arbitrarily narrow central band `|tau|<=L^{-J(A)}` and the far tail.  Thus (945.30) is a theorem-interface diagnostic, not a claim that the literal central frequency contributes macroscopic mass.

However, on the surviving punctured material band, the exact convolution

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,
\qquad
h_\tau(b)=b^{i\tau}\sum_{r\mid b}\mu(r)r^{-2i\tau},
\tag{945.31}
\]

from G567 does not create an independent target average.  Inserting (945.31) into (945.26) gives the fixed-master equation

\[
\boxed{g_hab+Bz=C,\qquad z=hvn,}
\tag{945.32}
\]

with the same adversarial intercept `C`.  The new divisor `b` changes an internal factorization, not the fixed target.  The coefficient `h_tau` is not sparse and is not a finite character convolution.  Current Titchmarsh/shifted-prime theorems audited in the ancestry do not attach to this physical pre-Cauchy coefficient.

Likewise, grouping `v,n` by `z` does not create a free divisor-completion identity.  The exact coefficient is the restricted physical factorization sum (945.27), not the complete convolution `(mu*mu)(z/h)`: the `v`/`n` ranges, localizers, one-count, root data and other selectors are asymmetric and must remain attached.

Therefore no legal exact Möbius inversion, character orthogonality, or existing fixed-target theorem gives

\[
\mathcal U_{\rm proj}^{\rm hard}
\ll_A \mathfrak S_{\rm proj}L^{-A}.
\]

---

## 4. Current literature audit

### Positive source used

The only new external theorem used positively in G945 is the same Deuring--Heilbronn input already hostile-certified in G831, rechecked against the current primary source:

- Kübra Benli, Shivani Goel, Henry Twiss, Asif Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3, revised 2026-01-08, related DOI `10.1090/proc/17450`, published in *Proceedings of the American Mathematical Society* 154 (2026), 509--525.  Corollary 1.1 gives the explicit zero-repulsion form with constants `c1=10`, `c2=1`, `c3=107`, `c4=1/16`.

No corrected/withdrawn status was found; the arXiv page still lists v3 as current on 2026-09-01.

### Comparison/no-attachment checks

These are **not** used positively:

- Jared Duker Lichtman, *Averages of the Möbius function on shifted primes*, arXiv:2009.08969v2, published QJM 2021.  The current arXiv abstract still explicitly calls fixed-shift Möbius cancellation on shifted primes a folklore conjecture and proves an average over shifts instead.
- N. A. Carella, arXiv:2206.12956v3.  Its displayed Theorem 1.1 is conditional on an internal Hypothesis 2.1, so it is not an unconditional fixed-reflection theorem that can be attached to G945.

The G945 physical equation is in any case a reflected/product-lattice problem rather than Lichtman's literal fixed additive-shift geometry.

---

## 5. Sharp successor theorem

The remaining projector-only task can now be stated without the exceptional projector character and without either explicit pole model.

> **Projector-only ordinary-centered fixed-master theorem.**  Fix one adversarial sufficiently large even Goldbach target and one legal hard H4 cell.  For every projector-only dangerous-mask descendant `d>1`, retain the exact physical state data and define `g_h`, `mathfrak M_{h,tau}`, and `mathcal R_tau` by (945.3), (945.27), and (945.19).  Prove, for some fixed `delta>0` (or preferably arbitrary fixed `A`),
> \[
> \boxed{
> \int
> \sum_{h,d}
> \widetilde{\mathcal B}_{h,d,\tau}
> \sum_z
> 1_{(z/h,q_*)=1}\psi_d(z/h)
> \mathfrak M_{h,\tau}(z)
> \mathcal R_\tau\!\left(\frac{C-Bz}{g_h}\right)
> \frac{d\tau}{2\pi}
> \ll
> \mathfrak S_{\rm proj}L^{-\delta}.
> }
> \tag{945.33}
> \]
> The estimate may exploit cancellation across the complete physical `(h,d,v,n,tau)` family before the final absolute value, but it may not replace the fixed target `C` by an average and may not replace `mathfrak M` by a complete divisor convolution without proving the required covariance.

This is strictly narrower than the G831/G883 projector-only centered theorem target:

- the exceptional `chi_*` arithmetic has disappeared from the hard core;
- the exceptional pole model has been deleted;
- the ordinary projector pole density has also been deleted;
- all target descendants are expressed on one fixed master affine reflection `C-Bz`.

What remains is a genuinely centered fixed-target prime/Möbius product-lattice correlation.

**Status:** `OPEN`.

---

## 6. Diagnostics

`outputs/G945/CHECKER.py` is stdlib-only and verifies:

- the exact master lift (945.5) on 20,000 random target-sharing tuples;
- the physical sign identity (945.29) on 24,393 nonzero squarefree cases;
- the odd-conductor reflection eigenmap on 35,000 cases;
- the conductor-4/8 reflection identities on 64,512 cases;
- the exact projector/moving-character cancellation (945.12) on 25,000 cases;
- exact one-count grouping by `z=hvn` on 1,000 arbitrary weighted finite models.

Final output:

```text
PASS master_lift: 20000 cases
PASS sign_chronology: 24393 cases
PASS odd_reflection: 35000 cases
PASS two_adic_reflection: 64512 cases
PASS projector_character_cancellation: 25000 cases
PASS grouping: 1000 cases
ALL_G945_DIAGNOSTICS_PASSED
```

Finite diagnostics support the algebra only; the identities above have direct proofs and the unresolved asymptotic theorem is not computationally verified.

---

## 7. Claim ledger

| Claim | G945 status |
|---|---|
| G831 projector singular-model deletion | **frozen hostile-certified input** |
| G883 canonical unmatched packet | **frozen hostile-certified input** |
| `g_h(c_h-a_hvn)=C-Bhvn` | **proved_lemma / new fixed-master lift** |
| grouping by `z=hvn` preserves one-count | **proved_lemma** |
| source coherence implies `chi_*(c_h-a_hw)=epsilon_h chi_*(w)` | **proved_lemma / exact odd + 2-adic reflection** |
| `chi_*` cancels from projector-only raw correlation against `eta_d=chi_* psi_d` | **proved_lemma / new** |
| hard projector becomes ordinary `P_1^(tau)` weighted by `mu(v)mu(n)psi_d(vn)` | **proved_lemma modulo already-deleted exceptional pole model** |
| ordinary projector principal density `p_tau` | **frozen exact G567 input** |
| `p_tau` contribution on projector-only packet | **arbitrary-log negligible / new component deletion** |
| current BGZT v3 supports the nonexceptional `psi_d` contour | **primary literature / rechecked current** |
| exceptional `chi_*` remains in the G945 hard arithmetic coefficient | **NO** |
| ordinary projector pole remains in the hard arithmetic coefficient | **NO** |
| complete physical factorization may be replaced by `(mu*mu)(z/h)` | **NO / illegal without covariance** |
| G834/G885 ordinary Liouville master theorem may be transplanted directly | **NO / different branch** |
| current shifted-prime theorems close (945.33) | **NO ATTACH** |
| arbitrary-log or fixed-log bound for (945.33) | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G945 projector-only fixed-master promotion.**  Starting from hostile-certified G831/G883, write the target-sharing row as `u=hv`, `g_h=(Bh,C)=h t_h`, `a_h=B/t_h`, `c_h=C/(h t_h)`.  The pole-centered projector argument has the exact master lift `g_h(c_h-a_hvn)=C-Bhvn`; with `z=hvn`, every descendant is a sparse sample of the single fixed affine reflection `C-Bz`.  On a projector-only mask descendant, `eta_d=chi_* psi_d` with `d>1` and `(d,q_*)=1`.  Physical projector coherence implies the exact quadratic reflection eigenmap `chi_*(c_h-a_hw)=epsilon_h chi_*(w)`, including the conductor-4/8 half-conductor collar.  Hence in the raw projector term the exceptional character cancels pointwise: `chi_*(M)eta_d(vn)=epsilon_h 1_{(vn,q_*)=1}psi_d(vn)`.  The difference between the pole-centered coefficient and this raw term is exactly the exceptional pole model already deleted by G831.  The surviving projector is therefore the ordinary `P_1^(tau)`.  Subtract its explicit ordinary principal density `p_tau`; because `psi_d` is a primitive real nonexceptional label distinct from `chi_*`, BGZT Deuring--Heilbronn plus the G609 mixed-seminorm/height interface gives arbitrary-log cancellation for that smooth density term, with legal physical restoration.  The exact hard survivor is consequently (945.28): an ordinary pole-centered projector `R_tau`, weighted by the two physical Möbius signs and `psi_d(z/h)`, sampled at `(C-Bz)/g_h` on one fixed adversarial master target.  At `tau=0`, `R_0=Lambda-1`; the central frequency itself is removable in the integrated Fourier reconstruction, but it exposes the remaining theorem class.  No current theorem controls the full fixed-target product-lattice correlation (945.33).  H4 and binary Goldbach remain open.

\[
\boxed{\textbf{G945: genuine structural reduction and a second arbitrary-log pole deletion; no H4 closure.}}
\]
