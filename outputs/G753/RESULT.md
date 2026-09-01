# G753 RESULT — hostile audit of G740 corrected M2 cross-Omega recombination and principal mode

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g753-260901`  
Logical session: `s_f5570897bd585dfa0f305dac`

## Verdict

\[
\boxed{\textbf{REPAIR / PASS: CLEAN-LAYER ALGEBRA AND SMOOTH MERTENS COMPONENT VALID; WHOLE-DESCENDANT SCOPE MUST BE NARROWED}}
\]

G740's central clean-layer algebra survives hostile replay:

- for squarefree `G`,
  \[
  F(G)=\sum_{v\mid G}\frac{\mu(v)v}{\phi(v)}=\frac{\mu(G)}{\phi(G)};
  \]
- on the clean G718 state, summing primitive-conductor states `r=vd` with `r` composite gives
  \[
  S_G(d)=F(G)\quad(d\text{ composite}),\qquad
  S_G(d)=F(G)-1\quad(d\text{ prime});
  \]
- the unweighted Boolean `d`-shell diagnostic satisfies
  \[
  \sum_{d\mid M,\ d>1}\mu(d)S_G(d)
  =\omega_{\rm eligible}(M)-F(G);
  \]
- at fixed physical reduced modulus `R_0=wd`, the apparent Ramanujan/lift sign and `d`-sign satisfy
  \[
  \mu(w)\mu(d)=\mu(R_0),
  \]
  so there is no second independent fixed-`q` Möbius randomness in the `w` direction;
- G740's smooth conductor-only theorem
  \[
  \sum_n\frac{\mu(n)}{\phi(n)}W(n/X)
  \ll_{A,W}(\log X)^{-A}
  \]
  is correct for fixed smooth compactly supported `W`, and the clean composite restriction leaves a prime boundary of size `O_W(1/log X)`.

However, two scope repairs are essential.

First, the identity `omega_eligible(M)-F(G)` is **not** the literal fixed-`(q,j)` full corrected G718/G740 packet. The physical fixed-`(q,j)` state retains the `w`-weights

\[
\frac{\mu(R_0)}G\frac{S_G(R_0/w)}{w\phi(w)},
\]

so the complete fixed-`q` hard sum is a different weighted object. An exact counterexample is

\[
G=1,\qquad R_0=M=30.
\]

The clean unweighted shell gives

\[
\omega(M)-F(1)=3-1=2,
\]

whereas the literal fixed-`q` hard `w`-sum is

\[
-\left(1+\frac12+\frac16+\frac1{20}\right)
=\boxed{-\frac{103}{60}}.
\]

Thus G740 Section 6 is valid as a **clean/unlocalized `d`-shell zero-mode diagnostic**, but the verdict/parent-facing wording “complete corrected hard zero mode” is too broad.

Second, the clean prime/composite boundary is not automatically uniform through Route249/G571 descendants. G571's exact descendant has

\[
q=a m t c r,\qquad j=amk,\qquad ar\mid N-ju,
\]

with exact gcd coordinate

\[
(q/(tc),j)=am,
\]

not the clean identity `G=(q,j)` without stripping descendant factors. Fixed primitive-conductor cofactors such as `a,t,c` alter which `m/r` states are already composite. In any descendant fibre where a fixed squarefree primitive-conductor cofactor `B` is separated from the same divisor state `v|G`, the correct algebra is

\[
S_{G,B}(d)
:=\sum_{v\mid G\atop \omega(Bvd)\ge2}
\frac{\mu(v)v}{\phi(v)}.
\]

Then

\[
\boxed{
S_{G,B}(d)=
\begin{cases}
F(G),&\omega(Bd)\ge2,\\
F(G)-1,&\omega(Bd)=1,\\
F(G)-1+\displaystyle\sum_{p\mid G}\frac p{p-1},&Bd=1.
\end{cases}}
\]

Therefore the clean correction is controlled by “`d` prime” only when the fixed primitive cofactor is trivial. On descendant fibres the prime boundary can move or disappear. G740 itself warned that Route249/G571 descendants had not been restored; G753 confirms that this warning is mathematically necessary, not cosmetic.

The smooth `mu/phi` theorem is source-legal. The directly inspected primary source is Ethan Simpson Lee and Nicol Leong, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4, local PDF SHA-256

```text
5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6
```

Theorem 1.1 gives, for `x >= x0 >= e^363.11`, explicit positive constants `c1(x0), c2(x0)` with

\[
|M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x}).
\]

The current arXiv record has active version v4 dated 26 Jul 2024. Version v3 is marked withdrawn and is not used. Thus the positive input is the current replacement version, not the withdrawn version.

Consequently G740 is a useful and basically correct **clean-layer structural result plus smooth principal-mode component**, but it does not certify a whole Route249/G571 descendant theorem and it does not prove the hard M2 covariance.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence validation

G753 read the project protocol, G753 task/prompt, G718, G740, Route249, Route243, and G571 independently.

Frozen/hash checks performed before using sibling results:

```text
G718 RESULT sha256 56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  read-only PASS
G740 RESULT sha256 cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72  read-only PASS
G571 RESULT sha256 b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624  read-only PASS
```

No unfinished sibling claim is needed for the conclusions below.

---

## 2. Clean G718 state recalled

G718's exact mask-aware clean state is

\[
G=(q,j),\qquad R_0=q/G,
\]

\[
v\mid G,\qquad w\mid R_0,
\]

\[
s=(G/v)w,\qquad d=R_0/w,\qquad r=vd,\qquad k=j/v.
\]

The state coefficient after the exact lift Ramanujan collapse is

\[
\boxed{
\omega_{v,w}
=\frac{\mu(R_0)}G
\frac{\mu(v)v}{w\phi(v)\phi(w)}.
}
\]

The true incidence modulus is `d`, and the centered projector is

\[
\Pi_d^\circ(M)=1_{d\mid M}-\frac1{\phi(d)},
\qquad M=N-jp_1p_2.
\]

The primitive conductor is `r=vd`. G740 restricts to composite primitive conductor `omega(vd)>=2` and sums in `v`.

Everything in Sections 3--5 below is exact on this clean state.

---

## 3. Hostile replay of `F(G)` and incidence coefficients

Define

\[
F(G)=\sum_{v\mid G}\frac{\mu(v)v}{\phi(v)}.
\]

For squarefree `G`, multiplicativity gives one local factor per prime:

\[
1-\frac p{p-1}=-\frac1{p-1}.
\]

Hence

\[
F(G)=\prod_{p\mid G}\left(-\frac1{p-1}\right)
=\boxed{\frac{\mu(G)}{\phi(G)}}.
\]

This is exact.

Now

\[
S_G(d)=\sum_{v\mid G\atop \omega(vd)\ge2}
\frac{\mu(v)v}{\phi(v)}.
\]

Because `(G,d)=1` on the squarefree state:

- if `d` is composite, every `vd` is composite, so `S_G(d)=F(G)`;
- if `d` is prime, only `v=1` yields a prime primitive conductor, so `S_G(d)=F(G)-1`;
- if `d=1`, the `v=1` and prime `v` states are excluded, giving the G718 formula, but `Pi_1^circ=0` on the centered clean state.

Thus G740 Sections 3.1--3.3 are correct.

**Status:** PASS / exact clean-layer algebra.

---

## 4. Fixed-`q` factor-scale sign audit

On a clean fixed `(q,j)` state, `R_0=wd` is fixed and squarefree. Therefore

\[
\mu(w)\mu(d)=\mu(wd)=\mu(R_0).
\]

The `mu(w)` generated by the exact Ramanujan sum from the lift mask is not an extra sign after the physical primitive-conductor `mu(d)` is restored; the two have already reassembled into a fixed sign.

This validates G740's central sign guardrail:

> one cannot fix `q` and then advertise fresh cancellation in `w` using a Möbius sign which was already consumed in the exact `w/d` recombination.

This conclusion survives descendant restoration **fibrewise** after the correct reduced physical modulus is identified: if an exact descendant factorization still has a passive lift factor `w` and complementary incidence factor `D` inside a fixed squarefree reduced modulus `R_*=wD`, then `mu(w)mu(D)=mu(R_*)` remains an identity.

What does **not** follow is that all descendant Möbius signs disappear. G571 retains independent physical signs from its exact descent, e.g. the sign ledger

\[
\mu(a)\mu(t)\mu(r)\mu(m)
\]

or equivalently its reduced form. G740's statement is specifically about the apparent extra fixed-`q` `w` sign; it must not be expanded into a claim that all descendant factor signs are unavailable.

**Status:** PASS, with scope qualifier.

---

## 5. The hard zero mode: formula correct, physical interpretation needs repair

For an unweighted complete squarefree eligible divisor lattice of `M`, write `k=omega_eligible(M)`. Then

\[
\sum_{d\mid M,d>1}\mu(d)=-1,
\qquad
\sum_{p\mid M}\mu(p)=-k.
\]

Using

\[
S_G(d)=F(G)-1_{d\text{ prime}}
\]

for `d>1`, one gets

\[
\begin{aligned}
Z_G(M)
&=\sum_{d\mid M,d>1}\mu(d)S_G(d)\\
&=F(G)(-1)-(-k)\\
&=\boxed{k-F(G)}.
\end{aligned}
\]

So the exact G740 identity is correct.

### 5.1 What it actually proves

It proves a no-free-lunch statement for the **unweighted Boolean `d`-shell**: after cross-`Omega` recombination, the factor-scale zero-frequency functional does not algebraically vanish.

### 5.2 What it does not equal

The literal fixed-`(q,j)` hard part of the G718/G740 state is instead

\[
\boxed{
\mathcal H_{q,j}(M)
=\frac{\mu(R_0)}G
\sum_{w\mid R_0\atop d=R_0/w>1}
\frac{S_G(d)}{w\phi(w)}1_{d\mid M},
}
\]

before the principal subtraction and inherited localizers are restored.

These two functionals are not equal in general.

Take

\[
G=1,\quad R_0=30,\quad M=30.
\]

Then `F(1)=1`; prime `d` have `S_1(d)=0` and composite `d` have `S_1(d)=1`. The clean shell is

\[
Z_1(30)=\omega(30)-1=2.
\]

But the fixed-`q` hard state sums over composite `d=30,15,10,6`, corresponding respectively to `w=1,2,3,5`:

\[
\mathcal H_{q,j}(30)
=\mu(30)\left(
1+\frac1{2\phi(2)}+\frac1{3\phi(3)}+\frac1{5\phi(5)}
\right)
=-\frac{103}{60}.
\]

Therefore the phrase “complete corrected hard zero mode is `k-F(G)`” is too strong unless “complete” is explicitly restricted to the unweighted cross-conductor `d`-shell model.

The actual M2 packet also has dyadic/localizer constraints, exact `w` weights, tensor coefficients and descendant masks. None are present in `Z_G(M)`.

**Status:** formula PASS; broad physical interpretation REPAIR.

---

## 6. Descendant audit: why the clean prime boundary is not uniform

Route249/G571 prove that after target/numerator descent and exact h-coprimality expansion the no-lift descendant is schematically

\[
q=a m t c r,
\qquad
j=amk,
\qquad
ar\mid N-ju,
\]

with

\[
\boxed{(q/(tc),j)=am},
\]

whereas `(q/t,j)=am(c,k)` in general.

Thus two clean identifications cannot simply be carried over:

1. the clean common gcd coordinate `G=(q,j)` is no longer the exact projector coordinate;
2. the primitive conductor contains fixed descendant factors as well as the variable projector/incidence factors.

A useful exact algebraic guardrail is the following.

Suppose a descendant fibre freezes a squarefree primitive-conductor cofactor `B`, coprime to the variable squarefree state `v d`. Define

\[
S_{G,B}(d)=
\sum_{v\mid G\atop \omega(Bvd)\ge2}
\frac{\mu(v)v}{\phi(v)}.
\]

Then the same one-line exclusion argument gives

\[
S_{G,B}(d)=
\begin{cases}
F(G),&\omega(Bd)\ge2,\\
F(G)-1,&\omega(Bd)=1,\\
F(G)-1+\displaystyle\sum_{p\mid G}\frac p{p-1},&Bd=1.
\end{cases}
\]

In G571 notation the natural fixed primitive-descendant cofactor is built from the exact descent factors such as `a,t,c`; the exact whole-family mapping must be re-derived together with G718's lift state before identifying the final `G` and `d` variables.

The consequence is already decisive:

- if the fixed descendant cofactor is trivial, the clean “`d` prime” boundary is recovered;
- if the fixed cofactor has one prime, a prime `d` already produces a composite primitive conductor, so the clean prime-`d` correction changes;
- if the fixed cofactor has at least two primes, every state in that fibre is already composite and the clean prime boundary disappears entirely.

Therefore G740's `S_G(d)` is **not a certified uniform Route249/G571 descendant coefficient**.

This does not refute the clean formula. It identifies the exact reason a whole-family integrator must redo the state eligibility with descendant primitive factors visible.

**Status:** whole-descendant uniformity NO; descendant boundary-shift lemma PROVED as a guardrail.

---

## 7. Primary-source audit of the smooth `mu/phi` Mertens theorem

### 7.1 Source status

G740 cites Lee--Leong arXiv:2208.06141v4. G753 directly inspected the local primary PDF

```text
outputs/G357/sources/lee_leong_2208.06141v4.pdf
SHA256 5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6
```

Theorem 1.1 states that for

\[
x\ge x_0\ge e^{363.11}
\]

one can compute positive constants `c1(x0),c2(x0)` such that

\[
|M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x}).
\]

The current arXiv metadata was separately checked: v4, dated 26 Jul 2024, is the active current version. The submission history marks v3 as withdrawn. G753 uses only v4. This satisfies the task's no-withdrawn-positive-source rule.

### 7.2 Exact convolution

Let

\[
f(n)=\frac{\mu(n)}{\phi(n)},
\qquad
h(n)=\frac{\mu(n)}n.
\]

Then

\[
f=h*g
\]

with multiplicative `g` determined by

\[
\boxed{g(p^k)=-\frac1{p^k(p-1)}\quad(k\ge1).}
\]

Indeed, locally

\[
\frac{1-z/(p-1)}{1-z/p}
=1+\sum_{k\ge1}\left(-\frac1{p^k(p-1)}\right)z^k.
\]

For every fixed `0<theta<1`,

\[
\sum_n |g(n)|n^\theta<\infty,
\]

because the prime-local excess is `O(p^{-2+theta})`.

### 7.3 Smooth weighted cancellation

Let `W` be fixed smooth compactly supported in `(0,infinity)`. Then

\[
\sum_n f(n)W(n/X)
=\sum_d g(d)
\sum_m\frac{\mu(m)}mW(dm/X).
\]

For `d<=X^{1/2}`, put `Y=X/d>=X^{1/2}`. Partial summation of the Lee--Leong bound gives

\[
\sum_m\frac{\mu(m)}mW(m/Y)
\ll_W \exp(-c\sqrt{\log Y}),
\]

and hence it is `O_{A,W}((log X)^-A)` for every fixed `A`, uniformly in that `d` range. Absolute summability of `g` then sums the small-`d` part.

For `d>X^{1/2}`, the inner sum is `O_W(1)` absolutely, while weighted absolute summability gives

\[
\sum_{d>X^{1/2}}|g(d)|\ll_\theta X^{-\theta/2}.
\]

Therefore

\[
\boxed{
\sum_n\frac{\mu(n)}{\phi(n)}W(n/X)
\ll_{A,W}(\log X)^{-A}.
}
\]

This part of G740 is valid.

### 7.4 Composite restriction

For sufficiently large `X`, `n=1` is outside the support. Since the prime term is

\[
\frac{\mu(p)}{\phi(p)}=-\frac1{p-1},
\]

one has

\[
\sum_{\omega(n)\ge2}\frac{\mu(n)}{\phi(n)}W(n/X)
=
\sum_n\frac{\mu(n)}{\phi(n)}W(n/X)
+
\sum_p\frac{W(p/X)}{p-1}.
\]

An elementary Chebyshev argument gives `pi(x)<<x/log x`: the primes in `(y,2y]` divide the central binomial coefficient, giving `theta(2y)-theta(y)<<y`; dyadic summation gives `theta(x)<<x`, and then `pi(x)<<x/log x`. Thus for fixed compact support

\[
\sum_{p\asymp X}\frac{|W(p/X)|}{p-1}
\ll_W\frac1{\log X}.
\]

Hence

\[
\boxed{
\sum_{\omega(n)\ge2}\frac{\mu(n)}{\phi(n)}W(n/X)
\ll_W \frac1{\log X}.
}
\]

No additional positive external theorem is needed beyond Lee--Leong for the Mertens decay.

**Status:** PASS / primary-source legal.

---

## 8. Scope of the Mertens component through descendants

The analytic lemma itself is broader than one literal `W`: the proof is uniform over any family of smooth weights with common compact support and controlled `C^1` seminorms, with the implied constant depending on those seminorms. Thus harmless fixed descendant constants/signs or uniformly smooth coefficient deformations do not destroy the lemma.

But the theorem does **not** automatically survive exact arithmetic descendant masks. In particular, it does not by itself control

\[
\mu(d)1_{d\mid N-jp_1p_2}W(d/X),
\]

nor does G740 prove a uniform version through all conditions encoded by Route249/G571, such as the exact target/numerator/coprimality descent coordinates and their `d`-dependent eligibility.

Moreover, the clean composite-only `O(1/log X)` remainder is tied to the clean fact that the excluded non-composite squarefree states are exactly the primes. Once a fixed descendant primitive-conductor cofactor is present, the excluded set changes. A descendant fibre with an already composite fixed cofactor may have no analogous prime boundary at all; another fibre may have a shifted boundary.

Therefore the correct promotion policy is:

- **all-squarefree smooth `mu/phi` lemma:** valid analytic component whenever the remaining conductor dependence has genuinely been reduced to a uniformly smooth weight;
- **clean composite-only `1/log` prime boundary:** not a universal descendant statement;
- **hard fixed-target incidence:** still open;
- **whole Route249/G571 principal deletion:** not established by G740.

---

## 9. Uniformity classification

| G740 statement | Hostile verdict | Route249/G571 status |
|---|---|---|
| `F(G)=mu(G)/phi(G)` | **PASS exact arithmetic identity** | identity itself universal for squarefree `G`; clean identification `G=(q,j)` is **not** the full descendant coordinate |
| `S_G(d)=F(G)` for composite `d` | **PASS clean layer** | **NOT literal-uniform**; fixed primitive descendant cofactors shift eligibility |
| `S_G(d)=F(G)-1` for prime `d` | **PASS clean layer** | **NOT literal-uniform**; boundary depends on the whole fixed primitive cofactor times `d` |
| no independent fixed-`q` `w` Möbius sign | **PASS** | **FIBREWISE ROBUST** after identifying the correct reduced modulus; other descendant signs remain |
| `Z_G(M)=omega_eligible(M)-F(G)` | **PASS as unweighted d-shell identity** | **CLEAN/UNLOCALIZED ONLY** unless descendant divisor-lattice closure is re-proved |
| `Z_G` is the literal complete fixed-`q` hard packet | **NO** | exact counterexample `G=1,R0=M=30`: `-103/60 != 2` |
| smooth all-squarefree `mu/phi` arbitrary-log cancellation | **PASS** | transferable only after descendant dependence is reduced to a uniformly smooth conductor weight |
| clean composite-only `mu/phi = O(1/log X)` | **PASS clean layer** | **NOT UNIVERSAL**; descendant composite boundary can shift/disappear |
| smooth Mertens controls `d|N-jp1p2` | **NO** | hard fixed-target covariance remains open |
| G740 proves full corrected M2 `L^-delta` | **NO** | **OPEN** |

---

## 10. Consequence for the live M2 frontier

G740 should be retained, but its parent-facing summary should be rewritten approximately as follows:

> On the clean G718 mask-aware conductor/projector layer, cross-`Omega` summation is exact: `F(G)=mu(G)/phi(G)`, composite incidence receives `F(G)`, prime incidence receives `F(G)-1`, and the unweighted complete `d`-shell zero mode is `omega_eligible(M)-F(G)`, hence nonzero. At fixed physical reduced modulus the Ramanujan `w` sign and complementary conductor sign have already recombined, so no extra fixed-`q` `w` randomness is available. Separately, the smooth conductor-only `mu/phi` mode is arbitrary-log small by the current Lee--Leong v4 Mertens theorem plus an exact convolution, and on the clean composite-only layer the missing primes leave an `O(1/log)` boundary. These are component statements. The literal fixed-`q` physical hard packet retains nontrivial `w` weights, and Route249/G571 descendants alter both the exact gcd coordinate and primitive-conductor composite eligibility; therefore neither the clean hard zero mode nor the clean prime boundary is a whole-descendant theorem. The remaining target is still a fixed-adversarial-N signed centered divisor covariance with the exact G718 lift state and full descendant masks before positivity.

No proof of the missing covariance is obtained here.

---

## 11. Diagnostics

`outputs/G753/CHECKER.py` independently verifies:

```text
PASS F(G)=mu(G)/phi(G) and clean S_G(d) incidence coefficients
PASS descendant boundary shift: S_{G,B}(d) classified by omega(B*d)
PASS clean d-shell Z_G(M)=omega(M)-F(G)
PASS fixed-R0 sign recombination mu(w)mu(d)=mu(R0)
PASS scope guardrail: fixed-(q,j) full w-sum != clean d-shell zero mode -103/60 2
PASS exact convolution mu/phi=(mu/n)*g through n<500
G753 EXACT DIAGNOSTICS PASS
```

Finite checks are diagnostic only. All key identities are proved algebraically in this RESULT.

---

## 12. Claim ledger

| Claim | G753 status |
|---|---|
| G740 uses corrected frozen G718 state | **PASS** |
| `F(G)=mu(G)/phi(G)` | **PROVED / PASS** |
| clean prime/composite incidence coefficients | **PROVED / PASS** |
| clean unweighted hard zero mode `omega-F(G)` | **PROVED / PASS** |
| same zero mode equals literal fixed-`q` full w-weighted hard state | **REFUTED as an overbroad interpretation** |
| independent fixed-`q` w-sign remains after exact recombination | **NO / G740 PASS** |
| current Lee--Leong v4 source admissible | **PASS** |
| Lee--Leong v3 admissible | **NO, withdrawn; not used** |
| smooth all-squarefree `mu/phi` arbitrary-log theorem | **PROVED from v4 + exact convolution** |
| clean composite-only smooth remainder `O(1/log)` | **PROVED** |
| clean `S_G(d)` prime boundary uniform through all descendants | **NO** |
| descendant boundary controlled by fixed primitive cofactor times incidence modulus | **PROVED guardrail** |
| whole Route249/G571 hard covariance controlled | **NO / OPEN** |
| M2 solved | **NO / OPEN** |
| binary Goldbach solved | **NO / OPEN** |

---

## 13. Provenance

Primary controlling project evidence:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
e0cc7f247d282e6f1bea16ac45ac5bd5f3b14709e77fac270897e03a3e303e13  tasks/G753.md
104c15129ddb34fcf2b644ade7270b79b95aa5c932f4f33f54c4b0e8812a21eb  tasks/G753_PROMPT.txt
2a576586a90f3da456ba15963d7c71d412d96a017f1e97bf2872d45fe1dfa06a  BATCH_24_G746_G793_MANIFEST.md
56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  G718 RESULT
cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72  G740 RESULT
b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624  G571 RESULT
11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099  Route249
810e612796e112c59d042662e88a7f4e759b0786876514d43923fc55213a659b  Route243
```

Positive primary source:

```text
5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6  Lee--Leong arXiv:2208.06141v4 PDF
```

No Lean/lake command was run. No push was performed. No shared synthesis file was modified.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
