# G755 RESULT — hostile audit of G733 H4 short exceptional primitive-g compression

Date: 2026-09-01  
Durable child: `goldbach-g755-260901`  
Local Shell logical session: `s_b4f95152a6b38b06ab788834`

## Verdict

\[
\boxed{
\textbf{G733 CORE PASS, WITH ONE INTERFACE CAVEAT AND A STRICTER EXACT SUPPORT REDUCTION.}
}
\]

The hostile audit did **not** find a counterexample to G733's main algebra. The following G733 claims survive hostile checking on top of hostile-certified Route361 / strict-blind G705:

1. if \(d=(B,C)\) is not squarefree, the primitive coherent short-exceptional component is identically zero;
2. when \(d\) is squarefree, every squarefree-\(g_h\) target-sharing row is uniquely
   \[
   h=e a,\qquad g_h=d e,\qquad t_h=d/a,
   \]
   with \(e\mid P_\perp\), \(a\mid S\);
3. at fixed \((z,e)\), the complete **bare** arithmetic scalar is independent of \(a\), including the exact character product
   \[
   \chi(-B/t_h)\chi(z/h)=\chi(-Bz/(de));
   \]
4. the exact switch \(z=e y\) removes the explicit \(e\)-Liouville/Moebius/exceptional-character phase from the reindexed double sum;
5. G733's logarithmic average state-count bounds are correct deterministic envelopes and do not by themselves imply an arbitrary-log weighted deletion.

However, G733's statement that (9.1) is its "smallest exact" surviving functional is not literally minimal. Its support set \(\mathcal E(z)\) can be factorized **exactly**. All primitive-\(g\) factors of \(e\) which lie on the exceptional conductor are forced by \(z\); the only genuinely optional primitive-\(g\) divisor cube is made of target primes outside \(q_0\) for which the reflected residual has exact valuation one. This produces two additional whole-cell zero gates, an exact formula for \(\#\mathcal E(z)\), and a strictly smaller finite functional.

The one interface caveat is important but repairable: every formula which sums the shared-prime \(a\)-cube into \(\mathcal B_e\) is exact only if the inherited `h in H_coh`, short-\(v\), squarefree split, factor/product/ratio, affine, gcd, frequency and one-count selectors are kept **literally by zero extension** in the row weight. G733 says this in prose; the parent must preserve that interpretation and must not replace \(\mathcal B_e\) by an unlocalized or positive divisor sum.

No arbitrary-log bound for the remaining short exceptional branch is proved. H4 remains OPEN. Goldbach remains OPEN.

---

## 1. Certified starting interface

Route361, hostile-certified after G693 plus strict-blind G705, retains the short exceptional first-residue main in

\[
z=hvn=un,\qquad R(z)=C-Bz,
\]

with the phase-restored coefficient

\[
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
=\lambda(z)\sum_{h\mid z}^{\rm phys}
&\sigma(r_h)\mu(g_h)g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\\
&\times 1_{(R(z)/g_h,g_h)=1}
\mathcal A^{\rm sh}_{h,\lambda,\tau}(z/h),
\end{aligned}
\tag{1.1}
\]

where

\[
g_h=(Bh,C)=h t_h,\qquad t_h=(B,C/h),
\qquad r_h=\frac{q_0}{(q_0,C/g_h)}\in\{1,2\}.
\tag{1.2}
\]

The exact density identity

\[
g_h^{-i\tau}\left(\frac{R(z)}{g_h}\right)^{\beta_0-i\tau-1}
=g_h^{1-\beta_0}R(z)^{\beta_0-i\tau-1}
\tag{1.3}
\]

has already consumed the apparent independent \(g_h^{-i\tau}\) phase.

For hostile bookkeeping, throughout this RESULT the symbol

\[
\widetilde{\mathcal A}^{\rm sh}_{h,\lambda,\tau}(w)
\tag{1.4}
\]

means the inherited G705 physical row coefficient **extended by zero outside every original selector**, including the external coherent-row condition. This is the safe object to aggregate. No positivity is assumed; it may be signed or complex.

The cached primary KMT text was read directly. It states that in the relevant smooth-modulus zero-free alternative there is at most one exceptional zero, and if present it is real and simple and corresponds to a unique real character. The cached KMT main-theorem text retains a most-correlated character direction. Guo's cached source was read only for the inherited organization of one possible global primitive real exceptional conductor. No new external theorem is used in the new G755 arithmetic reductions below.

---

## 2. G733 non-squarefree-\((B,C)\) deletion: hostile-certified

Put

\[
\boxed{d=(B,C).}
\tag{2.1}
\]

Since \(d\mid B\), one has \(d\mid Bh\), and since \(d\mid C\),

\[
d\mid (Bh,C)=g_h.
\tag{2.2}
\]

Every nonzero primitive row has \(g_h\) squarefree. Therefore

\[
\boxed{
\mu^2(d)=0\quad\Longrightarrow\quad
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0\ \text{for every }z.
}
\tag{2.3}
\]

There is no hidden dependence on a localizer in this implication. It is an exact support deletion before norms or averaging.

**G755 verdict:** PASS.

---

## 3. G733 primitive-\(g\) parametrization: hostile-certified

Assume \(d\) squarefree and define

\[
P_\perp=\prod_{\substack{p\mid C\\p\nmid B}}p,
\qquad
S=\prod_{\substack{p\mid d\\v_p(C)=1}}p.
\tag{3.1}
\]

Then for squarefree \(h\mid\operatorname{rad}C\), \(g_h=(Bh,C)\) is squarefree iff uniquely

\[
\boxed{h=e a,\qquad e\mid P_\perp,\quad a\mid S,}
\tag{3.2}
\]

and then

\[
\boxed{g_h=d e,\qquad t_h=d/a.}
\tag{3.3}
\]

The primewise proof in G733 is correct:

- if \(p\mid C\), \(p\nmid B\), then \(p\) enters \(g_h\) exactly when \(p\mid h\); these primes form \(e\);
- if \(p\mid d\), \(v_p(C)=1\), the choice \(p\mid h\) is invisible to \(g_h\); these primes form \(a\);
- if \(p\mid d\), \(v_p(C)\ge2\), squarefreeness of \(d\) forces \(v_p(B)=1\), and putting \(p\) into \(h\) would force \(p^2\mid g_h\), so it is forbidden.

Because the supports of \(d\) and \(e\) are disjoint, \(g_h=de\), and because the supports of \(a\) and \(e\) are disjoint,

\[
t_h=g_h/h=de/(ea)=d/a.
\]

**G755 verdict:** PASS.

---

## 4. Character/sign compression in the shared-prime \(a\)-cube: hostile-certified with a literal-localizer caveat

At fixed \(z\), every physical row has \(h\mid z\). Substituting (3.2)--(3.3),

\[
\begin{aligned}
\chi(-B/t_h)\chi(z/h)
&=\chi(-Ba/d)\chi(z/(ea))\\
&=\boxed{\chi(-Bz/(de))}.
\end{aligned}
\tag{4.1}
\]

This is an equality of integer character arguments and remains exact with the Dirichlet-character zero convention.

For fixed \((z,e)\), the other bare arithmetic factors in (1.1) depend only on \(g_h=de\):

\[
\sigma(r_h),\quad \mu(g_h),\quad g_h^{1-\beta_0},
\quad 1_{(R(z)/g_h,g_h)=1}.
\tag{4.2}
\]

Hence the shared-simple-prime variable \(a\) may be summed without taking a norm. The hostile-safe definition is

\[
\boxed{
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z)
:=
\sum_{\substack{a\mid S\\ea\mid z}}
\widetilde{\mathcal A}^{\rm sh}_{ea,\lambda,\tau}(z/(ea)).}
\tag{4.3}
\]

The tilde is essential: it includes zero extension for every original coherent/physical selector and the one-count coefficient. With this convention G733's compression is exact.

If instead one reads (4.3) as an unrestricted divisor sum of a simplified or positive weight, the identity is no longer certified. In particular, no cancellation or reinforcement across \(a\) may be claimed from the constant bare scalar unless the complete physical localizers are matched, which they generally are not.

**G755 verdict:** PASS, conditional only on the literal zero-extension convention which G733 states in prose.

---

## 5. G733 support set \(\mathcal E(z)\): correct, but not yet fully factorized

G733 defines

\[
\begin{aligned}
\mathcal E(z)=\{e:\;&e\mid\gcd(z,P_\perp),\quad
r_{de}\in\{1,2\},\\
&(R(z)/(de),de)=1,\quad (Bz/(de),q_0)=1\}.
\end{aligned}
\tag{5.1}
\]

This is correct. The last condition is exactly the nonzero-character condition for \(\chi(-Bz/(de))\), and \(de\mid R(z)\) is automatic because \(de\mid C\) and \(de\mid Bz\).

However, (5.1) has more exact structure than G733 records.

### 5.1 Two whole-cell conductor gates

Suppose \(\mathcal E(z)\neq\varnothing\) for even one \(z\). Then necessarily

\[
\boxed{
 r_d:=\frac{q_0}{(q_0,C/d)}\in\{1,2\},
}
\tag{5.2}
\]

because \(C/(de)\mid C/d\), so \((q_0,C/(de))\mid(q_0,C/d)\) and therefore \(r_d\mid r_{de}\).

Also

\[
\boxed{(B/d,q_0)=1.}
\tag{5.3}
\]

Indeed, since \(e\mid z\),

\[
\frac{Bz}{de}=\frac Bd\frac ze,
\tag{5.4}
\]

and a product coprime to \(q_0\) forces \(B/d\) itself to be coprime to \(q_0\).

Thus the entire primitive coherent short exceptional cell is identically zero if any of

\[
\boxed{
\mu^2(d)=0,\qquad r_d\notin\{1,2\},
\qquad (B/d,q_0)>1
}
\tag{5.5}
\]

holds.

The first gate is G733's deletion; the latter two are additional exact cell deletions exposed by the hostile audit.

For odd conductor primes, (5.2) says the full odd part of \(q_0\) must already divide \(C/d\), with full prime-power multiplicity. This is sharper than merely saying that \(C\) contains each odd conductor prime.

### 5.2 The conductor part of \(e\) is forced by \(z\)

Let

\[
Q=\operatorname{rad}(q_0),
\qquad
\boxed{e_q(z):=(z,P_\perp,Q).}
\tag{5.6}
\]

Here the gcd is squarefree because \(P_\perp,Q\) are used only through prime support.

For every \(e\in\mathcal E(z)\),

\[
\boxed{(e,Q)=e_q(z).}
\tag{5.7}
\]

Proof. The inclusion \((e,Q)\mid e_q(z)\) follows from \(e\mid z,P_\perp\). Conversely, let \(p\mid e_q(z)\). Then \(p\mid q_0\), \(p\mid z\), \(p\mid P_\perp\), so \(p\nmid B,d\). If \(p\nmid e\), then \(p\mid Bz/(de)\), contradicting the character-unit condition in (5.1). Hence \(p\mid e\). Moreover, since \(e\) is squarefree and only removes one copy of \(p\), nonvanishing forces

\[
\boxed{p\mid e_q(z)\Longrightarrow v_p(z)=1}
\tag{5.8}
\]

on every populated state.

Thus **there is no free exceptional-conductor divisor choice inside \(e\)**.

---

## 6. Exact factorization of \(\mathcal E(z)\): the true remaining primitive-g cube

Remove conductor primes from \(P_\perp\):

\[
\boxed{
P_{\rm free}:=
\prod_{\substack{p\mid C\\p\nmid Bq_0}}p.
}
\tag{6.1}
\]

For fixed \(z\), define the squarefree reflected-primitive support

\[
\boxed{
K(z):=
\prod_{\substack{p\mid(z,P_{\rm free})\\v_p(R(z))=1}}p.
}
\tag{6.2}
\]

Put

\[
g_*(z):=d e_q(z),
\qquad
r_*(z):=\frac{q_0}{(q_0,C/g_*(z))}.
\tag{6.3}
\]

Call \(z\) **base-admissible** if

\[
\boxed{
 r_*(z)\in\{1,2\},\qquad
 (Bz/g_*(z),q_0)=1,\qquad
 (R(z)/g_*(z),g_*(z))=1.
}
\tag{6.4}
\]

Then:

\[
\boxed{
\mathcal E(z)=
\begin{cases}
\{e_q(z)f:f\mid K(z)\},& z\text{ base-admissible},\\
\varnothing,&\text{otherwise}.
\end{cases}}
\tag{6.5}
\]

### Proof

Let \(e\in\mathcal E(z)\). By (5.7), \(e=e_qf\) with \((f,q_0)=1\), and \(f\mid(z,P_{\rm free})\). Because \(f\) is disjoint from \(q_0\), adding/removing \(f\) does not change \(r_{de}\). It also does not create a conductor zero once the base quotient is a unit. For every \(p\mid f\), the full primitive mask is exactly

\[
p\nmid R(z)/(d e_q f),
\]

which, since \(p\) occurs once in the squarefree gcd state, is equivalent to

\[
v_p(R(z))=1.
\]

Hence \(f\mid K(z)\), and the base state (6.4) is necessary.

Conversely assume (6.4) and let \(f\mid K(z)\). Then \(f\) is coprime to \(q_0\), so \(r_{d e_qf}=r_*\) and the character quotient remains a \(q_0\)-unit. The base primitive mask handles primes of \(g_*\), while the definition of \(K(z)\) gives exact valuation one for every new prime in \(f\). Therefore \(e_qf\in\mathcal E(z)\).

This proves (6.5).

A useful exact state count follows immediately:

\[
\boxed{
\#\mathcal E(z)=
\begin{cases}
\tau(K(z)),&z\text{ base-admissible},\\
0,&\text{otherwise}.
\end{cases}}
\tag{6.6}
\]

Before physical localizers, restoring the shared-prime \(a\)-cube gives the sharper arithmetic row envelope

\[
\boxed{
\#\{h\text{ surviving the exact arithmetic support at }z\}
=\tau(K(z))\,\tau((z,S))
}
\tag{6.7}
\]

on a base-admissible \(z\), and zero otherwise. Physical selectors may only reduce it.

This strictly refines G733's broader \(\tau((z,P_\perp S))\) envelope.

---

## 7. Strictly smaller exact fixed-z functional

Because the inherited exceptional character \(\chi\) is real, every \(f\mid K(z)\) is a \(q_0\)-unit and

\[
\chi(f)^2=1.
\tag{7.1}
\]

For base-admissible \(z\), write \(e=e_qf\). Since \(f\mid z\),

\[
-\frac{Bz}{d e_q} = f\left(-\frac{Bz}{d e_q f}\right),
\]

so

\[
\boxed{
\chi\!\left(-\frac{Bz}{d e_q f}\right)
=\chi\!\left(-\frac{Bz}{d e_q}\right)\chi(f).
}
\tag{7.2}
\]

Also

\[
\mu(d e_q f)=\mu(d e_q)\mu(f),
\qquad
(d e_q f)^{1-\beta_0}
=(d e_q)^{1-\beta_0}f^{1-\beta_0},
\tag{7.3}
\]

and \(\sigma(r_{d e_q f})=\sigma(r_*)\).

Define the exact remaining nonconductor primitive-g coefficient

\[
\boxed{
\mathcal F^{\rm sh}_{\lambda,\tau}(z)
:=
\sum_{f\mid K(z)}
\mu(f)\chi(f)f^{1-\beta_0}
\mathcal B^{\rm sh}_{e_q(z)f,\lambda,\tau}(z).
}
\tag{7.4}
\]

Then G733's coefficient (4.4)/(9.1) reduces exactly to

\[
\boxed{
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
={}&1_{\rm base}(z)\,\lambda(z)
\sigma(r_*(z))\mu(g_*(z))g_*(z)^{1-\beta_0}\\
&\times
\chi\!\left(-\frac{Bz}{g_*(z)}\right)
\mathcal F^{\rm sh}_{\lambda,\tau}(z).
\end{aligned}}
\tag{7.5}
\]

No conductor-state sum remains. All shared-prime \(a\)-states are already inside \(\mathcal B_e\), and every remaining optional primitive-g state is a divisor \(f\mid K(z)\) supported away from \(q_0\).

Therefore the exact first-residue short exceptional main can be written as

\[
\boxed{
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,\rm sh}
=\frac{q_0}{\varphi(q_0)}
\int_{\mathbb R}\rho_{\rm proj}(\tau)
\sum_{\substack{R(z)>0\\z\ {\rm base\text{-}admissible}}}
&R(z)^{\beta_0-i\tau-1}\lambda(z)
\sigma(r_*(z))\mu(g_*(z))g_*(z)^{1-\beta_0}\\
&\times\chi\!\left(-\frac{Bz}{g_*(z)}\right)
\mathcal F^{\rm sh}_{\lambda,\tau}(z)
\frac{d\tau}{2\pi}.
\end{aligned}}
\tag{7.6}
\]

Equation (7.6) is the smallest exact finite functional obtained by G755 without merely renaming the entire physical coefficient as one opaque symbol. Its only unresolved internal divisor cube is the nonconductor set \(f\mid K(z)\), where the physical localizer \(\mathcal B_{e_qf}\) genuinely changes with \(f\).

No current theorem gives arbitrary-log cancellation for (7.4).

---

## 8. Audit of G733's \(z=e y\) switch

G733 proves

\[
\lambda(ey)\mu(de)\chi(-Bey/(de))
=\mu(d)\lambda(y)\chi(-By/d).
\tag{8.1}
\]

This is correct. It uses complete multiplicativity of Liouville, squarefree/coprime \(d,e\), and complete multiplicativity of the Dirichlet character including the zero convention.

The hostile caveat is about **scope**, not validity:

- (8.1) is a reindexing of the global pair \((z,e)\mapsto(y,e)\);
- at fixed \(z\), the optional nonconductor cube in (7.4) visibly carries \(\mu(f)\chi(f)\);
- there is no contradiction because after setting \(z=ey\), the quotient variable \(y\), reflected geometry \(R(ey)\), support masks and the exact localizer all change with \(e\).

Thus G733 is correct to say there is no **free** target-factor Moebius/exceptional-character oscillation after the exact switch. The switch does **not** prove that every fixed-\(z\) divisor sum is unsigned, nor does it authorize replacing the localizer by a constant.

**G755 verdict:** PASS with this explicit scope guardrail.

---

## 9. Fourier/Mellin and localizer claims

G733's no-go statements are safe when read narrowly:

1. on the shared-prime \(a\)-cube, the bare arithmetic scalar is constant, so an arithmetic Walsh transform has only a zero mode; nonzero modes can only come from differences of the physical localizers;
2. after (1.3), there is no independent \(g^{-i\tau}\) material phase to diagonalize by a Mellin transform in \(g\);
3. neither observation forbids a future theorem exploiting the full signed/complex physical coefficient.

G755 does **not** certify the stronger statement that "no Fourier/Mellin method can ever help." Only the advertised free-phase mechanisms are ruled out.

---

## 10. G733 deterministic sparsity: hostile-certified and sharpened locally

G733's exact arithmetic identity

\[
\#\{h\mid z:g_h\text{ squarefree}\}
=\tau((z,P_\perp S))
\tag{10.1}
\]

is correct. Therefore

\[
\sum_{z\le Z}\#h(z)\le ZH_Z\le Z(1+\log Z)
\tag{10.2}
\]

is correct, and after restoring raw \(v/n\) factorization multiplicity,

\[
\sum_{z\le Z}D(z)\le ZH_Z^2\le Z(1+\log Z)^2
\tag{10.3}
\]

is also correct.

The G755 factorization (6.5) gives a stronger **pointwise** primitive-g count \(\tau(K(z))\), and (6.7) gives a sharper arithmetic h-state count on populated base states. This does not automatically improve the global arbitrary-log estimate because the surviving weights can concentrate on the remaining support.

**G755 verdict:** PASS; local structural sharpening only, no weighted deletion.

---

## 11. Hostile claim table

| G733 claim | G755 hostile verdict |
|---|---|
| non-squarefree \((B,C)\) gives exact zero primitive short component | **PASS** |
| \(h=ea,\ g=de,\ t=d/a\) parametrization | **PASS** |
| shared-prime \(a\) changes the bare arithmetic scalar | **FALSE; G733 PASS** |
| \(\chi(-B/t_h)\chi(z/h)=\chi(-Bz/(de))\) including zero convention | **PASS** |
| \(a\)-cube may be summed into \(\mathcal B_e\) | **PASS only with literal zero extension of all physical/coherent/one-count selectors** |
| G733 \(\mathcal E(z)\) is an exact support set | **PASS** |
| conductor part of \(e\) is a free state | **FALSE; it is forced by \(z\)** |
| only global zero gate beyond non-squarefree \(d\) is "missing conductor prime from C" | **TOO WEAK; exact gates (5.2)--(5.5) are stronger** |
| after \(z=ey\), explicit \(e\)-Moebius/character phase survives | **FALSE; G733 switch PASS** |
| fixed-\(z\) optional divisor cube is literally unsigned | **FALSE; it carries \(\mu(f)\chi(f)\), with localizers depending on \(f\)** |
| free Walsh cancellation in \(a\) | **NO-GO, PASS** |
| free \(g^{-i\tau}\) Mellin orthogonality | **NO-GO, PASS** |
| logarithmic average state bounds | **PASS** |
| G733 (9.1) is literally the smallest exact functional | **REVISE; (7.6) is strictly smaller** |
| arbitrary-log whole short exceptional deletion | **NOT PROVED** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Exact diagnostics

`outputs/G755/check_g755.py` performs stronger hostile finite diagnostics than G733's checker. It tests:

1. the G733 parametrization on populated squarefree-g rows;
2. exact emptiness when \(d\) is not squarefree;
3. equality of G733's \(\mathcal E(z)\) with the factorized set (6.5);
4. forced conductor-state identity \((e,\operatorname{rad}q_0)=e_q(z)\) and the resulting \(v_p(z)=1\) requirement;
5. the global conductor gates (5.2)--(5.3) on every populated sample;
6. exact equality of the original G705 fixed-\(z\) coefficient, G733's \(e/a\) compression, and G755's refined formula, using arbitrary signed stand-in localizer values rather than positive weights.

Final diagnostic output:

```text
G755 parametrization cases: 7506
G755 non-squarefree-d empty cells: 159
G755 exact E(z) factorization cases: 51426
G755 forced conductor-state rows: 8582
G755 nonempty states satisfying global conductor gates: 7662
G755 arbitrary-localizer coefficient identities: 51426
G755 HOSTILE CHECK PASS
```

These computations are diagnostics only; Sections 2--10 contain the proofs.

---

## 13. Primary/source ledger

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
9198fbaccca0c3f602a8db36c06b14c9821fdb835f7e987145f551f82bbb6377  tasks/G755.md
02823e67671d32f3160218dad81857a538b43183f6cad089c8f885c7548c7136  tasks/G755_PROMPT.txt
2a576586a90f3da456ba15963d7c71d412d96a017f1e97bf2872d45fe1dfa06a  tasks/BATCH_24_G746_G793_MANIFEST.md
a213eebb51c3f8f21ab97b31351d894ab70f2dda245b73b07402d3908334b4b9  Route361
67005348cdbfec684419e2852448a1071288b439deafac23eb6d52d1c80ba1a6  outputs/G733/RESULT.md
336de54b4d7e5fa60b36a7977096a34e2740c675100290698f8e9fbd1a1149a0  outputs/G705/RESULT.md
a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871  outputs/G677/RESULT.md
39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a  KMT linnik primary text
48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6  KMT main-theorems primary text
698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2  Guo exceptional-modulus source
```

The G733 `RESULT.md` hash was independently recomputed and matches its frozen `RESULT.sha256`; the file is read-only.

No new external literature theorem is invoked for (5.2)--(7.6); these are exact arithmetic consequences of the certified Route361/G705 coordinate.

---

## Parent-facing promotion statement

> **G755 hostile certification/refinement of G733.** G733's non-squarefree-\((B,C)\) deletion, \(h=ea,\ g=de,\ t=d/a\) parametrization, exact character compression, shared-prime \(a\)-aggregation, \(z=ey\) phase switch and logarithmic state-count bounds survive hostile audit, provided every original coherent/physical/one-count selector is retained by literal zero extension inside the aggregated localizer. The support can be sharpened further. Let \(d=(B,C)\), \(P_\perp=\prod_{p\mid C,p\nmid B}p\), \(e_q(z)=(z,P_\perp,\operatorname{rad}q_0)\), \(P_{\rm free}=\prod_{p\mid C,p\nmid Bq_0}p\), and \(K(z)=\prod_{p\mid(z,P_{\rm free}),\,v_p(C-Bz)=1}p\). If the base state \(g_*=d e_q(z)\) fails coherence, character-unit or primitive-gcd support, then the coefficient is zero; otherwise \(\mathcal E(z)=\{e_q(z)f:f\mid K(z)\}\) exactly. In particular the conductor part of \(e\) is forced by \(z\), \(\#\mathcal E(z)=\tau(K(z))\), and any populated cell must satisfy \(q_0/(q_0,C/d)\in\{1,2\}\) and \((B/d,q_0)=1\). The short first-residue main can therefore be reduced to (7.6), whose only unresolved primitive-g divisor cube is the nonconductor \(f\mid K(z)\) sum coupled to the exact physical localizers. No arbitrary-log bound for that coefficient is currently proved.

\[
\boxed{\text{H4 OPEN; Goldbach OPEN.}}
\]
