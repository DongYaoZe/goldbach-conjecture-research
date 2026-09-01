# G733 TRACE — H4 short exceptional z-main arithmetic attack

Date: 2026-09-01  
Durable child: `goldbach-g733-260831`  
Local Shell logical session: `s_aa28c79fcdfe586bb0e3ac0f`

## 0. Protocol / isolation

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G733.md`, SHA-256 `2b4754d18af38785b93a26e583e36f1fc280575dd5623f609a3524ca7cdf7bda`;
- `tasks/BATCH_23_G714_G745_MANIFEST.md`, SHA-256 `71ebcfebed4a2437010cfa94f821495fe9d895d76f27e4f35839eb8f674f7379`.

G733 is not STRICT BLIND. Unfinished siblings were not needed. No sibling provisional result is used as certified evidence.

The native Goal session was bound successfully to

`goldbach-g733-260831`.

No Lean/lake. No push. All Goldbach-workspace writes are confined to `outputs/G733`.

## 1. Certified structural input

The required parent is

`synthesis/PARENT_ROUTE_361_hostile_certified_H4_short_exceptional_z.md`, SHA-256
`a213eebb51c3f8f21ab97b31351d894ab70f2dda245b73b07402d3908334b4b9`.

Route361 is hostile-certified after G693 plus strict-blind G705. It retains the coherent short exceptional branch in the exact one-dimensional coordinate

\[
z=hvn=un,\qquad R(z)=C-Bz,
\]

and says the short first-residue main is a finite `z`-sum with a row-dependent divisor coefficient. The phase-restored exceptional density is

\[
(h t_h)^{-i\tau}M_h(w)^{\beta_0-i\tau-1}
=(h t_h)^{1-\beta_0}R(z)^{\beta_0-i\tau-1}.
\]

Thus no independent `g_h^{-i tau}` phase survives.

For exact formulas G733 also read the frozen inputs:

- Route332, SHA `50cc957265b65677ba1efeee0d0ed2b5a04063b9fb61006a059ff829f90cac4f`;
- Route337, SHA `343eddb2bb3ae17d45630de703c380bb3ee6cbb9d1bde48decb6cd435d414881`;
- `outputs/G677/RESULT.md`, SHA `a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871`;
- `outputs/G693/RESULT.md`, SHA `7712f08df2e6529fd14aa52474a61fc610868db8fab99393171117d0c36a1b68`;
- `outputs/G705/RESULT.md`, SHA `336de54b4d7e5fa60b36a7977096a34e2740c675100290698f8e9fbd1a1149a0`.

The G705 exact coefficient may be written

\[
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
=\lambda(z)\sum_{h\mid z}^{\rm phys}
&\sigma(r_h)\mu(g_h)g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\\
&\times 1_{(R(z)/g_h,g_h)=1}
\mathcal A^{\rm sh}_{h,\lambda,\tau}(z/h),
\end{aligned}
\tag{1.1}
\]

where

\[
g_h=(Bh,C)=h t_h,\qquad t_h=(B,C/h),
\qquad r_h=q_0/(q_0,C/g_h)\in\{1,2\},
\]

and every physical selector/localizer is retained by zero extension in `A_sh`.

No new external theorem is used positively in G733. The new results below are elementary exact arithmetic on (1.1), so the primary-source requirement for new positive literature input is vacuous.

## 2. First exact deletion: non-squarefree `(B,C)`

Put

\[
\boxed{d=(B,C).}
\tag{2.1}
\]

Since `B|Bh`,

\[
d=(B,C)\mid(Bh,C)=g_h.
\]

Every nonzero primitive row in Route332/361 has `g_h` squarefree. Hence:

\[
\boxed{
 d\text{ not squarefree}
 \Longrightarrow
 \text{there is no nonzero primitive short exceptional row.}}
\tag{2.2}
\]

Equivalently, every H4 short exceptional coherent cell with `p^2|(B,C)` for some prime `p` is deleted identically before any norm, contour estimate, or averaging.

This is a genuine exact component deletion, although it does not cover the full H4 short branch.

Classification: **proved_lemma / exact zero component**.

## 3. Prime-by-prime parametrization of every squarefree-g row

Assume henceforth that `d=(B,C)` is squarefree.

Define two disjoint squarefree target factors

\[
\boxed{
P_\perp:=\prod_{\substack{p\mid C\\p\nmid B}}p,
\qquad
S:=\prod_{\substack{p\mid d\\v_p(C)=1}}p.}
\tag{3.1}
\]

`P_perp` consists of target primes absent from `B`; `S` consists of shared `B,C` primes which occur only once in `C`.

### Lemma G733-A

For a squarefree `h|rad(C)`, the row gcd

\[
g_h=(Bh,C)
\]

is squarefree **iff** there exist unique

\[
e\mid P_\perp,\qquad a\mid S
\]

such that

\[
\boxed{
h=e a.}
\tag{3.2}
\]

On that row,

\[
\boxed{
g_h=d e,\qquad t_h=d/a.}
\tag{3.3}
\]

### Proof

Work prime by prime.

1. If `p|C` and `p not|B`, then `p|g_h` exactly when `p|h`; such a prime is a free factor of `e`.
2. If `p|d` and `v_p(C)=1`, then `p|g_h` whether or not `p|h`. The choice `p|h` is therefore invisible to `g_h` and is exactly a free factor of `a`.
3. If `p|d` and `v_p(C)>=2`, squarefreeness of `d` forces `v_p(B)=1`. If `p|h`, then `v_p(Bh)>=2` and `p^2|g_h`; hence such `p` cannot divide `h`.
4. There are no other primes available because `h|rad(C)`.

Thus all squarefree-g rows are exactly `h=ea`, with the stated disjoint supports. Since `d` and `e` are coprime,

`g_h=(B e a,C)=d e`.

Then `t_h=g_h/h=(de)/(ea)=d/a`. The converse follows by the same local calculation.

Classification: **proved_lemma**.

## 4. Fixed-z state space: shared-prime rows are algebraically redundant

At fixed Route361 product `z`, every physical row has `h|z`. By Lemma G733-A,

\[
e\mid\gcd(z,P_\perp),\qquad a\mid\gcd(z,S).
\tag{4.1}
\]

The crucial character product in (1.1) now collapses exactly:

\[
\begin{aligned}
\chi(-B/t_h)\chi(z/h)
&=\chi(-Ba/d)\chi(z/(ea))\\
&=\boxed{\chi(-Bz/(de))}\\
&=\boxed{\chi(-Bz/g_h)}.
\end{aligned}
\tag{4.2}
\]

The integer arguments are legal because `d|B`, `e|z`, and Dirichlet characters are completely multiplicative with the zero convention.

Every other bare arithmetic factor in (1.1) also depends only on `g_h=de`:

- `sigma(r_h)`, since `r_h=q0/(q0,C/g_h)`;
- `mu(g_h)`;
- `g_h^(1-beta0)`;
- the primitive mask `1_{(R(z)/g_h,g_h)=1}`.

Therefore the entire `a`-dependence is trapped **only** in the already-physical localizer/split coefficient.

Define

\[
\boxed{
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z)
:=
\sum_{\substack{a\mid S\\ea\mid z}}
\mathcal A^{\rm sh}_{ea,\lambda,\tau}(z/(ea)),}
\tag{4.3}
\]

with the inherited zero extension retaining every original support condition.

Then (1.1) becomes the strictly smaller exact functional

\[
\boxed{
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
=\lambda(z)
\sum_{\substack{e\mid P_\perp\\e\mid z}}
&\sigma(r_{de})\mu(de)(de)^{1-\beta_0}
\chi(-Bz/(de))\\
&\times 1_{(R(z)/(de),de)=1}
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z),
\end{aligned}}
\tag{4.4}
\]

where

\[
r_{de}=q_0/(q_0,C/(de)).
\]

Terms with `r_{de} notin {1,2}` are zero/not in the coherent branch.

This is the main G733 structural advance: **all shared-simple target-prime h/t_h states are exactly summed away without spending a sign or taking a positive norm.** Only the genuinely distinct `g=de` states remain.

Classification: **proved exact theorem-interface reduction**.

## 5. Exact support set and further zero terms

Because `de|C` and `de|Bz`, one has automatically

\[
de\mid R(z)=C-Bz
\]

for every state in (4.4).

Define

\[
\boxed{
\begin{aligned}
\mathcal E(z):=\{e:\;&e\mid\gcd(z,P_\perp),\quad r_{de}\in\{1,2\},\\
& (R(z)/(de),de)=1,\quad (Bz/(de),q_0)=1\}.
\end{aligned}}
\tag{5.1}
\]

The final coprimality is exactly the nonzero-character condition
`chi(-Bz/(de)) != 0`.

Hence (4.4) can be summed over `e in E(z)` only. In particular:

\[
\boxed{\mathcal E(z)=\varnothing\Longrightarrow
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0.}
\tag{5.2}
\]

Also `r_{de} in {1,2}` forces the odd part of `q0` to divide `C/(de)`. Thus if the odd conductor support is absent from `C`, the entire coherent same-character cell is empty. This is an exact support consequence of the inherited coherence condition, not a target average.

## 6. Target-factor switch: Möbius x exceptional-character averaging in e is a no-go

The variable `e` is the only remaining genuine target-factor/g-state choice. Reindex one term by

\[
\boxed{z=e y.}
\tag{6.1}
\]

Since `e` and `d` are squarefree and coprime,

\[
\lambda(e)=\mu(e),\qquad \mu(de)=\mu(d)\mu(e).
\]

Therefore the complete Liouville/Möbius/character parity satisfies

\[
\boxed{
\lambda(ey)\mu(de)\chi(-Bey/(de))
=\mu(d)\lambda(y)\chi(-By/d).}
\tag{6.2}
\]

The right side contains **no e-parity and no e-character phase at all**.

Thus a target-factor average over `e` cannot gain from the physical Möbius sign or from exceptional-character orthogonality. After the exact switch, the `e`-dependence that remains is only in:

- `sigma(r_de)`;
- the positive real factor `(de)^(1-beta0)`;
- the primitive/conductor support masks;
- the reflected geometry `R(ey)=C-Bey`;
- the exact physical localizer `B_e(ey)`.

This is a no-go for two requested attack mechanisms at once:

1. **target-factor Möbius averaging** does not oscillate after exact reindexing;
2. **exceptional-character orthogonality across g-states** is not present — there is one fixed character evaluated on the quotient `y`, not an orthogonal family indexed by `e`.

Classification: **proved algebraic no-go**.

## 7. Finite Fourier/Mellin no-go on the shared-prime cube

The `a`-states form a finite Boolean divisor cube on `S`. Equation (4.2) proves the complete bare arithmetic multiplier is constant on that cube for fixed `(z,e)`.

Consequently any finite Walsh/Fourier transform in the `a` variable sees the arithmetic main entirely in its zero mode. Nontrivial Fourier modes can arise only from differences of the physical localizers/split weights inside `A_sh`; no Möbius, repaired-sign, character, or exceptional-density factor annihilates the zero mode.

Likewise the exact density identity inherited from Route361 has already removed `g^{-i tau}`. In (4.4) the g-state factor is the nonoscillatory real power

\[
(de)^{1-\beta_0}.
\]

A Mellin transform in `g` therefore has no free material-frequency orthogonality to exploit. Any useful transform must control the coupled reflected factor `R(z)^{-i tau}` together with the physical localizer.

Classification: **no free finite-Fourier/Mellin cancellation**.

## 8. Deterministic g/h-state sparsity: new logarithmic average envelope

Let

\[
\boxed{H_0=P_\perp S.}
\tag{8.1}
\]

Because `P_perp` and `S` are disjoint squarefree products, Lemma G733-A gives an exact arithmetic envelope:

\[
\boxed{
\#\{h\mid z: g_h\text{ squarefree}\}
=\tau(\gcd(z,H_0)).}
\tag{8.2}
\]

Physical/coherent selectors can only reduce this count.

For every integer `Z>=1`,

\[
\begin{aligned}
\sum_{z\le Z}\tau(\gcd(z,H_0))
&=\sum_{h\mid H_0}\left\lfloor\frac Zh\right\rfloor\\
&\le Z\sum_{\substack{h\mid H_0\\h\le Z}}\frac1h\\
&\le\boxed{Z H_Z}\
&\le\boxed{Z(1+\log Z)},
\end{aligned}
\tag{8.3}
\]

where `H_Z=sum_{n<=Z}1/n`.

Thus the average number of admissible target-sharing rows per reflected product z is logarithmic, uniformly in the arithmetic of `B,C`.

### Include the v/n split multiplicity

For fixed `h`, the number of raw squarefree `v,n` splits inside `w=z/h` is at most `tau(z/h)`. Therefore the total raw decomposition complexity `D(z)` obeys

\[
D(z)\le\sum_{\substack{h\mid H_0\\h\mid z}}\tau(z/h).
\tag{8.4}
\]

Using the elementary identity

\[
\sum_{m\le X}\tau(m)
=\sum_{ab\le X}1
\le X H_X,
\]

one obtains

\[
\boxed{
\sum_{z\le Z}D(z)
\le Z H_Z^2
\le Z(1+\log Z)^2.}
\tag{8.5}
\]

Hence for every threshold `T>0`, Markov gives the exact deterministic collar

\[
\boxed{
|\{z\le Z:D(z)>T\}|
\le \frac{Z(1+\log Z)^2}{T}.}
\tag{8.6}
\]

This is materially stronger than the earlier pointwise crude `tau(z)^2` complexity statement.

However G733 does **not** promote (8.6) to an arbitrary-log contribution bound. The exceptional amplitudes contain the coupled localizer, conductor masks, `(de)^(1-beta0)` and reflected kernel; current hostile-certified inputs do not provide a uniform pointwise weight bound strong enough to turn cardinality sparsity alone into the required analytic deletion for every requested logarithmic power.

Classification: **proved deterministic internal-z sparsity / no analytic overclaim**.

## 9. Smaller full first-residue functional

Insert (4.4) into Route361/G705's first-residue formula. The surviving short main is exactly

\[
\boxed{
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,\rm sh}
=\frac{q_0}{\varphi(q_0)}
\int_{\mathbb R}\rho_{\rm proj}(\tau)
\sum_{R(z)>0}
&R(z)^{\beta_0-i\tau-1}\lambda(z)\\
\times\sum_{e\in\mathcal E(z)}
&\sigma(r_{de})\mu(de)(de)^{1-\beta_0}
\chi(-Bz/(de))
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z)
\frac{d\tau}{2\pi},
\end{aligned}}
\tag{9.1}
\]

with the primitive gcd mask included in `E(z)`.

Relative to Route361, (9.1) has removed every `a`/shared-prime h/t_h row as an independent arithmetic state. The only inner arithmetic state is the genuine primitive gcd state

\[
\boxed{g=de,\qquad e\mid\gcd(z,P_\perp).}
\]

This is G733's smallest exact finite functional.

## 10. Attack-mechanism ledger

| Mechanism requested by G733 | Verdict |
|---|---|
| divisor switching in `h` | **shared-prime part collapses exactly into B_e; no bare arithmetic cancellation** |
| target-factor average in genuine `g` variable `e` | **Möbius x character parity disappears under `z=ey`; no-go** |
| exceptional-character orthogonality | **no orthogonal e-family; one fixed chi on quotient y** |
| finite Fourier over shared target primes | **arithmetic lies in zero Walsh mode; only localizer modes remain** |
| Mellin/material transform in g | **no g^{-itau} phase survives; no free orthogonality** |
| sparsity of admissible g/h states | **new exact parametrization + O(log Z) average h-state count + O(log^2 Z) raw split average** |
| non-squarefree `(B,C)` cell | **exactly deleted** |
| arbitrary-log whole short main | **OPEN** |
| whole H4 | **OPEN** |
| Goldbach | **OPEN** |

## 11. Exact diagnostics

Created `outputs/G733/check_g733.py` and `check_g733.txt`.

The checker verifies:

1. 24,960 populated squarefree-g parametrization cases `h=ea`, `g=de`, `t=d/a`;
2. 598 cells with non-squarefree `(B,C)` have no squarefree-g row;
3. 199,680 exact character-argument identities `( -B/t)(z/h)=-Bz/g`;
4. 199,680 target-factor Liouville/Möbius switch identities;
5. 22,206 finite average row/raw-complexity bounds.

Output ends:

`G733 CHECK PASS`.

Finite checks are diagnostics only; Sections 2--8 are exact proofs.

## 12. Working classification before freeze

\[
\boxed{
\textbf{POSITIVE STRUCTURAL COMPRESSION + EXACT ZERO COMPONENT + NEW DETERMINISTIC SPARSITY;}
\quad\textbf{NO WHOLE SHORT-BRANCH DELETION}.}
\]

G733 advances Route361 by replacing the row-dependent `h` coefficient with a strictly smaller primitive-g-state coefficient, deleting every cell with non-squarefree `(B,C)`, and proving universal logarithmic average state complexity in the internal `z` variable. It also rules out free Möbius/exceptional-character target-factor cancellation by the exact switch (6.2).

Goldbach remains OPEN.

## 13. Final freeze / scope record

Authoritative final validation:

- `RESULT.md` frozen read-only;
- final RESULT SHA-256: `67005348cdbfec684419e2852448a1071288b439deafac23eb6d52d1c80ba1a6`;
- `RESULT.sha256` matches exactly;
- final checker rerun: `G733 CHECK PASS`;
- `git diff --check -- outputs/G733` clean;
- scoped Git status shows only child-owned `outputs/G733/`;
- Local Shell secret scan on `outputs/G733/**`: zero findings;
- exact final ordinary-file set: `check_g733.py`, `check_g733.txt`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- all Goldbach-workspace writes attributable to G733 are confined to `outputs/G733`;
- no Lean/lake; no push; no reset/clean/rebase/commit.

Final classification remains:

`POSITIVE STRUCTURAL COMPRESSION + EXACT ZERO COMPONENT + NEW DETERMINISTIC SPARSITY; NO WHOLE SHORT-BRANCH DELETION`.

Goldbach remains OPEN.
