# G832 RESULT — strict-blind physical primitive-g support deletion

Date: 2026-09-01  
Durable session: `s_d32aa74f7ba831d6f17b61ac`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND STRUCTURAL PASS: G755'S ARITHMETIC }f\mid K(z)\textbf{ CUBE SHRINKS PHYSICALLY.}}
\]

Starting from certified G755, and without reading G783, the physical squarefree factorization
\[
z=hvn
\]
forces an additional exact support reduction which G755's arithmetic set \(\mathcal E(z)\) does not by itself encode.

At every target prime \(p\mid C\), the physical conditions imply
\[
v_p(z)=1_{p\mid h}+1_{p\mid n}\in\{0,1,2\}.
\]
Consequently:

- a target prime occurring twice in \(z\) is forced into both \(h\) and \(n\);
- a target prime occurring once in \(z\) is the only place where an \(h\)-versus-\(n\) binary choice can remain;
- target valuation \(\ge3\) is an exact zero sector.

When this is intersected with G755's squarefree primitive-\(g\) parametrization
\[
h=e a,\qquad g_h=d e,\qquad d=(B,C),
\]
the apparent nonconductor primitive-\(g\) cube \(f\mid K(z)\) splits into a **forced doubled part** and a genuinely optional **singleton part**. On every nonzero physical state,
\[
\boxed{e=e_0(z)f,\qquad e_0(z)=e_q(z)D(z),\qquad f\mid T(z),}
\]
where \(e_q(z)\) is the conductor-forced singleton part, \(D(z)\) is the forced doubled nonconductor part, and \(T(z)\) contains only eligible singleton nonconductor target primes. Thus doubled target primes are not Walsh variables.

The shared-simple \(a\)-cube similarly splits as
\[
\boxed{a=A_2(z)b,\qquad b\mid A_1(z),}
\]
with doubled shared-simple primes forced into \(A_2\), while only singleton shared-simple primes remain binary choices.

The resulting exact Walsh normal form annihilates every Walsh mode that is nontrivial in a shared-singleton \(A_1\)-direction. In contrast, every primitive-\(g\) singleton direction in \(T\) has a nonzero Walsh multiplier, so there is no free Walsh deletion of that remaining primitive-\(g\) cube.

This is a structural support refinement only. No arbitrary-log estimate for the surviving physical coefficient is proved. H4 remains OPEN. Goldbach remains OPEN.

---

## 1. Certified starting point and blindness

The only substantive mathematical inputs used before this RESULT was frozen were:

1. `00_RESEARCH_PROTOCOL.md`;
2. `tasks/G832.md`;
3. frozen, certified `outputs/G755/RESULT.md`;
4. frozen pre-G783 ancestor `outputs/G705/RESULT.md` for the physical coordinate \(z=hvn\) and zero-extension semantics.

G783 was not read before the derivation, diagnostics, or freezing of this RESULT.

G755 supplies the fixed-\(z\) short exceptional coefficient
\[
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
=\lambda(z)\sum_{h\mid z}^{\rm phys}
&\sigma(r_h)\mu(g_h)g_h^{1-\beta_0}
\chi(-B/t_h)\chi(z/h)\\
&\times1_{(R(z)/g_h,g_h)=1}
\widetilde{\mathcal A}^{\rm sh}_{h,\lambda,\tau}(z/h),
\end{aligned}
\tag{1.1}
\]
where
\[
R(z)=C-Bz,
\qquad
g_h=(Bh,C)=h t_h,
\qquad t_h=(B,C/h).
\tag{1.2}
\]
The tilde means literal zero extension outside every original physical selector.

Assume from now on that
\[
d=(B,C)
\tag{1.3}
\]
is squarefree; otherwise G755 already gives exact zero.

Define the G755 target-prime sets
\[
P_\perp=\prod_{\substack{p\mid C\\p\nmid B}}p,
\qquad
S=\prod_{\substack{p\mid d\\v_p(C)=1}}p,
\tag{1.4}
\]
and the remaining deep shared set
\[
\boxed{J=\prod_{\substack{p\mid d\\v_p(C)\ge2}}p.}
\tag{1.5}
\]
Then \(\operatorname{rad}C=P_\perp S J\) with pairwise disjoint supports, and every squarefree-\(g\) row is uniquely
\[
\boxed{h=e a,\qquad e\mid P_\perp,\quad a\mid S,\qquad g_h=d e.}
\tag{1.6}
\]

No new external theorem is used below.

---

## 2. Physical squarefree factorization of \(z=hvn\)

G705's physical coordinate has
\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1,
\tag{2.1}
\]
with \(u\) squarefree. Every nonzero term also has \(n\) squarefree. Hence \(h,v,n\) are squarefree and \((h,v)=1\).

Fix a target prime \(p\mid C\). Because \(p\nmid v\),
\[
\boxed{v_p(z)=v_p(h)+v_p(n)=1_{p\mid h}+1_{p\mid n}.}
\tag{2.2}
\]
Therefore \(v_p(z)\le2\) on every physical row.

Define
\[
Z_1(z)=\prod_{\substack{p\mid C\\v_p(z)=1}}p,
\qquad
Z_2(z)=\prod_{\substack{p\mid C\\v_p(z)=2}}p.
\tag{2.3}
\]
Then the target-prime part of every physical row is exactly
\[
\boxed{
Z_2(z)\mid h\mid Z_1(z)Z_2(z),
}
\tag{2.4}
\]
and, writing \(h=Z_2h_1\) on target support,
\[
\boxed{
 n_C=Z_2(z)\frac{Z_1(z)}{h_1},
\qquad h_1\mid Z_1(z).
}
\tag{2.5}
\]
Thus doubled target primes are forced into both \(h\) and \(n\), while singleton target primes are partitioned between them.

Equivalently, because \(w=z/h=vn\) and \(v\) is \(C\)-coprime,
\[
\boxed{
\widetilde{\mathcal A}^{\rm sh}_{h,\lambda,\tau}(z/h)=0
\quad\text{unless}\quad
v_p(z/h)\le1\text{ for every }p\mid C.
}
\tag{2.6}
\]
This is an exact consequence of the original squarefree physical support, not a positivity estimate.

Immediate zero sector:
\[
\boxed{
\exists p\mid C:\ v_p(z)\ge3
\quad\Longrightarrow\quad
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0.
}
\tag{2.7}
\]

---

## 3. Deep shared target primes are absent on every nonzero state

Take \(p\mid J\). Since \(d\) is squarefree and \(v_p(C)\ge2\), necessarily
\[
v_p(B)=1.
\tag{3.1}
\]
The squarefree-\(g\) parametrization (1.6) forbids \(p\mid h\), while \(p\mid g_h\) through \(d\).

If \(p\mid z\), then physicality puts \(p\) into \(n\), and
\[
v_p(Bz)\ge2,\qquad v_p(C)\ge2.
\]
Hence
\[
v_p(R(z))=v_p(C-Bz)\ge2.
\tag{3.2}
\]
But \(p\) occurs exactly once in squarefree \(g_h\), so
\[
(R(z)/g_h,g_h)>1,
\]
contradicting the primitive mask.

Therefore
\[
\boxed{(z,J)>1\quad\Longrightarrow\quad
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0.}
\tag{3.3}
\]
For \(p\mid J\), not only a doubled state but even a singleton target occurrence is impossible in a nonzero primitive row.

---

## 4. C-only target primes: doubled means forced primitive-g support

Let
\[
Q=\operatorname{rad}(q_0),
\qquad
P_{\rm free}=\prod_{\substack{p\mid C\\p\nmid Bq_0}}p.
\tag{4.1}
\]
For \(p\mid P_\perp\), membership \(p\mid h\) is exactly membership \(p\mid e\).

### 4.1 Doubled C-only primes

Suppose
\[
p\mid P_\perp,\qquad v_p(z)=2.
\tag{4.2}
\]
By (2.4), \(p\mid h\), so
\[
\boxed{p\mid e.}
\tag{4.3}
\]
This is the first strict refinement of G755: such a prime was allowed to appear as an optional divisor of \(K(z)\), but the physical localizer kills the state with \(p\nmid e\).

Two further exact gates follow.

If \(p\mid q_0\), then after dividing by the one copy of \(p\) in \(e\), the character argument \(Bz/(de)\) still contains a factor \(p\). Hence
\[
\chi(-Bz/(de))=0.
\tag{4.4}
\]
So a doubled conductor C-only target prime is impossible.

If instead \(p\nmid q_0\), the primitive mask requires \(v_p(R(z))=1\). Since \(p\nmid B\) and \(v_p(z)=2\),
\[
 v_p(R(z))=
 \begin{cases}
 1,&v_p(C)=1,\\
 \ge2,&v_p(C)\ge2.
 \end{cases}
\tag{4.5}
\]
Thus a doubled C-only target prime survives only when it is nonconductor and occurs to exact exponent one in \(C\).

Define the forced doubled set
\[
\boxed{
D(z)=\prod_{\substack{p\mid C,\ p\nmid Bq_0\\v_p(C)=1,\ v_p(z)=2}}p.
}
\tag{4.6}
\]
Then a necessary exact zero condition is
\[
\boxed{
\prod_{\substack{p\mid P_\perp\\v_p(z)=2}}p=D(z).
}
\tag{4.7}
\]
Failure of (4.7) makes the whole fixed-\(z\) physical coefficient zero.

### 4.2 Singleton C-only primes

Now let \(p\mid P_\perp\) with \(v_p(z)=1\).

If \(p\mid q_0\), the character-unit condition forces \(p\mid e\); otherwise the sole copy of \(p\) remains in \(Bz/(de)\). Thus every conductor C-only singleton is forced into \(e\). This is exactly G755's
\[
 e_q(z)=(z,P_\perp,Q)
\tag{4.8}
\]
on a nonzero physical state.

If \(p\nmid q_0\), there are two physical possibilities:

- \(p\nmid e\), so the singleton prime lies in \(n\);
- \(p\mid e\), so it lies in \(h\), which is allowed exactly when the primitive mask at \(p\) has \(v_p(R(z))=1\).

Hence define the genuinely optional primitive-\(g\) singleton set
\[
\boxed{
T(z)=
\prod_{\substack{p\mid P_{\rm free}\\v_p(z)=1\\v_p(R(z))=1}}p.
}
\tag{4.9}
\]
A nonconductor singleton with \(v_p(R(z))\ge2\) is not a zero sector; it is instead **forced out of \(e\)** and therefore forced into \(n\).

---

## 5. Exact physical primitive-g support

Put
\[
\boxed{e_0(z)=e_q(z)D(z),\qquad g_0(z)=d e_0(z).}
\tag{5.1}
\]
Call \(z\) **physically base-admissible** if all of the following hold:

1. \(v_p(z)\le2\) for every \(p\mid C\);
2. the doubled C-only gate (4.7) holds;
3. the inherited coherent exceptional gate holds at \(g_0\):
   \[
   r_{g_0}:=\frac{q_0}{(q_0,C/g_0)}\in\{1,2\};
   \tag{5.2}
   \]
4. the character argument is a unit:
   \[
   (Bz/g_0,q_0)=1;
   \tag{5.3}
   \]
5. the primitive gcd mask holds:
   \[
   (R(z)/g_0,g_0)=1.
   \tag{5.4}
   \]

The divisibilities in (5.2)--(5.4) are automatic on a surviving row. The deep-shared deletion (3.3) is already contained in (5.4), but it is useful to expose it separately.

Then the exact physical C-only support is
\[
\boxed{
 e=e_0(z)f,\qquad f\mid T(z).
}
\tag{5.5}
\]
If \(z\) is not physically base-admissible, there is no nonzero physical primitive-\(g\) row.

### Proof

For conductor C-only primes, (4.4)/(4.8) force exactly \(e_q(z)\), and doubled conductor primes are zero. For doubled nonconductor C-only primes, (2.4) forces membership in \(e\), while (4.5) leaves precisely \(D(z)\). For singleton nonconductor primes, membership in \(e\) is optional exactly on the set (4.9). Every remaining C-only target prime is forced absent from \(e\). Since these prime classes are disjoint, (5.5) follows prime by prime.

Conversely, if the base state passes (5.2)--(5.4), each \(f\mid T(z)\) only adds singleton nonconductor primes with exact reflected valuation one. It does not alter the exceptional-conductor quotient \(r\), does not create a character zero, and preserves the primitive mask. The physical target valuation rule (2.4) is satisfied because every prime in \(D\) is already forced into \(e_0\), while every prime in \(f\) is singleton.

Thus (5.5) is exact.

### Relation to G755's \(K(z)\)

G755 had
\[
K(z)=\prod_{\substack{p\mid(z,P_{\rm free})\\v_p(R(z))=1}}p.
\tag{5.6}
\]
On a physically admissible state,
\[
\boxed{K(z)=D(z)T(z).}
\tag{5.7}
\]
But physicality requires every \(p\mid D(z)\) to be present in \(e\). Therefore G755's arithmetic family
\[
 e_q(z)f,\qquad f\mid K(z),
\]
contains physical zero-extended states in which a doubled target prime in \(D\) is omitted. After deleting them, the true primitive-\(g\) binary cube is only
\[
\boxed{f\mid T(z).}
\tag{5.8}
\]
The number of physical primitive-\(g\) states before the shared-simple \(a\)-choice is therefore
\[
\boxed{2^{\omega(T(z))}=\tau(T(z)),}
\tag{5.9}
\]
not \(\tau(K(z))\).

---

## 6. Shared-simple target primes: forced doubles and singleton cube

For \(p\mid S\), the primitive gcd \(g_h=d e\) contains \(p\) regardless of whether \(p\mid a\). Thus the shared-simple variable affects the physical split but not the bare arithmetic scalar identified by G755.

Define
\[
\boxed{
A_1(z)=\prod_{\substack{p\mid S\\v_p(z)=1}}p,
\qquad
A_2(z)=\prod_{\substack{p\mid S\\v_p(z)=2}}p.
}
\tag{6.1}
\]
By (2.4), every doubled shared-simple prime must lie in \(h\), hence in \(a\), while each singleton shared-simple prime may lie either in \(h\) or in \(n\). Therefore
\[
\boxed{
 a=A_2(z)b,\qquad b\mid A_1(z).
}
\tag{6.2}
\]

A useful exact conductor zero follows from (5.3). G755's global gate already requires \((B/d,q_0)=1\). Therefore for any \(p\mid d\cap q_0\), the copy of \(p\) in \(B\) is removed by \(d\), and any remaining \(p\mid z\) would make \(Bz/g_0\) nonunit. Hence
\[
\boxed{
(z,\operatorname{rad}(d,q_0))>1
\quad\Longrightarrow\quad
\mathcal C^{\rm sh}_{\lambda,\tau}(z)=0.
}
\tag{6.3}
\]
This includes all singleton or doubled shared-conductor target sectors.

---

## 7. Smaller exact physical coefficient

On a physically base-admissible \(z\), put
\[
H_0(z)=e_0(z)A_2(z),
\qquad
\alpha(f)=\mu(f)\chi(f)f^{1-\beta_0}.
\tag{7.1}
\]
Every \(f\mid T(z)\) is coprime to \(q_0\). As in G755,
\[
\chi\!\left(-\frac{Bz}{g_0f}\right)
=\chi\!\left(-\frac{Bz}{g_0}\right)\chi(f).
\tag{7.2}
\]
The shared-simple factor \(b\mid A_1\) changes neither \(g\) nor the combined character scalar.

Thus the full fixed-\(z\) coefficient has the exact form
\[
\boxed{
\begin{aligned}
\mathcal C^{\rm sh}_{\lambda,\tau}(z)
={}&1_{\rm phys\text{-}base}(z)
\lambda(z)\sigma(r_{g_0})\mu(g_0)g_0^{1-\beta_0}
\chi\!\left(-\frac{Bz}{g_0}\right)\\
&\times
\sum_{f\mid T(z)}\mu(f)\chi(f)f^{1-\beta_0}
\sum_{b\mid A_1(z)}
\widetilde{\mathcal A}^{\rm sh}_{H_0fb,\lambda,\tau}
\!\left(\frac{z}{H_0fb}\right).
\end{aligned}}
\tag{7.3}
\]
Every inherited short-\(v\), factor/product/ratio, affine, frequency and one-count selector remains inside the zero-extended physical amplitude.

Equation (7.3) is strictly smaller than G755's exact arithmetic \(f\mid K(z)\) functional whenever \(D(z)>1\): all doubled free target primes have become fixed coordinates, not divisor-cube dimensions.

It is also exact at the shared-simple level: all doubled shared-simple primes are fixed in \(A_2\), and only singleton primes remain in the \(b\)-cube.

---

## 8. Walsh normal form

Let
\[
\Omega=\{p:p\mid T(z)\},
\qquad
\Sigma=\{p:p\mid A_1(z)\}.
\tag{8.1}
\]
Identify divisors \(f\mid T\) and \(b\mid A_1\) with subsets \(x\subseteq\Omega\), \(y\subseteq\Sigma\). Define the full physical localizer array
\[
\mathscr A(x,y)=
\widetilde{\mathcal A}^{\rm sh}_{H_0f_xb_y,\lambda,\tau}
\!\left(\frac{z}{H_0f_xb_y}\right).
\tag{8.2}
\]
For \(p\in\Omega\), put
\[
\boxed{\alpha_p=\mu(p)\chi(p)p^{1-\beta_0}=-\chi(p)p^{1-\beta_0}.}
\tag{8.3}
\]
Then the inner physical sum in (7.3) is
\[
\mathscr S(z)=
\sum_{x\subseteq\Omega}\sum_{y\subseteq\Sigma}
\left(\prod_{p\in x}\alpha_p\right)\mathscr A(x,y).
\tag{8.4}
\]

Use the normalized Walsh transform
\[
\widehat{\mathscr A}(U,V)
=2^{-|\Omega|-|\Sigma|}
\sum_{x,y}
(-1)^{|U\cap x|+|V\cap y|}\mathscr A(x,y).
\tag{8.5}
\]
Fourier inversion gives the exact product normal form
\[
\begin{aligned}
\mathscr S(z)
={}&\sum_{U\subseteq\Omega}\sum_{V\subseteq\Sigma}
\widehat{\mathscr A}(U,V)
\prod_{p\in\Omega}
\left(1+(-1)^{1_{p\in U}}\alpha_p\right)\\
&\hspace{35mm}\times
\prod_{p\in\Sigma}
\left(1+(-1)^{1_{p\in V}}\right).
\end{aligned}
\tag{8.6}
\]
The second product is zero unless \(V=\varnothing\). Therefore
\[
\boxed{
\mathscr S(z)
=2^{|\Sigma|}
\sum_{U\subseteq\Omega}
\widehat{\mathscr A}(U,\varnothing)
\prod_{p\in\Omega}
\left(1+(-1)^{1_{p\in U}}\alpha_p\right).
}
\tag{8.7}
\]

### Exact Walsh zero sectors

Equation (8.6) proves
\[
\boxed{
V\neq\varnothing
\quad\Longrightarrow\quad
\text{that shared-singleton Walsh mode contributes exactly }0.
}
\tag{8.8}
\]
This is the precise version of G755's statement that the bare arithmetic scalar is constant across the shared-prime \(a\)-cube. Only the Walsh-zero mode in every shared-singleton direction is visible to the arithmetic coefficient.

By contrast, for \(p\in\Omega\) one has \(p\nmid q_0\), hence \(\chi(p)=\pm1\), and the exceptional zero satisfies \(0<\beta_0<1\). Thus
\[
|\alpha_p|=p^{1-\beta_0}>1,
\]
so neither
\[
1+\alpha_p\quad\text{nor}\quad1-\alpha_p
\]
vanishes. Therefore
\[
\boxed{\text{the optional primitive-}g\text{ singleton cube }T(z)
\text{ has no free exact Walsh-zero direction.}}
\tag{8.9}
\]
Any future cancellation must use actual structure of the physical amplitudes \(\mathscr A(x,y)\), not a missing arithmetic Walsh mode.

---

## 9. Primewise sector table

For a target prime \(p\mid C\), write \(k=v_p(z)\).

| prime class | \(k=0\) | \(k=1\) | \(k=2\) | \(k\ge3\) |
|---|---|---|---|---|
| \(p\mid J\) deep shared | allowed subject to base mask | **zero** by primitive mask | **zero** | **zero** |
| \(p\mid S\), nonconductor | \(a_p=0\) | \(a_p\) optional | \(a_p=1\) forced | **zero** |
| \(p\mid S\cap q_0\) | base-dependent | **zero** by character unit | **zero** | **zero** |
| \(p\mid P_\perp\cap q_0\) | \(e_p=0\) | \(e_p=1\) forced, subject to base primitive/coherence | **zero** | **zero** |
| \(p\mid P_{\rm free}\), \(v_p(C)=1\) | \(e_p=0\) | optional iff \(v_p(R)=1\), otherwise forced out | \(e_p=1\) forced | **zero** |
| \(p\mid P_{\rm free}\), \(v_p(C)\ge2\) | \(e_p=0\) | optional; here \(v_p(R)=1\) automatically | **zero** | **zero** |

The table records only the target-prime physical/arithmetic support. Other inherited physical selectors can delete additional rows and are retained by zero extension.

---

## 10. Diagnostic verification

`outputs/G832/check_g832.py` independently enumerates small \((B,C,q_0,z)\) states. For every squarefree \(d=(B,C)\), it compares:

1. the direct G755 arithmetic \((e,a)\) support, intersected with the exact physical condition \(v_p(z/(ea))\le1\) for all \(p\mid C\);
2. the predicted factorization
   \[
   e=e_0f,\ f\mid T,
   \qquad
   a=A_2b,\ b\mid A_1.
   \]

It also verifies (8.6) against direct summation for arbitrary complex stand-in physical amplitudes.

Final output:

```text
support factorization PASS 272016 cases 30808 nonempty
Walsh normal form PASS 300 trials
G832 STRICT-BLIND DIAGNOSTIC PASS
```

The finite computation is diagnostic only; Sections 2--8 are the proof.

---

## 11. Claim classification

| claim | status |
|---|---|
| target-prime physical valuation \(v_p(z)\in\{0,1,2\}\) | **proved_lemma** |
| doubled target primes are forced into \(h,n\) | **proved_lemma** |
| \((z,J)>1\) deletes the primitive row | **proved_lemma** |
| doubled C-only conductor prime is zero | **proved_lemma** |
| doubled C-only nonconductor prime survives only if \(v_p(C)=1\) and is then forced into \(e\) | **proved_lemma** |
| conductor C-only singleton is forced into \(e_q\) | **proved_lemma** |
| optional primitive-\(g\) cube is exactly singleton \(f\mid T(z)\) | **proved_lemma** |
| shared-simple doubled set \(A_2\) is forced; only \(A_1\) is binary | **proved_lemma** |
| exact coefficient (7.3) | **proved_lemma / theorem-interface identity** |
| Walsh normal form (8.6)--(8.7) | **proved_lemma** |
| nonzero shared-singleton Walsh modes vanish | **proved_lemma** |
| primitive-\(g\) singleton Walsh factors have a free exact zero | **refuted** |
| arbitrary-log short exceptional deletion | **open** |
| H4 | **open** |
| binary Goldbach | **open** |

---

## 12. Source ledger before freeze

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
2bcad68a4169d149a10f3ca2703aea817c058499498b686781fae42af1d1a18b  tasks/G832.md
19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e  outputs/G755/RESULT.md
336de54b4d7e5fa60b36a7977096a34e2740c675100290698f8e9fbd1a1149a0  outputs/G705/RESULT.md
97f09eb3d5cce196cd74c1b369749e1ffef5274d74b5e01a6bbeebed2e0beb9f  outputs/G832/check_g832.py
1ecfb06713d218641899e7ac736cf316e7372226d2dab930e00c17c2f2abd853  outputs/G832/check_g832.txt
```

The G755 and G705 hashes were checked against their frozen `RESULT.sha256` files before use. No new literature theorem is invoked in G832, so no new external primary-source dependency is introduced.

---

## Parent-facing promotion statement

> **G832 strict-blind physical refinement of G755.** On the physical short exceptional packet, \(z=hvn\) with \((v,C)=1\) and squarefree \(h,v,n\), so every target prime satisfies \(v_p(z)=1_{p\mid h}+1_{p\mid n}\le2\). Doubled target primes are forced into both \(h\) and \(n\); only singleton target primes can support an \(h/n\) binary choice. Intersecting this with G755's \(h=ea\), \(g=de\) support gives the exact physical primitive-\(g\) factorization \(e=e_q(z)D(z)f\) with \(f\mid T(z)\), where \(D\) consists of doubled nonconductor C-only primes with \(v_p(C)=1\), and \(T\) consists only of singleton nonconductor C-only primes with \(v_p(R(z))=1\). Doubled C-only conductor primes and doubled C-only primes with \(p^2\mid C\) are exact zero sectors. Deep shared primes \(J=\prod_{p\mid(B,C),v_p(C)\ge2}p\) satisfy \((z,J)=1\) on every nonzero primitive row. The shared-simple factor is \(a=A_2b\), \(b\mid A_1\), with doubled primes forced and singleton primes optional. The resulting exact Walsh transform kills every nonzero shared-singleton Walsh mode, but no primitive-\(g\) singleton Walsh multiplier vanishes. This is a strict support reduction, not an arbitrary-log bound. H4 and Goldbach remain open.

\[
\boxed{\text{H4 OPEN; Goldbach OPEN.}}
\]
