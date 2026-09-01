# G740 RESULT — corrected cross-Omega / cross-factor-scale Möbius interference in M2

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g740-260831`  
Logical session: `s_241a88cece03f8d899d799bf`

## Verdict

\[
\boxed{\textbf{NEW EXACT SIGN-COLLAPSE / PRINCIPAL-BASELINE ONE-LOG COMPONENT; NO UNRESTRICTED }L^{-\delta}\textbf{ THEOREM}}
\]

G740 attacks the M2 near-primitive squarefree-composite conductor family while retaining different `Omega(r)` sectors and conductor-factor scales jointly, before any positive Hilbert/direct-sum norm can erase the physical signs.

The task was dispatched after Wave31 Route365, but frozen strict-blind G718 has since **refuted Route365's central unmasked composite-state collapse**. G740 therefore does not use the obsolete state space. It starts from G718's corrected lift-mask-aware variables and obtains the following exact conclusions.

1. **Cross-`Omega` primitive-conductor states collapse explicitly, but do not vanish.** At fixed physical `(q,j)`, put
   \[
   G=(q,j),\qquad R_0=q/G.
   \]
   G718's corrected states are
   \[
   v\mid G,\qquad w\mid R_0,\qquad d=R_0/w,
   \]
   with primitive conductor `r=vd`. Summing all states with composite `r=vd` gives the exact coefficient
   \[
   S_G(d)=
   \begin{cases}
   \mu(G)/\phi(G),&d\text{ composite},\\
   \mu(G)/\phi(G)-1,&d\text{ prime},
   \end{cases}
   \]
   while `d=1` is killed by the centered projector. Thus cross-`Omega` alternation becomes an **all-`d` signed shell plus one prime boundary correction**, not an additional small factor.

2. **There is no independent fixed-`q` factor-scale Möbius sign.** G718's exact state weight is
   \[
   \omega_{v,w}=\frac{\mu(R_0)}G\frac{\mu(v)v}{w\phi(v)\phi(w)}.
   \]
   Since `R_0=wd` is fixed at fixed `(q,j)`, the apparent `mu(w)` and `mu(d)` factors have already recombined to the single constant `mu(R_0)`. Therefore one may not advertise cancellation in `w` after fixing `q`; that would reuse a sign already consumed by the exact Ramanujan/lift reassembly.

3. **Across distinct conductors, the small complementary-factor signed operator has a nonzero constant mode.** If instead `d` is fixed and `w` varies across distinct physical conductors, the relevant multiplicative factor is
   \[
   \sum_{w\mid R}\frac{\mu(w)}{w\phi(w)}
   =\prod_{p\mid R}\left(1-\frac1{p(p-1)}\right).
   \]
   The infinite product over all primes converges to a strictly positive constant because `sum_p 1/(p(p-1))<infinity`. Hence this cross-factor-scale direction does not even have an automatic `o(1)` constant-mode cancellation, let alone a free `L^{-delta}`.

4. **The corrected hard divisor zero mode is explicitly nonzero.** Let `M` have `k` eligible distinct prime divisors after the inherited unit masks. For fixed squarefree `G`, define `F(G)=mu(G)/phi(G)`. Then the unlocalized corrected composite-primitive-conductor hard functional satisfies
   \[
   \boxed{
   \sum_{\substack{d\mid M\\d>1}}\mu(d)S_G(d)
   =k-F(G).
   }
   \]
   Thus even after all `Omega(vd)` sectors, the prime reduced-modulus boundary, and the composite core are recombined with their exact signs, the constant divisor mode is not zero. This is a sharper corrected analogue of G711's older `k-1` composite-only identity.

5. **Ramaré identities re-partition the same obstruction.** For squarefree `d`,
   \[
   \mu(d)=-\frac1{\omega(d)}\sum_{p\mid d}\mu(d/p),
   \]
   and equivalently
   \[
   \mu(d)\log d=-\sum_{p\mid d}\mu(d/p)\log p.
   \]
   These are exact one-count partitions, but summing them back over the complete divisor family reproduces the preceding nonzero zero mode. No logarithm appears from the identity alone.

6. **There is one real positive component on the smooth principal baseline.** For every fixed smooth compactly supported `W` and every fixed `A>0`,
   \[
   \boxed{
   \sum_{n\ge1}\frac{\mu(n)}{\phi(n)}W(n/X)
   \ll_{A,W}(\log X)^{-A}.
   }
   \]
   This follows from Lee--Leong's primary-source quantitative Mertens theorem plus an exact absolutely summable convolution. Consequently
   \[
   \boxed{
   \sum_{\omega(n)\ge2}\frac{\mu(n)}{\phi(n)}W(n/X)
   =\sum_p\frac{W(p/X)}{p-1}+O_{A,W}(\log X)^{-A}
   \ll_W\frac1{\log X}.
   }
   \]
   Hence retaining all `Omega` sectors can delete the **all-squarefree smooth principal mode**, and the composite restriction leaves exactly a prime-boundary-sized `1/log` remainder. This is a genuine one-log component theorem, but it is not a theorem for the hard incidence.

7. **The hard incidence remains the wall.** In the corrected packet the large conductor variable is restricted by
   \[
   d\mid N-jp_1p_2.
   \]
   Ordinary Mertens cancellation does not apply to this discontinuous target-dependent divisor selector. The exact hard zero-mode identity above shows why no purely algebraic cross-`Omega`, root-number, CRT, or Ramaré rearrangement produces the missing logarithm. A new fixed-target centered Möbius-divisor covariance theorem is still required.

Root-number/CRT phases also do not provide a second independent sign: frozen G476/Route204 prove that primitive Gauss/root-number summation exactly reassembles the original reciprocal/divisor-projector kernel. Once a positive norm is taken, those unit phases are spent; before positivity they are simply another coordinate for the same signed kernel.

Therefore G740 finds a useful principal-baseline simplification and a sharper exact no-free-lunch description, but **does not obtain the requested `L^{-delta}` gain for the unrestricted near-primitive composite family**.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Correct maintained M2 starting point

Use
\[
Q=N^{1/2},\qquad \frac47<\beta<\frac7{12},\qquad
H=Q^{2\beta-1},\qquad P=Q^\beta,
\]
so
\[
P^2=QH,\qquad J=Q/H,\qquad JP^2=Q^2=N.
\]
Route194 hostile-certifies that every fixed polynomial primitive-conductor drop is power-small, leaving only near-primitive conductors. Route206 compresses the inducing lift to
\[
s\le (\log N)^B
\]
for any requested fixed logarithmic accuracy, but the exact lift mask `(h,s)=1` remains essential.

The older Route365 state collapse cannot be used: frozen G718 proves that Poisson with `(h,s)=1` produces a Ramanujan factor and changes the state geometry. All G740 claims below use the corrected G718 packet.

All estimates are pointwise in a fixed adversarial even `N`. No target average is used. The inherited physical `kappa`/tensor/localizer coefficients and descendant signs are carried as part of the legal coefficient class; G740's exact reductions act only on the displayed conductor/Ramanujan factors. No inherited `kappa` or root-number sign is silently absolutized and then reused.

**Classification:** hostile-certified / frozen project input.

---

## 2. Corrected G718 state packet

On the clean corrected common-frequency layer write
\[
G=(q,j),\qquad R_0=q/G.
\]
G718 proves that exact states are indexed by
\[
 v\mid G,\qquad w\mid R_0,
\]
with
\[
s=(G/v)w,\qquad d=R_0/w,\qquad r=vd,\qquad k=j/v.
\]
Here `r` is the true primitive conductor, `s` the inducing lift, and `d` the true incidence modulus. The physical reduced modulus is `wd`, not `d`.

After the exact Ramanujan collapse of the lift mask, the state coefficient is
\[
\boxed{
\omega_{v,w}
=\frac{\mu(R_0)}G
\frac{\mu(v)v}{w\phi(v)\phi(w)}.
}
\tag{2.1}
\]
The centered projector is
\[
\boxed{
\Pi_d^\circ(M)=1_{d\mid M}-\frac1{\phi(d)},
\qquad M=N-jp_1p_2.
}
\tag{2.2}
\]
For `d=1`, `Pi_1^circ=0`.

The G740 family keeps only **composite primitive conductors**
\[
\omega(vd)\ge2.
\]
Therefore the exact fixed-`(q,j)` composite state is
\[
\mathcal C_{\rm comp}(q,j;M)
=\frac{\mu(R_0)}G
\sum_{w\mid R_0}\frac1{w\phi(w)}
\sum_{\substack{v\mid G\\\omega(vd)\ge2}}
\frac{\mu(v)v}{\phi(v)}\Pi_d^\circ(M),
\quad d=R_0/w.
\tag{2.3}
\]
Exact descendant variables from Route249/G571 must be restored in a whole-family theorem; G740 does not silently delete them.

**Classification:** frozen G718 exact input.

---

## 3. Cross-`Omega` collapse: exact formula

Define
\[
F(G):=\sum_{v\mid G}\frac{\mu(v)v}{\phi(v)}.
\]
Multiplicativity gives
\[
\boxed{
F(G)=\prod_{p\mid G}\left(1-\frac p{p-1}\right)
=\frac{\mu(G)}{\phi(G)}.
}
\tag{3.1}
\]
Now define
\[
S_G(d):=
\sum_{\substack{v\mid G\\\omega(vd)\ge2}}
\frac{\mu(v)v}{\phi(v)}.
\]
If `d` is composite, every `vd` is composite, hence
\[
\boxed{S_G(d)=F(G).}
\tag{3.2}
\]
If `d` is prime, only `v=1` produces a prime primitive conductor, so
\[
\boxed{S_G(d)=F(G)-1.}
\tag{3.3}
\]
For `d=1` there is a different elementary formula, but `Pi_1^circ=0`, so it contributes nothing to (2.3).

Thus (2.3) becomes
\[
\boxed{
\mathcal C_{\rm comp}(q,j;M)
=\frac{\mu(R_0)}G
\sum_{\substack{w\mid R_0\\d>1}}
\frac{S_G(d)}{w\phi(w)}\Pi_d^\circ(M),
\qquad d=R_0/w.
}
\tag{3.4}
\]
Equivalently, the composite-primitive-conductor family is

- `F(G)` times the complete `d>1` centered divisor shell;
- minus one explicit correction supported on **prime `d`**.

This is the exact cross-`Omega` recombination sought by the task. It is a structural simplification, not a smallness theorem.

**Classification:** `proved_lemma` from exact finite divisor algebra.

---

## 4. Sign ledger: why fixed-`q` factor-scale interference is not available

A tempting rewrite of the composite-`d` coefficient is
\[
\frac{\mu(G)\mu(w)\mu(d)}{G\phi(G)w\phi(w)}.
\]
But at fixed `(q,j)` one has `R_0=wd` fixed and therefore
\[
\mu(w)\mu(d)=\mu(R_0)
\]
is a **constant**.

This matters conceptually. The exact lift-coprimality Fourier transform has already contributed the Ramanujan sign `mu(w)`; combined with the physical primitive-conductor factor `mu(d)`, it becomes the constant physical reduced-modulus sign `mu(R_0)`. G740 may not subsequently claim an additional random `w`-sign at fixed `q`.

Thus the legal choices are:

1. fix `(q,j)` and sum states: the `w` direction has positive weight `1/[w phi(w)]` up to the fixed global sign;
2. vary physical conductors `q` before positivity: then `R_0`, hence `d` or `w`, genuinely varies and Möbius cancellation may be sought across **different conductors**.

This distinction is exactly the one-count/sign-preservation condition in the task.

**Classification:** `proved sign guardrail`.

---

## 5. Cross-factor-scale constant mode is nonzero

To test the second possibility, fix the other complementary factor and vary a squarefree factor `a` across distinct conductors. The elementary signed multiplier is
\[
T(R):=\sum_{a\mid R}\frac{\mu(a)}{a\phi(a)}.
\]
Multiplicativity gives
\[
\boxed{
T(R)=\prod_{p\mid R}\left(1-\frac1{p(p-1)}\right).
}
\tag{5.1}
\]
All factors lie in `(0,1)`, and
\[
\sum_p\frac1{p(p-1)}<\infty.
\]
Hence
\[
\boxed{
\inf_{R\ {
m squarefree}}T(R)
\ge
\prod_p\left(1-\frac1{p(p-1)}\right)>0.
}
\tag{5.2}
\]
The product is the familiar Artin-type Euler product, but no external theorem is required for its positivity.

Therefore the constant Mellin/factor-scale mode of the natural signed complementary-factor operator is uniformly nonzero. A successful cross-scale theorem must use a genuinely oscillatory/nonconstant dependence jointly with `j,p_1,p_2`; the Möbius coefficient alone gives no automatic `o(1)`.

This is not a lower bound for the full physical packet. It is an exact no-free-lunch statement for the constant factor-scale mode.

**Classification:** `proved_lemma`.

---

## 6. Corrected hard zero-mode after full cross-`Omega` recombination

Let the eligible squarefree divisor support of `M` have `k` distinct primes. Ignore the dyadic conductor localizer temporarily to inspect the exact zero factor-scale functional. Since
\[
\sum_{d\mid M}\mu(d)=0,
\]
one has
\[
\sum_{\substack{d\mid M\\d>1}}\mu(d)=-1,
\qquad
\sum_{p\mid M}\mu(p)=-k.
\]
Using (3.2)--(3.3),
\[
\begin{aligned}
Z_G(M)
&:=\sum_{\substack{d\mid M\\d>1}}\mu(d)S_G(d)\\
&=F(G)\sum_{d\mid M,d>1}\mu(d)
-\sum_{p\mid M}\mu(p)\\
&=\boxed{k-F(G)}.
\end{aligned}
\tag{6.1}
\]
Because `|F(G)|<=1`, this is generically of prime-divisor-count size, not zero.

This is the corrected G718-state analogue of G711's older identity that the composite-only divisor zero mode equals `k-1`. The new formula includes the prime-`d` boundary created by requiring the **primitive conductor** `vd` to be composite rather than merely requiring `d` itself to be composite.

The actual M2 packet is dyadically/localizer restricted, so (6.1) is not a lower bound for it. Rather it proves that restoring all `Omega` sectors and the prime boundary does **not** create an algebraic zero mode; any gain from localization/nonzero Mellin frequency would be new analytic cancellation.

**Classification:** `proved exact functional no-free-lunch lemma`.

---

## 7. Ramaré identities: exact repartition, no gain by themselves

For squarefree `d>1`,
\[
\boxed{
\mu(d)=-\frac1{\omega(d)}\sum_{p\mid d}\mu(d/p).
}
\tag{7.1}
\]
The log-weighted form is
\[
\boxed{
\mu(d)\log d=-\sum_{p\mid d}\mu(d/p)\log p.
}
\tag{7.2}
\]
Equation (7.2) gives a canonical positive partition `log p/log d` over designated prime factors without duplicating the physical conductor.

However, inserting either identity into the complete divisor family and summing back recovers exactly the same `mu(d)` functional. In particular the unlocalized composite-only zero mode remains `k-1`, and the corrected v-summed zero mode remains `k-F(G)`.

Thus Ramaré decomposition may be useful as an interface to a genuinely new bilinear theorem, but the identity itself does not supply the missing logarithm. Taking a positive norm after (7.1) or (7.2) again erases the remaining sign.

**Classification:** exact algebra / no-free-lunch.

---

## 8. Positive component: smooth `mu/phi` Mertens lemma

G740 directly inspected the primary source

Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4 (26 Jul 2024).

Primary PDF SHA-256:

`5C4A5E5286EE01333824808C9829C535042C0EE3E01EB8EA663027AD3285C4E6`.

Their Theorem 1.1 gives, for sufficiently large `x`, an explicit bound of classical zero-free-region shape
\[
M(x):=\sum_{n\le x}\mu(n)
\ll x\exp(-c\sqrt{\log x})
\tag{8.1}
\]
with computable positive constants. G740 needs only this qualitative consequence.

### 8.1 Exact convolution

Put
\[
f(n)=\frac{\mu(n)}{\phi(n)},\qquad h(n)=\frac{\mu(n)}n.
\]
Then
\[
\boxed{f=h*g}
\tag{8.2}
\]
where `g` is multiplicative and
\[
\boxed{
g(p^k)=-\frac1{p^k(p-1)}\qquad(k\ge1).
}
\tag{8.3}
\]
Indeed the local generating functions multiply exactly. Moreover for every fixed `0<theta<1`,
\[
\sum_{n\ge1}|g(n)|n^\theta<\infty,
\tag{8.4}
\]
because the prime-local excess is `O(p^{-2+theta})`.

### 8.2 Smooth dyadic cancellation

Let `W` be fixed smooth compactly supported in `(0,infinity)`. By (8.2),
\[
\sum_n f(n)W(n/X)
=
\sum_dg(d)\sum_m\frac{\mu(m)}mW(dm/X).
\tag{8.5}
\]
Split at `d=X^{1/2}`.

For `d<=X^{1/2}`, the inner scale is at least `X^{1/2}`. Partial summation of (8.1) gives, for every fixed `A`, uniformly in this range,
\[
\sum_m\frac{\mu(m)}mW(dm/X)
\ll_{A,W}(\log X)^{-A}.
\]
Equation (8.4) sums this uniformly over `d`.

For `d>X^{1/2}`, (8.4) gives a fixed-power tail. Therefore
\[
\boxed{
\sum_n\frac{\mu(n)}{\phi(n)}W(n/X)
\ll_{A,W}(\log X)^{-A}.
}
\tag{8.6}
\]

### 8.3 Composite restriction leaves the prime boundary

For large `X`, the support contains no `n=1`. Hence
\[
\sum_{\omega(n)\ge2}\frac{\mu(n)}{\phi(n)}W(n/X)
=
\sum_n\frac{\mu(n)}{\phi(n)}W(n/X)
+
\sum_p\frac{W(p/X)}{p-1}.
\tag{8.7}
\]
Elementary Chebyshev prime counting gives
\[
\sum_{p\asymp X}\frac1{p-1}\ll\frac1{\log X}.
\]
Combining with (8.6),
\[
\boxed{
\sum_{\omega(n)\ge2}\frac{\mu(n)}{\phi(n)}W(n/X)
\ll_W\frac1{\log X}.
}
\tag{8.8}
\]

This is a genuine source-legal logarithmic component theorem.

**Classification:** `literature-dependent proved lemma`; Lee--Leong is the only new positive external theorem used by G740.

---

## 9. Exact scope of the positive Mertens component

The Mertens lemma applies when the large varying conductor coordinate enters through a **smooth conductor-only weight**. This matches the clean principal-baseline part after fixing the remaining state coordinates: the projector contributes `-1/phi(d)` and the large `d` sum has the `mu(d)/phi(d)` structure after varying distinct conductors.

It does **not** automatically attach to
\[
\mu(d)1_{d\mid N-jp_1p_2}W(d/X),
\tag{9.1}
\]
because the divisor selector is discontinuous and depends on the fixed target and both physical prime variables. Ordinary Abel/Mertens summation has no bounded-variation real-variable description of (9.1).

Likewise, G740 does not claim (8.6) uniformly through every Route249/G571 target/numerator/coprimality descendant. Such a restoration would require an explicit uniform proof for every inherited `d`-dependent mask. The clean baseline theorem is retained as a component result, not promoted to a whole-packet deletion.

The key strategic consequence is still useful: after exact `Omega` recombination, the smooth principal mode can be made negligible up to a **prime-boundary `1/log` remainder**. Therefore the true wall is the centered/hard incidence, not a conductor-only principal term.

**Classification:** proved scope guardrail.

---

## 10. Root-number / CRT phase audit

Frozen G476 and certified Route204 prove the exact primitive root-number projector identity. Summing primitive root-number phases linearly reconstructs the original reciprocal/divisor-projector kernel with coefficient one; the full-conductor face is literally the original critical M2 reciprocal phase.

Therefore root-number/CRT phases have only two legal roles:

1. keep them linearly, in which case they are a coordinate representation of the same signed hard divisor/reciprocal problem;
2. pass to a positive character/Hilbert norm, in which case their unit phases and the exterior `mu(r)` are erased and cannot be reused.

Cross-conductor CRT factorization can still be an interface to a new genuinely non-positive theorem, but no independent root-number randomness is available from existing algebra.

**Classification:** frozen/certified project no-free-lunch input.

---

## 11. Weakest successor theorem after G740

The corrected theorem target should be stated after G718's mask-aware state repair, not in Route365's obsolete gcd-one-only state space.

A sufficient theorem is: for some fixed `delta>0`, uniformly on compact M2 strips, fixed adversarial even `N`, legal near-top `j`, physical primes `p_1,p_2`, the full Route249/G571 descendant masks and the compressed lift family, prove an extra fixed logarithmic saving for the exact centered composite state
\[
\boxed{
\sum
\frac{\mu(R_0)}G
\frac{S_G(R_0/w)}{w\phi(w)}
\left(
1_{R_0/w\mid N-jp_1p_2}
-\frac1{\phi(R_0/w)}
\right),
}
\tag{11.1}
\]
with the actual smooth/tensor coefficients and one-count selectors, **before** any positive norm discards the remaining cross-conductor sign.

After the clean principal-baseline deletion of Section 8, an even sharper successor is a theorem directly for the hard part
\[
\boxed{
\sum
\frac{\mu(R_0)}G
\frac{S_G(R_0/w)}{w\phi(w)}
1_{R_0/w\mid N-jp_1p_2}
}
\tag{11.2}
\]
minus its exact prime-boundary/principal contribution, with `L^{-delta}` beyond the two physical prime densities.

Equivalent strategic formulations are:

- a localized Möbius divisor covariance on `N-jp_1p_2` across distinct near-primitive conductors;
- a non-positive cross-conductor operator coupling the `d` shell before direct-sum vectorization;
- a direct signed Gauss/root-number cubic theorem as requested separately by G742;
- a prime-boundary plus composite-core cancellation theorem, but using the **corrected G718 state weights**, not the refuted Route365 weights.

No current audited theorem proves (11.1) or (11.2).

---

## 12. Exact diagnostics and hostile self-audit

`outputs/G740/checker.py` verifies finite exact algebra only. Its final output is

```text
PASS cross-Omega v-state compression
PASS corrected composite-state collapse formula
PASS Artin-type nonvanishing complementary-factor mode
PASS composite zero mode = omega(M)-1 and Ramare repartition
PASS corrected v-summed hard zero mode = omega(M)-mu(G)/phi(G)
PASS exact f=(mu/n)*g convolution through n<300
ALL G740 EXACT DIAGNOSTICS PASS
```

An additional seeded hostile audit checked 320 random squarefree corrected `(q,j,M)` state systems and found exact agreement between the direct `(v,w)` state sum and the collapsed `S_G(d)` formula.

The self-audit also caught and repaired a conceptual overstatement made during exploration: writing `mu(R_0)=mu(w)mu(d)` does **not** mean there is a usable `w` sign at fixed `q`; `R_0` is fixed there. The final RESULT distinguishes fixed-`q` state summation from cross-conductor variation explicitly.

Finite checks are diagnostic only. Equations (3.1)--(3.4), (5.1), (6.1), (7.1)--(7.2), and (8.2)--(8.8) are proved algebraically/analytically in the text.

---

## 13. Claim ledger

| Claim | G740 status |
|---|---|
| Route365 old composite-state collapse remains valid | **NO; frozen G718 refutes it** |
| corrected mask-aware G718 `(v,w,d)` state space used | **PASS** |
| exact cross-`Omega` sum `F(G)=mu(G)/phi(G)` | **PROVED** |
| composite primitive-conductor coefficient `S_G(d)` | **PROVED** |
| cross-`Omega` sum vanishes on composite `d` | **NO** |
| fixed-`q` `w` direction retains an independent Möbius sign | **NO; sign already reassembled into `mu(R0)`** |
| complementary-factor constant signed mode is automatically small | **NO; uniformly positive Euler product** |
| corrected hard zero mode after prime/composite recombination | **`k-mu(G)/phi(G)`, PROVED** |
| Ramaré identity alone yields a logarithm | **NO** |
| root-number/CRT phase is an independent random sign | **NO / exact reassembly guardrail** |
| smooth all-squarefree `mu/phi` conductor mode | **arbitrary-log small, PRIMARY-SOURCE DEPENDENT PASS** |
| smooth composite-only `mu/phi` mode | **`O(1/log X)` prime-boundary remainder, PROVED** |
| this smooth Mertens theorem controls `d|N-jp1p2` | **NO** |
| unrestricted corrected composite hard covariance gains `L^-delta` | **OPEN** |
| whole M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Provenance

All sibling RESULT files used as certified evidence were independently checked during G740 to be read-only with matching `RESULT.sha256`.

Project/task inputs:

```text
E916E0BD78BC9A1264381EB45A2B98B206E40BBE82C36D4A78E4D60159761116  tasks/G740.md
71EBCFEBED4A2437010CFA94F821495FE9D895D76F27E4F35839EB8F674F7379  tasks/BATCH_23_G714_G745_MANIFEST.md
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58  Route194
D7FF913E9E1E32B2463BE5E775F2EACF7EF09C2A0FD093892D054579A579F404  Route201
72F6814C81327637C814EF99CD08C1E275A396E436037A1259D184A896F31F0F  Route204
3C015CC956E009B8CB7852CC600FF182B1CF0B99812C08384E75121709F40FC1  Route206
11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099  Route249
8E45694C560D88FC25146E122F0E2A5596952E086F192416886DC2F466BEBB07  Route338
DED5A2432AA30584497FCE2BDA46A3D9CAA804D605146FE35A100B100A1FA75B  Route358
```

Frozen/hash-validated sibling evidence:

```text
0AEEBF8E1EE2B0447FA538D9DB5014A13D956ED43C46B71757E91A1325F45359  G476 RESULT
B559886FCB9B9B5B479F0961633E08CA2E9B5AB56BDC440225FB666B1AD69624  G571 RESULT
DB61C69482A754FBF5B57434BE75A56B50973A11F6D571D60D8AB848E7EF20D3  G679 RESULT
492530726645317A9817A6EF7A7A758E9F24279D5E1C50F581B3CDFCFDD0B76A  G695 RESULT
28299184BF3433BD08EF1CA9F6CAACF7791670A7ADFF25EE997928A14A0B1D76  G711 RESULT
56C500EF238421DA614BBEC9B87CA2EC7D64A234FAB2DFFC4D6E2F09A53DF485  G718 RESULT
```

Positive primary source:

```text
5C4A5E5286EE01333824808C9829C535042C0EE3E01EB8EA663027AD3285C4E6  Lee--Leong arXiv:2208.06141v4 PDF
```

No target averaging was used. No withdrawn/corrected positive theorem was used. No Lean/lake command was run. No push was performed.

---

## Parent-facing bottom line

G740 should not be summarized as “Möbius signs cancel the unrestricted composite M2 conductor family.” The corrected statement is almost the opposite.

After G718's essential lift-mask repair, summing all primitive-conductor `Omega` sectors is explicit: composite incidence moduli receive `mu(G)/phi(G)`, prime incidence moduli receive `mu(G)/phi(G)-1`, and the `d=1` state is centered away. At fixed physical `(q,j)`, the Ramanujan lift sign and primitive-conductor factor sign have already reassembled into the single constant `mu(R0)`, so there is no independent factor-scale Möbius randomness to reuse. Across distinct conductors, the small complementary-factor constant mode has a uniformly nonzero Euler product. The complete corrected hard zero mode is `omega_eligible(M)-mu(G)/phi(G)`, not zero.

There is nevertheless a real positive component: quantitative Mertens plus the exact convolution `mu/phi=(mu/n)*g` makes the full smooth squarefree conductor principal mode arbitrary-log small, and restricting to composites leaves only a prime-boundary `O(1/log)` remainder. This separates the principal baseline from the true obstruction.

The remaining wall is therefore the **fixed-target localized centered Möbius divisor covariance for `N-jp1p2` across distinct corrected near-primitive conductors, including the G718 Ramanujan lift states and Route249/G571 descendants, before positivity**. One extra fixed logarithm there would be meaningful; G740 does not prove it.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
