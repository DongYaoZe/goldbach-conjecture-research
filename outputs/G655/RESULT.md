# G655 RESULT — target-sieved Möbius BV via large-target-prime deletion and finite Euler transfer

Date: 2026-08-31  
Durable child: `goldbach-g655-260831`  
Logical session: `s_f590fe1bd71324b254e4cbd3`

## Verdict

\[
\boxed{\textbf{PARTIAL POSITIVE REDUCTION / SHARP ARCHITECTURE NO-GO}}
\]

G655 independently attacks Route287's missing target-sieved Möbius Bombieri--Vinogradov interface by the requested finite-prime-removal architecture.

It does **not** produce a new independent proof of the full target-uniform theorem. It does prove two useful unconditional pieces and localizes exactly where this architecture stops.

Let

\[
f_c(n):=\mu(n)1_{(n,c)=1},\qquad L:=\log x,
\]
with one fixed adversarial target satisfying

\[
1\le |c|\le x^K
\]
for fixed `K>0`.

The requested root-minus-fixed-log modulus scale is

\[
Q=x^{1/2}L^{-B_0}.
\]

### Main positive result 1 — all sufficiently large target primes are harmless

Fix a desired error exponent `A>0` and set

\[
T=L^{B_t},\qquad B_t\ge A+4.
\]

Write

\[
c=c_{\le T}c_{>T}
\]
radically, according to whether the target prime is at most or above `T`.

Then uniformly for every `Q<=x^(1/2)`,

\[
\boxed{
\sum_{\substack{q\le Q\\(q,c)=1}}
\max_{(a,q)=1}\max_{z\le x}
\left|
\sum_{\substack{n\le z\\n\equiv a\pmod q}}
\bigl(f_c(n)-f_{c_{\le T}}(n)\bigr)
\right|
\ll_{A,K}xL^{-A-1}.
}
\tag{655.1}
\]

Thus target primes above a sufficiently large fixed log power are **not** the difficult part of Route287.

### Main positive result 2 — every fixed-polylog Euler truncation transfers to bare Möbius BV

For any target `C`, define

\[
h_C(d):=
1_{\{\text{every prime divisor of }d\text{ divides }C\}}.
\]

Then exactly

\[
\boxed{f_C=\mu*h_C.}
\tag{655.2}
\]

If `(q,C)=1`, then exactly

\[
\boxed{
S_C(z;q,a)
=
\sum_{d\le z}h_C(d)
S_\mu\!\left(\frac zd;q,a\bar d\right),
}
\tag{655.3}
\]
where the inner endpoint is interpreted with the integer floor.

For any fixed `J>0`, truncate (655.3) at

\[
d\le D:=L^J.
\]

Using the maximal bare-Möbius BV theorem of Murty--Vatwani/Siebert--Wolke at the shorter scale `x/d`, and choosing the final modulus-log exponent with the fixed extra margin `J/2+O(1)`, one gets, for every requested `A`,

\[
\boxed{
\sum_{q\le x^{1/2}L^{-B_0}}
\max_a\max_{z\le x}
\left|
\sum_{d\le L^J}h_C(d)
S_\mu\!\left(\frac zd;q,a\bar d\right)
\right|
\ll_{A,K,J}xL^{-A}.
}
\tag{655.4}
\]

No `tau(C)` or generic `x^{o(1)}` is used. The total reciprocal Euler mass satisfies the elementary bound

\[
\boxed{
\sum_{d\ge1}\frac{h_C(d)}d
=
\prod_{p\mid C}(1-p^{-1})^{-1}
\le \omega(C)+1
\ll_K L.
}
\tag{655.5}
\]

### Exact stopping point

The remaining positive Euler tail

\[
\sum_{d>L^J}\frac{h_C(d)}d
\]

cannot be treated absolutely with arbitrary-log strength, uniformly over polynomial targets.

For every fixed `J` one can choose a polynomial-size target whose prime divisors all lie in a fixed proportional interval around `L`, for example

\[
p\asymp \kappa L,
\]
with `kappa>0` chosen small enough in terms of `K`. Then

\[
\boxed{
\sum_{d>L^J}\frac{h_C(d)}d
\gg_{J,K}
(\log L)^{-(J+1)}.
}
\tag{655.6}
\]

Since `L=log x`, this is only an iterated-log decay and is larger than every fixed `L^{-A}` for sufficiently large `x`.

Therefore the direct architecture

\[
\boxed{
\text{finite Euler expansion}
\to
\text{termwise bare-}\mu\text{ BV}
\to
\text{absolute positive tail}
}
\]

cannot prove the full target-uniform root-minus-log theorem.

The genuinely remaining analytic object is already present when **all target primes are logarithmic-sized**. A clean successor theorem is therefore a target-sieved Möbius BV theorem for targets `C` satisfying

\[
p\mid C\Longrightarrow p\ll (\log x)^{O(1)},
\qquad |C|\le x^K,
\]
with the full Euler perturbation treated non-absolutely.

This sharply separates the G655 architecture from G644's candidate Granville--Shao solution: G644 uses a uniform multiplicative-function theorem which never expands the whole positive Euler tail termwise, and therefore is not contradicted by (655.6).

No whole H4 closure is claimed. Goldbach remains OPEN.

---

## 1. Route287 target and the exact theorem needed

Hostile-certified Route287 reduces the repaired H4 Type-I re-entry to progression sums of

\[
\boxed{f_c(n)=\mu(n)1_{(n,c)=1}}
\tag{1.1}
\]
for a fixed adversarial reduced H4 target `c`.

The required theorem shape is a maximal reduced-residue BV estimate

\[
\sum_{\substack{q\le x^{1/2}L^{-B}\\(q,c)=1}}
\max_{(a,q)=1}\max_{z\le x}
\left|
\sum_{\substack{n\le z\\n\equiv a\pmod q\\(n,c)=1}}
\mu(n)
\right|
\ll_{A,K}xL^{-A}
\tag{1.2}
\]
uniformly for `|c|<=x^K`.

G619 had correctly shown that the old bare-Möbius citation does not itself imply (1.2).

G655 tests whether one can nevertheless derive (1.2) from the bare theorem by removing target primes in a controlled finite Euler expansion.

---

## 2. Large target primes are elementary

Fix

\[
T=L^{B_t}.
\]

Let `c_small` contain the target primes `p<=T`, and `c_large` those `p>T`.

For every integer `n`,

\[
|f_c(n)-f_{c_{small}}(n)|
\le
\sum_{p\mid c_{large}}1_{p\mid n}.
\tag{2.1}
\]

On the physical family `(q,c)=1`, every target prime is coprime to `q`. Hence CRT gives, for one reduced residue `a mod q`,

\[
\#\{n\le z:n\equiv a\pmod q,\ p\mid n\}
\le \frac z{pq}+1.
\tag{2.2}
\]

Therefore

\[
\begin{aligned}
&\sum_{\substack{q\le Q\\(q,c)=1}}
\max_{(a,q)=1}\max_{z\le x}
|S_c(z;q,a)-S_{c_{small}}(z;q,a)|\\
&\qquad\ll
x\log(2Q)\sum_{\substack{p\mid c\\p>T}}\frac1p
+Q\,\omega(c_{large}).
\end{aligned}
\tag{2.3}
\]

Polynomial target size gives

\[
\omega(c_{large})\log T
\le \log|c|
\le KL,
\tag{2.4}
\]
so

\[
\sum_{p\mid c_{large}}\frac1p
\le\frac{KL}{T\log T}.
\tag{2.5}
\]

Combining (2.3)--(2.5),

\[
\boxed{
\mathcal E_{large}
\ll_K
\frac{xL^2}{T\log T}
+rac{QL}{\log T}.
}
\tag{2.6}
\]

Take

\[
B_t=A+4.
\]
Then the first term is `O(xL^{-A-2})`; the second is `o(xL^{-A})` for every `Q<=sqrt(x)`.

This proves (655.1).

### Smooth weights

If the H4 localizer after partial summation has total variation at most `L^C`, simply take

\[
B_t=A+C+4.
\]

Thus large-target-prime deletion is compatible with the fixed-polylog physical smooth-weight budget.

**Classification:** `proved_lemma`.

---

## 3. Exact finite Euler operator

For any target `C`, define `h_C` multiplicatively by local factors

\[
\sum_{j\ge0}h_C(p^j)p^{-js}
=
\begin{cases}
(1-p^{-s})^{-1},&p\mid C,\\
1,&p\nmid C.
\end{cases}
\]

Since

\[
\sum_n\frac{\mu(n)}{n^s}
=
\prod_p(1-p^{-s}),
\]
one gets exactly

\[
\sum_n\frac{(\mu*h_C)(n)}{n^s}
=
\prod_{p\nmid C}(1-p^{-s}),
\]
which is the Dirichlet series of `mu(n)1_(n,C)=1`. Hence (655.2).

This identity is also elementary coefficientwise and was finite-checked in G655.

If `(q,C)=1`, every `d` on the support of `h_C` is a unit modulo `q`, so substituting `n=dm` gives the exact raw AP identity (655.3).

No sign is invented or reused. The target dependence has become a **positive** `h_C`-family; all Möbius cancellation remains in the inner bare sequence.

---

## 4. Reciprocal Euler mass costs only one fixed logarithm

Let the distinct target primes be

\[
p_1<p_2<\cdots<p_r.
\]

Since `p_j>=j+1`,

\[
\begin{aligned}
\prod_{p\mid C}(1-p^{-1})^{-1}
&\le
\prod_{j=1}^r\left(1-\frac1{j+1}\right)^{-1}\\
&=r+1.
\end{aligned}
\tag{4.1}
\]

Also

\[
r\log2\le\log|C|\le KL.
\]

Therefore

\[
\boxed{
\sum_d\frac{h_C(d)}d
\le 1+\frac{KL}{\log2}
\ll_K L.
}
\tag{4.2}
\]

This is stronger than a generic divisor bound and is completely target-uniform for polynomial `C`.

It is important, however, that (4.2) controls only the **total** reciprocal mass. It does not say that the part supported on large `d` is a negative power of `L`.

---

## 5. Fixed-polylog truncations inherit bare Möbius BV

Fix `J>0` and put

\[
D=L^J.
\]

Let the internal bare-Möbius theorem be requested with exponent `R`. Murty--Vatwani Proposition 3, directly checked in the primary paper, supplies some fixed exponent `B_mu(R)` such that

\[
\sum_{q\le y^{1/2}(\log y)^{-B_\mu(R)}}
\max_b\max_{t\le y}
\left|
\sum_{\substack{m\le t\\m\equiv b(q)}}\mu(m)
\right|
\ll_R y(\log y)^{-R}.
\tag{5.1}
\]

Choose

\[
\boxed{B_0\ge B_\mu(R)+J/2+2.}
\tag{5.2}
\]

For every `d<=L^J`, one has `log(x/d)~L` and

\[
x^{1/2}L^{-B_0}
\le
(x/d)^{1/2}(\log(x/d))^{-B_\mu(R)}
\tag{5.3}
\]
for sufficiently large `x`.

Thus (5.1) applies to every `d`-term in (655.3) on the **same physical modulus family**.

Taking the endpoint maximum before swapping the positive `d`-sum gives

\[
\begin{aligned}
\mathcal B_{\le D}
&\le
\sum_{d\le D}h_C(d)
\frac{x/d}{(\log(x/d))^R}\\
&\ll
xL^{-R}\sum_d\frac{h_C(d)}d\\
&\ll_K xL^{-R+1}.
\end{aligned}
\tag{5.4}
\]

Choosing `R=A+3` proves (655.4) with room for fixed smooth-weight variation.

**Classification:** `literature-dependent proved transfer`, with the only analytic input being the directly checked primary bare-Möbius BV theorem.

---

## 6. The unavoidable positive tail in this architecture

The obvious next step would be to estimate

\[
\mathcal T_J(C)
:=
\sum_{d>L^J}\frac{h_C(d)}d
\tag{6.1}
\]

absolutely.

This fails uniformly.

Fix `J` and choose a small fixed `kappa>0`. Let

\[
C=C_x:=\prod_{\kappa L/2<p\le\kappa L}p.
\tag{6.2}
\]

Explicit prime-counting/Chebyshev estimates give

\[
M:=\#\{p:\kappa L/2<p\le\kappa L\}
\gg_\kappa\frac L{\log L},
\tag{6.3}
\]
while

\[
\log C=O(\kappa L).
\tag{6.4}
\]

Choose `kappa` sufficiently small in terms of `K`; then `C<=x^K`.

For large `L`, every product of `J+1` distinct primes from (6.2) satisfies

\[
d>(\kappa L/2)^{J+1}>L^J.
\tag{6.5}
\]

All these `d` have `h_C(d)=1`. Since every selected prime is at most `kappa L`,

\[
\begin{aligned}
\mathcal T_J(C)
&\ge
{M\choose J+1}(\kappa L)^{-(J+1)}\\
&\gg_{J,K}(\log L)^{-(J+1)}.
\end{aligned}
\tag{6.6}
\]

For every fixed `A,J`,

\[
(\log L)^{-(J+1)}\gg L^{-A}
\]
as `L->infinity`.

Hence no choice of **fixed** polylog cutoff exponent `J=J(A)` turns the absolute positive tail into arbitrary-log decay.

The point is not that one needs a larger fixed `J`: for every fixed `J`, the obstruction is an iterated logarithm. To force the tail below `L^-A` by absolute truncation one would need a cutoff exponent growing with `L`; that would in turn destroy the fixed root-minus-log modulus range in (5.2).

**Classification:** `proved architecture no-go`, using only standard explicit prime-density bounds for the construction of the adversarial target.

---

## 7. Why the original Siebert--Wolke target theorem does not trivially fill the gap

Siebert--Wolke Satz 1a is directly relevant: on printed p.329 it treats

\[
f_m(n)=f(n)1_{(n,m)=1}
\]
with a Bombieri-type conclusion. But it assumes explicitly

\[
\nu(m)=\omega(m)\le A_1\log\log x.
\tag{7.1}
\]

The adversarial target (6.2) has

\[
\omega(C)\asymp\frac L{\log L},
\]
far outside (7.1).

One might try to inspect the proof and replace the crude `d(m)` bound by the much smaller reciprocal mass (4.2). Printed p.330 shows why this is not immediate. Its target factor is

\[
G_m^{(2)}(s,\chi)
=
\prod_{\substack{p>p_0\\p\mid m}}
\left(1+\frac{f(p)\chi(p)}{p^s}+\frac{f(p^2)\chi(p^2)}{p^{2s}}+\cdots\right)^{-1}.
\tag{7.2}
\]

For the Möbius specialization `f=mu`, a principal character with `(q,C)=1`, and real `s=sigma`, this becomes **exactly**

\[
G_C^{(2)}(\sigma,\chi_0)
=
\prod_{p\mid C}(1-p^{-\sigma})^{-1}
\tag{7.3}
\]
(up to the finitely many fixed `p<=p_0`, which are harmless). The analytic region used in Lemma 1 reaches `sigma` close to `1/2`.

For the target (6.2), at `sigma=1/2+o(1)`,

\[
\log G_C^{(2)}(\sigma,\chi_0)
\ge
\sum_{p\mid C}p^{-\sigma}
\gg
\frac{L}{\log L}L^{-1/2}
=
\frac{\sqrt L}{\log L}.
\tag{7.4}
\]

Hence the actual target Euler factor can be as large as

\[
\boxed{
G_C^{(2)}(\sigma,\chi_0)
\ge
\exp\!\left(c\frac{\sqrt L}{\log L}\right),
}
\tag{7.5}
\]
which exceeds every fixed power of `L`.

Therefore merely replacing the printed `d(m)` estimate by the sigma=1 reciprocal Euler mass does **not** give a target-uniform proof. A Möbius-specific proof would need to exploit extra cancellation in the analytic/large-sieve stage, or use a theorem uniform in the whole x-dependent multiplicative function.

This does not rule out such a proof; it identifies the exact place where the naive direct adaptation ceases to be fixed-log uniform.

---

## 8. The sharply delimited remaining theorem

After the proved deletion (655.1), the full Route287 target-sieved BV problem is, up to arbitrary-log error, reduced to targets satisfying

\[
\boxed{
p\mid C\Longrightarrow p\le L^{B_t}.}
\tag{8.1}
\]

The finite truncation theorem (655.4) removes every part of the exact Euler operator with

\[
d\le L^J
\]
for arbitrary fixed `J`.

What remains is therefore the following genuinely narrow analytic input.

### G655 small/medium-target Euler-stability theorem — OPEN

For every fixed `A,K,B_t>0`, prove that there exists fixed `B_0` such that, uniformly in every `C` with

\[
|C|\le x^K,
\qquad
p\mid C\Rightarrow p\le L^{B_t},
\]
one has

\[
\boxed{
\sum_{\substack{q\le x^{1/2}L^{-B_0}\\(q,C)=1}}
\max_{(a,q)=1}\max_{z\le x}
\left|
\sum_{\substack{n\le z\\n\equiv a(q)}}
\mu(n)1_{(n,C)=1}
\right|
\ll_{A,K,B_t}xL^{-A}.
}
\tag{8.2}
\]

The hard witness can be restricted much further: it already includes targets whose prime divisors are all in one proportional interval

\[
p\asymp\log x.
\tag{8.3}
\]

So the remaining issue is **not** a sparse giant-prime correction. It is a collective logarithmic-prime Euler perturbation which cannot be expanded positively to fixed depth.

---

## 9. Comparison with G644

G655 is not blind, but the G644 comparison is deliberately separated from the G655 proof.

G644's current candidate result uses Granville--Shao Theorem 2.1, which is explicitly formulated to handle a multiplicative function depending on the current scale. Its proof architecture does not expand the whole positive `h_C` tail termwise. Therefore G644's candidate positive theorem is perfectly compatible with the G655 obstruction.

The two results say different things:

- G644: a modern uniform multiplicative-function theorem appears to prove the full target-sieved BV interface;
- G655: the specifically requested **finite-prime removal + termwise bare-Möbius BV** architecture cannot independently reproduce that theorem unless it gains a non-absolute treatment of the logarithmic-prime Euler tail.

Thus G655 supplies an independent structural audit, not an independent duplicate promotion of G644.

---

## 10. Route287 consequence

If one were using only the G655 architecture, Route287's ratio gate should **not** be promoted from G655 alone. What G655 unconditionally supplies is:

1. target primes above a sufficiently large fixed log power may be deleted from the selector at arbitrary-log cost;
2. every fixed-polylog truncation of the remaining target Euler operator may be transferred to the source-legal bare-Möbius BV theorem;
3. the only unresolved selector mass is a positive Euler tail generated entirely by logarithmic-sized target primes.

If the separately proposed G644 theorem is hostile-certified, then that theorem supplies the missing non-absolute control and Route287's ratio re-entry can use it. G655 neither strengthens nor weakens that candidate theorem.

Whole H4 remains OPEN.

---

## 11. Exact finite checker

`outputs/G655/checker.py` verifies:

```text
PASS exact f_c = mu * h_c convolution; cases 1992
PASS exact AP convolution for (q,c)=1; cases 513
PASS finite large-target-prime union inequality 16 108
PASS elementary reciprocal Euler mass <= omega(c)+1
PASS fixed-log threshold/root-range exponent ledger
PASS finite medium-prime tail diagnostic
ALL G655 CHECKS PASS
```

These checks validate finite algebra and bookkeeping only.

---

## 12. Primary/project provenance

Directly read project sources:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G655 task: `935fd6e3f524eccc26da7891982c8d118a4a77560be13f59a4e04c740527b6d1`;
- Route287: `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`;
- G619 RESULT: `3d4ac2fff7a1a21e1fdbac6501ee77a0703079526ca140e4e468207510d5ac67`;
- G644 RESULT, comparison only: `cb41b14c42060e5d262c3ac4b9760bbd047541cde021c97c7e67a06babf3cdfa`.

Primary sources directly inspected:

1. M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), Proposition 3. Local PDF SHA-256 `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.
2. H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), printed pp.329--331. The scans were inspected directly; Satz 1a and its `nu(m)` hypothesis occur on p.329, and the target Euler factor used above is on p.330.
3. Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*, arXiv:1002.0442, directly inspected for standard explicit prime-counting/Chebyshev estimates used to build the adversarial proportional-interval target.

No withdrawn/corrected result was used positively.

No Lean/lake command was run. No push was performed. All G655 writes are under `outputs/G655`.

---

## 13. Classification ledger

| Item | G655 verdict |
|---|---|
| exact target-prime split | **PROVED** |
| `p>L^(A+4)` target primes | **ARBITRARY-LOG NEGLIGIBLE** |
| exact `f_C=mu*h_C` | **PROVED** |
| exact AP convolution on `(q,C)=1` | **PROVED** |
| total reciprocal Euler mass | **`O_K(L)` PROVED** |
| fixed `d<=L^J` Euler truncation | **ARBITRARY-LOG BV, literature-dependent on bare mu BV** |
| absolute `d>L^J` tail | **NO-GO for arbitrary-log uniformity** |
| hard target requires giant primes | **NO** |
| hard witness with `p~log x` | **YES / proved architecture witness** |
| naive removal of SW target sparsity restriction | **NOT SOURCE-LEGAL** |
| full target-sieved BV from G655 architecture | **OPEN** |
| G644 candidate full theorem | **compatible comparison, not reproved here** |
| Route287 whole H4 | **OPEN** |
| Goldbach | **OPEN** |

## Parent-facing bottom line

The target-prime splitting requested by G655 is useful, but its outcome is the reverse of the most naive expectation:

\[
\boxed{
\text{very large target primes are elementary; the collective }p\asymp\log x\text{ Euler perturbation is the real obstacle.}
}
\]

One may discard every target prime above `L^(A+4)` at arbitrary-log cost. One may also transfer every fixed-polylog initial portion of the remaining Euler operator to bare Möbius BV. But the positive convolution tail generated by logarithmic-sized target primes has only iterated-log absolute decay, and the original Siebert--Wolke proof has a corresponding half-plane Euler-factor growth obstruction if its sparsity hypothesis is simply removed.

Therefore this particular architecture does **not** independently prove the full target-sieved BV theorem. Its clean successor target is the log-smooth Euler-stability estimate (8.2), with a hard witness already supported on target primes `p~log x`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
