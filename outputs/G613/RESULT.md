# G613 RESULT — fully aligned H4 exceptional branch has an exact outer 1/L pole; p-adic/squarefree-g deletions do not remove the surviving core

Date: 2026-08-31
Durable child: `goldbach-g613-260831`
Logical session: `s_977fdc5b08c1f2d33f03b582`

## Verdict

**NEW EXACT OUTER-EULER-POLE LEMMA + EXACT COMPONENT DELETIONS / NO FULLY ALIGNED H4 DELETION. Goldbach remains OPEN.**

G613 attacks the hostile fully aligned H4 exceptional branch directly. Route273 was treated only as a candidate. Before reading G596, G613 independently froze the alignment/p-adic/sign anatomy in `PRELIM.md`; the later comparison agrees with G596's exceptional projector pole and same-character Fourier channel.

The new result is a further exact reassembly of the physical outer `u,g` signs.

Write the hostile-certified Route261 primitive-collapse row as
\[
Bu=ga,\qquad C=gc,\qquad M=c-an,
\qquad g=(Bu,C),\qquad (a,c)=1.
\tag{613.1}
\]
On the surviving primitive support, `g` is squarefree. Let `chi` be the possible primitive real exceptional character of conductor `q0` and simple real zero `beta0`. On the fully aligned branch
\[
\boxed{q_0\mid c=C/g,}
\tag{613.2}
\]
we have exactly
\[
\boxed{
\frac1{\phi(q_0)}
\sum_{r\bmod q_0}^{*}\chi(r)\chi(c-ar)
=\chi(-a),
}
\tag{613.3}
\]
including the primitive real 2-adic conductor cases. Thus the inner exceptional channel is maximally coherent.

Now split squarefree `u` uniquely as
\[
u=hv,
\qquad h\mid\operatorname{rad}(C),
\qquad (v,C)=1.
\tag{613.4}
\]
Then
\[
g=(Bh,C)=:g_h
\]
is independent of `v`, and the complete **bare outer exceptional coefficient** factorizes as
\[
\boxed{
\mu(u)\mu(g_h)g_h^{-i\tau}\chi(-Bu/g_h)
=A_\tau(h)\mu(v)\chi(v),
}
\tag{613.5}
\]
where
\[
A_\tau(h)=
\mu(h)\mu(g_h)g_h^{-i\tau}
\chi(-Bh/g_h).
\tag{613.6}
\]
Consequently, after imposing squarefree `g_h` and full alignment, the bare aligned outer Dirichlet series is
\[
\boxed{
F_\tau(s)
:=\sum_u\frac{\omega_\tau(u)}{u^s}
=\frac{E_{B,C,\chi,\tau}(s)}{L(s,\chi)},
}
\tag{613.7}
\]
with `E` a finite Euler product supported only on primes dividing the fixed target `C`.

The crucial point is that if the aligned support is nonempty, then
\[
\boxed{E_{B,C,\chi,\tau}(\beta_0)\ne0}
\tag{613.8}
\]
for every real `tau`. Hence
\[
\boxed{
\operatorname*{Res}_{s=\beta_0}F_\tau(s)
=
\frac{E_{B,C,\chi,\tau}(\beta_0)}{L'(\beta_0,\chi)}
e0.
}
\tag{613.9}
\]

Therefore the remaining outer physical signs `mu(u)mu(g)` and the variation `a=Bu/g` do **not** algebraically cancel the exceptional direction. They reorganize it into another `1/L(s,chi)` channel, up to a nonvanishing finite target Euler factor.

This strengthens the Route273/G596 obstruction but does **not** prove a complete third-pole H4 asymptotic: the actual physical exceptional main also contains `u`-dependent localized integrals, `(M,g)=1`, endpoints, and finite residue factors. Those must remain explicit in the next theorem.

G613 also obtains exact p-adic component deletions. For every `p|q0`, with
\[
e=v_p(q_0),\quad c_p=v_p(C),\quad b_p=v_p(B),
\quad \varepsilon_p=v_p(u)\in\{0,1\},
\]
full alignment plus squarefree `g` is locally equivalent to
\[
\boxed{
b_p+\varepsilon_p\le1,
\qquad
b_p+\varepsilon_p\le c_p-e.
}
\tag{613.10}
\]
In particular, a fully aligned row is empty if some `p|q0` has `b_p>=2` or `b_p>c_p-e`. These are genuine exact deletions. But on the surviving cases the local outer Euler factors are nonzero at `beta0`, so the p-adic restrictions do not remove the coherent core.

The weakest honest successor is therefore an **exceptional-main-aware signed outer theorem** for the exact `mu(v)chi(v)` family after the projector and long-`n` exceptional residues have been extracted. A theorem that estimates only the centered nonexceptional remainder is insufficient.

---

## 1. Certified primitive-collapse starting point

Hostile-certified Route261 gives, for every real material ratio frequency `tau`,
\[
\boxed{
\mathcal P_{Bu}^{(\tau)}(C-Bun)
=
1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M),
}
\tag{613.11}
\]
with the notation (613.1).

Thus:

1. nonsquarefree `g` vanishes before any exceptional analysis;
2. the physical Möbius sign `mu(g)` remains available before positive norms;
3. actual H4 has
   \[
   X=N^{o(1)},
   \tag{613.12}
   \]
   so the outer `u` family is genuinely subpower.

Route250 has already removed the ordinary principal ratio-Mellin density globally. The exceptional real-character pole is a different spectral component and cannot be absorbed into that centering.

---

## 2. Independent fully aligned character identity

Assume (613.2). Since `(a,c)=1`,
\[
(a,q_0)=1.
\]
For every unit `r mod q0`,
\[
\chi(c-ar)=\chi(-ar)=\chi(-a)\chi(r).
\]
Because a primitive real Dirichlet character has `chi(r)^2=1` on units,
\[
\frac1{\phi(q_0)}
\sum_{r}^{*}\chi(r)\chi(c-ar)
=\chi(-a).
\]
This proves (613.3) without splitting odd and even conductor parts.

The identity is stronger than an average estimate: the exceptional character phase is pointwise constant after multiplication by the same outer character.

**Classification:** `proved_lemma`.

---

## 3. The two already-visible exceptional residues do not cancel

For the primitive ratio projector,
\[
\mathcal P_1^{(\tau)}(M)
=\sum_{kE=M}\mu(E)\log k\,(k/E)^{i\tau}.
\]
Direct Dirichlet-series multiplication gives
\[
\boxed{
\sum_{M\ge1}
\frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
}
\tag{613.13}
\]
KMT's primary source gives the relevant exceptional zero as real and simple. Therefore (613.13) has a pole at
\[
s=\beta_0-i\tau
\]
with residue
\[
\boxed{
-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
}
\tag{613.14}
\]
At `tau=0`, this is exactly `-1`.

The aligned long outer Möbius direction is
\[
\mu(n)\chi(n),
\]
and
\[
\boxed{
\sum_{n\ge1}\frac{\mu(n)\chi(n)}{n^s}
=\frac1{L(s,\chi)}.
}
\tag{613.15}
\]
Thus it has residue
\[
1/L'(\beta_0,\chi)
e0.
\]
The two raw pole residues at `tau=0` multiply to
\[
\boxed{-1/L'(\beta_0,\chi),}
\tag{613.16}
\]
not to zero.

So there is no exact cancellation between the projector exceptional residue and the coherent `n`-exceptional residue. Any future physical asymptotic must retain their product main.

**Classification:** exact algebra plus the primary-source simple-zero input.

---

## 4. Exact p-adic alignment + squarefree-g anatomy

Fix `p|q0`. Let
\[
e=v_p(q_0),\quad c_p=v_p(C),\quad
b_p=v_p(B),\quad \varepsilon_p=v_p(u)\in\{0,1\}.
\]
Put
\[
t=b_p+\varepsilon_p=v_p(Bu).
\]
Full alignment requires
\[
e\le c_p-\min(t,c_p).
\tag{613.17}
\]
Since `e>=1`, (613.17) forces `t<c_p`, so `v_p(g)=t`. The squarefree support of `g` now gives `t<=1`, while alignment gives `t<=c_p-e`. Hence (613.10).

### Exact local cases

- `b_p>=2`: empty;
- `b_p>c_p-e`: empty;
- `b_p=1`: `p∤u` is forced and `c_p>=e+1` is necessary;
- `b_p=0, c_p=e`: `p∤u` is forced;
- `b_p=0, c_p>=e+1`: both local choices `p∤u` and `p|u` may survive.

For a primitive real character, the only nontrivial 2-primary conductor exponents are `e=2` or `e=3`; the same valuation proof applies without change.

This yields real component deletions, but not a quantitative whole-branch saving. In particular, forcing `p∤u` need not cost a logarithmic factor on a short/subpower `u` packet.

**Classification:** `proved_lemma`.

---

## 5. Target-sharing primes neutralize rather than generate Möbius cancellation

For squarefree `u`, define
\[
h=(u,\operatorname{rad}(C)),
\qquad v=u/h.
\]
Then `h|rad(C)` and `(v,C)=1`. Since `v` contains no target prime,
\[
(Bu,C)=(Bh,C)=g_h.
\]
Consequently
\[
\begin{aligned}
&\mu(u)\mu(g_h)g_h^{-i\tau}\chi(-Bu/g_h)\\
&\quad=
\left[
\mu(h)\mu(g_h)g_h^{-i\tau}
\chi(-Bh/g_h)
\right]
\mu(v)\chi(v),
\end{aligned}
\]
which is (613.5).

A prime of `u` shared with `C` can enter both `u` and `g`; its two Möbius signs then multiply to `+1`, and that prime can disappear from `a=Bu/g`. Thus the physical `mu(u)mu(g)` pair is not generically a source of two independent random signs.

The genuinely moving target-coprime direction is exactly `mu(v)chi(v)`.

**Classification:** `proved_lemma`.

---

## 6. Outer aligned Euler-pole theorem

Define
\[
\omega_\tau(u)
:=
1_{\mu^2(u)=1}
1_{\mu^2((Bu,C))=1}
1_{q_0\mid C/(Bu,C)}
\mu(u)\mu((Bu,C))(Bu,C)^{-i\tau}
\chi(-Bu/(Bu,C)).
\tag{613.18}
\]
This is intentionally the **bare arithmetic coefficient** before the later `(M,g)=1` and localized double-residue weights.

Using Section 5,
\[
F_\tau(s)
=\sum_{h\in\mathcal H_{al}}
A_\tau(h)h^{-s}
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}.
\tag{613.19}
\]
For `Re(s)>1`,
\[
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}
=
\prod_{p\nmid C}(1-\chi(p)p^{-s})
=
\frac1{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
\tag{613.20}
\]
This proves (613.7).

### Why the finite factor cannot kill the real exceptional zero

The aligned set of `h` is defined by local squarefree/alignment conditions, so the finite `h`-sum factors over `p|C`. At one such prime, the allowed exponent set is a nonempty subset of `{0,1}`. Every allowed local coefficient has modulus one. The local polynomial is therefore either one nonzero monomial or
\[
A_0+A_1p^{-s},
\qquad |A_0|=|A_1|=1.
\]
For real `sigma>0`,
\[
|A_0+A_1p^{-\sigma}|
\ge1-p^{-\sigma}>0.
\]
Also `1-chi(p)p^{-sigma}` is nonzero. Hence (613.8) follows, and so does the nonzero residue (613.9).

### Meaning

This is an exact no-free-lunch result for the proposed outer-sign escape:

\[
\boxed{
\text{aligned outer }\mu(u)\mu(g)\text{ reassembly}
\quad\rightsquigarrow\quad
\frac{\text{nonzero finite Euler factor}}{L(s,\chi)}.
}
\]

It does **not** establish a lower bound for the physical H4 sum and does not prove a full triple-residue asymptotic.

**Classification:** `proved_lemma`.

---

## 7. Clean hostile witness

On a subcomponent with
\[
q_0\mid C,\qquad (B,C)=1,\qquad (u,C)=1,
\]
we have `g=1`, so
\[
\omega_\tau(u)=\chi(-B)\mu(u)\chi(u),
\]
independent of `tau` at the outer `g` factor. Its Dirichlet series is
\[
\boxed{
\chi(-B)\frac1{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
}
\tag{613.21}
\]
The finite factor is nonzero at `beta0`.

Thus p-adic sieving can leave a completely clean `mu chi` pole rather than delete the branch.

This is a structural witness only; the complete H4 physical main still contains its localized weights.

---

## 8. Why subpower u does not close the branch

Actual H4 satisfies
\[
X\le \exp((\log\log(3N))^3)=N^{o(1)}.
\]
Therefore the `u` family cannot produce a new fixed positive power of `N` merely from its length.

More importantly, the sequence is not an ordinary Möbius sequence to which one may automatically assign Mertens cancellation. On the aligned branch its natural target-coprime component is `mu(v)chi(v)`, whose Dirichlet series has the exceptional pole itself.

Thus a theorem which says “sum the remaining Möbius sign over the subpower variable” without extracting the exceptional main is not source-legal.

---

## 9. Exact weakest signed outer theorem after G613

Let `u=hv`, `g_h=(Bh,C)` as above. Let
\[
\mathcal J_{\tau,h}(v;C)
\]
denote the **fully localized physical exceptional double-residue density** obtained after extracting the projector exceptional pole and the long-`n` `mu(n)chi(n)` pole, including:

- the correct `q0/phi(q0)` progression density;
- the inherited `(M,g_h)=1` condition;
- the factor/ratio localizer;
- endpoint restrictions;
- all finite gcd/residue factors.

The aligned branch has the exact theorem-facing shape
\[
\boxed{
\mathcal E_{al}^{(\tau)}
=
\sum_{h\in\mathcal H_{al}}
A_\tau(h)
\sum_{\substack{v\asymp X/h\\(v,C)=1}}
\mu(v)\chi(v)
\mathcal J_{\tau,h}(v;C).
}
\tag{613.22}
\]

The weakest honest successor theorem must be exceptional-main aware. One sufficient formulation is:

1. uniformly extract the additional `v`-exceptional main forced by the `1/L(s,chi)` pole in (613.22), with an `O_A(XY(\log N)^{-A})` centered remainder; and
2. prove that the **complete explicit aligned main**, after the finite `h`, material-`tau`, and parent-route restoration, either cancels by an exact identity or is itself `O_A(XY(\log N)^{-A})`.

Equivalently, one may directly prove
\[
\boxed{
\int \widehat F(\tau)\,
\mathcal E_{al}^{(\tau)}\,d\tau
\ll_A XY(\log N)^{-A},
}
\tag{613.23}
\]
but only if the proof retains and estimates the exceptional pole contribution rather than deleting it by centering.

A theorem controlling only the nonexceptional remainder does not close the aligned branch.

---

## 10. What is deleted and what survives

### Exact deletions proved / inherited safely

The fully aligned component is empty when:

1. `g=(Bu,C)` is nonsquarefree (Route261);
2. for some `p|q0`,
   \[
   v_p(B)\ge2;
   \]
3. more generally, for some `p|q0`,
   \[
   v_p(B)>v_p(C)-v_p(q_0).
   \]

Within a surviving aligned row, the local choices of whether `p|u` are exactly classified by (613.10).

G596 additionally identifies further exceptional-channel zero/nonunit faces; G613 does not need those to prove the new outer-pole lemma.

### Surviving hard core

The hard core has
\[
q_0\mid C/g,\qquad
\mu^2(g)=1,\qquad
(M,gq_0)=1,
\]
with nonempty local support. On this core:

- the inner Fourier coefficient has magnitude one;
- projector and `n` exceptional residues do not cancel;
- the bare outer `u,g` coefficient has another nonzero `1/L(s,chi)` pole;
- no checked theorem controls the fully localized physical outer main with the requested arbitrary-log saving.

No whole H4 component is deleted.

---

## 11. Finite diagnostics

`outputs/G613/checker.py` is diagnostic only. The final run covers positive and negative fundamental-discriminant models, including odd real characters and primitive 2-adic conductors.

It reports:

```text
HV_FACTORIZATION_CASES 1576
PADIC_CLASSIFICATION_CASES 2196
ALL_G613_DIAGNOSTICS_PASSED
```

The checker also confirms nonvanishing of representative local aligned factors at a sample real `beta` and nonzero material `tau`.

No finite computation is used as proof of an infinite Goldbach statement.

---

## 12. Claim classification

| Claim | G613 classification |
|---|---|
| Route261 all-tau primitive collapse | **hostile-certified input** |
| full alignment `q0|c` gives `kappa=chi(-a)` including 2-adic cases | **proved independently** |
| projector exceptional residue formula | **proved exact algebra + KMT simple-zero input** |
| projector and outer-`n` residues cancel at `tau=0` | **NO; product is nonzero** |
| p-adic criterion (613.10) | **proved exact** |
| `v_p(B)>=2` at some `p|q0` deletes fully aligned branch | **proved component deletion** |
| target-sharing primes create independent Möbius oscillation | **NO; they can neutralize through `g`** |
| h-v factorization (613.5) | **proved exact** |
| bare aligned outer series is `E/L` | **proved exact** |
| finite Euler factor can vanish at real exceptional zero on nonempty aligned support | **NO; proved nonvanishing** |
| outer `mu(u)mu(g)` automatically kills exceptional main | **NO; exact pole persists** |
| complete physical H4 has a proved third-pole asymptotic | **NO; not claimed** |
| subpower `u` length alone gives arbitrary-log deletion | **NO** |
| current Guo/KMT input deletes fully aligned branch | **NO; this is precisely the exceptional branch** |
| successor theorem (613.22)–(613.23) | **OPEN / sufficient target** |
| whole H4 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 13. Provenance

Frozen independent pre-unblinding note:

- `PRELIM.md`: `8dfe21cbb2e6b1fb5d43204c3c4a3e6a71b13b863c090365d0ea46feb5cc9735`.

Project/source hashes:

- `tasks/G613.md`: `bf5e60900b3ffe2eb957873e1cfb3cc2781dc70f3e3e9c0eba1937645e0a0b3c`;
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route261: `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`;
- candidate Route273: `09beb913db90973fbccfe7fb585c0edec95b499a5e6c05a1b3d5962e9eb31ea2`;
- G596 RESULT: `3a71e0842c8cb1e529e17d09f20fc9d003ae103b8625b6919bbf18fb883d8bf6`;
- G538 RESULT: `e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`;
- Guo v3 exceptional section: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`;
- Guo v3 introduction: `cd00415c9738caa2a92c231e2670442a52648b66f686f65c6891f8f289e9dd2f`;
- KMT `mainthms.tex`: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`;
- KMT `multiplicative.tex`: `e40aabffe29a72de54ee4c898b803c13fd4cde0f2bee7cc973d0022fe3bd19f0`.

No Lean/lake command was used. No push was performed. All G613-owned writes are under `outputs/G613/`.

## Bottom line

The fully aligned H4 exceptional branch is not rescued by the remaining outer Möbius signs. After exact gcd stripping, the target-sharing part is finite and the moving target-coprime part is literally `mu(v)chi(v)`. The corresponding bare outer Dirichlet series has the same exceptional `1/L(s,chi)` pole with a **provably nonzero finite Euler factor**.

Thus the next theorem must explicitly extract and control the aligned exceptional outer main; it cannot silently treat it as an error. G613 supplies exact p-adic/squarefree-g component deletions and a sharper theorem interface, but no whole H4 deletion.

**Goldbach remains OPEN.**
