# G1049 RESULT — rank-one physical restriction reduces to a centered one-prime reciprocal fourth moment

Date: 2026-09-03 (+08:00)  
Durable child: `goldbach-g1049-260901`  
Logical session: `s_30be338fb26ff9fc013b7e73`

## Executive verdict

\[
\boxed{\textbf{NEW FACTORABLE-VECTOR REDUCTION; THE REQUIRED RESTRICTION THEOREM ITSELF REMAINS OPEN.}}
\]

On the frozen Route429 branch R hard level, G989/G990 write the already-positive inverse-prime sampled moment in terms of the injective physical frequencies

\[
u(h,p)=C_Dh\bar p\pmod D,
\qquad c_{h,p}=a_hb(p),
\]

with

\[
A_D(x)=\sum_{h,p}a_hb(p)e_D(C_Dh\bar p x),
\qquad E_D=\|a\|_2^2\|b\|_2^2.
\]

The coefficient-uniform operator theorem remains open, and G990 proves that a stronger normalization purely by the inverse-prime sample count is impossible. G1049 instead uses the actual rank-one coefficient vector and obtains a substantially weaker successor theorem.

For one exact descended unit-`h` layer, let

\[
F_D(t):=\sum_{p\in\mathcal P_1}b(p)e_D(t\bar p),
\qquad
B:=\sum_p|b(p)|^2,
\qquad
T:=\sum_pb(p),
\]

and define the centered reciprocal-prime fourth moment

\[
\boxed{
\Phi_4^\#(D;b)
:=
\frac1D\sum_{t\ne0}|F_D(t)|^4
-
\frac{|T|^4}{D(D-1)}.
}
\tag{1049.1}
\]

On every hard layer `D>8RP`, where `R` is the length/cardinality bound of the descended `h` support and `P` is the physical prime scale, G1049 proves the exact rank-one balanced-energy bound

\[
\boxed{
\sum_{k\ne0}|C(k)-q|^2
\le
R^2\|a\|_2^4\,\Phi_4^\#(D;b),
}
\tag{1049.2}
\]

where

\[
C(k)=\sum_{u-v=k}c_u\overline{c_v},
\qquad
q=\frac{|\sum_uc_u|^2-E_D}{D-1}
\]

is exactly the nonzero-frame centering of frozen G989.

The key point is that (1049.2) is **not** a coefficient-uniform matrix estimate. It uses the physical factorization `c_{h,p}=a_hb(p)` before taking the positive difference-energy norm. For each fixed pair `(h,h')`, the corresponding cross-difference vector has Fourier transform

\[
F_D(ht)\overline{F_D(h't)},
\]

so Cauchy in the complete additive frequency `t` bounds its centered energy by the *single-prime* quantity (1049.1). Summing the `h,h'` layers costs only `R^2\|a\|_2^4`.

This gives the following sufficient theorem.

> **Centered one-prime reciprocal fourth-moment successor.** Suppose uniformly on every exact hard descended layer
> \[
> \boxed{
> \Phi_4^\#(D;b)
> \ll B^2D^\theta(\log N)^C
> }
> \tag{1049.S}
> \]
> for fixed `C` and some
> \[
> \boxed{\theta<1/12.}
> \tag{1049.3}
> \]
> Then the physical rank-one vector satisfies G989's balanced-energy criterion with a fixed-power margin over every fixed logarithmic restoration budget. Consequently the G933/G989 sampled moment has the full second prime-density logarithm and Route429-R is closed at the maintained hard packet.

More sharply, on a fixed M2 exponent cell

\[
P=D^{\beta+o(1)},
\qquad
\frac47<\beta<\frac7{12},
\]

the sufficient condition is

\[
\boxed{\theta<3-5\beta.}
\tag{1049.4}
\]

The endpoint margins are

\[
3-5\cdot\frac47=\frac17,
\qquad
3-5\cdot\frac7{12}=\frac1{12}.
\tag{1049.5}
\]

Thus the natural diagonal-scale estimate

\[
\Phi_4^\#(D;b)\ll B^2(\log N)^C
\tag{1049.6}
\]

would be much stronger than necessary. Even a positive conductor loss strictly below `D^{1/12}` is uniformly acceptable.

No frozen project theorem and no source theorem used here proves (1049.S). The cached primary Bourgain--Garaev prime reciprocal-energy theorem controls the **uncentered** reciprocal energy only at a much larger scale and does not supply the cancellation of the uniform component required by (1049.1). Therefore G1049 does not close Route429-R.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and chronology

G1049 is not STRICT BLIND. Positive project inputs were independently rehashed before finalization.

Frozen/hash-valid inputs used positively are:

- G867 RESULT — `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`;
- G868 RESULT — `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- G933 RESULT — `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`;
- G989 RESULT — `70012bf79d47e9884c82a76a104b039a2ebe963fc5f77b1c084bb1812aff21a9`;
- G990 RESULT — `417ef684151c9eb79cdf1c854a100b9fc5302c8c400addde834297899d297c40`;
- G994 RESULT — `783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46`;
- G995 RESULT — `9f34fe4618a5d7c56cd799dcb37a4f9f7e8357145f12a0a705e5f3eaffa0452b`;
- G1052 RESULT — `9d0c94d32cbea851e9eb1953a07a34eebf96c237546c723884009b7bb84b0746`.

At the final dependency check, G1050 and G1056 existed but were writable and had no `RESULT.sha256` sidecar. They are therefore only contemporaneous comparison evidence and are not used positively in any G1049 proof step.

The research protocol has SHA-256

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`,

and the G1049 task packet has SHA-256

`f91f245eea8bec93ec9123b4aa3701252c0f0c5808c0f1005f46db8f7484a9e6`.

No external theorem is used positively in the new reduction. The only new positive arguments are finite additive Fourier orthogonality, exact nonzero-frame centering, Cauchy--Schwarz, and exponent bookkeeping. Consequently no external correction/withdrawal status is load-bearing for the proof.

The target `N` is fixed and adversarial throughout. G1049 starts inside the single positive `p_2` sampled moment created by the frozen G867/G933 chronology. No Möbius, kappa, root-number, Buchstab, or other sign erased before that positivity is reconstructed or reused.

---

## 2. Frozen restricted-sampling target

On one hard large-divisor layer, frozen G867 gives

\[
D>8RP,
\tag{1049.7}
\]

with `P\gg R`, and proves the physical map

\[
(h,p)\longmapsto C_Dh\bar p\pmod D
\]

is injective. The harmless unit `C_D` may be removed by a residue permutation, so write

\[
A_D(x)=\sum_{h,p}a_hb(p)e_D(h\bar p x).
\tag{1049.8}
\]

Let

\[
c_{h,p}=a_hb(p),
\qquad
E_D=\sum_{h,p}|c_{h,p}|^2=\|a\|_2^2B.
\tag{1049.9}
\]

Frozen G989 centers the physical inverse-`p_2` sampling against the exact nonzero additive frame. Its balanced difference spectrum is

\[
C(k):=\sum_{u-v=k}c_u\overline{c_v},
\qquad
q:=\frac{|\sum_uc_u|^2-E_D}{D-1},
\tag{1049.10}
\]

and the sufficient full-second-log criterion is

\[
\boxed{
\sum_{k\ne0}|C(k)-q|^2
\ll
\frac{D E_D^2}{n_2(\log P)^4},
}
\tag{1049.11}
\]

where `n_2` is the physical second-prime sample count. For a normalized prime cell

\[
n_2\ll P/\log P.
\tag{1049.12}
\]

G1049 attacks (1049.11) only for the actual rank-one physical vector.

---

## 3. Pair-layer decomposition forced by rank one

For fixed `h,h'` define

\[
C_{h,h'}(k)
:=
\sum_{\substack{p,p'\in\mathcal P_1\\
h\bar p-h'\bar p'\equiv k\ (D)}}
 b(p)\overline{b(p')}.
\tag{1049.13}
\]

Then exactly

\[
C(k)=\sum_{h,h'}a_h\overline{a_{h'}}C_{h,h'}(k).
\tag{1049.14}
\]

The hard inequality (1049.7) and `P\gg R` imply a useful zero-difference rigidity. Multiplying

\[
h\bar p\equiv h'\bar p'\pmod D
\]

by `pp'` gives

\[
hp'\equiv h'p\pmod D.
\]

But

\[
|hp'-h'p|<4RP<D,
\]

so this congruence is an integer equality. Since every physical prime exceeds the `h` scale, unique divisibility forces

\[
h=h',\qquad p=p'.
\tag{1049.15}
\]

Therefore

\[
C_{h,h'}(0)
=
\begin{cases}
B,&h=h',\\
0,&h\ne h'.
\end{cases}
\tag{1049.16}
\]

Also

\[
\sum_kC_{h,h'}(k)=|T|^2.
\tag{1049.17}
\]

Hence the exact pair-layer nonzero mean is

\[
q_{h,h'}
:=
\frac{|T|^2-C_{h,h'}(0)}{D-1},
\tag{1049.18}
\]

and by (1049.14), (1049.16)--(1049.17),

\[
\boxed{
q=\sum_{h,h'}a_h\overline{a_{h'}}q_{h,h'}.
}
\tag{1049.19}
\]

Thus the G989 centering itself factorizes exactly across the `h,h'` pair layers.

**Classification:** new exact rank-one decomposition.

---

## 4. Exact pair-layer Fourier transform

Define

\[
F_D(t)=\sum_pb(p)e_D(t\bar p).
\]

Finite additive Fourier inversion gives

\[
\boxed{
\sum_{k\bmod D}C_{h,h'}(k)e_D(kt)
=F_D(ht)\overline{F_D(h't)}.
}
\tag{1049.20}
\]

Consequently Parseval gives

\[
\sum_k|C_{h,h'}(k)|^2
=
\frac1D\sum_{t\bmod D}|F_D(ht)|^2|F_D(h't)|^2.
\tag{1049.21}
\]

On the descended unit layer `(h,D)=(h',D)=1`, multiplication by `h` or `h'` permutes `Z/DZ`. Therefore Cauchy in `t` yields

\[
\boxed{
\frac1D\sum_t|F_D(ht)|^2|F_D(h't)|^2
\le
\frac1D\sum_t|F_D(t)|^4.
}
\tag{1049.22}
\]

This is the precise place where the actual rank-one vector is used. For an arbitrary coefficient vector on the `m\asymp RP/\log P` occupied columns there is no common one-prime polynomial `F_D` and no reduction to (1049.22).

**Classification:** new proved finite-Fourier lemma.

---

## 5. Nonzero-frame centering removes the deterministic fourth-moment component

For any finite vector `z_k` indexed by `k\ne0`, subtraction of its mean gives the exact Pythagorean identity

\[
\sum_{k\ne0}|z_k-\bar z|^2
=
\sum_{k\ne0}|z_k|^2
-
\frac{|\sum_{k\ne0}z_k|^2}{D-1}.
\tag{1049.23}
\]

Apply this to `C_{h,h'}`.

### 5.1 Off-diagonal `h\ne h'`

By (1049.16), `C_{h,h'}(0)=0`. Combining (1049.17), (1049.21)--(1049.23),

\[
\begin{aligned}
\sum_{k\ne0}|C_{h,h'}(k)-q_{h,h'}|^2
&\le
\frac1D\sum_t|F_D(t)|^4
-
\frac{|T|^4}{D-1}\\
&=
\Phi_4^\#(D;b).
\end{aligned}
\tag{1049.24}
\]

The last equality is exactly (1049.1), since the `t=0` term is `|T|^4/D`.

### 5.2 Diagonal `h=h'`

Now `C_{h,h}(0)=B`. The same calculation gives

\[
\begin{aligned}
&\sum_{k\ne0}|C_{h,h}(k)-q_{h,h}|^2
-
\Phi_4^\#(D;b)\\
&\qquad=
\frac{B(2|T|^2-DB)}{D-1}.
\end{aligned}
\tag{1049.25}
\]

If `M_1=|\mathcal P_1|` is the first-prime support size, Cauchy gives

\[
|T|^2\le M_1B.
\]

The hard branch has `D>8RP>2P`, hence `2M_1<D` for large `N`. Therefore

\[
2|T|^2-DB<0,
\]

and so

\[
\boxed{
\sum_{k\ne0}|C_{h,h}(k)-q_{h,h}|^2
\le
\Phi_4^\#(D;b).
}
\tag{1049.26}
\]

The same inequality also shows `\Phi_4^#>=0` on the physical hard geometry.

Combining (1049.24) and (1049.26), every pair layer obeys the same one-prime centered fourth-moment cap.

**Classification:** new proved centered pair-layer theorem.

---

## 6. Summing the pair layers proves the rank-one energy theorem

From (1049.19),

\[
C(k)-q
=
\sum_{h,h'}a_h\overline{a_{h'}}
\bigl(C_{h,h'}(k)-q_{h,h'}\bigr).
\tag{1049.27}
\]

Take the `\ell^2(k\ne0)` norm and use the triangle inequality together with (1049.24)/(1049.26):

\[
\begin{aligned}
\left(\sum_{k\ne0}|C(k)-q|^2\right)^{1/2}
&\le
\Phi_4^\#(D;b)^{1/2}
\sum_{h,h'}|a_h||a_{h'}|\\
&=
\Phi_4^\#(D;b)^{1/2}
\left(\sum_h|a_h|\right)^2.
\end{aligned}
\tag{1049.28}
\]

If the descended `h` support has at most `R` points,

\[
\left(\sum_h|a_h|\right)^2\le R\|a\|_2^2.
\tag{1049.29}
\]

Squaring proves (1049.2):

\[
\boxed{
\sum_{k\ne0}|C(k)-q|^2
\le
R^2\|a\|_2^4\Phi_4^\#(D;b).
}
\]

This loses `R^2`, but the M2 power geometry leaves enough room for that loss once the prime fourth moment is centered at the correct nonzero-frame baseline.

**Classification:** new proved rank-one restriction reduction.

---

## 7. Exact sufficient exponent and the `1/12` uniform margin

Assume (1049.S):

\[
\Phi_4^\#(D;b)\ll B^2D^\theta L^C,
\qquad L=\log P.
\]

Then (1049.2) gives

\[
\sum_{k\ne0}|C(k)-q|^2
\ll
R^2\|a\|_2^4B^2D^\theta L^C.
\tag{1049.30}
\]

Frozen G989 asks for

\[
\ll
\frac{D\|a\|_2^4B^2}{n_2L^4}.
\tag{1049.31}
\]

Using `R\ll H`, `n_2\ll P/L`, and `H=P^2/D`, the ratio of (1049.30) to (1049.31), ignoring fixed logarithms, is

\[
R^2n_2D^{\theta-1}
\ll
H^2P D^{\theta-1+o(1)}
=
\frac{H^3}{P}D^{\theta+o(1)}.
\tag{1049.32}
\]

With `P=D^{\beta+o(1)}` and `H=D^{2\beta-1+o(1)}` this is

\[
\boxed{D^{5\beta-3+\theta+o(1)}.}
\tag{1049.33}
\]

Hence any

\[
\theta<3-5\beta
\]
leaves a fixed-power margin. On the full strict M2 strip the smallest margin is `1/12`, proving (1049.3)--(1049.5).

In particular, if the natural-scale theorem (1049.6) held, the power ratio would be

\[
D^{5\beta-3+o(1)},
\]
which ranges from `D^{-1/7+o(1)}` to `D^{-1/12+o(1)}`. This swallows every fixed polylogarithmic restoration cost.

**Classification:** new proved sufficient exponent ledger. The estimate (1049.S) itself remains open.

---

## 8. Nonunit `h` layers do not invalidate the reduction

G1049 does not silently discard nonunit `h` states. Fix

\[
g=(h,d),
\qquad h=g\widetilde h,
\qquad d=gD.
\]

Then `(\widetilde h,D)=1`, and because every physical prime is a unit modulo `d`, its inverse modulo `d` reduces to its inverse modulo `D`. The additive phase descends exactly:

\[
e_d(C_dh\bar p x)
=
e_D(C_D'\widetilde h\bar p x),
\tag{1049.34}
\]

for the inherited descended unit `C_D'`. The descended `h` support has length/cardinality

\[
R_g\ll H/g.
\tag{1049.35}
\]

Moreover the original hard inequality descends with no loss:

\[
D=\frac dg
>
8\frac HgP
\ge8R_gP.
\tag{1049.36}
\]

Thus Sections 3--7 apply independently on every exact gcd layer.

If (1049.S) is available at the descended modulus `D=d/g`, the power ratio corresponding to (1049.32) becomes

\[
\boxed{
H^2P\,d^{\theta-1}g^{-1-\theta}.
}
\tag{1049.37}
\]

For the relevant `theta>=0`, every `g>1` only improves the estimate. The worst layer is `g=1`, so the same `theta<1/12` uniform condition handles all gcd descendants. Frozen G868 certifies that the exact pre-Poisson cell/gcd/divisor restoration costs only fixed polylogarithmic factors when performed once; the fixed-power margin in (1049.37) pays them without reusing any physical sign.

This is a layerwise theorem, not an illicit multiplication of pre- and post-Poisson descendant families.

**Classification:** exact gcd descent + inherited frozen restoration ledger.

---

## 9. Why currently cached reciprocal-energy technology does not prove the successor

For diagnostic comparison only, G1049 inspected the cached primary Bourgain--Garaev source used by earlier project tasks. Its prime-restricted theorem bounds the number `J_{2k}` of reciprocal-sum congruences among primes in `[1,N]`. At `k=2` its shape is

\[
J_4\ll \left(\frac{P^3}{D}+1\right)P^2
\tag{1049.38}
\]

up to the theorem's explicit constants and the harmless enlargement from the physical dyadic prime interval.

This is an **uncentered positive energy** bound. In the present range `P>D^{1/2}`, its first term is power-larger than the diagonal scale. More importantly, (1049.1) subtracts the exact nonzero-frame uniform component; an upper bound for the total positive reciprocal energy gives no matching asymptotic for that subtraction. Therefore (1049.38) does not imply

\[
\Phi_4^\#(D;b)\ll B^2D^\theta L^C
\]
for any `theta<1/12` relevant here.

No Bourgain--Garaev theorem is used positively in the proof of (1049.2). The source is only a no-match diagnostic. G1049 therefore makes no claim that the current literature has been exhaustively ruled out; it records only that this cached project source does not supply the newly isolated centered theorem.

---

## 10. Relation to neighboring matrix targets

The G1049 theorem is strictly tailored to the physical factorization.

- G990's coefficient-uniform sample-density normalization obstruction does not apply: G1049 never asks for a bound for arbitrary column vectors.
- G994's coefficient-uniform uncentered Schatten-6 theorem remains sufficient but is much stronger than (1049.S).
- Frozen G995's shifted-character formulation is consistent with G1049: ordinary positive same-character moments are not enough; the useful object must be centered before positivity pays the deterministic mode.
- Frozen G1052 confirms that a same-level physical-vector theorem is already enough for the common S/R Gram framework.
- G1050 and G1056 were unfinished/writable at the G1049 final evidence gate. Their later-looking matrix targets are therefore comparison only, not proof inputs.

The key new reduction is that the actual factorable column vector permits the balanced full `(h,p)` difference energy to be dominated by one centered fourth moment of the **single physical prime reciprocal polynomial**.

---

## 11. Finite diagnostic

`outputs/G1049/CHECKER.py` verifies on a small prime modulus satisfying the hard separation inequality:

1. `C_{h,h'}(0)=B` on the diagonal and `0` off it;
2. the exact pair-layer Parseval identity (1049.21);
3. the exact Pythagorean nonzero-frame centering;
4. every pair-layer centered energy is at most `Phi_4^#`;
5. the full rank-one energy obeys (1049.2);
6. the endpoint exponent margins are exactly `1/7` and `1/12`.

Recorded output is

```text
G1049_RANK_ONE_FOURTH_MOMENT_CHECK_PASS
D 307 R 2 prime_count 3
phi4 190.918300653595
Efull 3019.751633986936 bound 27492.235294117650
theta_margin_beta_4_7 1/7
theta_margin_beta_7_12 1/12
```

The computation is diagnostic only. The promoted statements are the exact algebraic arguments in Sections 3--8.

---

## 12. Claim ledger

| Claim | G1049 status |
|---|---|
| G867 hard-layer injectivity / one-`p_2` positivity chronology | frozen/hash-valid input |
| G989 exact nonzero-frame centering and balanced-energy criterion | frozen/hash-valid input |
| rank-one pair-layer decomposition (1049.13)--(1049.19) | **NEW PROVED LEMMA** |
| pair-layer Fourier factorization (1049.20) | **NEW PROVED LEMMA** |
| pair-layer centered energy `<= Phi_4^#` | **NEW PROVED LEMMA** |
| full physical rank-one energy bound (1049.2) | **NEW PROVED THEOREM** |
| `Phi_4^# << B^2 D^theta L^C`, `theta<3-5 beta`, implies G989.BE | **NEW PROVED SUFFICIENT CRITERION** |
| uniform `theta<1/12` suffices on all strict M2 cells | **NEW PROVED EXPONENT CONSEQUENCE** |
| natural diagonal-scale centered prime fourth moment would have fixed-power restoration room | **YES, conditional consequence** |
| nonunit `h` descendants create a worse layer | **NO; factor `g^{-1-theta}` improves them** |
| cached Bourgain--Garaev uncentered prime reciprocal energy proves (1049.S) | **NO** |
| centered reciprocal-prime theorem (1049.S) itself | **OPEN** |
| Route429-R closed | **NO** |
| M2 closed | **NO** |
| binary Goldbach | **OPEN** |

---

## 13. Parent-facing successor

The weakest clean successor isolated by G1049 is no longer a full partial-Fourier operator theorem.

For each exact hard gcd-descended layer, prove for the actual physical first-prime weight `b`

\[
\boxed{
\frac1D\sum_{t\ne0}
\left|\sum_{p\in\mathcal P_1}b(p)e_D(t\bar p)\right|^4
-
\frac{|\sum_pb(p)|^4}{D(D-1)}
\ll
\left(\sum_p|b(p)|^2\right)^2
D^\theta(\log N)^C
}
\]

with any fixed

\[
\boxed{\theta<1/12.}
\]

A cell-dependent theorem only needs `theta<3-5 beta`. It must be genuinely **centered**: a positive upper bound for the full reciprocal energy that retains the ambient uniform term is not enough.

If such a theorem is proved, the factorable physical vector automatically satisfies the balanced restricted-Parseval energy bound with fixed-power room, hence supplies the missing second prime-density logarithm on Route429-R. G1049 does not prove that centered fourth-moment theorem.

\[
\boxed{\textbf{G1049 materially narrows branch R, but Goldbach remains OPEN.}}
\]
