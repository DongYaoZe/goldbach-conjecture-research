# G125 RESULT — granting the residue does **not** legalize the reflected rough Möbius quotient

Date: 2026-08-29  
Durable child: `goldbach-g125-260829`  
Logical session: `s_b1ad3291b92427fccd62daff`

## Status

**Adversarial verdict: no complete legal Runbo/Maynard transport was found, even after granting the growing-residue issue exactly as requested.**

The first universal obstruction is **not** “Möbius fails Siegel–Walfisz”: that statement is false. Both Runbo Li and Maynard explicitly list `mu(n)` as a sequence satisfying their Siegel–Walfisz / Condition A hypothesis. The obstruction is instead a variable-side mismatch:

> the remaining coefficient lives on the reflected progression step
> \[
> v=\frac{N-n}{q_0},
> \]
> while the quoted Runbo theorems weight the **modulus**, and the Maynard Type-II/Triple propositions weight multiplicative factors of the **prime-side product**.

After assigning the favorable theorem-sized modulus `q0=pu` (or the corresponding factorized root-scale modulus), the minimal signed survivor is schematically

\[
\boxed{
\beta_{p,u}(v)
=\mu(v)\,1_{P^-(v)>p}\,1_{(v,pu)=1},
}
\tag{1}
\]

with squarefree support already forced by `mu(v)`. In the exact G99 physical least-prime packet, the analogous quotient slot carries the rough/squarefree selector rather than the full signed `mu(v)`; the same theorem-interface failure remains.

No checked bounded-depth Vaughan/Heath–Brown/Buchstab/Dirichlet-convolution operation removes (1) while simultaneously retaining the favorable root-scale modulus, the exact Route006 endpoint/cancellation, and the literal theorem hypotheses. Exact Buchstab peeling reproduces a terminal coefficient of the same form. Promoting every remaining quotient factor into the modulus removes the reflected coefficient, but then the modulus becomes the **whole complement** `m=N-n`; this is a genuine partial escape when `m` itself is theorem-sized, but it exits the favorable root geometry on the hard large-complement sector.

Goldbach remains open.

---

## 1. Stress-test setup and exact object

Work at

\[
\alpha=N^{1/10-\varepsilon_0}
\]

with fixed small `varepsilon_0>0`, as in G114. We grant, solely for this audit, whatever extension is needed to replace Runbo Li's printed fixed nonzero residue by the Goldbach residue `a=N` with the same usable error term. **Nothing below uses the fixed-residue objection.**

The centered Route064 reorganization exposes a rough shifted Möbius-prime term of the schematic form

\[
T_p
=\sum_{r}
\mu(r)\,1_{P^-(r)>p}\,\Xi_{p}(r)\,
\Lambda(N-pr),
\tag{2}
\]

where `Xi_p` denotes the exact squarefree/coprimality/range bookkeeping appropriate to the packet. G99's exact least-prime physical pairing gives the parallel unsigned-quotient form with outer coefficient `mu(u)B_p(u)` and exact rough/squarefree support.

To face the favorable Runbo root geometry, split a squarefree rough quotient

\[
r=uv,\qquad (u,v)=1,
\]

and assign

\[
q_0=pu
\]

to the AP modulus. Then `mu(r)=mu(u)mu(v)`, and a representative inner sum becomes

\[
\sum_v
\beta_{p,u}(v)\Lambda(N-q_0v),
\qquad
\beta_{p,u}(v)=\mu(v)1_{P^-(v)>p}1_{(v,pu)=1}.
\tag{3}
\]

Changing back to the prime-side variable `n=N-q0 v` gives the exact reflected form

\[
\sum_{\substack{n<N\\n\equiv N\pmod{q_0}}}
\Lambda(n)
\,\beta_{p,u}\!\left(\frac{N-n}{q_0}\right).
\tag{4}
\]

Formula (4) is the theorem-interface object that must be transported. The coefficient is not a sequence of `n` independent of `q0`; it depends jointly on the modulus and the full reflected quotient.

---

## 2. What the primary Runbo source literally permits

Primary source checked: Runbo Li, *Primes in Arithmetic Progressions to Large Moduli and Refinements of Harman's Sieve*, arXiv:2602.20917v6, 27 May 2026, local text

`outputs/G38/runbo_li_2602.20917.txt`.

### 2.1 Theorem 1.1

Runbo's Theorem 1.1 assumes

\[
Q_1^2Q_2<x^{1-\varepsilon},
\qquad
Q_1^7Q_2^{12}<x^{4-\varepsilon},
\]

and permits arbitrary divisor-bounded complex sequences `lambda_{1,q1}`, `lambda_{2,q2}`. This is exactly why G100/G114 identify the favorable orientation `q1=u`, `q2=p` with `p=x^pi`, `u=x^{1/2-pi}` and `pi<1/10`.

However, the coefficients weight **q1 and q2**. The prime sum itself is the ordinary progression count. There is no coefficient slot for

\[
v=(N-n)/(q_1q_2).
\]

Granting `a=N` therefore repairs only the residue parameter, not (4).

### 2.2 Condition A is not the fatal point

Runbo's Condition A is a Siegel–Walfisz condition on one multiplicative coefficient sequence. The paper explicitly says it is satisfied when the coefficient is

- `1`;
- `mu(n)`;
- a fixed finite prime-product convolution of the displayed kind.

Thus `mu` by itself is **legal for Condition A**. Any argument whose first objection is “Möbius is not Siegel–Walfisz” is rejected by the primary source.

### 2.3 Condition B creates a separate small-`p` obstruction

Runbo's Condition B requires the coefficient to vanish whenever its variable has a prime factor below

\[
z_B=\exp\!\left(\frac{\log x}{(\log\log x)^3}\right)
=x^{1/(\log\log x)^3}.
\tag{5}
\]

The exact least-prime condition `P^-(v)>p` implies Condition B only when `p>=z_B`. For the substantial range `p<z_B`, the coefficient (1) is nonzero on integers having prime factors in `(p,z_B)`, hence fails Condition B **literally**.

This matters for Runbo's Lemmas 2.5–2.8, where all three multiplicative coefficients satisfy Condition B and one also satisfies Condition A. Runbo himself explicitly warns later in the paper that certain Type-I convolutions “do not satisfy Condition B” and therefore Lemmas 2.5–2.8 are not applicable. This is not a cosmetic hypothesis.

Lemma 2.9 weakens the Condition-A burden but replaces the middle coefficient by a very special interval indicator or rough indicator. It does not provide a slot for the signed reflected coefficient (1). Lemma 2.10 is stronger still: long coefficients are required to be the specific rough indicator at the paper's fixed subpower threshold; a long rough Möbius coefficient is not among its allowed long sequences.

### 2.4 Smooth-modulus Condition C does not help

Runbo's Condition C(L) requires a coefficient of the exact Archimedean form

\[
\lambda_l=\eta(l/L)
\]

with fixed smooth `eta` and derivative bounds. Neither `mu(l)` nor `mu(l)1_{P^-(l)>p}` is a Condition-C coefficient. Smooth partitioning can localize size; it does not smooth arithmetic Möbius/roughness.

---

## 3. What the primary Maynard source literally permits

Primary source checked directly from

`literature/maynard_2006.08250_source.tar`, file `Uniform.tex`,

James Maynard, *Primes in Arithmetic Progressions to Large Moduli III: Uniform Residue Classes*, arXiv:2006.08250.

### 3.1 Siegel–Walfisz again does not exclude `mu`

Maynard's Definition 1 imposes the standard uniform SW discrepancy with the auxiliary coprimality parameter `d`. Immediately afterward he explicitly lists `1`, `mu(n)`, and the prime indicator as examples. Again, pure Möbius is not the issue.

### 3.2 Propositions 5.1–5.3 act on prime-side products

Maynard's main Type-II proposition controls

\[
\sum_{m\sim M}\sum_{n\sim N}
\alpha_n\beta_m
\left(1_{nm\equiv a\pmod{qr}}
-\frac{1_{(nm,qr)=1}}{\phi(qr)}\right),
\tag{6}
\]

with divisor-bounded `alpha,beta` and one SW factor. The later Type-II variants have the same structural feature: the coefficient variables multiply to the **prime-side summation variable**.

Equation (4) instead has

\[
\beta_{p,u}((N-n)/q_0),
\]

an affine reflected quotient. It is not `alpha_n`, nor one factor of a multiplicative factorization `n=ab`.

### 3.3 Proposition 5.4 is even less compatible with rough Möbius factors

Maynard's triple-divisor proposition allows one arbitrary divisor-bounded coefficient `alpha_m` but requires three other variables to carry genuinely smooth functions `psi_i(n_i/N_i)` with all derivative bounds stated in the proposition. A rough Möbius factor cannot be silently put into one of those smooth slots.

The proposition is extremely useful after Maynard's own Heath–Brown decomposition because those variables are factors of the **prime candidate**. It does not turn factors of `(N-n)/q0` into prime-side smooth variables.

### 3.4 Maynard's separation lemma only separates multiplicative inequalities

The source's “Separation of variables” lemma extends a product-AP estimate to a bounded number of conditions

\[
n_1^{a_1}\cdots n_r^{a_r}\le B
\]

by subdividing the multiplicative variables into short intervals. In Maynard's applications, after splitting Möbius signs, this removes dependencies among factors of the prime-side Heath–Brown product.

It does **not** convert the affine Route006 condition

\[
n=N-q_0v
\]

or the reflected coefficient `beta((N-n)/q0)` into a multiplicative product coefficient. Smooth subdivision removes an inequality dependency; it does not change which side of the reflection a variable lives on.

---

## 4. Exact variable-side no-go for bounded convolution decompositions

Suppose one tries a Dirichlet convolution decomposition

\[
\beta(v)=\sum_{de=v} a(d)b(e).
\]

Then

\[
\sum_v\beta(v)\Lambda(N-q_0v)
=
\sum_d a(d)\sum_e b(e)\Lambda(N-q_0de).
\tag{7}
\]

There are only two structural choices.

### Choice A: keep `d` on the quotient side

Then the coefficient remains a function of the reflected progression step. Rewriting with the prime variable gives

\[
a(d)b(e)
\quad\text{with}\quad
 de=(N-n)/q_0,
\]

which is still outside the Runbo modulus slots and outside Maynard's prime-product coefficient slots.

### Choice B: promote `d` into the modulus

Put `q_1=q_0d`. Equation (7) becomes

\[
\sum_d a(d)
\sum_e b(e)\Lambda(N-q_1e).
\tag{8}
\]

The coefficient `b(e)` is again a reflected quotient coefficient. Repeating the operation produces an elementary invariant:

> **after every finite partial promotion, either a nontrivial reflected quotient coefficient remains, or every quotient factor has been promoted and the modulus has become the whole complement.**

This is the exact sense in which a bounded Dirichlet-convolution decomposition does not solve the hard interface.

At the favorable root-scale packet the base modulus `q0=pu` already uses essentially the Runbo/Maynard modulus budget. Promoting a positive-power portion of `v` enlarges the modulus and eventually leaves the stated admissible region. Near the G114 boundary `p=x^{1/10-epsilon_0}`, the Runbo inequality `Q_1^7Q_2^{12}<x^{4-epsilon}` has only `O(epsilon_0)` exponent slack. For subpower `p` at a root-scale `u`, the first inequality `Q_1^2Q_2<x` has only subpower slack. Thus a long residual quotient cannot be completely promoted on the hard cells.

---

## 5. Buchstab recursion reproduces the same illegal terminal factor

Maynard's exact fundamental-lemma/Buchstab reduction has the form

\[
1_{P^-(n)>z_1}
=
\sum_{md=n,d\le y}\alpha_d1_{P^-(m)>z_2}
+
\sum_{n=pdm,\ d\le y<dp}\beta_d1_{P^-(m)>p},
\tag{9}
\]

with the ordering restrictions stated in his source.

Multiply the rough squarefree target by Möbius. On coprime squarefree factors, multiplicativity gives

\[
\mu(pdm)=-\mu(d)\mu(m).
\]

Consequently every exact peeling step produces a terminal factor of the same species

\[
\boxed{
\mu(m)1_{P^-(m)>p'}.
}
\tag{10}
\]

The threshold changes, and some bounded coefficients are peeled off, but the reflected rough Möbius terminal does not disappear.

For any **fixed** number `J` of Buchstab steps, the small-`p` part contains admissible squarefree quotients with more than `J` prime factors. Hence a bounded-depth exact expansion leaves (10). Termination requires a depth comparable with `Omega(v)` on that sector, not a fixed number independent of `N`.

This is stronger than saying “the sieve remainder is hard”: the exact recursion exhibits the same illegal coefficient after each bounded stage.

---

## 6. The small-`p` phase rules out a uniform bounded-depth Condition-B repair

There is always a primitive small-prime range to consider. If an even `N` were divisible by every prime up to a sufficiently large constant multiple of `log N`, the primorial would exceed `N`; hence for large `N` some odd prime

\[
p\ll\log N=N^{o(1)}
\]

does not divide `N`. Such a `p` lies far below both `alpha=N^{1/10-epsilon_0}` and the Condition-B threshold (5).

For that kind of `p`, the support condition `P^-(v)>p` permits arbitrarily many, as `N` grows, prime factors between `p` and the subpower scale. More concretely, for every fixed `J`, for sufficiently large `N` one can choose `J+1` distinct primes greater than `p` whose product is still below the available quotient range. Thus `Omega(v)` is not uniformly bounded on the global small-`p` packet.

Therefore a strategy “peel primes until the remaining coefficient satisfies Condition B” cannot use a bounded number of exact Buchstab/Dirichlet families on the full packet. Either it stops early and leaves a coefficient violating Condition B, or its depth grows with `N`.

This is an **independent Runbo-internal obstruction**. It should not be misapplied to Maynard Propositions 5.1–5.3, which do not impose Condition B.

---

## 7. Fairness check: fixed-power `p` is genuinely easier

The hostile audit must record the positive side.

If

\[
p\asymp N^{\pi},\qquad \pi>0
\]

with `pi` fixed, then every quotient with `P^-(v)>p` has

\[
\Omega(v)\le \frac{\log v}{\log p}=O_\pi(1).
\]

Moreover `p>z_B` for large `N`, because `z_B=N^{o(1)}`. Hence the bare rough-support Condition-B issue disappears on such a fixed-power block, and the Möbius parity can in principle be organized into finitely many fixed-prime-count families. Runbo explicitly recognizes fixed prime-product convolutions as Condition-A examples.

So neither Condition A nor finite prime-count depth is a universal obstruction on every power block.

**Nevertheless the reflected-side mismatch remains:** if those factors stay in `v`, they are not theorem coefficient variables; if all are promoted, the modulus grows to the whole complement and generally leaves the favorable hard-sector geometry. Thus the fixed-power observation is a local simplification, not a global closure.

---

## 8. Vaughan / Heath–Brown does not move the Möbius quotient to the correct side

Maynard's primary source states the Heath–Brown identity for `Lambda(n)`. Applying it to the Goldbach prime

\[
n=N-q_0v
\]

replaces `Lambda(n)` by a bounded sum of multiplicative convolutions of factors of `n`. This is exactly what Maynard's Type-II and Triple estimates are designed to exploit.

But after that expansion the target has the form

\[
\sum_{n=a_1\cdots a_jb_1\cdots b_j}
C(a_i,b_i)
\,\beta_{p,u}\!\left(\frac{N-n}{q_0}\right),
\tag{11}
\]

so the reflected coefficient survives unchanged as a joint function of `q0` and the **entire prime-side product**. It cannot be assigned to one Heath–Brown factor without changing the arithmetic function.

Vaughan's identity has the same sidedness: it decomposes the prime/von-Mangoldt variable. It does not furnish a finite identity converting `mu((N-n)/q0)` into coefficients of factors of `n`.

Conversely, applying the elementary Dirichlet inverse identity `mu*1=epsilon` on the quotient side either leaves a truncated long Möbius residual or, if completed through all divisors, reaches the same full-divisor/endpoint identities that G99 already flags as the forbidden tautological completion. There is no new theorem input at that endpoint.

---

## 9. Squarefree expansion moves arithmetic into the modulus but does not terminate the quotient

G99's exact squarefree expansion writes, schematically,

\[
\mu^2(puv)=\sum_{t^2\mid puv}\mu(t),
\]

and after `t=gc` produces the exact prime modulus

\[
q=pugc^2=[pu,t^2].
\]

This is useful bookkeeping, but not a quotient-coefficient cure. The residual quotient still carries a rough condition such as `P^-(ell)>p`; in the centered signed packet it additionally carries the surviving Möbius parity. Promoting `c^2` consumes more modulus budget and introduces further coupling. It does not create a legal smooth or SW prime-side factor.

Thus squarefree expansion can relocate finite pieces of the arithmetic support, but it leaves the same terminal reflected object.

---

## 10. A genuine partial escape: promote the **whole complement** when it is theorem-sized

It would be too strong to claim that a reflected step can never be removed. There is an exact dyadic-shell identity that does remove it.

Let the entire complement be `m=N-n`, and restrict

\[
M<m\le2M.
\]

Then

\[
N-2M\le n<N-M.
\]

For `m` in the same dyadic shell, if `n` lies in that interval and

\[
n\equiv N\pmod m,
\]

then `N-n=km` with an integer `k` satisfying `1/2<k<2`, hence `k=1` (up to harmless shell endpoints). Therefore

\[
\boxed{
\sum_{M<m\le2M}\lambda_m\Lambda(N-m)
=
\sum_{M<m\le2M}\lambda_m
\sum_{\substack{N-2M\le n<N-M\\ n\equiv N\pmod m}}
\Lambda(n)
}
\tag{12}
\]

up to endpoint conventions.

So if **the whole complement modulus `m`** lies inside a suitable uniform-residue AP theorem and its weight `lambda_m` can be factorized into the permitted modulus families, the progression-step coefficient disappears. The interval in (12) is obtained by differencing two ordinary AP counting functions.

This is a real positive transport and should be retained.

Why it does not solve G125:

1. the hard least-prime/root packet was organized with a theorem-sized proper factor `q0=pu`; the full complement is `m=q0v` and can be far above the Runbo/Maynard admissible modulus range;
2. promoting the whole `v` is exactly the operation that sacrifices the favorable root-scale modulus geometry;
3. the least-prime support `P^-(r)>p` is a coupled condition between modulus factors and is not automatically a product `lambda_1(q1)lambda_2(q2)`; an exact bounded-rank separation is itself nontrivial, especially on the small-`p` phase.

Thus (12) identifies a **partial theorem-sized-complement sector**, not a global solution. It also sharpens the true obstruction: the problem is not an abstract impossibility of reflection; it is the simultaneous demand for a short favorable modulus and a nontrivial reflected quotient.

---

## 11. Moving Route006 endpoints and pre-absolute-value cancellation

G99/G100 impose another independent legality requirement.

In the paired physical p-faces, the two original Route006 cells have different modulus/end-point presentations. The coefficient reduction to `B_p(u)` is valid only when the physical faces are paired **before** taking theorem-level absolute values. Applying a Maynard/Runbo discrepancy theorem separately to the original faces and then subtracting the estimates destroys exactly the cancellation that produced the short coefficient.

Standard smooth partitions can separate fixed multiplicative inequalities after an estimate is available on rectangles. They do not manufacture a common exact Route006 endpoint for two already-separated centered faces.

The full-centered Route064 reorganization provides the complementary viewpoint: after the entire mean kernel is restored and evaluated, the apparent endpoint derivative disappears, but the surviving coefficient is precisely the rough shifted Möbius term `mu(r)`. Hence the two representations expose different aspects of the same bottleneck:

- physical least-prime form: favorable coefficient cancellation, but rough/squarefree quotient plus moving face endpoints;
- full-centered form: endpoint/mean algebra simplified, but the reflected rough Möbius quotient is explicit.

No checked decomposition makes both features simultaneously fit the quoted theorem interfaces.

---

## 12. Minimal surviving illegal coefficient

After all legal bounded localizations and any finite amount of quotient-factor promotion that leaves a favorable proper modulus, the first stable residual has the form

\[
\boxed{
\beta_{z}(w)=\mu(w)1_{P^-(w)>z}
}
\tag{13}
\]

(possibly multiplied by harmless coprimality and dyadic cutoffs), occurring as

\[
\boxed{
\sum_w \beta_z(w)\Lambda(N-Qw),
}
\tag{14}
\]

with `Q` the already-selected theorem-sized modulus.

Why (13)–(14) are illegal for the listed inputs:

- **Runbo Theorem 1.1 / Theorem 5.5:** coefficients weight factors of `Q`, not `w`;
- **Runbo Lemmas 2.5–2.8:** if one tries to reinterpret `w` as a multiplicative coefficient variable, the small-`z` phase also fails Condition B;
- **Runbo Condition C:** (13) is arithmetic, not a smooth function of scale;
- **Maynard Propositions 5.1–5.3:** coefficient variables multiply to the prime candidate, not to `(N-n)/Q`;
- **Maynard Proposition 5.4:** only one arbitrary factor is allowed and the other three are genuinely smooth prime-side factors; (13) is on the wrong side before smoothness is even tested;
- **Heath–Brown/Vaughan:** decomposition of `Lambda(N-Qw)` leaves (13) attached to the full reflected quotient;
- **Buchstab:** bounded exact recursion reproduces (13) at a higher roughness threshold;
- **full quotient promotion:** eliminates (13) only by replacing `Q` with `Qw=N-n`, losing the favorable hard-sector modulus range.

This is the minimal surviving illegal coefficient requested by G125.

---

## 13. What would actually suffice

A genuinely new input would need one of the following interfaces.

1. A **reflected-step weighted AP theorem** controlling, uniformly in the Goldbach target,
   \[
   \sum_Q\lambda_Q\sum_w
   \mu(w)1_{P^-(w)>z}
   \left(\Lambda(N-Qw)-\text{correct mean}\right)
   \]
   in the exact root-factor geometry.

2. A large-shift bilinear/trilinear theorem for
   \[
   \sum_{p,u,v}
   a_p b_u\mu(v)1_{P^-(v)>p}\Lambda(N-puv)
   \]
   that retains the `p`-dependent roughness and the pre-absolute-value least-prime pairing.

3. A new exact decomposition proving that the reflected rough Möbius terminal can be represented by a bounded number of the **literal** existing theorem coefficient families without increasing the modulus beyond its allowed range. None was found here.

Ordinary prime distribution in AP, even with the growing residue granted, is not this theorem.

---

## 14. Final hostile classification

| Claim | G125 verdict |
|---|---|
| Growing residue `a=N` is the only Runbo obstruction | **refuted under the requested stress-test grant** |
| `mu(n)` fails Runbo/Maynard Siegel–Walfisz | **false; both sources explicitly list `mu` as admissible** |
| Root-scale reflected quotient is a Runbo modulus coefficient | **false** |
| Root-scale reflected quotient is a Maynard Type-II prime-product coefficient | **false** |
| Exact finite Dirichlet decomposition removes the reflected slot without changing modulus geometry | **false** |
| Bounded Buchstab peeling terminates globally | **false on the small-`p` phase** |
| Runbo Condition B follows from `P^-(v)>p` for all `p<=alpha` | **false; only once `p>=z_B`** |
| Fixed-power `p` blocks have bounded `Omega(v)` | **true; useful partial simplification** |
| Condition A alone kills the route | **false** |
| Runbo/Maynard smoothness can absorb `mu(v)1_rough` | **false** |
| Heath–Brown/Vaughan on `Lambda` removes the reflected coefficient | **false; it survives as a function of the full prime-side product** |
| G99 squarefree expansion removes the quotient selector | **false** |
| Promoting the whole complement can isolate progression step `1` on a dyadic shell | **true exact partial transport** |
| Whole-complement promotion preserves the hard root-modulus geometry globally | **false** |
| Existing listed theorems close the full exact least-prime packet after the residue grant | **no** |
| Minimal stable illegal coefficient | **`mu(w) 1_{P^-(w)>z}` on the reflected quotient** |
| Goldbach conjecture | **open** |

## Bottom line

**Granting the residue issue is not enough.** The exact remaining obstruction is a rough Möbius coefficient on the progression step `(N-n)/Q`. Pure Möbius is perfectly compatible with Siegel–Walfisz, and fixed-power rough blocks can even satisfy the no-small-prime side after localization; nevertheless the coefficient is attached to the wrong variable. Every bounded exact peeling that preserves the favorable proper modulus leaves the same reflected rough Möbius terminal. Moving all of it into the modulus is algebraically possible and gives an exact theorem-sized-complement shell identity, but that operation abandons the root-scale modulus geometry on the hard sector. The small-`p` portion additionally fails Runbo's literal Condition B and cannot be repaired by bounded-depth Buchstab peeling.

Accordingly G125 finds **no legal Runbo/Maynard closure of the full packet** and identifies (13)–(14) as the minimal new-theorem interface.

---

## Provenance

SHA-256 values recorded before writing this result:

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G125.md`: `78BA1F33BE7AAE4F6146860DA0BF044349E07AC76B4E8EAAFAF7A88D39663A1C`
- `outputs/G99/RESULT.md`: `D3CE7BC5C90B871090406C3F2C666BE08B9A4C0234306924BD32C526F29A5EAA`
- `outputs/G100/RESULT.md`: `06DCF76E4356E0DCA8CDD11CA0698BAA2BF183328D8A080571B778EF76ED5015`
- `outputs/G114/RESULT.md`: `B3DAE17742B6926A5BDB10F522F47B916F25B3C8A2705D84E6A16B684511F228`
- Runbo Li v6 local text: `3BE6CD6BD35CE83582C2336C16E03FE88FA930350202ED0FD5F7963EBA61565B`
- Maynard primary TeX archive: `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`
