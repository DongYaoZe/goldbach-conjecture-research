# G623 RESULT — hostile algebra/source audit of G615 M1 cross-unit cleanup

Date: 2026-08-31
Durable child: `goldbach-g623-260831`
Status: **PASS WITH ONE PROVENANCE/STRUCTURAL REPAIR. M1 OPEN. Goldbach OPEN.**

## Verdict

\[
\boxed{\textbf{PASS WITH REPAIR}}
\]

The two actual G615 cleanup mechanisms survive hostile checking on the now-certified Route277 low-shared-conductor packet:

1. **short affine differences** are deterministically subcritical by state count;
2. **physical semiprime factors hitting the opposite near-full conductor** force a one-`k` incidence and give a full `K_R^{-1}=K^{-1+o(1)}` gain on the hard top collar.

The exact centered coefficient does not invalidate the second cleanup. If

\[
\beta_K^\circ=\beta_K-\lambda_K,
\qquad
\beta_K=\beta_K^\perp+\beta_K^\times,
\]

where `beta^times` is the physical factorization part hitting the opposite conductor, then

\[
\beta_K^\circ=(\beta_K^\perp-\lambda_K)+\beta_K^\times.
\]

After multiplying the two centered coefficients, **every term containing at least one `beta^times` factor is supported on the same cross-incidence set**. The remaining factor, including any scalar `lambda_K`, is pointwise `N^{o(1)}`. Thus the one-`k` support is inherited term-by-term and the centered subtraction does not reintroduce a full `k` family.

One repair is required. G615 attributes to G576 a deletion of the sector where the two physical semiprimes `b_1,b_2` share a physical prime. G576 does not in fact prove that statement; it proves the different `q`--`b` nonunit deletion and the target-forced exceptional-column repair. The missing shared-`b_1,b_2` statement is nevertheless easy to prove directly from the certified determinant geometry and factor-size bounds. G623 supplies that proof below. With this repair, G615's coefficient-gcd normalization is valid.

No whole-M1 covariance estimate follows. The strongest safe survivor remains a genuinely cross-modulus, large-separation, cross-unit centered semiprime/Möbius covariance problem.

Goldbach remains OPEN.

---

## 1. Certified starting geometry

Use the hostile-certified Routes244/248/254/277. Put

\[
Q=N^{1/2},\qquad A=Q/K.
\]

On a determinant gcd layer

\[
e=(a,r),\qquad a=e a_0,\qquad r=e r_0,\qquad N=eN_0,
\]

the exact affine rectangle is

\[
q_j=q_0+a_0j,
\qquad
b_{j,k}=B_j+q_jk,
\tag{623.1}
\]

with

\[
J_e\asymp Ke,
\qquad
K_R\asymp RK/Q.
\tag{623.2}
\]

The fixed-`e` outer state count is

\[
\#\{(a_0,c_0,k)\}_e\ll \frac{AR}{e^2}N^{o(1)},
\tag{623.3}
\]

hence, because `A^2 K_R=AR`,

\[
\#\{(a_0,c_0)\}_e\ll \frac{A^2}{e^2}N^{o(1)}.
\tag{623.4}
\]

On the only fixed-power-critical determinant-top collar,

\[
R=QK^{-o(1)},\qquad e=K^{o(1)},\qquad K_R=K^{1-o(1)}.
\tag{623.5}
\]

The critical trivial centered mean-square scale is

\[
\boxed{ARK^2N^{o(1)}}.
\tag{623.6}
\]

The exact two-point determinant identity is

\[
\boxed{
q_{j_2}b_{j_1,k}-q_{j_1}b_{j_2,k}=N_0(j_2-j_1).
}
\tag{623.7}
\]

No target averaging is introduced anywhere in G623.

Route248/G585 supplies the live unit-root relation `(a_0,q_j)=1`, and Route277 then gives

\[
(q_{j_1},q_{j_2})=(q_{j_1},j_2-j_1)
\tag{623.8}
\]

off the ordinary diagonal.

For the near-full primitive conductors

\[
d_i\mid q_i,
\qquad S_i=q_i/d_i=K^{o(1)},
\tag{623.9}
\]

the exact positive top-face weights are

\[
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2},
\qquad
w_q(d)\ge0,
\qquad
\sum_{d\mid q}w_q(d)=1.
\tag{623.10}
\]

Route277 is now hostile-certified, so for every fixed `0<gamma<1` the high-shared component `(d_1,d_2)>=K^gamma` is already subcritical. The live complement may impose

\[
\boxed{
(d_1,d_2)<K^\gamma,
\quad
(q_1,q_2)<K^{\gamma+o(1)},
\quad
[d_1,d_2],[q_1,q_2]\gg Q^2K^{-\gamma-o(1)}.
}
\tag{623.11}
\]

Thus G623 no longer needs G615's former candidate Route267 wording.

---

## 2. Hostile factor-size audit — PASS

Route254, via G563 and the hostile G576 full-polytope repair, gives on every compact strict M1 cell

\[
\boxed{
P/K^2\ge N^{1/6+\eta_P},
\qquad
T_1/K^2\ge N^{1/12+\eta_T}
}
\tag{623.12}
\]

for fixed positive cell-dependent margins. Hence every physical prime `ell` occurring in

\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_{T_1}(t)
\tag{623.13}
\]

satisfies

\[
\boxed{\ell>K^2N^\eta}
\tag{623.14}
\]

for some fixed `eta>0` on the cell.

Consequences used by G615 are all safe on the hard packet:

\[
\ell\gg K_R,
\qquad
\ell\gg Ke,
\qquad
\ell\gg S_i,
\qquad
\ell\gg K^\gamma S_1S_2.
\tag{623.15}
\]

A fixed conductor `d\ll Q` has only `O(1)` prime divisors in either physical positive-power prime window. More generally any divisor/factorization multiplicity carried by `beta_K` is `N^{o(1)}`.

This part is **proved input / PASS**.

---

## 3. Short-Delta deletion — PASS with a wording guardrail

Let

\[
\Delta=j_2-j_1\ne0.
\]

For fixed `eta>0`, restrict to

\[
0<|\Delta|\le K^{1-\eta}.
\tag{623.16}
\]

On a fixed `e` layer, use the complete outer `(a_0,c_0,k)` count (623.3), one `j_1` among `J_e\asymp Ke`, and at most `K^{1-eta}` choices of `Delta`. Bounding the true centered coefficient and all smooth/conductor weights by `N^{o(1)}` gives

\[
\begin{aligned}
\mathcal M_{short,e}
&\ll
\frac{AR}{e^2}(Ke)K^{1-\eta}N^{o(1)}\\
&=
\frac{ARK^{2-\eta}}{e}N^{o(1)}.
\end{aligned}
\tag{623.17}
\]

Restoring hard `e=K^{o(1)}` costs only `N^{o(1)}`, so

\[
\boxed{
\mathcal M_{short}\ll ARK^{2-\eta}N^{o(1)}.
}
\tag{623.18}
\]

This is exact state counting and uses no analytic theorem.

The only wording guardrail is that the physical `j`-length is `Ke`, not literally `K`. On the hard `e=K^{o(1)}` family this difference is subpower. A robust survivor statement is therefore:

> for every fixed `eta>0`, discard `|Delta|<=K^(1-eta)`; equivalently the hard survivor has `|Delta|=K^(1-o(1))`, or `(Ke)^(1-o(1))` if one parametrizes by the full physical row length.

No substantive repair to the bound is needed.

---

## 4. Cross-conductor one-k incidence — PASS

Suppose a physical prime factor

\[
\ell\mid b_1=p_1t_1
\]

also satisfies

\[
\ell\mid d_2.
\tag{623.19}
\]

There are two independent reasons that `(q_1,ell)=1` on the live packet.

First, the already-certified own-unit condition `(q_1,b_1)=1` gives it immediately.

Second, after Route277's low-shared split, (623.14) gives `ell>K^gamma`, so `ell|d_1` would contradict `(d_1,d_2)<K^gamma`; and `ell>S_1`, so `ell` cannot divide the inducing cofactor `S_1`. Thus `(q_1,ell)=1` even before invoking the own-unit selector.

Now

\[
b_{j_1,k}=B_{j_1}+q_{j_1}k.
\]

Modulo `ell`, invertibility of `q_{j_1}` gives one residue class of `k`. Since

\[
\ell>K_R,
\]

the physical `k` interval contains at most one representative. Therefore for fixed `(a_0,c_0,j_1,j_2,ell)`:

\[
\boxed{\#\{k:\ell\mid b_{j_1,k}\}\le1.}
\tag{623.20}
\]

The same holds with indices exchanged.

A related bookkeeping point also passes: if a physical prime `ell` divides the full opposite modulus `q_2=d_2S_2`, then `ell>S_2`, hence it cannot divide `S_2`; so the hit is genuinely a conductor hit `ell|d_2`.

---

## 5. Exact centered-product support — PASS

For fixed opposite conductor state, define the physical cross part

\[
\beta_1^\times(b_1;d_2)
=
\sum_{p_1t_1=b_1}
\omega_P(p_1)\omega_{T_1}(t_1)
\mathbf1_{(p_1t_1,d_2)>1},
\tag{623.21}
\]

and let `beta_1^perp` be the complementary physical factorization sum. Then exactly

\[
\beta_1^\circ
=(\beta_1^\perp-\lambda_K)+\beta_1^\times,
\tag{623.22}
\]

and similarly on side 2.

Put

\[
A_i:=\beta_i^\perp-\lambda_K,
\qquad X_i:=\beta_i^\times.
\]

Then

\[
\beta_1^\circ\overline{\beta_2^\circ}
=A_1\overline{A_2}
+X_1\overline{A_2}
+A_1\overline{X_2}
+X_1\overline{X_2}.
\tag{623.23}
\]

Every term except the first contains at least one `X_i`. Therefore its support is contained in one of the two cross-incidence sets, on which (623.20) gives one physical `k` for each fixed opened cross prime. The other factor is bounded by the divisor/log estimate `N^{o(1)}`; this includes `lambda_K`, which is scalar and does not alter support.

Thus the G615 statement

\[
\boxed{
\text{every centered-product term containing a cross-overlap factor inherits one-k support}
}
\tag{623.24}
\]

is algebraically correct.

The pure `A_1\overline{A_2}` term is not claimed to be deleted and remains the genuine cross-unit centered core. This avoids any false use of centering as pointwise cancellation.

---

## 6. Cross-incidence restoration — PASS

Use the `(a_0,c_0)` count (623.4). For fixed `e`, there are `(Ke)^2` ordered physical `j` pairs. For each pair, a fixed opposite conductor has only `O(1)` physical-window prime divisors, and the true semiprime factorization multiplicity is `N^{o(1)}`. The one-`k` lemma therefore gives

\[
\frac{A^2}{e^2}(Ke)^2N^{o(1)}
=
\boxed{A^2K^2N^{o(1)}}.
\tag{623.25}
\]

No conductor multiplicity was omitted: the weights `w_q(d)` are nonnegative and form the exact pointwise partition (623.10), so summing all selected conductor pairs has total weight at most one for each physical modulus pair. The hard `e,S_i` and smooth/dyadic restorations are subpower.

Relative to (623.6),

\[
\frac{A^2K^2}{ARK^2}
=\frac AR
=\frac{Q}{RK}
=K_R^{-1}.
\tag{623.26}
\]

Hence

\[
\boxed{
\mathcal M_{cross}\ll ARK^2K_R^{-1}N^{o(1)}
=ARK^{1+o(1)}N^{o(1)}.
}
\tag{623.27}
\]

This is the advertised full `K^{-1+o(1)}` component gain on the top collar.

No sign is reused after this selected component is bounded absolutely. The physical `mu(q_1)mu(q_2)` sign is retained until the incidence component has been isolated.

---

## 7. Required repair: shared physical prime between b1 and b2

G615 states that G576 already deletes the sector where `b_1,b_2` share a physical prime. That attribution is incorrect: G576's certified target-forced statements concern the own nonunit event `(q_j,b_{j,k})>1` and the `ell|r_k,N` exceptional-column issue. Its RESULT/TRACE do not prove a `b_1`--`b_2` shared-prime lemma.

Fortunately the needed lemma follows directly from the same certified packet.

Suppose off-diagonal `j_1\ne j_2` and a physical prime `ell` divides both actual semiprime values:

\[
\ell\mid b_1,\qquad \ell\mid b_2.
\tag{623.28}
\]

From (623.7),

\[
\ell\mid N_0\Delta.
\tag{623.29}
\]

On the hard family,

\[
|\Delta|\ll Ke=K^{1+o(1)},
\]

whereas every physical prime satisfies `ell>K^2N^eta`. Hence, for large `N`,

\[
\ell>|\Delta|,
\]

so the prime `ell` cannot divide nonzero `Delta`. Therefore

\[
\boxed{\ell\mid N_0.}
\tag{623.30}
\]

Thus the shared physical prime is fixed-target forced. There are only `O(1)` possible physical-window prime divisors of the fixed target.

For fixed `(a_0,c_0,j_1,j_2,ell)`, the own-unit packet gives `(q_1,ell)=1`. The congruence `ell|b_{j_1,k}` therefore selects one `k mod ell`; since `ell>K_R`, there is at most one physical `k`. Restoring states exactly as in (623.25) gives

\[
\boxed{
\mathcal M_{shared\ prime}\ll A^2K^2N^{o(1)}
=ARK^2K_R^{-1}N^{o(1)}.
}
\tag{623.31}
\]

Therefore this sector is legitimately subcritical, but the proof should be attributed to the direct determinant/factor-size argument above, not to G576.

This is the one substantive G623 repair.

---

## 8. Full cross-unit cleanup and coefficient gcd — PASS after the repair

After Route254 and the G615 cross-conductor deletion, every physical factor of `b_1` is coprime to `d_2`, and every physical factor of `b_2` is coprime to `d_1`.

Since every physical factor is larger than `S_i=K^{o(1)}`, no physical factor can divide the opposite inducing cofactor either. Hence on actual semiprime-bearing residual terms

\[
\boxed{
(b_1,q_1)=(b_2,q_2)=(b_1,q_2)=(b_2,q_1)=1.
}
\tag{623.32}
\]

After the repaired shared-prime deletion, the opened physical primes on the two sides can also be assumed distinct.

Write

\[
b_i=p_it_i.
\]

Then

\[
\gcd(p_1,q_1q_2)=\gcd(p_2,q_1q_2)=1,
\qquad p_1\ne p_2.
\tag{623.33}
\]

A prime-valuation calculation gives the exact identity

\[
\boxed{
(q_2p_1,q_1p_2)=(q_1,q_2).
}
\tag{623.34}
\]

Indeed every prime common to the left-hand coefficients but not to `(q_1,q_2)` would have to come from `p_1|q_1p_2` or `p_2|q_2p_1`; the cross-unit relations and `p_1\ne p_2` exclude both possibilities.

From `q_i=d_iS_i`,

\[
(q_1,q_2)\le(d_1,d_2)S_1S_2
\le K^{\gamma+o(1)}.
\tag{623.35}
\]

Thus on the certified Route277 low-shared survivor

\[
\boxed{
(q_2p_1,q_1p_2)\le K^{\gamma+o(1)}.
}
\tag{623.36}
\]

The opened determinant equation is

\[
q_2p_1t_1-q_1p_2t_2=N_0\Delta.
\tag{623.37}
\]

After dividing by `g=(q_1,q_2)`, the two coefficients are coprime. For fixed `(p_1,p_2)`, integer solutions have step sizes

\[
\frac{q_1p_2}{g},
\qquad
\frac{q_2p_1}{g}
\gg QP K^{-\gamma-o(1)}.
\tag{623.38}
\]

Using `PT_1=QK` and the hostile factor-size margins, these steps exceed the entire physical `T_1` window by a fixed power. Therefore each fixed opened prime pair supports at most one physical `(t_1,t_2)` pair.

This is a valid structural matching statement, but it is **not** itself a mean-square saving after the full prime-pair family is restored. G615 correctly stops there.

---

## 9. Progression-Kuznetsov and current Kloosterman interfaces — NO MATCH

### 9.1 Blomer--Milicevic progression theorem

Primary source checked directly:

V. Blomer and D. Milicevic, *Kloosterman sums in residue classes*, JEMS 17 (2015), 51--69. Local primary PDF inherited from G599 has SHA-256

`4BF4FD5B1AD7BACE5E168B67CFA34689F621AE2FFE9EE0FBE8CF5369F7D44F27`.

Their Theorem 1 treats complete Kloosterman sums with an arithmetic weight in the Kloosterman modulus. Corollary 2 specializes to one primitive arithmetic progression of moduli. With the current admissible `theta=7/64`, it is nontrivial only for progression modulus

\[
\mathfrak q\ll X^{(1-4\theta)/3-\varepsilon}
=X^{3/16-\varepsilon}.
\tag{623.39}
\]

The M1 physical affine row instead has modulus scale `X~Q` and step

\[
\mathfrak q=a_0\asymp Q/(Ke)\gg Q^{5/6-o(1)}.
\tag{623.40}
\]

Therefore the exponent gap is

\[
\boxed{\frac56-\frac3{16}=\frac{31}{48}.}
\tag{623.41}
\]

Even conjectural Ramanujan `theta=0` would only give the corollary through `X^(1/3-epsilon)`, still missing the physical step by exponent `1/2`.

This part of G615's no-match is correct.

### 9.2 Pascadi 2025/26 non-abelian amplification

Primary source checked directly: A. Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, arXiv:2511.08445 / 2026 publication. Cached G623 PDF SHA-256:

`88F94994462840E2B03BD9CEA38776FA3B65D1023DC6DFE00475BB1FCEB47E8E`.

Theorem 1.1 gives a power-saving bilinear estimate for a **fixed modulus `c`** with arbitrary coefficient sequences and `M,N<=c^(1/2+o(1))`. Theorem 1.2 exploits a factorization of that same fixed modulus. Corollary 1.4/7.9 introduces a short average over moduli `c` that are **multiples of a fixed `q`** (`q|c`). It is not an average over the extremely sparse affine residue progression

\[
q_j=q_0+a_0j.
\]

Thus this strong new fixed-modulus technology does not literally attach to the G623 cross-modulus survivor.

### 9.3 Milicevic--Qin--Wu 2025/26

Primary source checked directly: D. Milicevic, X. Qin, X. Wu, *Bilinear forms with Kloosterman sums*, arXiv:2511.07550. Cached G623 PDF SHA-256:

`F53A2EF9040B1C6573A2290B372A0FE9C4FEFDA61882281CA6CE4EE90FC163C6`.

Their Theorem 1.1 gives power-saving bounds uniformly over all arithmetic types of a **fixed modulus `q`**, with arbitrary bilinear coefficient sequences under explicit length conditions. It does not sum the affine family of varying physical moduli and does not preserve the determinant-linked `mu(q_1)mu(q_2)`/centered semiprime covariance as a theorem input.

### 9.4 Blomer--Pascadi July 2026

Primary source checked directly: V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311. Cached G623 PDF SHA-256:

`D2E5B377F427390E55B8B24917BC9712C220F037BFEC295CCAE882D1A6C76F5A`.

Theorem 1.1 gives a stronger arbitrary-sequence bilinear bound for a **fixed modulus `c`**; in the critical square-root-length range it saves `c^(-1/32+o(1))`. This is an important improvement over prior fixed-modulus bilinear technology, but again the theorem does not average a sparse affine chain of moduli with the linked physical coefficient of G623.

Therefore the current source-safe conclusion is:

\[
\boxed{
\text{modern fixed-modulus Kloosterman bilinear bounds have improved substantially, but no checked theorem supplies the needed sparse affine cross-modulus covariance.}
}
\tag{623.42}
\]

The old Blomer--Milicevic progression theorem remains the closest literal “Kloosterman modulus in an AP” interface, and its progression-step mismatch remains enormous.

---

## 10. Strongest safe survivor theorem target

After the G623 repair, a successor theorem may safely restrict to the following certified packet for any fixed `0<gamma<1`:

\[
\boxed{|j_1-j_2|>K^{1-\eta}\quad\text{for every fixed }\eta>0,}
\tag{623.43}
\]

\[
\boxed{
(d_1,d_2)<K^\gamma,
\qquad
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)},
}
\tag{623.44}
\]

\[
\boxed{
(b_i,q_i)=1,
\qquad
(b_1,q_2)=(b_2,q_1)=1,
}
\tag{623.45}
\]

with no shared physical semiprime prime, and after opening one prime on each side,

\[
\boxed{
(q_2p_1,q_1p_2)=(q_1,q_2)\le K^{\gamma+o(1)}.
}
\tag{623.46}
\]

The physical signs `mu(q_1)mu(q_2)`, fixed adversarial target `N`, exact determinant, true centered `beta_K` coefficient, and positive near-full conductor weights must remain at their legitimate stage.

The strongest clean sufficient theorem target is still

\[
\boxed{
\mathcal M_{core}
\ll ARK^{2-\delta}N^{o(1)}
}
\tag{623.47}
\]

for some fixed `delta>0` uniformly on compact strict M1 cells.

A genuinely useful new theorem would have to average or otherwise couple the **sparse affine family of varying moduli itself**, while retaining the determinant-linked centered semiprime/Mobius data. Current fixed-modulus bilinear Kloosterman theorems and the classical modulus-in-progression Kuznetsov interface do not provide that statement.

---

## 11. Claim classification

| Claim | G623 verdict |
|---|---|
| Route277 high-shared-conductor deletion | **hostile-certified input** |
| full-M1 factor-size lower bounds | **hostile-certified input / PASS** |
| short `Delta<=K^(1-eta)` deletion | **PASS / proved component count** |
| centered cross-overlap support decomposition | **PASS / exact algebra** |
| opposite-conductor one-`k` incidence | **PASS / proved component lemma** |
| conductor/factorization restoration count | **PASS** |
| `K_R^-1=K^-1+o(1)` cross-incidence gain | **PASS / proved component bound** |
| G576 proves shared `b_1,b_2` prime deletion | **FAIL AS ATTRIBUTION** |
| shared `b_1,b_2` physical prime sector | **REPAIRED / proved directly in G623** |
| full cross-unit `(b_i,q_j)=1` residual | **PASS after repair** |
| coefficient gcd identity | **PASS after shared-prime repair** |
| fixed prime pair supports at most one complementary pair | **PASS / structural, not summably sufficient** |
| Blomer--Milicevic progression attachment | **NO MATCH** |
| current Pascadi / MQW / Blomer--Pascadi fixed-modulus bounds close survivor | **NO LITERAL MATCH** |
| whole low-shared cross-modulus covariance | **OPEN** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

G615's two advertised elementary cleanups are real. The short-difference component spends its own cardinality, and a physical semiprime factor landing in the opposite near-full conductor gives a genuine one-`k` incidence. The exact centered subtraction does not spoil that support, and all polynomial restoration counts check out.

The one repair is provenance plus one missing intermediate lemma: G576 did not certify the `b_1,b_2` shared-prime deletion. G623 proves it directly from the determinant and the already-certified `ell>K^2N^eta` factor size, with the same `K_R^-1` incidence gain. After that repair the cross-unit coefficient-gcd normalization is rigorous.

The remaining wall is therefore accurately described as a **large-separation, low-shared/high-lcm-conductor, fully cross-unit, no-shared-prime centered semiprime/Mobius covariance over a sparse affine family of varying moduli**. The newest checked fixed-modulus Kloosterman bilinear theorems do not yet supply this cross-modulus statement.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
