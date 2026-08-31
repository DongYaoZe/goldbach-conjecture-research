# G578 RESULT — hostile duplicate of G569 close-product deletion and lcm double-Kloosterman transform

Date: 2026-08-31  
Durable child: `goldbach-g578-260831`

## Verdict

**PASS. No repair required.**

G578 independently rederived the G569 component result under a strict blind fence, froze the provisional before opening G569/Route241/Route246/Route247, and then found exact agreement on the close-product deletion, gcd boundaries, lcm reciprocity, completion length, and primitive double-Kloosterman factorization.

On the hostile-certified Route214/G501 balanced transformed Type-II packet, put

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m,
\qquad
n\asymp P.
\]

The product coefficient satisfies

\[
|\gamma_n|\le P^{o(1)}
\]

because the original Type-II arrays are divisor-bounded and each product has only divisor-many relevant representations.

For every fixed `eta>0`, the exact product diagonal and every off-diagonal pair with

\[
0<|n_1-n_2|\le P^{3/4-\eta}
\]

are unconditionally below the critical second-moment scale:

\[
\boxed{
\mathcal M_{\rm diag}\ll P^{2+o(1)},
}
\]

and

\[
\boxed{
\mathcal M_{\rm close}
\ll P^{11/4-\eta+o(1)}.
}
\]

Equivalently, before the final modulus Cauchy square root, the close-product sector improves the Route214 binding `P^{15/8}` branch by

\[
\boxed{P^{-\eta/2+o(1)}}.
\]

Thus a successor theorem may restrict the unresolved balanced I30 central second moment to the genuinely far-product sector

\[
\boxed{|l_1m_1-l_2m_2|>P^{3/4-\eta}}
\]

for any fixed positive `eta`, subject to the inherited small internal/cross-gcd anatomy. This is a component deletion only; the far-product core is not closed.

**Goldbach remains OPEN.**

---

## 1. Blind certification discipline

The G578 packet required a strict blind duplicate of G569. Before `PROVISIONAL.md` was frozen, G578 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`;
- `outputs/G501/RESULT.md` and `TRACE.md`.

It did **not** read:

- `outputs/G569/*`;
- Route246/247 sections derived from G569;
- Route241.

The independent provisional file was then written, marked read-only, and hashed:

`outputs/G578/PROVISIONAL.md`

SHA-256:

`5f420274c6a1940865526d0c75620bf98eb70969ebba7742b49c5dd5a99d07d3`.

Its blind verdict was already **PASS**.

Only after that freeze were G569 and the later parent routes opened.

---

## 2. Certified starting packet and dense transformed modulus

Route214/G501 gives a theorem-facing balanced Type-II packet of the form

\[
W_C(A)
=
\sum_{l\sim P^{1/2}}
\sum_{m\sim P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\qquad C\asymp Q_*=P N^{o(1)},
\]

with:

- fixed divisor-bounded coefficient arrays;
- coefficient independence from transformed modulus `C`;
- a legal enlargement from the physical transformed subset to a dense dyadic integer modulus interval;
- only `N^{o(1)}` short/dyadic/localizer losses in the I30 central mesoscopic packet;
- fixed adversarial target `N`, with no target averaging.

That dense-modulus enlargement is essential. The lcm completion below is applied only after the Route214/G501 interface has already made the coefficient arrays independent of `C`. G578 does not complete the original sparse physical prime/semiprime family.

The positive second moment is

\[
\mathcal M(P;A)
=
\sum_{C\asymp Q_*}|W_C(A)|^2.
\]

The critical balanced target is

\[
\mathcal M(P;A)\ll P^{11/4-\delta}
\]

for some fixed `delta>0`.

---

## 3. Product grouping and exact diagonal

Group Type-II factor pairs by

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m.
\]

Since the arrays are divisor-bounded,

\[
|\gamma_n|\le\tau(n)^{O(1)}=P^{o(1)},
\]

and

\[
\sum_{n\asymp P}|\gamma_n|^2\ll P^{1+o(1)}.
\]

Opening the second moment gives

\[
\mathcal M
=
\sum_{n_1,n_2\asymp P}
\gamma_{n_1}\overline{\gamma_{n_2}}
\sum_{C\asymp Q_*\atop(C,n_1n_2)=1}
W(C;n_1,n_2)
 e_C\!\left(A(\bar n_1-\bar n_2)\right).
\]

On the exact product diagonal `n_1=n_2`, the phase is identically 1. Hence

\[
\boxed{
\mathcal M_{\rm diag}\ll Q_*P^{1+o(1)}=P^{2+o(1)}.
}
\]

If one starts one step earlier from the first modulus sum `T`, then `T^2<=Q_*\mathcal M`, so the diagonal contributes only

\[
T_{\rm diag}\ll P^{3/2+o(1)},
\]

well below the `P^{15/8}` wall.

---

## 4. Close-product component deletion

Let

\[
D=P^{3/4-\eta},
\qquad \eta>0\text{ fixed}.
\]

There are only

\[
O(PD)
\]

ordered integer pairs `n_1,n_2\asymp P` satisfying

\[
0<|n_1-n_2|\le D.
\]

The product coefficient multiplicity contributes only `P^{o(1)}`. Paying the entire dense transformed modulus interval trivially gives

\[
\mathcal M_{0<|n_1-n_2|\le D}
\ll Q_*\,P D\,P^{o(1)}.
\]

Since `Q_*=P N^{o(1)}`,

\[
\boxed{
\mathcal M_{\rm close}
\ll P^{11/4-\eta+o(1)}.
}
\]

Equivalently under the outer Cauchy square root,

\[
\boxed{
T_{\rm close}\ll P^{15/8-\eta/2+o(1)}.
}
\]

The inherited short/localizer factors are only subpower and cannot erase a fixed `P^{-eta/2}` gain.

This proof is elementary and does not use Route241/G553 or any external exponential-sum theorem.

---

## 5. Internal factor gcd boundary

Let

\[
(l,m)\asymp H.
\]

In one balanced Type-II side, writing `l=hl'`, `m=hm'` gives at most

\[
P^{1+o(1)}H^{-1}
\]

factor pairs in a dyadic `h\asymp H` block.

Hence two second-moment sides with internal gcd scales `H_1,H_2` have at most

\[
P^{2+o(1)}(H_1H_2)^{-1}
\]

factor quadruples. After paying the modulus family,

\[
\boxed{
\mathcal M(H_1,H_2)\ll P^{3+o(1)}(H_1H_2)^{-1}.
}
\]

Thus

\[
H_1H_2\ge P^{1/4+\eta}
\]

is already fixed-power small relative to `P^{11/4}`. The central residual condition

\[
H_i\le P^{1/8+o(1)}
\]

is exactly the elementary counting boundary. G578 checks this bookkeeping but does not delete the critical `1/8` face.

---

## 6. Cross-product gcd boundary

Set

\[
g=(n_1,n_2)\asymp G.
\]

Pure counting gives

\[
\#\{(n_1,n_2): (n_1,n_2)\asymp G\}
\ll P^{2+o(1)}G^{-1},
\]

hence

\[
\mathcal M_G\ll P^{3+o(1)}G^{-1}.
\]

At the central boundary `G=P^{1/6}` this becomes

\[
P^{17/6+o(1)}
=P^{11/4+1/12+o(1)}.
\]

Therefore elementary cross-gcd counting alone still misses the second-moment target by the fixed exponent

\[
\boxed{1/12}.
\]

After the provisional freeze, G578 read Route241 only as context. Route241 hostile-certifies

\[
\mathcal M_G^{off}\ll P^{3+o(1)}G^{-3/2}
\]

and hence fixed-margin large-cross-gcd deletion for `G>=P^{1/6+epsilon}`. That theorem is **not** an input to G578's close-product proof.

---

## 7. Exact lcm reciprocity

For an off-diagonal pair write

\[
g=(n_1,n_2),
\qquad n_1=ga,
\qquad n_2=gb,
\qquad(a,b)=1,
\]

and let

\[
L=[n_1,n_2]=gab.
\]

On the inverse support `(C,n_1n_2)=1`,

\[
\bar n_1-\bar n_2
\equiv(n_2-n_1)\overline{n_1n_2}
\equiv(b-a)\bar L\pmod C.
\]

Consequently

\[
e_C(A\bar n_1)\overline{e_C(A\bar n_2)}
=e_C(A(b-a)\bar L).
\]

Using

\[
\frac{\bar L}{C}+\frac{\bar C}{L}
\equiv\frac1{CL}\pmod1,
\]

one obtains the exact reciprocity identity

\[
\boxed{
 e_C(A\bar n_1)\overline{e_C(A\bar n_2)}
 =e\!\left(\frac{A(b-a)}{CL}\right)
  e_L\!\left(A(a-b)\bar C\right).
}
\]

This requires only `(C,L)=1`. It does **not** require `(A,L)=1`.

A useful exact consequence of `(a,b)=1` is

\[
\boxed{(a-b,ab)=1.}
\]

Thus the quotient-product difference introduces no extra nonprimitive gcd against `a` or `b`; all numerator nonprimitivity comes from the inherited packet numerator `A`.

---

## 8. Smooth completion and dual length

The flat reciprocity factor

\[
e\!\left(\frac{A(b-a)}{CL}\right)
\]

must remain in the modulus weight rather than be discarded.

Since `n_i\asymp P`,

\[
\frac{|b-a|}{L}\ll\frac1P.
\]

The Route214/G501 conductor ledger supplies

\[
|A|\le P^{2+o(1)}
\]

on the material range. Therefore the reciprocity factor and every fixed normalized derivative on `C\asymp Q_*=P N^{o(1)}` cost only `N^{o(1)}`.

For a smooth dyadic weight `Psi`, completion on units modulo `L` gives

\[
\sum_{(C,L)=1}\Psi(C/Q_*)e_L(B\bar C)
=\frac{Q_*}{L}
\sum_{k\in\mathbb Z}
\widehat\Psi(kQ_*/L)
S(B,k;L),
\]

up to harmless Fourier-sign convention and the smooth reciprocity factor already absorbed in `Psi`.

Hence the material dual range is

\[
\boxed{
|k|\ll (L/Q_*)N^{o(1)}=(L/P)N^{o(1)}.
}
\]

At power scale, the completion dual length is exactly the requested `L/P`. If `g\asymp G`, then `L\asymp P^2/G`, so

\[
|k|\asymp P/G
\]

up to subpower localization.

---

## 9. Primitive cross-gcd face: exact double-Kloosterman CRT coordinate

Define

\[
S(m,k;c)
=\sum_{x\bmod c}^{*}e_c(m\bar x+kx).
\]

On the compulsory primitive cross-gcd subfamily `g=1`,

\[
L=ab,
\qquad(a,b)=1.
\]

CRT gives the exact factorization

\[
\boxed{
S(A(a-b),k;ab)
=S(-A,k\bar b;a)
S(A,k\bar a;b).
}
\]

Indeed, the `a`-component of the first Kloosterman parameter is

\[
A(a-b)\bar b\equiv-A\pmod a,
\]

and the `b`-component is

\[
A(a-b)\bar a\equiv A\pmod b.
\]

The same dual frequency `k` appears in both factors, with the opposite modulus factor appearing through its inverse. Therefore the coordinate is genuinely cross-coupled:

- modulus `a` sees `\bar b`;
- modulus `b` sees `\bar a`;
- both see the same `k`.

The identity remains valid for nonunit `A`. Any later analytic Kloosterman bound must retain the corresponding numerator/frequency gcd factors.

For `g>1`, exact lcm completion remains valid with modulus `gab`, but no clean two-factor CRT decomposition is promoted unless extra pairwise coprimality involving `g` is proved.

---

## 10. Product multiplicity and cross-gcd bookkeeping

Grouping `(l,m)` by `n=lm` does not assume a unique Type-II factorization. Every representation family is absorbed into the divisor-bounded `gamma_n` coefficient.

On `g=1`, `(n_1,n_2)=1` implies that every divisor of any representation of `n_1` is coprime to every divisor of any representation of `n_2`. Thus there is no hidden cross-representation gcd loss in the CRT split.

On `g>1`, all such cross-factor gcd patterns remain inside the explicit `g` sector and the product multiplicity. G578 does not silently force pairwise coprimality among the original Vaughan factors.

The physical Möbius/kappa signs are not credited after the positive second moment has erased them. No signed cancellation is claimed in the close-product estimate or lcm completion.

---

## 11. Independent exact diagnostics

Before unblinding, G578 ran exact finite checks:

- 2,136 random inverse-difference/lcm reciprocity cases;
- 43,680 CRT double-Kloosterman factorizations, including many nonunit `A` values and `A=0`;
- finite close-pair counts against the elementary `O(PD)` bound.

All passed.

These computations are diagnostic only; the infinite claims above are proved by exact algebra and elementary counting.

---

## 12. Post-freeze comparison with G569

After the independent provisional was frozen, G578 read:

- `outputs/G569/RESULT.md`, SHA-256 `14c5077898b937a5e4cbc6d6aeae97803836c35382ff5975b5a32f8c72886ad4`;
- `outputs/G569/TRACE.md`, SHA-256 `ed66a1bd7b64f77dbc954307dc592dddb885e9c3c7b2ab3c7e59ee5463195a38`;
- Route241, Route246, and Route247 for context.

The comparison is exact on every assigned interface:

| Item | G578 independent result | G569 | Verdict |
|---|---|---|---|
| product grouping | divisor-bounded `gamma_n` | same | PASS |
| exact diagonal | `P^{2+o(1)}` | same | PASS |
| close pairs | `P^{11/4-eta+o(1)}` | same | PASS |
| first-moment gain | `P^{-eta/2}` | same implication | PASS |
| internal gcd wall | `H_1H_2=P^{1/4+o(1)}` / `1/8` per side | same | PASS |
| elementary cross-gcd at `1/6` | misses by `P^{1/12}` | same | PASS |
| lcm | `L=gab` | same | PASS |
| reciprocity | exact | same | PASS |
| dual length | `L/P` up to subpower | same | PASS |
| `(a-b,ab)` | `1` | same | PASS |
| `g=1` CRT factorization | exact double Kloosterman | same | PASS |
| nonunit `A` | gcds retained | same | PASS |
| smooth factors | retained, subpower derivatives | same | PASS |
| whole I30 | not claimed | not claimed | PASS |

No repair is required.

---

## 13. Parent-facing reusable statement

**G578 hostile-certified duplicate statement.** Assume the hostile-certified Route214/G501 off-zero balanced transformed Type-II interface with dense transformed modulus `C\asymp P N^{o(1)}`, fixed divisor-bounded Type-II arrays independent of `C`, legal smooth localizers, and fixed adversarial target. Then for every fixed `eta>0`:

1. the exact product diagonal contributes `P^{2+o(1)}`;
2. the off-diagonal sector
   \[
   0<|l_1m_1-l_2m_2|\le P^{3/4-\eta}
   \]
   contributes
   \[
   \boxed{P^{11/4-\eta+o(1)}};
   \]
3. for an off-diagonal pair with `g=(n_1,n_2)`, `n_1=ga`, `n_2=gb`, `(a,b)=1`, the phase completes exactly at modulus
   \[
   L=[n_1,n_2]=gab
   \]
   with dual length
   \[
   (L/P)N^{o(1)};
   \]
4. on `g=1`,
   \[
   \boxed{
   S(A(a-b),k;ab)
   =S(-A,k\bar b;a)S(A,k\bar a;b)
   }
   \]
   with all nonunit `A` gcds retained.

Combined with hostile-certified Route241 only at the parent-integration stage, the proposed hard central I30 theorem target may therefore be restricted to

\[
\boxed{
\begin{gathered}
l_i,m_i=P^{1/2+o(1)},\\
(l_i,m_i)\le P^{1/8+o(1)},\\
(l_1m_1,l_2m_2)\le P^{1/6+o(1)},\\
|l_1m_1-l_2m_2|>P^{3/4-\eta}.
\end{gathered}}
\]

The close-product deletion itself is independent of Route241/G553.

---

## 14. Claim classification and global status

- exact diagonal deletion: **proved_lemma**;
- close-product deletion: **proved_lemma / hostile duplicate PASS**;
- internal `1/8` gcd boundary: **proved counting calibration**;
- cross-gcd `1/6` elementary miss: **proved negative calibration**;
- lcm reciprocity: **proved algebraic identity**;
- completion dual coordinate: **proved smooth-completion reduction**;
- primitive double-Kloosterman CRT factorization: **proved algebraic identity**;
- Route241 large-cross-gcd deletion: **hostile-certified contextual input, not used in close-product proof**;
- far-product small-cross-gcd double-Kloosterman average: **open**;
- whole balanced I30: **open**;
- binary Goldbach: **OPEN**.

No Lean/lake was used. No push was performed.
