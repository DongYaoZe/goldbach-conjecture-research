# G1060 RESULT — hostile audit of the G1004 polylog-prime tail deletion

Date: 2026-09-01  
Task: `G1060`  
Durable logical session: `s_54f067dde55247d4e969828f`  
LWS child: `goldbach-g1060-260901`

## Executive verdict

\[
\boxed{\textbf{PASS, WITH A REQUIRED QUANTIFIER GUARDRAIL.}}
\]

The precise theorem actually proved in G1004 Section 9 survives hostile audit against the exact G948/G672 state mass:

> For every requested final logarithmic precision `A>0`, after all legal fixed-log restoration budgets have been fixed, there exists a fixed exponent `B_A>0` such that the complete ordinary-H4 prime target-gcd family
> \[
> q=de=p\ge (\log N)^{B_A}
> \]
> contributes
> \[
> O_A\!\left(XY(\log N)^{-A}\right)
> \]
> for one fixed adversarial sufficiently large even Goldbach target. No target averaging and no Möbius/Walsh/kappa/root-number cancellation are used.

The proof is exactly the elementary reciprocal-mass argument claimed by G1004. The factor `2` for `(d,e)=(p,1)` and `(1,p)` is correct; there is no hidden additional `(d,e)` multiplicity on the prime layer. The count of large prime divisors is correct. G948's `C_phys` already pays the fixed logarithmic restoration over factor/tensor/localizer/Fourier and physical one-count bookkeeping. Boundary cells do not create a new loss because this tail deletion does not use prime-transfer pairing at all: it applies the positive G948 envelope to the complete arithmetic subfamily selected by `q=p>=P`, so unmatched transfer partners and parent-support boundaries are simply part of the already-majorized physical contribution.

There is one wording guardrail that must be retained:

\[
\boxed{
\forall A\ \exists B_A
}
\]

is proved. A stronger reading

\[
\boxed{
\exists B\ \forall A
}
\]

with one fixed cutoff exponent `B` giving arbitrary logarithmic saving of every order is **not** proved by G1004 and does not follow from the G948 envelope. Thus the phrase “`p >= (log N)^B` is arbitrary-log negligible” is valid only when `B=B_A` is allowed to depend on the requested final precision and the fixed restoration budget.

This audit does not improve the surviving small-prime commutator. In particular `p=2` remains possible, so the live collar

\[
p<(\log N)^{B_A}
\]

still requires the sign-preserving physical coefficient-transport theorem isolated by G1004.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Scope and provenance

G1060 is not marked STRICT BLIND. The following controlling files were read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G1060.md`;
- `tasks/G1004.md`;
- `outputs/G1004/RESULT.md` and `TRACE.md`;
- `outputs/G948/RESULT.md`;
- `outputs/G672/RESULT.md`.

Relevant frozen hashes read during the audit:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
79714913072ef12a46491e3554c00bb72c32623c102e950876cfa1efd24e78da  tasks/G1004.md
3443b1b73ba597fa6dd467b9b5c0309221291067c2dae86d1a9ea881af335f14  outputs/G1004/RESULT.md
e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450  outputs/G948/RESULT.md
60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966  outputs/G672/RESULT.md
```

No new external theorem is used positively in G1060. The audited tail estimate is elementary once the frozen G948/G672 physical envelope is granted, so there is no new literature correction/withdrawal dependency.

The Goldbach target remains one fixed sufficiently large adversarial even integer throughout. The H4 physical row target `c` may vary with the already-existing outer physical state, but the argument below is rowwise and uniform under the frozen polynomial bound `|c|<=N^{C_c}`; summing the physical outer family is already included in G948's restored envelope. No average over Goldbach targets is introduced.

---

## 2. Exact G672 prime-layer state multiplicity

G672 defines the deterministic target-gcd state

\[
d=(E,c),\qquad e=(k,c/d),\qquad q=de,
\]

with squarefree nonzero-Möbius support and

\[
(d,e)=1,
\qquad de\mid \operatorname{rad}(c).
\]

For a prime state

\[
q=de=p,
\]

the coprime positive integer factorizations are exactly

\[
(d,e)=(p,1),\qquad(d,e)=(1,p).
\]

Additional physical selectors may delete one or both possibilities, but cannot create another assignment. Therefore, for each fixed target prime divisor `p|c`, the legal prime layer has multiplicity at most two.

This is an exact algebraic statement; no asymptotic estimate and no sign cancellation is involved.

Consequently, for any threshold `P>=2`,

\[
\boxed{
\sum_{\substack{\text{legal prime states}\\q=p\ge P}}\frac1q
\le
2\sum_{\substack{p\mid c\\p\ge P}}\frac1p.
}
\tag{G1060.1}
\]

This verifies G1004's factor `2` and rules out the main possible multiplicity failure.

---

## 3. Exact count of large target prime divisors

Let

\[
r_P(c):=\#\{p:p\mid c,\ p\text{ prime},\ p\ge P\}.
\]

These primes are distinct. Hence

\[
P^{r_P(c)}
\le
\prod_{\substack{p\mid c\\p\ge P}}p
\le
\operatorname{rad}(|c|)
\le
|c|.
\]

Therefore

\[
\boxed{
r_P(c)\le \frac{\log|c|}{\log P}.}
\tag{G1060.2}
\]

Also `1/p<=1/P` on this range, so

\[
\sum_{\substack{p\mid c\\p\ge P}}\frac1p
\le
\frac{r_P(c)}P
\le
\frac{\log|c|}{P\log P}.
\tag{G1060.3}
\]

Combining (G1060.1) and (G1060.3),

\[
\boxed{
\sum_{\substack{\text{legal prime states}\\q=p\ge P}}\frac1q
\le
\frac{2\log|c|}{P\log P}.
}
\tag{G1060.4}
\]

Under the frozen H4 polynomial target bound

\[
|c|\le N^{C_c},
\qquad L:=\log N,
\]

this becomes

\[
\boxed{
\sum_{\substack{\text{legal prime states}\\q=p\ge P}}\frac1q
\le
\frac{2C_cL}{P\log P}.
}
\tag{G1060.5}
\]

The argument is valid whether or not `c` is squarefree. Repeated powers of a prime in `c` do not create repeated prime assignment states because G672's `d,e` are squarefree on the maintained support.

**Audit status:** PASS.

---

## 4. Fixed-log restoration is already paid by G948

G948's restored positive envelope states that, after choosing the legal material-frequency/localizer budgets for the requested final precision, there is a fixed exponent `C_phys` such that every target-state subfamily `Q` satisfies

\[
\boxed{
|\mathcal H(\mathcal Q)|
\ll
XYL^{C_{\rm phys}}
\sum_{(d,e)\in\mathcal Q}\frac1{de}
+O_A(XYL^{-A}).
}
\tag{G1060.6}
\]

The role of G672 is crucial: `1/(de)` is the preserved physical state mass. Restoration is not performed using a raw divisor count such as `tau(c)`, `3^{omega(c)}`, or a generic `N^{o(1)}` multiplicity. G672 explicitly restores target-gcd states by reciprocal mass and pays only fixed logarithms.

The exponent `C_phys` in G948 already includes the fixed costs from the maintained:

- factor/tensor/localizer restoration;
- material Fourier-band budget;
- physical outer one-count;
- logarithmic coefficient such as `log(e k_2)`;
- other legal smooth seminorm losses.

Therefore G1004 does **not** need to restore an additional hidden copy of the prime-state count after inserting (G1060.4). In particular, multiplying (G1060.4) by another divisor-family cardinality would double-count a restoration already contained in (G1060.6).

**Audit status:** PASS.

---

## 5. Polylogarithmic prime-tail estimate

Apply (G1060.6) to the exact arithmetic subfamily

\[
\mathcal Q_P
:=
\{(d,e)\text{ legal}:de=p\text{ prime},\ p\ge P\}.
\]

Using (G1060.5),

\[
|\mathcal H(\mathcal Q_P)|
\ll
XYL^{C_{\rm phys}}
\frac{2C_cL}{P\log P}
+O_A(XYL^{-A}).
\tag{G1060.7}
\]

Now choose

\[
P=L^B.
\]

Then

\[
\log P=B\log L,
\]

and the first term in (G1060.7) is

\[
\ll_{B,C_c}
XY\frac{L^{C_{\rm phys}+1-B}}{\log L}.
\tag{G1060.8}
\]

Hence, after the requested precision `A` and the corresponding fixed restoration budget `C_phys=C_phys(A)` have been fixed, any fixed choice satisfying for example

\[
\boxed{B_A>A+C_{\rm phys}(A)+3}
\tag{G1060.9}
\]

gives

\[
\boxed{
\mathcal H_{q=p\ge L^{B_A}}
=O_A(XYL^{-A}).
}
\tag{G1060.10}
\]

G1004's `+3` reserve is more than sufficient for the displayed estimate.

No sign is spent: the estimate uses the positive absolute envelope (G1060.6) after restricting to the prime tail. Therefore all surviving Möbius/Walsh/kappa/root-number signs remain untouched on the complementary small-prime collar.

**Audit status:** PASS.

---

## 6. Boundary-state audit

The hard-cell boundary issue is essential for the **small-prime transfer commutator**, but it is not an obstruction to the **large-prime tail deletion**.

G1004's tail proof does not form

\[
\mathcal A_\omega-\mathcal A_{T_p\omega}
\]

and does not assume that both transfer assignments are physically present. Instead it selects the complete physical subfamily by the exact arithmetic condition

\[
q=de=p\ge P
\]

and applies the absolute G948 majorant to every populated state. Thus:

1. if both `(p,1)` and `(1,p)` occur, both are counted, producing the factor at most `2`;
2. if only one occurs because of a parent-support or localizer boundary, it is counted once and is still majorized;
3. if neither occurs, there is no contribution;
4. zero extension or transfer saturation is unnecessary for this deletion;
5. internal factor-cell overlaps and parent physical boundary pieces are already part of the fixed-log restoration encoded in `C_phys`.

Therefore there is no missing boundary correction term in (G1060.10).

This sharply separates two claims in G1004:

- **large-prime tail:** absolute state-mass deletion — audited PASS;
- **small-prime collar:** signed transfer commutator including boundary states — remains OPEN.

---

## 7. Quantifier guardrail

The phrase “`p >= (log N)^B` is arbitrary-log negligible” has two possible readings.

### Correct reading — proved

\[
\boxed{
\forall A>0\ \exists B_A>0:
\quad
\mathcal H_{q=p\ge L^{B_A}}
=O_A(XYL^{-A}).
}
\tag{G1060.11}
\]

This is exactly G1004's Section 9 formulation and is sufficient to shrink the live prime-transfer problem to a polylogarithmic collar at any prescribed final logarithmic accuracy.

### Incorrect stronger reading — not proved

\[
\boxed{
\exists B>0\ \forall A>0:
\quad
\mathcal H_{q=p\ge L^B}
=O_A(XYL^{-A}).
}
\tag{G1060.12}
\]

For fixed `B`, the audited positive envelope only gives the explicit scale

\[
\ll XY\frac{L^{C_{\rm phys}+1-B}}{\log L},
\]

with a fixed power saving determined by `B` and the restoration exponent. It does not yield arbitrary powers of `L^{-1}` from the same fixed cutoff.

Accordingly the mathematical theorem is PASS, but any parent-facing shorthand must preserve the dependence `B=B_A`.

---

## 8. Fixed-target / row-target guardrail

The argument is pointwise and does not average the Goldbach target.

At a given physical row, apply (G1060.4) to that row's exact nonzero integer target `c`. The frozen H4 architecture supplies a uniform polynomial bound

\[
|c|\le N^{C_c}
\]

with fixed `C_c`. Therefore (G1060.5) is uniform over the physical outer one-count family. One may then restore that family exactly as already authorized by G948/G672.

No union of all prime divisors from all row targets is taken before the rowwise estimate. Such a union would be an unnecessary and potentially much larger object. The legal proof is rowwise uniformity followed by the existing physical one-count restoration.

**Audit status:** PASS.

---

## 9. What survives after the audit

For each requested final precision, G1004 legitimately narrows the prime layer from G948's subpower range

\[
p<\exp(D_A(\log\log N)^2)
\]

to a polylogarithmic range

\[
\boxed{p<L^{B_A}.}
\]

The surviving collar still includes `p=2`. No reciprocal-state-mass argument can delete that state, since its mass is `1/2` up to the two assignment choices. The fixed displacement `2\log 2` in the ratio coordinate also does not shrink with `N`.

Thus G1060 validates only the tail reduction. It does not promote G1004's requested commutator theorem to proved status.

The minimal remaining prime theorem is still the G1004 successor:

> For `p|c` with `p<L^{B_A}`, control the complete zero-extended physical coefficient-transport commutator plus the explicit `log p` defect at one fixed adversarial target, retaining every actual one-count, support/localizer, Möbius, kappa/root-number and integrated Fourier coefficient until the legal cancellation step.

No frozen theorem read in G1060 supplies this estimate.

---

## 10. Claim ledger

| Claim audited | G1060 verdict |
|---|---|
| prime `q=p` has at most two `(d,e)` assignments | **PASS / exact** |
| repeated prime powers in `c` create extra prime assignments | **NO** |
| `#\{p|c:p>=P\} <= log|c|/log P` | **PASS / exact** |
| prime reciprocal mass `<=2 log|c|/(P log P)` | **PASS / exact** |
| G672 reciprocal `1/(de)` is the correct restoration mass | **PASS / frozen input** |
| G948 `C_phys` already pays fixed-log physical restoration | **PASS / frozen input** |
| an extra raw divisor multiplicity must be multiplied afterwards | **NO** |
| transfer-boundary states invalidate the prime-tail deletion | **NO** |
| large-prime deletion spends `mu(e)` or another physical sign | **NO** |
| for each `A`, some fixed `B_A` gives `p>=L^{B_A}` arbitrary-log deletion | **PASS** |
| one fixed `B` works simultaneously for every requested `A` | **NOT PROVED; wording must not imply this** |
| surviving `p<L^{B_A}` commutator | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G1060 hostile audit of G1004 prime-tail deletion: PASS with quantifier guardrail.** G672's exact prime target-gcd layer has at most the two assignments `(p,1)` and `(1,p)`, and its true physical restoration mass is `1/(de)`. Hence for any `P>=2`, the complete prime-state reciprocal mass is at most `2 sum_{p|c,p>=P}1/p <= 2 log|c|/(P log P)`. G948's already-restored positive envelope multiplies this by only `XY(log N)^{C_phys}`; no extra divisor multiplicity, physical sign, or transfer pairing is needed. With `|c|<=N^{C_c}` and `P=(log N)^{B_A}`, choosing `B_A>A+C_phys(A)+3` yields `O_A(XY(log N)^{-A})`. Boundary/unmatched transfer states are harmless because this is an absolute subfamily deletion, not a commutator pairing. The theorem is therefore valid in the form `for every A there exists B_A`. Do not strengthen the wording to one fixed B giving every logarithmic order. The complementary collar `p<(log N)^{B_A}`, including `p=2`, remains open and still requires the G1004 fixed-target physical transfer theorem. Goldbach remains open.

\[
\boxed{\textbf{G1060: G1004 Section 9 survives hostile audit.}}
\]
