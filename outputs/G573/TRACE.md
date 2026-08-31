# G573 TRACE — blind hostile duplicate of G568 primitive-collapse lemma

Date: 2026-08-31
Durable child: `goldbach-g573-260831`
Logical session: `s_1dc446e755fee93a3e653ba9`

## Protocol / blindness record

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G573.md` first.
- The initially guessed legacy durable id `goldbach-g573-260830` was absent; the current-batch id `goldbach-g573-260831` bound successfully.
- Strict blindness was observed: **no `outputs/G568` and no synthesis derived from G568 was read before the provisional result was frozen**.
- Required independent inputs read before provisional freeze:
  - `outputs/G552/RESULT.md`, SHA-256 `405ea4596ce9363829ee95174c141d8b79cbe2bca9d0fd152a8154d0553a5194`;
  - `outputs/G538/RESULT.md`, SHA-256 `e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`;
  - Guo v3 primary introduction, SHA-256 `cd00415c9738caa2a92c231e2670442a52648b66f686f65c6891f8f289e9dd2f`;
  - Guo v3 exceptional-modulus section, SHA-256 `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`;
  - KMT primary `intro.tex`, SHA-256 `b6372366f0822df876f3e749f6ee9990763873f2901977187b6b5945a0ddb5ce`;
  - KMT `linnik.tex`, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`;
  - KMT `multiplicative.tex`, SHA-256 `e40aabffe29a72de54ee4c898b803c13fd4cde0f2bee7cc973d0022fe3bd19f0`.
- Wrote and ran the independent exact checker before reading G568.
- Froze `PROVISIONAL.md` read-only before opening G568. Provisional SHA-256:
  `269ae21024e5b584b559d04181bf676c07c1755b07d7ae28f9a66e02ce3f6569`.
- Only after that freeze was `outputs/G568/RESULT.md` read; its SHA-256 is
  `f789be7bb4de02e5c17b65a472ced65550a43176a64a5507137bf12aef48cb90`.

No Lean/lake. No push.

---

## Independent derivation

Start from G552's completed d=1 divisor correction. Put

\[
q=Bu,
\qquad m=C-qn>0,
\qquad g=(q,C)=(q,m).
\]

The completed divisor piece is

\[
\sum_{r\mid g}\mu(r)\Lambda(m/r),
\]
plus the exact endpoint atom

\[
\mathbf1_{m\mid q}\mu(m)\log m.
\]

Write

\[
q=gA,
\qquad C=gC_0,
\qquad (A,C_0)=1,
\qquad G=g/r.
\]

Then

\[
\frac mr
=\frac Cr-\frac qr n
=G(C_0-An).
\tag{T1}
\]

### Exact primitive-collapse implication

Take `r<g` with `mu(r)!=0`. If

\[
\Lambda(G(C_0-An))\ne0,
\]

then

\[
G(C_0-An)=p^j
\]
for some prime p and j>=1. Since G>1 divides p^j,

\[
\boxed{G=g/r=p^a}
\]
for some a>=1. Since the quotient of two powers of one prime is again a power of that prime,

\[
\boxed{C_0-An=p^b}
\]
for some b>=0, with the same p. This is exact.

Thus any r<g with g/r not a prime power is identically zero on the von Mangoldt support.

### Exact structure of admissible r

Because `mu(r)!=0`, r is squarefree. Write

\[
g=\prod_p p^{e_p}.
\]

If g/r=q^a is a prime power, every p!=q dividing g must have e_p=1 and p must divide r. For q itself, r may omit q, leaving exponent e_q, or include q when e_q>=2, leaving exponent e_q-1. Therefore the number of possible nonprimitive r is at most

\[
2\omega(g).
\]

If g is squarefree, this sharpens exactly to

\[
\boxed{r=g/p\quad(p\mid g)}.
\]

If g is not squarefree, the primitive coefficient `mu(g)` is zero, so the primitive r=g face does not exist at all.

### Nonprimitive mass

For fixed u and admissible r, write g/r=p^a. Nonzero terms require

\[
C_0-An=p^b,
\qquad b\ge0.
\]

There is at most one n per b, and b=O(log C_0/log p). Every nonzero Lambda weight equals log p. Hence fixed-(u,r) absolute mass is O(log N). Summing admissible r gives

\[
O(\omega(g)\log N)=N^{o(1)}
\]
per u, and across u~X gives

\[
X N^{o(1)}.
\]

Since X=N^{o(1)} and Y is macroscopic in the heavy H4 ancestry, this is fixed-power negligible relative to XY.

### Unique macroscopic primitive face

The only divisor with residual gcd G=1 is r=g. It survives iff g is squarefree. On a fixed gcd layer `(Bu,C)=g`, set

\[
a_u=Bu/g,
\qquad c=C/g.
\]

Then `(a_u,c)=1`, and the primitive face is

\[
\mu(g)
\sum_{u\asymp X\atop(Bu,C)=g}\mu(u)
\sum_{n\asymp Y}\mu(n)
\Lambda(c-a_un)W_{u,n}.
\tag{T2}
\]

For one frozen u, this is the fixed reflected Möbius-prime correlation

\[
\sum_n\mu(n)\Lambda(c-a n)W(n),
\qquad (a,c)=1.
\]

Equivalently, after p=c-an,

\[
\sum_{p\equiv c\pmod a}
(\log p)\mu((c-p)/a)\widetilde W(p).
\]

This is the unique macroscopic completed divisor face per u. Across the complete u-family, it is safest to partition by the fixed divisor layer g|C; then c=C/g is genuinely fixed on each layer.

### Higher prime powers on the primitive face

The contribution from p^k, k>=2, is bounded by

\[
\sum_{k\ge2}\sum_{p^k\le c}\log p
\ll c^{1/2}(\log c)^2.
\]

For each prime power there is at most one n solving c-a n=p^k. Since c=Y N^{o(1)} in the heavy H4 ancestry, summing u gives

\[
X Y^{1/2}N^{o(1)},
\]
fixed-power negligible relative to XY.

### Endpoint atom

On the macroscopic heavy bulk, m=kE~C while q=Bu<=BX=N^{o(1)} and C is macroscopic. Hence m>q for large N, so the endpoint condition m|q is impossible. The atom is absent on the assigned bulk, but remains an exact guardrail outside this size-separated region.

### Good arithmetic propagation

Guo's exceptional shift structure is

\[
\mathcal E_R
=\{h:q_0/(q_0,h)\le\Omega\}.
\]

Assume the G538/G552 good branch

\[
\rho_C=q_0/(q_0,C)>\Omega.
\]

Since g|C,

\[
(q_0,C/g)\mid(q_0,C),
\]
so

\[
q_0/(q_0,C/g)
\]
is a multiple of rho_C and therefore also exceeds Omega. Thus every surviving primitive target c=C/g is arithmetically nonexceptional in the exact Guo/KMT sense.

This is only exceptional-main cleanup; it is not a cancellation theorem for (T2).

---

## Primary theorem-interface audit

### Guo v3

The primary Section 9 proves that all KMT calls can be organized by one Landau--Page conductor q0 and that the exceptional shift set is exactly controlled by q0/(q0,h)<=Omega. It also states the outer-uniform progression Fourier theorem after excluding that set.

This source supports only the arithmetic conclusion that c=C/g has no exceptional KMT real-character main on the good branch. It does **not** state a pointwise estimate for

\[
\sum_n\mu(n)\Lambda(c-an).
\]

### KMT

KMT's main variance/deviation theorems subtract the most-correlated character main and average over interval starts and/or residue classes. Their Möbius corollary explicitly excludes multiples of one possible exceptional modulus because Siegel zeros can bias Möbius in progressions.

This validates the need to retain/remove the real-character main carefully. It is not a fixed reflected Möbius-prime theorem and does not close (T2).

### No silently imported closure theorem

No positive theorem beyond the above exceptional-character arithmetic is used. In particular, the final reflected correlation remains an **open analytic theorem target**. G552's separate ratio-Mellin warning also remains: even a completed untwisted estimate for (T2) does not automatically control one original physical `(K,Q)` factor cell.

---

## Exact checker

`outputs/G573/check_primitive_collapse.py` exhaustively verifies:

1. for small Bu,C,n, every nonzero r<g term with mu(r)!=0 has g/r a prime power, and the residual C0-An is a power of the same prime;
2. when g is squarefree, the admissible nonprimitive r are exactly g/p;
3. for general g, the number of admissible nonprimitive r is at most 2 omega(g);
4. the completed projector identity including the endpoint atom.

Output:

```text
nonprimitive classified cases: 6041
eligible-r structure through g<500: PASS
completed projector endpoint identity: PASS
ALL G573 INDEPENDENT ALGEBRA CHECKS PASS
```

Finite checks are diagnostic only; the displayed algebraic proofs are exact.

---

## Post-freeze comparison with G568

After the independent provisional freeze, G568 was read. Its primitive-collapse lemma, squarefree condition, prime-power sparsity, endpoint handling, good-arithmetic propagation, and exact remaining fixed-target Möbius-prime theorem all agree with the independent derivation.

Two harmless sharpenings from G573:

1. if g is squarefree, the surviving nonprimitive divisors are exactly `r=g/p`;
2. for general g there are at most `2 omega(g)` admissible nonprimitive r with `mu(r)!=0` and g/r a prime power.

These sharpen the bookkeeping but do not repair or alter G568's mathematical conclusion.

**Final hostile duplicate verdict: PASS.**

Goldbach remains OPEN.
