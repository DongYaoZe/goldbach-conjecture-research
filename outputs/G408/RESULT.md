# G408 RESULT — independent hostile certification of the reduced complementary-modulus H4 collar

Date: 2026-08-30  
Durable child: `goldbach-g408-260830`  
Logical session: `s_277385cff6f121a15e7b0583`

## Verdict

**PASS / independent hostile certification of the broader noncoprime reduced-complementary-modulus collar lemma.** G408 independently reconstructed the Route127/144 pivotal normalization and proved the requested arbitrary-log deletion **before** reading G398 or Route164. The blind provisional derivation was frozen at

`outputs/G408/PROVISIONAL.md`, SHA-256

`8691493CA05D2701CBC9D515B7E7DFA99861A0200F5693F5A37F620177E49AA4`.

Only after that freeze were `outputs/G398/{PROVISIONAL,RESULT,TRACE}.md` and Route164 opened. The comparison found substantive agreement on every requested gcd layer, theorem-facing modulus, Route127 actual-modulus factorization, finite-prime deletion, long/compressed length split, Rankin/Euler ledgers, Abel variation, threshold, and scope.

Therefore the specific promotion blocker recorded in Route164 — **lack of an independent hostile duplicate of the noncoprime `E`-version** — is now discharged. The parent may promote Route164 from candidate to a **HOSTILE-CERTIFIED PARTIAL LEMMA**.

This remains only an H4 partial deletion. It does not control the ultra-short collar or the large reduced-complementary-modulus complement. **Goldbach remains OPEN.**

---

## 1. Starting point and exact variables

Inside the exact Route127 derivative Type-II pivotal representation write

\[
q=p^e v h,
\qquad A:=p^e h,
\qquad q=Av,
\]
with the inherited pivotal restrictions and equation

\[
dk+Avm=N.
\tag{1}
\]

On a nonzero Möbius term put

\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\tag{2}
\]

Because `d,m` are squarefree on support, `g,D,n` are pairwise coprime and

\[
\mu(d)\mu(m)=\mu(D)\mu(n).
\tag{3}
\]

Equation (1) becomes

\[
Dk+Anv=N/g,
\tag{4}
\]
so every nonempty tuple has `g|N`.

---

## 2. Forced gcd layers and the actual theorem-facing modulus

Set

\[
F:=(D,A),
\qquad D=FD_1,
\qquad A=FA_0.
\tag{5}
\]

Solvability of (4) forces

\[
F\mid N/g.
\]

After division,

\[
D_1k+A_0nv=N/(gF),
\qquad (D_1,A_0n)=1.
\tag{6}
\]

Now define

\[
H:=\gcd\!\left(D_1,\frac{N}{gF}\right).
\tag{7}
\]

Reducing (6) modulo `D_1` and using `(D_1,A_0n)=1` gives the exact identity

\[
(D_1,v)=H.
\]

Thus `H|v`; write

\[
v=Hw.
\]

The reduced complementary modulus is

\[
\boxed{
E:=D_1/H
=
\frac{D/(D,A)}
{\gcd\!\left(D/(D,A),\,N/(g(D,A))\right)}.
}
\tag{8}
\]

Writing

\[
C:=N/(gFH),
\]
we obtain

\[
Ek+A_0nw=C,
\qquad (E,A_0nC)=1.
\tag{9}
\]

Hence

\[
\boxed{
w\equiv C(A_0n)^{-1}\pmod E}
\tag{10}
\]

is one **reduced** residue class. This independently confirms the exact `E` proposed in the G408 task.

The forced `H` layer also cancels from the Möbius sign:

\[
\boxed{
\mu(v)\mu(d)\mu(m)
=\mu(F)\mu(E)\mu(n)\mu(w).
}
\tag{11}
\]

Thus raw `D=d/g` is generally **not** the theorem-facing modulus outside the coprime sector; the correct modulus is `E`.

---

## 3. Second gcd normalization and Route127 actual modulus

One further normalization is necessary because the inherited Type-II projector depends on `d/(d,q)` and `(g,q)` may still vary with `w`.

Put

\[
T=(g,A),
\qquad g=Tg_1,
\tag{12}
\]
then freeze

\[
J=(g_1,w),
\qquad w=Ju,
\qquad G=g_1/J.
\tag{13}
\]

Because `g` is coprime to `D`, it is coprime to `F,H,E`; exactness of the gcd layers gives all needed coprimalities. Equation (9) becomes

\[
Ek+A_0nJu=C,
\tag{14}
\]
with

\[
\boxed{
u\equiv C(A_0nJ)^{-1}\pmod E,}
\tag{15}
\]

and the remaining finite-prime restriction may be recorded as

\[
(u,pHg_1)=1.
\tag{16}
\]

The free sign is ordinary Möbius:

\[
\mu(v)\mu(d)\mu(m)
=\mu(F)\mu(E)\mu(J)\mu(n)\mu(u).
\tag{17}
\]

Finally,

\[
(D,q)=FH,
\qquad
(g,q)=TJ,
\]
so

\[
\boxed{
\frac d{(d,q)}
=\frac{gD}{TJFH}
=GE.
}
\tag{18}
\]

This independently confirms the second exact identity requested by G408.

After `(F,H,T,J,E,G)` are fixed, the Route127 survivor condition

\[
\frac d{(d,q)}>
\sqrt{N/q}\,\bigl(\log(N/q)\bigr)^{-B_\partial}
\]
becomes only a lower interval endpoint in the free variable `u`, since `q=AHJu` and the right-hand side is decreasing in `u` throughout the subpower physical `q` range. The pivotal collar, dyadic block, `q<=Q_\partial`, and positivity of `k` likewise give interval cuts only.

The archimedean weight

\[
\log k=
\log\frac{C-A_0nJu}{E}
\tag{19}
\]

is monotone and has endpoint size plus total variation `O(log N)`, so Abel summation costs one logarithm.

---

## 4. Primary analytic input

G408 independently checked the project copy of

M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. **33** (2018), 111–123.

PDF SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Printed p.114 records the classical small-modulus estimate: for every fixed `K`, uniformly for

\[
q\le(\log x)^K
\]

and **all** residue classes,

\[
\sum_{n\le x\atop n\equiv a(q)}\mu(n)
\ll_K x\exp(-c_K\sqrt{\log x}).
\tag{20}
\]

Printed p.115 Proposition 3 is the all-residue maximal Möbius Bombieri–Vinogradov theorem already inherited by Route127.

No average over the fixed Goldbach target `N` is used.

---

## 5. Finite-prime coprimality removal

For the normalized inner sum let

\[
B_0:=pHg_1.
\]

Then `(B_0,E)=1`. Use the exact convolution identity

\[
\boxed{
\mu(n)1_{(n,B_0)=1}
=(\mu*\rho_{B_0})(n),
}
\tag{21}
\]

where `rho_{B_0}` is the indicator of the multiplicative semigroup generated by primes dividing `B_0`.

Thus a Möbius progression with the finite-prime exclusions in (16) is a sum of ordinary Möbius progressions after extracting a `B_0`-smooth semigroup factor. Splitting that factor at the square root of the free length gives:

- on the long-inner side, apply (20) to ordinary Möbius in one residue class mod `E`;
- on the large semigroup-factor side, use Rankin and the reciprocal Euler product.

Crucially, the loss is **not** `2^{\omega(B_0)}`. The relevant reciprocal mass is

\[
\prod_{\ell\mid B_0}(1-1/\ell)^{-1}
\]

and the Rankin-shifted version. All primes apart from the one pivotal prime lie in fixed-target divisor packets, so their total logarithmic budget is at most `O(\log N)`. With Rankin exponent of order `1/\log\log N`, the resulting Euler products are only powers of `\log\log N`.

Consequently, for fixed `K` and sufficiently long normalized free scale `U`, uniformly over the reduced residue and interval endpoints,

\[
\sum_{u\le X\atop u\equiv b(E),(u,B_0)=1}\mu(u)
\ll_K
U(\log\log N)^{O_K(1)}
\exp(-c'_K\sqrt{\log U}).
\tag{22}
\]

Abel summation against (19) adds one factor `L=\log N`.

---

## 6. Long/compressed free-length split

For an original dyadic pivotal collar

\[
v\asymp V,
\]

the genuinely free normalized length is

\[
\boxed{U=V/(HJ).}
\tag{23}
\]

Fix a desired final saving exponent `S>0` and a reduced-modulus exponent `K>0`. Assume

\[
\boxed{
V\ge\exp\!\left(C_{S,K}(\log\log(3N))^2\right),
\qquad
E\le(\log V)^K.
}
\tag{24}
\]

Choose `C_{S,K}` large enough and split into:

1. **long normalized length**: `U` is at least an exponential scale `exp(c C_{S,K}(loglog N)^2)`;
2. **compressed normalized length**: otherwise the forced product `HJ=V/U` is exponentially large on the same `loglog^2 N` scale.

### Long branch

The small-modulus estimate (20), the exact finite-prime removal above, and Abel summation give exponential decay in `sqrt(log U)`. Since

\[
\sqrt{\log U}\gg_{S,K}\log\log N,
\]

choosing `C_{S,K}` sufficiently large beats any prescribed fixed power of `L^{-1}` after all poly-`loglog N` family costs are restored.

### Compressed branch

Use the trivial `u` bound. The count carries a reciprocal factor `1/(HJ)`. Since `HJ` is now exponentially large, Rankin over the fixed-target divisor states gives

\[
(HJ)^{-1}
\quad\leadsto\quad
L^{-cC_{S,K}}
(\log\log N)^{O(1)},
\]

again yielding any prescribed fixed power of `L^{-1}` after `C_{S,K}` is enlarged.

Thus neither severe `H` compression nor severe `J` compression destroys the saving: large compression itself pays through the reciprocal forced-divisor ledger.

---

## 7. Full outer-family and pivotal-nonuniqueness ledger

Signs are kept until the one-variable Möbius estimate is used. Only afterward are the outer representation families restored absolutely.

For each `A=p^eh`, the forced factor `F=(D,A)` is squarefree and divides `rad(A)`. Paying all such possibilities and the nonunique pivotal/smooth representation gives the reciprocal Euler ledger

\[
\boxed{
\sum_{p\le R}\sum_{e\ge1}
\sum_{P^+(h)\le R}
\frac{(\log p)2^{\omega(p^eh)}}{p^eh}
\ll(\log R)^3.
}
\tag{25}
\]

Further costs are:

- at most `(log V)^K` reduced moduli `E`;
- `O(log R)` dyadic `V` blocks;
- harmonic sums over `g,H,J` supported by the fixed target, each producing only powers of `loglog N`;
- the finite-prime Euler products from §5, likewise poly-`loglog N`.

Since

\[
\log R=(\log\log(3N))^3,
\]

all outer costs are only fixed powers of `loglog N` and are swallowed by the long-branch exponential decay or compressed-branch Rankin factor.

Therefore:

\[
\boxed{
\mathcal T_{\partial}^{\mathrm{red\,comp}}(N)
\ll_{S,K}N(\log N)^{-S}
}
\tag{26}
\]

for the complete normalized pivotal Type-II sector satisfying (24).

---

## 8. Exact lower scale supplied by this mechanism

The p.114 source error is

\[
\exp(-c\sqrt{\log U}).
\]

To beat an arbitrary prescribed `L^{-S}`, one needs

\[
\sqrt{\log U}\gg_S\log L,
\]

which is precisely the order

\[
\boxed{
\log V\gg_{S,K}(\log\log N)^2
}
\tag{27}
\]

after restoring compressed gcd layers.

Thus `sqrt R` is not the analytic boundary. Every fixed-power collar `V>=R^\delta`, `delta>0`, is eventually covered. But this theorem interface does **not** supply arbitrary-log-in-`N` saving when

\[
\log V=o((\log\log N)^2).
\]

For example a merely polylogarithmic `V` is below what the classical error in (20) can turn into arbitrary powers of `log N`.

This is a theorem-interface limitation, not a lower bound for the actual H4 contribution.

---

## 9. Independent finite verification

`outputs/G408/CHECKER.py` independently enumerated exact finite solutions and, after the full second gcd normalization, verified simultaneously:

- the `g,D,n` decomposition;
- forced `F|N/g`;
- forced `H|v`;
- the reduced equation and residue modulo `E`;
- the `T,J,G,u` normalization;
- all relevant coprimalities;
- `(D,q)=FH` and `(g,q)=TJ`;
- the exact sign identity;
- the exact actual-modulus identity `d/(d,q)=GE`.

Latest output:

```text
OK fully normalized tuples 145255
```

This verifies finite algebra only; (26) is the analytic argument above from the primary Möbius-in-AP estimate, exact finite-Euler-factor expansion, Abel summation, and Rankin/Euler ledgers.

---

## 10. Blind independence and G398/Route164 comparison

G408 froze its independent provisional derivation before opening the forbidden comparison material. Frozen SHA-256:

`8691493CA05D2701CBC9D515B7E7DFA99861A0200F5693F5A37F620177E49AA4`.

After freeze, G408 read G398 and Route164.

G398 RESULT SHA-256:

`4B1F414CBFCF852D96592A04517A869C9E626B2697A99A67FC58984C3D94A721`.

Route164 SHA-256:

`01177A41E8A825D7FCF3EECAD5129C4B50245DAADD89CBC8E06B08E5101795AE`.

The notation corresponds exactly:

- G408 `F` = G398 `c`;
- G408 `H` = G398 `r`;
- G408 `J` = G398 `s`;
- G408 `g_1` = G398 `G_0`;
- G408 `G=g_1/J` = G398 `G_0/s`.

G398 uses `(g,A_0)` where G408 used `(g,A)`; these are equal because `F|D` and `(g,D)=1`, hence `(g,F)=1`.

No substantive mismatch was found. The two proofs choose slightly different equivalent long/compressed cut points but obtain the same forced-gcd mechanism, same source-facing threshold, and same family ledger.

Accordingly, G408 is the requested **independent hostile duplicate** of the new noncoprime scope.

---

## 11. Final classification

- Exact reduced complementary modulus `E` in (8): **PROVED EXACTLY / independently duplicated**.
- Claim that raw `D=d/(d,m)` is always the theorem-facing modulus: **FALSE outside the coprime sector**.
- Exact Route127 factorization `d/(d,q)=GE`: **PROVED EXACTLY / independently duplicated**.
- Route127 gate after full normalization: **interval cut in the free Möbius variable**.
- Finite-prime coprimality removal via ordinary Möbius + Euler semigroup: **PASS**.
- Long normalized free-length branch: **PASS**.
- Compressed forced-gcd branch: **PASS**.
- Pivotal/smooth representation nonuniqueness: **explicitly paid by reciprocal Euler ledger**.
- Arbitrary-log deletion for `V>=exp(C_{S,K}(loglog N)^2)` and `E<=(log V)^K`: **PASS / independently hostile-certified**.
- Route164 candidate promotion blocker: **DISCHARGED by G408**.
- Whole H4 Type-II packet: **OPEN**.
- Ultra-short / large-`E` complement: **OPEN**.
- Goldbach conjecture: **OPEN**.
