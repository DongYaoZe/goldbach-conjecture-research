# G669 TRACE — blind hostile duplicate of G661 short-v finite exceptional-main rule

## Task / protocol

- Task: `tasks/G669.md`, SHA-256 `e6707fb6ffa4cff1321f61792bb17f39a9746a936d6fd10605bdd1be56db308d`.
- Common protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Durable child: `goldbach-g669-260831`.
- Logical session: `s_447f8aeee989ca62d783b3c9`.
- Fixed adversarial even `N` throughout; no target averaging used.
- No Lean/lake; no push.
- Child write scope: `outputs/G669` only.

## Blind phase

The task imposed STRICT BLIND before provisional: do not read `outputs/G661`, Route322, Route328, or derivatives. I obeyed this. Before the provisional freeze I read only the task/protocol and these permitted starting routes:

1. Route261 — `PARENT_ROUTE_261_hostile_certified_H4_all_tau_primitive_collapse_and_recentering.md`, SHA-256 `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`.
2. Route279 — `PARENT_ROUTE_279_hostile_certified_repaired_H4_exceptional_double_pole.md`, SHA-256 `6f1a88dfaf51df7e77e266726d46306a42236dd3f77ba430709cf36a7e1277dc`.
3. Route288 — `PARENT_ROUTE_288_hostile_certified_H4_full_coherent_outer_E_over_L_pole.md`, SHA-256 `cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89`.
4. Route303 — `PARENT_ROUTE_303_hostile_certified_H4_bare_third_direction_no_cancellation.md`, SHA-256 `10796c83044e52dfa91f70e966692242e80f1bd3a3306e3f4c3c44257bed0ec5`.

### Blind derivation

Inherited structure:

- coherent exceptional branch `r_g in {1,2}`;
- squarefree target-sharing split `u=hv`, `h|rad(C)`, `(v,C)=1`;
- moving bare arithmetic coefficient `A_{h,tau} mu(v) chi(v)`;
- global unlocalized bare `v` direction `E(s)/L(s,chi)` with `E(beta0) != 0` on nonempty coherent support;
- physical term still carries `(M,g)=1`, compact factor/ratio localizers, endpoints, material-`tau` integration, and earlier exceptional factors;
- Route303 explicitly warns that `v~V` may have `V=O(1)`.

Fix all physical data except `v` and pull back the literal compact `u` localizer through `u=hv`. Let `S_{h,tau,N}` be the resulting exact finite set of target-coprime `v` surviving all physical selectors. Then the proposed third transform is a finite Dirichlet polynomial

\[
D^{sh}_{h,\tau,N}(s)=A_{h,\tau}
\sum_{v\in S_{h,\tau,N}}
\mu(v)\chi(v)\Omega^{phys}_{h,\tau,N}(v)v^{-s}.
\]

Because the set is finite, the function is entire. Therefore a finite/singleton short packet cannot possess the global `1/L` pole at `beta0`. The global pole can arise only after an infinite/global recombination of scales (or another proved meromorphic completion), not by copying the completed `E/L` anatomy into one finite physical block.

The exact short exceptional object must therefore remain a literal finite signed physical sum, with all signs, masks, endpoints, localizers, and any earlier exceptional kernel retained. No positive norm was inserted.

### Provisional freeze

Before reading any comparison material, wrote and froze:

- `outputs/G669/PROVISIONAL.md`
- SHA-256 `35b0867b43d410a3422a992e844041399d07e418c11fac4d17273d968ea15077`
- `outputs/G669/PROVISIONAL.sha256`
- `PROVISIONAL.md` marked read-only.

The provisional remains unchanged after comparison.

## Comparison phase after freeze

Only after the freeze, read:

- `outputs/G661/RESULT.md`, SHA-256 `f82c49e3fe55e15ce3ab6bb332e4997102592e65e63a5f470787ba448822e216`.
- Route322 candidate, SHA-256 `09d23e6ac82d7099cb6342d481832c9b45e4b7b15bea4c7483876e3471da6ff7`.
- Route328 maintained frontier, SHA-256 `5391dbd1cf5bf5180c34b6327fa654642dfe9c2f4aa3a0c1693f870630d14bd4`.

### Agreement

The blind provisional independently recovered the central G661/Route322 rule:

\[
\boxed{\text{short physical }v\text{ packet = finite entire transform; no fictitious third pole.}}
\]

It also independently reached the correct theorem-interface rule: retain the finite signed exceptional main on short `V`; only a future source-legal long-`V` theorem may justify a third exceptional residue.

### Comparison details added / rechecked

G661 supplies a more explicit coordinate. For squarefree `u=hv` with `(v,C)=1`,

\[
g_h=(Bhv,C)=(Bh,C),\quad a_h=Bh/g_h,\quad c_h=C/g_h,
\]
so `a=a_h v`, `c=c_h`. On coherent support `r_h=q0/(q0,c_h) in {1,2}` and

\[
\kappa(a_hv,c_h;q_0)=\sigma(r_h)\chi(-a_h)\chi(v),
\quad \sigma(1)=1,\ \sigma(2)=-1.
\]

Together with `mu(u)=mu(h)mu(v)` this reproduces the moving `mu(v)chi(v)` factor without losing the physical sign.

If the preceding projector exceptional crossing is independently source-legal, G661 writes

\[
\rho_{proj}(\tau)=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}
\]

and the fixed coefficient

\[
A_{h,\tau}
=\frac{q_0}{\phi(q_0)}\rho_{proj}(\tau)
\sigma(r_h)\mu(h)\mu(g_h)g_h^{-i\tau}\chi(-a_h).
\]

The exact first-stage short exceptional functional is then the finite `v` sum with the long-`n` same-character coefficient left literal:

\[
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,sh}
={}&\int_{\mathbb R}\sum_{h\in\mathcal H_{coh}}A_{h,\tau}
\sum_{v\in\mathcal V^{sh}_{h,\lambda}}\mu(v)\chi(v)\\
&\times\sum_n\mu(n)\chi(n)
1_{(c_h-a_hvn,g_h)=1}
(c_h-a_hvn)^{\beta_0-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,n;g_h)\,\frac{d\tau}{2\pi}.
\end{aligned}
\]

If a future source-legal theorem also extracts the long-`n` exceptional pole with all mask-descendant characters retained, the short object remains

\[
\mathfrak S^{(2)}_{\lambda,sh}
=\int\sum_h B_{h,\tau}
\sum_{v\in\mathcal V^{sh}_{h,\lambda}}
\mu(v)\chi(v)\mathcal J^{mask}_{h,\lambda,\tau}(v;C)\,\frac{d\tau}{2\pi},
\]

again a finite `v` sum, not a third continuous residue.

### Singleton check

`v=1` is not structurally excluded by `(v,C)=1` or squarefree support; if the physical localizer admits the corresponding `u=h` state, its bare moving coefficient is

\[
\mu(1)\chi(1)=1.
\]

Thus there is no universal short-packet cancellation theorem based only on the visible `mu(v)chi(v)` sign.

### Deterministic state count

If `u~X` and a short cutoff `v<=V_*` is imposed, then for each `v` the target-sharing state `h` is a divisor of `rad(C)` in a prescribed interval. Hence

\[
\#\{(h,v):u=hv\asymp X,\ v\le V_*\}
\ll V_*\tau(\operatorname{rad}C).
\]

This does not imply arbitrary-log H4 deletion, because no certified uniform per-state envelope supplies the necessary saving.

### Finite-Euler check and wording correction

The physical short support is an interval/cell with `v`-dependent slope `a_hv`, endpoint, gcd mask, and factor/ratio weights; it is not multiplicatively closed. Therefore truncating the global Euler product does not give a coefficientwise finite-Euler cancellation identity.

The frozen provisional contains a broad sentence saying a “finite Euler product” is holomorphic. That wording is too broad if one includes **inverse** Euler factors: a finite reciprocal factor can have poles elsewhere in the complex plane. The relevant statement here is narrower and correct:

- the physical short transform itself is a **finite Dirichlet polynomial**, hence entire;
- the target finite factor `\prod_{p|C}(1-chi(p)p^{-s})^{-1}` is regular and nonzero at the real `beta0>0` on the inherited support, so it does not create/cancel the exceptional `1/L` pole there.

This correction is made in final `RESULT.md`; the read-only provisional is not altered.

### Recombination check

Route303 already certifies the most favorable bare `r_g=1/r_g=2` toggle factor

\[
1-2^{-s-i\tau},
\]
so at `s=beta0`,

\[
|1-2^{-\beta_0-i\tau}|\ge 1-2^{-\beta_0}>0.
\]

Thus even the bare exceptional directions do not cancel. Restoring physical localization makes exact pairing still less plausible: toggling the target-sharing factor changes `h`, `g_h`, `c_h`, rescaled factor windows, and affine endpoints. No complete physical involution or signed cancellation theorem is certified.

## Primary-source rule

No external theorem is used positively in G669's new finite-entire proof, singleton obstruction, state count, or finite-packet classification. These are elementary/exact arguments from the hostile-certified project inputs. Therefore G669 does not import any new primary theorem. The possible exceptional character/zero anatomy is treated strictly as an inherited project-certified hypothesis/coordinate from Routes279/288/303, not re-promoted here.

## Final hostile verdict

1. G661/Route322 core rule survives an independent blind hostile duplicate: **PASS**.
2. Target-coprime short-`v` transform with the literal physical localizer: **entire finite Dirichlet polynomial**.
3. Direct inheritance of global `E/L` pole by a finite/singleton short block: **refuted**.
4. Singleton `v=1` structural exclusion: **false**.
5. Universal finite-Euler cancellation on the physical short packet: **not available / refuted as a generic mechanism**.
6. Bare `r_g=1/2` exceptional cancellation: **refuted by nonzero `1-2^{-beta0-i tau}`**.
7. Complete physical short-main recombination: **open; no exact involution supplied**.
8. Correct exceptional object: **explicit finite signed physical main after whatever earlier exceptional extraction(s) have actually been justified**.
9. Whole H4 and Goldbach: **OPEN**.
