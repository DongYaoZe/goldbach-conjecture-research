# Parent Route 102 — exact high-divisor Möbius–log compression to a boundary coefficient times Lambda

Date: 2026-08-30
Status: **exact parent algebra, finite-checked; analytic closure open.** This route supersedes the naive Route101 proposal of taking the absolute mass of one Möbius parity. It keeps the positive/negative high-divisor cells coupled until the exact `mu*log=Lambda` cancellation has occurred.

Fix a cutoff
\[
R\ge 1
\]
(and in the main architecture eventually `R=alpha_0=exp((log log(3N))^3)`). Define
\[
\mu_{\le R}(d):=\mu(d)1_{d\le R},\qquad
\mu_{>R}:=\mu-\mu_{\le R},
\tag{102.1}
\]
and the truncated high-divisor logarithmic coefficient
\[
\boxed{
Q_R(n):=(\mu_{>R}*\log)(n)
      =\sum_{\substack{a\mid n\\a>R}}\mu(a)\log\frac na .
}
\tag{102.2}
\]
Also put
\[
\boxed{
M_R(m):=(\mu_{\le R}*\mathbf 1)(m)
       =\sum_{\substack{d\mid m\\d\le R}}\mu(d).
}
\tag{102.3}
\]
Here `*` is Dirichlet convolution and `1` is the constant-one arithmetic function.

The key exact identity is
\[
\boxed{
Q_R=\Lambda-M_R*\Lambda.
}
\tag{102.4}
\]
Since `M_R(1)=1`, this is equivalently
\[
\boxed{
Q_R(n)
=-\sum_{\substack{m\mid n\\m>1}}M_R(m)\Lambda(n/m).
}
\tag{102.5}
\]
Thus the entire parity-oscillating high-divisor packet is converted, before any absolute value, into a **boundary Möbius divisor-sum coefficient** `M_R` convolved with a von-Mangoldt / prime-power slot.

No distribution theorem is used in (102.4)--(102.5).

---

## 1. Proof of the exact compression

Use the classical exact identity
\[
\log=\mathbf 1*\Lambda.
\tag{102.6}
\]
Then
\[
\begin{aligned}
Q_R
&=(\mu-\mu_{\le R})*\log\\
&=\mu*\log-\mu_{\le R}*\mathbf 1*\Lambda\\
&=\Lambda-M_R*\Lambda,
\end{aligned}
\tag{102.7}
\]
because `mu*1=delta_1`. This proves (102.4), and separating the `m=1` term proves (102.5).

Two immediate support facts are exact:
\[
M_R(1)=1,
\qquad
M_R(m)=0\quad(1<m\le R),
\tag{102.8}
\]
so
\[
Q_R(n)=0\quad(n\le R).
\tag{102.9}
\]

This is the global version of the factor-moving cancellation exposed by Route101. A prime factor may be moved from the Möbius divisor slot into the logarithmic complementary slot; summing all such moves first is exactly what (102.7) performs.

---

## 2. Exact largest-prime recursion

Let `p>R` be prime and `(p,m)=1`. For `m>1`, split the divisors of `pm` according to whether they contain `p`. The divisors not containing `p` give
\[
Q_R(m)+\log p\sum_{\substack{d\mid m\\d>R}}\mu(d),
\]
while the divisors containing `p` give
\[
-\sum_{d\mid m}\mu(d)\log\frac md=-\Lambda(m).
\]
Since `sum_{d|m}mu(d)=0` for `m>1`,
\[
\sum_{\substack{d\mid m\\d>R}}\mu(d)=-M_R(m).
\]
Hence
\[
\boxed{
Q_R(pm)=Q_R(m)-\Lambda(m)-\log p\,M_R(m)
\qquad(p>R,\ (p,m)=1,\ m>1).
}
\tag{102.10}
\]
For `m=1`, separately,
\[
Q_R(p)=0.
\tag{102.11}
\]

A particularly clean collar follows. If
\[
p>R,\qquad 1<m\le R,\qquad(p,m)=1,
\]
then `Q_R(m)=M_R(m)=0`, so
\[
\boxed{Q_R(pm)=-\Lambda(m).}
\tag{102.12}
\]
Therefore a large-prime times **non-prime-power** small total cofactor is annihilated exactly. Only a small prime-power cofactor survives in this collar.

More generally, if `p>R`, `(p,m)=1`, `1<m<=R`, and `k>=1`, then the same direct divisor calculation gives
\[
\boxed{Q_R(p^k m)=-\Lambda(m),}
\tag{102.13}
\]
whereas
\[
Q_R(p^k)=-(k-1)\log p.
\tag{102.14}
\]
The prime-power exception is explicit and sparse.

**Important scope warning.** Equations (102.12)--(102.13) concern a large prime factor of the **total additive summand** `n=ab`, not merely a large prime factor of the modulus/divisor `a`. Thus they do not by themselves certify the G214 giant-prime-modulus family; in that family the complementary dense factor `b` is part of the total cofactor after factor-moving. The point of Route102 is precisely to change coordinates from `(a,b)` to their total product before theorem matching.

---

## 3. Strict high-high ordinary packet becomes an additive convolution of Q_R

Define the ordinary (non-centered-atom) strict high-high physical packet
\[
\mathcal H_R^{(0)}(N)
:=\sum_{\substack{ab+cd=N\\a>R,\ c>R}}
\mu(a)\mu(c)\log b\log d.
\tag{102.15}
\]
Group the first pair by `x=ab` and the second by `y=cd`. For each `x`,
\[
\sum_{\substack{ab=x\\a>R}}\mu(a)\log b=Q_R(x),
\]
and similarly on the second side. Therefore
\[
\boxed{
\mathcal H_R^{(0)}(N)
=\sum_{x+y=N}Q_R(x)Q_R(y).
}
\tag{102.16}
\]
This is exact. In particular, the `N`-scale positive and negative Möbius-parity masses from Route101 are not separate analytic objects after the legal recombination; they are internal cancellations inside the two `Q_R` coefficients.

Substituting (102.5) twice yields the fully compressed prime-power boundary kernel
\[
\boxed{
\mathcal H_R^{(0)}(N)
=\sum_{\substack{m_1,m_2>1}}
M_R(m_1)M_R(m_2)
\sum_{\substack{r,s\ge1\\m_1r+m_2s=N}}
\Lambda(r)\Lambda(s),
}
\tag{102.17}
\]
where only finitely many terms occur. This identity exposes the new analytic object: a two-prime (prime-power) linear-form correlation averaged against the boundary coefficients `M_R(m_i)`.

The signs in (102.17) are the signs of `M_R(m_1)M_R(m_2)`, **not** the raw parities `mu(a)mu(c)` from the original divisor cells.

---

## 4. Route086 centered d=1 atom

Route086 uses
\[
G_N(d)=\log d+\mathfrak S(N)1_{d=1}.
\tag{102.18}
\]
Hence its strict high-high raw packet is
\[
\mathcal H_R(N)
:=\sum_{\substack{ab+cd=N\\a>R,c>R}}
\mu(a)\mu(c)\log b\,G_N(d).
\tag{102.19}
\]
Define
\[
Q_R^{G}(y)
:=\sum_{\substack{c\mid y\\c>R}}\mu(c)G_N(y/c).
\tag{102.20}
\]
The `d=1` term occurs exactly when `c=y>R`, so
\[
\boxed{
Q_R^{G}(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.
}
\tag{102.21}
\]
Therefore
\[
\boxed{
\mathcal H_R(N)
=\sum_{x+y=N}Q_R(x)Q_R^{G}(y)
=\mathcal H_R^{(0)}(N)+\mathfrak S(N)\mathcal E_R(N),
}
\tag{102.22}
\]
where
\[
\boxed{
\mathcal E_R(N)
:=\sum_{\substack{x+y=N\\y>R}}Q_R(x)\mu(y).
}
\tag{102.23}
\]
Using (102.5),
\[
\boxed{
\mathcal E_R(N)
=-\sum_{m>1}M_R(m)
\sum_{\substack{r,y\ge1\\mr+y=N\\y>R}}
\Lambda(r)\mu(y).
}
\tag{102.24}
\]
Thus the centered atom leaves a distinct **prime--Möbius shifted correlation with boundary coefficient `M_R`**. Route102 does not claim this term is negligible. It is an explicit remaining parity-sensitive theorem interface.

This separation is useful: the ordinary log--log high-high term becomes a prime--prime boundary kernel, while the centered atom becomes a prime--Möbius boundary kernel. They should not be conflated.

---

## 5. Structure of M_R

The boundary coefficient itself has elementary exact cancellations.

If `m>R` is `R`-rough (all prime factors exceed `R`), the only divisor `<=R` is `1`, so
\[
M_R(m)=1.
\tag{102.25}
\]

If
\[
m=p s,\qquad p>R,\qquad 1<s\le R,\qquad(p,s)=1,
\]
then no divisor containing `p` is `<=R`, hence
\[
M_R(ps)=\sum_{d\mid s}\mu(d)=0.
\tag{102.26}
\]
For `s=1`, `M_R(p)=1`.

Thus `M_R` does **not** simply mark all integers above the cutoff. It vanishes whenever the below-cutoff divisor lattice is complete, and survives only when the cutoff truncates that Möbius lattice (or when there are no nontrivial low divisors). This is the exact cutoff-boundary object that the informal factor-moving picture was trying to isolate.

For a prime `p\parallel m` (equivalently `v_p(m)=1`), a useful exact recursion is
\[
M_R(m)=M_R(m/p)-M_{R/p}(m/p).
\tag{102.27}
\]
This formula must **not** be read literally when `p^2\mid m`: the naive divisor split then includes nonsquarefree terms where Möbius vanishes. A repetition-safe form is first
\[
M_R(m)=M_R(\operatorname{rad}m),
\]
and then, for `p\mid\operatorname{rad}m`,
\[
M_R(m)=
M_R\!\left(\frac{\operatorname{rad}m}{p}\right)
-M_{R/p}\!\left(\frac{\operatorname{rad}m}{p}\right).
\tag{102.27'}
\]
The counterexample to the unrestricted reading is `R=3,m=4,p=2`: `M_3(4)=0` while `M_3(2)-M_{3/2}(2)=-1`. Iterating the radicalized form is the canonical Buchstab/subset-lattice way to expose threshold-crossing divisors without double-counting; whether it yields a quantitatively useful sieve majorant is an analytic question, not an algebraic one.

---

## 6. Relation to Routes097, 100, 101 and G214/G215

1. **Route101 no-go is explained, not contradicted.** The absolute negative parity mass can be `>>N`, but those large cells cancel against positive cells inside `Q_R` before (102.16) is formed. Hence one must never take the parity absolute value before the compression.

2. **Route100 becomes more useful if certified.** Route100 says the low-boundary union extracts the unique singular-series main and leaves precisely the strict high-high raw packet. Route102 then gives an exact second coordinate change for that packet.

3. **Route097 modulus factorability is no longer the only natural geometry.** In (102.17), the primary outer variables are boundary coefficients `M_R(m_i)` and the inner variables are von Mangoldt weights. A theorem may be applied after this recombination rather than to each original high modulus `a,c` separately. This does not automatically solve the positive-density nonfactorable modulus complement, but it explains why that complement may be an artifact of taking absolute values before the `mu*log` convolution is completed.

4. **G214/G215 must distinguish modulus cofactor from total-product cofactor.** A giant prime `p|a` with small `a/p` does not imply the collar (102.12), because the dense factor `b` remains in `ab/p`. Any future giant-prime theorem should start from (102.10) or (102.17), not from the false replacement `mu(a)log b -> Lambda(a/p)` cellwise.

5. The remaining analytic targets are now sharply separated:
   - the prime--prime boundary kernel (102.17);
   - the centered prime--Möbius boundary kernel (102.24);
   - quantitative information on `M_R`, including its threshold-crossing/Buchstab structure.

---

## 7. Finite audit

`audit/route102_truncated_mu_log_check.py` verifies by exhaustive finite arithmetic:

- direct definition (102.2) equals (102.4) and (102.5);
- `M_R(m)=0` for `1<m<=R`;
- the large-prime collar (102.12)--(102.14);
- the direct four-variable strict high-high ordinary sum equals (102.16);
- the Route086 `G_N(1)=S` version equals (102.22) for an arbitrary positive test constant `S`.

The finite checker is diagnostic only; the identities above are proved algebraically.

---

## 8. Current classification

- `Q_R = Lambda - M_R*Lambda`: **EXACT / PROVED**.
- raw high-divisor parity cells may be recombined into `Q_R` before absolute values: **EXACT / PROVED**.
- strict high-high ordinary packet `= sum_{x+y=N}Q_R(x)Q_R(y)`: **EXACT / PROVED**.
- prime--prime boundary expansion (102.17): **EXACT / PROVED**.
- centered Route086 atom reduces to prime--Möbius boundary kernel (102.24): **EXACT / PROVED**.
- large-prime + nontrivial small total cofactor collar `Q_R(pm)=-Lambda(m)`: **EXACT / PROVED**, with the total-product scope warning above.
- `M_R` boundary kernel admits sufficient cancellation for Goldbach: **OPEN**.
- (102.17) or (102.24) is controlled at the needed `N/log N` scale by current literature: **NOT YET CERTIFIED**.
- Goldbach conjecture: **OPEN**.
