# G374 RESULT — constructive H4 short-collar complement

Date: 2026-08-30  
Durable child: `goldbach-g374-260830`  
Logical session: `s_4ff956dbcf2ae53ebedfe63f`

## Verdict

**Two new unconditional partial deletions are certified inside the Route127 derivative Type-II survivor. They strictly shrink the H4 short-collar obstruction, but they do not close H4. Goldbach remains OPEN.**

The useful new facts are:

1. Route144's long-collar Mertens mechanism extends substantially below `sqrt(R)` and beyond the exact diagonal `d|m`. In the coprime sector `(d,q)=1`, write
   \[
   g=(d,m),\qquad d=gD,\qquad m=gn.
   \]
   For any fixed `J`, every dyadic pivotal-collar block `v~V` with
   \[
   V\ge V_*:=\exp((\log\log(3N))^{5/2}),
   \qquad D\le (\log V)^J,
   \]
   is arbitrary-log negligible. This includes the genuinely new short-collar strip
   \[
   V_*\le v<\sqrt R,
   \]
   and permits nontrivial complementary modulus `D>1`.
2. For any fixed `delta>0`, the entire representation sector
   \[
   e\ge2,\qquad v\le R^{1-\delta}
   \]
   is arbitrary-log negligible inside the Route127 Type-II survivor. In particular **all pivotal prime powers `e>=2` disappear from the full short collar `v<sqrt(R)`**. The remaining short-collar pivotal core has `e=1`.

Neither result uses a Cauchy-first or positive second-moment shortcut. The first keeps the `v` sign until a primary small-modulus Möbius progression estimate is applied. The second uses an exact full-minus-Type-I identity: the complete higher-prime-power representation packet is small by reciprocal sparsity after the exact `mu*log=Lambda` reassembly, and its Route127 Type-I part is small by the already-audited all-residue maximal Möbius BV theorem.

Throughout
\[
R=\exp((\log\log(3N))^3),\qquad L=\log N,
\]
and `N` is a fixed adversarial even target.

---

## 1. Certified starting point

Route127 gives, for every fixed final saving exponent after choosing its constants with spare logarithms,
\[
\mathcal B_1(N)=\mathcal T_\partial(N)+O_A(NL^{-A}),
\tag{1}
\]
where
\[
\boxed{
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{\substack{dk+qm=N\\
d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B_\partial}}}
\mu(d)\mu(m)\log k,
}
\tag{2}
\]
with
\[
\mathcal Q_\partial=
\{q:R<q\le Q_\partial,\ P^+(q)\le R,\ \operatorname{rad}(q)>R\},
\qquad
Q_\partial=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\tag{3}
\]
The derivative has no `q=1` atom.

The exact pivotal factorization is
\[
D_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}*r_R),
\tag{4}
\]
where
\[
P_p(n)=1_{n=p^e,e\ge1},
\qquad
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1},
\tag{5}
\]
\[
r_R(z)=\mu(z)1_{P^-(z)>R}.
\tag{6}
\]
Equivalently,
\[
c_R\log=\beta_R*h_R,
\qquad
\beta_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
\tag{7}
\]
so (2) has the exact signed representation
\[
\boxed{
\sum_{p,e,v,h}(\log p)\mu(v)
\sum_{\substack{dk+p^evhm=N\\\text{Route127 Type-II gate}}}
\mu(d)\mu(m)\log k,
}
\tag{8}
\]
with `P^+(h)<=R`, `R/p<v<=R`, `(p,v)=1`, and the inherited physical `q=p^evh` restrictions.

This representation is nonunique. Any representation-level deletion must therefore either preserve the raw signs or pay an explicit absolute representation ledger. Both new lemmas below do exactly that.

---

## 2. New lemma A: poly-log complementary-modulus collar deletion

### 2.1 Exact complementary-modulus reparameterization

Work in the live coprime sector
\[
(d,q)=1,
\qquad q=p^evh.
\tag{9}
\]
For a nonzero Möbius term put
\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\tag{10}
\]
Squarefreeness implies that `g,D,n` are pairwise coprime. Moreover
\[
\boxed{\mu(d)\mu(m)=\mu(D)\mu(n).}
\tag{11}
\]
The additive equation becomes
\[
g(Dk+p^evhn)=N,
\]
so every nonempty term has
\[
\boxed{g\mid N,\qquad Dk+p^evhn=N/g.}
\tag{12}
\]
Because `(d,q)=1` and `(D,n)=1`,
\[
(D,p^ehn)=1.
\tag{13}
\]
Thus, for fixed `(p,e,h,g,n,D)`, the collar variable `v` lies in one residue class modulo the **complementary modulus** `D`:
\[
\boxed{
v\equiv (N/g)(p^ehn)^{-1}\pmod D.
}
\tag{14}
\]
The collar, dyadic block, `q<=Q_partial`, positivity of `k`, and the Route127 Type-II inequality all cut this residue class by intervals only. In particular the Type-II inequality is a lower endpoint in `v`, since on the subpower `q` range the function
\[
q^{-1/2}(\log(N/q))^{-B_\partial}
\]
is decreasing for sufficiently large `N`.

The archimedean factor
\[
\log k=\log\frac{N/g-p^ehnv}{D}
\tag{15}
\]
is monotone on the physical interval and has endpoint size plus total variation `O(L)`.

### 2.2 Primary small-modulus Möbius progression input

Murty--Vatwani, *A remark on a conjecture of Chowla*, journal p.114, records the classical estimate: for every fixed `C>0`, uniformly for
\[
D\le(\log X)^C
\]
and **all** residue classes,
\[
\sum_{\substack{u\le X\\u\equiv r\pmod D}}\mu(u)
\ll_C X\exp(-c_C\sqrt{\log X}).
\tag{16}
\]
The constant in the exponential is independent of the particular modulus in the displayed range.

The pivotal condition also has `(v,p)=1`. Since `(p,D)=1`, define
\[
M_{D,p}(r;X)=
\sum_{\substack{v\le X\\v\equiv r(D)\\p\nmid v}}\mu(v).
\]
Splitting the full progression sum according as `p|v` gives the exact recurrence
\[
M_{D,p}(r;X)
=M_D(r;X)+M_{D,p}(rp^{-1};X/p),
\tag{17}
\]
where `M_D` denotes the unrestricted Möbius progression sum. Iterate until the remaining length is at most `V^{1/2}`. If
\[
D\le(\log V)^J,
\tag{18}
\]
then on all intermediate scales `X>=V^{1/2}` the modulus remains within a fixed power of `log X`, so (16) applies with one spare exponent. Hence, uniformly for endpoints `X~V`,
\[
\boxed{
M_{D,p}(r;X)
\ll_J V e^{-c_J\sqrt{\log V}}+V^{1/2}\log V.
}
\tag{19}
\]
The same bound holds for every interval contained in a dyadic `v~V` block.

Abel summation with (15) gives
\[
\sum_{\substack{v\sim V\\v\equiv r(D)\\p\nmid v}}^{\text{all inherited interval cuts}}
\mu(v)\log k
\ll_J L V\varepsilon_J(V),
\tag{20}
\]
where
\[
\varepsilon_J(V)
:=e^{-c_J\sqrt{\log V}}+V^{-1/2}\log V.
\tag{21}
\]

### 2.3 Family-count ledger

Fix a universal threshold
\[
\boxed{V_*:=\exp((\log\log(3N))^{5/2}).}
\tag{22}
\]
Then `V_*<sqrt(R)` for all sufficiently large `N`, and for every fixed `A,J`,
\[
L(\log R)^{O_J(1)}\varepsilon_J(V_*)\ll_{A,J}L^{-A}.
\tag{23}
\]
Indeed `sqrt(log V_*)=(loglog(3N))^{5/4}`, which dominates every fixed multiple of `loglog N`.

For fixed `(p,e,h,g,V)`, positivity in (12) gives
\[
n\ll\frac{N}{g p^e h V}.
\tag{24}
\]
After using (20), **then** taking absolute values over the remaining families and summing the allowed complementary moduli `D<=(log V)^J`, the contribution is bounded by
\[
\ll_J
N L\varepsilon_J(V)
\frac{\log p}{g p^e h}(\log V)^J.
\tag{25}
\]
Now restore every outer family:
\[
\sum_{e\ge1}p^{-e}=\frac1{p-1},
\qquad
\sum_{p\le R}\frac{\log p}{p-1}\ll\log R,
\tag{26}
\]
\[
\sum_{P^+(h)\le R}\frac1h
=\prod_{\ell\le R}(1-1/\ell)^{-1}\ll\log R,
\tag{27}
\]
and, since `g|N`,
\[
\sum_{g\mid N}\frac1g\ll\log\log(3N).
\tag{28}
\]
There are `O(log R)` dyadic `V` blocks. Thus the entire coprime representation sector satisfying
\[
V\ge V_*,
\qquad
D=\frac d{(d,m)}\le(\log V)^J
\tag{29}
\]
obeys
\[
\boxed{
\mathcal T_{\partial}^{\mathrm{comp},J}(N)
\ll_J
N L(\log R)^{J+3}\log\log(3N)\,\varepsilon_J(V_*)
\ll_{A,J}NL^{-A}.
}
\tag{30}
\]

### 2.4 What is genuinely new

Route144 proved the special sector
\[
P^-(d)>R,\qquad d\mid m,\qquad v\ge\sqrt R.
\]
For an `R`-rough `d`, the complementary modulus satisfies the sharp dichotomy `D=1` or `D>R`, so Route144 only had a nontrivial `v` progression when `D=1`.

Lemma A makes two strict extensions:

- it lowers the collar threshold from `sqrt(R)` to the much smaller `V_*`, deleting the nonempty strip
  \[
  V_*\le v<\sqrt R;
  \]
- it permits every fixed poly-logarithmic complementary modulus
  \[
  1\le D\le(\log v)^J,
  \]
  so `d` need not be `R`-rough and `d|m` is no longer required.

A more parameter-sensitive version is also immediate: for each requested final exponent `A` one may replace `V_*` by `exp(C_{A,J}(loglog N)^2)` with a sufficiently large constant. The fixed threshold (22) is convenient because it works simultaneously for every fixed `A`.

---

## 3. New lemma B: higher pivotal prime powers are absent from the short collar

Fix a constant `delta>0`. Split the raw pivotal representation (8) according to
\[
e\ge2,
\qquad
v\le R^{1-\delta}.
\tag{31}
\]
The collar condition `R/p<v` forces
\[
\boxed{p>R^\delta.}
\tag{32}
\]
This makes the entire higher-prime-power packet harmonically sparse.

Let `omega_delta(q)` denote the **signed physical-q coefficient obtained by summing only the representations satisfying (31)**, while retaining the physical `q` restrictions. Nonuniqueness causes no problem because we pay the raw representation mass explicitly.

### 3.1 Reciprocal mass

Using `tau(ab)<=tau(a)tau(b)`, Mertens products, and the elementary tail of `sum log n/n^2`,
\[
\begin{aligned}
\sum_q\frac{|\omega_\delta(q)|}{q}
&\le
\left(
\sum_{p>R^\delta}\sum_{e\ge2}
\frac{\log p}{p^e}
\right)
\left(
\sum_{v\le R^{1-\delta}}\frac{|\mu(v)|}{v}
\right)
\left(
\sum_{P^+(h)\le R}\frac1h
\right)\\
&\ll_\delta
\boxed{R^{-\delta}(\log R)^3.}
\end{aligned}
\tag{33}
\]
Likewise the divisor-weighted ledger needed by Route127 is
\[
\boxed{
\sum_q\frac{|\omega_\delta(q)|\tau(q)}q
\ll_\delta R^{-\delta}(\log R)^5.
}
\tag{34}
\]

### 3.2 The complete representation packet is tiny

For a fixed physical slope `q`, set
\[
S_q(N):=
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]
Before imposing the Type-I/II gate, the `d,k` variables reassemble **exactly**:
\[
\sum_{dk=x}\mu(d)\log k=\Lambda(x).
\tag{35}
\]
Therefore
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\qquad
|S_q(N)|\le \frac{NL}{q}.
\tag{36}
\]
Taking absolute values only after this exact signed reassembly and applying (33),
\[
\boxed{
\left|
\sum_{q\in\mathcal Q_\partial}\omega_\delta(q)S_q(N)
\right|
\ll_\delta N L R^{-\delta}(\log R)^3
\ll_{A,\delta}NL^{-A}.
}
\tag{37}
\]

### 3.3 Its Route127 Type-I part is also tiny

For the same coefficient `omega_delta(q)`, rerun Route127's legal actual-modulus argument. For fixed `q`, write `d=g_0 a_0` with `g_0=(d,q)`. The final Möbius variable `m` lies in one residue class modulo the actual modulus `a_0=d/(d,q)`. Murty--Vatwani Proposition 3, journal p.115, averages the maximal Möbius progression sum over **all** residue classes and endpoints through the square-root level.

Requesting spare logarithms and then summing the physical `q` family with (34) gives
\[
\boxed{
\sum_{q\in\mathcal Q_\partial}\omega_\delta(q)
\sum_{\substack{dk+qm=N\\d/(d,q)\le M_q}}
\mu(d)\mu(m)\log k
\ll_{A,\delta}NL^{-A},
}
\tag{38}
\]
where `M_q` is Route127's square-root threshold.

The representation packet decomposes exactly into its Type-I and Type-II pieces. Subtracting (38) from (37) therefore proves
\[
\boxed{
\mathcal T_{\partial}^{e\ge2,\ v\le R^{1-\delta}}(N)
\ll_{A,\delta}NL^{-A}.
}
\tag{39}
\]
This is a representation-level statement inside the one exact signed derivative aggregate; it is not obtained by pretending that the raw pivotal parametrization is unique.

Taking `delta=1/2` yields the main short-collar corollary:
\[
\boxed{
v<\sqrt R\quad\Longrightarrow\quad
\text{all surviving pivotal representations may be restricted to }e=1,
}
\tag{40}
\]
up to arbitrary-log error.

---

## 4. The sharpened H4 short-collar core

Combining Routes127/144 with Lemmas A and B, the genuinely live coprime short-collar packet can be sharpened as follows.

For any fixed `J`, modulo `O_{A,J}(NL^{-A})`, in
\[
(d,q)=1,\qquad v<\sqrt R,
\]
one may impose
\[
\boxed{e=1.}
\tag{41}
\]
Moreover in the intermediate short collar
\[
V_*\le v<\sqrt R
\]
one may also impose
\[
\boxed{
D=\frac d{(d,m)}>(\log v)^J.
}
\tag{42}
\]
Thus the complement has two qualitatively different hard pieces:

1. **ultra-short collar:** `v<V_*`, `e=1`; cancellation available only at the `v` scale is too short to pay the required powers of `log N`;
2. **large complementary modulus:** `V_*<=v<sqrt(R)`, `e=1`, and `D>(log v)^J` for every fixed `J` one has chosen to delete.

For an `R`-rough `d`, the old dichotomy `D=1` or `D>R` remains exact, so (42) is automatic on the non-diagonal side. Lemma A matters most when `d` has small prime factors outside the physical smooth slope `q`.

### Scale no-go for a plain `v`-BV insertion

Suppose one only has a power-log BV estimate at the collar scale,
\[
V(\log V)^{-C}.
\]
After restoring the unavoidable archimedean factor `L` and the poly-`log R` outer ledgers, this gives schematically
\[
N L(\log R)^{O(1)}(\log V)^{-C}.
\tag{43}
\]
In the ultra-short region `V<V_*`, `log V` is at most a fixed power of `loglog N`; no fixed `C` can make (43) `O(NL^{-A})`. Thus a Granville--Shao/BV theorem used **only at the v-scale** cannot close the ultra-short collar. One needs either zero-free-region exponential cancellation (which is exactly why Lemma A starts near `exp(C(loglog N)^2)`) or a joint theorem that also exploits `p,h,m,d` at the `N` scale.

---

## 5. Exact projected rough coefficient after Route127

G345's exact gated reassembly is the right theorem-facing coordinate. For any physical gate `W(q,d)` and `q<=Q`,
\[
\sum_{q\le Q}c_R(q)\log q
\sum_{dk+qm=N}W(q,d)\mu(d)\mu(m)\log k
\]
reassembles as
\[
\sum_a\beta_R(a)
\sum_{dk+az=N}\mu(d)\log k\,K_{a,d,Q}(z),
\tag{44}
\]
where
\[
\boxed{
K_{a,d,Q}(z)=
\sum_{\substack{hm=z\\P^+(h)\le R\\ah\le Q}}
W(ah,d)\mu(m).
}
\tag{45}
\]
For the Route127 Type-II gate this is a `d,N,a`-dependent truncated smooth-divisor transform, not the multiplicative rough function `r_R`.

In the coprime sector and after the short-collar prime-power deletion, put `a=pv` (`e=1`). The relevant kernel is schematically
\[
\boxed{
K^{\perp}_{a,d,Q_\partial}(z)=
\sum_{\substack{hm=z\\P^+(h)\le R\\ah\le Q_\partial\\(d,ah)=1}}
\mu(m)
1_{\ d>\sqrt{N/(ah)}(\log(N/(ah)))^{-B_\partial}}.
}
\tag{46}
\]
This coefficient depends on the **same modulus `d`** in whose progression it is later summed. That is the central obstruction to inserting a standard multiplicative-function BV theorem.

---

## 6. Granville--Shao primary-source audit

### 6.1 Square-root theorem: useful model, wrong object

Granville--Shao, *When does the Bombieri--Vinogradov Theorem hold for a given multiplicative function?*, Forum Math. Sigma 6 (2018), arXiv:1706.05710.

Their discrepancy is defined only for reduced residues `(a,q)=1`. Their class `C` consists of multiplicative `f` satisfying
\[
|\Lambda_f(n)|\le\Lambda(n).
\]
The uniform result labelled `thm: mr2` in the primary TeX (Theorem 2.1, printed pp.3--4) takes
\[
Q=x^{1/2}/(\log x)^B
\]
and, under a prime-restriction BV hypothesis plus a strong pointwise Siegel--Walfisz hypothesis, concludes a modulus average with a maximum over reduced residue classes.

The full rough coefficient
\[
r_R(n)=\mu(n)1_{P^-(n)>R}
\]
is multiplicative and belongs to class `C`. But (46) is not `r_R`; it changes with `d` and contains the physical `q=ah` gate. The theorem therefore cannot be applied to (46) as a black box. It also controls **discrepancy from a coprime mean**, not automatically the raw progression sum needed here, and it does not cover nonprimitive residues without an additional gcd decomposition.

### 6.2 Beyond the root: two independent mismatches

Granville--Shao, *Bombieri--Vinogradov for multiplicative functions, and beyond the x^{1/2}-barrier*, Adv. Math. 350 (2019), arXiv:1703.06865.

Theorem `Cor:Result2+` (Theorem 1.8, printed p.8) reaches
\[
Q\le x^{20/39-\delta}
\]
for a general class-`C` function, but:

- its residue parameter is one **common fixed integer** `a`, whereas solving `az≡N (mod d)` for `z` produces the modulus-dependent class `N a^{-1} (mod d)`;
- under the `1`-Siegel--Walfisz criterion its general-function saving is only
  \[
  x/(\log x)^{1-\varepsilon},
  \]
  which is not enough to pay the inherited `log k` and all outer families at the arbitrary-log H4 scale.

Theorem `MathResult3+` (Theorem 1.9, printed p.8) gives arbitrary fixed powers of `log x` in the same beyond-root range, but only when `f` is supported on `y`-**smooth** integers. The H4 rough coefficient has the opposite support geometry, and the projected kernel (46) is not multiplicative at all.

Therefore the published Granville--Shao theorems do not close the residual left after (41)--(42).

---

## 7. Precise new theorem interface

A clean stronger-than-needed statement would be an **all-residue modulus-dependent projected-coefficient BV theorem**. For fixed pivotal core `a=pv`, `X=N/a`, and the exact kernel (46), a representative form is
\[
\boxed{
\sum_{d\sim D}
\max_{r\bmod d}\max_{Y\le X}
\left|
\sum_{\substack{z\le Y\\z\equiv r(d)}}
K^{\perp}_{a,d,Q_\partial}(z)
\right|
\ll_A X L^{-A},
}
\tag{47}
\]
uniformly over the admissible `a,N,Q_partial` and a useful post-root range of `D` (for example through `X^{20/39-delta}`, or at minimum over a nonempty collar beyond the Route127 boundary).

The max over **all** residues in (47) is intentional: the Goldbach residue is fixed by `N`, and nonprimitive gcd layers may occur before one performs additional decompositions.

Because
\[
\sum_a\frac{|\beta_R(a)|}{a}\ll(\log R)^3,
\tag{48}
\]
a bound of shape (47) with enough spare logarithms would survive the full pivotal family restoration. It is much more specialized than a theorem for arbitrary modulus-dependent multiplicative functions: it only asks for the exact one-sided smooth-divisor projector generated by Route127. But it is genuinely stronger than the published Granville--Shao framework because the coefficient itself depends on the modulus.

An even weaker theorem could retain the outer `mu(d)` sign and the exact selected residue rather than taking max/absolute values in `d`; that signed theorem is closer to the actual H4 object. No published theorem audited here supplies either form.

---

## 8. Pivotal prime `p` does not by itself close the e=1 core

After (40), the short collar has equation
\[
dk+p v h m=N.
\tag{49}
\]
For fixed remaining variables, `p` is constrained by a prime progression and the prime number theorem contributes a **principal term**, not a zero-mean cancellation. The signs remain in `mu(v),mu(d),mu(m)`. Moreover the derivative reciprocal first-log moment is known to revive rather than vanish:
\[
\sum_q\frac{c_R(q)\log q}{q}
\asymp-\log R.
\]
Thus there is no legal argument that the prime principal term cancels merely because the `q` family is signed.

This is not a lower bound for H4. A joint nonlocal theorem across `p,v,h,m,d,k` could still create cancellation. What fails is the simple insertion of a prime-in-AP theorem after freezing all the other variables.

---

## 9. Exact checker

`outputs/G374/CHECKER.py` verifies two finite algebraic components:

1. the short-collar `e>=2` representation coefficient, the exact `mu*log=Lambda` reassembly, and the identity `full = Type-I + Type-II` for a `B=0` diagnostic split on 184 `(R,N)` pairs;
2. the complementary-modulus reparameterization (10)--(12), including
   \[
   \mu(d)\mu(m)=\mu(D)\mu(n),
   \qquad
   Dk+qn=N/g,
   \]
   on 14,340 exact finite tuples.

Output:

```text
OK: short-collar e>=2 representation split and Lambda reassembly checked on 184 (R,N) pairs
OK: complementary-modulus reparameterization/sign checked on 14340 exact tuples
```

The checker certifies finite algebra only; the infinite estimates are the analytic arguments above.

---

## 10. Primary-source provenance

- M. Ram Murty, Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123. Project PDF SHA-256: `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`. Relevant inputs: journal p.114 small-modulus Möbius PNT in AP; Proposition 3, journal p.115, all-residue maximal Möbius BV.
- Andrew Granville, Xuancheng Shao, *When does the Bombieri--Vinogradov Theorem hold for a given multiplicative function?*, Forum Math. Sigma 6 (2018), arXiv:1706.05710. Cached arXiv source payload SHA-256: `4F255258BE87C8F944703D421738FF0E6725C578EA1373509C36A8276CBAB63A`; decompressed primary TeX SHA-256: `974D9F68390DD5AD22DDE2CA6206CA11E991C783EEB5F508736C3DE8EAC5638A`.
- Andrew Granville, Xuancheng Shao, *Bombieri--Vinogradov for multiplicative functions, and beyond the x^{1/2}-barrier*, Adv. Math. 350 (2019), 1009--1070, arXiv:1703.06865. Cached source payload SHA-256: `546E2A0409BD8FD99B68EFD8AE40241310A30A5ABABD3C3B396D6B2FE3AD97AA`; decompressed primary TeX SHA-256: `56F2ADABEBE540E84802095920BF1D55E5CD0FF167F92161F4D9ED627E535EC2`.

Dong--Robles--Zeindler arXiv:2601.00292 v1 is withdrawn and was not used. Route135's zero mode remains closed and was not reopened.

---

## 11. Final classification

- Route127 exact derivative Type-II starting point: **inherited / hostile-certified**.
- Complementary reparameterization `d=gD`, `m=gn`, sign identity (11), residue formula (14): **PROVED EXACTLY**.
- Poly-`log v` complementary-modulus deletion (30): **PROVED from the primary small-modulus Möbius progression estimate + exact family ledger**.
- Strict extension of Route144 into `V_*<=v<sqrt(R)`: **PROVED**.
- Higher pivotal prime-power deletion (39): **PROVED from exact full reassembly + Route127/Murty--Vatwani Type-I estimate + explicit reciprocal ledgers**.
- Short collar may be restricted to pivotal exponent `e=1`: **PROVED up to arbitrary-log error**.
- A power-log BV theorem used only at the ultra-short `v` scale suffices: **NO**; scale comparison (43) rules out that implementation.
- Granville--Shao 2018/2019 directly controls the Route127 projected kernel (46): **NO**.
- A modulus-dependent projected-coefficient theorem such as (47) is currently published: **NO / OPEN**.
- Remaining `e=1` ultra-short / large-complementary-modulus H4 core is small: **OPEN**.
- Goldbach conjecture: **OPEN**.
