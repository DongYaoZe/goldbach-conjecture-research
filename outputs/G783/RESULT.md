# G783 RESULT — H4 short exceptional primitive-g functional attack

Date: 2026-09-01  
Durable child: `goldbach-g783-260901`  
Local Shell logical session: `s_c480eee9d8a7ed2d4aa9d1e8`

## Verdict

\[
\boxed{
\textbf{NEW EXACT PHYSICAL SUPPORT DELETION + SMALLER PRIMITIVE-g CUBE + EXACT WALSH NORMAL FORM;}
\quad \textbf{NO UNIFORM DELETION OF THE REMAINING SINGLETON-PRIME CUBE}.}
\]

G783 starts from G733's hostile-certified primitive-\(g\) compression and, after G755 became frozen/hash-valid during this task, uses G755's exact factorization of the arithmetic support as a certified intermediate input.

The new advance is that G755's arithmetic divisor cube still contains states which are impossible once the **physical squarefree factorization**

\[
u=hv,\qquad z=hvn=un,
\]

is restored. Since both \(u\) and \(n\) are squarefree, every populated physical \(z\) is cubefree. More sharply, for a target prime \(p\mid C\), \(p\nmid B\), the exponent of \(p\) in \(z\) is the sum of the one-bit choice \(p\mid e\) and the one-bit choice \(p\mid n\). Hence:

- if \(v_p(z)=0\), then \(p\nmid e\);
- if \(v_p(z)=2\), then \(p\mid e\) is **forced**;
- only if \(v_p(z)=1\) can the primitive-\(g\) bit be genuinely optional.

Combining this with G755's exact arithmetic support

\[
\mathcal E(z)=\{e_q(z)f:f\mid K(z)\}
\]

shows that every doubled target prime in \(K(z)\) must occur in \(f\). Thus the genuinely optional primitive-\(g\) cube is not \(K(z)\) but only its exact-singleton part

\[
K_1(z)=\prod_{\substack{p\mid K(z)\\v_p(z)=1}}p.
\]

Writing

\[
K_2(z)=\prod_{\substack{p\mid K(z)\\v_p(z)=2}}p,
\]

every physically nonzero primitive-\(g\) state has the form

\[
\boxed{e=e_q(z)K_2(z)f,\qquad f\mid K_1(z).}
\]

All G755-arithmetic states omitting a factor of \(K_2(z)\) are **exactly zero after restoring the physical squarefree split**, hence are automatically \(O_A(L^{-A})\) for every prescribed \(A\). If a doubled \(P_\perp\)-prime does not lie in \(K(z)\), the entire fixed-\(z\) coefficient is zero.

The shared-simple \(a\)-cube admits the exact analogous refinement: doubled \(S\)-primes are forced into \(a\), singleton \(S\)-primes are the only optional shared-prime bits.

G783 also derives the exact finite Fourier/Walsh normal form of the remaining optional primitive-\(g\) cube. Put \(\varepsilon=1-\beta_0\), let

\[
e_0(z)=e_q(z)K_2(z),
\]

and write the remaining exact coefficient as

\[
\mathcal G_{\lambda,\tau}(z)
=
\sum_{f\mid K_1(z)}
\mu(f)\chi(f)f^{\varepsilon}
\mathcal B^{\rm sh}_{e_0(z)f,\lambda,\tau}(z).
\]

For an optional prime \(p\mid K_1(z)\), the raw arithmetic transfer

\[
(h,v,n)\longmapsto(ph,v,n/p)
\]

keeps \(z\) fixed and sends

\[
g\mapsto pg,\qquad c=C/g\mapsto c/p,\qquad M=R(z)/g\mapsto M/p.
\]

Its complete phase-restored **bare arithmetic ratio** is

\[
\boxed{-\chi(p)p^{1-\beta_0}.}
\]

Thus the optional cube is an exact weighted Boolean difference operator. If
\(\widehat{\mathcal B}(S)\) denotes the Walsh coefficient of the physical localizer function on the \(K_1(z)\)-cube, then

\[
\boxed{
\mathcal G_{\lambda,\tau}(z)
=
\sum_{S\subseteq K_1(z)}
\widehat{\mathcal B}(S)
\prod_{p\notin S}\bigl(1-\chi(p)p^{\varepsilon}\bigr)
\prod_{p\in S}\bigl(1+\chi(p)p^{\varepsilon}\bigr).
}
\]

This is a genuine new theorem-interface normal form, but it is also an exact no-free-lunch statement. The physical localizer is not known to have its Walsh mass concentrated on the favorable modes. Indeed, for the multipliers \(M_S\),

\[
2^{-|K_1|}\sum_S |M_S|^2
=
\prod_{p\mid K_1}\bigl(1+p^{2\varepsilon}\bigr),
\]

so there is no uniform Fourier contraction of an arbitrary physical coefficient. The constant mode is favorable only at primes with \(\chi(p)=+1\), while primes with \(\chi(p)=-1\) reinforce it; nonzero Walsh modes exchange these two factors.

Therefore G783 obtains **exact arbitrary-log deletion of additional physically impossible primitive-\(g\) sectors** and a strictly smaller surviving functional, but no arbitrary-log estimate for the remaining singleton-prime cube with the exact localizers retained.

H4 remains OPEN. Goldbach remains OPEN.

---

## 1. Certified starting point

G733 proves, with

\[
d=(B,C),
\]

that the primitive coherent short exceptional branch is identically zero when \(d\) is not squarefree. Assume from now on that \(d\) is squarefree and define

\[
P_\perp=\prod_{\substack{p\mid C\\p\nmid B}}p,
\qquad
S=\prod_{\substack{p\mid d\\v_p(C)=1}}p.
\]

Every squarefree primitive-\(g\) target-sharing row is uniquely

\[
h=e a,
\qquad e\mid P_\perp,
\qquad a\mid S,
\]

with

\[
g_h=d e,
\qquad t_h=d/a.
\]

The complete bare arithmetic scalar at fixed \((z,e)\) is independent of \(a\), so all shared-prime rows may be summed into the exact zero-extended physical coefficient

\[
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z).
\]

G733's fixed-\(z\) coefficient is

\[
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
=\lambda(z)
\sum_{e\in\mathcal E(z)}
&\sigma(r_{de})\mu(de)(de)^{1-\beta_0}
\chi(-Bz/(de))\\
&\times
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z),
\end{aligned}
\tag{1.1}
\]

where the primitive gcd mask and all physical selectors are understood in \(\mathcal E(z)\) and the zero extension.

G755 subsequently hostile-certified G733 and factorized its arithmetic support. Let

\[
Q=\operatorname{rad}(q_0),
\qquad
 e_q(z)=(z,P_\perp,Q),
\]

and

\[
P_{\rm free}
=
\prod_{\substack{p\mid C\\p\nmid Bq_0}}p.
\]

With

\[
R(z)=C-Bz,
\]

G755 defines

\[
K(z)
=
\prod_{\substack{p\mid(z,P_{\rm free})\\v_p(R(z))=1}}p.
\tag{1.2}
\]

On a base-admissible \(z\),

\[
\boxed{
\mathcal E(z)=\{e_q(z)f:f\mid K(z)\}.}
\tag{1.3}
\]

G755 also proves the whole-cell gates

\[
\frac{q_0}{(q_0,C/d)}\in\{1,2\},
\qquad
(B/d,q_0)=1,
\tag{1.4}
\]

and that the conductor-supported part of \(e\) is forced by \(z\).

G783 uses (1.3) only after independently checking that G755's `RESULT.md` is frozen read-only and its SHA-256 matches `RESULT.sha256`.

No new external literature theorem is used positively below. All new conclusions are elementary exact consequences of the certified physical variables and (1.3).

---

## 2. Physical cubefree gate for z

The physical variables satisfy

\[
u=hv,
\qquad z=un=hvn.
\tag{2.1}
\]

The outer Möbius support makes \(u\) squarefree, and the long Möbius support makes \(n\) squarefree. Therefore \(z\) is the product of two squarefree integers and

\[
\boxed{v_p(z)\le2\quad\text{for every prime }p.}
\tag{2.2}
\]

Hence

\[
\boxed{
\exists p:\ p^3\mid z
\quad\Longrightarrow\quad
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0.}
\tag{2.3}
\]

This is an exact physical support deletion. It uses no averaging and no norm.

---

## 3. Doubled target primes force the primitive-g bit

Fix a target prime

\[
p\mid P_\perp.
\]

Then \(p\mid C\), \(p\nmid B\). Since \(p\mid C\), the physical factor \(v\) is coprime to \(p\). Since \(p\nmid B\), it is not a shared-prime \(a\)-factor. Therefore in

\[
z=eavn
\]

the \(p\)-adic exponent is exactly

\[
\boxed{
v_p(z)=1_{p\mid e}+1_{p\mid n}.}
\tag{3.1}
\]

Both bits on the right are in \(\{0,1\}\). Consequently:

\[
\boxed{
\begin{array}{c|c}
 v_p(z)&p\mid e\\ \hline
0&\text{no}\\
2&\text{yes, forced}\\
1&\text{the only potentially optional case.}
\end{array}}
\tag{3.2}
\]

This is stronger than the arithmetic condition \(e\mid z\): a doubled target prime cannot be omitted from \(e\) by any physical squarefree split.

Now combine (3.2) with G755's exact arithmetic cube (1.3). Define

\[
K_2(z)=
\prod_{\substack{p\mid K(z)\\v_p(z)=2}}p,
\qquad
K_1(z)=
\prod_{\substack{p\mid K(z)\\v_p(z)=1}}p.
\tag{3.3}
\]

On cubefree \(z\), \(K=K_1K_2\).

### G783-A — physical primitive-g support refinement

For every physically nonzero term in (1.1),

\[
\boxed{
e=e_q(z)K_2(z)f,
\qquad f\mid K_1(z).}
\tag{3.4}
\]

Equivalently, every G755 arithmetic state

\[
e=e_q(z)f,\qquad f\mid K(z),
\]

with

\[
K_2(z)\nmid f
\]

has identically zero physical localizer.

### Proof

G755 gives \(e=e_qf\) with \(f\mid K\). Every prime of \(K\) is outside \(q_0\), so \(K_2\) is disjoint from \(e_q\). If \(p\mid K_2\), then \(p^2\mid z\). Equation (3.2) forces \(p\mid e\), hence \(p\mid f\). This holds for every \(p\mid K_2\), so \(K_2\mid f\). Removing that forced factor leaves a divisor of \(K_1\).

No sign has been spent and no positivity is used.

### Immediate whole-z gate

Let

\[
D_\perp(z)
=
\prod_{\substack{p\mid P_\perp\\v_p(z)=2}}p.
\tag{3.5}
\]

If a physical state exists, every prime of \(D_\perp\) must occur in \(e\). G755's arithmetic support permits a nonconductor primitive-\(g\) prime only when it belongs to \(K(z)\). Therefore

\[
\boxed{
D_\perp(z)\nmid K(z)
\quad\Longrightarrow\quad
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0.}
\tag{3.6}
\]

Because \(K(z)\subset P_{\rm free}\), every doubled target prime on a populated row is automatically outside \(q_0\); because \(p\in K\), it also has

\[
v_p(R(z))=1.
\]

These are exact zero components, hence arbitrary-log negligible for every requested power.

---

## 4. Shared-prime a-cube has the same physical forcing

For

\[
p\mid S,
\]

one has \(p\mid d\), \(v_p(C)=1\). The prime \(p\) can occur in \(h\) only through \(a\), and again \(p\nmid v\). Therefore

\[
\boxed{
v_p(z)=1_{p\mid a}+1_{p\mid n}.}
\tag{4.1}
\]

Define

\[
S_2(z)=
\prod_{\substack{p\mid S\\v_p(z)=2}}p,
\qquad
S_1(z)=
\prod_{\substack{p\mid S\\v_p(z)=1}}p.
\tag{4.2}
\]

Then every physically nonzero shared-prime state is

\[
\boxed{a=S_2(z)b,\qquad b\mid S_1(z).}
\tag{4.3}
\]

Thus G733's physical aggregate can be written more narrowly as

\[
\boxed{
\mathcal B^{\rm sh}_{e,\lambda,\tau}(z)
=
\sum_{b\mid S_1(z)}
\widetilde{\mathcal A}^{\rm sh}_{eS_2(z)b,\lambda,\tau}
\left(\frac{z}{eS_2(z)b}\right),}
\tag{4.4}
\]

where the tilde means literal zero extension by every inherited coherent/physical/short-\(v\)/factor/product/ratio/affine/frequency/one-count selector.

Equation (4.4) is a dimension reduction only. It does not make the remaining \(b\)-localizers equal.

---

## 5. Strictly smaller physical primitive-g functional

Put

\[
\varepsilon=1-\beta_0>0,
\qquad
 e_0(z)=e_q(z)K_2(z).
\tag{5.1}
\]

On a base-admissible, cubefree \(z\) satisfying the whole-z gate (3.6), G755's fixed-\(z\) inner primitive-\(g\) sum becomes

\[
\begin{aligned}
\sum_{f\mid K(z)}
\mu(f)\chi(f)f^\varepsilon
\mathcal B^{\rm sh}_{e_qf}(z)
={}&
\mu(K_2)\chi(K_2)K_2^\varepsilon\\
&\times
\sum_{f\mid K_1(z)}
\mu(f)\chi(f)f^\varepsilon
\mathcal B^{\rm sh}_{e_0f}(z).
\end{aligned}
\tag{5.2}
\]

All terms on the left with \(K_2\nmid f\) vanish physically by G783-A.

Absorbing the forced factor into the base gcd

\[
g_0(z)=d e_0(z),
\]

the surviving optional primitive-\(g\) coefficient is

\[
\boxed{
\mathcal G_{\lambda,\tau}(z)
:=
\sum_{f\mid K_1(z)}
\mu(f)\chi(f)f^\varepsilon
\mathcal B^{\rm sh}_{e_0(z)f,\lambda,\tau}(z).}
\tag{5.3}
\]

Thus the only unresolved primitive-\(g\) bit is a prime which simultaneously satisfies:

1. \(p\mid C\);
2. \(p\nmid Bq_0\);
3. \(p\parallel z\);
4. \(v_p(R(z))=1\).

Everything else is absent or forced.

In particular,

\[
\boxed{
\#\{\text{physically possible primitive-}g\text{ states at }z\}
\le \tau(K_1(z)).}
\tag{5.4}
\]

This strictly improves G755's arithmetic count \(\tau(K(z))\) whenever \(K_2(z)>1\).

### Average state envelope

Let

\[
P_{\rm free}=\prod_{p\mid C,\ p\nmid Bq_0}p.
\]

Since \(K_1(z)\mid P_{\rm free}\) and every prime in \(K_1(z)\) divides \(z\),

\[
\begin{aligned}
\sum_{z\le Z}\tau(K_1(z))
&\le
\sum_{f\mid P_{\rm free}}
\#\{z\le Z:f\mid z\}\\
&\le
Z\sum_{\substack{f\mid P_{\rm free}\\f\le Z}}\frac1f.
\end{aligned}
\tag{5.5}
\]

Hence

\[
\boxed{
\sum_{z\le Z}\tau(K_1(z))
\le
Z\min\!\left(
1+\log Z,
\prod_{p\mid P_{\rm free}}\left(1+\frac1p\right)
\right).}
\tag{5.6}
\]

This is a deterministic fixed-target internal-\(z\) bound. It is not target averaging. It excludes conductor primes and doubled target primes from the branching complexity.

As in G733/G755, state sparsity alone still does not give a weighted arbitrary-log estimate, because the exact localizers can concentrate on the remaining support.

---

## 6. The optional p-transfer and its exact bare ratio

Let

\[
p\mid K_1(z),
\]

and consider a physical raw decomposition contributing to the state \(e\) with \(p\nmid e\). Since \(p\parallel z\), \(p\mid C\), and \((v,C)=1\), the unique copy of \(p\) must lie in \(n\). Therefore

\[
p\mid n.
\]

The arithmetic skeleton admits the transfer

\[
\boxed{
(h,v,n)\longmapsto(ph,v,n/p).}
\tag{6.1}
\]

Because \(p\nmid Bq_0\) and \(p\in K(z)\), this transfer has

\[
\boxed{
 g\mapsto pg,
\qquad
 t\mapsto t,
\qquad
 c=C/g\mapsto c/p,
\qquad
 M=R(z)/g\mapsto M/p.}
\tag{6.2}
\]

It preserves \(z\), the reflected numerator \(R(z)\), the conductor coherence class, and the arithmetic primitive condition. The character arguments satisfy

\[
\frac{Bz}{g}
=p\frac{Bz}{pg}.
\tag{6.3}
\]

Since the inherited exceptional character is real and \(p\nmid q_0\),

\[
\chi(p)^2=1
\]

and hence

\[
\chi\!\left(-\frac{Bz}{pg}\right)
=
\chi(p)\chi\!\left(-\frac{Bz}{g}\right).
\tag{6.4}
\]

Also

\[
\mu(pg)=-\mu(g),
\qquad
(pg)^\varepsilon=p^\varepsilon g^\varepsilon.
\]

Therefore the complete phase-restored bare arithmetic ratio is

\[
\boxed{
\frac{\text{bare weight after }p\text{-transfer}}
{\text{bare weight before }p\text{-transfer}}
=-\chi(p)p^\varepsilon.}
\tag{6.5}
\]

This is the natural fixed-\(z\) primitive-\(g\) transfer left after G733/G755.

### Critical limitation

Equation (6.1) is an arithmetic-skeleton transfer, not an equality of physical localizers. It changes

\[
u=hv\mapsto p u,
\qquad n\mapsto n/p,
\qquad g\mapsto pg,
\]

so dyadic/smooth \(u,n\) windows, factor/product/ratio cutoffs, rescaled tensor weights, and one-count selectors need not match. The exact zero-extended coefficients

\[
\mathcal B_e(z),\qquad \mathcal B_{ep}(z)
\]

must therefore remain distinct unless a new physical transfer theorem is proved.

This is the precise surviving analytic gap.

---

## 7. Exact finite Walsh/Fourier transform of the remaining cube

Let the prime set of \(K_1(z)\) be \(\mathcal P\), and identify a divisor \(f\mid K_1\) with a subset \(F\subseteq\mathcal P\). Write

\[
B(F)
:=
\mathcal B^{\rm sh}_{e_0\prod_{p\in F}p,\lambda,\tau}(z).
\tag{7.1}
\]

Then (5.3) is

\[
\boxed{
\mathcal G(z)
=
\sum_{F\subseteq\mathcal P}
\left(\prod_{p\in F}-\chi(p)p^\varepsilon\right)B(F).}
\tag{7.2}
\]

Define Walsh coefficients by

\[
\widehat B(S)
=2^{-|\mathcal P|}
\sum_{F\subseteq\mathcal P}
(-1)^{|F\cap S|}B(F).
\tag{7.3}
\]

Walsh inversion in (7.2) gives the exact diagonal form

\[
\boxed{
\mathcal G(z)
=
\sum_{S\subseteq\mathcal P}
\widehat B(S)
M_S,}
\tag{7.4}
\]

where

\[
\boxed{
M_S
=
\prod_{p\in\mathcal P\setminus S}
\bigl(1-\chi(p)p^\varepsilon\bigr)
\prod_{p\in S}
\bigl(1+\chi(p)p^\varepsilon\bigr).}
\tag{7.5}
\]

This makes the Fourier opportunity and obstruction completely explicit.

- If \(\chi(p)=+1\), the zero-mode factor \(1-p^\varepsilon\) is small when \(\varepsilon\log p\) is small.
- If \(\chi(p)=-1\), the zero-mode factor is \(1+p^\varepsilon\), which reinforces rather than cancels.
- Passing to a nonzero Walsh mode swaps \(1-\chi(p)p^\varepsilon\) with \(1+\chi(p)p^\varepsilon\) at the primes in that mode.

There is no uniform multiplier contraction. Indeed

\[
\begin{aligned}
2^{-|\mathcal P|}
\sum_{S\subseteq\mathcal P}|M_S|^2
&=
\prod_{p\in\mathcal P}
\frac{|1-\chi(p)p^\varepsilon|^2+|1+\chi(p)p^\varepsilon|^2}{2}\\
&=
\boxed{
\prod_{p\in\mathcal P}(1+p^{2\varepsilon}).}
\end{aligned}
\tag{7.6}
\]

Thus some Walsh modes are necessarily large. A Fourier proof now requires a genuinely new theorem asserting that the **actual physical localizer function** \(B(F)\) has negligible mass on the unfavorable modes. No such theorem is currently certified.

This is stronger than saying merely that “Fourier does not help”: (7.4)--(7.6) identify the exact spectrum which a successor theorem must control.

---

## 8. Mellin and target-factor averaging after the refinement

G733 already proved that after the global reindexing \(z=ey\), the explicit Liouville/Möbius/exceptional-character phase in \(e\) disappears:

\[
\lambda(ey)\mu(de)\chi(-Bey/(de))
=
\mu(d)\lambda(y)\chi(-By/d).
\]

G783 does not use target averaging and does not reverse that conclusion.

At fixed \(z\), the surviving optional cube (5.3) does carry the finite signed weights \(\mu(f)\chi(f)f^\varepsilon\), but the exact Fourier calculation above shows that this is a finite-difference structure coupled to changing localizers, not an orthogonal family of characters indexed by \(f\).

Likewise there is still no independent \(g^{-i\tau}\) phase: Route361/G705 already consumed it into the real factor \(g^{1-\beta_0}\). The new forced factor \(K_2\) and optional factor \(f\) therefore introduce only real powers \(p^\varepsilon\), not new Mellin frequency orthogonality.

Hence the new support refinement strengthens the theorem interface but does not reopen the previously closed free-Mellin mechanism.

---

## 9. What is actually deleted

The following are exact physical zero sectors and hence satisfy arbitrary-log deletion trivially:

1. every fixed \(z\) with \(p^3\mid z\) for some prime \(p\);
2. every G755 arithmetic primitive-\(g\) state \(e=e_qf\) for which \(K_2(z)\nmid f\);
3. every fixed \(z\) with a doubled target prime \(p\mid P_\perp\), \(v_p(z)=2\), but \(p\notin K(z)\);
4. all inherited G733/G755 zero gates: non-squarefree \((B,C)\), base coherence failure, character-unit failure, and conductor-state mismatch.

The genuinely unresolved primitive-\(g\) states are exactly bounded by the singleton cube

\[
f\mid K_1(z).
\]

This is a strict physical deletion beyond G755, not merely a relabeling of its arithmetic support.

---

## 10. Why no whole short-branch arbitrary-log theorem follows

Three obstructions remain.

1. **Singleton target-prime ambiguity is real.** For \(p\parallel z\), the same target prime can lie either in \(h/e\) or in \(n\); both arithmetic states can survive.
2. **The exact p-transfer changes physical localizers.** Equation (6.5) gives a useful signed ratio only for the bare arithmetic scalar. The dyadic/tensor/one-count coefficient is not invariant under \(u\mapsto pu\), \(n\mapsto n/p\), \(g\mapsto pg\).
3. **Walsh multipliers are not uniformly small.** Equation (7.6) gives an exact spectral obstruction to a coefficient-free Fourier estimate.

Therefore G783 does not claim

\[
\mathcal G(z)=O_A(L^{-A})
\]

for every populated \(z\), nor an arbitrary-log estimate for the full short exceptional first-residue main.

A plausible successor theorem is now very precise: prove a transfer-regularity or Walsh-spectrum estimate for the literal physical map

\[
F\mapsto
\mathcal B^{\rm sh}_{e_0\prod_{p\in F}p,\lambda,\tau}(z)
\]

on the singleton-prime cube, uniformly in the inherited H4 cell parameters. Without such information, the remaining finite functional must be retained.

---

## 11. Exact diagnostics

`outputs/G783/check_g783.py` performs only finite arithmetic diagnostics. It checks:

1. physical \(z=hvn=un\) is cubefree;
2. the conductor-lock identity on populated rows;
3. doubled \(P_\perp\)-primes are forced into \(e\), are nonconductor, and have \(v_p(R)=1\);
4. G755 arithmetic states omitting a forced doubled \(K\)-prime have no squarefree physical decomposition;
5. doubled \(S\)-primes are forced into \(a\);
6. the optional singleton transfer \((h,v,n)\mapsto(ph,v,n/p)\) has
   \(g' = pg\), \(c'=c/p\), \(M'=M/p\), \(\mu(g')=-\mu(g)\), and character arguments differing by the factor \(p\).

Final diagnostic output:

```text
physical skeleton rows checked: 18648
conductor lock prime checks: 18648
forced doubled primitive-g checks: 10018
forced shared-a checks: 18648
optional p-transfer checks: 1560
fixed-z arithmetic/physical comparisons: 67890
new exact G755-E states deleted by doubled-prime forcing: 269
noncubefree fixed-z zero cases seen: 6996
G783 CHECK PASS
```

The computations are diagnostics only. Sections 2--7 contain the proofs.

---

## 12. Claim classification

| Claim | G783 status |
|---|---|
| G733 primitive-\(g\) compression | frozen hostile-certified input via G755 |
| G755 arithmetic factorization \(\mathcal E(z)=\{e_qf:f\mid K\}\) | frozen/hash-validated sibling input |
| every populated physical \(z\) is cubefree | **proved exact** |
| doubled \(P_\perp\)-prime may be omitted from \(e\) | **FALSE** |
| G755 arithmetic states with \(K_2\nmid f\) survive physically | **FALSE; exact zero** |
| doubled target prime outside \(K(z)\) can survive | **FALSE; exact zero fixed-z sector** |
| only \(p\parallel z\) primes can remain optional in primitive-\(g\) cube | **proved exact** |
| live primitive-\(g\) state count \(\le\tau(K_1(z))\) | **proved exact envelope** |
| shared \(a\)-cube has analogous doubled/singleton forcing | **proved exact** |
| optional p-transfer has bare ratio \(-\chi(p)p^{1-\beta_0}\) | **proved exact** |
| remaining divisor cube has exact Walsh normal form (7.4)--(7.5) | **proved exact** |
| Walsh multipliers uniformly contract all modes | **FALSE; refuted by (7.6)** |
| target-factor character orthogonality alone deletes remaining cube | **NO** |
| independent g-Mellin phase survives | **NO** |
| additional physically impossible primitive-g sectors | **EXACTLY DELETED / arbitrary-log trivial** |
| whole remaining singleton-prime cube | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Source ledger

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
2025b737d942d3f227c669eea3bbd1ae2ec22ee7b5bb8fa28c14dc30a9ff35cb  tasks/G783.md
2a576586a90f3da456ba15963d7c71d412d96a017f1e97bf2872d45fe1dfa06a  tasks/BATCH_24_G746_G793_MANIFEST.md
a213eebb51c3f8f21ab97b31351d894ab70f2dda245b73b07402d3908334b4b9  synthesis/PARENT_ROUTE_361_hostile_certified_H4_short_exceptional_z.md
67005348cdbfec684419e2852448a1071288b439deafac23eb6d52d1c80ba1a6  outputs/G733/RESULT.md
19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e  outputs/G755/RESULT.md [frozen/hash-validated before use]
336de54b4d7e5fa60b36a7977096a34e2740c675100290698f8e9fbd1a1149a0  outputs/G705/RESULT.md
a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871  outputs/G677/RESULT.md
```

No new external theorem is invoked positively by G783. Therefore no new primary-source theorem audit is needed beyond the inherited hostile-certified project inputs. The finite Fourier identity is elementary finite algebra.

No Lean/lake. No push.

---

## Parent-facing reusable statement

> **G783 physical primitive-g refinement.** Starting from frozen G755, whose arithmetic support is \(\mathcal E(z)=\{e_q(z)f:f\mid K(z)\}\), restore the physical squarefree factorization \(z=hvn=un\). Every populated \(z\) is cubefree. For \(p\mid P_\perp\), \(v_p(z)=1_{p\mid e}+1_{p\mid n}\); hence a doubled target prime is forced into \(e\), while only a singleton target prime can be optional. Writing \(K_2(z)=\prod_{p\mid K,v_p(z)=2}p\) and \(K_1(z)=\prod_{p\mid K,v_p(z)=1}p\), every physically nonzero primitive-g state is \(e=e_qK_2f\) with \(f\mid K_1\). Thus every G755 arithmetic state omitting a factor of \(K_2\) is an exact zero physical sector, and if a doubled \(P_\perp\)-prime is absent from \(K\), the whole fixed-z coefficient vanishes. The shared-prime \(a\)-cube has the same doubled/singleton forcing. For the remaining optional singleton prime \(p\), the arithmetic transfer \((h,v,n)\mapsto(ph,v,n/p)\) has bare phase-restored ratio \(-\chi(p)p^{1-\beta_0}\). Consequently the remaining cube has the exact Walsh multiplier \(M_S=\prod_{p\notin S}(1-\chi(p)p^{1-\beta_0})\prod_{p\in S}(1+\chi(p)p^{1-\beta_0})\). This gives a strict new support deletion and a precise successor theorem interface, but no uniform Fourier contraction because the exact physical localizer's Walsh spectrum is uncontrolled. H4 and Goldbach remain open.
