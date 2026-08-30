# G324 TRACE — hostile source/hypothesis audit of the Route125 zero mode

Date: 2026-08-30
Durable child: `goldbach-g324-260830`
Logical session: `s_0351f1d409b4b629c8660c82`
Run: `r_0f3bc21e312326fdb7321caa`

## 0. Independence discipline and provenance

Task: hostilely audit the claimed Route125 `h=0` Poisson deletion, with special attention to the coprime Möbius harmonic lemma, its semigroup expansion, modulus uniformity, the use of Siebert--Wolke, large-`g`/large-semigroup tails, smooth derivative losses, repeated prime powers in `kappa=mu*mu`, and all `g|N` counts.

Before the independent verdict below was written, I did **not** read `outputs/G302/RESULT.md` or `outputs/G302/TRACE.md`. I independently reconstructed the zero-mode formula from Route125, read the current parent synthesis and the G302 task packet, and independently retrieved the original Siebert--Wolke article pages from the Göttingen digitization. No sibling G323/G325/G326 RESULT/TRACE was read.

Sources read before the independent verdict:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G324.md`, SHA-256 `4c75a927e8f328b04bd4479b7b9460e904900ccca82951037baf7a1174d1507a`;
- `tasks/G302.md`, SHA-256 `016acc65d552e2fa34c87573e539fbe16b03f5d0c4185528b30e8a8f9186e6de`;
- Route111, SHA-256 `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`;
- Route125, SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`;
- Route126, SHA-256 `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`;
- Route128, SHA-256 `421216aeba72f58c6b8aa178ca2a8642bb3d003b4de8bbb35d95b78f20413a7f`;
- Murty--Vatwani cached PDF, SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`;
- original Siebert--Wolke journal p.327 scan, SHA-256 `bbad1fc0c440ff778b9a8c44959871e865ae77896152558893c466eecf327e89`;
- original Siebert--Wolke journal p.328 scan, SHA-256 `b814b2a9bf385a45635133ba9b719282d3214776da958a103175e3c4f37f409e`.

No Lean/lake command and no Git push/reset/rebase/clean was used.

---

## 1. Independent reconstruction of the zero frequency

Write the lifted smooth Route125 box schematically as

\[
\mathcal S=-\!\!\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W(a,b,m,f),
\qquad \kappa=\mu*\mu.
\tag{1.1}
\]

The box is in the central/macroscopic post-Route111 regime: the reflected share `mf` and the complementary share `ab=N-mf` are at least `N/L^C` for a fixed `C`, the smooth dyadic weights have fixed/polylogarithmic derivative budgets, and

\[
a\asymp A,\qquad A\ge N^{1/2}L^{-B_0}.
\tag{1.2}
\]

Let

\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad (a_0,m_0)=1.
\tag{1.3}
\]

Every solution of `ab+mf=N` forces `g|N`; put `K=N/g`. Then

\[
a_0b+m_0f=K,
\tag{1.4}
\]

so, for fixed `(g,a_0,m_0)`,

\[
f\equiv K\overline{m_0}\pmod{a_0}.
\tag{1.5}
\]

Poisson summation in this smooth `f` progression has zero frequency

\[
\frac1{a_0}\int \Psi(f)\,df.
\tag{1.6}
\]

Now make the exact substitution

\[
u=\frac{mf}{N}=\frac{gm_0f}{N}.
\tag{1.7}
\]

Then

\[
f=\frac{Nu}{gm_0},\qquad
b=\frac{N(1-u)}{ga_0},\qquad
\log(mf)=\log(Nu),
\tag{1.8}
\]

and

\[
\frac1{a_0}df
=\frac{N}{g a_0m_0}\,du
=\frac{Ng}{am}\,du.
\tag{1.9}
\]

Thus the zero mode has the exact shape

\[
\boxed{
Z^{(0)}(N)
=-N\sum_{g|N}\frac1g
\sum_{(a_0,m_0)=1}
\frac{\mu(ga_0)\kappa(gm_0)}{a_0m_0}
\mathcal V_{g,m_0}(a_0),
}
\tag{1.10}
\]

where `mathcal V` is the `u`-integral containing the dyadic weights and

\[
\frac{\log\!\bigl(N(1-u)/(ga_0)\bigr)
      \log\!\bigl(Nu/(gm_0)\bigr)}{\log(Nu)}.
\tag{1.11}
\]

Because `mf,ab >= N/L^C`, one has `log(Nu)\asymp L`; differentiation in the scale-normalized `a_0` variable costs only a fixed power of `L`. In particular, for `X=A/g`,

\[
\|\mathcal V_{g,m_0}(X\,\cdot)\|_{C^1}\ll L^{C_1}
\tag{1.12}
\]

for a fixed `C_1` determined by the smooth partition. The `u`-interval can be as narrow as a reciprocal polylogarithm; this only improves the absolute bound, while its endpoint derivatives remain polylogarithmic under the inherited smooth partition.

This reconstruction is independent of G302's proof text.

---

## 2. Exact coprime Möbius harmonic identity

If `mu(ga_0)` is nonzero, then `g` is squarefree and `(a_0,g)=1`, so

\[
\mu(ga_0)=\mu(g)\mu(a_0).
\tag{2.1}
\]

Together with `(a_0,m_0)=1`, the oscillating variable carries exactly

\[
\mu(a_0)1_{(a_0,Q)=1},\qquad Q=gm_0.
\tag{2.2}
\]

Repeated prime powers in `m=gm_0` are allowed: **no multiplicative factorization of `kappa(gm_0)` is made.** This is essential because, for example,

\[
\kappa(4)=1,\qquad \kappa(8)=0,\qquad \kappa(12)=-2.
\tag{2.3}
\]

For any positive integer `Q`, let

\[
h_Q(d)=1_{\{p|d\Rightarrow p|Q\}}.
\tag{2.4}
\]

Then coefficientwise

\[
\boxed{
\mu(n)1_{(n,Q)=1}=(\mu*h_Q)(n).
}
\tag{2.5}
\]

Proof: the Dirichlet series is

\[
\frac1{\zeta(s)}\prod_{p|Q}(1-p^{-s})^{-1},
\tag{2.6}
\]

and coefficientwise this is exactly (2.5). Equivalently,

\[
\mu(n)1_{(n,Q)=1}
=\sum_{\substack{d|n\\p|d\Rightarrow p|Q}}\mu(n/d).
\tag{2.7}
\]

This identity was also exactly checked for every `Q<=80`, `n<=200`.

---

## 3. Primary theorem audit: Siebert--Wolke Corollary 1

Primary source:

Hartmut Siebert and Dieter Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, **Mathematische Zeitschrift 122 (1971), 327--341**.

I independently retrieved the original Göttingen scan. On **journal p.328, Korollar 1**, immediately after the statement that the Möbius function satisfies Satz 1, they state: for every `A>0` there is `B=B(A)>0` such that

\[
\sum_{k\le x^{1/2}/(\log x)^B}
\max_l\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv l\pmod k}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{3.1}
\]

The original Corollary 1 displays no reduced-residue restriction on `l`. For G324 only the `k=1` term is needed, so primitive/nonprimitive residue conditions are in any case vacuous. Since every summand in the left side of (3.1) is nonnegative, the `k=1` term gives, for every fixed `J`,

\[
\boxed{
\max_{y\le x}\left|\sum_{n\le y}\mu(n)\right|
\ll_J \frac{x}{(\log x)^J}.
}
\tag{3.2}
\]

A smooth partial summation consequence is: for `Y` polynomially large in `N` and any smooth `V` supported on a fixed dyadic interval with `C^1` norm `L^{O(1)}`,

\[
\sum_k\frac{\mu(k)}k V(k/Y)\ll_J L^{-J}.
\tag{3.3}
\]

The external theorem averages over moduli, but G324 uses only modulus `1`; no target `N` is averaged.

Murty--Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, p.115, independently restates the same all-residue maximal Möbius-BV input and was used only as a cross-check of the reading.

---

## 4. Coprime harmonic lemma, including the semigroup tail

Let `Q<=N^C` for any fixed `C`, let

\[
X\ge N^{15/32}L^{-C_2},
\tag{4.1}
\]

and let `V` be supported on `x\asymp1` with `||V||_{C^1}\ll L^{C_3}`. Define

\[
H_Q(X;V)=
\sum_{n\ge1}\frac{\mu(n)1_{(n,Q)=1}}nV(n/X).
\tag{4.2}
\]

Using (2.5),

\[
H_Q(X;V)
=\sum_{d\in\mathcal S(Q)}\frac1d
\sum_k\frac{\mu(k)}kV(dk/X),
\tag{4.3}
\]

where `mathcal S(Q)` is the multiplicative semigroup generated by the primes dividing `Q`.

Take

\[
D=N^{1/16}.
\tag{4.4}
\]

### 4.1 Small semigroup variable `d<=D`

The inner Möbius variable has scale

\[
Y=X/d\ge N^{13/32}L^{-C_2}.
\tag{4.5}
\]

Hence (3.3) gives an arbitrary logarithmic saving. The reciprocal semigroup mass satisfies an elementary bound

\[
\sum_{d\in\mathcal S(Q)}\frac1d
=\prod_{p|Q}(1-1/p)^{-1}\ll L^{O(1)}.
\tag{4.6}
\]

For completeness, one can prove a sufficient `O(L)` bound without Mertens' theorem: split prime divisors at `p<=L`; the product over such primes is bounded by the larger product over all integers `2<=n<=L`, which telescopes to `L`, while primes `p>L` contribute `exp(O(1/\log L))` because their number is `O(L/\log L)` when `Q<=N^C`.

After choosing the exponent in (3.3) with enough spare powers to absorb derivative and semigroup factors, the small-`d` contribution is

\[
O_J(L^{-J}).
\tag{4.7}
\]

### 4.2 Large semigroup variable `d>D`

The inner harmonic sum is trivially `L^{O(1)}` on dyadic support. Rankin with exponent `1/2` gives

\[
\sum_{\substack{d>D\\d\in\mathcal S(Q)}}\frac1d
\le D^{-1/2}
\prod_{p|Q}(1-p^{-1/2})^{-1}.
\tag{4.8}
\]

Uniformly for every fixed-power `Q<=N^C`,

\[
\prod_{p|Q}(1-p^{-1/2})^{-1}=N^{o(1)}.
\tag{4.9}
\]

This can be proved elementarily: split at `Y=(\log\log(3N))^4`. The small-prime log-product is at most `O(\sqrt Y)=o(L)` by comparison with all integers. For `p>Y`, the number of distinct prime divisors is at most `O(L/\log Y)`, while each log-factor is `O(Y^{-1/2})`; the resulting logarithm is `o(L)`.

Therefore

\[
\boxed{
H_Q(X;V)
\ll_J L^{-J}+N^{-1/32+o(1)}.
}
\tag{4.10}
\]

This is **stronger** than a lemma restricted to `Q<=N^{1/8}`: the same proof is uniform for `Q<=N^C` for every fixed `C`. Thus the `Q<=N^{1/8}` point named in the hostile task is not an obstruction.

---

## 5. Application to the Route125 zero mode

Set

\[
G=N^{1/32}.
\tag{5.1}
\]

### 5.1 Large gcd `g>G`

From (1.10), using `|kappa(n)|<=tau(n)`, the dyadic harmonic bounds

\[
\sum_{a_0\asymp A/g}\frac1{a_0}\ll1,
\qquad
\sum_{m_0\asymp M/g}\frac{|\kappa(gm_0)|}{m_0}
\ll \tau(g)L^{O(1)},
\tag{5.2}
\]

and the polylogarithmic amplitude bound, we get

\[
|Z^{(0)}_{g>G}|
\ll N L^{O(1)}
\sum_{\substack{g|N\\g>G}}\frac{\tau(g)}g.
\tag{5.3}
\]

Since `tau(g)<=tau(N)` for `g|N` and there are `tau(N)=N^{o(1)}` divisors,

\[
\sum_{\substack{g|N\\g>G}}\frac{\tau(g)}g
\le G^{-1}\tau(N)^2
=N^{-1/32+o(1)}.
\tag{5.4}
\]

Thus

\[
\boxed{|Z^{(0)}_{g>G}|\ll N^{31/32+o(1)}.}
\tag{5.5}
\]

No cancellation in `kappa` is assumed here.

### 5.2 Small gcd `g<=G`: the long Möbius variable cannot collapse

For each fixed `(g,m_0)`, the `a_0`-sum in (1.10) is exactly a coprime Möbius harmonic sum with

\[
Q=gm_0,\qquad X=A/g.
\tag{5.6}
\]

Because `m=gm_0<N`, we have `Q<=N`. Thus (4.10) applies.

More importantly, Route111 protects the length:

\[
X=\frac Ag
\ge N^{1/2-1/32}L^{-B_0}
=N^{15/32}L^{-B_0}.
\tag{5.7}
\]

After the semigroup split `d<=D=N^{1/16}`, the ordinary Möbius variable still has length at least

\[
\boxed{
\frac{A}{gd}
\ge N^{13/32}L^{-B_0}.
}
\tag{5.8}
\]

Therefore there is **no central/macroscopic post-Route111 box in which the cancellation variable becomes short**. If `g` is large enough to threaten this, it is already in the power-saving large-`g` tail (5.5).

Taking absolute values only after the `a_0` Möbius cancellation and using

\[
\sum_{m_0\asymp M/g}\frac{|\kappa(gm_0)|}{m_0}\ll N^{o(1)},
\qquad
\sum_{g|N}\frac1g\le N^{o(1)},
\tag{5.9}
\]

we obtain

\[
\boxed{
Z^{(0)}_{g\le G}(N)
\ll_J N L^{-J}+N^{31/32+o(1)}.
}
\tag{5.10}
\]

Combining (5.5) and (5.10),

\[
\boxed{
Z^{(0)}(N)
\ll_J N(\log N)^{-J}+N^{31/32+o(1)}.
}
\tag{5.11}
\]

This is pointwise for every fixed even `N`, under the inherited central/macroscopic smooth-box hypotheses.

---

## 6. Family-count, endpoint, and derivative audit

### Fixed target

`N` is fixed in the complete derivation. Siebert--Wolke is used only at modulus `1`; no averaging in `N` or in a target/shift occurs.

### All `g|N`

The large-`g` family is paid by `G^{-1}tau(N)^2=N^{-1/32+o(1)}`. The small-`g` family contributes at most reciprocal-divisor factors `N^{o(1)}`. No hidden `G` cardinality factor occurs.

### Repeated prime powers in `kappa`

`kappa(gm_0)` is kept intact. After the `a_0` cancellation it is bounded only by `tau(gm_0)`. Thus overlap of prime factors between `g` and `m_0`, including `p^2|gm_0`, causes no false multiplicative step.

### Smooth derivatives

The substitution `u=mf/N` makes the only dangerous denominator exactly `log(Nu)`. On the inherited central/macroscopic support it is `asymp L`; derivatives of all scale-normalized weights and logarithms cost only `L^{O(1)}`. Siebert--Wolke supplies arbitrary fixed logarithmic strength, so these losses are absorbable.

### Endpoints

The log-lift identity is used only for the already-central reflected share `mf>1` (indeed `mf>=N/L^C`). The `y=1` singular endpoint and the Route111 small reflected endpoint are outside this box and are handled in the parent endpoint reductions. No division by `log 1` occurs in (1.10).

### Dyadic/smooth box count

A polylogarithmic number of dyadic boxes or smooth-separation pieces is harmless after requesting spare powers in the `N L^{-J}` term; the `N^{31/32+o(1)}` term remains power-saving.

---

## 7. Finite/exact checker

A dependency-free exact Python checker was run before unblinding G302. It verified:

1. the coefficient identity (2.7) for every `Q<=80`, `n<=200`;
2. repeated-prime-power values `kappa(4)=1`, `kappa(8)=0`, `kappa(9)=1`, `kappa(12)=-2`;
3. for every `N<=60` and all positive `a,m<N`, the gcd parameterization: solutions of `ab+mf=N` exist only when `g=(a,m)|N` and coincide exactly with the residue condition `m_0 f = N/g (mod a_0)`;
4. exactly, as rational numbers, the zero-mode Jacobian identity
   \[
   \frac1{a_0}\frac{df}{du}
   =\frac{N}{g a_0m_0}
   =\frac{Ng}{am}.
   \]

Checker output:

`semigroup coprime-Mobius identity: PASS Q<=80, n<=200`

`kappa repeated-prime-power checks: PASS (kappa(4)=1,kappa(8)=0,kappa(9)=1,kappa(12)=-2)`

`gcd/congruence solution parameterization: PASS N<=60`

`zero-mode Jacobian prefactor N/(g a0 m0)=Ng/(am): PASS`

These checks are bug detectors, not proof of the asymptotic theorem.

---

## 8. Independent verdict before unblinding G302

**CERTIFY the Route125 zero-mode deletion lemma.** No exact failure was found. In fact the hostile reconstruction gives a slightly stronger coprime harmonic interface: the modulus `Q` may be any fixed power of `N` (in the application, `Q<=N`), not merely `Q<=N^{1/8}`.

The first possible short-variable obstruction is eliminated quantitatively by the two fixed splits

\[
g\le N^{1/32},\qquad d\le N^{1/16},
\]

because the Route111 collar leaves the Möbius variable length `>=N^{13/32}L^{-B_0}`. The complementary large-`g` and large-semigroup-`d` pieces are both `N^{31/32+o(1)}` after the outer factor `N` is restored.

This certifies only the **zero frequency** under the inherited Route125 smooth central/macroscopic hypotheses. It does not repair Route125's large-`M`/short-`f` **nonzero-frequency** region beyond the Bettin--Chandee boundary, and it does not prove Goldbach.

Goldbach remains **OPEN**.

---

## 9. Post-freeze unblinding and comparison with G302

The independent RESULT was frozen read-only **before** unblinding, with SHA-256

`a0f577d67ab0c5f550505ef06ec613a7d039cd23d67cf849129e53261a40e41e`.

Only afterward I read:

- `outputs/G302/RESULT.md`, SHA-256 `ebaf96f730f401adb93df202004cea35a5f9868cc83cedb3e6997e47226de18e`;
- `outputs/G302/TRACE.md`, SHA-256 `232a6fd7835aef0ec3275d46443f68ed905b81814eb0ff2af76a982b269e38b7`.

### Agreement

G302 and G324 independently agree on all structural points that matter:

1. the zero mode is exactly factorized by `u=mf/N` and `log(mf)=log(Nu)`;
2. the fixed target remains fixed;
3. one long Möbius harmonic variable survives and may be estimated using only the `k=1` consequence of Siebert--Wolke Corollary 1;
4. repeated prime powers in `kappa=mu*mu` must not be separated multiplicatively across noncoprime factors;
5. all gcd/divisor families cost only polylogarithmic or `N^{o(1)}` factors;
6. the final zero-mode scale is `N L^{-J}+N^{31/32+o(1)}`;
7. Route125 still has the large-`M`/short-`f` **nonzero-frequency** barrier, so Goldbach remains open.

### Independent proof difference

G302 exposes the long Möbius sum by first expanding

`1_{(a0,m0)=1}=sum_{d|(a0,m0)} mu(d)`, writing `a0=dr`, `m0=ds`, and using

`mu(gdr)=mu(gd)mu(r)1_{(r,gd)=1}`

when `mu(gd)!=0`. It then takes `g,d<=N^(1/16)`, so its coprimality modulus is `Q=gd<=N^(1/8)` and its Möbius length is `A/(gd)>=N^(3/8)L^-B0`.

G324 instead kept `(a0,m0)=1` intact, used the exact combined condition

`mu(a0)1_{(a0,gm0)=1}`,

and applied the semigroup identity directly with `Q=gm0`. The elementary semigroup Euler-product bounds show that the harmonic lemma remains valid for every fixed-power `Q<=N^C` (hence for `Q<=N` here). With `g<=N^(1/32)` and semigroup cutoff `d<=N^(1/16)`, the surviving Möbius length is `>=N^(13/32)L^-B0`.

Thus the two proofs are genuinely independent in bookkeeping while certifying the same mechanism. G324's direct coprime-semigroup route also shows that the `Q<=N^(1/8)` restriction in G302's internal Lemma 302.A is sufficient but not intrinsic.

### Hostile check of G302 after unblinding

I specifically checked the source proof for the failure modes named in G324:

- `1_{(a0,m0)=1}` expansion: exact;
- `mu(gdr)` factorization: used only when `mu(gd)!=0`, hence exact;
- `kappa(gds)` repeated-prime-power overlaps: never factorized; bounded by `2^omega` only after Möbius cancellation;
- small `g,d`: `Q=gd<=N^(1/8)` and length `A/(gd)>=N^(3/8)L^-B0` are correct;
- large `d`: `d^-2 2^omega(d)` tail is `O(D^-1/2)` by comparison with `sum tau(d)d^-3/2`;
- small-`g` family count: the local factor `1+2/(p-1)` correctly accounts for all prime powers dividing `N`;
- large `g`: Rankin gives `G^-1/2=N^-1/32` and the residual divisor product is `N^o(1)`;
- smooth weights: only polylogarithmic derivative losses occur on the macroscopic support;
- no target averaging or positive quadraticization is introduced.

No post-unblinding defect was found. The independent certification therefore remains unchanged.

## 10. Concurrent parent update after the independent freeze

A final source-stability check found that Route128 changed after the independent RESULT was frozen. I reread the new shared synthesis, SHA-256 `5d3710eb983071cab6b1311675622e895c71dfc4773fc19405957738d8985918`, and also read the referenced shared Route135, SHA-256 `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`.

The update does **not** contradict G324. It records that all hostile audits passed and that G323 found a stronger joint-`gd` tail argument yielding

`Z^(0)(N) <<_J N (log N)^(-J)`

with no residual `N^(31/32+o(1))` term. I did not read G323/G325/G326 RESULT/TRACE. The independent frozen G324 statement

`Z^(0) <<_J N L^-J + N^(31/32+o(1))`

is therefore correct but no longer the strongest shared theorem. Route135 explicitly records G324/G325 as independent certifications of this weaker already-sufficient scale and G323 as the later strengthening.

This concurrency update changes no G324 verdict: the zero mode is certified, while the Route125 large-`M`/short-`f` nonzero-frequency exterior remains open.

## 11. Finalization evidence

Temporary primary-source audit files under `outputs/G324/_tmp` were removed before final scope validation.

Final integrity gate:

- final `outputs/G324` contains exactly `RESULT.md` and `TRACE.md`;
- frozen `RESULT.md` remains read-only;
- frozen `RESULT.md` SHA-256 is `a0f577d67ab0c5f550505ef06ec613a7d039cd23d67cf849129e53261a40e41e`;
- both files have zero trailing-whitespace lines;
- scoped `git status --porcelain -- outputs/G324` shows only the two owned untracked files;
- scoped `git diff --check -- outputs/G324` returns success;
- scoped secret scan reports zero findings;
- no Lean/lake and no Git push/reset/rebase/clean was used.

`RESULT.md` was not edited after the pre-unblinding freeze.
