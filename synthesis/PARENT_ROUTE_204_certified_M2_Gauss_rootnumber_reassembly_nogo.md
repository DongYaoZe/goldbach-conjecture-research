# Parent Route204 — certified primitive M2 Gauss/root-number reassembly no-free-lunch

Date: 2026-08-30
Status: **CERTIFIED STRUCTURAL NO-GAIN LEMMA / SHARPENED M2 TARGET. Goldbach OPEN.**

Inputs:
- G462 frozen SHA-256 `5cf953e51d31926570b17b32aecc861bd22e8548f89b6667c71885613e301392`;
- G463 frozen SHA-256 `292a9944c5be4213ee831311fe7609eaa3dfd554ccb059368cebd0ee105fb471`.

For squarefree primitive conductor \(r\) define
\[
K_r(a,b)=\sum_{\chi\bmod r}^{*}\tau_r(\chi)\chi(a)\overline{\chi(b)}.
\]
G462 proves the exact divisor formula
\[
\boxed{
K_r(a,b)=\sum_{d\mid r}\phi(d)
 e_d\!\left(b\bar a\,\overline{r/d}\right).
}
\]
Equivalently, writing \(t=r/d\),
\[
\boxed{
\frac{K_r(a,b)}{\phi(r)}
=e_r(b\bar a)
+
\sum_{\substack{t\mid r\\t>1}}
\frac1{\phi(t)}e_{r/t}(b\bar a\bar t).
}
\]
Thus, inside Route194's primitive M2 moment, the top divisor \(t=1\) is **literally the original physical reciprocal phase**
\[
e_r(Nh\overline{p_1p_2}).
\]
For prime conductor \(p\), the identity simplifies to
\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\tau_p(\chi)\chi(a)\overline{\chi(b)}
=e_p(b\bar a)+\frac1{p-1}.
\]
So a linear average of normalized Gauss/root-number phases is not an independent random source: it reassembles the additive reciprocal kernel plus a power-small principal-removal correction.

G463 gives the complementary exact primitive-projector coordinate
\[
\mathfrak G_{\rm prim}
=
\sum_{dm\asymp Q}^{sf}\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h,p_1,p_2}W_{dm,h}(p_1,p_2)
 e_d(Nh\overline{mp_1p_2}),
\]
whose \(m=1\) face is again exactly the original physical M2 packet. The two derivations are inverse views of the same obstruction.

Two additional guardrails follow.

1. On the prime-conductor subfamily \(r\asymp Q\), \(\mu(r)=-1\) identically. Therefore no fixed-power saving can be explained solely by treating the surviving conductor sign \(\mu(r)\) as a random modulus sign.
2. Additive reciprocity maps the physical primitive packet to the balanced-semiprime-modulus inverse family
\[
\boxed{
\sum_{u=p_1p_2\asymp U}c_u
\sum_{h\asymp H}a_h
\sum_{r\asymp Q}\mu(r)b_r e_u(-Nh\bar r),
\qquad U=QH.
}
\]
The inverse-variable length \(Q\) times the physical frequency length \(H\) is exactly the modulus length \(U\). This is another critical conservation identity, not an overdetermined range.

Current arbitrary-composite multiplicative-coefficient Kloosterman estimates provide at most logarithmic strength in this geometry; prime-modulus power theorems do not apply to the full balanced semiprime modulus \(u=p_1p_2\). Completing a physical variable to access modern complete-Kloosterman machinery creates the already-audited full dual-frequency family and restores the critical energy.

Hence Route194's minimal open theorem remains genuinely joint: any fixed positive power saving in the near-primitive Gauss moment, or equivalently in the balanced-semiprime-modulus Möbius inverse family above, deletes M2. Root-number orthogonality, conductor Möbius sign alone, or invertible primitive-projector reassembly do not supply that gain.
