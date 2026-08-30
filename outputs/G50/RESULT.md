# G50 RESULT — hostile audit of Route020's `nu=1/5` semiprime mismatch

## Executive verdict

**Verdict: Route020 survives in its intended Goldbach-large-residue setting, but requires two repairs.**

1. Its three advertised separated-slot inequalities are correct for a Goldbach-sized residue, and after checking Lichtman's omitted fourth MainProp condition they remain valid.
2. Its slot enumeration is incomplete: a semiprime `pr` can be placed wholly in one of the three slots, leaving *two* trivial slots. All three omitted bundled cases are even smaller and do not rescue `T>1/2`.
3. Its boxed standalone claim that “Lichtman MainProp admits no direct two-prime modulus box `T>1/2`” is too broad unless the preceding **large-residue** premise is carried into the statement. At `nu=1/5`, `theta=7/32`, the exact zero-slack threshold is

\[
\boxed{\rho\ge \frac{16}{35}},
\]

where `|a|=x^{rho+o(1)}` is the residue scale. For fixed/small residue `rho=0`, a direct Q1-Q2 semiprime box can satisfy all four source size inequalities with `T>1/2`; an explicit strict-epsilon example is given below.

Therefore the strongest safe result is:

> **Repaired G50 mismatch theorem.** In Lichtman's existing MainProp/WellFactorable architecture, at convolution length `x^{1/5}` and residue exponent `rho>=16/35`—in particular the Goldbach case `rho=1`—no literal integer placement of a direct semiprime modulus `q=pr\asymp x^T` among the three modulus slots satisfies the MainProp size conditions when `T>1/2`. This is a theorem-hypothesis mismatch for that direct black-box transfer, not an impossibility theorem for other decompositions or dispersion methods.

This preserves the useful Route019 consequence: the naive direct insertion of its dangerous Goldbach semiprime layer into Lichtman's present large-residue machinery is blocked. It does **not** prove that the semiprime layer is analytically untreatable by a different method.

---

## 1. Primary-source statement and notation

Primary source audited directly from the recovered TeX:

`literature/lichtman_2309.08522_source.tar` → `primesAPGold2.tex`, Proposition `proposition:MainProp` (“Well-factorable estimate for convolutions”).

Lichtman's source uses `N` for one convolution length and has `NM\asymp x`. The Goldbach project also uses `N` for the target even integer, so here I rename the source convolution length to `L`.

The exact MainProp size hypotheses are

\[
Q_1<\frac{L}{x^\epsilon},                                      \tag{MP1}
\]
\[
L^2Q_2Q_3^2<x^{1-8\epsilon},                                  \tag{MP2}
\]
\[
|a|^\theta LQ_1Q_2^5Q_3^2<x^{2-15\epsilon},                  \tag{MP3}
\]
\[
(LQ_3/Q_2)^{2\theta}LQ_1Q_2^5Q_3^2<x^{2-15\epsilon}.         \tag{MP4}
\]

The source prints `a^theta`; because the integer residue may be negative, its use in the proof is necessarily through its magnitude.

The source's WellFactorable Type-II proposition separately assumes

\[
x^\epsilon\le L\le x^{1/3+\epsilon}.                         \tag{WF-N}
\]

It parameterizes the residue range as `|a|<x^alpha`; the surrounding exposition explicitly calls fixed/small residue `alpha=0` and the Goldbach residue `a=x`, i.e. `alpha=1`. Hence `nu=1/5` and the residue exponent are independent parameters.

There is a minor source-level quantifier/typesetting awkwardness: MainProp has an `a`-dependent hypothesis and then displays a supremum over the large residue range, while the later WellFactorable proof bounds `a^theta` by `x^{alpha theta}` for a smaller residue range. The intended semantics are nevertheless clear from the stated WellFactorable theorem and its proof: one enforces MP3 over the residue range actually under consideration. The Goldbach use is the unambiguous worst-case `rho=1` use; the small-residue discussion below is under this intended restricted-residue/pointwise interpretation.

The spectral exponent is in Lichtman's normalization, with the current input used in the paper

\[
\theta=\frac7{32}.
\]

---

## 2. Independent exponent translation

Write

\[
L=x^\nu,
\qquad
Q_1=x^{u_1},\quad Q_2=x^{u_2},\quad Q_3=x^{u_3},
\qquad
|a|=x^{\rho+o(1)}.
\]

Discarding only the fixed positive epsilon slack, MP1–MP4 become

\[
u_1<\nu,                                                     \tag{E1}
\]
\[
2\nu+u_2+2u_3<1,                                               \tag{E2}
\]
\[
\rho\theta+\nu+u_1+5u_2+2u_3<2,                              \tag{E3}
\]
\[
2\theta(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3<2.                   \tag{E4}
\]

The fourth condition is worth expanding explicitly:

\[
 u_1+(5-2\theta)u_2+(2+2\theta)u_3
 <2-\nu-2\theta\nu.                                           \tag{E4'}
\]

At

\[
\nu=\frac15,\qquad \theta=\frac7{32},
\]

these are

\[
u_1<\frac15,                                                \tag{F1}
\]
\[
u_2+2u_3<\frac35,                                          \tag{F2}
\]
\[
u_1+5u_2+2u_3<\frac95-\frac{7\rho}{32},                   \tag{F3}
\]
\[
u_1+\frac{73}{16}u_2+\frac{39}{16}u_3<\frac{137}{80}.     \tag{F4}
\]

For Goldbach `rho=1`, F3 has right side

\[
\frac95-\frac7{32}=\frac{253}{160},
\]

which is exactly the constant used by Route020. Thus its transcription of E1–E3 in the intended large-residue regime is correct. Route020 did not state E4, but that omission cannot create a false exclusion: E4 is another necessary MainProp hypothesis and can only reduce the feasible region.

---

## 3. The three Route020 separated-slot cases

Let `T` be the total semiprime exponent. A “direct” placement means literal positive integers `q_1q_2q_3=pr`, localized to their actual dyadic scales.

### Case A: Q2 trivial

Here `u_2=0` and `T=u_1+u_3`. F1 and F2 yield

\[
u_1<\frac15,\qquad u_3<\frac3{10},
\]

hence

\[
\boxed{T<\frac12}.
\]

With the exact epsilon losses of MP1–MP2 and `nu=1/5`, this strengthens to `T<1/2-5epsilon`.

### Case B: Q3 trivial

Here `u_3=0`, `T=u_1+u_2`, and for `rho=1`

\[
u_1<\frac15,\qquad u_1+5u_2<\frac{253}{160}.
\]

Therefore

\[
T<\frac{253}{800}+\frac45u_1
<\frac{253}{800}+\frac4{25}
=\boxed{\frac{381}{800}}<\frac12.
\]

This is exactly Route020's claimed constant.

### Case C: Q1 trivial

Here `u_1=0` and `T=u_2+u_3`. If `T>=1/2`, F2 implies

\[
T+u_3<\frac35,
\]

so `u_3<1/10` and `u_2>2/5`. Consequently `5u_2+2u_3>2`, contradicting F3, whose Goldbach right side is `253/160<2`.

Hence

\[
\boxed{T<\frac12}.
\]

Using all four inequalities, the exact zero-slack optimum in this support is actually

\[
T\le\frac{541}{1280}\approx0.42265625.
\]

**Audit result:** all three advertised separated-slot arguments are correct.

---

## 4. Route020 omitted three legitimate placements

A squarefree semiprime has only two prime factors, but that means **at most** two slots are nontrivial, not exactly two. The whole product `pr` can occupy one slot. There are three additional supports:

| placement | direct bound at `rho=1` |
|---|---:|
| `(pr,1,1)` | `T<1/5` from F1 |
| `(1,pr,1)` | `T<253/800` from F3 |
| `(1,1,pr)` | `T<3/10` from F2 |

So Route020's prose enumeration is incomplete. This is a real logical gap in the phrase “only two nontrivial modulus factors, so one slot must be trivial”; the corrected phrase is “at most two slots can be nontrivial.”

However, every omitted case lies far below `1/2`, so the Goldbach-large-residue conclusion survives.

For labelled distinct primes there are 9 literal assignments in total: 3 bundled assignments and 6 ordered separated assignments. Optimizing over each two-slot support already covers both orientations of the two prime sizes.

---

## 5. Exact all-support optimization

`outputs/G50/check_exponents.py` performs a dependency-free exact rational vertex enumeration of the zero-epsilon closure of F1–F4. Its assertions use `fractions.Fraction` only.

For Goldbach residue exponent `rho=1`:

| nontrivial slot support | exact sup T |
|---|---:|
| Q1 | `1/5` |
| Q2 | `253/800` |
| Q3 | `3/10` |
| Q1,Q2 | `381/800` |
| Q1,Q3 | `1/2` |
| Q2,Q3 | `541/1280` |

Thus every possible literal semiprime support has closure `T<=1/2`. The only equality occurs in the Q1,Q3 closure; the strict source inequalities with positive epsilon move it below `1/2`. This proves the intended Goldbach mismatch after repairing the slot enumeration.

For comparison, at fixed/small residue exponent `rho=0` the exact same calculation gives

| nontrivial slot support | exact sup T |
|---|---:|
| Q1 | `1/5` |
| Q2 | `9/25` |
| Q3 | `3/10` |
| Q1,Q2 | **`13/25`** |
| Q1,Q3 | `1/2` |
| Q2,Q3 | `239/535` |

The Q1,Q2 support reaches `0.52`. Therefore the unqualified statement “at `nu=1/5` MainProp admits no direct beyond-square-root semiprime box” is not a residue-independent theorem.

---

## 6. Sharp residue threshold in the direct geometry

For Q1,Q2 support (`u_3=0`), F1 and F3 give

\[
T=u_1+u_2
<\frac{9/5-\rho\theta}{5}+\frac45u_1
<\frac{13}{25}-\frac{7\rho}{160}.                              \tag{1}
\]

The fourth condition is nonbinding at this maximizing edge in the relevant `0<=rho<=1` range; the exact checker verifies the full four-condition polytope.

The right side of (1) is `1/2` exactly when

\[
\frac{13}{25}-\frac{7\rho}{160}=\frac12
\quad\Longleftrightarrow\quad
\boxed{\rho=\frac{16}{35}}.
\]

Therefore:

- `rho>=16/35`: every one-slot or two-slot semiprime support has `T<=1/2` in zero-slack closure; source epsilon/strictness gives no `T>1/2` box;
- `rho<16/35`: the Q1,Q2 geometry has room beyond `1/2`.

Goldbach has `rho=1`, so it is safely on the obstructed side.

---

## 7. Strict epsilon counterexample for small residue

The residue dependence is not an artifact of taking closure. Take

\[
\epsilon=\frac1{1000},\qquad
\rho=0,\qquad
\nu=\frac15,
\]

and

\[
u_1=\frac{19}{100},\qquad
u_2=\frac{63}{200},\qquad
u_3=0.
\]

Then

\[
T=u_1+u_2=\frac{101}{200}=0.505>\frac12.
\]

The four **exact source** exponent inequalities are, respectively,

\[
\frac{19}{100}<\frac{199}{1000},
\]
\[
\frac{143}{200}<\frac{124}{125},
\]
\[
\frac{393}{200}<\frac{397}{200},
\]
\[
\frac{6127}{3200}<\frac{397}{200}.
\]

So all MP1–MP4 hold strictly at this exponent box for a fixed residue such as `a=1` (under the source's intended restricted-residue/pointwise reading).

This can be made a genuine direct semiprime tensor box: put one prime in a dyadic/power box around `x^0.19`, the other around `x^0.315`, take 1-bounded prime indicators in Q1 and Q2, and concentrate the third coefficient at the integer 1. Standard prime existence in fixed multiplicative intervals supplies such primes for large `x`. Thus this is not an “artificial fractional prime splitting” construction.

Because of the source quantifier typo described in §1, this should be stated carefully: it refutes an **unqualified residue-independent reading of the MainProp factor-size geometry**, not Lichtman's large-residue supremum theorem as used for Goldbach.

---

## 8. Loophole audit

### 8.1 Can a prime be artificially split across coefficient sequences?

Not in a literal MainProp modulus factorization. The theorem evaluates `Delta(q_1q_2q_3)` with positive integer `q_i`. If `q_1q_2q_3=pr` for distinct primes, each `q_i` is a divisor of `pr`, so the only possible nontrivial values are `p`, `r`, and `pr`. A prime has no nontrivial integer split.

A separate combinatorial identity may introduce additional analytic variables, but then one is no longer making the direct black-box semiprime insertion certified by Route020.

For `p^2`, `(p,p,1)` is already a two-slot support and gives no new loophole.

### 8.2 Can one use a nontrivial integer factor other than p or r?

For squarefree `pr`, no. Unique factorization leaves only `1,p,r,pr`. The `pr` possibility was the parent's omitted bundled case and has now been checked.

### 8.3 Can an oversized slot level evade the exponent argument?

No. MainProp's sums are dyadic `q_i\sim Q_i`; after localization the `Q_i` record actual factor scales up to constants. In the upstream triply-well-factorable definition a coefficient may initially be supported on `q_i<=Q_i`, but Lichtman's proof subsequently decomposes into actual dyadic levels `Q_i'<=Q_i` before invoking MainProp.

Also MP4 is monotone in all three slot scales after expansion:

\[
(LQ_3/Q_2)^{2\theta}LQ_1Q_2^5Q_3^2
=L^{1+2\theta}Q_1Q_2^{5-2\theta}Q_3^{2+2\theta}.
\]

Since `theta=7/32`, both `5-2theta` and `2+2theta` are positive. Oversizing only worsens the inequalities.

### 8.4 Could coefficient decompositions use cancellation among several factorizations?

Possibly for a more elaborate modulus weight, but every triple contributing to the coefficient of a fixed semiprime still has product `pr` and hence one of the divisor assignments above. A generic semiprime weight may additionally fail the rank-one tensor requirement, which makes MainProp harder to apply, not easier.

For the separated prime-box weight itself there is no tensor obstruction: it is already a product of two 1-bounded coefficient sequences and a trivial third sequence. A factor `log(pr)=log p+log r` can be written as the sum of two such rank-one pieces.

### 8.5 Does choosing Q much larger than actual q help through the TWF definition?

No. This is the same localization point in a different guise. The flexibility of a triply well-factorable weight is that it can be refactored to fit **chosen support bounds** for every decomposition of the overall level. A raw semiprime support does not acquire a third nontrivial integer divisor from that definition. Once the proof passes to dyadic `Q_i'`, actual factor anatomy reappears.

### 8.6 Is `nu=1/5` unavoidable in every proof?

No. It is unavoidable only for a claim that directly imports Lichtman's **stated WellFactorable Type-II architecture**, because that proposition is quantified over every convolution length

\[
x^\epsilon\le L\le x^{1/3+\epsilon},
\]

and `L=x^{1/5}` is interior.

A different prime identity/grouping may avoid that particular component or treat it by another estimate. One could also try to move a modulus prime into a summation variable, retain cancellation across the Mobius variable highlighted by Route019, combine neighboring parity layers before taking absolute values, or prove a new two-factor large-residue dispersion theorem. G50 does not rule out any of these.

### 8.7 Coprimality

MainProp's modulus coefficient sequences are supported on `(q_i,a)=1`. Boxes sharing a prime with the Goldbach target are outside the theorem. They cannot be used as a loophole to invoke MainProp; conversely G50's mismatch certificate only concerns the admissible coprime portion and is not a stand-alone treatment of the noncoprime portion of the original Goldbach sum.

---

## 9. Is `nu=1/5` genuinely a required component of the intended direct transfer?

Yes, in the precise black-box sense relevant to Route020:

- Lichtman's WellFactorable Type-II proposition is uniform in `L` throughout `[x^epsilon,x^(1/3+epsilon)]`;
- the proof of the prime distribution theorem invokes that proposition after Heath-Brown decomposition whenever an available variable lies in this Type-II window;
- therefore a proposed direct replacement of the TWF modulus weight by the raw semiprime tensor **inside the same proposition/proof architecture** cannot simply skip `nu=1/5` and still claim the same black-box proposition.

But this does **not** establish that every possible decomposition of Route019 must produce a `nu=1/5` term. That stronger statement would require a separate structural theorem about all decompositions and is not present in Lichtman's paper. Hence Route020 is correctly classified only as a theorem-hypothesis mismatch.

---

## 10. Consequence for Route019

Route019's exact identity

\[
(\Lambda*\mu)(d)=-\mu(d)\log d
\]

turns the dangerous semiprime layer into an explicit prime-times-prime modulus component while retaining a Mobius-parity variable elsewhere. In the reflected Goldbach problem the progression residue is of the same scale as the target, so the relevant exponent is `rho=1`.

For that case, G50 confirms after repair:

\[
\boxed{
\text{At }\nu=1/5,\ \rho=1,\ \theta=7/32,
\text{ every literal direct semiprime slot assignment has }T\le1/2
}
\]

in zero-slack closure, with strict source inequalities excluding `T>1/2`.

So the simplest continuation—expand the semiprime coefficient and feed the two prime factors directly into Lichtman's existing MainProp—does not cover the dangerous beyond-square-root part of Route019.

The live analytic alternatives remain:

- exploit cancellation in the remaining Mobius variable rather than isolate the semiprime layer absolutely;
- combine adjacent parity layers before estimation;
- derive a new fixed-target two-factor/trilinear dispersion theorem with different geometry;
- use a materially different combinatorial decomposition that does not demand this MainProp component.

Nothing in G50 proves these alternatives impossible, and nothing here proves Goldbach.

---

## 11. Final classification

| claim | audit classification |
|---|---|
| exact MainProp MP1–MP4 recovered from primary TeX | **verified** |
| Route020's E1–E3 transcription for Goldbach residue | **verified** |
| fourth spectral condition omitted by Route020 | **verified omission; harmless for its exclusion** |
| `nu=1/5` lies inside the stated WellFactorable Type-II range | **verified** |
| `Q2=1` separated case forces `T<1/2` | **verified** |
| `Q3=1` separated case gives `T<381/800` at `rho=1` | **verified** |
| `Q1=1` separated case cannot have `T>=1/2` at `rho=1` | **verified** |
| parent enumerated every literal semiprime slot placement | **false; 3 bundled cases omitted** |
| omitted bundled cases rescue beyond-square-root Goldbach boxes | **false** |
| at `rho=1`, every direct semiprime placement fails for `T>1/2` | **verified theorem-hypothesis mismatch** |
| the same exclusion holds for every residue size | **false under intended restricted-residue geometry** |
| sharp zero-slack residue threshold is `rho=16/35` | **verified by exact rational optimization** |
| a strict `rho=0`, `T=.505` four-condition box exists | **verified** |
| an oversized dyadic slot can evade the geometry | **false** |
| a prime can be split into nontrivial integer MainProp slot factors | **false** |
| every possible future proof must use `nu=1/5` MainProp | **not established / false as a claimed consequence** |
| Goldbach conjecture follows | **false; remains open** |

## 12. Reproducibility

- Exact checker: `outputs/G50/check_exponents.py`
- Captured checker output: `outputs/G50/CHECK_OUTPUT.txt`
- Chronological derivation/audit: `outputs/G50/TRACE.md`
- This self-contained result: `outputs/G50/RESULT.md`

The checker uses only Python standard-library rational arithmetic and exits with `PASS: exact rational audit assertions all hold.`
