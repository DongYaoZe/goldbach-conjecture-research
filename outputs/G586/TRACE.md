# G586 TRACE

Date: 2026-08-31
Durable child: `goldbach-g586-260831`
Logical session: `s_d7513906cf8a1593f22d9736`

## 0. Scope and blindness

Task: blind hostile duplicate of G581 all-tau exact H4 primitive collapse.

Required blind fence: before provisional freeze, do not read `outputs/G581`, Route256, Route259, Route260, or substantive synthesis derived from G581.

The substantive fence was preserved. Before freezing `PROVISIONAL.md`, I used only:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G586.md`, SHA-256 `7298db586ef9ad6ed0172691045f261cebe9af9023a964073e61f74d558495dc`;
- pre-Route256 Route250 projector context, SHA-256 `7089255c325322fba4b6a4f85ec207b8d00346c035fcd3800cb95d3894750e34`;
- pre-Route256 Route251 tau=0 context, SHA-256 `ae503d8ca493f83cf214577f5d89d745dd02baeb8be0e005405554d3abe39399`;
- elementary gcd/divisor/Mobius algebra.

Route251's final editorial sentence says only that G581 later found a stronger all-tau candidate. That is the same meta-information already disclosed by the G586 task title/objective; it contains no G581 formula, proof, or support condition. No mathematical content from G581 was available before the provisional derivation.

`PROVISIONAL.md` was frozen read-only before unblinding, SHA-256:
`5cf8a36c53c319a135198ed6569cbe2bd37703cbadd66ef17807d8fa6f61b70a`.

No external literature theorem is used positively in G586's new proof. The core result is elementary and exact, so the task's primary-source rule is vacuous for the new lemma. Route250/251 are used only as already-certified project context.

## 1. Setup and row gcd

Start from the physical ratio-Mellin projector
\[
P_q^{(\tau)}(m)
=\sum_{kE=m\atop(k,q)=1}\mu(E)\log k\,(k/E)^{i\tau}.
\]
On a fixed H4 row,
\[
q=Bu,\qquad m=C-qn,
\qquad g=(q,C).
\]
The elementary identity
\[
(q,m)=(q,C)=g
\]
holds for every n. Write
\[
q=ga,\quad C=gc,\quad m=gM,
\quad M=c-an.
\]
Then
\[
(a,c)=1,
\qquad (a,M)=1.
\]
Equivalently `(q/g,M)=1`.

This fixed-row fact is important: g is fixed as n varies. No target average or n-dependent gcd partition is introduced.

## 2. Independent exact support proof

Take one nonzero summand:
\[
kE=gM,
\qquad (k,q)=1,
\qquad \mu(E)\ne0.
\]
Since `g|q`, `(k,q)=1` implies `(k,g)=1`. Therefore every prime factor of g occurring in gM must be supplied by E.

Since `mu(E)ne0`, E is squarefree.

- If `p^2|g`, then E would need at least two copies of p, impossible.
- If `p|g` and `p|M`, then gM again contains at least two copies of p, while k cannot contain p, so E would need p^2, impossible.

Hence a nonzero term forces
\[
\boxed{g\text{ squarefree},\qquad (M,g)=1.}
\]
These are exact support conditions, not negligible error sets.

Conversely, on this support every prime of g occurs exactly once in E, so
\[
E=gE',\qquad kE'=M,\qquad (E',g)=1.
\]
This is a bijection between original nonzero representations and factor pairs of M.

## 3. Independent all-tau collapse

Because `(q/g,M)=1`, every k dividing M is automatically coprime to q/g. Because `(M,g)=1`, it is also coprime to g. Thus `(k,q)=1` becomes vacuous after `E=gE'`.

Moreover
\[
\mu(gE')=\mu(g)\mu(E'),
\qquad
(k/(gE'))^{i\tau}=g^{-i\tau}(k/E')^{i\tau}.
\]
Therefore, for every real tau,
\[
\boxed{
P_q^{(\tau)}(gM)
=1_{g\,sf}1_{(M,g)=1}
\mu(g)g^{-i\tau}P_1^{(\tau)}(M).
}
\tag{T3.1}
\]

This is uniform in tau and exact. The factor `g^{-i tau}` has modulus one. No analytic theorem, contour movement, or limiting argument is involved.

At tau=0,
\[
P_1^{(0)}(M)=(\mu*\log)(M)=\Lambda(M),
\]
so T3.1 specializes to the tau=0 primitive collapse.

For tau nonzero, `P_1^(tau)` is not Lambda and is not prime-power supported. This guardrail was maintained throughout.

## 4. Physical outer Mobius sign

On the physical outer `mu(q)` support, q is squarefree. Then g is automatically squarefree and q=ga with `(g,a)=1`. Multiplying T3.1 by mu(q),
\[
\mu(q)\mu(g)=\mu(a)=\mu(q/g),
\]
so
\[
\boxed{
\mu(q)P_q^{(\tau)}(gM)
=1_{(M,g)=1}\mu(q/g)g^{-i\tau}P_1^{(\tau)}(M).
}
\tag{T4.1}
\]
The signed one-count structure is therefore transported exactly. G586 never spends the sign in a positive norm.

## 5. Arbitrary localizer interface

I proved a coefficient-level form stronger than the separated localizer statement later seen in G581.

For any bounded/smooth joint localizer
\[
W\left(k/K,E/E_0,(k/E)/R\right),
\]
substitution `E=gE'` gives exactly
\[
\begin{aligned}
&\sum_{kE=gM\atop(k,q)=1}
\mu(E)\log k\,(k/E)^{i\tau}
W\left(k/K,E/E_0,(k/E)/R\right)\\
&=1_{g\,sf}1_{(M,g)=1}\mu(g)g^{-i\tau}
\sum_{kE'=M}\mu(E')\log k\,(k/E')^{i\tau}\\
&\qquad\qquad\times
W\left(k/K,E'/(E_0/g),(k/E')/(gR)\right).
\end{aligned}
\tag{T5.1}
\]
Thus:

- K unchanged;
- physical E scale `E_0 -> E_0/g`;
- direct ratio scale `R -> gR`;
- normalized smooth seminorms unchanged after scale relabeling;
- no separability of W is required;
- no positive g-power family cost occurs.

For separated `W_K(k)W_E(E)`, this becomes exactly `W_E(gE')` as in G581.

## 6. Endpoint/nonunit/prime-power audit

### Endpoints
The factor map is a bijection, so no boundary term exists. If the rescaled E' cell is empty, the original cell is empty. If only E'=1 remains, it must be retained. The algebraic identity itself has no fixed-margin restriction.

### Nonunit support
`(M,g)>1` is exact zero support. Separately `(M,q/g)=1` is automatic from `g=(q,m)`, so no character decomposition or nonunit-residue averaging is needed.

### Prime powers
- nonsquarefree g is exact zero;
- common primes of M and g are exact zero;
- M itself may be composite or a proper prime power;
- only at tau=0 does the residual projector equal Lambda(M), which still includes proper prime powers.

Hence G586 does not convert the exact collapse into a prime-only theorem.

### Fixed target
All identities are pointwise for fixed adversarial C and hence for the parent fixed adversarial N. No target average is used.

## 7. Diagnostic finite checks

A transient Python check covered 30,856 small `(q,C,n,tau)`/factor-weight cases with tau in `{0,0.37,-1.1,2.25}`. Maximum floating discrepancy in the transformed weighted identity was `3.18e-15`; support failures were zero.

A separate scan over `q<100,C<120` found no failure of
\[
(q/g,M)=1.
\]

These checks are diagnostic only; Sections 2--5 are the proof.

## 8. Post-freeze unblinding

After the provisional was frozen, I read:

- G581 RESULT, SHA-256 `53f559d89fac9cb988ac73b114d5842632a6363ffe4a38b43f02e96914731229`;
- Route256, SHA-256 `48ae01a284d0f6942c6aadbf9963bc7d974da11af2d985771a0d80ea3128779f`;
- Route259, SHA-256 `c8c9eb6c748a51e92f7f6d1237e71b19af3a0cd459ba6683a6e69d30e43a4d37`;
- Route260, SHA-256 `c69ba519b8177f08295910c4f023b21baa4e9a65a73f592c346cfc3b8c9256ad`.

### Exact agreement with G581
G581 equation (581.1) is exactly T3.1, with the same two support indicators, same `mu(g)g^{-i tau}`, and same primitive `P_1^(tau)(M)`.

G581's physical-cell equation (581.3) uses separated localizers `W_K(k)W_Q(E)`. T5.1 reproduces it and extends it to arbitrary joint smooth factor/ratio localizers with explicit scale transformation.

G581's finite diagnostic used different ranges and tau values; agreement is therefore independent rather than the same finite test replayed.

### Centering precision
G581 RESULT includes an older all-gcd average center `phi(q)/q p_tau`. Route250 already repaired the physical row center: the exact ordinary pole on a fixed row is
\[
1_{(q,C)=1}\,p_\tau(m)=1_{g=1}\,p_\tau(m),
\]
while the Euler-average center is only globally equivalent after the outer Mobius cancellation.

Route256 itself correctly states the repaired guardrail: centering does not commute coefficientwise and Route250's exact fixed-gcd center must be transported honestly.

This can also be seen directly. If one collapses first and subtracts the primitive q=1 center, the transported subtraction would be
\[
I_g(M)\mu(g)g^{-i\tau}p_\tau(M),
\]
whereas the original fixed-row center is
\[
1_{g=1}p_\tau(gM).
\]
They coincide on g=1 but differ in general squarefree g>1. Thus coefficientwise recentering is illegal; only Route250's already-certified aggregate density deletion may be used globally.

## 9. Certification decision

G586 returns **PASS** on every item required by its task:

- exact all-tau identity: PASS;
- squarefree-g support: PASS;
- `(M,g)=1` support: PASS;
- arbitrary smooth factor/ratio localizers: PASS, with a stronger joint-weight statement;
- `E -> gE'` rescaling: PASS;
- endpoint support: PASS;
- nonunit support: PASS;
- prime-power guardrails: PASS;
- fixed adversarial target: PASS;
- physical Mobius/kappa sign preservation: PASS.

Therefore the mathematical core of Route256 has now passed an independent blind hostile duplicate and can be promoted from candidate to **HOSTILE-CERTIFIED STRUCTURAL COMPONENT REDUCTION**, provided the parent retains Route250's repaired fixed-gcd centering wording.

This certification does not automatically certify every additional analytic theorem in G581 RESULT (its later good/bad branch, Mobius Type-I, and current-literature survey sections were not the G586 task). It certifies Route256's all-tau primitive-collapse component and its centering guardrail.

## 10. Remaining theorem wall

At tau=0, g=1,
\[
P_1^{(0)}(M)=\Lambda(M),
\]
so the surviving clean face still contains
\[
\sum_n\mu(n)\Lambda(c-an)
\]
at one fixed adversarial target. The exact collapse does not estimate this correlation.

Thus no whole H4 deletion and no Goldbach proof follows.

**Goldbach remains OPEN.**

No Lean/lake command was run. No push was performed. All G586-created files are under `outputs/G586/`.

## 11. Durable completion receipt

Frozen `RESULT.md` SHA-256:
`ef0ca489b67e89cd057f4a2b559acfae4fe5aae5627fa53bc0c2a42c84df58b6`.

LWS `child-complete goldbach-g586-260831` returned:
- `durable_task_status`: `completed`
- `completion_ref`: `sha256:ef0ca489b67e89cd057f4a2b559acfae4fe5aae5627fa53bc0c2a42c84df58b6`
- generation `0`
- protocol revision `1`
- legacy state `COMPLETED`.

Blind `PROVISIONAL.md` remains read-only at SHA-256
`5cf8a36c53c319a135198ed6569cbe2bd37703cbadd66ef17807d8fa6f61b70a`.

Secret scan: no findings. No Lean/lake command was run. No push was performed.
