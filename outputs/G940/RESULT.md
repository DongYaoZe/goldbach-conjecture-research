# G940 RESULT — Burgess deletion of the matched short-k exceptional corridor

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N`  
Durable logical session: `s_7ee035c09895f37e2f44003c`

## Verdict

\[
\boxed{
\textbf{POSITIVE ARBITRARY-LOG SHORT-}k\textbf{ DELETION DOWN TO }q_*^{1/4+\eta}
\textbf{ FOR EVERY FIXED }\eta>0.
}
\]

The repaired G939/G880 matched-long residue has a genuine physical primitive-character sum in the factor variable `k`.  G880 used a weighted Pólya--Vinogradov argument and deleted the cells with

\[
K\ge \sqrt{q_*}(1+\log q_*)L^{B_A},
\qquad L:=\log N.
\]

G940 proves that this is not the sharp source-legal character-sum threshold.  Let `chi_*` be the synchronized primitive real exceptional character of conductor `q_*`, and let `0<eta<1/4` be fixed.  On every G939 matched actual-conductor corridor cell with physical dyadic factor length `k\asymp K`, G940 proves

\[
\boxed{
K\ge q_*^{1/4+\eta}
\quad\Longrightarrow\quad
\mathfrak T_{\mathrm{matched},K}^{*}
=O_{A,\eta}(XYL^{-A})
\quad\text{for every fixed }A>0.
}
\tag{940.1}
\]

No target average is used.

The proof has four ingredients.

1. **The G939 derivative-to-`k` reconstruction is used only after its Fourier chronology repair.**  The full-line residue is the literal physical smooth `k` cell, and the live sign `chi_*(k)` is exposed before positivity.
2. **A primitive real character has almost cube-free conductor.**  Exactly
   \[
   q_*=q_2q_o,\qquad q_2\in\{1,4,8\},\qquad q_o\text{ odd squarefree},
   \tag{940.2}
   \]
   and `chi_*=chi_2 chi_o` with `chi_o` primitive modulo `q_o`.
3. **Split only the bounded 2-adic residue classes.**  Each nonzero class converts the `k` sum into an ordinary consecutive-interval character sum for `chi_o`; no moving-modulus or polynomial-character theorem is required.  Heath-Brown's primary Burgess theorem for cube-free moduli then gives a fixed conductor-power saving
   \[
   q_*^{-\delta_\eta},\qquad \delta_\eta>0,
   \tag{940.3}
   \]
   uniformly through the literal smooth physical weight.
4. **The exceptional conductor is super-polylogarithmic.**  Frozen G882's scale attachment, rechecked directly against the primary Klurman--Mangerel--Teräväinen source, gives
   \[
   \boxed{q_*\gg_{A,C}L^C\quad\text{for every fixed }C.}
   \tag{940.4}
   \]
   Hence any fixed `q_*^{-delta_eta}` pays every fixed power of `L` required by G879/G939 target-sharing, localizer, `tau`, and one-count restoration.

Thus the short-`k` frontier is compressed from a square-root threshold to the Burgess quarter-power threshold.  For every fixed `eta>0`, only

\[
\boxed{K<q_*^{1/4+\eta}}
\tag{940.5}

remains unresolved inside the matched actual-conductor residue corridor.

The endpoint `1/4` is not claimed uniformly: `eta` is fixed before `N` tends to infinity.  G940 does not prove cancellation for singleton/few-state `k` cells, does not close the matched short-`v` branch, and does not treat the high-actual-conductor branch outside G939's legal residue corridor.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified starting point: the repaired full-line matched residue

G940 uses frozen G939, not the uncorrected chronology of G880.  On the matched actual-conductor corridor, after G939 proves that the central and far `tau` bands of the **residue itself** are arbitrary-logarithmically negligible, the corrected residue is

\[
\begin{aligned}
\mathfrak T_{\lambda}^{*,\mathrm{corr}}
={}&
\frac{q_*}{\varphi(q_*)}
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)^3}
\sum_{h:r_h^*\in\{1,2\}}
\sigma(r_h^*)\mu(t_h)
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)\\
&\times\iint
v^{\beta_*-1}x^{\beta_*-1}M_h(v,x)^{\beta_*-1}\\
&\qquad\times
\sum_{k\ge1}
\chi_*(k)(\log k)k^{-\beta_*}
F_{\lambda,h,v,x}\!\left(
\log\frac{k^2}{g_hM_h(v,x)}
\right)
\,dx\,dv,
\end{aligned}
\tag{940.6}
\]

up to `O_A(XYL^{-A})` after requesting sufficient fixed logarithmic accuracy.  Here

\[
u=hv,\qquad
g_h=h t_h,\qquad
t_h=(B,C/h),
\]
\[
a_h=B/t_h,\qquad
c_h=C/(h t_h),\qquad
M_h(v,x)=c_h-a_hvx,
\tag{940.7}
\]

and exactly

\[
\boxed{g_hM_h(v,x)=C-Bhvx.}
\tag{940.8}
\]

The full-line Fourier profile `F` is the actual smooth physical factor-cell profile.  If

\[
kE_{\rm phys}=g_hM_h,
\]
then

\[
\boxed{
\log\frac{k^2}{g_hM_h}
=\log\frac{k}{E_{\rm phys}}.
}
\tag{940.9}
\]

Therefore a legal dyadic factor cell really has `k\asymp K`; G940 does not apply Burgess to a merely band-limited artificial coordinate.

The exact squarefree physical sign chronology is

\[
\boxed{\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).}
\tag{940.10}
\]

The factor-side Möbius sign used to create the exceptional denominator pole is not available again.  The new cancellation used below is solely the still-visible primitive-character sign `chi_*(k)` from the shifted numerator derivative.  Once Burgess/partial summation is applied to it, G940 never reuses that character sign.

**Classification:** frozen G939/G595/G716 input plus exact notation.

---

## 2. Primitive-g and matched-conductor support retained literally

The pre-residue primitive projector algebra from frozen G595 is

\[
\mathcal P_q^{(\tau)}(gM)
=
1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\tag{940.11}
\]

Thus every nonzero primitive row has squarefree physical gcd `g=g_h` and

\[
(M_h,g_h)=1.
\tag{940.12}
\]

Frozen G716 gives on the synchronized matched branch

\[
\boxed{
r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}
\iff
\frac{q_*}{(q_*,2)}\mid c_h.
}
\tag{940.13}
\]

The exact affine exceptional-character eigenrelation is

\[
\boxed{
\chi_*(c_h-a_hvn)
=
\sigma(r_h^*)\chi_*(-a_h)\chi_*(v)\chi_*(n).
}
\tag{940.14}
\]

All gcd masks, endpoint restrictions, factor/product/ratio localizers, target-sharing selectors, and one-count data remain inside the zero-extended physical coefficient in (940.6).

G940 does **not** transport the finer fixed-`z` singleton-Walsh formulas of G755/G783/G832 from the finite short-`v` branch into the long-`v` third-residue corridor.  Those results were inspected as scope checks only.  The positive G940 proof uses only the primitive-g facts (940.11)--(940.14), which are valid on the present matched residue ancestry.

This matters because no support restriction is silently converted into extra character averaging.

**Classification:** frozen exact project inputs; no new positivity.

---

## 3. Elementary conductor lemma for a primitive real character

### Lemma G940-A

Let `chi` be a primitive real nonprincipal Dirichlet character of conductor `q`.  Then

\[
\boxed{q=q_2q_o,\qquad q_2\in\{1,4,8\},\qquad q_o\text{ odd squarefree}.}
\tag{940.15}
\]

Moreover, under CRT,

\[
\chi=\chi_2\chi_o,
\]
where `chi_o` is primitive modulo `q_o`.

### Proof

Factor `q` into prime powers.  Global primitiveness means that every nontrivial local component has its full prime-power conductor.

For an odd prime power `p^a`, the kernel of

\[
(\mathbb Z/p^a\mathbb Z)^\times
\longrightarrow
(\mathbb Z/p\mathbb Z)^\times
\]

has order `p^{a-1}`, which is odd.  A real character has image in `{+1,-1}` on units, so its restriction to an odd-order group is trivial.  Hence every real character modulo `p^a` factors through modulus `p`.  A primitive local real character therefore forces `a=1`.

For `2^a` with `a>=4`, the kernel of reduction to modulus `8` is the subgroup of units congruent to `1 mod 8`.  This subgroup is exactly the subgroup of squares modulo `2^a`: every odd square is `1 mod 8`, and both sets have `2^{a-3}` elements.  A real character is trivial on squares, since `chi(y^2)=chi(y)^2=1`.  Hence every real character modulo `2^a` factors through modulus `8`.  Therefore a primitive 2-primary real conductor is at most `8`.  There is no nonprincipal primitive character of conductor `2`, leaving `q_2 in {1,4,8}`.

CRT now gives (940.15) and the primitive odd component `chi_o`.

**Classification:** `proved_lemma`, elementary finite-group/conductor algebra.

---

## 4. Bounded 2-adic splitting turns the physical k-sum into ordinary cube-free Burgess sums

Write

\[
q_*=q_2q_o
\]

as in G940-A.  Since the synchronized exceptional conductor is super-polylogarithmic by Section 7, `q_o>1` for all sufficiently large `N`.

Consider one literal smooth dyadic `k\asymp K` cell in (940.6), fixing all external variables.  Put

\[
A(k):=(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right),
\qquad m=g_hM_h(v,x).
\tag{940.16}
\]

G609/G939 give the normalized variation bound

\[
\boxed{
\|A\|_\infty+\int|A'(t)|dt
\ll
K^{-\beta_*}(1+\log K)L^{C_F}
}
\tag{940.17}
\]

for one fixed exponent `C_F`, uniformly in every legal external state.  A standard fixed `O(1)` subdivision handles any bounded union of physical support intervals.

Split the integers `k` by residues `a mod q_2`.  Nonunit classes have `chi_2(k)=0`.  On a unit class

\[
k=a+q_2j,
\]
`chi_2(k)=chi_2(a)` is constant.  Let `\bar q_2` be the inverse of `q_2 mod q_o`.  Multiplicativity gives exactly

\[
\chi_o(a+q_2j)
=
\chi_o(q_2)\,
\chi_o(j+a\bar q_2).
\tag{940.18}
\]

Thus, after at most eight residue classes, the live `k` sign is an ordinary shifted consecutive-interval character `chi_o` modulo the **odd squarefree** modulus `q_o`.  The transformed weight is `A(a+q_2j)`, and its variation in `j` satisfies

\[
\sup|A(a+q_2j)|+
\int\left|\frac d{dj}A(a+q_2j)\right|dj
\le
\|A\|_\infty+\int|A'(t)|dt.
\tag{940.19}
\]

No factor of `q_2` is lost in the variation after changing variables.

**Classification:** `proved_lemma` / exact bounded-conductor reduction.

---

## 5. Primary Burgess theorem and the quarter-power gain

G940 directly reads D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2.

For a primitive character modulo `q`, positive integer `r`, and `H<=q`, Heath-Brown's theorem gives, for `J=1`,

\[
\max_{h\le H}|S(N;h)|^{3r}
\ll_{\varepsilon,r}
H^{3r-3}q^{3/4+3/(4r)+\varepsilon},
\tag{940.20}
\]

provided, in particular, that `q` is cube-free and

\[
H\ge q^{1/(2r)+\varepsilon}.
\tag{940.21}
\]

Taking the `3r`-th root gives the maximal-prefix Burgess estimate

\[
\boxed{
\max_{h\le H}|S(N;h)|
\ll_{\varepsilon,r}
H^{1-1/r}
q^{(r+1)/(4r^2)+\varepsilon/(3r)}.
}
\tag{940.22}
\]

The maximal form is exactly what weighted Abel summation needs; no assertion about tiny prefixes is inserted by hand.  Here the symbol `\varepsilon` is the parameter in Heath-Brown's displayed `3r`-moment theorem.  Its moment bound carries `q^{\varepsilon}`; after specializing to `J=1` and taking the `3r`-th root, the ordinary character-sum exponent is therefore `\varepsilon/(3r)` as displayed in (940.22).  This normalization is important and is not the same convention as writing the standard Burgess estimate directly with a terminal `q^{\varepsilon}` factor.

Fix now

\[
0<\eta<1/4,
\]
and choose an integer

\[
r\ge \max\{3,\lceil1/\eta\rceil\},
\qquad
\varepsilon_B:=\eta/4.
\tag{940.23}
\]

On one nonzero 2-adic residue class the interval length `H` satisfies `H\asymp K/q_2`.  If

\[
K\ge q_*^{1/4+\eta},
\tag{940.24}
\]
then, for sufficiently large `q_*`,

\[
H\ge q_o^{1/(2r)+\varepsilon_B},
\tag{940.25}
\]

because

\[
\frac1{2r}+\frac\eta4
\le \frac{3\eta}{4}
<\frac14+\eta.
\]

Inside the G939 short-`k` complement one also has `K=q_*^{1/2+o(1)}<q_o` for sufficiently large `N`, since `q_o>=q_*/8`; hence the source condition `H<=q_o` is harmless.  Cells outside this range are already covered by G939's longer-`k` theorem.

Divide (940.22) by the trivial interval length.  Using `H\asymp K` up to the bounded factor `q_2<=8`, (940.24), and `q_o<=q_*`, the relative exponent is

\[
\begin{aligned}
&-\frac{1/4+\eta}{r}
+\frac{r+1}{4r^2}
+\frac{\varepsilon_B}{3r}\\
&= -\frac\eta r+\frac1{4r^2}+\frac\eta{12r}\\
&\le -\frac\eta r+\frac\eta{4r}+\frac\eta{12r}
= -\frac{2\eta}{3r}.
\end{aligned}
\tag{940.26}
\]

Therefore, defining

\[
\boxed{\delta_\eta:=\frac{2\eta}{3r}>0,}
\tag{940.27}
\]
we obtain uniformly in the interval start

\[
\boxed{
\frac1H\max_{h\le H}
\left|\sum_{j_0<j\le j_0+h}\chi_o(j)\right|
\ll_\eta q_*^{-\delta_\eta}.
}
\tag{940.28}
\]

The harmless comparison `q_o>=q_*/8` changes only the implied constant.

### Current-source audit

The live arXiv record was checked on 2026-09-01.  It lists v2, last revised 8 May 2012, as the current version; no withdrawal or later corrected version is shown.  The locally preserved v2 PDF has SHA-256

`6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`.

**Classification:** `literature` for (940.20)--(940.22), with the exponent attachment (940.23)--(940.28) a `proved_lemma`.

---

## 6. Weighted physical k theorem

Apply Abel summation to each of the at most eight residue classes in Section 4.  Equations (940.17), (940.19), and the maximal Burgess bound (940.28) give

\[
\boxed{
\begin{aligned}
&\left|
\sum_{k\asymp K}
\chi_*(k)(\log k)k^{-\beta_*}
F\!\left(\log\frac{k^2}{m}\right)
\right|\\
&\qquad\ll_\eta
q_*^{-\delta_\eta}
K^{1-\beta_*}(1+\log K)L^{C_F}.
\end{aligned}
}
\tag{940.29}
\]

The same-seminorm absolute envelope is

\[
\ll
K^{1-\beta_*}(1+\log K)L^{C_F}.
\tag{940.30}
\]

Thus (940.29) is a **genuine fixed conductor-power cancellation factor**

\[
\boxed{q_*^{-\delta_\eta}}
\tag{940.31}
\]

on every legal physical cell with `K>=q_*^{1/4+eta}`.

Chronology is legal: `chi_*(k)` is used before the absolute value in Abel/Burgess; after (940.29), the proof restores all other families positively and takes no further cancellation credit from `chi_*(k)`.

**Classification:** new `proved component estimate`, literature-dependent only through Heath-Brown/Burgess.

---

## 7. Why a q-power saving becomes arbitrary-logarithmic at the exceptional conductor

Frozen G882 proves, after attaching the synchronized H4 exceptional depth to the primary Klurman--Mangerel--Teräväinen exceptional-modulus argument, that

\[
\boxed{
q_*\gg_{A,C}L^C
\quad\text{for every fixed }C.
}
\tag{940.32}
\]

G940 directly re-read the relevant primary source line.  In the proof of their Möbius corollary, Klurman--Mangerel--Teräväinen state that for moduli

\[
m\le X^{\varepsilon^{200}}
\]
carrying a real zero deeper than

\[
1-c_0/\log(X^{\varepsilon^{200}}),
\]
Landau--Page plus Siegel implies that all such moduli are multiples of one

\[
q_0\gg (\log X)^B
\]
for any prescribed fixed exponent `B` in that application.  G882 chooses an auxiliary source scale with

\[
\log X_\dagger\asymp_A \sqrt L
\]
and uses the synchronized bounds

\[
1-\beta_*\ll_A L^{-73/100},
\qquad
\log q_*\ll_A L^{1/2}
\]
to place `q_*` itself inside that exceptional-modulus set.  Hence (940.32).

The local primary source copy is

`outputs/G940/sources/kmt_mainthms.tex`, SHA-256  
`48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

The current publication page was rechecked on 2026-09-01: *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), 366--446, DOI `10.1112/plms.12546`, remains a published research article; no correction/withdrawal affecting the used statement was found.

The constant in (940.32) is ineffective, as expected from Siegel's theorem.  Effectivity is not required for an asymptotic fixed-log component deletion.

Now fix the requested final accuracy `A` and the already-fixed `eta`.  G879/G939 show that after the row estimate, restoration of the target-sharing `h` family, material `tau`, tensor/localizer labels, parity/mask data, one-count structure, and residue-band repair costs only

\[
L^{C_{\rm rest}(A,\eta)}
\tag{940.33}
\]
for one finite fixed exponent.  In particular the dangerous `h` family is restored with its actual reciprocal row length rather than `tau(C)`.

Choose `C` in (940.32) so large that

\[
C\delta_\eta>A+C_{\rm rest}(A,\eta)+2.
\]

Then

\[
q_*^{-\delta_\eta}L^{C_{\rm rest}(A,\eta)}
\ll_{A,\eta}L^{-A-2}.
\tag{940.34}
\]

Summing the fixed number/logarithmic family of physical cells proves (940.1).

**Classification:** `proved aggregate component theorem` from frozen restoration + primary-source conductor lower bound + Burgess.

---

## 8. The new deleted corridor is genuinely below G939's square-root threshold

For every fixed

\[
0<\eta<1/4,
\]
one has

\[
q_*^{1/4+\eta}<q_*^{1/2}.
\]

Therefore the interval

\[
\boxed{
q_*^{1/4+\eta}
\le K
<\sqrt{q_*}(1+\log q_*)L^{B_A}
}
\tag{940.35}
\]

is a strict new theorem range whenever a physical cell populates it.  G939 only reached the upper threshold by Pólya--Vinogradov; G940 deletes the entire intermediate region by a genuine Burgess conductor-power gain.

The theorem does not assert that every fixed target necessarily has positive mass in every such `K` scale.  It says that **all legal matched-corridor cells which do occur in this range are arbitrary-log negligible**.

Because `eta` may be any fixed positive number, the parent may make the surviving exponent arbitrarily close to `1/4` from above.  It is not legal to replace this quantifier by a moving `eta(N)->0` without re-auditing constants.

---

## 9. Why primitive-g support and one-count do not delete the sub-quarter endpoint by themselves

After the Burgess deletion, the surviving matched-corridor object is (940.6) restricted to

\[
K<q_*^{1/4+\eta}.
\tag{940.36}
\]

The exact support (940.11)--(940.14) is strong but does not create a second independent cancellation sign in `k`:

- `g_h` is squarefree and `(M_h,g_h)=1`;
- the matched exceptional conductor is locked to `c_h` up to the factor `2`;
- all physical selectors remain deterministic functions of the same target-sharing tuple;
- the one-count rule prevents treating the same physical tuple as an independent ensemble;
- the factor-side Möbius sign has already been consumed in the exceptional projector pole;
- `chi_*(k)` is the only live one-dimensional factor sign exposed by derivative inversion.

When the physical `k` cell contains only a few integers, ordinary character orthogonality cannot guarantee any uniform saving.  The maintained H4 geometry contains no theorem forcing every residual `K` to exceed the Burgess threshold.  Hence G940 does not claim an algebraic zero or an arbitrary-log estimate below (940.36).

The exact successor target is therefore:

> **Sub-quarter matched-residue theorem.**  For one fixed adversarial target and the complete coefficient in (940.6), prove an arbitrary-log estimate on `K<q_*^{1/4+eta}` by exploiting correlation of `k` with the target-sharing `(h,v,x)` coefficient, rather than a scalar one-dimensional character interval estimate.

Possible successful mechanisms would have to use genuinely joint physical information (for example an exact bilinear factor/target transform or a correlated average which preserves the fixed target and one-count), not reuse the spent Möbius sign and not average over Goldbach targets.

**Classification:** sharp current obstruction / open theorem target.

---

## 10. Relation to the separate short-v primitive-g work

G881 independently deletes a deep short-`v` collar using the reciprocal target-divisor tail.  G755/G783/G832 further compress the finite short-`v` primitive-g support to forced conductor/doubled-prime coordinates plus a singleton cube.

G940 is orthogonal to that result.  It acts on the **matched-long residue corridor after the third residue is legally extracted**, but with the physical factor `k` short relative to the old Pólya--Vinogradov threshold.  It therefore does not claim to delete G881's middle/upper short-`v` survivor.

The two directions may be integrated later only with their exact scope masks retained.

---

## 11. Finite diagnostics

`outputs/G940/CHECKER.py` is Python-standard-library only.  It checks:

1. the exact bounded 2-adic residue-class linearization (940.18) on 825 finite cases;
2. the exponent ledger (940.23)--(940.27) for five representative `eta` values;
3. the elementary 2-adic fact that the units `1 mod 8` are exactly the squares modulo `2^a` for `4<=a<=12`.

Recorded output:

```text
G940 DIAGNOSTIC CHECK PASS
two_adic_residue_split_checks 825
burgess_exponent_ledger_checks 5
two_adic_square_subgroup_checks 9
finite checks are diagnostic only
```

An initial diagnostic implementation compared omitted nonunit 2-adic classes as if their zero character values were nonzero terms; that checker assertion failed, the bookkeeping bug was identified, and the checker was corrected to compare the actual nonzero character support.  No mathematical formula changed.

Finite checks are diagnostic only; Sections 3--7 contain the proof.

---

## 12. Dependency gate and provenance

Frozen/hash-valid project inputs used positively:

```text
b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc  outputs/G879/RESULT.md
832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364  outputs/G939/RESULT.md
d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311  outputs/G882/RESULT.md
bdbcca9064dca723e191b39efb13fd87ea03e93ec53d4ed8dbcc9146a3525e06  outputs/G595/RESULT.md
40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364  outputs/G609/RESULT.md
c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371  outputs/G716/RESULT.md
```

G755/G783/G832 were also hash-validated and read for scope comparison, but their finer short-`v` fixed-`z` support formulas are not positive premises of the G940 Burgess theorem.

G830 still lacks a frozen `RESULT.sha256` and remains non-read-only; it is not used positively.

Protocol/task hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
76beb76340ce4e254f914cd48a3d0f938c62d8041f7fb2b254934b01ff607089  tasks/G940.md
```

Primary sources preserved under `outputs/G940/sources/`:

```text
6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f  heath_brown_1203.5219v2.pdf
fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d  heath_brown_1203.5219v2.txt
48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6  kmt_mainthms.tex
```

Diagnostic hashes before final RESULT freeze:

```text
792a1140f1698ae223da6a7e06625cf82d71dcda65a2d522b28530f2240659d0  CHECKER.py
5f529af1bd471baee47000d4b31ccfbf78b78ef459dda5ae56e0929e8f4870fc  checker.txt
```

No target averaging is used.  No Lean/lake command is used.  No push is performed.

---

## 13. Claim-status ledger

| Claim | G940 status |
|---|---|
| repaired full-line derivative-to-physical-k residue | **frozen G939 input** |
| physical sign chronology / primitive collapse | **frozen exact input** |
| matched conductor lock `q_*/(q_*,c_h) in {1,2}` | **frozen exact input** |
| primitive real conductor `q_*=q_2 q_o`, `q_2<=8`, `q_o` squarefree | **PROVED LEMMA** |
| bounded 2-adic split converts `chi_*(k)` to ordinary `chi_o` interval sums | **PROVED EXACT** |
| Heath-Brown/Burgess maximal character estimate | **PRIMARY-SOURCE LITERATURE INPUT** |
| `K>=q_*^(1/4+eta)` gives `q_*^{-delta_eta}` relative saving | **PROVED COMPONENT ESTIMATE** |
| exceptional conductor is super-polylogarithmic in `log N` | **frozen G882 + direct primary-source recheck** |
| `q_*^{-delta_eta}` pays all fixed-log physical restoration | **PROVED** |
| complete matched-corridor cells with `K>=q_*^(1/4+eta)` arbitrary-log negligible | **NEW PROVED COMPONENT THEOREM** |
| exact `eta=0` quarter-power endpoint | **NOT CLAIMED** |
| `K<q_*^(1/4+eta)` residue arbitrary-log negligible | **OPEN** |
| middle/upper short-v branch | **OPEN / separate** |
| high-actual-conductor matched-long branch | **OPEN / separate** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing theorem

> **G940 matched short-k Burgess theorem.**  Work at one fixed adversarial sufficiently large even target `N` on the frozen G939 matched actual-conductor residue corridor.  After G939's residue-band repair, keep the literal physical factor cell `k\asymp K` and its live primitive exceptional-character sign `chi_*(k)` before positivity.  A primitive real conductor factors as `q_*=q_2 q_o` with `q_2 in {1,4,8}` and odd squarefree `q_o`; splitting the at most eight 2-adic residue classes converts the physical `k` sum to ordinary consecutive-interval sums of the primitive character `chi_o mod q_o`.  For every fixed `eta in (0,1/4)`, choose fixed `r>=max(3,ceil(1/eta))` and apply Heath-Brown's current v2 Burgess theorem on the cube-free modulus.  If `K>=q_*^(1/4+eta)`, weighted Abel summation gives a relative factor `q_*^{-delta_eta}` with `delta_eta=2eta/(3r)>0`.  Frozen G882's directly source-checked Landau--Page/Siegel attachment gives `q_*>>(log N)^C` for every fixed `C`, so this conductor-power factor absorbs every fixed-log cost in the G879/G939 target-sharing, tau, tensor/localizer, one-count and residue-band restoration.  Consequently each such cell contributes `O_{A,eta}(XY log^{-A}N)` for every fixed `A`.  The unresolved matched-corridor factor endpoint is reduced to `K<q_*^(1/4+eta)` for arbitrary fixed `eta>0`; the exact quarter-power endpoint, the separate middle/upper short-v branch, and the high-actual-conductor branch remain open.  H4 and binary Goldbach remain open.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
