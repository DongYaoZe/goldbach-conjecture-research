# G741 RESULT — exact M2 prime-boundary/composite-core recombination

Date: 2026-09-01
Durable child: `goldbach-g741-260831`

## Verdict

\[
\boxed{\textbf{EXACT RECOMBINATION / PARTIAL CANCELLATION / NO M2 CLOSURE}}
\]

Starting from the frozen G712 two-branch state collapse, G741 proves an exact second recombination theorem for the remaining M2 squarefree-composite packet.

There is **no exact cancellation of the prime reduced-modulus boundary against the gcd-one composite core**. What does cancel exactly is narrower but useful: after Möbius inclusion-exclusion of the gcd-one condition, the unique prime-quotient term from the composite core cancels **all explicit centering constants** in the G712 prime boundary.

The irreducible remainder is a target-sensitive prime divisibility shell. Thus the two G712 survivors can be rewritten exactly as

1. a signed composite-quotient Möbius shell; plus
2. an uncentered prime incidence shell measuring precisely the missing `g`-divisibility condition.

No extra logarithm follows automatically. M2 remains OPEN. Binary Goldbach remains OPEN.

---

## 1. Frozen starting point

Use the frozen G712 exact state collapse. Let

\[
M=N-jp_1p_2,
\qquad g=(q,j),
\qquad d=q/g,
\]

with `q` squarefree composite and material `0<j<q`. Define

\[
E_m(M):=1_{m\mid M}-\frac1{\phi(m)}.
\]

Modulo the hostile-certified arbitrary-log conductor-lift tail already present in G712, the complete composite-primitive-conductor state sum is exactly

\[
\boxed{
F(q,j;M)
=
\mu(q)1_{g=1}E_q(M)
+
1_{g>1,\ d\ {m prime}}\frac1{\phi(g)}E_d(M).
}
\tag{1.1}
\]

The first term is the gcd-one squarefree-composite physical core. The second is the prime reduced-modulus boundary. G712 already proves that every `g>1`, composite-`d` interior cancels.

G741 keeps the two surviving branches together.

---

## 2. Exact Möbius expansion of the gcd-one core

Because `q` is squarefree,

\[
1_{(q,j)=1}=
\sum_{a\mid(q,j)}\mu(a),
\]

and for every `a|q`,

\[
\mu(q)\mu(a)=\mu(q/a).
\]

Hence pointwise in `(q,j)`

\[
\mu(q)1_{g=1}E_q(M)
=
E_q(M)
\sum_{a\mid g}\mu(q/a).
\tag{2.1}
\]

Now split the divisors `a|g` according to whether `q/a` is composite or prime.

### Prime-quotient uniqueness

If `a|g=(q,j)` and `q/a` is prime, then necessarily

\[
\boxed{a=g,\qquad d=q/g\ {m prime}.}
\tag{2.2}
\]

Indeed `g/a` divides the prime `q/a`. If `g/a=q/a`, then `g=q`, hence `q|j`, impossible because `0<j<q`. Therefore `g/a=1`.

Since `mu(d)=-1`, (2.1) becomes

\[
\boxed{
\mu(q)1_{g=1}E_q(M)
=
E_q(M)
\sum_{\substack{a\mid g\\q/a\ {m composite}}}
\mu(q/a)
-
1_{g>1,\ d\ {m prime}}E_q(M).
}
\tag{2.3}
\]

---

## 3. Recombination theorem

Insert (2.3) into (1.1). Define the signed composite-quotient shell

\[
\boxed{
S_{\rm comp}(q,j;M)
:=
E_q(M)
\sum_{\substack{a\mid g\\q/a\ {m composite}}}
\mu(q/a).
}
\tag{3.1}
\]

Then

\[
F(q,j;M)
=
S_{\rm comp}(q,j;M)
+
1_{g>1,d\ {m prime}}
\left(
\frac1{\phi(g)}E_d(M)-E_q(M)
\right).
\tag{3.2}
\]

Because `q=gd` is squarefree,

\[
\phi(q)=\phi(g)\phi(d).
\]

Therefore the bracket simplifies exactly to

\[
\boxed{
\frac1{\phi(g)}E_d(M)-E_q(M)
=
\frac1{\phi(g)}1_{d\mid M}-1_{q\mid M}.
}
\tag{3.3}
\]

Thus **all explicit centering constants cancel exactly**.

Now use the fixed-target geometry. Since `g|j`,

\[
M=N-jp_1p_2\equiv N\pmod g.
\]

Also `(g,d)=1`. Hence

\[
1_{q\mid M}
=
1_{g\mid N}\,1_{d\mid M}.
\tag{3.4}
\]

Combining (3.2)--(3.4) gives the final exact identity

\[
\boxed{
\begin{aligned}
F(q,j;M)
={}&S_{\rm comp}(q,j;M)\\
&+
1_{g>1,d\ {m prime}}
\left(
\frac1{\phi(g)}-1_{g\mid N}
\right)
1_{d\mid M}.
\end{aligned}
}
\tag{3.5}
\]

This is the G741 recombination theorem.

### Interpretation

The prime boundary and composite core do have an exact algebraic interaction, but it is not a complete cancellation. The centered means cancel; the surviving obstruction is exactly the mismatch

\[
\boxed{d\mid M\quad\text{versus}\quad gd=q\mid M.}
\]

Equivalently, the missing `g`-divisibility is the whole residual prime shell.

---

## 4. Ramanujan form and no hidden exact cancellation

For prime `d`,

\[
1_{d\mid M}
=
\frac{1+c_d(M)}d,
\]

where `c_d` is the classical Ramanujan sum. Therefore the prime residual in (3.5) is exactly

\[
\boxed{
1_{g>1,d\ {m prime}}
\left(
\frac1{\phi(g)}-1_{g\mid N}
\right)
\frac{1+c_d(M)}d.
}
\tag{4.1}
\]

So the recombined boundary is **not** a pure nontrivial Ramanujan mode. It contains an actual incidence/constant-plus-Ramanujan shell. There is no further universal Ramanujan identity that makes it vanish.

The coefficient

\[
\frac1{\phi(g)}-1_{g\mid N}
\]

vanishes for `g>1` only in the special case `g=2` with `2|N`. Since the Goldbach target is even, the `g=2` prime correction is absorbed completely into `S_comp`. For generic `g>2`, the residual survives.

On the clean target-coprime root `(q,N)=1`, every `g>1` satisfies `g not| N`, and the prime shell simplifies to the positive incidence

\[
\boxed{
\frac1{\phi(g)}1_{d\mid M}.
}
\tag{4.2}
\]

Thus after exact recombination there is no Möbius sign left on the clean prime-boundary shell. Any further gain must be analytic rather than another statewise sign cancellation.

---

## 5. Exact non-cancellation witness

A finite unit-style witness is

\[
N=104,\quad q=15,\quad j=3,\quad g=3,\quad d=5,\quad
p_1=11,\quad p_2=13.
\]

Then

\[
(N,q)=1,\qquad(p_1p_2,q)=1,\qquad
M=104-3\cdot11\cdot13=-325,
\]

so

\[
5\mid M,\qquad15\nmid M.
\]

The residual prime shell in (3.5) is exactly

\[
\left(\frac1{\phi(3)}-0\right)1_{5\mid M}
=\frac12.
\]

Hence complete prime/composite cancellation is false even on a target-coprime/unit configuration.

This finite example is diagnostic only; the general non-cancellation follows from (3.5).

---

## 6. The remaining signed shell

The exact composite shell in (3.1) has the following pointwise coefficient:

\[
\sum_{\substack{a\mid g\\q/a\ {m composite}}}\mu(q/a)
=
\begin{cases}
\mu(q),&g=1,\\
0,&g>1,\ d=q/g\ {m composite},\\
1,&g>1,\ d=q/g\ {m prime}.
\end{cases}
\tag{6.1}
\]

Thus G741 does not resurrect the already-canceled composite-reduced-modulus interiors. It merely rewrites the two G712 survivors as

\[
\boxed{
\text{signed composite-quotient shell}
+
\text{target-sensitive uncentered prime-incidence shell}.
}
\tag{6.2}
\]

This is the sharp decomposition requested by the task.

---

## 7. What this changes analytically

The recombination removes one ambiguity in the M2 theorem target.

A future proof cannot obtain the missing logarithm merely by separately centering the prime boundary and hoping its mean cancels the composite core: that cancellation has already been exhausted exactly in (3.3).

What remains must be controlled jointly before positivity:

- the signed Möbius composite-quotient shell `S_comp`;
- the target-sensitive prime incidence shell in (3.5);
- all inherited one-count/common-frequency, root-number, descendant and localizer masks from the frozen G712 architecture;
- the hostile-certified arbitrary-log conductor-lift tail restoration.

On the target-coprime clean root, the second shell is positive, so any cancellation there must come from its interaction with the signed composite shell or from an independent analytic saving on the prime incidence itself.

No current theorem is invoked positively here. G741 is an exact algebraic reduction, not an analytic estimate.

The missing one-extra-log M2 theorem remains OPEN.

---

## 8. Finite diagnostic

`outputs/G741/checker.py` verifies the exact algebra with rational arithmetic. Final passing output:

```text
recombination_checks=108225
prime_quotient_uniqueness_checks=639
ramanujan_residual_checks=15975
explicit_nonzero_residual=(N=104,q=15,j=3,g=3,d=5,p1=11,p2=13,residual=1/2)
full prime/composite cancellation: REFUTED pointwise
all checks: OK
```

The first checker implementation was unnecessarily expensive and triggered two Local Shell gateway 502s before output; it was replaced by a pre-sieved equivalent checker. A checker-only typo in the explicit witness assertion was fixed before the passing run. Neither issue affected the proof.

---

## 9. Classification

| Claim | Status |
|---|---|
| frozen G712 two-branch state collapse | **imported frozen proved structural input** |
| Möbius expansion of the gcd-one core | **proved_lemma** |
| unique prime quotient occurs at `a=g` | **proved_lemma** |
| exact cancellation of prime/core centering constants | **proved_lemma** |
| target-sensitive residual `(1/phi(g)-1_{g|N})1_{d|M}` | **proved_lemma** |
| Ramanujan form `(1/phi(g)-1_{g|N})(1+c_d(M))/d` | **proved_lemma** |
| complete prime/composite cancellation | **refuted** |
| `g=2` prime correction vanishes for even `N` | **proved special case** |
| target-coprime prime shell is positive `phi(g)^(-1)1_{d|M}` | **proved special case** |
| extra fixed logarithm | **OPEN** |
| whole M2 deletion | **OPEN** |
| binary Goldbach | **OPEN** |

## Provenance

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G741.md`, SHA-256 `23eca2418be3e544c35d5a6e2a7786b64d4c0f17fb87ec9382b357f50a3b4710`;
- frozen `outputs/G712/RESULT.md`, SHA-256 `8298700637e4c7f304dfab5b03a73ecb580f293074c209b90b190b281dd58dca`;
- frozen `outputs/G712/TRACE.md`, SHA-256 `86fd631bffd0b96cb81b322374b57f53d5a059ff5eb48b7cf136163cb3149233`;
- `PARENT_ROUTE_365_candidate_M2_centered_composite_state_collapse.md`, SHA-256 `a13699640281876b5007f1b7dc4e3709bb004f24d61100e559fd782012f3c75c`.

Current G696 was observed to remain unfrozen/no-sidecar and was not used as certified evidence. G739/G740 outputs did not yet exist during the audit.

No Lean/lake. No push.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]
