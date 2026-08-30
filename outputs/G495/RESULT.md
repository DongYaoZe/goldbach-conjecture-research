# G495 RESULT — G475 and G477 are transverse projector energies, not equivalent M2 targets

Date: 2026-08-30  
Durable child: `goldbach-g495-260830`

## Verdict

**Exact common-template reduction + two exact dimensional reductions + non-equivalence certificate. No M2 deletion. Goldbach remains OPEN.**

G475 and G477 do come from the same primitive M2 single-copy reciprocal kernel, and both become centered/fiber energies after an orthogonality projector. But they project in **transverse directions**:

- **G475 duplicates the long Möbius variable `d` while freezing the M2 tuple `(h,p_1,p_2)`** and projects the two `d` copies to the same residue modulo one `P`-sized prime factor;
- **G477 freezes the `Q`-sized modulus and duplicates the M2 tuple** and projects the two tuples to the same multiplicative ratio modulo that modulus.

There is therefore no exact transform from one final correlation into the other which preserves all polynomial families. Rotating the G477 projection into G475 releases an additional progression family of length

\[
\boxed{L=Q/P=N^{(1-\beta)/2}},
\]

whereas rotating G475 into G477 releases the ratio-collision occupancy family of power size

\[
\boxed{H^2=N^{2\beta-1}}.
\]

Both are genuine fixed powers throughout

\[
\frac47<\beta<\frac7{12}.
\]

Thus **the targets are related but not equivalent in the sense demanded by the task**.

Two exact lower-dimensional formulations are nevertheless useful:

1. G475's pair `(q,r)` with `d_2-d_1=qr` can be replaced by the single difference
   \[
   \Delta=d_2-d_1,
   \]
   because `P^2\gg Q`; a nonzero `|\Delta|\ll Q` contains at most one prime factor `q\asymp P`. This removes one explicit variable exactly, but the new shift family still has cardinality `\asymp Q`, so there is **no power saving in family size**.

2. G477's six arithmetic variables can be grouped exactly by
   \[
   x=hp_1,
   \]
   since `H\ll P` makes the representation `x=hp` unique on the M2 boxes. The centered collision becomes a weighted **four-variable product-congruence energy**
   \[
   x_1y_1\equiv x_2y_2\pmod D,
   \]
   with lengths
   \[
   X=HP=N^{3\beta/2-1/2},\qquad Y=P=N^{\beta/2}.
   \]
   Its integer shift range remains exactly
   \[
   |k|\ll H^2.
   \]

The second reduction matches the *shape* of classical product-congruence theorems. However the audited Ayyad–Cochrane–Zheng square-root error at the relaxed interval lengths is

\[
\sqrt{X^2P^2}=XP=QH^2,
\]

which is precisely the G477 self-diagonal/critical centered scale. It gives **no fixed power beyond the Route194 wall even in the optimistic interval model**, and the actual `x=hp` and prime-supported coefficients are more structured than the theorem's literal box indicator.

So G495 yields a cleaner four-variable theorem target, but no known audited theorem closes it.

---

## 1. Common primitive M2 kernel

On the primitive `m=1` face of Route201/G463 write one M2 tuple as

\[
y=(h,p_1,p_2),\qquad u(y)=p_1p_2.
\]

At fixed power

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P=N^{\beta/2},\qquad
P^2=QH.
\tag{495.1}
\]

Suppressing only inherited smooth localizers, the physical single-copy kernel is

\[
\boxed{
K(d,y)
=\mu(d)A(y)e_d\!\left(Nh\overline{p_1p_2}\right),
\qquad d\asymp Q.
}
\tag{495.2}
\]

G463 proves that this is an exact face of the primitive Gauss/divisor-projector coordinate system. No target averaging occurs.

The unrestricted two-copy Gram kernel would be

\[
K(d_1,y_1)\overline{K(d_2,y_2)}.
\tag{495.3}
\]

G475 and G477 are obtained by imposing different orthogonality projectors on (495.3). This is the precise sense in which they have a common ancestor.

---

## 2. A common centered fiber-energy template

Let `F:X->G` be a residue map to a finite group and let `c_x` be complex coefficients. Define the fiber sums

\[
R(g)=\sum_{F(x)=g}c_x.
\]

Then the centered energy is

\[
\boxed{
\mathcal E_F(c)
=\sum_{g\in G}|R(g)-\overline R|^2,
}
\tag{495.4}
\]

with the appropriate uniform mean. Expanding gives a two-copy correlation with the projector `1_{F(x_1)=F(x_2)}` minus the uniform baseline; Fourier/character orthogonality gives the dual positive moment.

Both G475 and G477 fit (495.4), but with different domains, different groups, different coefficients, and different frozen variables.

### G475 projector

For fixed `(p,q,h)` after reciprocity, take

\[
X=\{d\asymp Q\},\qquad
F_q(d)=d\pmod q,
\]

and

\[
c_d=\mu(d)w(d)e_p(A\bar q\bar d),\qquad A=-Nh.
\tag{495.5}
\]

The uncentered G475 energy is

\[
\mathcal V_{p,q,A}=\sum_{b\bmod q}|R_b|^2.
\tag{495.6}
\]

Its centered version differs only by the explicit additive zero frequency:

\[
\boxed{
\mathcal V^\circ_{p,q,A}
=\mathcal V_{p,q,A}
-\frac1q\left|\sum_d c_d\right|^2
=\frac1q\sum_{k\ne0\ (q)}
\left|\sum_d c_de_q(kd)\right|^2.
}
\tag{495.7}
\]

G475 already proves that the zero mode is power-negligible, so the centering does not alter the live obstruction.

### G477 projector

For a fixed prime primitive modulus `D\asymp Q`, let

\[
Y=\{(h,p_1,p_2)\},\qquad
F_D(h,p_1,p_2)=h\overline{p_1p_2}\pmod D.
\tag{495.8}
\]

Put

\[
\rho_D(t)=\sum_{F_D(y)=t}A(y),
\qquad T=\sum_yA(y).
\]

Then G477's collision count is exactly

\[
D_D=\sum_{t\ne0}|\rho_D(t)|^2
\tag{495.9}
\]

and its centered arithmetic energy is

\[
\boxed{
D_D-\frac{|T|^2}{D-1}
=\sum_{t\ne0}
\left|\rho_D(t)-\frac{T}{D-1}\right|^2.
}
\tag{495.10}
\]

Multiplying by `D` gives G477's exact centered variance `\mathcal V_D`.

Thus the true common object is **not one shared shifted correlation**. It is the abstract centered fiber-projector operation (495.4).

---

## 3. Exact G475 dimensional reduction: `(q,r)` collapses to one difference

G475's off-diagonal is

\[
d_2=d_1+qr,
\qquad q\asymp P,
\qquad |r|\ll L,
\qquad
L=Q/P.
\tag{495.11}
\]

The exact reciprocal difference is

\[
\boxed{
A\bar q(\bar d_1-\bar d_2)
\equiv
Ar\overline{d_1d_2}\pmod p.
}
\tag{495.12}
\]

Now use

\[
P^2=QH.
\]

On every compact M2 strip, `H=N^{\beta-1/2}` is a fixed positive power. Hence

\[
P^2\gg Q.
\tag{495.13}
\]

If `0<|\Delta|\ll Q` had two distinct prime divisors `q_1,q_2\asymp P`, then

\[
|\Delta|\ge q_1q_2\asymp P^2\gg Q,
\]

which is impossible for large `N` after the dyadic constants are fixed. Therefore every legal nonzero difference

\[
\Delta=d_2-d_1=qr
\tag{495.14}
\]

contains **at most one** admissible `P`-sized prime `q`. On the G475 support it contains exactly one, so

\[
\boxed{
q=q(\Delta),\qquad r=\Delta/q(\Delta)
}
\tag{495.15}
\]

are recovered from `\Delta`.

Consequently the complete off-diagonal may be rewritten exactly as a four-variable structured sum of the schematic form

\[
\boxed{
\sum_{d\asymp Q}
\sum_{\substack{\Delta\ne0,\ |\Delta|\ll Q\\
\Delta=q(\Delta)r(\Delta)}}
\mu(d)\mu(d+\Delta)
\sum_{p\asymp P}
\sum_{h\asymp H}
W\,
 e_p\!\left(
-Nh\,r(\Delta)\overline{d(d+\Delta)}
\right).
}
\tag{495.16}
\]

The explicit `(q,r)` pair has disappeared.

### Why this is not a shorter family

The original pair count is

\[
\#\{q\}\cdot\#\{r\}
=N^{o(1)}P\cdot L
=Q\,N^{o(1)}.
\tag{495.17}
\]

The injective map `(q,r)->\Delta` lands in an interval of length `\asymp Q`. Hence this is a coordinate compression, **not a cardinality saving**.

One may further put

\[
s=h\,r(\Delta).
\tag{495.18}
\]

On a dyadic `r\asymp R`, `s` has scale `HR\le HL=P`; since `r` is already recovered from `\Delta`, `h=s/r` is recovered as well. This is again exact, but it replaces the short `h` family by a structured divisibility family rather than producing a genuinely shorter independent variable.

So the best exact G475 reduction found here is (495.16). It still carries two Möbius signs and a `Q`-scale shift family.

---

## 4. Exact G477 dimensional reduction: six arithmetic variables become four

G477's centered collision uses

\[
h_1r_1r_2\equiv h_2p_1p_2\pmod D.
\tag{495.19}
\]

Group

\[
x=hp_1,
\qquad y=p_2.
\tag{495.20}
\]

This is lossless on the legal M2 boxes. Indeed

\[
H\ll P
\tag{495.21}
\]

by a fixed power. If

\[
hp=h'p'
\]

with primes `p,p'\asymp P` and `h,h'\asymp H`, then if `p\ne p'`, the prime `p` divides `h'`, impossible since `h'<p`. Hence

\[
\boxed{hp=h'p'\Longrightarrow h=h',\ p=p'.}
\tag{495.22}
\]

Define

\[
\alpha(x)
:=\sum_{hp_1=x}a_hb_1(p_1),
\qquad
\gamma(y):=b_2(y).
\tag{495.23}
\]

The sum in (495.23) contains at most one term. Therefore G477's full collision sum becomes exactly

\[
\boxed{
D_D=
\sum_{\substack{x_1,x_2\asymp X\\y_1,y_2\asymp P\\
x_1y_1\equiv x_2y_2\ (D)}}
\alpha(x_1)\overline{\alpha(x_2)}
\gamma(y_1)\overline{\gamma(y_2)},
}
\tag{495.24}
\]

where

\[
\boxed{
X=HP=N^{3\beta/2-1/2}.
}
\tag{495.25}
\]

The exact centered target is

\[
\boxed{
D_D-\frac{|T|^2}{D-1}.
}
\tag{495.26}
\]

The congruence is equivalently

\[
x_1y_1-x_2y_2=kD.
\tag{495.27}
\]

Since

\[
XP=HP^2=QH^2,
\]

its shift family satisfies exactly at power scale

\[
\boxed{|k|\ll H^2.}
\tag{495.28}
\]

Thus G477 really does admit a lower-dimensional four-variable formulation with the same short shift family.

Useful endpoint scales are

\[
\begin{array}{c|c|c|c}
\beta & L & H^2 & X=HP\\ \hline
4/7 & N^{3/14} & N^{1/7} & N^{5/14}\\
7/12 & N^{5/24} & N^{1/6} & N^{3/8}.
\end{array}
\tag{495.29}
\]

---

## 5. Exact cross-direction audit: why there is no equivalence

The two energies are transverse slices of (495.3).

### G477 -> G475 costs the `L` progression family

G477 keeps the long modulus copy on the diagonal:

\[
d_1=d_2=D.
\]

G475 instead permits

\[
d_2=d_1+qr,
\qquad |r|\ll L.
\]

For fixed `q` and `d_1`, this releases `L=N^{(1-\beta)/2}` possible progression partners. Therefore a putative transform from the G477 collision into the G475 energy which simply “unfreezes” `d_2` loses the polynomial family

\[
\boxed{L=N^{(1-\beta)/2}}.
\tag{495.30}
\]

Its exponent ranges from `5/24` at the upper M2 endpoint to `3/14` at the lower endpoint.

### G475 -> G477 costs the `H^2` ratio-collision family

G475's energy freezes the arithmetic M2 tuple on the two copies:

\[
y_1=y_2=(h,p_1,p_2).
\]

G477 releases `y_2` subject only to one ratio congruence modulo `D`. The number of single M2 tuples is

\[
\#Y\asymp HP^2=QH^2.
\tag{495.31}
\]

There are `\asymp Q` ratio classes. Hence the uniform collision occupancy per fixed tuple has power size

\[
\boxed{
\#Y/Q=H^2=N^{2\beta-1}.
}
\tag{495.32}
\]

This is precisely the `H^2` excess of G477's raw uniform collision baseline over its self-diagonal, already visible in G477's exact centering identity.

Thus a transform which releases the G475 tuple diagonal into the G477 ratio fiber pays a polynomial `H^2` family.

### The losses are genuinely different

Throughout M2,

\[
H^2<L
\]

because `\beta<3/5`, and

\[
\boxed{
\frac{L}{H^2}
=N^{(3-5\beta)/2},
}
\tag{495.33}
\]

whose exponent runs from `1/14` to `1/24` across the strip.

Their product satisfies the useful scale identity

\[
\boxed{LH^2=HP=X.}
\tag{495.34}
\]

These polynomial factors are exactly why the word **equivalent** would be false.

---

## 6. A second non-equivalence: the fixed target behaves differently

G475's off-diagonal retains the adversarial Goldbach target explicitly:

\[
e_p\!\left(-Nh r\overline{d(d+qr)}\right).
\tag{495.35}
\]

By contrast, G477 proves that the factor `N` cancels **exactly** after the positive character/Gauss second moment; its collision condition is simply

\[
h_1u_2\equiv h_2u_1\pmod D.
\tag{495.36}
\]

Therefore passage from the original signed kernel to the G477 positive collision loses the target phase information. No reverse transform can reconstruct (495.35) from (495.36) without reintroducing an additional Fourier/Gauss variable.

This is an information-theoretic structural difference independent of the family-count obstruction above.

---

## 7. The two “diagonal-sized” statements do not have the same strength

G475's desired estimate is

\[
\mathcal V_{p,q,A}\ll QN^{o(1)}.
\tag{495.37}
\]

This is diagonal size, and G475 proves that it would already close the primitive M2 face. The restored ratio is

\[
H\sqrt{P/Q}
=N^{(5\beta-3)/4},
\]

with worst margin

\[
\boxed{N^{-1/48}}
\tag{495.38}
\]

at `\beta=7/12`.

G477 is different. The principal/uniform `H^2` occupancy background has already been subtracted exactly. A residual variance merely of self-diagonal order is still the Route194 **critical** scale. G477 needs a fixed power *below* that centered self-diagonal scale, for example

\[
\sum_{D\sim Q}\mathcal V_D
\ll Q^3H^2N^{-2\eta}.
\tag{495.39}
\]

So even the phrase “prove diagonal-sized energy” means different things in the two coordinates.

---

## 8. Known-theorem audit for the four-variable G477 reduction

The reduction (495.24) is close in shape to the classical multiplicative-energy congruence

\[
x_1y_1\equiv x_2y_2\pmod D.
\tag{495.40}
\]

Ayyad–Cochrane–Zheng, *The congruence `x_1x_2\equiv x_3x_4 (mod p)`, the equation `x_1x_2=x_3x_4` and mean values of character sums*, J. Number Theory 59 (1996), Theorem 1, prove for a four-dimensional interval box away from the coordinate planes

\[
\#\{x_1x_2\equiv x_3x_4\pmod p\}
=rac{|B|}{p}
+O\!\left(|B|^{1/2}\log^2 p\right).
\tag{495.41}
\]

If one **optimistically** substitutes the relaxed G477 box lengths

\[
X,X,P,P,
\]

then the theorem's error has scale

\[
\boxed{
(X^2P^2)^{1/2}=XP=QH^2.
}
\tag{495.42}
\]

But `QH^2` is exactly the self-diagonal centered collision scale before G477's outer factor `D`. After the `D\asymp Q` factor and `Q` modulus family, this gives

\[
Q^3H^2N^{o(1)},
\]

which is the **critical** right side of (495.39) with `\eta=0`.

Thus even this square-root product-congruence error has no fixed-power room.

Moreover (495.41) is not literally a theorem for (495.24):

- `\alpha(x)` is supported on the multiplicative set `x=hp`, not a full interval;
- `\gamma(y)` is prime-supported;
- coefficients are smooth/complex, and G477 requires exact centered signs rather than a positive box count.

Broadening these supports by positivity would destroy the centered cancellation one is trying to prove. Hence ACZ is a useful scale benchmark, not a closure theorem.

The general-modulus product-congruence variants audited in the same literature retain the same square-root-box scale up to divisor/subpower factors on near-primitive moduli, so they likewise do not provide the fixed `N^{-\eta}` demanded by G477.

---

## 9. What theorem should now be sought?

The cleanest reduced successor is not an assertion that G475 and G477 are equivalent. It is the following G477-side weighted product-dispersion theorem.

### Reduced centered M2 product-energy target

Let `D\asymp Q=N^{1/2}` be prime (or near-primitive after the already-certified conductor bookkeeping),

\[
X=HP,\qquad Y=P,\qquad P^2=QH,
\]

and let `\alpha` be the injectively generated coefficient from `x=hp_1`, while `\gamma` is the prime coefficient on `p_2`. Define

\[
\mathfrak D_D
=
\sum_{x_1y_1\equiv x_2y_2\ (D)}
\alpha(x_1)\overline{\alpha(x_2)}
\gamma(y_1)\overline{\gamma(y_2)}
-rac{|T|^2}{D-1}.
\tag{495.43}
\]

A sufficient theorem is, for some fixed `\eta>0`,

\[
\boxed{
\sum_{D\sim Q}D\,\mathfrak D_D
\ll Q^3H^2N^{-2\eta}.
}
\tag{495.44}
\]

Equivalently, using the integer equation,

\[
x_1y_1-x_2y_2=kD,
\qquad |k|\ll H^2,
\tag{495.45}
\]

one needs a **centered weighted short-shift product-difference theorem** at the structured lengths `(X,P)`.

This formulation has only four arithmetic variables plus the modulus, retains the exact short `H^2` shift family, and no longer displays two semiprime factorizations separately. It is the best genuine dimensional reduction found by G495.

For G475, the best reduced statement remains the two-Möbius `Q`-difference family (495.16); no comparable family shortening occurs.

---

## 10. Finite and exact guardrails

The task-local structural checker verified:

1. the G475 reciprocal-difference identity (495.12) on 1,688 finite coprime tuples;
2. injectivity of `(q,r)->\Delta` in a toy regime satisfying the exact `P^2>\Delta` mechanism;
3. uniqueness of `x=hp` when `p>h`;
4. exact equality of the original six-variable G477 weighted collision and the grouped four-variable product energy;
5. the exact centered fiber identity (495.10);
6. the scale identities
   \[
   PL=Q,\qquad HL=P,\qquad LH^2=HP,
   \]
   and all endpoint exponents in (495.29);
7. the ACZ benchmark identity
   \[
   \sqrt{X^2P^2}=XP=QH^2.
   \]

These checks verify algebra and exponents only. They do not prove an asymptotic theorem or Goldbach.

---

## 11. Claim classification

| Statement | Status |
|---|---|
| G475/G477 descend from the same primitive single-copy M2 kernel | **proved structural identification from G463/G475/G477** |
| both are instances of centered fiber/projector energy | **proved_lemma** |
| they are exact transforms of one another with no family loss | **REFUTED** |
| G477 -> G475 release costs a polynomial `L` family | **proved family-count obstruction** |
| G475 -> G477 release costs a polynomial `H^2` family | **proved power-scale obstruction** |
| G475 `(q,r)` collapses injectively to `Delta=qr` | **proved_lemma on compact M2 strips** |
| that collapse shortens the family by a power | **NO** |
| G477 six variables reduce exactly to four via `x=hp` | **proved_lemma / finite_verified** |
| G477 shift range after grouping remains `H^2` | **proved_lemma** |
| ACZ Theorem 1 literally proves the weighted prime-supported target | **NO** |
| ACZ square-root error has enough power even in relaxed interval model | **NO; exactly critical** |
| current audited theorem closes reduced G475 or G477 target | **NO / OPEN theorem interface** |
| M2 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## Parent-facing reusable statement

> **G495 transverse-projector lemma.**  
> On the primitive balanced M2 face, G475 and G477 are two transverse centered Gram projections of the same single-copy reciprocal kernel. G475 freezes `(h,p_1,p_2)` and measures residue energy of two Möbius `d` copies; G477 freezes the `Q`-modulus and measures multiplicative-ratio energy of two M2 tuples. They are not equivalent: rotating one projection to the other releases respectively the polynomial families `L=Q/P` and `H^2`. Exact dimensional reductions exist separately. In G475, `(q,r)` is injectively encoded by `Delta=qr`, but this still leaves a `Q`-sized shift family. In G477, injectivity of `hp` reduces the six-variable collision exactly to centered weighted four-variable product energy `x_1y_1≡x_2y_2 (mod D)` with lengths `X=HP`, `Y=P` and shift `|k|<=H^2`. Classical square-root product-congruence error at these lengths is exactly the critical `QH^2` scale, so a genuinely sub-square-root/structured centered gain is still required.

## Goldbach

**OPEN.** G495 supplies exact dimensional reductions and prevents a false equivalence claim, but proves no fixed-power M2 cancellation and no Goldbach theorem.
