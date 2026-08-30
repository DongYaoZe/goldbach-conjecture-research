# G517 RESULT — exact linear cross-lift reassembly removes the primitive face from the nonprimitive-lift target, but fixed lifts remain critical

Date: 2026-08-31  
Durable child: `goldbach-g517-260830`  
Logical session: `s_0bbf09c1b26bc466de8e3a66`

## Verdict

**PARTIAL POSITIVE STRUCTURAL REDUCTION / NO COMPLETE `s>1` DELETION. Goldbach remains OPEN.**

G517 stays before Cauchy and proves an exact linear theorem for the Route206/G492 polylogarithmic lift family.

At one fixed physical squarefree modulus `q`, the conductor lifts `q=rs` are not independent objects. If one reassembles the primitive Gauss sums **linearly before any positive moment**, then the lift variable is exactly Möbius inversion on the primitive-character projector:

- summing **all** lifts `s|q` gives back the original physical reciprocal kernel;
- summing **all nonprimitive lifts** `s>1` is exactly the **negative proper-divisor part** of the primitive projector;
- hence the nonprimitive-lift aggregate has **no `m=1` physical face**;
- for a truncated polylog lift range `1<s<=Y`, the exact proper-divisor coefficient is controlled by the finite Möbius selector
  \[
  \Lambda_Y(m):=1-\sum_{d\mid m,\ d\le Y}\mu(d).
  \]

This is a genuine narrowing of the G492 theorem target. Combined with Route206's arbitrary-log deletion of `s>Y`, deleting all remaining `s>1` lifts is equivalent, up to an arbitrary-log error, to bounding the **proper primitive-projector correction only**. The original `m=1` M2 face is absent from that new target.

However G517 does **not** prove that proper correction small. The obstruction is already visible on a literal fixed lift. On the infinite adversarial target family `N=2^k`, the lift `s=3` is admissible. For physical moduli `q=3p` with `p>3` prime, the selected `s=3` kernel is exactly
\[
-\frac12 e_p\!\left(A\overline{3u}\right)-\frac1{2(p-1)},
\]
so its coefficient magnitude is at least
\[
\frac12-\frac1{2(p-1)}\to\frac12.
\]
Thus neither `1/phi(s)` nor finite small-lift inclusion-exclusion gives a factor tending to zero. The induced `s=3` character subspace also has asymptotic rank density `1/2` inside the character space modulo `3p`.

Therefore any complete `s>1` deletion must exploit genuinely joint reciprocal/semiprime/frequency cancellation in the proper-projector aggregate; coefficient size, projector rank, or a recovered finite Möbius selector is insufficient.

---

## 1. Accepted Route206/G492 starting point

On the residual-free balanced M2 core,
\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2+o(1)},\qquad
U=P_1P_2=QH=N^{\beta+o(1)},
\qquad \frac47<\beta<\frac7{12}.
\tag{1}
\]

On the critical primitive-numerator layer `(Nh,q)=1`, the squarefree physical modulus is written
\[
q=rs,\qquad (r,s)=1,
\]
and the exact conductor-lift coefficient is
\[
\frac{\chi^*(s)}{\phi(s)},
\]
not `mu(s)chi*(s)/phi(s)`. G492 writes the remaining moment schematically as
\[
\begin{aligned}
\mathfrak G_{<= B}
={}&
\sum_{s\le L^B}
\sum_{r:\,rs\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}\\
&\qquad\times H_{\chi^*}^{(s)}D_{\chi^*}W_{r,s},
\end{aligned}
\tag{2}
\]
with `L=log N`,
\[
H_\chi^{(s)}=\sum_{h\asymp H,(h,s)=1}a_h\overline{\chi(h)},
\qquad
D_\chi=P_{1,\chi}P_{2,\chi}.
\tag{3}
\]

Route206 proves that, for every requested logarithmic accuracy, the tail `s>L^B` can be made arbitrary-log negligible. G492 proves that the standard lift-frequency Gram energy on the remaining range is exactly diagonal, so no further gain comes from ordinary second moments.

G517 therefore keeps the **linear** conductor sum intact.

On the primitive numerator layer, `(Nh,q)=1`; hence every divisor `s|q` is automatically coprime to `Nh`. Since the prime boxes are polynomially larger than every polylogarithmic lift, prime-side coprimality with `s` is automatic. Thus all conductor lifts of one physical `q` may be reassembled before artificial conductor/lift partitions are introduced.

---

## 2. Exact weighted cross-lift reassembly theorem

Let `q` be squarefree and let `(ab,q)=1`; in M2 one has
\[
a=u=p_1p_2,\qquad b=Nh.
\]
For squarefree `r`, define the primitive Gauss kernel
\[
K_r(A,B)
:=\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\chi(A)\overline{\chi(B)}.
\tag{4}
\]
Route204/G462/G463 gives the exact primitive projector identity
\[
\frac{K_r(A,B)}{\phi(r)}
=
\sum_{t\mid r}\frac1{\phi(t)}
 e_{r/t}\!\left(B\overline{tA}\right).
\tag{5}
\]

Let `omega(s)` be any scalar lift weight supported on divisors of `q`. Define the linear conductor-lift kernel
\[
\mathcal L_\omega(q;a,b)
:=
\sum_{s\mid q}
\omega(s)
\frac{\mu(q/s)}{\phi(q/s)\phi(s)}
K_{q/s}(sa,b).
\tag{6}
\]

### Theorem 2.1 — cross-lift divisor transform

For every such squarefree `q`,
\[
\boxed{
\mathcal L_\omega(q;a,b)
=
\mu(q)
\sum_{m\mid q}
\frac{\widehat\omega(m)}{\phi(m)}
 e_{q/m}\!\left(b\overline{ma}\right),
}
\tag{7}
\]
where
\[
\boxed{
\widehat\omega(m):=
\sum_{s\mid m}\omega(s)\mu(s).
}
\tag{8}
\]

### Proof

Insert (5) in (6), write
\[
r=q/s=dt,
\]
and then put `m=st`. Since `q` is squarefree, `s,t,d` are pairwise coprime and
\[
\phi(m)=\phi(s)\phi(t).
\]
The coefficient of the `m`-face is
\[
\frac{\mu(d)}{\phi(m)}
\sum_{s\mid m}\omega(s)\mu(m/s).
\]
For squarefree `m`,
\[
\mu(m/s)=\mu(m)\mu(s),
\]
and `mu(d)mu(m)=mu(q)`. This gives (7)--(8). No inequality or averaging is used. ∎

This is a `proved_lemma` and is pointwise in the fixed target.

---

## 3. Three exact specializations

### 3.1 All lifts recover the physical reciprocal kernel

Take `omega(s)=1` for every `s|q`. Then
\[
\widehat\omega(m)=\sum_{s\mid m}\mu(s)=1_{m=1},
\]
so
\[
\boxed{
\mathcal L_{\rm all}(q;a,b)
=\mu(q)e_q(b\bar a).
}
\tag{9}
\]

Thus exact conductor decomposition followed by exact cross-lift reassembly is the identity map on the original physical kernel.

### 3.2 The primitive lift is the primitive projector

Take `omega(s)=1_{s=1}`. Then `widehat omega(m)=1`, hence
\[
\boxed{
\mathcal L_{s=1}(q;a,b)
=
\mu(q)
\sum_{m\mid q}\frac1{\phi(m)}
 e_{q/m}(b\overline{ma}).
}
\tag{10}
\]
The `m=1` term is exactly the original physical kernel, reproducing G463.

### 3.3 All `s>1` lifts are exactly minus the proper projector

Take `omega(s)=1_{s>1}`. For `m>1`,
\[
\sum_{s\mid m,s>1}\mu(s)=-1,
\]
while the `m=1` coefficient is zero. Therefore
\[
\boxed{
\mathcal L_{s>1}(q;a,b)
=-\mu(q)
\sum_{\substack{m\mid q\\m>1}}
\frac1{\phi(m)}
 e_{q/m}(b\overline{ma}).
}
\tag{11}
\]

This is the main positive G517 structural result:

> **the entire nonprimitive conductor family is exactly the negative proper-divisor primitive-projector correction.**

In particular, the nonprimitive family contains no `m=1` face.

---

## 4. Truncated polylog lifts and finite inclusion-exclusion

Let
\[
Y=(\log N)^B
\]
and take
\[
\omega_Y(s)=1_{1<s\le Y}.
\]
Define the truncated Möbius divisor sum
\[
M_Y(m):=\sum_{d\mid m,d\le Y}\mu(d),
\qquad
\boxed{\Lambda_Y(m):=1-M_Y(m).}
\tag{12}
\]
Then (8) gives
\[
\widehat\omega_Y(m)=M_Y(m)-1=-\Lambda_Y(m),
\]
so
\[
\boxed{
\mathcal L_{1<s\le Y}(q;a,b)
=-\mu(q)
\sum_{\substack{m\mid q\\m>1}}
\frac{\Lambda_Y(m)}{\phi(m)}
 e_{q/m}(b\overline{ma}).
}
\tag{13}
\]

This formula answers the finite-inclusion-exclusion part of G517 exactly.

Two consequences are important.

1. If
   \[
   1<m\le Y,
   \]
   then every divisor of `m` lies below `Y` and
   \[
   M_Y(m)=\sum_{d\mid m}\mu(d)=0,
   \qquad
   \boxed{\Lambda_Y(m)=1.}
   \tag{14}
   \]
   Thus on the smallest proper-projector faces, inclusion-exclusion restores a **constant coefficient**, not a useful Möbius sign.

2. If `m` has no nontrivial divisor `<=Y` (in particular if `P^-(m)>Y`), then
   \[
   M_Y(m)=1,
   \qquad
   \Lambda_Y(m)=0.
   \tag{15}
   \]
   This is an exact support statement, not an analytic saving.

For intermediate `m`, `Lambda_Y(m)` is an integer truncated-divisor selector and may have magnitude greater than one. There is no pointwise decay theorem hidden in (13).

The same calculation works for a smooth/dyadic lift weight: one merely replaces `Lambda_Y` by the exact finite divisor transform in (8). Hence artificial lift partitions can be recombined without changing the conclusion.

---

## 5. Conductor reciprocity: physical q-phase times a small-m phase

Write `q=dm`. CRT gives the exact identity
\[
\boxed{
 e_d(b\overline{ma})
 =e_q(b\bar a)
  e_m\!\left(-b\bar a\,\bar d\right),
}
\tag{16}
\]
where inverses are taken in the displayed moduli.

Therefore (13) becomes
\[
\boxed{
\mathcal L_{1<s\le Y}(q;a,b)
=-\mu(q)e_q(b\bar a)\,\Xi_Y(q;a,b),
}
\tag{17}
\]
with the exact small-divisor selector
\[
\boxed{
\Xi_Y(q;a,b)
:=
\sum_{\substack{m\mid q\\m>1}}
\frac{\Lambda_Y(m)}{\phi(m)}
 e_m\!\left(-b\bar a\,\overline{q/m}\right).
}
\tag{18}
\]

So conductor reciprocity does not produce a new independent long phase. It multiplies the original physical reciprocal kernel by a divisor-built periodic factor. For fixed `m`, the new factor has only fixed/polylogarithmic modulus.

This is still useful because it produces a theorem-facing additive coordinate with no character Cauchy and no primitive `m=1` face.

---

## 6. Route206 turns the polylog-lift problem into the proper-projector problem

Let `mathfrak G_{>1,<=Y}` denote the complete Route206/G492 linear aggregate with `1<s<=Y`, after recombining artificial lift partitions and retaining the legal physical localizers.

Let
\[
\boxed{
\begin{aligned}
\mathfrak C_{\rm proper}
:={}&
\sum_{\substack{dm\asymp Q\\m>1}}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{dm,h}(u)\\
&\hspace{7em}\times
 e_d\!\left(Nh\overline{mu}\right).
\end{aligned}
}
\tag{19}
\]
This is exactly the proper-divisor part of G463's primitive projector.

Equation (11), summed over the physical variables, gives the exact full-lift relation
\[
\mathfrak G_{s>1}^{\rm all}=-\mathfrak C_{\rm proper}.
\tag{20}
\]
Route206 proves that for every requested `A` one can choose `Y=L^{B(A)}` so that the tail `s>Y` is
\[
O_{A}(Q^2H L^{-A})
\tag{21}
\]
at the unnormalized theorem-facing scale. Hence
\[
\boxed{
\mathfrak G_{>1,\le Y}
=-\mathfrak C_{\rm proper}
+O_A(Q^2H L^{-A}).
}
\tag{22}
\]

This is the main parent-facing reduction from G517.

It shows that the nonprimitive polylog-lift problem is, up to arbitrary-log error, **equivalent to the proper primitive-projector correction**. Unlike the full primitive projector, this object has no original `m=1` physical face.

No estimate for (19) strong enough to delete it is proved here.

---

## 7. Exact fixed-lift obstruction: `q=3p`

The new proper-projector target is narrower, but it is not automatically small.

Take the infinite fixed-target family
\[
N=2^k,
\]
so `3` is always admissible on the primitive layer. Let
\[
q=3p,
\qquad p>3\text{ prime},
\qquad Y=3,
\]
and take units `a,b mod q`.

The only selected nonprimitive lift with `1<s<=3` is `s=3`, whose primitive conductor is `p`. Formula (13) has exactly two nonzero proper faces, `m=3` and `m=q`, and gives
\[
\boxed{
\mathcal L_{s=3}(3p;a,b)
=-\frac12 e_p\!\left(b\overline{3a}\right)
-rac1{2(p-1)}.
}
\tag{23}
\]
Therefore
\[
\boxed{
|\mathcal L_{s=3}(3p;a,b)|
\ge
\frac12-\frac1{2(p-1)}.
}
\tag{24}
\]
The right side tends to `1/2`.

This is a **kernel-level no-decay lemma**. It does not prove that the full `h,p_1,p_2,p` sum is large; those physical phases may still cancel. It proves the narrower statement needed here:

> no uniform deletion of fixed nonprimitive lifts can come from the coefficient `1/phi(s)`, from finite inclusion-exclusion, or from saying that the imprimitive conductor projector is small.

The rank calculation says the same thing. Primitive characters modulo the prime conductor `p` number `p-2`; induced to modulus `3p`, the `s=3` subspace therefore has relative rank
\[
\frac{p-2}{\phi(3p)}
=
\frac{p-2}{2(p-1)}
\longrightarrow\frac12.
\tag{25}
\]
So the selected small-lift projector is not a low-rank perturbation.

---

## 8. Literal fixed s remains a physical fixed-cofactor M2 theorem

For a fixed admissible `s_0>1`, reassembling the primitive characters at conductor `r` produces a top projector face
\[
\frac1{\phi(s_0)}
\sum_{r:\,rs_0\asymp Q}^{sf}
\mu(r)
\sum_{h,u}W
e_r\!\left(Nh\overline{s_0u}\right),
\tag{26}
\]
plus lower primitive-projector corrections.

For fixed `s_0`, `1/phi(s_0)` is a constant and the modulus remains
\[
r=Q/s_0=N^{1/2+o(1)}.
\]
Additive reciprocity changes (26) into a reciprocal sum modulo
\[
s_0u,
\qquad u=p_1p_2\asymp U,
\]
with inverse-variable length `Q/s_0` and the same material-frequency length `H`. The fixed cofactor changes no `N` exponent. The Route204/G462 source audit already shows that current arbitrary-composite Kloosterman inputs do not supply the required positive power in the balanced semiprime-modulus geometry.

Thus G517 finds no source-legal theorem that deletes even every fixed `s_0>1` component individually.

This does **not** rule out cancellation between different fixed lifts in the complete linear aggregate.

---

## 9. Sharp remaining theorem after G517

G492's remaining character theorem can be replaced, for the nonprimitive lifts, by the strictly more explicit additive proper-projector target.

A sufficient theorem is: for every requested fixed `A`, uniformly on compact M2 beta strips and in the fixed adversarial target,
\[
\boxed{
\mathfrak C_{\rm proper}
\ll_{A}Q^2H(\log N)^{-A},
}
\tag{27}
\]
with the inherited Route125 localizers and all exact coprimalities.

By (22), this deletes all `s>1` lifts. It leaves the primitive `s=1` face untouched, so it does **not** by itself delete M2.

Equivalently, one may seek the direct selector estimate obtained from (17)--(18):
\[
\boxed{
\sum_{q\asymp Q}^{sf}\mu(q)
\sum_{h,u}W_q(h,u)
 e_q(Nh\bar u)
\Xi_Y(q;u,Nh)
\ll_A Q^2H L^{-A}.
}
\tag{28}
\]
This formulation preserves the exact linear cross-lift cancellation before Cauchy.

The theorem is genuinely narrower than the full primitive M2 target because `Xi_Y`/`C_proper` has no `m=1` face. But fixed proper quotients remain present with constant-size coefficients, so G517 cannot derive (27) from current norm or projector technology.

---

## 10. Exact checker

`outputs/G517/checker.py` verifies the algebra independently on finite squarefree models.

Final output:

```text
ALL G517 EXACT CHECKS PASSED
reassembly/selector complex checks: 8320
selector combinatorial checks: 1092
max complex error: 6.329e-16
q=3p fixed-lift atom lower bounds:
(5, 0.375, 0.40558337700543345)
(7, 0.4166666666666667, 0.48826328274960246)
(11, 0.45, 0.4687824264013485)
(13, 0.4583333333333333, 0.48678630576911136)
(17, 0.46875, 0.4818134806262152)
(19, 0.4722222222222222, 0.48950321622836285)
```

The checker tests:

- all-lift reassembly (9);
- nonprimitive = negative proper projector (11);
- truncated selector identity (13);
- reciprocity selector (17)--(18);
- the finite divisor transform (12)--(15);
- the fixed `q=3p`, `s=3` formula (23).

These are finite algebraic checks, not an infinite analytic estimate.

---

## 11. Source/provenance ledger

Project inputs read independently:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Parent Route206, SHA-256 `3c015cc956e009b8cb7852cc600ff182b1cf0b99812c08384e75121709f40fc1`;
- G492 RESULT, SHA-256 `d099d91432ee1a3407c5edb0dd97cf0dcd76fa8b35068ae84d804021779ddb64`;
- Parent Route190, SHA-256 `92bc30a96972ec5575f51a46c63479c87dcf5a3e2738a8c2659b30981aa28707`;
- Parent Route194, SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`;
- Parent Route204, SHA-256 `72f6814c81327637c814ef99cd08c1e275a396e436037a1259d184a896f31f0f`;
- G478 RESULT, SHA-256 `32872271aa0c800f0f235fdca054a255a14185d0fbb452a62cbf7affd07dfcd7`;
- G448 RESULT, SHA-256 `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`;
- G462 RESULT, SHA-256 `5cf953e51d31926570b17b32aecc861bd22e8548f89b6667c71885613e301392`;
- G463 RESULT, SHA-256 `292a9944c5be4213ee831311fe7609eaa3dfd554ccb059368cebd0ee105fb471`.

Primary source independently inspected:

- Robert C. Vaughan, *Math 571 Chapter 5: The Large Sieve* (2025), Theorem 4, cached PDF SHA-256 `4661a4e7660609e2967b05e315a131634663eb1c168d6f562cc9b8ed3ea91a1c`; the theorem is the primitive-character multiplicative large sieve with `q/phi(q)` weight and `N+Q^2` conductor term. No new positive use beyond the already certified Route206/G492 large-sieve architecture is claimed in G517.

---

## 12. Classification

| Item | G517 verdict |
|---|---|
| weighted cross-lift transform (7) | **proved lemma** |
| all conductor lifts recover physical reciprocal kernel | **proved lemma** |
| all `s>1` lifts = negative proper primitive projector | **proved lemma** |
| primitive `m=1` face survives in the `s>1` aggregate | **NO; it cancels exactly** |
| finite cutoff selector `Lambda_Y` | **proved exact formula** |
| finite inclusion-exclusion restores a useful Möbius sign on `m<=Y` | **NO; coefficient is exactly constant `1`** |
| conductor reciprocity creates an independent long phase | **NO; physical q-phase factors out** |
| fixed `1/phi(s)` is asymptotically small | **NO** |
| small-lift projector is low rank | **NO; `q=3p,s=3` has rank density -> 1/2** |
| Route206 polylog `s>1` target equivalent to proper-projector correction up to arbitrary-log error | **YES** |
| current work proves proper-projector arbitrary-log saving | **NO / OPEN** |
| all `s>1` deleted | **NO** |
| primitive `s=1` / whole M2 | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G517 does not close the nonprimitive M2 lifts, but it changes their exact anatomy:

\[
\boxed{
\text{polylog nonprimitive lifts}
\quad\Longleftrightarrow\quad
-\text{ proper primitive-projector correction}
\quad(+\text{ arbitrary-log tail}).
}
\]

The troublesome original `m=1` M2 face is absent from this nonprimitive target. That is a genuine structural reduction beyond G492. The remaining obstruction is now a signed fixed-target proper-divisor reciprocal aggregate; fixed quotients such as `m=3` remain constant-strength, so a new phase-sensitive theorem is still required.

**Goldbach remains OPEN.**
