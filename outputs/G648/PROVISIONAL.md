# G648 PROVISIONAL — strict-blind M2 CRT-stable weighted reciprocal-prime attack

Date: 2026-08-31
Status at freeze: **BLIND STRUCTURAL POSITIVE REDUCTION / NO WHOLE M2 DELETION**

This file is intentionally frozen **before** reading `outputs/G632`, Route299, Route300, or any synthesis derived from them.

## 1. Blind verdict

On the hostile-certified M2 packet

\[
P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad P^2=QH,\qquad \frac47<\beta<\frac7{12},
\]

the direct pre-Route125 reciprocal family has trivial scale `Q^2 H^2` and target `Q^2 H log^{-A}N`, so a fixed-modulus reciprocal-prime theorem must recover one full factor `H`.

Blind G648 does **not** find such a pointwise theorem. Instead it finds a stronger family-level reduction:

> If the squarefree modulus family, material frequency `h`, both prime variables, and physical Möbius coefficient are kept joint until exact multiplicative Fourier expansion, then the standard primitive-character large sieve already recovers the **entire missing fixed power `H`**. The resulting bound is exactly critical, not saving: `Q^2H log^{O(1)}N`. Moreover every character-conductor layer separated from `Q` by a fixed power is fixed-power negligible. The remaining fixed-power obstruction is only the primitive/near-primitive root-number cubic covariance, for which one additional logarithmic gain is sufficient.

Thus the blind successor target is no longer necessarily a new theorem saving a full `H` pointwise. It can be a CRT-stable signed/root-number character covariance theorem providing an arbitrary logarithmic improvement over the existing `2 x 4 x 4` large-sieve wall.

No whole M2 closure is claimed. Goldbach remains OPEN.

## 2. Exact packet and direct-H deficit

For the primitive quotient `m=1`, a legal separated pre-absolute-value tensor is schematically

\[
\mathcal C=
\sum_{d\asymp Q}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W(d,h,p_1,p_2)e_d(Nh\overline{p_1p_2}),
\]

with all unit/smooth/fixed-target restrictions inherited from Route249.

Its trivial scale is

\[
QHP^2=Q^2H^2,
\]

while the target before Route125 restoration is

\[
Q^2H(\log N)^{-A}.
\]

Small proper quotients and corrected descendants are retained by the exact Route249/G571 structure

\[
q=amtcr,\qquad j=amk,\qquad ar\mid N-jp_1p_2,\qquad (q/(tc),j)=am.
\]

They are not silently recombined or discarded in the present provisional.

## 3. Grouped semiprime Bettin--Chandee attack

Compress the prime pair into the one-count semiprime coefficient `u=p1p2`. Bettin--Chandee Theorem 1 applies with

\[
A=H,\qquad M=P^2,\qquad N_{BC}=Q,\qquad \vartheta=N_{Goldbach}=Q^2.
\]

The theorem conductor factor is power-neutral because

\[
\frac{|\vartheta|A}{MN_{BC}}=1.
\]

Direct substitution gives the two total power exponents

\[
Q^{39\beta/10+o(1)},\qquad Q^{4\beta-1/8+o(1)}
\]

against trivial `Q^(4 beta)`. Hence the two relative savings are

\[
Q^{-\beta/10},\qquad Q^{-1/8}.
\]

The first branch dominates throughout the M2 interval. It leaves the deficit

\[
Q^{19\beta/10-1},
\]

ranging from `Q^(3/35)` to `Q^(13/120)`.

If the first BC branch could be removed by an independent prime-sensitive argument, the second branch would leave only

\[
Q^{2\beta-9/8},
\]

which ranges from `Q^(1/56)` to `Q^(1/24)`. No legal removal is proved.

Primary source directly read: Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, cached SHA-256

`6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.

A fresh 2026-08-27 source, Thomas Wright's *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, was also read directly. Its subdyadic theorem requires actual interval/congruence-segment supports shortened in both relevant variables. The M2 semiprime support is sparse but not of this theorem shape, and the physical squarefree modulus family is not naturally shortened. Therefore no literal G648 gain follows. Source SHA:

`9FF5963EA621D44D980BD8D07A2994E93E9E0F66EF2A3E69C5A33EFC28B24769`.

## 4. Bourgain--Garaev with h kept inside

On `(h,d)=1`,

\[
h\bar p_1\bar p_2=\overline{p_1p_2\bar h}\pmod d.
\]

This suggests the three independent physical sets

\[
\mathcal P_P,\quad \mathcal P_P,\quad \overline{[H,2H]}.
\]

Bourgain--Garaev's arbitrary-modulus multilinear Lemma 1 was read directly from *Kloosterman sums in residue rings* (arXiv:1309.1124). For each fixed `gamma` the lemma supplies a theorem-prescribed number `k=k(gamma)` of independent large anti-concentrated sets. It does not state that `k<=3`. The physical M2 packet has only the two prime factors and the one material-frequency factor. Splitting them further changes the one-count structure.

Thus no source-legal three-factor power saving can be imported from that lemma. Their explicit two-factor theorem is the already-known direct reciprocal-energy route and does not recover the full M2 frequency power.

Primary PDF SHA:

`3746ADB39E0A64BDBAB19F49596E9623BA943CA505211B95224ED0CA04D8D785`.

## 5. Exact CRT-stable multiplicative Fourier transform

For units `A,y mod d`, define

\[
\tau_d(\chi)=\sum_{x\bmod d}\chi(x)e_d(x).
\]

Character orthogonality gives exactly

\[
\boxed{
e_d(A\bar y)
=\frac1{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\bar\chi(A)\chi(y).
}
\]

Therefore the primitive M2 packet becomes

\[
\boxed{
\mathcal C=
\sum_{d\asymp Q}^{sf}
\frac{\mu(d)}{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\bar\chi(N)
H_\chi P_{1,\chi}P_{2,\chi},
}
\]

where

\[
H_\chi=\sum_{h\asymp H}c_h\bar\chi(h),\qquad
P_{i,\chi}=\sum_{p\asymp P}a_{i,p}\chi(p).
\]

The physical modulus family, `mu(d)`, material frequency and both prime variables are all retained until this exact transform.

## 6. Exact induced-Gauss / complementary CRT weight

Let the squarefree modulus factor as

\[
d=rs,\qquad (r,s)=1,
\]

and let `chi mod d` be induced from primitive `psi mod r`. Direct CRT evaluation gives

\[
\boxed{
\tau_d(\chi)=\mu(s)\psi(s)\tau_r(\psi).
}
\]

Hence

\[
\boxed{
\mu(d)\tau_d(\chi)
=\mu(r)\psi(s)\tau_r(\psi).
}
\]

This is the exact CRT-stable sign ledger. The complementary cofactor is **not erased**: its Möbius sign is converted to the same-character weight `psi(s)`. The physical polynomials simultaneously retain the masks `(h,s)=1`, `(p_i,s)=1` because the induced character is zero on nonunits.

This identity was proved directly by CRT and checked in 60 finite induced quadratic-character examples. The checker also verifies the underlying character Fourier identity in 296 finite cases.

## 7. Conductor-layer large-sieve theorem

Vaughan's primitive-character large sieve (Theorem 4 of *Math 571 Chapter 5: The Large Sieve*) states, in the needed form,

\[
\sum_{q\le R}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (L+R^2)\sum_n|a_n|^2.
\]

Source SHA:

`35D4AFB3260B4B1EA8134B62C3D45F8CF137D419D1908288CC47D5F3CE9FF91D`.

Fix a conductor layer `r~R` and cofactor scale `s~S=Q/R`. For one fixed `s`,

\[
\sum_{r\sim R}\sum_{\psi}^{*}|H_{\psi;s}|^2
\ll (R^2+H)H L^{O(1)}.
\]

Squaring each prime polynomial and applying the same large sieve to the one-count product convolution gives

\[
\sum_{r\sim R}\sum_{\psi}^{*}|P_{i,\psi;s}|^4
\ll (R^2+P^2)P^2L^{O(1)}.
\]

Since

\[
\frac{|\tau_r(\psi)|}{\phi(rs)}
\ll \frac{R^{1/2}}Q L^{O(1)},
\]

and there are `S~Q/R` cofactors, triangle over `s` costs only `R^-1/2` at fixed-power scale. Hölder `2 x 4 x 4` yields

\[
\boxed{
\mathcal C_R
\ll
R^{-1/2}
\sqrt{H(R^2+H)}
P\sqrt{R^2+P^2}
L^{O(1)}.
}
\tag{P.1}

At `R=Q`, `P^2=QH` gives exactly

\[
\boxed{\mathcal C_Q\ll Q^2H L^{O(1)}.}
\]

Thus ordinary same-character large sieve already recovers the full fixed power `H` that a direct reciprocal-prime theorem lacks. It is exactly logarithmically critical.

## 8. New conductor localization

From (P.1):

- if `R>=P`,
  \[
  \mathcal C_R/(Q^2H)\ll (R/Q)^{3/2}L^{O(1)};
  \]
- if `H^{1/2}<=R<=P`,
  \[
  \mathcal C_R/(Q^2H)\ll \sqrt{RH}/Q\,L^{O(1)};
  \]
- if `R<=H^{1/2}`,
  \[
  \mathcal C_R/(Q^2H)\ll H/(Q\sqrt R)L^{O(1)}.
  \]

Therefore, for every fixed `delta>0`, all

\[
\boxed{R\le Q^{1-\delta}}
\]

are fixed-power negligible. The only fixed-power-critical same-character sector is

\[
\boxed{R=Q^{1-o(1)},}
\]

or equivalently complementary cofactor `s=Q^{o(1)}`. The `psi(s)` weight remains mandatory there.

This is the strongest positive structural statement in the blind provisional.

## 9. Weakest blind successor theorem

The primitive root-number cubic core is

\[
\boxed{
\mathfrak R=
\sum_{d\asymp Q}^{sf}
\frac{\mu(d)}{\phi(d)}
\sum_{\chi\bmod d}^{*}
\tau_d(\chi)\bar\chi(N)
H_\chi P_{1,\chi}P_{2,\chi}.
}
\]

Existing separated positive moments give only

\[
\mathfrak R\ll Q^2H L^{O(1)}.
\]

A sufficient new theorem is therefore, for every fixed `A>0`,

\[
\boxed{
\mathfrak R\ll_A Q^2H L^{-A}
}
\]

uniformly over the inherited legal smooth/tensor/unit class and the primitive/near-primitive cofactor twists.

The complete Route249 theorem must also preserve small `m`, target/numerator gcd descendants, and exact `(t,c)` layers. Fixed `m` appears spectrally as a unit twist `chi(m)` plus a polylog modulus shift; the corrected `(t,c)` layers must remain explicit until their inherited harmonic restoration is performed.

The key distinction is:

- a **direct fixed-modulus reciprocal-prime theorem** must newly save a full `H`;
- the **pre-absolute-value same-character family transform** already recovers that fixed power using existing technology and asks only for an additional logarithmic covariance gain on the top conductor.

No such logarithmic theorem is proved here.

## 10. Blind claim classification

| statement | blind G648 status |
|---|---|
| direct reciprocal packet needs full H | hostile-certified input / rechecked |
| BC semiprime compression is source-legal | literature + exact map |
| BC closes M2 | NO; first branch saves only `Q^(beta/10)` |
| Wright II subdyadic theorem attaches literally | NO; support-shape mismatch |
| three physical factors invoke BG multilinear lemma | NO; theorem-prescribed k not shown <=3 |
| multiplicative Fourier expansion | proved exact identity |
| induced Gauss formula `tau_rs=mu(s)psi(s)tau_r` | proved exact CRT identity |
| complementary CRT factor disappears | NO; it becomes `psi(s)` |
| separated character large sieve recovers full H power | proved from Vaughan Theorem 4 + Hölder |
| separated character large sieve supplies negative logarithm | NO; exactly critical |
| conductors `R<=Q^(1-delta)` | fixed-power negligible for every fixed delta>0 |
| primitive/near-primitive conductor | remains critical |
| arbitrary-log root-number cubic theorem | OPEN |
| whole M2 | OPEN |
| Goldbach | OPEN |

## 11. Diagnostic checker

`checker.py` / `checker.out` ends

`G648 BLIND CHECK PASS`.

It checks BC exponent arithmetic, induced Gauss identities, character Fourier inversion and conductor-layer exponent formulas. Finite computation is diagnostic only.

**Goldbach remains OPEN.**
