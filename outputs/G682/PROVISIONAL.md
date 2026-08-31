# G682 PROVISIONAL — strict-blind derivation of the U1 affine arithmetic-centering formula

Date: 2026-08-31  
Durable child: `goldbach-g682-260831`  
Logical session: `s_98844300d09346936d3704d8`

## Blindness fence

This provisional was derived **before reading** `outputs/G674`, Route336, Route341, or any file known to be derived from those comparison sources.

Blind inputs actually read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G682.md`;
- hostile-certified Routes316 and 335;
- pre-Route316 exact nonzero-shift sources Routes253, 262, 276, 291, 293;
- hostile/strict-blind evidence G562, G575, G628, G646, G652, G653.

No external theorem is used positively below. The central formulas are algebraic consequences of the hostile-certified affine geometry and elementary Euler/Ramanujan identities.

## Provisional verdict

**EXACT ARITHMETIC-CENTERING DECOMPOSITION DERIVED / SIGNED ARITHMETIC MAIN NOT PROVED SMALL / SINGULAR-SERIES-CENTERED REMAINDER OPEN.**

On every legal nonzero bounded-shift prime-residual U1 cell, after the exact material gcd descent,

\[
Ap_1-Bp_2=C,
\qquad (A,B)=1,
\qquad (AB,C)=1,
\qquad C=cn,
\]

with `c=k/e=O(1)\setminus{0}` and `n~P` prime. The exact local two-prime singular series in the project flat principal normalization is

\[
\mathfrak S(A,B,C)
=2C_2\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\]

However, a local prime may already have been conditioned by the outer physical packet. Such a prime must be removed from the affine Euler product rather than counted twice. After making that removal exactly, the centered packet decomposes **identically** into

\[
\boxed{
\mathcal E_{\rm cent}^{k\ne0}
=
\mathcal M_{\rm arith}
+
\mathcal R_{\rm SS},
}
\]

where

\[
\boxed{
\mathcal M_{\rm arith}
=
\sum_{\xi}
\Omega_\xi
\bigl(\mathfrak S_{\mathcal E_\xi}(A,B,C)-1\bigr)
\mathcal V_\xi,
}
\]

and

\[
\boxed{
\mathcal R_{\rm SS}
=
\sum_{\xi}
\Omega_\xi
\bigl(\mathcal I_\xi-
\mathfrak S_{\mathcal E_\xi}(A,B,C)\mathcal V_\xi\bigr).
}
\]

Here `xi` indexes the exact physical nonzero-k affine cells, `I_xi` is the actual weighted two-giant-prime incidence on that cell, and `V_xi` is **exactly the flat uniform/principal baseline in the same outer normalization**. No Hardy--Littlewood asymptotic is assumed: the decomposition is obtained by adding and subtracting `S_E V`.

The physical coefficient `Omega_xi` remains signed/complex throughout. Therefore the pointwise positive gap of the coefficient-blind singular series does **not** imply that `M_arith` is positive or large after summing physical cells.

---

## 1. Exact physical pair coefficient retained

The hostile-safe character interface of G575 is

\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\]

where `w_n` contains all inherited joint one-count, smooth, numerator-gcd/condition, reciprocity, and any still-surviving arithmetic phase/coupling; no factorization of `w_n` is allowed.

For one energy pair define exactly

\[
\boxed{
\Omega_{12;n}
:=a_n(h_1,r_1,p_1)
\overline{a_n(h_2,r_2,p_2)}.
}
\]

Thus

\[
\Omega_{12;n}
=c_{h_1}\overline{c_{h_2}}
\mu(r_1)\mu(r_2)
\,w_n(h_1,r_1,p_1)
\overline{w_n(h_2,r_2,p_2)}.
\]

On the physical prime-residual component `r_i` are prime, so `mu(r_i)=-1` and their pair product is `+1`; it must **not** be reused as a later sign gain. Any normalized prime-modulus root-number/Gauss phase appearing before this second moment has modulus one; in the literal `|T_n(chi)|^2` pair it cancels only through the exact conjugate pairing. G682 does not count it again as cancellation and does not replace the remaining joint coefficient by a positive scalar.

The exact nonprincipal character identity is

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{1,2}\Omega_{12;n}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}
-\frac1{n-1}
\right).
\]

On the nonzero-shift family the congruence is the exact bounded integer relation

\[
h_1r_2p_2-h_2r_1p_1=kn,
\qquad k\ne0.
\]

After primitive gcd descent this is the affine giant-prime equation above. Hence the physical arithmetic main must be multiplied by `Omega`, not by `+1` or by `|Omega|`.

**Classification:** exact inherited algebra.

---

## 2. Already-conditioned local primes and the no-double-counting rule

Let `mathcal E_xi` be the finite set of **odd** primes whose local condition has already been explicitly incorporated by the outer physical cell/projector and therefore must not be inserted a second time into the two-giant-prime singular series.

The character modulus prime `n` is the canonical example: the G575 principal projector is already the uniform `n`-unit model, while all reciprocal variables are units modulo `n`. Thus, when forming the affine arithmetic correction relative to that conditioned baseline, the `n` Euler factor may and should be omitted. Any other odd local prime already fixed by an exact cell condition is handled identically.

Guardrails:

1. `2` is **not** placed in `mathcal E_xi` under the maintained Route316 normalization. The parity factor is part of the affine two-prime singular series left after flat principal centering; Route653 only certifies arbitrary removal of already-conditioned **odd** factors.
2. An outer residual prime `r_i` is **not automatically deleted** merely because `r_i` itself was required to be prime. Its occurrence as a prime divisor of the slope `A` or `B` changes the local distribution of the *giant-prime forms* and is a distinct conditional local effect. It is removed only if that same local giant-prime condition was explicitly preconditioned elsewhere.
3. The exceptional target-forced layer `n|N` was already isolated as fixed-power sparse in the certified character interface; it is not silently mixed into the generic affine ledger.

Let

\[
E:=\prod_{\ell\in\mathcal E_\xi}\ell,
\qquad
m:=\operatorname{rad}(|AB|),
\qquad
m_{\mathcal E}:=
\prod_{\substack{\ell\mid m\\\ell\notin\mathcal E_\xi}}\ell.
\]

Define the **conditioned singular series** by deleting precisely those already-accounted Euler factors:

\[
\boxed{
\mathfrak S_{\mathcal E}(A,B,C)
:=\prod_{\ell\notin\mathcal E_\xi}L_\ell(A,B,C),
}
\]

with the exact local factor

\[
L_\ell=
\begin{cases}
\ell/(\ell-1),&\ell\mid ABC,\\
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC.
\end{cases}
\]

(the first case includes the exact factor `2` at parity).

This definition is the no-double-counting normalization used below.

---

## 3. Exact conditioned Euler/divisor/Ramanujan ledger

For every prime `ell` not dividing `AB`,

\[
L_\ell
=1+\frac{c_\ell(C)}{(\ell-1)^2},
\]

while for `ell|AB`,

\[
L_\ell=\frac\ell{\ell-1}.
\]

Because Ramanujan sums are multiplicative in the squarefree modulus, deleting the conditioned factors gives the exact identity

\[
\boxed{
\mathfrak S_{\mathcal E}(A,B,C)
=
\frac{m_{\mathcal E}}{\phi(m_{\mathcal E})}
\sum_{\substack{d\ge1\\(d,mE)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{P1}
\]

Here the condition `(d,mE)=1` is deliberate:

- every prime dividing the original slope radical `m` is forbidden from the Ramanujan coordinate `d`, so a slope prime can never occur once through the divisor factor and again through the Ramanujan factor;
- every prime in the already-conditioned set `mathcal E` is forbidden from `d`, so it cannot re-enter after its Euler factor was deleted.

Since `m_E` is squarefree,

\[
\frac{m_{\mathcal E}}{\phi(m_{\mathcal E})}
=
\sum_{s\mid m_{\mathcal E}}
\frac{\mu^2(s)}{\phi(s)}.
\]

Therefore

\[
\boxed{
\mathfrak S_{\mathcal E}(A,B,C)
=
\sum_{s\mid m_{\mathcal E}}
\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,mE)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{P2}
\]

The two coordinates are disjoint by construction. The unique term

\[
(s,d)=(1,1)
\]

is exactly the flat principal/uniform Euler mode `1`. Hence

\[
\boxed{
\mathfrak S_{\mathcal E}-1
=
\sum_{\substack{s\mid m_{\mathcal E},\ d\ge1\\(d,mE)=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)\mu^2(d)c_d(C)}
{\phi(s)\phi(d)^2}.
}
\tag{P3}
\]

No sign claim is made termwise in (P3). The full coefficient-blind unconditioned series has the Route316 fixed positive gap, but the physical sum carries `Omega_xi` and remains signed/complex.

A finite diagnostic check over four small examples verified that the conditioned Euler product and the finite divisor/Ramanujan ledger agree exactly. This finite computation is diagnostic only.

**Classification:** proved exact identity.

---

## 4. Character modulus coherence after correct conditioning

On the live affine cells

\[
C=cn,
\qquad c=k/e=O(1)\setminus\{0\},
\qquad n\asymp P\text{ prime}.
\]

If the character modulus `n` belongs to `mathcal E_xi`, then every Ramanujan modulus in (P1)--(P3) is coprime to `n`. Consequently

\[
\boxed{c_d(cn)=c_d(c)}
\]

for **every** allowed `d`, not merely for `d<n`.

Thus after the no-double-counting deletion of the n-local Euler factor, the entire remaining Ramanujan spectrum is independent of the large prime modulus `n` except through the physical coefficient and archimedean/cell geometry. Prime-modulus averaging therefore does not automatically annihilate the arithmetic main.

**Classification:** proved elementary identity.

---

## 5. Quantitative truncation of the Ramanujan coordinate

Define

\[
\mathfrak S_{\mathcal E}^{(\le D)}
:=
\frac{m_{\mathcal E}}{\phi(m_{\mathcal E})}
\sum_{\substack{d\le D\\(d,mE)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
\]

For squarefree `d`, write

\[
g=(d,\operatorname{rad}(c)),
\qquad d=gv,
\qquad (v,c)=1.
\]

Because `n` has already been excluded and `c_d(C)=c_d(c)`, multiplicativity gives

\[
|c_d(C)|=\phi(g).
\]

Also `phi(d)=phi(g)phi(v)`. Hence

\[
\frac{\mu^2(d)|c_d(C)|}{\phi(d)^2}
=
\frac{1}{\phi(g)\phi(v)^2}.
\]

For squarefree `v`,

\[
\frac v{\phi(v)}
=\prod_{p\mid v}\frac p{p-1}
\le2^{\omega(v)}=\tau(v),
\]

so by the standard elementary divisor bound `tau(v)\ll_\varepsilon v^\varepsilon`,

\[
\sum_{v>Y}\frac{\mu^2(v)}{\phi(v)^2}
\ll_\varepsilon Y^{-1+\varepsilon}.
\]

Since `c=k/e` is bounded on the exact packet, only `O_k(1)` divisors `g` occur. Therefore

\[
\boxed{
\sum_{\substack{d>D\\(d,mE)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}
\ll_{\varepsilon,k}D^{-1+\varepsilon}.
}
\tag{P4}
\]

and consequently

\[
\boxed{
\mathfrak S_{\mathcal E}
=
\mathfrak S_{\mathcal E}^{(\le D)}
+O_{\varepsilon,k}\!\left(
\frac{m_{\mathcal E}}{\phi(m_{\mathcal E})}
D^{-1+\varepsilon}
\right).
}
\tag{P5}
\]

Since `m_E` is polynomially bounded in `N`,

\[
\frac{m_{\mathcal E}}{\phi(m_{\mathcal E})}=N^{o(1)}.
\]

Thus taking `D=(log N)^B` gives a cellwise truncation error

\[
(\log N)^{-B(1-\varepsilon)+o(1)}.
\]

This is only a truncation statement. It does **not** prove cancellation of the retained low modes.

At the physical packet level, if `M_arith^(<=D)` denotes the same signed main with (P3) restricted to `d<=D`, then rigorously

\[
\boxed{
|\mathcal M_{\rm arith}-\mathcal M_{\rm arith}^{(\le D)}|
\ll_{\varepsilon,k}
D^{-1+\varepsilon}
\sum_\xi
|\Omega_\xi|\mathcal V_\xi
\frac{m_{\mathcal E_\xi}}{\phi(m_{\mathcal E_\xi})}.
}
\tag{P6}
\]

No claim is made here that the absolute mass on the right already meets the Route293 target.

**Classification:** proved truncation lemma.

---

## 6. Exact arithmetic-centering formula

For each legal nonzero-k affine cell `xi`, define

\[
\mathcal R_\xi^{\rm SS}
:=
\mathcal I_\xi-
\mathfrak S_{\mathcal E_\xi}(A,B,C)\mathcal V_\xi.
\]

Then the elementary identity

\[
\mathcal I_\xi-\mathcal V_\xi
=
\bigl(\mathfrak S_{\mathcal E_\xi}-1\bigr)\mathcal V_\xi
+\mathcal R_\xi^{\rm SS}
\]

remains valid after multiplying by the exact signed/complex physical coefficient and summing all legal cells. Hence

\[
\boxed{
\mathcal E_{\rm cent}^{k\ne0}
=
\underbrace{
\sum_\xi\Omega_\xi
(\mathfrak S_{\mathcal E_\xi}-1)\mathcal V_\xi
}_{\displaystyle \mathcal M_{\rm arith}}
+
\underbrace{
\sum_\xi\Omega_\xi
(\mathcal I_\xi-
\mathfrak S_{\mathcal E_\xi}\mathcal V_\xi)
}_{\displaystyle \mathcal R_{\rm SS}}.
}
\tag{P7}
\]

Equation (P7) is the requested exact decomposition into a **signed arithmetic main** plus a **singular-series-centered remainder**.

Using (P3), the arithmetic main has the explicit no-double-counting mode ledger

\[
\boxed{
\mathcal M_{\rm arith}
=
\sum_\xi\Omega_\xi\mathcal V_\xi
\sum_{\substack{s\mid m_{\mathcal E_\xi},\ d\ge1\\(d,mE)=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)\mu^2(d)c_d(C)}
{\phi(s)\phi(d)^2}.
}
\tag{P8}
\]

There is no duplicate local prime between `s`, `d`, and the conditioned set `mathcal E`.

**Classification:** exact algebra / proved formula.

---

## 7. What is and is not proved

The coefficient-blind Route316 series is uniformly separated from the flat mode. That fact establishes that uniform centering is not arithmetic centering. It does **not** establish the size of the signed sum (P8).

Accordingly:

- `M_arith` is an **exactly identified physical signed/complex principal term**;
- `M_arith` being `o(Q_0P L^{-4})`, or even gaining any fixed log, is **OPEN**;
- `R_SS` satisfying the needed fixed-log bound is **OPEN**;
- the `k=0` proportional/literal diagonal compensation is separate and cannot be counted again in (P7), which is only `k!=0`;
- Route335's exact root-number/linear reassembly gives no algebraic saving (`sigma=0`) and does not remove the low arithmetic modes;
- no whole U1 component is deleted;
- Goldbach remains OPEN.

A sufficient successor theorem may attack `M_arith` and `R_SS` jointly, but any correct statement must keep the full physical coefficient and the conditioned-local-prime ledger rather than silently replacing `S_E` by `1`.

## Provisional claim table

| Claim | blind provisional status |
|---|---|
| exact physical pair coefficient `Omega=a_1 conjugate(a_2)` retained | **exact/inherited** |
| affine local root law / full singular series | **hostile-certified input** |
| conditioned Euler product deleting already-used odd local primes | **proved definition/algebra** |
| no-double-counting formula (P1)--(P3) | **proved exact identity** |
| `n`-conditioned Ramanujan spectrum satisfies `c_d(cn)=c_d(c)` | **proved** |
| Ramanujan tail (P4)--(P6) | **proved truncation lemma** |
| centered packet decomposition (P7)--(P8) | **proved exact identity** |
| arithmetic main is small | **OPEN / not claimed** |
| singular-series-centered remainder gains a fixed log | **OPEN** |
| root-number/Mobius sign can be reused after positive norm | **NO** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

This provisional is now frozen before the forbidden comparison sources are opened.
