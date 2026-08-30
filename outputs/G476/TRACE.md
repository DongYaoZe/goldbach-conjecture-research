# G476 TRACE — primitive M2 root-number joint moment

Date: 2026-08-30
Durable child: `goldbach-g476-260830`
Actual Goal logical session used for research: `s_922cf5b938f57da3aeb0299a`

## T00 — scope and procedural note

Task: on Route194's primitive `s=1` M2 wall, write
\[
\epsilon_r(\chi):=\tau_r(\chi)/\sqrt r
\]
and test whether the root-number phase, averaged jointly over squarefree primitive conductor `r` and primitive `chi`, gives any fixed `N`-power gain when coupled to
\[
\mu(r)\overline{\chi(N)}H_\chi P_{1,\chi}P_{2,\chi}.
\]

Only `outputs/G476` is written. No Lean/lake and no push.

There is one LWS bookkeeping defect to record transparently. I started the new Goal session above, but my first `child-bind-session` command accidentally appended the characters `35` to the session id. LWS persisted that typo and its exact-once guard refused a second bind. The mathematical work and Goal plan continued in the real session `s_922cf5b938f57da3aeb0299a`; the durable child is still completed in the normal way at the end. This is a protocol bookkeeping issue, not a mathematical dependency.

Project sources read:

- `00_RESEARCH_PROTOCOL.md`;
- Route190, Route194, Route201;
- frozen G418, G446, G448, G450, G463 RESULTs.

No G475/G477 sibling RESULT/TRACE was read.

External source checks:

- Terry Tao, *254A, Supplement 3: The Gamma function and the functional equation*, Theorem 3 and Lemma 49, for the primitive Dirichlet functional equation and the exact Gauss transform `sum chi(n)e(an/q)=bar chi(a) tau(chi)`: https://terrytao.wordpress.com/2014/12/15/254a-supplement-3-the-gamma-function-and-the-functional-equation-optional/
- MIT summer research journal notes, Proposition 1.5, for the Jacobi/Gauss identity `J(chi,psi)=tau(chi)tau(psi)/tau(chipsi)` when the three characters are nonprincipal: https://math.mit.edu/~brubaker/houghexpsums05.pdf

The exact identities below are re-derived rather than imported from those notes.

---

## T01 — exact Route194 primitive normalization

The balanced residual-free M2 geometry is
\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
U=P_1P_2=QH=N^\beta.
\]

Route194's exact primitive `s=1` character moment is
\[
\boxed{
\mathfrak G_{\rm prim}
=\sum_{r\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
}
\tag{T1.1}
\]
For one separated smooth tensor piece write
\[
H_\chi=\sum_{h\asymp H}a_h\overline{\chi(h)},
\qquad
P_{i,\chi}=\sum_{p\asymp P_i}b_i(p)\chi(p).
\]
The full physical Route125 block has the unchanged outside factor `H^{-1}`.

Normalize
\[
\boxed{\epsilon_r(\chi)=\tau_r(\chi)/\sqrt r.}
\tag{T1.2}
\]
For primitive `chi`, `|epsilon_r(chi)|=1`. Then
\[
\mathfrak G_{\rm prim}
=\sum_{r\asymp Q}^{sf}
\frac{\mu(r)\sqrt r}{\phi(r)}
\sum_{\chi}^{*}
\epsilon_r(\chi)\overline{\chi(N)}H_\chi P_{1,\chi}P_{2,\chi}.
\tag{T1.3}
\]
The question is whether the unit phase in (T1.3) brings an additional gain beyond the already-critical primitive large-sieve estimate.

---

## T02 — exact root-number orthogonality kernel

For squarefree `r` and units `A,B mod r`, define
\[
K_r(A,B):=
\frac{\sqrt r}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\epsilon_r(\chi)\overline{\chi(A)}\chi(B)
=
\frac1{\phi(r)}
\sum_{\chi}^{*}
\tau_r(\chi)\overline{\chi(A)}\chi(B).
\tag{T2.1}
\]

Primitive-character orthogonality is
\[
\sum_{\chi\bmod r}^{*}\chi(C)
=
\sum_{d\mid r}\mu(r/d)\phi(d)
1_{C\equiv1\pmod d}.
\tag{T2.2}
\]
Expanding the Gauss sum gives
\[
\sum_{\chi}^{*}\tau_r(\chi)\overline{\chi(A)}\chi(B)
=
\sum_{d\mid r}\mu(r/d)\phi(d)
\sum_{\substack{x\in(\mathbb Z/r\mathbb Z)^*\\xB\equiv A\pmod d}}
e_r(x).
\tag{T2.3}
\]
Write `r=dm`. Squarefreeness gives `(d,m)=1`. CRT plus the Ramanujan sum on the free `m` component gives exactly
\[
\boxed{
\sum_{\substack{x\in(\mathbb Z/r\mathbb Z)^*\\xB\equiv A\pmod d}}
e_r(x)
=\mu(m)e_d\!\left(A\overline{mB}\right),
}
\tag{T2.4}
\]
where the inverse is modulo `d`, and `e_1=1`. The two factors `mu(m)` then square out. Hence
\[
\boxed{
K_r(A,B)
=
\sum_{dm=r}\frac1{\phi(m)}
e_d\!\left(A\overline{mB}\right).
}
\tag{T2.5}
\]
This is the root-number form of G463's divisor projector, derived pointwise before summing any physical variables.

With the actual Route194 sign,
\[
\boxed{
\mu(r)K_r(A,B)
=
\sum_{dm=r}
\frac{\mu(d)\mu(m)}{\phi(m)}
e_d\!\left(A\overline{mB}\right).
}
\tag{T2.6}
\]
The full-conductor face `m=1,d=r` is literally
\[
\boxed{\mu(r)e_r(A\bar B)}.
\tag{T2.7}
\]
It has coefficient one. Thus primitive root-number orthogonality does not attenuate the original reciprocal phase; it reassembles it plus proper-divisor corrections.

After inserting `A=Nh`, `B=p_1p_2`, (T2.6) is exactly Route201's reassembly.

**Classification:** (T2.5)--(T2.7) are `proved_lemma`.

---

## T03 — prime-conductor pointwise saturation

The strongest exact obstruction is already the prime conductor subfamily. Let `r=p` be prime, `p\asymp Q`, and exclude the `O(1)` possible primes dividing the fixed target `N`. Since `H,P_i\ll p`, every physical `h,p_i` is automatically a unit modulo `p`.

For prime `p`, (T2.5) has only `m=1,p` and becomes
\[
\boxed{
K_p(A,B)
=e_p(A\bar B)+\frac1{p-1}.
}
\tag{T3.1}
\]
Equivalently,
\[
\boxed{
\frac1{p-1}\sum_{\chi\ne\chi_0}
\epsilon_p(\chi)\overline{\chi(A)}\chi(B)
=
\frac1{\sqrt p}
\left(e_p(A\bar B)+\frac1{p-1}\right).
}
\tag{T3.2}
\]
Therefore for every unit pair `(A,B)`,
\[
\left|
\frac1{p-1}\sum_{\chi\ne\chi_0}
\epsilon_p(\chi)\overline{\chi(A)}\chi(B)
\right|
\ge
p^{-1/2}\left(1-\frac1{p-1}\right).
\tag{T3.3}
\]
So root numbers do exhibit square-root cancellation across the `~p` primitive characters, but it is **pointwise sharp**. The Gauss amplitude `sqrt(p)` in Route194 cancels that square-root gain exactly, leaving the unit-amplitude reciprocal phase (T3.1). There is no possible uniform `p^{-1/2-delta}` root-number orthogonality theorem.

Since `mu(p)=-1`,
\[
\boxed{
\frac{\mu(p)}{p-1}
\sum_{\chi\ne\chi_0}
\tau_p(\chi)\overline{\chi(A)}\chi(B)
=-e_p(A\bar B)-\frac1{p-1}.
}
\tag{T3.4}
\]
Thus on the prime-conductor subfamily the Möbius sign is constant and cannot combine with root-number oscillation at all.

For the whole prime-conductor tensor packet,
\[
\boxed{
\mathfrak G_{\rm prim}^{prime}
=-\mathfrak B_{\rm phys}^{prime}+\mathfrak C_{prime},
}
\tag{T3.5}
\]
where `B_phys^prime` is the original unnormalized prime-modulus reciprocal packet and, trivially,
\[
|\mathfrak C_{prime}|
\ll HU\,N^{o(1)}.
\tag{T3.6}
\]
After the Route125 `H^{-1}` factor this correction is
\[
\boxed{H^{-1}\mathfrak C_{prime}\ll U N^{o(1)}=N^{\beta+o(1)},}
\tag{T3.7}
\]
a large fixed-power saving. Hence at critical scale the prime primitive root-number packet is exactly the original physical prime-modulus packet, not an easier character object.

This is a no-free-lunch equivalence, not a lower bound for the signed physical packet: the reciprocal phases may still cancel across `p,h,p_1,p_2`, but proving that is precisely a new physical M2 theorem.

---

## T04 — exact Plancherel diagonal for the root-number transform

Let
\[
R_r(C):=\frac1{\phi(r)}
\sum_{\chi\bmod r}^{*}\epsilon_r(\chi)\chi(C),
\qquad C\in(\mathbb Z/r\mathbb Z)^*.
\]
Because `|epsilon_r(chi)|=1`, ordinary character orthogonality gives the exact energy identity
\[
\boxed{
\sum_{C\in(\mathbb Z/r\mathbb Z)^*}|R_r(C)|^2
=
\frac{\phi^*(r)}{\phi(r)},
}
\tag{T4.1}
\]
where `phi^*(r)` is the number of primitive characters modulo `r`. The only surviving second-moment terms are the exact diagonal `chi_1=chi_2`; the root-number phases disappear there.

For an odd squarefree modulus,
\[
\phi^*(r)=\prod_{p\mid r}(p-2).
\]
On prime `r=p`, the right side is `(p-2)/(p-1)=1+O(1/p)`. Thus the typical normalized root trace has size `p^{-1/2}`, and multiplying by the Gauss amplitude `sqrt(p)` has unit `L^2` size. This is the exact diagonal saturation behind (T3.2).

Any proof architecture which takes a positive second moment after isolating `epsilon_r(chi)` therefore cannot gain a fixed conductor power.

**Classification:** `proved_lemma` for root-number-transform saturation.

---

## T05 — finite functional equation: absorbing epsilon into H is unitary and lands at XU=Q^2

The most natural functional-equation maneuver is to combine the root number with the short frequency polynomial before Cauchy. For primitive `chi`, the Gauss identity gives
\[
\tau_r(\chi)\overline{\chi(h)}
=
\sum_{x\bmod r}\chi(x)e_r(hx).
\]
Hence, if
\[
\widehat a_r(x):=\sum_h a_h e_r(hx),
\]
then exactly
\[
\boxed{
\epsilon_r(\chi)H_\chi
=
\frac1{\sqrt r}
\sum_{x\bmod r}\widehat a_r(x)\chi(x).
}
\tag{T5.1}
\]
Parseval is exact:
\[
\boxed{
\sum_{x\bmod r}|\widehat a_r(x)|^2
=r\sum_h|a_h|^2.
}
\tag{T5.2}
\]
Thus multiplication by the root-number phase followed by finite Fourier transform is an energy-preserving operation. It cannot improve the `H` second moment.

For a smooth length-`H` localizer, standard summation by parts localizes the material Fourier frequencies to width
\[
X\asymp r/H
\]
(up to polylogarithmic tails). In the Route194 geometry
\[
\boxed{
X\asymp Q/H=N^{1-\beta},
\qquad
U=P_1P_2=QH=N^\beta,
}
\tag{T5.3}
\]
so
\[
\boxed{XU=Q^2=N.}
\tag{T5.4}
\]
This is exactly the multiplicative-large-sieve critical product length.

Indeed, after absorbing `epsilon H`, the `sqrt(r)` in (T1.3) cancels the `r^{-1/2}` in (T5.1). Primitive orthogonality then gives a full-conductor congruence face
\[
\boxed{x p_1p_2\equiv N\pmod r,}
\tag{T5.5}
\]
plus proper divisor faces. The full face has `XU/r\asymp r` expected occupancy and is exactly the Fourier-dual form of the original reciprocal phase. Applying the standard large sieve after this transform again returns `Q^2H N^{o(1)}`.

So the functional equation does not create a length imbalance. It moves the critical wall to the exact dual identity `XU=Q^2`.

**Classification:** `proved_lemma` for the exact transform/Parseval/scale ledger; any new cancellation in the mixed congruence (T5.5) remains `open` and would be a genuinely new theorem.

---

## T06 — the genuine functional-equation root number only inserts parity, with no power gain

The actual completed Dirichlet-L functional-equation root number is
\[
W(\chi)=i^{-a(\chi)}\epsilon_r(\chi),
\qquad
\chi(-1)=(-1)^{a(\chi)}.
\]
The parity factor is exactly
\[
i^{-a(\chi)}
=\frac{1-i}{2}+\frac{1+i}{2}\chi(-1).
\tag{T6.1}
\]
Therefore the corresponding kernel is merely
\[
\boxed{
K_r^{FE}(A,B)
=\frac{1-i}{2}K_r(A,B)
+\frac{1+i}{2}K_r(A,-B).
}
\tag{T6.2}
\]
For prime `p` its leading part is a fixed linear combination of the two unit phases
\[
e_p(A\bar B),\qquad e_p(-A\bar B),
\]
plus `O(1/p)`. There is no new conductor power. Also `|W(chi)|=1`, so the Plancherel identity T04 is unchanged exactly.

Conjugation likewise gives no cancellation. For the `tau/sqrt r` normalization,
\[
\epsilon_r(\bar\chi)=\chi(-1)\overline{\epsilon_r(\chi)}.
\tag{T6.3}
\]
For the true functional-equation phase,
\[
W(\bar\chi)=\overline{W(\chi)}.
\]
With real separated coefficients, the `chi,bar chi` pair therefore contributes twice a real part; it is not an opposite-sign pairing. Complex Mellin tensor pieces have even less symmetry.

---

## T07 — character twisting introduces a Jacobi phase, not a cancelling sign

For a prime conductor `p`, if `chi`, `psi`, and `chi psi` are all nonprincipal, the Jacobi identity is
\[
\tau(\chi)\tau(\psi)=J(\chi,\psi)\tau(\chi\psi),
\qquad |J(\chi,\psi)|=\sqrt p.
\]
Thus
\[
\boxed{
\epsilon(\chi\psi)
=\epsilon(\chi)\epsilon(\psi)
\frac{\sqrt p}{J(\chi,\psi)}.
}
\tag{T7.1}
\]
The last factor is a unit phase depending on `chi`; it is not a fixed `-1` or any deterministic Möbius sign. Moreover twisting changes all three Dirichlet polynomials:
\[
H_{\chi\psi},\quad P_{1,\chi\psi},\quad P_{2,\chi\psi}.
\]
Multiplication by a fixed nonprincipal `psi` also fails to permute the primitive prime-modulus family at exactly one source/target character because `bar psi` maps to the principal character.

A finite diagnostic with quadratic twisting found nonconstant root-number ratio phases:

- `p=7`: 4 distinct phases;
- `p=11`: 8;
- `p=13`: 6;
- `p=17`: 8;
- `p=19`: 16.

This is only a sanity check; (T7.1) is the proof-facing reason twisting supplies no fixed sign pairing.

A simpler deterministic unit twist is also just a Gauss-frequency translation:
\[
\epsilon_r(\chi)\overline{\chi(t)}
=r^{-1/2}\tau_r(\chi;t).
\tag{T7.2}
\]
So twists already present as `bar chi(Nh)` merely move the additive Gauss frequency and reconstruct the original reciprocal phase.

---

## T08 — reciprocity/multiplicativity of epsilon factors does not combine with mu(r)

Let `(r_1,r_2)=1`, and let `chi_i` be primitive modulo `r_i`. CRT gives
\[
\boxed{
\tau_{r_1r_2}(\chi_1\chi_2)
=\chi_1(r_2)\chi_2(r_1)
\tau_{r_1}(\chi_1)\tau_{r_2}(\chi_2),
}
\tag{T8.1}
\]
therefore
\[
\boxed{
\epsilon_{r_1r_2}(\chi_1\chi_2)
=\chi_1(r_2)\chi_2(r_1)
\epsilon_{r_1}(\chi_1)\epsilon_{r_2}(\chi_2).
}
\tag{T8.2}
\]
The cross factors are character-dependent reciprocity phases. Multiplying by
\[
\mu(r_1r_2)=\mu(r_1)\mu(r_2)
\]
does not cancel them. If one expands the shared physical variables and sums the local primitive characters, the local traces recombine exactly into the divisor projector T02.

There is an especially decisive obstruction to any heuristic based on the parity of `omega(r)`: on the prime-conductor subfamily
\[
\mu(r)=-1
\]
is constant, while T03 remains pointwise saturated. Hence a fixed-power theorem cannot come merely from `mu(r)` being a random sign against root numbers.

The one setting where a Möbius lift sign really did meet a Gauss factor was the **imprimitive** Route194 conductor decomposition G448; there the Gauss sum contributed its own `mu(s)` and the two lift signs cancelled exactly. In the primitive `s=1` slice studied here there is no lift sign at all.

---

## T09 — real/self-dual root-number rigidity is power-small

Functional-equation theory gives especially rigid root numbers for real primitive characters, but they are too sparse to form the M2 wall.

For odd squarefree `r`, there is at most one primitive real character (the product of the local quadratic characters). Trivially,
\[
\begin{aligned}
|\mathfrak G_{real}|
&\ll
\sum_{r\asymp Q}
Q^{-1/2+o(1)}HU\\
&\ll Q^{1/2}HU\,N^{o(1)}
=Q^{3/2}H^2N^{o(1)}.
\end{aligned}
\tag{T9.1}
\]
After `H^{-1}` this is
\[
\boxed{
Q^{3/2}H N^{o(1)}
=N^{\beta+1/4+o(1)}
\le N^{5/6+o(1)}.
}
\tag{T9.2}
\]
Thus the real/self-dual primitive family has at least a `N^{-1/6+o(1)}` saving at the hostile top. Any special functional-equation sign such as `W(chi)=1` for real primitive characters is therefore irrelevant to the fixed-power critical mass.

The critical family consists of the many complex primitive characters, for which no fixed root-number sign is available.

---

## T10 — exact finite diagnostics

A finite checker independently enumerated primitive characters for squarefree moduli
\[
5,7,11,15,21,35,55.
\]
It verified 297 unit-pair instances of (T2.5), with maximum numerical error
\[
4.61\times10^{-15}.
\]
It also checked `|epsilon|=1` and the conjugation law (T6.3), maximum error
\[
4.23\times10^{-15}.
\]

For prime `p=101`, the unnormalized kernel in T03 satisfied over every unit ratio
\[
0.9900048<|K_p|<1.009981,
\]
confirming the exact pointwise unit-amplitude saturation predicted by (T3.1).

These computations are diagnostics only; T02--T09 are algebraic/asymptotic proofs.

---

## T11 — conclusion and sharp residual theorem

### What is proved

1. **Root-number orthogonality is exactly square-root and exactly saturated.** The `sqrt(r)` Gauss amplitude cancels it, and the full-conductor `m=1` face has coefficient one.
2. **Prime conductors are a pointwise saturation family.** Their outer Möbius sign is constant `-1`; the primitive root-number packet equals the original reciprocal packet plus a power-small correction.
3. **The finite functional equation is unitary.** Absorbing the root number into `H_chi` preserves energy and creates the exact critical dual geometry `XU=Q^2`.
4. **True FE parity, conjugation, Jacobi twisting, and CRT reciprocity do not generate a fixed cancelling sign.**
5. **Real/self-dual characters are power-small.** Root-number rigidity on them does not touch the critical mass.

### What is not proved

None of the exact root-number/functional-equation identities gives
\[
\mathfrak G_{\rm prim}\ll Q^2H N^{-\eta}
\]
for any fixed `eta>0`. They show why a gain cannot come for free from root-number orthogonality.

A genuinely joint theorem could still exploit cancellation across the structured variables `r,h,p_1,p_2` before positive moments. In root-number notation the unchanged sharp target is
\[
\boxed{
\sum_{r\asymp Q}^{sf}
\frac{\mu(r)\sqrt r}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\epsilon_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}
\ll Q^2H N^{-\eta}.
}
\tag{T11.1}
\]
This is exactly Route194's primitive target, not a weaker theorem produced by functional equation.

Equivalently, after T05 one may ask for a genuinely new signed fixed-target theorem for the critical mixed congruence
\[
xp_1p_2\equiv N\pmod r,
\qquad X\asymp Q/H,\quad P_1P_2=QH,\quad XU=Q^2,
\]
with the exact Fourier coefficients and squarefree `mu(r)`. No standard root-number identity supplies such a gain.

**Final G476 classification:** `EXACT NO-FREE-LUNCH / ROOT-NUMBER SATURATION; REAL SUBFAMILY POWER-SMALL; WHOLE PRIMITIVE M2 OPEN.`

Goldbach remains **OPEN**.

---

## T12 — freeze checkpoint

`RESULT.md` was frozen read-only with SHA-256:

`0aeebf8e1ee2b0447fa538d9db5014a13d956ed43c46b71757e91a1325f45359`

The LWS bind-id typo from T00 remains recorded; no attempt was made to bypass the supervisor exact-once guard by destructive registry mutation.
