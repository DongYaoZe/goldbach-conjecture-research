# G682 TRACE — strict-blind replay of exact U1 affine arithmetic centering

Date: 2026-08-31  
Durable child: `goldbach-g682-260831`  
Logical session: `s_98844300d09346936d3704d8`

Scope: only `outputs/G682` was written. No Lean/lake. No push.

## T00 — protocol and blindness chronology

Task: strict-blind duplicate of the exact U1 affine singular-series arithmetic-centering formula.

Forbidden before provisional: `outputs/G674`, Route336, Route341, and derivatives. This fence was respected. The blind provisional was frozen read-only before any comparison source was opened.

Blind inputs read before freeze:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G682.md`;
- Route316 and Route335;
- exact pre-Route316 U1 equality sources Routes253/262/276/291/293;
- hostile/strict-blind evidence G562, G575, G628, G646, G652, G653.

Blind provisional:

- `outputs/G682/PROVISIONAL.md`;
- SHA-256 `9c7ef8422373b80dbc72a06aa937c2a4ea1f474a151502bb14ea2fe503d5ef18`;
- frozen before comparison;
- hash rechecked after comparison and unchanged.

Only after that freeze were `outputs/G674/RESULT.md`, Route336 and Route341 opened.

## T01 — provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
f9744e5120cf789b712983e099bbe52331350768b88a0919be8eb78bcb677e08  tasks/G682.md
fc0a299bf9b65fe507226d72f6446e5e131c2f8ed27d7bd5a531ef3db5cbbbcc  Route316
23fbb678664406a11e56480769496c16910031e36268b59924e23c53cff0ae25  Route335
43be62e1af798930a3ab19378b0a35e15b107200dd4c4afe74285ea9fc4345a4  Route293
9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43  G575 RESULT
ce135378d3e58026e3fbc154896fce87ae906166b6c1cf237b00bfdfb19b2773  G628 RESULT
993a90f3961877ec06df354cf6101cd951ffa5d8e6d4b3d13cff2f48ce1ecfc0  G646 RESULT
776d1e4c02ede99f79e2fcffb53b92d73ab23f634bbdab6cc15b01349a455d11  G652 RESULT
3b1134d1f9d85ee5ebf79254de3898cae2be3683d3ad5fd14b6b07435db8b71b  G653 RESULT
7fdffcf545444de2b2aa31e52cf7c79c10e3550d294dcd2ee216926caaeecdcd  G674 RESULT  [post-freeze comparison]
d8104958ade99aa298461339ac605a4a189c7f45c3fb270459bafd650ea9262b  Route336   [post-freeze comparison]
c5fb8a4fc1697f41b7e54d0473bb0163feda3cfa4ce90cb4a2d58aad3364da7d  Route341   [post-freeze comparison]
```

No external theorem is used positively in G682's new derivation. The central claims are exact algebra plus a standard elementary divisor bound in the truncation lemma.

## T02 — exact physical nonzero-k packet

On the hostile-certified strict U1 equality cell,

\[
Q_0=N^{1/2},\qquad
P=N^\beta,\qquad
H=N^{\beta-1/2},
\]

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\qquad \frac9{16}<\beta<\frac7{12}.
\]

The prime-residual support is

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime}.
\]

The exact nonprincipal character coefficient from G575 is

\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\tag{T02.1}
\]

where `w_n` is a single joint coefficient containing all inherited smooth, one-count, numerator-gcd/condition, target and reciprocity couplings. No factorization is assumed.

For one energy pair define

\[
\boxed{
\Omega_{12;n}
:=a_n(h_1,r_1,p_1)
\overline{a_n(h_2,r_2,p_2)}.
}
\tag{T02.2}
\]

Thus

\[
\Omega_{12;n}
=c_{h_1}\overline{c_{h_2}}
\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)
\overline{w_n(h_2,r_2,p_2)}.
\tag{T02.3}
\]

On prime residuals `mu(r_i)=-1`, hence the pair product is `+1`. It is already spent and is not reused. Any normalized prime-modulus root-number/Gauss phase in the literal nonprincipal second moment cancels only via its exact conjugate pairing; it supplies no second sign and is not discarded before that identity.

The hostile-safe character identity is

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{1,2}\Omega_{12;n}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\pmod n}
-\frac1{n-1}
\right).
\tag{T02.4}
\]

On the live nonzero-shift packet,

\[
h_1r_2p_2-h_2r_1p_1=kn,
\qquad k\ne0,\quad |k|=O(1).
\tag{T02.5}
\]

After exact gcd descent write

\[
e=(h_1,h_2),\qquad h_i=e a_i,
\qquad (a_1,a_2)=1,
\qquad c=k/e,
\]

and freeze the residual/material data:

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn.
\tag{T02.6}
\]

Then

\[
\boxed{
Ap_1-Bp_2=C,
\qquad(A,B)=1,
\qquad(AB,C)=1,
\qquad2\mid ABC.
}
\tag{T02.7}
\]

This is the exact affine E2 cell audited below.

## T03 — local root law and full singular series

Choose one integral solution and parameterize

\[
p_1=u_0+Bt,
\qquad p_2=v_0+At.
\]

For prime `ell`, the forbidden residue count is

\[
\nu(\ell)
=\#\{t\bmod\ell:\ell\mid p_1(t)p_2(t)\}
=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}
\tag{T03.1}
\]

Hence the exact local factor is

\[
\sigma_\ell(A,B,C)
:=\frac{1-\nu(\ell)/\ell}{(1-1/\ell)^2}
=
\begin{cases}
\ell/(\ell-1),&\ell\mid ABC,\\
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC.
\end{cases}
\tag{T03.2}
\]

and the unconditioned product is

\[
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\tag{T03.3}
\]

Route316/G653 gives the uniform coefficient-blind gap `S>33/32`. G682 does not convert that pointwise positivity into a signed physical lower bound.

## T04 — conditioned local-prime set

Let `mathcal E_omega` be the finite set of odd primes whose local condition has already been incorporated elsewhere in the exact physical normalization of cell `omega`. Put

\[
P_{\mathcal E}:=\prod_{\ell\in\mathcal E_\omega}\ell.
\]

The character modulus `n` is the canonical conditioned prime under the maintained G575 uniform `n`-unit projector, so the canonical G682 ledger takes

\[
\boxed{n\in\mathcal E_\omega.}
\tag{T04.1}
\]

Any other odd prime already explicitly charged by a cell projector enters the same set.

Three guardrails:

1. parity `2` remains outside `mathcal E` in the Route316 flat-principal normalization;
2. a residual slope prime `r_i` is not removed merely because `r_i` itself is an outer prime variable — its slope-local effect on the giant-prime forms is distinct unless explicitly preconditioned;
3. the exceptional target-forced `n|N` layer remains separately sparse and is not folded into this generic ledger.

Define

\[
\boxed{
\mathfrak S_{\mathcal E}(A,B,C)
:=\prod_{\ell\notin\mathcal E_\omega}
\sigma_\ell(A,B,C).
}
\tag{T04.2}
\]

The same conditioned set must be used in the matching uniform/archimedean model `V_{E,omega}`. A local factor cannot be removed from `S_E` while its inverse density remains hidden in `V_E`.

## T05 — exact no-double-counting divisor/Ramanujan ledger

Let

\[
m:=\operatorname{rad}(|AB|),
\qquad
m_{\mathcal E}:=
\prod_{\substack{\ell\mid m\\\ell\notin\mathcal E_\omega}}\ell.
\tag{T05.1}
\]

For `ell\nmid AB`,

\[
\sigma_\ell
=1+\frac{c_\ell(C)}{(\ell-1)^2},
\]

and for `ell|AB`, `sigma_ell=ell/(ell-1)`. Therefore

\[
\boxed{
\mathfrak S_{\mathcal E}(A,B,C)
=
\frac{m_{\mathcal E}}{\phi(m_{\mathcal E})}
\sum_{\substack{d\ge1\\(d,mP_{\mathcal E})=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{T05.2}
\]

Because `m_E` is squarefree,

\[
\frac{m_{\mathcal E}}{\phi(m_{\mathcal E})}
=
\sum_{s\mid m_{\mathcal E}}
\frac{\mu^2(s)}{\phi(s)},
\]

so

\[
\boxed{
\mathfrak S_{\mathcal E}(A,B,C)
=
\sum_{s\mid m_{\mathcal E}}
\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,mP_{\mathcal E})=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{T05.3}
\]

The coordinates are disjoint:

- `s` uses only unconditioned slope primes;
- `d` uses no slope prime at all and no conditioned prime;
- `mathcal E` is absent from both.

Thus no prime can be counted in two local channels.

The unique

\[
(s,d)=(1,1)
\]

term is exactly the flat uniform principal mode `1`. Therefore

\[
\boxed{
\mathfrak S_{\mathcal E}-1
=
\sum_{\substack{s\mid m_{\mathcal E},\ d\ge1\\(d,mP_{\mathcal E})=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)\mu^2(d)c_d(C)}
{\phi(s)\phi(d)^2}.
}
\tag{T05.4}
\]

Finite diagnostic checks over four examples verified exact agreement between finite conditioned Euler products and the finite version of (T05.2). No infinite claim rests on those finite checks.

## T06 — exact arithmetic-centering identity

Let `omega` index legal physical nonzero-k cells. Let

- `I_omega` be the exact weighted two-giant-prime incidence;
- `V_{E,omega}` be the matching flat uniform/principal model with the **same** conditioned set `E`;
- `W_omega` denote the exact signed/complex pair coefficient (T02.2), with all nonfactorable smooth/one-count/gcd/phase dependence retained.

If `W` does not tensor from the archimedean volume, interpret `W V_E` below as one joint signed weighted volume. No artificial tensorization or Cauchy is introduced.

For each cell, add and subtract the arithmetic main:

\[
I_\omega-V_{E,\omega}
=
(\mathfrak S_{E,\omega}-1)V_{E,\omega}
+
(I_\omega-\mathfrak S_{E,\omega}V_{E,\omega}).
\tag{T06.1}
\]

After multiplying by the exact physical coefficient and summing,

\[
\boxed{
\sum_\omega W_\omega(I_\omega-V_{E,\omega})
=
\mathcal M_{\rm arith}^{E}
+
\mathcal R_{\rm SS}^{E},
}
\tag{T06.2}
\]

where

\[
\boxed{
\mathcal M_{\rm arith}^{E}
:=
\sum_\omega W_\omega
(\mathfrak S_{E,\omega}-1)V_{E,\omega},
}
\tag{T06.3}
\]

and

\[
\boxed{
\mathcal R_{\rm SS}^{E}
:=
\sum_\omega W_\omega
(I_\omega-\mathfrak S_{E,\omega}V_{E,\omega}).
}
\tag{T06.4}
\]

This is an **exact algebraic identity**, not an assumed prime-pair asymptotic.

Using (T05.4), the arithmetic main is explicitly

\[
\boxed{
\mathcal M_{\rm arith}^{E}
=
\sum_\omega W_\omega V_{E,\omega}
\sum_{\substack{s\mid m_{E,\omega},\ d\ge1\\(d,m_\omega P_{E,\omega})=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)\mu^2(d)c_d(C_\omega)}
{\phi(s)\phi(d)^2}.
}
\tag{T06.5}
\]

This is the requested exact signed arithmetic principal term after uniform principal centering.

Nothing in T06 proves that `M_arith^E` is small.

## T07 — independent Ramanujan-coordinate truncation refinement

The blind derivation produced a truncation different from G674's all-prime Euler truncation.

Because the canonical conditioned set contains the large character prime `n`, every allowed `d` in T05 is coprime to `n`. Since

\[
C=cn,\qquad c=k/e=O(1),
\]

we have exactly

\[
\boxed{c_d(C)=c_d(c)}
\tag{T07.1}
\]

for every allowed `d`.

Define

\[
\mathfrak S_{\mathcal E}^{(\le D)}
:=
\frac{m_{\mathcal E}}{\phi(m_{\mathcal E})}
\sum_{\substack{d\le D\\(d,mP_{\mathcal E})=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
\tag{T07.2}
\]

For squarefree d put

\[
g=(d,\operatorname{rad}(c)),\qquad d=gv,\qquad(v,c)=1.
\]

Then

\[
|c_d(c)|=\phi(g),
\qquad
\phi(d)=\phi(g)\phi(v),
\]

so

\[
\frac{\mu^2(d)|c_d(c)|}{\phi(d)^2}
=
\frac{1}{\phi(g)\phi(v)^2}.
\tag{T07.3}
\]

For squarefree v,

\[
\frac v{\phi(v)}\le2^{\omega(v)}=\tau(v).
\]

Using the elementary divisor bound `tau(v)\ll_\varepsilon v^\varepsilon`,

\[
\sum_{v>Y}\frac{\mu^2(v)}{\phi(v)^2}
\ll_\varepsilon Y^{-1+\varepsilon}.
\tag{T07.4}
\]

Since c is bounded, only `O_k(1)` values of g occur. Hence

\[
\boxed{
\sum_{\substack{d>D\\(d,mP_{\mathcal E})=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}
\ll_{\varepsilon,k}D^{-1+\varepsilon}.
}
\tag{T07.5}
\]

Therefore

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
\tag{T07.6}
\]

At packet level,

\[
\boxed{
|\mathcal M_{\rm arith}^{E}-
\mathcal M_{\rm arith}^{E,(\le D)}|
\ll_{\varepsilon,k}
D^{-1+\varepsilon}
\sum_\omega
|W_\omega|V_{E,\omega}
\frac{m_{E,\omega}}{\phi(m_{E,\omega})}.
}
\tag{T07.7}
\]

Choosing `D=(log N)^B` gives fixed-log accuracy in the Ramanujan coordinate, modulo the displayed absolute physical mass. No claim is made that that absolute mass itself already meets the U1 target.

### Why this differs from G674's Euler truncation

G674 truncates **all local Euler primes** at `ell<=z`; exceptional slope primes `ell|AB` above z then create the term `log N/(z log z)`. G682 instead keeps the complete slope-divisor factor

\[
\frac{m_E}{\phi(m_E)}
\]

exact and truncates only the disjoint Ramanujan coordinate d. Once n is conditioned and c is bounded, the d-tail is `D^{-1+eps}`. This is complementary, not contradictory.

It also avoids suggesting one gigantic primorial physical modulus: the slope coordinate remains an exact analytic divisor factor and the d-coordinate is only an arithmetic expansion.

## T08 — post-freeze comparison with G674 / Route336

After the provisional hash was fixed, comparison found exact agreement on the central Stage-A formulas:

- same physical pair coefficient chronology;
- same finite odd conditioned set E;
- same conditioned product `S_E`;
- same divisor/Ramanujan formula;
- same unique `(s,d)=(1,1)` uniform mode;
- same exact decomposition
  `sum W(I-V_E)=sum W(S_E-1)V_E + sum W(I-S_E V_E)`;
- same requirement that the arithmetic main be restored or canceled rather than declared small;
- same separation from the `k=0` diagonal/proportional compensator.

Thus G682 is an independent strict-blind replay **PASS** for Route336's core candidate.

### Ordered Euler ladder

G674 also records the exact telescoping ledger. Independently, for any ordering `ell_1,ell_2,...` of unconditioned primes, set

\[
S_0=1,\qquad S_j=\prod_{i\le j}\sigma_{\ell_i}.
\]

Then finitely

\[
S_J-1
=\sum_{j\le J}S_{j-1}(\sigma_{\ell_j}-1),
\]

and absolute convergence yields

\[
\boxed{
\mathfrak S_E-1
=\sum_{j\ge1}S_{j-1}(\sigma_{\ell_j}-1).
}
\tag{T08.1}
\]

This is another exact no-double-counting representation. It must be used **instead of**, not added to, T05.4. The naive `sum (sigma_l-1)` is not exact because it misses cross-products.

## T09 — relation to Route335 and sign chronology

Route335 proves the nonprincipal root-number sum reassembles exactly to the centered reciprocal kernel and gives no algebraic signed-linear gain (`sigma=0`). Literal-diagonal subtraction is exact but cannot be regularized positively for free when nonliteral faces exist.

For the G682 nonzero-k arithmetic main this has two consequences:

1. no root-number sign is available to erase T06.3 after it has been converted into a positive norm;
2. the `k=0` geometric/literal-diagonal compensation is disjoint from T06.3 and cannot be reused as arithmetic centering for `k!=0`.

No opposite retained physical component canceling `M_arith^E` was found in the compared maintained frontier.

## T10 — what is proved and what remains open

### Exact/proved

1. strict blind provisional chronology;
2. physical coefficient retention through the character incidence;
3. conditioned local-prime normalization;
4. exact conditioned Euler/divisor/Ramanujan ledger T05;
5. exact arithmetic-main + singular-series-centered decomposition T06;
6. Ramanujan-only truncation T07;
7. ordered Euler telescoping T08;
8. no-double-counting rules.

### Inherited/literature-project baseline

The hostile-certified prime-residual nonzero-shift support remains at raw scale

\[
Q_0P L^{-4}(\log\log N)^{O(1)}
\]

before any genuinely new covariance saving. G682 does not improve this analytic remainder bound.

### Open

\[
\boxed{
|\mathcal M_{\rm arith}^{E}|
\ll Q_0P L^{-4-\delta}
}
\]

for any fixed `delta>0` is not proved.

Likewise

\[
\boxed{
|\mathcal R_{\rm SS}^{E}|
\ll Q_0P L^{-4-\delta}
}
\]

remains the Stage-B theorem target.

The exact decomposition makes these two obligations explicit; it does not solve either.

## T11 — parent-safe verdict

**BLIND DUPLICATE PASS + RAMANUJAN-TRUNCATION REFINEMENT.**

Route336's Stage-A arithmetic-centering candidate survives an independent strict-blind replay. G682 additionally shows that after canonically conditioning away the character modulus `n`, one may keep the complete slope-divisor factor exact and truncate only the Ramanujan coordinate with `D^{-1+eps}` tail. This is a cleaner analytic implementation than a full Euler-prime cutoff when the purpose is only to approximate the arithmetic main.

No U1 component is deleted. Goldbach remains OPEN.

## T12 — freeze and durable completion

Blind provisional remained frozen and unchanged through comparison:

`PROVISIONAL.md` SHA-256  
`9c7ef8422373b80dbc72a06aa937c2a4ea1f474a151502bb14ea2fe503d5ef18`.

Final `RESULT.md` was frozen read-only after integrity/scope/secret checks.

Final RESULT SHA-256:

`7fcbe98a878b6b911bedbe4c977eed0cf496505e1599c5c94229452b6d5aa158`.

`RESULT.sha256` stores the same digest and the frozen file was rehashed unchanged.

LWS durable completion succeeded for `goldbach-g682-260831` with completion reference

`sha256:7fcbe98a878b6b911bedbe4c977eed0cf496505e1599c5c94229452b6d5aa158`.

Reported durable state: `completed`; legacy state: `COMPLETED`.
