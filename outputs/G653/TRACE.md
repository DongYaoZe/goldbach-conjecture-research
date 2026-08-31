# G653 TRACE — hostile primary-source and normalization audit of the G646 singular-series obstruction

Date: 2026-08-31  
Durable child: `goldbach-g653-260831`  
Logical session: `s_0536508d096e7b3579d932bf`

Goldbach is treated as OPEN throughout.

## T00 — task, scope, and source chain

Task G653 asks for a hostile audit of G646 / Route307, not a new closure attempt.

Read directly:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G653.md` — SHA-256 `6c2fc733a9e529ddc9c1a43b345cafb2318afacbe14759300493c9570af05230`;
- `tasks/G653_PROMPT.txt` — SHA-256 `83dfc11eff5506186975ec7a203c531bb593739292f4d96c51a5553870c26ada`;
- G646 RESULT/TRACE;
- Route307 candidate synthesis;
- hostile-certified Routes253/262 and repaired Routes276/293;
- hostile audits G575/G590/G591 and G628.

Primary sources independently inspected:

1. Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 Jan 2025, author-hosted Penn State PDF. The cached project copy is `outputs/G590/sources/vaughan_selberg_sieve_2025.pdf`, SHA-256 `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`. Independent direct inspection confirmed:
   - Selberg Theorem 1 at PDF viewer page index 100 (one-based page 101);
   - Goldbach Example 5 at viewer page index 47;
   - the twin-prime/dimension-two denominator calculation around indices 134ff;
   - the final classical two-prime upper-bound scale around index 170.
2. Natalie Evans, *Correlations of Almost Primes*, Math. Proc. Camb. Phil. Soc. 174 (2023), 301–344, DOI 10.1017/S0305004122000251. Direct inspection confirmed on article p.301 the classical singular series
   \[
   \mathfrak S(h)=2\Pi_2\prod_{p\mid h,p>2}\frac{p-1}{p-2}
   \]
   and the normalization
   \[
   \text{two-point prime correlation}\sim\mathfrak S(h)\times(\text{one-point prime density})^2.
   \]
   Theorem 1.3 on p.303 is an almost-all-shift E2 correlation theorem. It is used only as a normalization/interface comparison, not as a positive theorem for G653.

No blindness fence is imposed by G653. No Lean/lake and no push.

---

## T01 — exact live affine geometry

Use the hostile-certified prime-residual nonzero-shift packet

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime},
\]

with

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\qquad 9/16<\beta<7/12.
\]

G628 gives

\[
(q_1,q_2)=1.
\]

The exact bounded nonzero shift is

\[
h_2q_1-h_1q_2=kn,
\qquad n\asymp P\text{ prime},\quad k\ne0.
\]

Write

\[
e=(h_1,h_2),\qquad h_i=e a_i,\qquad(a_1,a_2)=1,\qquad c=k/e.
\]

Then

\[
\boxed{a_2r_1p_1-a_1r_2p_2=cn.}
\tag{T1.1}
\]

G646 now defines

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn.
\tag{T1.2}
\]

The hostile issue is whether these are already primitive, because Route262/G590 normally divide by

\[
g=(h_2r_1,h_1r_2),
\]
not merely by e.

---

## T02 — missing bridge audited: on the prime-residual packet, g=e exactly

Put

\[
t=(a_2r_1,a_1r_2),
\qquad g=et.
\]

The residual primes are distinct because `(q_1,q_2)=1`. Also the material slopes satisfy

\[
|a_i|\ll H/e\cdot L^{O(1)},
\qquad r_i\asymp R=H^2.
\]

Thus for large N on every compact strict cell,

\[
0<|a_i|<r_j
\]
for either residual prime r_j.

Any prime divisor of t would have to arise in one of four ways:

- divide both a_1 and a_2 — impossible since `(a_1,a_2)=1`;
- divide both r_1 and r_2 — impossible since the residual primes are distinct;
- equal r_1 and divide a_1 — impossible by `|a_1|<r_1`;
- equal r_2 and divide a_2 — impossible by `|a_2|<r_2`.

Therefore

\[
\boxed{t=1,\qquad g=e.}
\tag{T2.1}
\]

This is the exact bridge that G646 uses implicitly when it cites Route262/G590 after the e-descent. It should be stated explicitly, but it does not alter the G646 packet.

The independent checker verifies 28,560 finite toy instances of this bridge under the same size/coprimality pattern.

Classification: **proved lemma / documentation clarification**.

---

## T03 — gcd hypotheses for the affine prime pair

By (T2.1), G646's A,B are the primitive Route262 slopes, so

\[
\boxed{(A,B)=1.}
\tag{T3.1}
\]

It remains to audit `(AB,C)=1`.

Suppose a prime ell divides A and C. Since

\[
|A|\ll HRL^{O(1)}=P/G\cdot L^{O(1)}<n
\]
by a fixed power, ell cannot be n. Hence ell divides bounded/polylogarithmic c. Reducing

\[
Ap_1-Bp_2=C
\]
modulo ell gives `B p_2=0 mod ell`. Since `(A,B)=1`, ell does not divide B, hence ell=p_2. But `p_2~G` exceeds every fixed polylogarithm, contradiction. The B-side is symmetric. Thus

\[
\boxed{(AB,C)=1.}
\tag{T3.2}
\]

This reproduces Route262/G590 in the exact G646 variables.

Classification: **proved lemma**.

---

## T04 — exact local root count and parity factor

Given one solution of

\[
Ap_1-Bp_2=C,
\]
all solutions are

\[
p_1=u_0+Bt,\qquad p_2=v_0+At.
\]

For a prime ell let

\[
\nu(\ell)=\#\{t\bmod\ell:(u_0+Bt)(v_0+At)\equiv0\pmod\ell\}.
\]

Using (T3.1)–(T3.2):

- if `ell|A` or `ell|B`, exactly one form has one root and the other is a nonzero constant;
- if `ell` divides neither slope, both forms have one root and the roots coincide iff `ell|C`.

Hence exactly

\[
\boxed{
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}}
\tag{T4.1}
\]

On nonempty physical support p_1,p_2 are odd. If A,B are both odd, C must be even; if exactly one of A,B is even, then 2 divides AB. They cannot both be even. With `(AB,C)=1`, exactly one of `2|AB` or `2|C` occurs. Therefore

\[
\boxed{2\mid ABC,\qquad\nu(2)=1.}
\tag{T4.2}
\]

The local Hardy–Littlewood/Selberg ratio is

\[
L_\ell:=
\left(1-\frac{\nu(\ell)}\ell\right)
\left(1-\frac1\ell\right)^{-2}.
\]

Thus

\[
L_2=2,
\]

for odd generic ell

\[
L_\ell=1-\frac1{(\ell-1)^2},
\]

and for odd `ell|ABC`

\[
L_\ell=\frac\ell{\ell-1}
=\left(1-\frac1{(\ell-1)^2}\right)
\frac{\ell-1}{\ell-2}.
\]

Therefore G646's formula is exact:

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2}.
}
\tag{T4.3}
\]

The checker verifies the root law and finite Euler products independently.

Classification: **proved exact local algebra**.

---

## T05 — Vaughan source audit

Vaughan's author-hosted Selberg notes support the sieve interface, with one important citation discipline point already identified by G591:

- Theorem 1 is the general Selberg upper-bound theorem for an arbitrary nonnegative sequence with `A_d=f(d)X+R_d` and `0<=f(p)<1`.
- Goldbach Example 5 explicitly has `rho(p)=1` for `p|X` and `rho(p)=2` otherwise, but only in the unit-slope Goldbach model.
- The twin-prime calculation establishes the dimension-two denominator/logarithmic scale.

Therefore **Example 5 alone is not a theorem for arbitrary A,B**. The legal chain is:

\[
\text{Vaughan Theorem 1}
+\text{independently proved local root count (T4.1)}
+\text{dimension-two denominator calculation}.
\]

This exactly matches G591's prior source repair. G646 itself does not positively invoke a new sieve theorem, but its inherited Route262 local-density base is source-safe under this formulation.

Classification: **primary-source PASS with citation-scope clarification**.

---

## T06 — uniform lower gap above 1

Every exceptional correction in (T4.3) is >1, so

\[
\mathfrak S(A,B,C)\ge2C_2.
\]

Now

\[
C_2=\frac34
\prod_{\ell\ge5\text{ prime}}
\left(1-\frac1{(\ell-1)^2}\right).
\]

For `0<=x_j<1`,

\[
\prod_j(1-x_j)\ge1-\sum_jx_j.
\]

Also

\[
\sum_{\ell\ge5\text{ prime}}\frac1{(\ell-1)^2}
\le\sum_{m=4}^\infty\frac1{m^2}
<\frac1{16}+\int_4^\infty x^{-2}\,dx
=\frac5{16}.
\]

Therefore

\[
C_2>\frac34\frac{11}{16}=\frac{33}{64}
\]

and

\[
\boxed{
\mathfrak S(A,B,C)>\frac{33}{32}=1+\frac1{32}.
}
\tag{T6.1}
\]

No numerical value of C_2 is needed.

Classification: **proved lemma / PASS**.

---

## T07 — robustness under already-conditioned large-prime local factors

A normalization concern is that the prime n is also the character modulus being centered. Since `n|C`, the formal Euler product (T4.3) includes an n-local exceptional factor. One must not manufacture the obstruction by counting an n-local effect that the character conditioning already removed.

Let E be any finite set of odd primes whose local conditions are already treated/conditioned separately (for example n, or selected large residual primes). Define the conditioned product by simply omitting their local factors:

\[
\mathfrak S_E
:=2\prod_{\substack{\ell>2\\\ell\notin E}}L_\ell.
\]

For every remaining odd prime,

\[
L_\ell\ge g_\ell:=1-\frac1{(\ell-1)^2}.
\]

Hence

\[
\mathfrak S_E
\ge
2\prod_{\substack{\ell>2\\\ell\notin E}}g_\ell
=
\frac{2C_2}{\prod_{\ell\in E}g_\ell}
>2C_2
>\frac{33}{32}.
\tag{T7.1}
\]

Thus the fixed positive gap does **not** depend on retaining the n-local factor, nor on any finite collection of large exceptional-prime factors. The obstruction is robustly carried by parity plus the remaining local covariance.

This is a normalization strengthening of G646.

Classification: **proved lemma**.

---

## T08 — exact divisor/Ramanujan expansion

Let

\[
m=\operatorname{rad}(|AB|).
\]

For ell not dividing m,

\[
L_\ell=1+\frac{c_\ell(C)}{(\ell-1)^2},
\]

and for ell dividing m,

\[
L_\ell=\frac\ell{\ell-1}.
\]

Therefore

\[
\boxed{
\mathfrak S(A,B,C)
=
\frac m{\phi(m)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{T8.1}
\]

Since

\[
\frac m{\phi(m)}
=
\sum_{s\mid m}\frac{\mu^2(s)}{\phi(s)},
\]

we get

\[
\boxed{
\mathfrak S(A,B,C)
=
\sum_{s\mid m}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{T8.2}
\]

The `(s,d)=(1,1)` term is exactly 1. Other terms are not claimed termwise positive. The full sum nevertheless has the positive gap (T6.1).

Parity is especially explicit:

- if `2|AB`, the `s=2,d=1` mode contributes +1;
- if `2|C`, the `s=1,d=2` mode contributes `c_2(C)=+1`.

Because `(AB,C)=1`, exactly one occurs.

The checker independently verifies finite versions of (T8.1)–(T8.2).

Classification: **proved exact identity / PASS**.

---

## T09 — what principal-character centering actually subtracts

G575/Route253 give the exact prime-modulus identity

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{x,y}a_x\overline{a_y}
\left(1_{F(x)\equiv F(y)\ (n)}-\frac1{n-1}\right).
\tag{T9.1}
\]

Thus the principal character subtracts exactly the **uniform n-unit model**. It does not insert any projector at the unrelated small primes ell in (T8.2).

The independent checker verifies the finite nonprincipal-character kernel for six prime moduli.

The normalization interpretation is also consistent with Evans' primary article: for ordinary prime correlations, the Hardy–Littlewood singular series multiplies the product of the two one-point prime densities. Thus the singular series is precisely the ratio between joint local density and the independent/uniform product model.

Consequently, under the purely hypothetical positive affine Hardy–Littlewood comparison

\[
\mathcal I=\mathfrak S\mathcal V+\text{smaller error},
\]
where V is the matching product-of-marginals/archimedean uniform main, principal centering leaves

\[
\boxed{(\mathfrak S-1)\mathcal V}
\tag{T9.2}
\]
up to the smaller errors and harmless `1/(n-1)` versus `1/n` normalization corrections. By T7, even conditioning away the n-local Euler factor does not remove the fixed gap.

Classification: **exact algebra for the centering kernel; literature-supported normalization comparison; hypothetical HL asymptotic not claimed as a theorem**.

---

## T10 — audit of physical compensation

The maintained project has two deterministic centerings:

1. principal-character/uniform residue centering modulo n;
2. exact geometric compensation of the zero-shift `k=0` Gram/diagonal.

The G646 singular-series obstruction is on the live `k!=0` affine family. The zero-shift compensator therefore has disjoint support and cannot remove (T8.2).

No Route253/276/293 term was found which subtracts the complete nontrivial `(s,d)!=(1,1)` small-prime spectrum on the nonzero shifts. There is also no certified zero-mean identity for the material/root-number weight against these modes.

Hence the only presently available way the arithmetic main could disappear is **genuine signed cancellation** from the physical coefficient W. G646 explicitly leaves that as Stage A and does not infer a positive lower bound for the true signed packet.

Classification: **PASS; no hidden compensator found; signed cancellation remains OPEN**.

---

## T11 — Evans source/interface audit

Evans' primary article supports only the modeling statement needed here:

- Eq. (1.2) displays the standard singular series with parity factor 2 and exceptional-prime corrections `(p-1)/(p-2)`;
- Eq. (1.3) normalizes a two-point prime correlation by the square of the one-point prime density;
- Theorem 1.3 is an E2 correlation theorem for almost all shifts in a large shift range.

It does **not** prove the fixed-adversarial-target, unequal-growing-slope, weighted affine packet required by G646. G646 uses it only as a comparison and that use is source-correct.

Classification: **primary-source PASS as a no-go/model comparison; not a positive attachment**.

---

## T12 — final verdict

The hostile audit returns

\[
\boxed{\textbf{PASS WITH EXPLICIT INTERFACE CLARIFICATIONS.}}
\]

The core G646/Route307 obstruction survives:

1. G646's e-descent really is primitive on the prime-residual packet because `g=e` by the residual-prime/material-size ledger.
2. `(A,B)=1` and `(AB,C)=1` hold exactly.
3. The local root count and parity factor are exact.
4. The singular series formula is exact.
5. The elementary lower gap `>33/32` is rigorous and remains true after omitting already-conditioned large-prime local factors such as n.
6. Principal-character centering subtracts only the uniform n-unit model / product marginal, not the full arithmetic singular series.
7. The physical zero-shift compensator is disjoint from the nonzero affine family and does not remove the small-prime bias.
8. The actual signed material/root-number coefficient could still cancel the bias; that is precisely the open Stage-A theorem and no lower bound for the signed packet is claimed.

The only repairs are expository/interface-level:

- explicitly state the bridge `g=e` before invoking Route262's primitive A,B;
- distinguish the formal full Euler product from a version conditioned on the already-handled n-local factor. The gap survives either normalization.

No U1 deletion and no Goldbach proof result.

---

## T13 — checker

`outputs/G653/checker.py` independently reports:

```text
g=e bridge checks: 28560
local-root checks: 70
finite singular-product checks: 7
finite Ramanujan/divisor checks: 7
parity-mode checks: 7
uniform lower-gap target: 2*C2 > 33/32 > 1
principal-character kernel checks: PASS
ALL ASSERTIONS PASSED
```

Finite checks diagnose algebra only and do not prove the infinite prime-correlation theorem.
