# G733 RESULT — H4 short exceptional z-main arithmetic attack

Date: 2026-09-01  
Durable child: `goldbach-g733-260831`

## Verdict

\[
\boxed{
\textbf{POSITIVE STRUCTURAL COMPRESSION + EXACT ZERO COMPONENT + NEW DETERMINISTIC SPARSITY;}
\quad\textbf{NO WHOLE SHORT-BRANCH DELETION}.}
\]

Starting from hostile-certified Route361, G733 proves that the remaining one-dimensional short exceptional `z=un` main has substantially fewer independent arithmetic states than previously recorded.

The main new facts are:

1. **Exact zero component.** If
   \[
   d:=(B,C)
   \]
   is not squarefree, then the entire nonzero primitive coherent short exceptional cell is empty.
2. **Exact primitive-g parametrization.** When `d` is squarefree, every target-sharing row with squarefree
   \[
   g_h=(Bh,C)
   \]
   is uniquely
   \[
   h=e a,\qquad g_h=d e,\qquad t_h=d/a,
   \]
   where `e` uses only target primes `p|C, p not|B`, while `a` uses only shared primes `p|(B,C)` with `v_p(C)=1`.
3. **All shared-prime a-states collapse exactly.** At fixed `z`, the repaired sign, `mu(g_h)`, exceptional character factor, primitive gcd mask and exceptional density are all functions of the single state `g_h=de`; the internal `a` variable survives only inside the physical localizer/split aggregate. Thus the independent `h`-row arithmetic dimension is strictly reduced to a finite primitive-g divisor state.
4. **Target-factor Möbius/character averaging is an exact no-go.** Reindexing `z=e y` gives
   \[
   \lambda(ey)\mu(de)\chi(-Bey/(de))
   =\mu(d)\lambda(y)\chi(-By/d),
   \]
   so the genuine target-factor `e` carries no Möbius or exceptional-character oscillation after the exact switch.
5. **Deterministic state sparsity.** If `Z` bounds the reflected product range, then the total number of admissible target-sharing rows obeys
   \[
   \sum_{z\le Z}\#h(z)\le Z(1+\log Z),
   \]
   and even after restoring all raw `v/n` divisor splits,
   \[
   \sum_{z\le Z}\#\text{raw decompositions}(z)
   \le Z(1+\log Z)^2.
   \]
   Thus high-complexity `z` states form an explicit sparse collar.

These are exact arithmetic statements at fixed adversarial target `N`. They do **not** by themselves prove the required arbitrary-log bound for the whole short exceptional main, because the remaining reflected/localizer weights may concentrate on the sparse set.

H4 remains OPEN. Goldbach remains OPEN.

---

## 1. Hostile-certified starting point

Route361 retains the coherent short exceptional first-residue main in the exact reflected product coordinate

\[
\boxed{z=hvn=un,\qquad R(z)=C-Bz.}
\tag{1.1}
\]

After the Route350/361 product compression and phase restoration, the finite coefficient may be written as

\[
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
=\lambda(z)\sum_{h\mid z}^{\rm phys}
&\sigma(r_h)\mu(g_h)g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\\
&\times1_{(R(z)/g_h,g_h)=1}
\mathcal A^{\rm sh}_{h,\lambda,\tau}(z/h),
\end{aligned}
\tag{1.2}
\]

where

\[
\boxed{
 g_h=(Bh,C)=h t_h,
 \qquad t_h=(B,C/h),
 \qquad r_h=\frac{q_0}{(q_0,C/g_h)}\in\{1,2\}.}
\tag{1.3}
\]

Every physical short-`v`, squarefree, factor/product/ratio, affine and one-count selector remains in `A_sh` by zero extension.

Route361 also certifies the exact density identity

\[
g_h^{-i\tau}\left(\frac{R(z)}{g_h}\right)^{\beta_0-i\tau-1}
=g_h^{1-\beta_0}R(z)^{\beta_0-i\tau-1},
\tag{1.4}
\]

so no independent `g_h^{-i tau}` row phase remains.

G733 uses no new literature theorem positively: all new conclusions below are elementary exact arithmetic on the hostile-certified coordinate (1.2).

---

## 2. Exact deletion when `(B,C)` is not squarefree

Set

\[
\boxed{d=(B,C).}
\tag{2.1}
\]

Because `B|Bh`,

\[
d=(B,C)\mid(Bh,C)=g_h.
\tag{2.2}
\]

Every nonzero primitive row in the certified H4 collapse has `g_h` squarefree. Therefore

\[
\boxed{
(B,C)\text{ not squarefree}
\Longrightarrow
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0
\text{ for every }z.}
\tag{2.3}
\]

Equivalently, any cell with

\[
p^2\mid(B,C)
\]

for some prime `p` has **no nonzero primitive coherent short exceptional main at all**.

This is an exact component deletion, not a density estimate and not target averaging.

---

## 3. Complete parametrization of squarefree-g rows

Assume from now on that `d=(B,C)` is squarefree.

Define the disjoint squarefree products

\[
\boxed{
P_\perp:=\prod_{\substack{p\mid C\\p\nmid B}}p,
\qquad
S:=\prod_{\substack{p\mid d\\v_p(C)=1}}p.}
\tag{3.1}
\]

### G733-A — primitive-g state lemma

For squarefree `h|rad(C)`, the gcd

\[
g_h=(Bh,C)
\]

is squarefree if and only if there are unique

\[
e\mid P_\perp,\qquad a\mid S
\]

with

\[
\boxed{h=e a.}
\tag{3.2}
\]

For this row,

\[
\boxed{g_h=d e,\qquad t_h=d/a.}
\tag{3.3}
\]

### Proof

Work prime by prime.

- If `p|C` but `p not|B`, then `p` appears in `(Bh,C)` exactly when `p|h`; these primes comprise `e`.
- If `p|(B,C)` and `v_p(C)=1`, then `p` appears in `g_h` whether or not `p|h`; the choice `p|h` is invisible to `g_h` and comprises `a`.
- If `p|(B,C)` and `v_p(C)>=2`, squarefreeness of `d` forces `v_p(B)=1`. Putting `p` into `h` would then force `p^2|g_h`, so it is forbidden.
- No other primes occur because `h|rad(C)`.

This gives the unique factorization `h=ea`. Since the supports of `d` and `e` are disjoint,

\[
g_h=(Bea,C)=de,
\]

and then

\[
t_h=g_h/h=(de)/(ea)=d/a.
\]

The converse follows by the same local valuation check.

---

## 4. Character compression: all a-states have the same bare arithmetic coefficient

At fixed `z`, every physical row has `h|z`, so

\[
e\mid\gcd(z,P_\perp),
\qquad
 a\mid\gcd(z,S).
\tag{4.1}
\]

Using (3.2)--(3.3), the character product in (1.2) satisfies

\[
\begin{aligned}
\chi(-B/t_h)\chi(z/h)
&=\chi(-Ba/d)\chi(z/(ea))\\
&=\boxed{\chi(-Bz/(de))}\\
&=\boxed{\chi(-Bz/g_h)}.
\end{aligned}
\tag{4.2}
\]

This identity is exact even with the Dirichlet-character zero convention.

Furthermore the following factors depend only on `g_h=de`, not on `a`:

- `sigma(r_h)`, because `r_h=q0/(q0,C/g_h)`;
- `mu(g_h)`;
- `g_h^(1-beta0)`;
- `1_{(R(z)/g_h,g_h)=1}`.

Therefore every shared-simple-prime choice `a` has the **same complete bare arithmetic multiplier** for fixed `(z,e)`.

Define the physical shared-prime aggregate

\[
\boxed{
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z)
:=
\sum_{\substack{a\mid S\\ea\mid z}}
\mathcal A^{\rm sh}_{ea,\lambda,\tau}(z/(ea)).}
\tag{4.3}
\]

No norm has been taken and every original split-dependent restriction remains in the summands.

Then the Route361 coefficient becomes

\[
\boxed{
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
=\lambda(z)
\sum_{\substack{e\mid P_\perp\\e\mid z}}
&\sigma(r_{de})\mu(de)(de)^{1-\beta_0}
\chi(-Bz/(de))\\
&\times1_{(R(z)/(de),de)=1}
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z),
\end{aligned}}
\tag{4.4}
\]

with

\[
r_{de}=\frac{q_0}{(q_0,C/(de))}.
\]

Equation (4.4) is a strict theorem-interface reduction beyond Route361: the shared-prime `h/t_h` cube is no longer an independent arithmetic state. Only the genuinely distinct primitive gcd state

\[
\boxed{g=de}
\]

remains.

---

## 5. Exact support set for the primitive-g functional

For every term in (4.4), `de|C` and `de|Bz`, hence automatically

\[
de\mid R(z)=C-Bz.
\]

Define

\[
\boxed{
\begin{aligned}
\mathcal E(z):=\{e:\;&e\mid\gcd(z,P_\perp),\quad r_{de}\in\{1,2\},\\
& (R(z)/(de),de)=1,\quad(Bz/(de),q_0)=1\}.
\end{aligned}}
\tag{5.1}
\]

The final condition is exactly the nonzero-character condition for
`chi(-Bz/(de))`.

Thus (4.4) may be restricted to `e in E(z)`, and

\[
\boxed{
\mathcal E(z)=\varnothing
\Longrightarrow
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0.}
\tag{5.2}
\]

Also `r_{de} in {1,2}` forces the complete odd part of `q0` into `C/(de)`. Hence a cell whose `C` lacks an odd conductor prime is exactly absent from the coherent same-character branch.

These are support deletions, not analytic estimates.

---

## 6. Target-factor switching removes the e Möbius/character phase

The remaining genuine state is `e`. Reindex a term by

\[
\boxed{z=e y.}
\tag{6.1}
\]

Since `e` is squarefree and coprime to squarefree `d`,

\[
\lambda(e)=\mu(e),
\qquad
\mu(de)=\mu(d)\mu(e).
\]

Therefore

\[
\boxed{
\lambda(ey)\mu(de)\chi(-Bey/(de))
=\mu(d)\lambda(y)\chi(-By/d).}
\tag{6.2}
\]

The right side has no `e` Möbius parity and no `e` exceptional-character phase.

Hence **target-factor averaging in e cannot obtain cancellation from the physical Möbius sign or from exceptional-character orthogonality**. The only remaining `e`-dependence is through:

1. the repaired coherent sign `sigma(r_de)`;
2. the positive real exceptional factor `(de)^(1-beta0)`;
3. conductor/primitive support masks;
4. the reflected geometry `R(ey)=C-Bey`;
5. the exact physical localizer `B_e(ey)`.

This makes the no-go precise: a useful future `e`-average theorem must exploit those coupled geometric/localizer differences, not a nonexistent free arithmetic phase.

---

## 7. Finite Fourier and Mellin attacks do not create free orthogonality

For fixed `(z,e)`, the `a` choices form a finite Boolean divisor cube on `S`. Section 4 proves the complete bare arithmetic scalar is constant on this cube. Therefore a Walsh/Fourier transform in `a` places the arithmetic main entirely in its **zero Fourier mode**. Nonzero modes measure only differences among the physical localizers and split weights.

There is likewise no free Mellin orthogonality in `g`. Route361's exact density restoration has already changed the apparent material factor `g^{-i tau}` into the real power

\[
g^{1-\beta_0}.
\]

Thus a new Mellin transform in the primitive-g state does not diagonalize the surviving material frequency. The only explicit `tau` phase is tied to the common reflected factor `R(z)^{-i tau}` and must be estimated together with the physical kernel.

So neither transform by itself deletes a new component.

---

## 8. Exact deterministic sparsity of h/g states

Put

\[
\boxed{H_0=P_\perp S.}
\tag{8.1}
\]

Since `P_perp` and `S` are disjoint squarefree products, G733-A implies the exact arithmetic envelope

\[
\boxed{
\#\{h\mid z:g_h\text{ squarefree}\}
=\tau(\gcd(z,H_0)).}
\tag{8.2}
\]

All physical/coherence masks can only reduce this number.

For every `Z>=1`,

\[
\begin{aligned}
\sum_{z\le Z}\tau(\gcd(z,H_0))
&=\sum_{h\mid H_0}\left\lfloor\frac Zh\right\rfloor\\
&\le Z\sum_{\substack{h\mid H_0\\h\le Z}}\frac1h\\
&\le Z\sum_{n\le Z}\frac1n\\
&\le\boxed{Z(1+\log Z)}.
\end{aligned}
\tag{8.3}
\]

This is a universal deterministic average over the **internal z variable at the same fixed target N**. It is not target averaging.

### Restore raw v/n divisor splits

For fixed `h`, the number of raw `v,n` factorizations inside `w=z/h` is at most `tau(z/h)`. Hence

\[
D(z):=\#\text{raw decompositions at z}
\le\sum_{\substack{h\mid H_0\\h\mid z}}\tau(z/h).
\tag{8.4}
\]

The elementary bound

\[
\sum_{m\le X}\tau(m)
=\sum_{ab\le X}1
\le X\sum_{a\le X}\frac1a
\le X(1+\log X)
\]

gives

\[
\boxed{
\sum_{z\le Z}D(z)
\le Z(1+\log Z)^2.}
\tag{8.5}
\]

Therefore, for every `T>0`,

\[
\boxed{
|\{z\le Z:D(z)>T\}|
\le \frac{Z(1+\log Z)^2}{T}.}
\tag{8.6}
\]

This sharpens the previous pointwise `tau(z)^2` complexity description to a uniform logarithmic average and an explicit high-complexity collar.

G733 does **not** claim that (8.6) by itself deletes that collar analytically. The surviving exceptional coefficient contains coupled localizers, conductor masks, the factor `(de)^(1-beta0)` and the reflected kernel; current certified inputs do not give the uniform pointwise amplitude control needed to convert cardinality sparsity into every prescribed logarithmic saving.

---

## 9. Smallest exact short exceptional functional after G733

Insert (4.4) into the hostile-certified first-residue formula. The short exceptional main is exactly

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
\frac{d\tau}{2\pi}.
\end{aligned}}
\tag{9.1}
\]

Compared with Route361, all shared-prime target-sharing rows have been summed exactly into `B_e`. The only inner arithmetic state is the primitive gcd state

\[
\boxed{e=g/d\mid\gcd(z,P_\perp)}.
\]

Equation (9.1) is the narrowest exact finite functional proved by G733.

---

## 10. What is deleted, what is compressed, what remains open

| Claim | G733 status |
|---|---|
| `(B,C)` non-squarefree cell contributes to primitive short exceptional main | **FALSE; exact zero component** |
| all squarefree-g h states admit `h=ea`, `g=de`, `t=d/a` | **proved exact** |
| shared-simple-prime `a` changes the bare arithmetic scalar | **FALSE** |
| character product depends separately on h and t_h | **FALSE; equals `chi(-Bz/g)`** |
| shared-prime a cube can be summed out exactly | **proved exact** |
| remaining genuine state is `g=de` with `e|gcd(z,P_perp)` | **proved exact** |
| target-factor e average has Möbius/chi phase | **FALSE after `z=ey` switch** |
| exceptional-character orthogonality across e | **NO free orthogonal family** |
| finite Fourier in a gives arithmetic cancellation | **NO; arithmetic is zero-mode** |
| g-Mellin uses surviving `g^{-itau}` | **FALSE; phase already cancels algebraically** |
| average h-state count | **<= 1+log Z** |
| average raw decomposition count | **<= (1+log Z)^2** |
| high-complexity z collar cardinality | **proved (8.6)** |
| cardinality sparsity alone gives arbitrary-log weighted deletion | **NOT PROVED** |
| whole short exceptional branch | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Exact diagnostics

`outputs/G733/check_g733.py` verifies only finite algebraic diagnostics:

```text
squarefree-g parametrization cases: 24960
non-squarefree gcd(B,C) empty cells checked: 598
character-argument compression cases: 199680
target-factor Liouville/Mobius switch cases: 199680
average row/raw-complexity bounds checked: 22206
G733 CHECK PASS
```

The script checks:

1. the iff parametrization `h=ea`, `g=de`, `t=d/a`;
2. exact emptiness when `(B,C)` is non-squarefree;
3. the character-argument identity behind (4.2);
4. the target-factor sign identity behind (6.2);
5. the average row and raw-decomposition bounds.

Finite checks are diagnostic only; Sections 2--8 are proofs.

---

## 12. Source ledger

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
2b4754d18af38785b93a26e583e36f1fc280575dd5623f609a3524ca7cdf7bda  tasks/G733.md
71ebcfebed4a2437010cfa94f821495fe9d895d76f27e4f35839eb8f674f7379  BATCH_23_G714_G745_MANIFEST.md
a213eebb51c3f8f21ab97b31351d894ab70f2dda245b73b07402d3908334b4b9  Route361
50cc957265b65677ba1efeee0d0ed2b5a04063b9fb61006a059ff829f90cac4f  Route332
343eddb2bb3ae17d45630de703c380bb3ee6cbb9d1bde48decb6cd435d414881  Route337
a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871  outputs/G677/RESULT.md
7712f08df2e6529fd14aa52474a61fc610868db8fab99393171117d0c36a1b68  outputs/G693/RESULT.md
336de54b4d7e5fa60b36a7977096a34e2740c675100290698f8e9fbd1a1149a0  outputs/G705/RESULT.md
```

No new external literature theorem is invoked positively by G733. The new statements are exact arithmetic consequences of the hostile-certified Route361 coordinate.

---

## Parent-facing reusable statement

> **G733 primitive-g compression for the H4 short exceptional z-main.** Let `d=(B,C)`. If `d` is not squarefree, the nonzero primitive coherent short exceptional component is identically empty. If `d` is squarefree, define `P_perp=prod_{p|C,p not|B}p` and `S=prod_{p|d,v_p(C)=1}p`. Every squarefree-g target-sharing row is uniquely `h=ea` with `e|P_perp`, `a|S`, and satisfies `g_h=de`, `t_h=d/a`. At fixed `z`, the character product is exactly `chi(-B/t_h)chi(z/h)=chi(-Bz/(de))`; the repaired sign, mu(g), primitive mask and exceptional density likewise depend only on `de`. Hence all shared-prime a states may be summed exactly into one physical localizer aggregate `B_e(z)`, leaving only the genuine primitive-g state `e|gcd(z,P_perp)`. Reindexing `z=ey` gives `lambda(ey)mu(de)chi(-Bey/(de))=mu(d)lambda(y)chi(-By/d)`, so target-factor Möbius/exceptional-character averaging provides no free e-cancellation. Moreover the total target-sharing state count over `z<=Z` is at most `Z(1+log Z)`, and including all raw v/n divisor splits is at most `Z(1+log Z)^2`, yielding an explicit sparse high-complexity z collar. These sharpen Route361 and delete the non-squarefree-(B,C) component, but no current input turns the remaining weighted primitive-g functional into an arbitrary-log bound for the whole short branch.

**Goldbach remains OPEN.**
