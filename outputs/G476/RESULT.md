# G476 RESULT — primitive M2 root-number phase is exactly saturated

Date: 2026-08-30
Durable child: `goldbach-g476-260830`

## Verdict

**EXACT NO-FREE-LUNCH / ROOT-NUMBER SATURATION. No whole-M2 deletion. Goldbach OPEN.**

On Route194's primitive `s=1` M2 wall, write
\[
\epsilon_r(\chi):=\tau_r(\chi)/\sqrt r,
\qquad |\epsilon_r(\chi)|=1.
\]
Then
\[
\mathfrak G_{\rm prim}
=\sum_{r\asymp Q}^{sf}
\frac{\mu(r)\sqrt r}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\epsilon_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
\]
with
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad
P_1P_2=QH=N^\beta,\qquad 4/7<\beta<7/12.
\]

The root-number phase does **not** supply a fixed `N`-power gain. The reason is exact, not heuristic: primitive root-number orthogonality reconstructs the original reciprocal phase with coefficient one.

---

## 1. Exact root-number projector

For squarefree `r` and units `A,B mod r`, define
\[
K_r(A,B)
:=\frac{\sqrt r}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\epsilon_r(\chi)\overline{\chi(A)}\chi(B).
\]
Primitive-character orthogonality plus CRT gives
\[
\boxed{
K_r(A,B)
=\sum_{dm=r}\frac1{\phi(m)}
e_d\!\left(A\overline{mB}\right).
}
\tag{1.1}
\]
Therefore, after restoring the actual Route194 sign,
\[
\boxed{
\mu(r)K_r(A,B)
=\sum_{dm=r}
\frac{\mu(d)\mu(m)}{\phi(m)}
e_d\!\left(A\overline{mB}\right).
}
\tag{1.2}
\]
The `m=1,d=r` face is literally
\[
\boxed{\mu(r)e_r(A\bar B)}.
\tag{1.3}
\]
It is the original critical M2 reciprocal phase with coefficient one. Equations (1.1)--(1.3) are the root-number interpretation of Route201's exact divisor projector.

Thus root-number orthogonality is an invertible reassembly, not an extra saving.

---

## 2. Prime conductors prove pointwise saturation

For prime `r=p`, every nonprincipal character is primitive and
\[
\boxed{
K_p(A,B)=e_p(A\bar B)+\frac1{p-1}.
}
\tag{2.1}
\]
Equivalently,
\[
\boxed{
\frac1{p-1}\sum_{\chi\ne\chi_0}
\epsilon_p(\chi)\overline{\chi(A)}\chi(B)
=rac1{\sqrt p}
\left(e_p(A\bar B)+\frac1{p-1}\right).
}
\tag{2.2}
\]
Hence the root-number average has size `p^{-1/2}` for **every** unit ratio, up to `1+O(1/p)`. The square-root cancellation across characters is sharp pointwise; the Gauss amplitude `sqrt(p)` in Route194 exactly cancels it.

Moreover
\[
\mu(p)=-1
\]
is constant on this whole prime-conductor family. So there is no Möbius/root-number random-sign mechanism here.

At packet level,
\[
\boxed{
\mathfrak G_{\rm prim}^{prime}
=-\mathfrak B_{\rm phys}^{prime}+\mathfrak C_{prime},
}
\]
where the correction satisfies, after restoring `H^{-1}`,
\[
H^{-1}\mathfrak C_{prime}
\ll N^{\beta+o(1)}.
\]
Thus at critical scale the prime primitive root-number packet is simply the original prime-modulus reciprocal packet. Any power gain there would be a genuinely new physical reciprocal theorem, not root-number orthogonality.

This is a no-free-lunch equivalence, not a lower bound for the signed physical sum.

---

## 3. Exact diagonal/energy saturation

Put
\[
R_r(C)=\frac1{\phi(r)}
\sum_{\chi\bmod r}^{*}\epsilon_r(\chi)\chi(C).
\]
Since `|epsilon_r(chi)|=1`, the `chi_1=chi_2` diagonal gives exactly
\[
\boxed{
\sum_{C\in(\mathbb Z/r\mathbb Z)^*}|R_r(C)|^2
=\frac{\phi^*(r)}{\phi(r)}.
}
\tag{3.1}
\]
For prime `r=p`, this is `(p-2)/(p-1)`. Therefore the normalized root transform has unavoidable square-root `L^2` size, and multiplication by `sqrt(r)` restores unit scale. Positive root-number moments cannot cross the critical wall.

The second exact saturation face is the full-conductor Gauss-variable diagonal in (1.3): primitive orthogonality forces
\[
xB\equiv A\pmod r,
\]
which has the unique solution `x=A bar B`; its additive contribution is exactly the original reciprocal phase.

---

## 4. Functional equation moves the wall but does not lower it

For
\[
H_\chi=\sum_h a_h\overline{\chi(h)},
\qquad
\widehat a_r(x)=\sum_h a_he_r(hx),
\]
one has exactly
\[
\boxed{
\epsilon_r(\chi)H_\chi
=r^{-1/2}\sum_{x\bmod r}\widehat a_r(x)\chi(x),
}
\tag{4.1}
\]
and Parseval gives
\[
\sum_x|\widehat a_r(x)|^2=r\sum_h|a_h|^2.
\]
So the root-number/finite-functional-equation transform is unitary.

A smooth length-`H` frequency packet has dual material length
\[
X\asymp Q/H=N^{1-\beta}.
\]
Since the semiprime product length is
\[
U=QH=N^\beta,
\]
we get the exact critical identity
\[
\boxed{XU=Q^2=N.}
\tag{4.2}
\]
The full-conductor orthogonality face becomes
\[
\boxed{xp_1p_2\equiv N\pmod r,}
\]
with exactly the large-sieve-critical product length. Standard energy estimates again return `Q^2H N^{o(1)}`. Functional equation therefore gives a dual critical coordinate, not a power saving.

---

## 5. Twisting, parity and epsilon-factor reciprocity do not create a sign

The genuine completed-L root number is
\[
W(\chi)=i^{-a(\chi)}\epsilon_r(\chi),
\qquad \chi(-1)=(-1)^{a(\chi)}.
\]
Since
\[
i^{-a(\chi)}=\frac{1-i}{2}+\frac{1+i}{2}\chi(-1),
\]
it only replaces the kernel by a fixed linear combination of the two reciprocal phases with `B` and `-B`. `|W(chi)|=1`, so the exact energy saturation (3.1) remains unchanged.

Conjugating characters also does not produce opposite terms; for the true root number `W(bar chi)=overline{W(chi)}`.

For prime `p`, Jacobi sums give
\[
\epsilon(\chi\psi)
=\epsilon(\chi)\epsilon(\psi)
\frac{\sqrt p}{J(\chi,\psi)}.
\]
The quotient is a character-dependent unit phase, not a fixed sign. Twisting also changes `H_chi,P_{1,chi},P_{2,chi}`.

For coprime primitive conductors,
\[
\epsilon_{r_1r_2}(\chi_1\chi_2)
=\chi_1(r_2)\chi_2(r_1)
\epsilon_{r_1}(\chi_1)\epsilon_{r_2}(\chi_2).
\]
The cross phases do not combine with `mu(r_1r_2)` into a deterministic cancellation. Expanding them returns the projector (1.1).

The only Route194 Möbius/Gauss cancellation is the already-known **imprimitive lift** identity of G448, where the Gauss sum contributes its own `mu(s)` and cancels the outer lift sign. The present primitive `s=1` slice has no lift sign to exploit.

---

## 6. A genuine positive subfamily: real primitive characters are harmless

For odd squarefree `r` there is at most one primitive real character. Trivial estimation gives
\[
\mathfrak G_{real}
\ll Q^{3/2}H^2N^{o(1)}.
\]
After the original `H^{-1}` factor,
\[
\boxed{
\mathcal B_{real}
\ll N^{\beta+1/4+o(1)}
\le N^{5/6+o(1)}.
}
\]
So functional-equation root-number rigidity on self-dual/real characters is fixed-power negligible. The critical mass is the large family of complex primitive characters.

---

## 7. Finite checks and residual theorem

Independent finite diagnostics verified the exact projector (1.1) on 297 unit pairs for squarefree moduli
`5,7,11,15,21,35,55`, with maximum numerical error below `4.7e-15`; `|epsilon|=1` and the conjugation law were also checked to the same scale. For `p=101`, `|K_p(A,B)|` stayed between `0.9900` and `1.0100` over all unit ratios, illustrating the pointwise saturation in (2.1).

No fixed `N`-power gain for the whole primitive M2 slice is obtained. The sharp remaining target is unchanged:
\[
\boxed{
\sum_{r\asymp Q}^{sf}
\frac{\mu(r)\sqrt r}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\epsilon_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}
\ll Q^2H N^{-\eta}
}
\]
for some fixed `eta>0`, uniformly in fixed adversarial `N` and the Route125 localizers.

That would be a genuinely new joint theorem. Root-number orthogonality, functional equation, twisting identities, and epsilon-factor reciprocity do not prove it.

**Goldbach remains OPEN.**
