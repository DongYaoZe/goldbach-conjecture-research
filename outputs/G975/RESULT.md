# G975 RESULT — pre-Cauchy half-material theorem for U1 A0

Date: 2026-09-01  
Durable logical session: `s_0c99b302a9d7eb52772c90da`

## Verdict

\[
\boxed{\textbf{NO PROOF OF THE REQUIRED }H^{-1/2}\textbf{ GAIN; THE MISSING OPERATOR IS NOW SHARPLY IDENTIFIED.}}
\]

G975 returns to G924's exact pre-Cauchy target, before the Stage-A Archimedean volume split and before the Stage-B prime-residual split.  It keeps the physical one-count, the actual material Poisson coefficient, the reciprocal phase, and the fixed adversarial target `N`.

Three concrete conclusions are proved.

1. **Poisson cannot itself provide the missing square root.**  At the physical scale the normalized material Fourier sum is exactly the original one-point progression sample.  Since `F<q` by a fixed power, an individual material fiber is naturally of constant size, not `H^{-1/2}`.  Any half-material theorem must therefore exploit correlation with the outer reciprocal/modulus variables before positivity.

2. **The prime-residual A0 zero shift is much cleaner than the generic G562 obstruction.**  On the literal G917 prime-residual packet, the equation
   \[
   h_2r_1p_1=h_1r_2p_2
   \]
   is exactly diagonal:
   \[
   \boxed{h_1=h_2,\quad r_1=r_2,\quad p_1=p_2.}
   \]
   Thus the generic proportional zero-shift family from G562 does **not** survive on this prime-residual A0 subpacket.  The live A0 difficulty is genuinely the nonzero bounded-shift / nonzero-numerator family.

3. **The natural spectral completion lands on a critical but highly structured sparse-numerator problem which current complete-Kloosterman bilinear theorems do not close.**  In the Type-I geometry which creates G924's post-`4/7` wall, after opening the material pair before the destructive Cauchy step, the incomplete reciprocal modulus is
   \[
   C\asymp R G^2=N^{2-2\beta},
   \]
   while the determinant numerator has length
   \[
   U:=HG=N^{1-\beta}=C^{1/2}.
   \]
   Its physical support contains only about `H^2=R` determinant values coming from
   \[
   u=h_1m_2-h_2m_1,
   \]
   not a generic dense interval of length `C^{1/2}`.  The dual completion length is
   \[
   B=C/P=N^{2-3\beta},
   \qquad
   \frac{U}{H^2}=\frac GH=B.
   \]
   This exact identity shows that the physical determinant image lives at the critical sparse sampling density matching the completion scale.

A source-level audit of the 2026 Blomer--Pascadi/Pascadi complete-Kloosterman bounds shows why they do not directly exploit this geometry.  Treating the numerator as an arbitrary interval coefficient and completing the hard-modulus interval pays an unavoidable Hilbert completion factor `C^{1/4}` relative to the old termwise incomplete-Weil estimate.  The strongest directly available factorization saving from Pascadi's theorem on the physical squarefree factorization `C=r m_1m_2` is only
\[
C^{-\sigma(\beta)+o(1)},
\qquad
\sigma(\beta)=\frac{3-4\beta}{24(1-\beta)}
\in\left[\frac1{15},\frac5{72}\right],
\]
whereas merely improving the termwise route through this black-box completion would require `sigma>1/4`.  Delivering the full G924 `H^{-1}` energy gain through that black-box architecture would require
\[
\sigma\ge \frac14+\frac{\beta-1/2}{2-2\beta}
\in\left[\frac13,\frac7{20}\right].
\]
Thus the 2026 theorem is quantitatively and structurally the wrong black box here, despite being genuinely strong in dense bilinear problems.

The sharp successor exposed by G975 is not “another Poisson transform” and not “apply a generic bilinear Kloosterman theorem”.  It is a **sparse determinant-restriction / pre-Cauchy dispersion theorem** which retains the actual pushforward
\[
(h_1,h_2)\mapsto h_1m_2-h_2m_1
\]
through the incomplete reciprocal sum and proves diagonal-scale energy for the nonzero numerator family, before the Stage-A/B split.  Such a theorem would yield the required `H^{-1}` gain in the opened energy and hence `H^{-1/2}` before the outer square root.  No frozen project input or audited primary theorem currently proves it.

Finally, G919 remains an independent guardrail: a standard circle/spectral theorem whose major arcs first collapse the exact divisor/projector resonance to its CRT density simply reconstructs A0.  Therefore any successful G975 successor must either work in the pre-Cauchy Type-I packet before that collapse, or control the signed resonant-major family simultaneously.  A minor/nonzero-spectrum estimate alone is not a proof of A0 cancellation.

\[
\boxed{\textbf{U1 A0 remains OPEN. U1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency and chronology gate

The following project results were read only after their frozen `RESULT.md` and hash sidecar had been checked:

```text
acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  outputs/G924/RESULT.md
eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee  outputs/G562/RESULT.md
ef1308095a32a1b2b6a8fa9cad88e1d7b40ce2a25137410e8d84e10275494248  outputs/G720/RESULT.md
1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099  outputs/G815/RESULT.md
41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028  outputs/G864/RESULT.md
4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  outputs/G917/RESULT.md
2fa0624219a34d52103900431b7a78c30800d42eb1822131bf06410bf377b7da  outputs/G919/RESULT.md
d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69  outputs/G923/RESULT.md
```

Protocol and task hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
8d8dc831e0edce096d05d8eeae31ff5cd46985f96ebb80a2b9a0c5b12081b4df  tasks/G975.md
```

Primary sources inspected directly for the theorem-interface audit:

```text
23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e  Irving source TeX
77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400  Blomer--Pascadi 2026 main.tex
```

No external theorem is used to prove a positive G975 closure.  The external sources are used only for exact interface/no-go comparison.  Hence G975 does not depend on an unverified external theorem for its new proved statements.

Fixed adversarial even `N` is retained throughout.  There is no target average.  No Möbius, kappa, or root-number sign is recreated after positivity.

---

## 2. Exact G924 target

Put
\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad
H=P/Q_0=N^{\beta-1/2},
\]
\[
R=H^2=N^{2\beta-1},\qquad
G=Q_0/R=N^{3/2-2\beta},
\qquad RG=Q_0.
\tag{2.1}
\]

G924 identifies the remaining Type-I exponent, at zero Vaughan width, as
\[
E_I(\beta)=\frac{7\beta}{2}-1.
\tag{2.2}
\]
Above `beta=4/7` its excess over the target exponent `1` is
\[
\Delta_I=\frac{7\beta}{2}-2.
\tag{2.3}
\]
If a theorem applied before the destructive Cauchy/positivity step preserves an amplitude gain `H^{-theta}`, the new frontier is
\[
\beta<\frac{4-\theta}{7-2\theta}.
\tag{2.4}
\]
For `theta=1/2`,
\[
\boxed{\beta<7/12.}
\tag{2.5}
\]
Equivalently the improved Type-I exponent would be
\[
E_I^{(1/2)}=3\beta-\frac34<1
\quad\Longleftrightarrow\quad
\beta<\frac7{12}.
\tag{2.6}
\]

Thus the G975 task is genuinely an **energy-level `H^{-1}` theorem before the outer square root**, not a request for another logarithm.

---

## 3. Poisson is exact physical sampling, not a half-material estimate

Frozen G864 gives the literal pre-Poisson identity
\[
\sum_{f\equiv r\pmod q}W(f/F)
=
\frac Fq\sum_{h\in\mathbb Z}
\widehat W(hF/q)e(hr/q).
\tag{3.1}
\]
Writing
\[
H_q=q/F,
\]
this is
\[
\boxed{
H_q^{-1}\sum_h\widehat W(h/H_q)e(hr/q)
=
\sum_{f\equiv r\pmod q}W(f/F).
}
\tag{3.2}
\]
On the U1 physical scales `q~Q0` and `F=N/P`,
\[
H_q\asymp H,
\qquad
\frac Fq\asymp H^{-1}.
\tag{3.3}
\]
Moreover `beta>1/2` implies
\[
F=N^{1-\beta}<N^{1/2}\asymp q
\tag{3.4}
\]
by a fixed power on a compact strict cell.  Therefore on any fixed compact `f/F` support interval, each residue class modulo `q` contains only `O(1)` physical integers; after the usual small partition it contains at most one.

Consequently the right side of (3.2) is naturally `O(1)` and can be a nonzero constant-size sample.  There is no uniform implication
\[
H_q^{-1}\sum_h\widehat W(h/H_q)e(hr/q)
\ll H^{-1/2}
\tag{3.5}
\]
for an individual physical fiber.

This proves a useful no-go:

> **Lemma G975.A — material Poisson sampling obstruction.**  The physical `H^{-1}` normalization is exactly the Poisson Jacobian `F/q`; reversing Poisson returns the one-point physical progression sample.  No further `H^{-1/2}` may be charged to Poisson, Parseval, or the identity `sum_h c_h=0` without using an additional outer arithmetic correlation.

This is fully compatible with G924's reverse-Poisson equation
\[
qb+nf=N:
\tag{3.6}
\]
reverse Poisson is an exact reassembly of the fixed-target fiber, not a cancellation theorem.

**Classification:** exact algebra + frozen G864 input.

---

## 4. New prime-residual A0 zero-shift rigidity

G562's generic squarefree residual analysis found a proportional zero-shift family.  That warning is correct for generic composite residuals.  The later G917 A0 packet is more special: its residuals are primes
\[
r_i\asymp R,
\qquad r_i\ \text{prime},
\tag{4.1}
\]
and the giant factors are primes
\[
p_i\asymp G.
\tag{4.2}
\]
On the strict U1 range `beta<7/12<3/5`, the scale relations imply
\[
R/H=H\to\infty,
\tag{4.3}
\]
and
\[
\frac G{HR}=N^{3-5\beta}\to\infty.
\tag{4.4}
\]
After a fixed polylogarithmic material collar, for sufficiently large `N` we therefore have
\[
p_i>|h_j|r_k,
\qquad r_i>|h_j|.
\tag{4.5}
\]

Suppose the bounded-shift determinant has zero shift:
\[
h_2r_1p_1=h_1r_2p_2.
\tag{4.6}
\]
If `p_1!=p_2`, primality and (4.5) force `p_1` to divide one of `h_1,r_2,p_2`, impossible.  Hence `p_1=p_2`.  Cancelling it gives
\[
h_2r_1=h_1r_2.
\tag{4.7}
\]
If `r_1!=r_2`, then prime `r_1` divides `h_1r_2`; by (4.5) it divides neither factor.  Hence `r_1=r_2`, and then `h_1=h_2`.

Thus
\[
\boxed{
 h_2r_1p_1=h_1r_2p_2
 \Longrightarrow
 (h_1,r_1,p_1)=(h_2,r_2,p_2)
}
\tag{4.8}
\]
on the prime-residual A0 cell.

> **Lemma G975.B — prime-residual zero-shift diagonalization.**  The literal `k=0` collision family on G917's prime-residual A0 packet is exactly diagonal.  The generic proportional family of G562 is absent there.

This does **not** prove A0 small.  G917's A0 is precisely the nonzero bounded-shift family `0<|k|=O(1)`, and a fixed-modulus character/Gram argument still pays its conductor normalization.  Lemma G975.B only removes the old zero-shift geometry as the explanation for failure on the prime-residual A0 branch.

**Classification:** new exact arithmetic lemma.

---

## 5. Where the Type-I half-material theorem would have to act

Irving's primary Type-I proof starts from
\[
W_{a,q}
=
\sum_{\ell\sim L}\alpha_\ell
\sum_{m\sim M}e_q(a\overline{\ell m}),
\tag{5.1}
\]
with the long Type-I coefficient equal to `1`, and obtains
\[
\sum_{q\sim Q}|W_{a,q}|
\ll (LM+Q^{3/2}L)(aQ)^\epsilon.
\tag{5.2}
\]
In the G721/G815 physical attachment,
\[
Q=P,
\qquad LM=Q_0,
\tag{5.3}
\]
and at the critical zero-Vaughan-width edge
\[
L\asymp R,
\qquad M\asymp G.
\tag{5.4}
\]
The bad source term is therefore
\[
P^{3/2}R,
\tag{5.5}
\]
which is exactly exponent (2.2).

To retain material cancellation one must replace the pointwise numerator `a=Nh` by the physical signed family before the Cauchy step in Irving's proof.  Opening that Cauchy creates pairs `(h_1,m_1),(h_2,m_2)`.  Additive reciprocity gives an incomplete reciprocal sum over the hard modulus with completion modulus
\[
C=\ell m_1m_2
\asymp R G^2.
\tag{5.6}
\]
The nonzero numerator is, up to fixed gcd factors and the fixed target `N`,
\[
u=h_1m_2-h_2m_1.
\tag{5.7}
\]
This is exactly the G562 numerator family, now kept as a family rather than bounded term by term.

At the physical equality scales,
\[
\boxed{C\asymp RG^2=N^{2-2\beta}.}
\tag{5.8}
\]
The determinant numerator interval has length
\[
\boxed{U:=HM=HG=N^{1-\beta}=C^{1/2}.}
\tag{5.9}
\]
This square-root-conductor identity is exact at power scale, not a numerical coincidence.

The hard interval has length `P<C`, so smooth completion has dual length
\[
\boxed{B:=C/P=N^{2-3\beta}.}
\tag{5.10}
\]
Finally
\[
\boxed{
\frac{U}{H^2}
=\frac{HG}{H^2}
=\frac GH
=N^{2-3\beta}
=B.
}
\tag{5.11}
\]
Thus the `H^2` physical determinant values occupy a `C^{1/2}`-length interval at average spacing exactly equal to the completion frequency length.

This is the central G975 structural observation.

---

## 6. The determinant pushforward is not a generic dense coefficient

For fixed `m_1,m_2`, define
\[
\alpha_u
:=
\sum_{h_1m_2-h_2m_1=u}
 c_{h_1}\overline{c_{h_2}}\,\Xi(h_1,h_2),
\tag{6.1}
\]
where `Xi` denotes the inherited bounded smooth/local factors before any new positivity.

If `g=(m_1,m_2)` and `m_i=g a_i` with `(a_1,a_2)=1`, two pairs in the same fiber differ by
\[
\Delta h_1=a_1t,
\qquad
\Delta h_2=a_2t.
\tag{6.2}
\]
Hence the fiber multiplicity is at most
\[
1+O(Hg/M).
\tag{6.3}
\]
In particular on the generic small-gcd family, and exactly for distinct giant primes with `M>H`, the determinant map is injective up to `O(1)` and
\[
\|\alpha\|_2\ll H\,L^{O(1)}.
\tag{6.4}
\]
The support cardinality is only `O(H^2)`, while the ambient interval length is `U=C^{1/2}`.

A theorem which first replaces this pushforward by an arbitrary coefficient sequence on the full interval of length `C^{1/2}` discards the most promising source of the missing material gain.

There is also a real near-diagonal warning: if `m_1` and `m_2` are very close, the line `h_1=h_2` produces values
\[
u=h(m_2-m_1)
\tag{6.5}
\]
which can cluster far more tightly than the average spacing (5.11).  Therefore the needed sparse theorem is not a trivial spacing lemma; it must retain the determinant geometry or split near-diagonal slope pairs separately.

**Classification:** exact fiber algebra / candidate analytic resource.

---

## 7. Why generic complete-Kloosterman bilinear completion loses the resource

Let
\[
K_I(u;C)=
\sum_{q\in I\atop(q,C)=1}
\Phi(q/P)e_C(Nu\overline q),
\qquad |I|\asymp P.
\tag{7.1}
\]
Completing the smooth `q` interval gives
\[
K_I(u;C)
=
\frac1C\sum_{b\bmod C}
\widehat\Phi_C(b)S(Nu,b;C),
\tag{7.2}
\]
where the significant frequencies have length `B=C/P` and
\[
\|\widehat\Phi_C\|_2
\asymp (CP)^{1/2}
\tag{7.3}
\]
at power scale.  Equivalently, significant coefficients have size `P` over `B` frequencies and
\[
P\sqrt B=\sqrt{CP}.
\tag{7.4}
\]

Suppose optimistically that the physical numerator pushforward already has the best generic norm
\[
\|\alpha\|_2\ll H.
\tag{7.5}
\]
A complete-Kloosterman bilinear theorem of schematic strength
\[
\sum_{u,b}\alpha_u\gamma_bS(Nu,b;C)
\ll
\|\alpha\|_2\|\gamma\|_2 C^{1-\sigma+o(1)}
\tag{7.6}
\]
then gives after the `1/C` completion factor
\[
\boxed{
\sum_u\alpha_uK_I(u;C)
\ll
H(CP)^{1/2}C^{-\sigma+o(1)}.
}
\tag{7.7}
\]

By contrast, applying the old incomplete-Weil bound termwise to the `H^2` material pairs costs
\[
H^2 C^{1/2+o(1)}.
\tag{7.8}
\]
The ratio of (7.7) to (7.8) is
\[
\frac{P^{1/2}}H C^{-\sigma}.
\tag{7.9}
\]
But from (2.1) and (5.8),
\[
\boxed{
\frac{P^{1/2}}H=C^{1/4}.
}
\tag{7.10}
\]
Therefore
\[
\boxed{
\frac{\text{generic completed bilinear bound}}
{\text{termwise incomplete-Weil bound}}
=C^{1/4-\sigma+o(1)}.
}
\tag{7.11}
\]
A black-box complete bilinear theorem must save **more than `C^{-1/4}` merely to improve the old termwise route**.  The Hilbert gain from replacing `H^2` by `H` is swallowed by the `sqrt(CP)` norm of the dual completion coefficients.

To obtain the full desired energy gain `H^{-1}`, write
\[
H=C^{a(\beta)},
\qquad
a(\beta)=\frac{\beta-1/2}{2-2\beta}
\in\left(\frac1{12},\frac1{10}\right)
\tag{7.12}
\]
on the strict post-`4/7` strip.  Then (7.11) would need
\[
C^{1/4-\sigma}\le C^{-a(\beta)},
\]
i.e.
\[
\boxed{
\sigma\ge\frac14+a(\beta)
\in\left[\frac13,\frac7{20}\right].
}
\tag{7.13}
\]
This is the quantitative black-box threshold.

---

## 8. Primary-source audit: Blomer--Pascadi / Pascadi is far below the black-box threshold

The current cached primary source of Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters* (arXiv:2607.24311 source), was read directly.

Its general theorem gives, for arbitrary modulus `C`, arbitrary coefficient sequences on intervals of lengths `M,N`,
\[
\sum_{m,n}\alpha_m\beta_nS(am,n;C)
\ll
\|\alpha\|_2\|\beta\|_2C^{1+o(1)}H(M,N,C),
\tag{8.1}
\]
with the explicit `H` printed in its Theorem `bilinear-forms-general`.  At the G975 lengths
\[
M=C^{1/2},
\qquad
N=B=C^\rho,
\qquad
\rho=\frac{2-3\beta}{2-2\beta}
\in\left[\frac3{10},\frac13\right],
\tag{8.2}
\]
the first branch is already only `C^{-1/32+o(1)}`; the other displayed branches are not remotely at the `C^{-1/4-a}` scale required by (7.13).

The stronger factorization-sensitive theorem quoted there from Pascadi is
\[
\sum_{m,n}\alpha_m\beta_nS(am,n;C)
\ll
\|\alpha\|_2\|\beta\|_2C^{1+o(1)}G(M,N,C,d)^{1/6},
\tag{8.3}
\]
for `C=dd'e`, `d'|d`, `(d,e)=1`, with
\[
G=
\frac{dMN(M^2+N^2)}{C^3}
+
\frac{f(M^2+N^2)}{C^2}
+
\frac f{d^2},
\tag{8.4}
\]
where `f^2|Cd` is maximal.

On the generic physical squarefree modulus
\[
C=r m_1m_2,
\tag{8.5}
\]
choose `d=m_1` or equivalently the complementary `d=r m_1`.  Since `C` is squarefree, `d'=1` and `f=d`.  Put
\[
\delta_p=rac{\log G}{\log C}
=rac{3/2-2\beta}{2-2\beta}
\in\left[\frac25,\frac5{12}\right].
\tag{8.6}
\]
At (8.2), the dominant term in (8.4) is `C^{-delta_p}` (or the complementary symmetric term), so the best direct factorization saving obtained this way is
\[
\boxed{
\sigma(\beta)=\frac{\delta_p}{6}
=rac{3-4\beta}{24(1-\beta)}
\in\left[\frac1{15},\frac5{72}\right].
}
\tag{8.7}
\]
This is genuinely nontrivial, but
\[
\frac5{72}<\frac14,
\tag{8.8}
\]
so by (7.11) the generic completed bilinear attachment is actually weaker, at power scale, than the old termwise incomplete-Weil treatment.  It is much farther from (7.13).

The balanced theorem's celebrated `C^{-1/32}` square-root-range saving does not alter this conclusion: G975 has only one dense ambient interval of length `C^{1/2}` and a much shorter completion interval `B=C^rho`; more importantly, the desired resource is the **sparse determinant image inside the `C^{1/2}` ambient interval**, which a generic interval theorem does not see.

No claim is made that the Blomer--Pascadi/Pascadi technology is intrinsically incapable of contributing to a future proof.  The proved statement is narrower: its presently printed arbitrary-coefficient complete bilinear interface, attached by standard completion, does not produce G924's half-material gain.

**Classification:** primary-source theorem statement + exact G975 exponent substitution / no-go.

---

## 9. Why a standard circle/spectral minor theorem is also insufficient

G919 already performed the exact pre-Stage-A circle reconstruction.  It found that the actual material coefficient annihilates genuinely nonprincipal small-denominator material modes, but the exact primitive/local divisor projectors contain resonant states on which those modes become principal.  Abel/CRT sampling then reconstructs the same local constant which appears later as A0.

Therefore a theorem of the form
\[
\text{“nonzero/minor spectrum is small”}
\tag{9.1}
\]
does not by itself prove the pre-Cauchy A0 cancellation.  If its major term first replaces the resonant family by uniform local density, A0 has already been recreated.

G975's sparse determinant route is potentially different because it acts at the Type-I pre-Cauchy energy before the Stage-A/B split.  But any global theorem which passes through a standard circle major/minor decomposition must also verify that it has not paid the resonant-major main identified by G919.

This is a chronology constraint, not a heuristic objection.

---

## 10. Sharp successor theorem

The failed generic completion suggests a substantially sharper target than G924's informal phrase “save half the material family”.

Fix one legal Type-I cell before Stage A and Stage B, one fixed small/grouped `ell`, and one long pair `m_1,m_2~G`.  Put
\[
C=\ell m_1m_2,
\qquad
\mathcal D(m_1,m_2)
=
\{h_1m_2-h_2m_1:\ |h_i|\asymp H\}.
\tag{10.1}
\]
Let `alpha_u` be the exact physical determinant pushforward (6.1), including the actual Poisson coefficients and every still-linear local/one-count factor.  Define the incomplete reciprocal transform
\[
K_I(u;C)
=
\sum_{q\sim P\atop(q,C)=1}
\omega(q/P)e_C(Nu\overline q),
\tag{10.2}
\]
with the exact interval/Stieltjes variants required by G815.

A sufficient successor is a uniform **sparse determinant restriction estimate** of diagonal energy size, for example
\[
\boxed{
\left|\sum_{u\in\mathcal D(m_1,m_2)}
\alpha_uK_I(u;C)\right|
\ll
H\,C^{1/2}L^{C_0},
}
\tag{10.3}
\]
after the standard gcd/near-diagonal exceptional decomposition, or any integrated theorem which gives the same `H^{-1}` improvement over the `H^2 C^{1/2}` termwise energy.

Equivalently, a stronger but very transparent sufficient statement is
\[
\boxed{
\sum_{u\in\mathcal D(m_1,m_2)}
|K_I(u;C)|^2
\ll C\,L^{C_0}
}
\tag{10.4}
\]
for the physical weighted determinant image, together with the fiber bound (6.4).  Cauchy in `u` would then give (10.3).

The theorem must retain:

- fixed adversarial `N`;
- actual material `c_h`, not arbitrary signs created later;
- deterministic residual/Vaughan one-count;
- exact reciprocal phase;
- gcd fibers, especially large `(m_1,m_2)`;
- the near-diagonal slope family `m_1\approx m_2`;
- interval/Stieltjes uniformity in the hard modulus;
- no target averaging;
- no reuse of Möbius/kappa/root-number signs after positivity.

If (10.3) survives restoration uniformly on every compact `4/7<beta<7/12` cell, it supplies exactly the missing `H^{-1}` energy resource and therefore the G924 `H^{-1/2}` amplitude gain.

For the later A0 formulation, the prime-residual Lemma G975.B says the literal zero shift needs only diagonal bookkeeping; the substantive target is the nonzero bounded-shift family.  If the proof is reorganized through circle major/minor arcs rather than the pre-Cauchy Type-I operator, G919's signed resonant-major functional must be incorporated in the same theorem.

No present frozen input proves (10.3) or (10.4).

---

## 11. Diagnostic exponent ledger

The diagnostic checker `outputs/G975/CHECKER.py` verifies with exact rational arithmetic:

1. `C=RG^2` has exponent `2-2 beta`;
2. `U=HG` has exponent `1-beta=C/2`;
3. `B=C/P` has exponent `2-3 beta`;
4. `U/H^2=B` exactly;
5. `P^{1/2}/H=C^{1/4}` exactly;
6. the G924 half-material frontier is `beta=7/12`;
7. `rho=log_C B` ranges from `1/3` at `beta=4/7` to `3/10` at `7/12`;
8. `a=log_C H` ranges from `1/12` to `1/10`;
9. Pascadi physical factorization saving `sigma=delta_p/6` ranges from `5/72` to `1/15`;
10. `sigma<1/4` throughout, while the full black-box half-material threshold `1/4+a` ranges from `1/3` to `7/20`.

The checker also performs a finite prime-scale toy verification of Lemma G975.B under the strict size inequalities.  It is diagnostic only; the proof is Section 4.

---

## 12. Claim ledger

| Claim | G975 status |
|---|---|
| G924 `H^{-1/2}` would bridge the post-`4/7` Type-I strip to `7/12` | **frozen proved exponent ledger** |
| reverse Poisson alone gives such a gain | **NO** |
| normalized material Poisson sum equals original one-point progression sample | **PROVED EXACTLY** |
| individual physical material fibers are uniformly `H^{-1/2}` | **NO / false as a generic Poisson consequence** |
| generic G562 composite-residual zero-shift is diagonal | **NO** |
| G917 prime-residual A0 zero-shift is exactly diagonal | **NEW PROVED LEMMA** |
| live prime-residual A0 issue is nonzero bounded shift | **YES** |
| Type-I completion modulus is `C=RG^2=N^{2-2beta}` | **PROVED scale identity** |
| determinant numerator ambient length is `HG=C^{1/2}` | **NEW emphasized exact identity** |
| physical determinant support cardinality is `O(H^2)` before gcd fibers | **PROVED** |
| average determinant spacing equals completion length `B=C/P=G/H` | **PROVED exact identity** |
| generic completed bilinear attachment pays `C^{1/4}` relative tax | **PROVED norm/exponent ledger** |
| Blomer--Pascadi general complete bilinear theorem closes G975 | **NO** |
| Pascadi factorization-sensitive theorem closes G975 | **NO; best direct physical saving only `C^{-1/15}` to `C^{-5/72}`** |
| a sparse determinant-restriction theorem such as (10.3) would give the missing material resource | **SHARP SUFFICIENT SUCCESSOR** |
| standard circle minor theorem alone removes A0 | **NO / G919 major-resonance guardrail** |
| pre-Cauchy `H^{-1/2}` theorem | **OPEN** |
| U1 A0 | **OPEN** |
| U1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Bottom line

G975 does not produce the requested half-material theorem, but it narrows the analytic wall considerably.

Poisson is not the missing mechanism: the normalized material transform is exactly the original physical sample.  On the later prime-residual A0 packet, the old proportional zero-shift obstruction disappears completely and the zero shift is literal diagonal.  The remaining pre-Cauchy obstruction is therefore a nonzero determinant-numerator dispersion problem.

At the dangerous Type-I scales the completed modulus is `C=RG^2`, the numerator ambient interval is **exactly** `C^{1/2}`, but the physical determinant image contains only `H^2` points with average spacing equal to the completion scale `C/P`.  That sparse two-dimensional pushforward is precisely the information lost by present arbitrary-coefficient complete-Kloosterman bilinear theorems.  Standard completion then introduces a `C^{1/4}` Hilbert tax, and the strongest directly attachable 2026 factorization saving is far too small.

Hence the next mathematically honest target is a sparse determinant-restriction / incomplete-Kloosterman dispersion theorem which operates before the Stage-A/B split and keeps the physical determinant image intact.  Proving that theorem at diagonal energy scale would realize G924's `H^{-1/2}` resource.  At present it is open.

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]
