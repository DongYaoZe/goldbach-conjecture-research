# G463 RESULT — primitive Gauss reassembly is an exact divisor projector, not a new spectral saving

Date: 2026-08-30
Durable child: `goldbach-g463-260830`

## Verdict

**Exact positive structural reassembly + hostile no-gain certificate. No M2 deletion. Goldbach remains OPEN.**

For the Route194 primitive `s=1` critical moment
\[
\mathfrak G_{\rm prim}
=\sum_{r\sim Q}^{sf}\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
\]
with
\[
Q=N^{1/2},\quad H=N^{\beta-1/2},\quad P_1P_2=QH=N^\beta,
\quad 4/7<\beta<7/12,
\]
expanding the Gauss sum and applying **primitive-character orthogonality before any positive moment** is completely legal and yields an exact new coordinate system.

But it does not create a power saving. The resulting divisor projector contains the original critical M2 reciprocal packet as an exact face.

---

## 1. Exact primitive-character reassembly

For units `A,B mod r`, Möbius inversion on character conductors gives
\[
\boxed{
\sum_{\chi\bmod r}^{*}\chi(A)\overline{\chi(B)}
=\sum_{d\mid r}\mu(r/d)\phi(d)1_{A\equiv B\pmod d}.
}
\tag{463.1}
\]

Expand
\[
\tau_r(\chi)=\sum_{x\bmod r}^{*}\chi(x)e_r(x).
\]
Take `A=xp_1p_2`, `B=Nh`, and write `r=dm`. Since `r` is squarefree, `(d,m)=1`. CRT gives
\[
\boxed{
\sum_{x\bmod r}^{*}e_r(x)
1_{xp_1p_2\equiv Nh\pmod d}
=\mu(m)e_d\!\left(Nh\overline{mp_1p_2}\right).
}
\tag{463.2}
\]

The Möbius factor in (463.2) cancels the projector factor `mu(r/d)=mu(m)`. Consequently
\[
\boxed{
\mathfrak G_{\rm prim}
=\sum_{dm\asymp Q}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W_{dm,h}(p_1,p_2)
 e_d\!\left(Nh\overline{mp_1p_2}\right),
}
\tag{463.3}
\]
with all inherited coprimalities and Route125 smooth localizers.

This identity is exact for squarefree composite moduli; no prime-modulus simplification is used.

`checker.py` verifies (463.1)--(463.3) for 216 unit-pairs over squarefree composite moduli `15,21,35,55,65,77`, with maximum numerical error below `4.4e-13`.

---

## 2. The original M2 packet survives as the exact `m=1` face

Set `m=1` in (463.3). One obtains
\[
\boxed{
\sum_{d\sim Q}^{sf}\mu(d)
\sum_{h,p_1,p_2}
W_{d,h}(p_1,p_2)e_d(Nh\overline{p_1p_2}),
}
\tag{463.4}
\]
which is exactly the original physical primitive M2 reciprocal packet before character completion.

Therefore
\[
\boxed{
\mathfrak G_{\rm prim}=\mathfrak B_{\rm phys}+\mathfrak C_{\rm proper}.
}
\tag{463.5}
\]
The proper-divisor correction is precisely what compensates for discarding imprimitive characters; all-character completion followed by conductor splitting is the inverse coordinate change.

This gives a sharp no-free-lunch statement:

> **Gauss expansion + primitive orthogonality is an exact invertible reassembly. Any argument which estimates the divisor faces separately and positively must still estimate the original critical M2 face.**

G448 already proves polynomial conductor-quotient sectors power-small. Thus, at fixed-power resolution, the only proper faces that can remain relevant are near-primitive/subpower quotients, matching Route194's existing critical localization.

---

## 3. Additive reciprocity does not produce an off-the-shelf spectral theorem

For `(d,mp_1p_2)=1`,
\[
\boxed{
e_d(Nh\overline{mp_1p_2})
=e_{mp_1p_2}(-Nh\bar d)
 e\!\left(\frac{Nh}{dmp_1p_2}\right).
}
\tag{463.6}
\]
The second factor is smooth on a dyadic block. Put
\[
c=mp_1p_2\asymp mQH,\qquad D=Q/m.
\]
Then the hard part is an incomplete reciprocal sum
\[
\sum_{d\asymp D}\mu(d)a_d e_c(-Nh\bar d).
\tag{463.7}
\]

Completing `d mod c` gives exactly
\[
\boxed{
\frac1c\sum_{k\bmod c}\widehat a(k)S(k,-Nh;c),
\qquad
\widehat a(k)=\sum_{d\asymp D}\mu(d)a_de_c(-kd).
}
\tag{463.8}
\]
So complete Kloosterman sums do appear, but the theorem interface is wrong.

### First obstruction: the dual Möbius family is full

Because the coefficient contains `mu(d)`, its finite Fourier transform has no smooth derivative decay. There is no legal truncation of `k` to `c/D`; Parseval only controls the full `c`-frequency family. Existing Blomer--Pascadi/Pascadi fixed-modulus bilinear Kloosterman theorems do not include this additional full Möbius-Fourier family together with the varying modulus `c=mp_1p_2`.

### Second obstruction: even the fantasy short dual is far too short

Suppose favorably that `mu(d)` behaved like a smooth coefficient and allowed truncation at `c/D`. In the critical near-primitive range `m=N^{o(1)}`,
\[
\frac cD=m^2H=N^{\beta-1/2+o(1)}.
\]
Since `c=N^{\beta+o(1)}`,
\[
\frac cD=c^{\theta+o(1)},
\qquad
\boxed{\theta=1-\frac1{2\beta}\in(1/8,1/7).}
\tag{463.9}
\]
The physical `h` length is the same scale.

By contrast, the audited modern complete-Kloosterman Type-II results concern much longer argument ranges; for example Blomer--Pascadi's 2026 general-modulus theorem becomes nontrivial from roughly `c^(13/28+epsilon)` and has its critical strength near square-root length. Thus even a fictitiously truncated `(k,h)` family lies far outside the theorem range.

Hence no literal Kuznetsov/trace-formula or 2025--26 complete-Kloosterman theorem currently closes (463.7).

---

## 4. Fixed target and normalization

All identities are pointwise in the fixed adversarial even integer `N`. The primitive support has `(Nh,r)=1`; no target average is substituted.

The full material frequency family `h~H` remains inside every expression. The original Route125 Poisson prefactor is still
\[
\boxed{H^{-1}.}
\]
Therefore the unnormalized theorem target remains any fixed positive gain over
\[
Q^2H.
\]
A bound `Q^2H N^{-eta}` gives a physical `N^(1-eta+o(1))` estimate after restoration.

---

## 5. Weakest new theorem exposed by the reassembly

Choose a small fixed `delta_0>0`; Route194/G448 handles polynomially imprimitive sectors outside the near-primitive range. A sufficient reassembled theorem is
\[
\boxed{
\begin{aligned}
&\sum_{\substack{dm\asymp Q\\m\le Q^{\delta_0}}}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
W_{dm,h}(p_1,p_2)
 e_d(Nh\overline{mp_1p_2})\\
&\hspace{14em}\ll Q^2H N^{-\eta}
\end{aligned}
}
\tag{463.10}
\]
for some fixed `eta>0`, uniformly on compact M2 beta-strips and in fixed `N`.

This is a **signed near-primitive divisor-projector dispersion theorem**. By (463.1)--(463.3), it is essentially equivalent to Route194's near-primitive joint Gauss-character theorem; it is not a weaker theorem magically produced by duality. Its advantage is to state exactly what a non-character/spectral proof would have to estimate.

A spectral strengthening of (463.10) would have to control the completed form (463.8) with the full Möbius Fourier coefficient, the short `h` family, and the prime-built varying moduli simultaneously. No audited current theorem provides that package.

---

## 6. Classification

| Statement | G463 verdict |
|---|---|
| primitive-character orthogonality formula (463.1) | **proved lemma** |
| CRT/Ramanujan Gauss reassembly (463.2) | **proved lemma** |
| exact divisor-projector identity (463.3) | **proved lemma / finite checked** |
| `m=1` is exactly original critical M2 packet | **proved lemma** |
| reassembly alone yields a positive power | **NO** |
| facewise positive estimates can bypass original M2 | **NO** |
| additive reciprocity creates complete Kloosterman sums after completion | **YES, algebraically** |
| current Blomer--Pascadi/Pascadi/Kuznetsov machinery directly handles resulting completed family | **NO** |
| minimal reassembled theorem (463.10) is materially easier than Route194 joint Gauss target | **NO; equivalent coordinate target** |
| any fixed-power theorem of form (463.10) would delete primitive M2 | **YES, conditional** |
| M2/H5/Goldbach | **OPEN** |

## Bottom line

G463 answers the task's central question sharply: **expanding the primitive Gauss phase before positive moments is mathematically clean, but it is an exact primitive-projector inversion rather than a new source of cancellation.** It recovers the original critical reciprocal packet as one literal divisor face. Spectral completion produces Kloosterman sums only at the cost of a full Möbius Fourier dual family and very short Kloosterman arguments, outside current theorem interfaces.

The right successor theorem is therefore not ordinary Kuznetsov after completion. It is a genuinely joint signed dispersion theorem for the primitive divisor projector—or equivalently the Route194 near-primitive joint Gauss moment.

**Goldbach remains OPEN.**
