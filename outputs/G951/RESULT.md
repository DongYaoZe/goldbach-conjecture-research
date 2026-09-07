# G951 RESULT — moving-conductor discriminant transversality for I30

Date: 2026-09-01  
Durable logical session: `s_ad8f406d0e287a008e2ee5a6`

## Verdict

\[
\boxed{
\textbf{PARTIAL PASS: a genuine weighted moving-conductor quadratic large-sieve theorem is proved on fixed-integer-discriminant blocks;}
\\
\textbf{the actual repaired I30 packet does not yet satisfy its attachment hypotheses.}
}
\]

G951 proves a source-legal theorem across **moving odd squarefree composite conductors**.  It is not merely the fixed-`C` complete-discriminant Bessel theorem of G888/G953.

The theorem applies to a block on which the quadratic polynomial has one common integer discriminant parameter `D`:

\[
S_{C,D}(b)
:=\sum_{h\in I} b_h\,\chi_C(h^2-D),
\qquad
\chi_C(n)=\prod_{p\mid C}\Bigl(\frac np\Bigr),
\tag{0.1}
\]

while `C` runs through the actual odd squarefree conductors.  Using the current explicit quadratic large sieve of Zihao Liu, together with an exact square-kernel grouping of the polynomial values, G951 obtains

\[
\boxed{
\sum_{C\in\mathcal C}
|S_{C,D}(b)|^2
\ll
(MN_D)^{o(1)}(M+N_D)\,\mu_D\,\|b\|_2^2,
}
\tag{0.2}
\]

where

- every `C in C` is an odd squarefree conductor `C <= M`;
- `N_D >= max_{h in I}|h^2-D|`;
- `\mu_D` is the largest multiplicity of one signed squarefree kernel among the values `h^2-D` on `I`:
  \[
  \mu_D
  :=\max_{\epsilon=\pm1}\max_{s\ {m squarefree}}
  \#\{h\in I:\operatorname{sgn}(h^2-D)=\epsilon,
       \operatorname{sf}(|h^2-D|)=s\}.
  \tag{0.3}
  \]

This has a weighted version.  If states with the same integer `D` and conductor `C` have total squared post-DFI weight `W_{D,C}`, set

\[
W_D:=\sum_C W_{D,C},
\qquad
\Omega_D:=\max_C W_{D,C}.
\tag{0.4}
\]

Then, allowing one coherent `h`-vector `b_D` for each exact integer `D`,

\[
\boxed{
\sum_D\sum_C W_{D,C}|S_{C,D}(b_D)|^2
\ll
P^{o(1)}
\sum_D \Omega_D(M+N_D)\mu_D\|b_D\|_2^2.
}
\tag{0.5}
\]

At the hostile top scale

\[
M\asymp N_D\asymp P^2,
\qquad H:=|I|\asymp P,
\tag{0.6}
\]

define the weighted effective conductor support

\[
\boxed{
D_{\rm cond,eff}
:=
\frac{\sum_D W_D\|b_D\|_2^2}
     {\sum_D \Omega_D\mu_D\|b_D\|_2^2}.
}
\tag{0.7}
\]

Compared with pointwise Cauchy, (0.5) gives the relative conductor-transverse factor

\[
\boxed{
G_{\rm cond}
\ll P^{o(1)}\frac{P}{D_{\rm cond,eff}}.
}
\tag{0.8}
\]

Therefore to supply a residual `C^{-eta}=P^{-2eta}` after the already-certified common-`q` channel, it is enough that

\[
\boxed{
D_{\rm cond,eff}
\ge P^{1+2\eta+o(1)}.
}
\tag{0.9}
\]

This is the moving-conductor analogue of G953's fixed-conductor effective-discriminant threshold.

However, the actual repaired I30 packet presently fails two attachment gates.

1. **No common integer discriminant lift is certified across orbital cells.**  Frozen G886 proves only the cellwise congruence
   \[
   \Delta_{d;\Lambda,\Lambda'}=4A_{d;\Lambda,\Lambda'}B_{d;\Lambda,\Lambda'}\pmod{C_{d;\Lambda,\Lambda'}},
   \tag{0.10}
   \]
   and explicitly records that G792 leaves the one-side test operators abstract, so there is no frozen universal physical formula for `A,B,C`.  Equality of arbitrary residue representatives from different moduli is not an arithmetic invariant and cannot be used in quadratic reciprocity.  G951-A needs an actual integer `D` common to the conductor block.
2. **The literal repaired `h`-weight coherence task is still unfinished.**  `outputs/G950/RESULT.md` is absent at the G951 dependency gate.  Thus no frozen theorem says that the actual moving-conductor states carry one common `b_D`, or even a `P^{o(1)}`-rank family.  For arbitrary state-dependent `h`-vectors a fixed power is exactly impossible by a saturation example.

There is also a sharp dimensional warning.  The physical split selector itself has excellent bounded fibers:

\[
\Phi(a,b):=(ab,(a-b)^2)
\tag{0.11}
\]

has ordered fiber at most `2` on positive `(a,b)`.  For signed `d=a-b`, the map

\[
(b,d)\mapsto (b(b+d),d)
\tag{0.12}
\]

is injective on the physical positive packet.  Nevertheless, for one fixed `d` there are only `P^{1+o(1)}` such conductors.  Even under the optimistic and **unproved** identification of this external split discriminant with the orbital discriminant, (0.9) would still miss every fixed `eta>0`:

\[
P^{1+o(1)}<P^{1+2\eta}.
\tag{0.13}
\]

So bounded fibers alone do not close I30.  The conductor family must be polynomially larger than the critical `C/H=P` scale inside a reciprocity-compatible fixed-discriminant/coherent-weight block, or one needs a genuinely joint moving-`(C,Delta)` theorem.

G951 identifies the latter theorem class exactly.  For two coprime odd squarefree top conductors `C_1,C_2` and cellwise integer lifts `D_1,D_2`, let `\widetilde D` be the CRT solution

\[
\widetilde D\equiv D_1\pmod{C_1},
\qquad
\widetilde D\equiv D_2\pmod{C_2}.
\tag{0.14}
\]

Then for every integer `h`, exactly

\[
\boxed{
\chi_{C_1}(h^2-D_1)\chi_{C_2}(h^2-D_2)
=
\chi_{C_1C_2}(h^2-\widetilde D).
}
\tag{0.15}
\]

Thus an off-diagonal cross-conductor Gram coefficient on the hostile top scale has natural modulus

\[
L=C_1C_2=P^{4+o(1)}
\tag{0.16}
\]

and physical dual length

\[
H=P^{1+o(1)}=L^{1/4+o(1)}.
\tag{0.17}
\]

The generic almost-coprime cross-conductor problem therefore lands exactly at the classical quarter-conductor short-character threshold.  Complete orthogonality/Weil completion does not give a fixed power at this length, and the current literature audit has no theorem for the actual moving composite quadratic-polynomial packet with the required common-`q`, common-`k`, and moving repaired weights.  This is a theorem-shape obstruction, not a proof that a future result is impossible.

Accordingly the sharp successor is one of the following equivalent new inputs:

- **orbital-map extraction + conductor effective support:** derive a source-level reciprocity-compatible integer map
  \[
  z\mapsto(C_z,D_z),\qquad D_z\equiv4A_zB_z\pmod{C_z},
  \]
  prove `P^{o(1)}`-rank `h`-coherence, and show (0.9) on fixed-`D` blocks; or
- **joint moving-conductor/discriminant large sieve:** directly prove a weighted estimate for the matrix
  \[
  (z,h)\longmapsto \chi_{C_z}(h^2-D_z)
  \]
  strong enough to give `P^{-2delta-epsilon}` beyond the full `Q^{-1}` DFI resource, including the coprime cross-conductor quarter-threshold sector.

No such attachment is proved here.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Fixed target, chronology, and dependency gate

The target `N` is one fixed adversarial sufficiently large even integer throughout.  No averaging over Goldbach targets is introduced.

The physical I30 object is already downstream of the inherited positive second moment.  G951 does not reuse any physical Möbius, `kappa`, root-number, or orientation sign that has already been erased by positivity.  The common DFI channel is used only through the frozen G837/G887 post-repair scalar normalization; no `r,r'` cardinality is counted again as discriminant/conductor support.

The frozen positive project inputs are:

```text
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
ed5bbd9017c45e8f923481d44a94f1885e3f33bc3bc5cabf0d817ae6077607d1  outputs/G837/RESULT.md
8031405dbbefa700a07f460d5320c2698e28ef0d7dfd8dfe114365a7205e09f1  outputs/G838/RESULT.md
9efae875d4ccfa88115caee2858d2bdf25d56465189700bbd2bc49191bfdb0ef  outputs/G840/RESULT.md
b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md
09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181  outputs/G887/RESULT.md
350ee22211aebc0590471b10d0017291595dc75cb6720d8b7c1a17a94066401a  outputs/G888/RESULT.md
```

Frozen sibling evidence, read only after verifying read-only/hash-valid status:

```text
213240ebf4f9665805cbc98f717f073b3c60f90f5c626841c249b09fe74fd89b  outputs/G953/RESULT.md
367f272b42bf3c5498f6f4b0507a71bbc8e9d7785109c97deb485486ee2b4c56  outputs/G954/RESULT.md
```

These siblings are labeled as evidence rather than silently promoted.  G953 independently obtains the fixed-`C` weighted effective-discriminant threshold.  G954 independently audits nearby 2025--2026 literature and finds no direct theorem for the moving composite packet.

At the gate, `outputs/G950/RESULT.md` does not exist.  Therefore the literal repaired orbital `h`-weight/coherence theorem requested by G950 is unavailable and is not assumed.

The maintained comparison synthesis is

```text
e6122bebc7c2c32992cdbddd103c286ae3fb959a011397c13143a8a4c428349e  synthesis/PARENT_ROUTE_414_I30_wave35_frontier.md
```

and is used only for normalization/frontier comparison.

---

## 2. What is fixed and what moves after the G886 repair

Frozen G886 corrects the earlier schematic notation.  On one clean repaired `O x O` orbital cell,

\[
\boxed{
\Delta_{r,r',d;\Lambda,\Lambda'}
=\Delta_{d;\Lambda,\Lambda'}
=4A_{d;\Lambda,\Lambda'}B_{d;\Lambda,\Lambda'}\pmod{C_{d;\Lambda,\Lambda'}}.
}
\tag{2.1}
\]

The DFI residues `r,r'` occur only in the Gauss/product-character coefficient.  They do not move the orbital discriminant merely because of the Route344/G684 repair.

On an odd squarefree clean material conductor with `(2AB,C)=1`, the common-`k` transform is

\[
\sum_{k\bmod C}^{*}S(Ak,Bk;C)e_C(hk)
=
\prod_{p\mid C}
\left(1+p\Bigl(\frac{h^2-4AB}{p}\Bigr)\right).
\tag{2.2}
\]

The critical full-conductor constituent is therefore

\[
\sum_h b_h\chi_C(h^2-\Delta).
\tag{2.3}
\]

G887 has already shown that the full top `Q^{-1}` common-DFI resource can be taken while (2.3) remains inside the Hilbert vector.  Hence at

\[
Q=P^{1/2+o(1)},
\qquad C=P^{2+o(1)},
\tag{2.4}
\]

the only missing worst-cell power is

\[
C^{-\delta}=P^{-2\delta+o(1)}.
\tag{2.5}
\]

The question for G951 is therefore whether **variation of the repaired orbital cell**, hence of `C` and `Delta`, can supply that factor without reusing the `q/r` resource.

A basic but essential point is that `Delta mod C` is a residue-class datum.  Across different conductors there is no canonical comparison

\[
\Delta_{z_1}\stackrel{?}=\Delta_{z_2}
\]

until a source-level integer lift is supplied.  Choosing least nonnegative residues independently is not invariant and cannot be inserted into quadratic reciprocity.  This is why G951-A below explicitly assumes one common integer `D` on a conductor block.

---

## 3. G951-A: fixed-integer-discriminant moving-conductor quadratic large sieve

Let `M >= 2`.  Let `mathcal C` be any set of odd squarefree integers `C <= M`, and let

\[
\chi_C(n)=\prod_{p\mid C}\Bigl(\frac np\Bigr).
\tag{3.1}
\]

Because `C` is squarefree and the local Legendre characters are primitive, `chi_C` is a primitive quadratic Dirichlet character of conductor `C`.

Fix one integer `D`.  Let `I` be a finite interval of integers and let `b_h` be arbitrary complex coefficients on `I`.  Put

\[
S_{C,D}(b)=\sum_{h\in I}b_h\chi_C(h^2-D).
\tag{3.2}
\]

Let

\[
N_D\ge\max_{h\in I}|h^2-D|,
\tag{3.3}
\]

and define the signed square-kernel multiplicity `mu_D` by (0.3), omitting the zero value `h^2=D` because it contributes zero to every character sum.

### Theorem G951-A

Uniformly in the set `mathcal C`,

\[
\boxed{
\sum_{C\in\mathcal C}|S_{C,D}(b)|^2
\ll
(MN_D)^{o(1)}(M+N_D)\mu_D\|b\|_2^2.
}
\tag{3.4}
\]

The `o(1)` can be replaced by Liu's explicit

\[
\exp\!\left(O\!\left(\frac{\log(MN_D)}{\log_4(MN_D)}\right)\right)
\tag{3.5}
\]

factor.

### Proof

Split the `h`-sum according to the sign of `h^2-D`.  For one sign, set

\[
a_n:=\sum_{h\in I:\ |h^2-D|=n}b_h,
\qquad 1\le n\le N_D.
\tag{3.6}
\]

For the negative sign there is an additional scalar `chi_C(-1)` of modulus one; after the two sign pieces are bounded separately, the elementary inequality `|x+y|^2 <= 2|x|^2+2|y|^2` costs only an absolute factor.

Zihao Liu's current Corollary 1 gives, for the family `S(M)` of all primitive quadratic characters with conductor at most `M`,

\[
\sum_{\chi\in S(M)}
\left|\sum_{n\le N_D}a_n\chi(n)\right|^2
\ll
(MN_D)^{o(1)}(M+N_D)
\sum_{n_1n_2=\square}|a_{n_1}a_{n_2}|.
\tag{3.7}
\]

Restricting the left side to the subset `{chi_C:C in mathcal C}` only decreases it.

Now group positive integers by their squarefree kernel.  If `sf(n)=s`, then `n_1n_2` is a square exactly when `sf(n_1)=sf(n_2)`.  Therefore

\[
\sum_{n_1n_2=\square}|a_{n_1}a_{n_2}|
=
\sum_s\left(\sum_{n:\operatorname{sf}(n)=s}|a_n|\right)^2.
\tag{3.8}
\]

For each `s`, expand `a_n` using (3.6) and apply Cauchy only inside that square-kernel fiber:

\[
\left(\sum_{n:\operatorname{sf}(n)=s}|a_n|\right)^2
\le
\#\{h:\operatorname{sf}(|h^2-D|)=s\}
\sum_{h:\operatorname{sf}(|h^2-D|)=s}|b_h|^2.
\tag{3.9}
\]

The fiber count is at most `mu_D`.  Summing (3.9) over `s`, and then the two signs, yields

\[
\sum_{n_1n_2=\square}|a_{n_1}a_{n_2}|
\ll \mu_D\|b\|_2^2.
\tag{3.10}
\]

Substitute (3.10) into (3.7).  This proves (3.4).

**Classification:** `literature-dependent proved_lemma`; the only external theorem is read directly from the current primary arXiv/journal source described in Section 10.

---

## 4. Weighted conductor support and the exact top threshold

Suppose a set of coherent repaired states `z` has one common integer discriminant `D`.  Give each state a nonnegative weight `w_z`; in the intended attachment this is the squared scalar amplitude remaining after the exact DFI/product-character transform, so the common `q/r` oscillation is not reused.

For a fixed pair `(D,C)` define

\[
W_{D,C}:=\sum_{z:D_z=D,\ C_z=C}w_z,
\tag{4.1}
\]

and define `W_D,Omega_D` by (0.4).  Then

\[
\begin{aligned}
\sum_{z:D_z=D}w_z|S_{C_z,D}(b_D)|^2
&=\sum_C W_{D,C}|S_{C,D}(b_D)|^2\\
&\le \Omega_D\sum_C|S_{C,D}(b_D)|^2.
\end{aligned}
\tag{4.2}
\]

Applying G951-A and summing exact `D`-blocks proves (0.5).

At the top scale (0.6), pointwise Cauchy gives

\[
\sum_D\sum_C W_{D,C}|S_{C,D}(b_D)|^2
\le
H\sum_D W_D\|b_D\|_2^2.
\tag{4.3}
\]

Using (0.7), G951-A instead gives

\[
\ll
P^{2+o(1)}
\frac{\sum_DW_D\|b_D\|_2^2}{D_{\rm cond,eff}}.
\tag{4.4}
\]

Dividing (4.4) by (4.3) yields (0.8):

\[
G_{\rm cond}\ll P^{o(1)}\frac{P}{D_{\rm cond,eff}}.
\tag{4.5}
\]

To obtain a relative `C^{-eta}=P^{-2eta}`, one therefore needs

\[
\frac{P}{D_{\rm cond,eff}}\le P^{-2\eta+o(1)},
\]

which is exactly (0.9).

This threshold is sharp for this black-box quadratic-large-sieve mechanism: the conductor aspect has natural dimension `M`, while the `h` interval has only length `H`; one first pays the critical ratio `M/H=P` before any fixed power appears.

**Classification:** exact corollary / exponent ledger.

---

## 5. Exact bounded fibers of the external physical split selector

The physical shifted-level geometry from frozen G649 has

\[
a=b+d,
\qquad
c=ab=b(b+d),
\qquad
x=a+b=2b+d,
\tag{5.1}
\]

and hence

\[
x^2=d^2+4c.
\tag{5.2}
\]

There is a global bounded-fiber fact stronger than fixed-`d` injectivity.

### Lemma G951-B

For positive integers `a,b`, the map

\[
\Phi(a,b)=\bigl(ab,(a-b)^2\bigr)
\tag{5.3}
\]

has ordered fibers of size at most `2`.

### Proof

Given

\[
C=ab,
\qquad D=(a-b)^2,
\]

we have

\[
(a+b)^2=D+4C.
\]

Since `a+b>0`, the positive integer

\[
s=\sqrt{D+4C}
\]

is uniquely determined.  Also `t=\sqrt D=|a-b|`.  Therefore the unordered pair is uniquely

\[
\{a,b\}=\left\{\frac{s+t}{2},\frac{s-t}{2}\right\}.
\tag{5.4}
\]

Only the two possible orders remain.  This proves the lemma.

If the signed difference `d=a-b` is retained instead, then

\[
a=(\sqrt{d^2+4c}+d)/2,
\qquad
b=(\sqrt{d^2+4c}-d)/2,
\tag{5.5}
\]

so the fiber is at most `1`.  Equivalently, for fixed signed `d`,

\[
b\mapsto b(b+d)
\]

is strictly increasing throughout the positive physical packet because its finite difference/derivative has size `2b+d=a+b>0`.

**Classification:** `proved_lemma` / exact algebra.

### Why this does not solve G951

The discriminant in Lemma G951-B is the **external split-selector discriminant** `d^2`.  The G838/G886 common-`k` orbital discriminant is the different object

\[
\Delta_{\rm orb}=4AB\pmod{C_{\rm orb}}.
\tag{5.6}
\]

Frozen G886 explicitly warns that the ancestry does not provide a universal map from the physical variables to `(A,B,C_orb)` for every pair-pretrace `O x O` descendant.  Hence it is invalid to transfer the bounded fiber of `(ab,d^2)` to `(C_orb,4AB)`.

This distinction is the main algebraic guardrail of G951.

---

## 6. The critical fixed-`d` conductor count

Even the perfectly transverse external split selector is dimensionally only critical.

On the primitive far I30 packet,

\[
b\asymp P,
\qquad a=b+d\asymp P.
\tag{6.1}
\]

For one fixed signed `d`, there are at most

\[
P^{1+o(1)}
\tag{6.2}
\]

physical `b` values and, by Lemma G951-B/fixed-`d` injectivity, the same number of distinct physical conductors `c=b(b+d)`.

Suppose, only as an optimistic comparison model, that

\[
C_{\rm orb}=c,
\qquad D_{\rm orb}=d^2,
\tag{6.3}
\]

and that all `h`-weights were perfectly coherent and `mu_D=P^{o(1)}`.  Then

\[
D_{\rm cond,eff}\le P^{1+o(1)}.
\tag{6.4}
\]

Equation (4.5) gives only

\[
G_{\rm cond}=P^{o(1)},
\tag{6.5}
\]

not a fixed power.  This comparison model is more favorable than what is currently proved, yet it still does not pay `P^{-2delta}`.

Therefore a successful fixed-`D` moving-conductor application needs an additional coherent orbital label family contributing at least

\[
P^{2\eta+o(1)}
\tag{6.6}
\]

effective conductors beyond the physical fixed-`d` family, for some `eta>delta`, or a theorem that mixes different `D` values rather than separating them.

**Classification:** exact dimension ledger; (6.3) is explicitly hypothetical and is not promoted.

---

## 7. Coprime cross-conductor CRT and the quarter-threshold wall

The obstruction to simply mixing different discriminants can be stated exactly.

Let `C_1,C_2` be coprime odd squarefree integers.  Let `D_1,D_2` be integers and let `D_tilde` be the CRT class modulo `L=C_1C_2` satisfying (0.14).  Since Jacobi symbols factor over coprime moduli,

\[
\begin{aligned}
\chi_L(h^2-\widetilde D)
&=\chi_{C_1}(h^2-\widetilde D)
  \chi_{C_2}(h^2-\widetilde D)\\
&=\chi_{C_1}(h^2-D_1)
  \chi_{C_2}(h^2-D_2).
\end{aligned}
\tag{7.1}
\]

This proves (0.15).

Hence if two top conductors satisfy

\[
C_1,C_2=P^{2+o(1)},
\qquad (C_1,C_2)=1,
\tag{7.2}
\]

their cross-row Gram kernel over the physical dual interval is governed by

\[
\sum_{h\in I}B(h)
\chi_{L}(h^2-\widetilde D),
\qquad
L=P^{4+o(1)},
\qquad
|I|=P^{1+o(1)}.
\tag{7.3}
\]

Thus

\[
|I|=L^{1/4+o(1)}.
\tag{7.4}
\]

This is not the fixed-`C` complete-discriminant orthogonality of G888.  It is a **short polynomial character sum at the quarter-conductor scale**.

If the conductors overlap, write `g=(C_1,C_2)`.  At primes dividing only one conductor the local polynomial remains quadratic.  At primes dividing `g`, the local factor is

\[
\Bigl(\frac{(h^2-D_1)(h^2-D_2)}p\Bigr),
\tag{7.5}
\]

which is generically quartic; if `D_1=D_2 mod p`, that common-prime piece becomes a resonant square selector away from roots.  Thus overlap does not create a uniform free orthogonality theorem either; it creates a separate local geometry that must be stratified.

For an almost-coprime pair with `g=P^{o(1)}`, the lcm remains `P^{4-o(1)}`, so the same quarter-scale issue persists.

G887 and the frozen G954 literature raid found no current source theorem that gives the required uniform fixed power for this actual moving composite, one-dimensional, quadratic-polynomial trace while retaining the repaired packet.  G951 independently rechecked the current quadratic-large-sieve source and the standard composite/prime-conductor Burgess interfaces; none changes this input-category conclusion.

This is not an impossibility theorem.  It identifies the exact new analytic theorem class.

**Classification:** CRT identity `proved_lemma`; quarter-threshold exponent is exact; absence of a current attachment is a literature/interface audit.

---

## 8. Arbitrary moving h-vectors: exact saturation no-go

No weighted moving-conductor theorem can save a fixed power if each state may choose an arbitrary `h`-vector independently.

For any clean state `z=(C_z,D_z)`, choose an interval `I_z` avoiding the finitely many roots modulo the local primes and define

\[
b_{z,h}:=\overline{\chi_{C_z}(h^2-D_z)}.
\tag{8.1}
\]

Then on the nonzero support

\[
\|b_z\|_2^2=H_z
\tag{8.2}
\]

and

\[
\left|
\sum_{h\in I_z}b_{z,h}\chi_{C_z}(h^2-D_z)
\right|^2
=H_z^2
=H_z\|b_z\|_2^2.
\tag{8.3}
\]

Thus pointwise Cauchy is exactly saturated state by state.  Tensoring with a G840/G837 phase-channel saturating vector shows that this obstruction coexists with the already-certified `q` geometry.

Therefore the missing `P^{-2delta}` cannot be a universal operator norm on an unrestricted direct sum of moving repaired `h`-spaces.  One must prove actual arithmetic coherence: a common vector, a `P^{o(1)}`-rank separated family, or a stronger joint theorem that directly controls the moving weights.

At the G951 gate, G950 has not returned such a theorem.

**Classification:** exact Hilbert-space saturation / no-go.

---

## 9. Sharp successor theorem

G951 reduces the moving-conductor branch to a concrete choice.

### Successor A — source-level orbital-map extraction plus G951-A

Derive, for every top clean repaired physical/orbital state `z`, an integer pair

\[
(C_z,D_z),
\qquad
D_z\equiv4A_zB_z\pmod{C_z},
\tag{9.1}
\]

from the actual pair-pretrace test functions, with the following properties:

1. `C_z` is the actual material conductor after all width/cusp cancellation, not an inflated source width;
2. the map preserves the physical one-count and common `q,d,k` chronology;
3. states admit `P^{o(1)}` coherent `h`-weight blocks;
4. on those blocks the weighted fixed-`D` conductor support satisfies
   \[
   D_{\rm cond,eff}\ge P^{1+2\delta+\varepsilon}
   \tag{9.2}
   \]
   for some fixed `epsilon>0`.

Then G951-A supplies a residual factor `P^{-2delta-epsilon+o(1)}` and combines legally with G887's `Q^{-1}` in the same final energy.

### Successor B — genuine moving-(C,D) large sieve

If the actual discriminant necessarily changes with essentially every conductor, prove directly, on the repaired clean top packet,

\[
\boxed{
\sum_z w_z
\left|
\sum_h b_z(h)\chi_{C_z}(h^2-D_z)
\right|^2
\ll
P^{-2\delta-\varepsilon}
\times
\bigl(\text{the coefficient-blind post-}Q^{-1}\text{ energy}\bigr),
}
\tag{9.3}
\]

with a theorem-level restriction on the admissible family `b_z` strong enough to avoid the saturation in Section 8.

Such a theorem must in particular control the coprime cross-conductor CRT sector (7.3), whose natural modulus/length ratio is `P^4 : P`.

Either successor would be genuinely new.  Neither is proved by the current project ancestry or audited literature.

---

## 10. Primary-source literature audit

One external theorem is used positively.

**Zihao Liu, _Explicit quadratic large sieve inequality_, arXiv:2505.09637v2, Acta Arith. 223(3) (2026), 227--252.**

G951 read the current arXiv HTML directly.  The current record states:

- submitted 5 May 2025;
- revised to v2 on 27 January 2026;
- journal reference Acta Arith. 223(3):227--252 (2026);
- no withdrawal marker is present.

The exact source statements used are:

- Introduction equation (2), Heath-Brown's quadratic large-sieve inequality for all primitive quadratic characters of conductor at most `Q`:
  \[
  \sum_{\chi\in S(Q)}\left|\sum_{n\le N}a_n\chi(n)\right|^2
  \ll_{\varepsilon}(QN)^\varepsilon(Q+N)
  \sum_{n_1n_2=\square}|a_{n_1}a_{n_2}|;
  \]
- Liu Theorem 1, the explicit squarefree-odd quadratic large sieve;
- Liu Corollary 1, the explicit general primitive-quadratic-character version, with subpower factor
  \[
  \exp\!\left(O\!\left(\frac{\log(QN)}{\log_4(QN)}\right)\right).
  \]

G951-A uses Corollary 1 only in this printed input category.  The polynomial specialization and the square-kernel multiplicity reduction are proved in Section 3 above.

Other 2025--2026 results discussed by frozen G954 are only comparison evidence and are not used to prove (3.4).  In particular no prime-modulus polynomial Burgess theorem, dense bilinear Kloosterman theorem, or ordinary composite linear Burgess theorem is silently promoted to the moving composite quadratic-polynomial trace (7.3).

---

## 11. Finite diagnostics

`outputs/G951/CHECKER.py` uses only the Python standard library.  It checks:

1. the ordered fiber of `(a,b) -> (ab,(a-b)^2)` is at most `2` on a large finite primitive sample;
2. `b -> b(b+d)` is injective on positive fixed-`d` packets;
3. for coprime odd squarefree `C_1,C_2`, the CRT identity (0.15) holds exactly in thousands of character evaluations;
4. the square-kernel grouping inequality used in (3.9)--(3.10);
5. the top exponent threshold `D_cond,eff >= P^(1+2 eta)` and the cross-conductor scale `H=L^(1/4)`.

Final diagnostic output:

```text
G951 CHECKER PASS
split selector max ordered fibre= 2
fixed-d injectivity cases= 3714
coprime cross-conductor CRT character cases= 21920
square-kernel grouping worst mu, ratio= 3 1.2410785596419092
top threshold: D_eff >= P^(1+2 eta) for C^-eta
cross-conductor coprime top Gram: L~P^4, H~P=L^(1/4)
```

These computations are diagnostics only.  The mathematical identities and inequalities are proved in Sections 3, 5, and 7.

---

## 12. Claim ledger

| Claim | G951 status |
|---|---|
| fixed adversarial even `N`; no target average | **preserved** |
| G886 repaired discriminant is fixed in `r,r'` on one cell | **frozen proved input** |
| G887 full top `Q^{-1}` channel is already available without separating common `k` | **frozen proved input** |
| fixed-`C` complete-discriminant Bessel | **frozen G888 input / not re-counted** |
| weighted fixed-integer-`D` moving-conductor large sieve (3.4) | **NEW literature-dependent proved theorem** |
| weighted effective conductor threshold (0.9) | **NEW proved corollary** |
| physical `(ab,(a-b)^2)` ordered fiber <= 2 | **NEW exact proved lemma** |
| physical signed `(c,d)` selector is injective | **proved exact / consistent with G649** |
| external split discriminant `d^2` equals orbital discriminant `4AB` | **NO / NOT CLAIMED** |
| frozen ancestry gives a canonical integer lift of `4AB mod C` across moving orbital conductors | **NO** |
| G950 has frozen `h`-weight coherence result at G951 gate | **NO / output missing** |
| arbitrary state-dependent `h`-vectors admit a uniform fixed power | **NO / exact saturation** |
| coprime cross-conductor Gram collapses by CRT to modulus `C_1C_2` quadratic trace | **NEW exact proved lemma** |
| top coprime cross-conductor scale is `H=L^(1/4+o(1))` | **proved exponent identity** |
| current audited theorem closes that moving composite quarter-scale packet | **NO / literature-interface gap** |
| actual repaired I30 packet satisfies `D_cond,eff >= P^(1+2delta+epsilon)` | **OPEN** |
| residual `P^{-2delta}` for I30 | **NOT PROVED** |
| I30 | **OPEN** |
| binary Goldbach conjecture | **OPEN** |

---

## Bottom line

G951 does obtain a real moving-conductor theorem.  Once a repaired orbital subfamily has a **common integer discriminant**, quadratic reciprocity is not needed heuristically: the actual family of primitive quadratic characters in the moving conductor can be fed directly into the quadratic large sieve.  The exact square-kernel multiplicity of `h^2-D` is the only extra polynomial cost, and the theorem gives the sharp top-scale condition

\[
\boxed{D_{\rm cond,eff}\ge P^{1+2\eta}}
\]

for a `C^{-eta}` gain.

What fails is attachment.  G886 gives only cellwise `4AB mod C`, not a common integer invariant across cells; G950 has not yet certified coherent `h`-weights; and the physically explicit fixed-`d` conductor family has only the critical `P` states, not the `P^{1+2eta}` effective support required for any fixed power.

If one tries to mix different discriminants instead, coprime top conductors glue by CRT into a quadratic character of modulus `P^4` sampled on only `P` consecutive `h` values.  That is exactly the quarter-conductor short-character regime.  A successful continuation must therefore either extract more fixed-`D` conductor dimension from the actual repaired orbital map, or prove a genuinely new moving-`(C,Delta)`/two-spectrum large sieve at this quarter-threshold geometry.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
