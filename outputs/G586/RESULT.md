# G586 RESULT — blind hostile duplicate of the all-tau exact H4 primitive collapse

Date: 2026-08-31  
Durable child: `goldbach-g586-260831`  
Logical session: `s_d7513906cf8a1593f22d9736`

## Classification

**PASS — `proved_lemma` / independent hostile certification of Route256's structural core.**

G586 independently rederived the exact all-`tau` primitive collapse before opening G581 or Route256. The blind provisional was frozen read-only at SHA-256

`5cf8a36c53c319a135198ed6569cbe2bd37703cbadd66ef17807d8fa6f61b70a`.

After unblinding, the independent identity agrees exactly with G581 equation (581.1). G586 also proves a slightly stronger localizer form: the collapse survives arbitrary joint smooth factor/ratio localizers, with the exact rescalings of the physical E scale and direct ratio scale made explicit.

Accordingly, the parent may promote Route256 from one-child candidate to **HOSTILE-CERTIFIED H4 ALL-TAU PRIMITIVE-COLLAPSE COMPONENT**, subject to retaining Route250's repaired fixed-gcd centering wording.

This does **not** close H4. At `tau=0`, the clean primitive survivor still contains the fixed-target reflected Mobius-prime correlation `sum mu(n)Lambda(c-an)`. Goldbach remains open.

---

## 1. Exact physical identity

Start from
\[
\mathcal P_q^{(\tau)}(m)
:=\sum_{kE=m\atop(k,q)=1}
\mu(E)(\log k)(k/E)^{i\tau},
\qquad \tau\in\mathbb R.
\tag{1.1}
\]
On one fixed H4 row set
\[
q=Bu,
\qquad
m=C-qn,
\qquad
g=(q,C).
\tag{1.2}
\]
Since
\[
(q,m)=(q,C)=g,
\]
write
\[
q=ga,\qquad C=gc,\qquad m=gM,\qquad M=c-an.
\tag{1.3}
\]
Then
\[
(a,c)=1,\qquad (a,M)=1.
\tag{1.4}
\]

The exact all-tau identity is
\[
\boxed{
\mathcal P_q^{(\tau)}(gM)
=
\mathbf 1_{g\text{ squarefree}}
\mathbf 1_{(M,g)=1}
\mu(g)g^{-i\tau}
\mathcal P_1^{(\tau)}(M).
}
\tag{1.5}
\]
It holds pointwise for every fixed target C, every positive physical row, and every real tau.

---

## 2. Exact support proof

Take one nonzero summand of the left side:
\[
kE=gM,\qquad (k,q)=1,\qquad \mu(E)\neq0.
\]
Because `g|q`, `(k,q)=1` gives `(k,g)=1`. Therefore every prime factor contributed by g to gM must be carried by E.

But `mu(E)neq0` forces E squarefree.

Hence:

- if `p^2|g`, E would have to contain `p^2`, impossible;
- if `p|g` and `p|M`, then gM again contains at least two copies of p, while k cannot contain p, so E would again need `p^2`.

Thus every nonzero summand forces
\[
\boxed{g\text{ squarefree},\qquad (M,g)=1.}
\tag{2.1}
\]
These are **exact zero-support conditions**, not sparse error estimates.

Conversely, on (2.1), every prime of g must appear exactly once in E, so
\[
E=gE',\qquad kE'=M,\qquad (E',g)=1.
\tag{2.2}
\]
This is a bijection between original nonzero representations and factor pairs of M.

---

## 3. Why the residual projector is exactly q=1

From `(q,m)=g` and `q=ga`, `m=gM`,
\[
\gcd(a,M)=1.
\tag{3.1}
\]
Hence every `k|M` is automatically coprime to `a=q/g`. On the support `(M,g)=1`, it is also coprime to g. Therefore the original condition `(k,q)=1` becomes completely vacuous after (2.2).

Moreover
\[
\mu(gE')=\mu(g)\mu(E'),
\]
and
\[
(k/(gE'))^{i\tau}
=g^{-i\tau}(k/E')^{i\tau}.
\]
So
\[
\begin{aligned}
\mathcal P_q^{(\tau)}(gM)
&=\mu(g)g^{-i\tau}
\sum_{kE'=M}
\mu(E')\log k\,(k/E')^{i\tau}\\
&=\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M),
\end{aligned}
\]
which proves (1.5).

The factor `g^{-i tau}` has unit modulus. The proof is exact and uniform in tau; no analytic theorem is involved.

---

## 4. Physical Mobius sign is preserved exactly

On the physical outer `mu(q)` support, q is squarefree. Then g is automatically squarefree and `q=ga` with `(g,a)=1`. Therefore
\[
\mu(q)\mu(g)=\mu(a)=\mu(q/g).
\]
Multiplying (1.5) by the physical sign gives
\[
\boxed{
\mu(q)\mathcal P_q^{(\tau)}(gM)
=
\mathbf 1_{(M,g)=1}
\mu(q/g)g^{-i\tau}
\mathcal P_1^{(\tau)}(M).
}
\tag{4.1}
\]
Thus the one-count signed structure is transported, not discarded.

No favorable cancellation is claimed after a positive norm.

---

## 5. Arbitrary smooth factor/ratio localizers

The identity survives more than separated dyadic weights.

Let W be any bounded smooth joint localizer of the form
\[
W\!\left(
\frac{k}{K},
\frac{E}{E_0},
\frac{k/E}{R}
\right),
\tag{5.1}
\]
with arbitrary compact support and controlled normalized derivatives. Then exactly
\[
\boxed{
\begin{aligned}
&\sum_{kE=gM\atop(k,q)=1}
\mu(E)\log k\,(k/E)^{i\tau}
W\!\left(\frac{k}{K},\frac{E}{E_0},\frac{k/E}{R}\right)\\
&=
\mathbf 1_{g\,sf}\mathbf 1_{(M,g)=1}
\mu(g)g^{-i\tau}
\sum_{kE'=M}
\mu(E')\log k\,(k/E')^{i\tau}\\
&\qquad\qquad\times
W\!\left(
\frac{k}{K},
\frac{E'}{E_0/g},
\frac{k/E'}{gR}
\right).
\end{aligned}
}
\tag{5.2}
\]
Therefore the exact scale map is
\[
\boxed{K\mapsto K,\qquad E_0\mapsto E_0/g,\qquad R\mapsto gR.}
\tag{5.3}
\]
For separated weights this reduces to G581's `W_E(gE')` formula.

The normalized smooth seminorms are unchanged after scale relabeling. There is no hidden polynomial factor of g and no need to reassemble factor cells before the identity is valid.

This verifies the task's `E -> gE'` localizer interface in full generality.

---

## 6. Endpoint and support audit

### Endpoints
The map `E<->E'=E/g` is a literal bijection on surviving integer terms. Hence the algebraic identity has no endpoint collar.

If the rescaled E' support is empty, so was the original support. If only `E'=1` survives, it must remain. No boundary term or smoothing error is generated.

### Nonunit classes
The two relevant gcd facts are exact:
\[
(M,g)>1\implies \mathcal P_q^{(\tau)}(gM)=0,
\]
and
\[
(M,q/g)=1
\]
automatically. Thus no character orthogonality or nonunit-class averaging is inserted.

### Prime powers
The exact support statement concerns the Mobius factor E:

- nonsquarefree g gives zero;
- any common prime of M and g gives zero;
- M itself may still be composite or a proper prime power.

At tau=0 only,
\[
\boxed{\mathcal P_1^{(0)}(M)=(\mu*\log)(M)=\Lambda(M).}
\tag{6.1}
\]
This is prime-power supported, not prime-only.

For tau not equal to zero, `P_1^(tau)` is not Lambda and need not be prime-power supported. Any later prime-power deletion is a separate analytic step and is not part of the exact collapse.

### Fixed target
C is fixed and adversarial. Since `g=(q,C)` is rowwise fixed while n varies, no target average or moving-gcd family is created.

---

## 7. Independent finite diagnostic

Before unblinding, G586 checked 30,856 small `(q,C,n,tau)` / nontrivial factor-weight combinations with
\[
\tau\in\{0,0.37,-1.1,2.25\}.
\]
The maximum floating discrepancy in the weighted transformed identity was approximately
\[
3.18\times10^{-15},
\]
with zero support failures.

A separate scan over `q<100,C<120` found no failure of `(q/g,M)=1`.

These calculations are diagnostics only. Sections 2--5 prove the result.

---

## 8. Blind comparison with G581 and Route256

The frozen blind provisional has SHA-256

`5cf8a36c53c319a135198ed6569cbe2bd37703cbadd66ef17807d8fa6f61b70a`.

Only after that freeze, G586 opened:

- G581 RESULT, SHA-256 `53f559d89fac9cb988ac73b114d5842632a6363ffe4a38b43f02e96914731229`;
- Route256, SHA-256 `48ae01a284d0f6942c6aadbf9963bc7d974da11af2d985771a0d80ea3128779f`;
- Route259, SHA-256 `c8c9eb6c748a51e92f7f6d1237e71b19af3a0cd459ba6683a6e69d30e43a4d37`;
- Route260, SHA-256 `c69ba519b8177f08295910c4f023b21baa4e9a65a73f592c346cfc3b8c9256ad`.

G581 (581.1) and G586 (1.5) are exactly the same identity, with identical squarefree-g and `(M,g)=1` support and the same `mu(g)g^{-i tau}` factor.

G581's localized (581.3) is a special case of (5.2).

Therefore there is no substantive repair to the candidate collapse.

---

## 9. Centering guardrail and Route250 repair

The parent must retain Route250's repaired **fixed physical gcd center**.

On a fixed row, the exact ordinary center is
\[
\boxed{
\mathbf 1_{(q,C)=1}\,\mathfrak p_\tau(m)
=\mathbf 1_{g=1}\,\mathfrak p_\tau(gM),
}
\tag{9.1}
\]
not a coefficientwise `phi(q)/q` Euler-average center.

If one collapses first and then naively centers the primitive projector, one would subtract
\[
I_g(M)\mu(g)g^{-i\tau}\mathfrak p_\tau(M),
\tag{9.2}
\]
which differs from (9.1) on general squarefree `g>1`.

Thus **centering and primitive collapse do not commute coefficientwise**. Route250's global ordinary-density deletion may still be used after the full outer Mobius aggregation, exactly as already hostile-certified there.

Route256 itself states this repaired guardrail correctly. G586 therefore finds no centering defect in Route256's maintained wording.

---

## 10. Certification decision for Route256

Every G586-required gate passes independently:

- all-tau exact identity — **PASS**;
- squarefree-g support — **PASS**;
- `(M,g)=1` support — **PASS**;
- arbitrary smooth k/E factor localizers — **PASS**;
- exact `E=gE'` rescaling — **PASS**;
- direct ratio-scale rescaling — **PASS**;
- endpoints — **PASS**;
- nonunit support — **PASS**;
- prime-power scope — **PASS**;
- fixed target — **PASS**;
- physical Mobius sign / one-count structure — **PASS**;
- fixed-gcd centering guardrail — **PASS with Route250 wording retained**.

Hence
\[
\boxed{
\textbf{Route256 can now be hostile-certified as a structural H4 component reduction.}
}
\tag{10.1}
\]

The certification scope is Route256's exact all-tau primitive-collapse theorem and its localizer/centering interface. G586 does not automatically certify every later analytic attachment appearing elsewhere in G581.

---

## 11. Remaining H4 wall

The collapse is structural, not a cancellation theorem.

At `tau=0` and `g=1`,
\[
\mathcal P_1^{(0)}(c-an)=\Lambda(c-an),
\]
so the surviving clean H4 face contains
\[
\boxed{
\sum_n\mu(n)\Lambda(c-an)W(n)
}
\tag{11.1}
\]
at one fixed adversarial target.

No estimate for (11.1) is proved by the exact collapse. Thus no whole-H4 closure follows.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

No Lean/lake command was run. No push was performed. All G586-created files are under `outputs/G586/`.
