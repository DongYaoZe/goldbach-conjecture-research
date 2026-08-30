# G99 TRACE — hostile least-prime-factor audit of Route059

Date: 2026-08-29
Durable child: goldbach-g99-260829
Logical session: s_9020408cd6e6554b550cf5f4
Active run: r_1b1110f98be48e440f3766bd

Scope discipline: only outputs/G99 was written. No Lean/lake command was run. No push was performed.

## 0. Durable startup

A new Local Shell logical session was created with objective restricted to G99. Goal mode was activated with a five-step durable plan. The first plan-start attempt used unsupported status text “in_progress”; it failed without mutation. The plan was immediately restarted with server-default statuses and returned goal_mode=true.

The required binding command was run from the LWS repository:

    $env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g99-260829 --session-id s_9020408cd6e6554b550cf5f4

It returned:

    goldbach-g99-260829 session=s_9020408cd6e6554b550cf5f4

## 1. Protocol, task, routes, audits, and source read

Protocol:

- 00_RESEARCH_PROTOCOL.md
- SHA-256: 67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3

Task:

- tasks/G99.md
- SHA-256: 0298a962fc919d05eef53c0dcbd6e7b330595178a007f6863b0a2d38dbfc27ad

Mandatory routes read:

- synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md
  - SHA-256: a4373fb07f8b7b0ac1c55a90735acbff86681e69f16bdc300034b910f8831650
- synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md
  - SHA-256: 6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e
- synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md
  - SHA-256: 56c910cee7b10da3cf75c4914817d32ed3beb73878b788d5b01aa1aef37e260c
- synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md
  - SHA-256: 5b39617fd24b2791b2ba56e2fefa4a53b2496350ef11898109ad28c13dde6e4c
- synthesis/PARENT_ROUTE_056_composite_sector_excision.md
  - SHA-256: 089945dca9d09bfe2f368dc8821d43c65ec7daa27cd48259f9b969e94361f1a0
- synthesis/PARENT_ROUTE_058_low_k_BV_mirage.md
  - SHA-256: addfaf9a148cdb0a8f3ecba2938cab532a9e8371f0e2091072f211bf3f178709
- synthesis/PARENT_ROUTE_059_variable_alpha_rough_composite_reduction.md
  - SHA-256: bb1a393faf9c021abeabc1d28bfe7afd3d6d8eb20801c0880e31dc7693f10b5d

Mandatory prior child artifacts read:

- outputs/G70/RESULT.md
  - SHA-256: 234e1e945cc155db911bc8bcb52e63ee3bef1acff3310a2ef3f42df202c88918
- outputs/G70/TRACE.md
  - SHA-256: 84dd37f8862f51e107bd49fe75787b30b148635c49e8539008dd59d1c73c550a
- outputs/G74/RESULT.md
  - SHA-256: 9e45bf422209fe6ec560fd54d2eb02f73b8f64ceebc88d7212fe768986d61beb
- outputs/G74/TRACE.md
  - SHA-256: 4fa8c528eec6e95fad71a92635d9193046f88575a5d2013ecd2d497f15431aaa
- outputs/G86/RESULT.md
  - SHA-256: de0b4cc9b80453e7184b2deb191c18468ac9c4ce5bf1c3d8f42e9b22bd308568
- outputs/G86/TRACE.md
  - SHA-256: e7e03870edef78df21d86b2bf104c84d2d3a27a177f397b0d1c1de8c6c275a0f
- outputs/G89/RESULT.md
  - SHA-256: 25bb705106bcd0442ca0a86d9d3b8769cc2d52fef945d9036cca2b7f294709d0
- outputs/G89/TRACE.md
  - SHA-256: b8b49a2e0781272494d6ee4e295679c4ddb7ee23d1d12fff44d13de30b23254b
- outputs/G91/RESULT.md
  - SHA-256: 8c6458890139b63d85ee09c6c8951b86dab07452f1d16e7c2dba7faf596741fd
- outputs/G91/TRACE.md
  - SHA-256: e027feb9d56c69672a54b72035bacd3e23210a0d176a501e627b196f2554a696

Primary source read directly:

- Jing-Jing Huang and Huixi Li, On the connection between the Goldbach conjecture and the Elliott–Halberstam conjecture, arXiv:2005.03811v2.
- Cached TeX: outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex
- SHA-256: 9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f

The primary TeX lines around the squarefree replacement and S2 transformation were read directly. They state the exact low/high split, the proper-prime-power error, the change \(d\mapsto k=(N-n)/d\), the strict condition \(k<(N-n)/\alpha\), and
\[
\mu^2(N-n)\mu((N-n)/k)=\mu(N-n)\mu(k)
\]
on squarefree support.

The source later rectangularizes the \(n\)-range; G99 follows the repaired Route006 physical triangular form and does not inherit that rectangularization.

## 2. Starting formula and notation

Let
\[
m=N-n=dk.
\]
The exact physical high sum is
\[
S_2(\alpha)
=
-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk).
\tag{T2.1}
\]

On the Route059 surviving squarefree-composite sector, define canonically
\[
p=P^-(m)\le\alpha,\qquad m=pr.
\]
Then
\[
r>1,\qquad P^-(r)>p,\qquad \mu^2(r)=1.
\]

For each divisor \(u\mid r\), put \(v=r/u\). Because \(m\) is squarefree, \((u,v)=1\) and exactly one of \(d,k\) contains \(p\).

## 3. Least-prime face split

### 3.1 Face containing p in d

Take
\[
(d,k)=(pu,v).
\]
This term exists iff
\[
pu>\alpha.
\]
Its coefficient is
\[
-\mu(pu)\log(pu)=\mu(u)\log(pu).
\tag{T3.1}
\]

### 3.2 Face containing p in k

Take
\[
(d,k)=(u,pv).
\]
This term exists iff
\[
u>\alpha.
\]
Its coefficient is
\[
-\mu(u)\log u.
\tag{T3.2}
\]

Both terms have the same total \(m=puv\), hence the same \(\Lambda(N-puv)\), the same \(\mu^2(puv)\), and the same endpoint \(puv<N\).

Adding them yields
\[
\mu(u)\left(
{\bf 1}_{pu>\alpha}\log(pu)
-
{\bf 1}_{u>\alpha}\log u
\right).
\tag{T3.3}
\]

This gives the piecewise coefficient
\[
B_p(u)=
\begin{cases}
0,&u\le\alpha/p,\\
\log(pu),&\alpha/p<u\le\alpha,\\
\log p,&u>\alpha.
\end{cases}
\tag{T3.4}
\]

This retains the strict endpoint. In particular, \(u=\alpha\) is low on Face B and remains in the transition line, while \(pu>\alpha\).

## 4. Exact global physical target

Define
\[
F_N(p,u,v)
=
{\bf 1}_{puv<N}
{\bf 1}_{P^-(uv)>p}
\mu^2(puv)\Lambda(N-puv).
\]
Then the selected physical high sum is
\[
\mathcal H_{\rm lpf}
=
\sum_{p\le\alpha}
\sum_{uv>1}
\mu(u)B_p(u)F_N(p,u,v),
\tag{T4.1}
\]
where \(p\) is prime.

It splits into exactly two sums:
\[
\mathcal H_{\rm bulk}
=
\sum_{p\le\alpha}\log p
\sum_{u>\alpha}\sum_v
\mu(u)F_N(p,u,v),
\tag{T4.2}
\]
and
\[
\mathcal H_{\rm tr}
=
\sum_{p\le\alpha}
\sum_{\alpha/p<u\le\alpha}\sum_v
\mu(u)\log(pu)F_N(p,u,v).
\tag{T4.3}
\]

The important exact gain is that the bulk no longer carries \(\log u\).

## 5. Reciprocal-face audit

The reciprocal of \((pu,v)\) is \((v,pu)\). It is legal iff
\[
pu>\alpha,\qquad v>\alpha.
\]
The pair coefficient is
\[
\mu(u)\log(pu)-\mu(v)\log v.
\tag{T5.1}
\]

Because \(\mu(v)=\mu(r)\mu(u)\), this is
\[
\mu(u)\log(pu/v)\quad\text{if }\mu(r)=+1,
\]
and
\[
\mu(u)\log(pr)\quad\text{if }\mu(r)=-1.
\]
Thus one reciprocal pair alone has the same odd/even parity split as G70/G74.

The reciprocal of \((u,pv)\) is \((pv,u)\). If \(u,v>\alpha\), all four divisors
\[
u,\ pu,\ v,\ pv
\]
are high. The four-face coefficient is
\[
(\mu(u)+\mu(v))\log p
=
\mu(u)(1+\mu(r))\log p.
\tag{T5.2}
\]

Therefore:

- if \(\Omega(r)\) is odd, the fully mutual four-face cancels exactly;
- if \(\Omega(r)\) is even, only \(\pm2\log p\) remains;
- if one of \(u,v\) is at most \(\alpha\), the reciprocal four-face is incomplete and cannot be claimed.

The face pairing crosses original complementary moduli \(v,pv,u,pu\). Blockwise absolute values before pairing are invalid.

## 6. Squarefree expansion

For fixed \(p,u\), the relevant inner sum is
\[
\sum_{v,\ P^-(v)>p}\mu^2(puv)\Lambda(N-puv).
\]
Expand
\[
\mu^2(puv)=\sum_{t^2\mid puv}\mu(t).
\]

Because the least-prime condition forces \(p\nmid uv\), any contributing \(t\) is coprime to \(p\). Since \(\mu(u)\ne0\), \(u\) is squarefree. Write uniquely
\[
t=gc,\qquad g=(t,u),\qquad g\mid u,\qquad(c,pu)=1.
\]
Then
\[
t^2\mid puv
\iff
v=gc^2\ell.
\tag{T6.1}
\]

The exact progression becomes
\[
n=N-pugc^2\ell,
\]
with modulus
\[
q=pugc^2=[pu,t^2].
\tag{T6.2}
\]

The roughness selector must remain on \(c,\ell\); dropping it would no longer be the canonical least-prime partition. On \((q,N)>1\), only the standard nonprimitive prime-power sector may contribute and must be separated.

Hostile consequence: even if the original complementary modulus looked like \(v\) or \(pv\), after the squarefree expansion and the canonical \(p\)-restriction the actual prime-progression modulus is (T6.2). The factor \(p\) cannot be omitted.

## 7. Modulus geometry

On the transition strip,
\[
p\le\alpha,\qquad u\le\alpha.
\]
After the Route011-style polylogarithmic \(g,c\) truncation,
\[
q\le\alpha^2(\log N)^{O(1)}.
\]
For \(\eta=1/100\), this is well within classical BV.

This is only a geometry certification, not a complete estimate. A proof must still supply:

- tails in \(g,c\);
- grouping multiplicities;
- the least-prime roughness weights;
- AP main-term collapse;
- nonprimitive terms;
- exact endpoint handling.

On the bulk \(u>\alpha\), the short \(p\) does not control \(q\); \(u\) may be long. This recovers the Route058 obstruction in exact least-prime coordinates.

## 8. Kloosterman-modulus qualification

The exact prime progression modulus is \(q=pugc^2\). There is no unique smaller “Kloosterman modulus” without specifying a dispersion/Poisson/Kuznetsov transform.

In a two-modulus second moment the congruences naturally combine modulo
\[
\operatorname{lcm}(q_1,q_2),
\]
after which gcd extraction may create reduced moduli. Any claim that the oscillatory modulus is simply \(p\), simply \(u\), or \(ugc^2\) with \(p\) removed needs an additional proved transform. G99 does not invent one.

## 9. Minimal survivors

After exact cancellations:

1. Transition strip \(\alpha/p<u\le\alpha\): coefficient \(\log(pu)\), BV-compatible modulus geometry.
2. Mutual-high bulk \(u,v>\alpha\): only even \(\Omega(r)\) survives, with coefficient \(\log p\).
3. Low-complement boundary \(u>\alpha,\ v\le\alpha\): no full reciprocal face; coefficient \(\log p\), but modulus still contains long \(u\).

The region with both \(u,v\le\alpha\) has
\[
m=puv\le\alpha^3=N^{3\eta}.
\]
For \(\eta=1/100\), its absolute cardinality/weight is power-negligible on the \(N/\log^A N\) scales, although G99 does not use this to claim the whole transition estimate.

## 10. Tautology check

Since \(r>1\),
\[
\sum_{u\mid r}\mu(u)=0.
\]
Using this identity in the high coefficient gives
\[
H_\alpha(pr)
=
-\log p\sum_{u\mid r,\ u\le\alpha/p}\mu(u)
+
\sum_{u\mid r,\ \alpha/p<u\le\alpha}\mu(u)\log u.
\tag{T10.1}
\]

A direct calculation of the low coefficient gives the negative of (T10.1). Therefore
\[
H_\alpha(pr)=-W_{\rm low,\alpha}(pr).
\]

This was used only as a hostile circularity check. It was not used to derive the least-prime face formula. Any analytic proof that evaluates the complete high target by this step has merely returned to Route059's forbidden low-divisor tautology.

## 11. Centering discipline

G70/G74/G91 show that physical factor sectors do not inherit pointwise centered means. Therefore the legal parent workflow is:

1. retain/evaluate the original whole Route006 mean;
2. perform least-prime and reciprocal pairing only in the physical sum;
3. estimate the resulting physical bulk/boundary;
4. never define a least-prime-restricted mean and assume the old Huang–Li cancellation.

This is reflected explicitly in RESULT.md.

## 12. Finite diagnostics

A first Python diagnostic imported SymPy and failed with ModuleNotFoundError. It changed no project file.

A dependency-free replacement implemented factoring, Möbius, divisors, squarefree support, and von Mangoldt directly. It checked:

- direct \(H_\alpha(m)\) versus (T3.3) for 11,438 squarefree-composite/cutoff pairs;
- direct \(H_\alpha(m)\) versus the bulk-plus-transition formula;
- squarefree expansion (T6.1) and modulus \(pugc^2\) in four independent finite cases.

Output:

    {'coefficient_cases': 11438, 'squarefree_expansion_cases': 4, 'status': 'all assertions passed'}

The finite checks diagnose implementation only; the identities are proved algebraically above.

## 13. Hostile classification

- Exact least-prime split: proved.
- Strict moving endpoint: retained.
- Bulk derivative \(\log u\): cancels to \(\log p\).
- Transition window: exactly \(\alpha/p<u\le\alpha\).
- Reciprocal fully mutual odd-\(\Omega(r)\) sector: cancels.
- Even-\(\Omega(r)\) mutual sector: survives with \(\log p\).
- Low-complement boundary: survives with \(\log p\).
- Actual AP modulus: \(pugc^2\).
- Short \(p\) on coefficient and modulus sides: yes, but coupled.
- Small \(p\) alone implies BV: false.
- Transition geometry is BV-sized for \(\eta=1/100\): yes after standard polylog truncation.
- Complete transition estimate: not proved.
- Transform-independent smaller Kloosterman modulus: not established.
- Full divisor completion gives new information: false; it gives \(-W_{\rm low}\).
- Parent-ready short-factor analytic target: obtained.
- Analytic closure of hard bulk/boundary: open.
- Goldbach conjecture: open.

## 14. Final validation and completion

The first formatting validation found intentional Markdown line-break spaces on header lines. They were removed, changing the RESULT hash; no mathematical content changed.

Final independent validation found exactly two G99 files, valid UTF-8, no NUL bytes, no trailing whitespace, and balanced display-math delimiters. Secret scan returned no findings. Scoped git status showed only the new outputs/G99 directory; git diff --check returned no error.

Final RESULT.md SHA-256:

d3ce7bc5c90b871090406c3f2c666be08b9a4c0234306924bd32c526f29a5eaa

Completion reference:

sha256:d3ce7bc5c90b871090406c3f2c666be08b9a4c0234306924bd32c526f29a5eaa

LWS child-complete returned:

- durable_task_status: completed
- generation: 1
- protocol_revision: 4
- legacy_task_state: COMPLETED

No Lean/lake command was run. No push was performed.