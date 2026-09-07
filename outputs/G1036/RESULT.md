# G1036 RESULT — pre-Cauchy half-material theorem after exact one-factor reorientation

Date: 2026-09-03  
Task: `G1036`  
Durable child: `goldbach-g1036-260901`  
Logical session: `s_63c348886b3d2ff84dd2f3a8`

## Executive verdict

\[
\boxed{
\begin{array}{c}
\textbf{THE LEGACY }H^{-1/2}\textbf{ TARGET IS EXACTLY RECOVERABLE BY THE LATER FROZEN PRE-CAUCHY REORIENTATION;}\\
\textbf{NEW EXACT UNIT-COORDINATE COVARIANCE FORMULA IDENTIFIES THE REMAINING MISSING SAVING;}\\
\textbf{NO NEW }H^{-\theta}\textbf{ COVARIANCE THEOREM IS PROVED.}
\end{array}}
\]

G1036 directly revisits the G924/G975 pre-Cauchy target at one fixed adversarial sufficiently large even target `N`, before the Stage-A/Stage-B split and before positivity spends the physical modulus sign.

The historical G924 ledger is correct. If one inserts a **total** pre-Cauchy material gain

\[
H^{-\Theta},\qquad H=N^{\beta-1/2},
\]

into the old Type-I architecture, the reachable frontier is

\[
\boxed{
\beta<\beta_\Theta:=\frac{4-\Theta}{7-2\Theta}.
}
\tag{1036.1}
\]

Thus `Theta=0` gives `4/7`, while

\[
\boxed{\Theta=1/2\Longrightarrow\beta<7/12.}
\tag{1036.2}
\]

However, G1036 is being completed after the later frozen G1043 result. That result materially changes the theorem interface and must not be ignored or double-counted. Starting from the exact G923 pre-split reciprocal packet, choose the Vaughan cutoff at the material scale

\[
U_0=H.
\]

The primary Irving source permits `U_0<=P^{1/3}`; this is legal because `H<=P^{1/3}` is equivalent to `beta<=3/4`. The Type-I contribution is then

\[
P+Q^{3/2}H,
\qquad Q=N^{1/2},\ P=N^\beta,
\tag{1036.3}
\]

whose largest exponent on the strict target strip is

\[
\beta+\frac14<\frac56<1
\qquad(\beta<7/12).
\tag{1036.4}
\]

So the old post-`4/7` Type-I wall is not intrinsic to the common pre-Cauchy packet.

For Type II, orient `uv~P` so that

\[
H\le U\le P^{1/2},\qquad V=P/U\le Q\asymp q.
\tag{1036.5}
\]

Completing only the `v` factor and retaining the physical ratio residue gives the exact frozen G1043 form

\[
T_q
=\frac1{Hq}\sum_{z,k\bmod q}
\Gamma_q(z)\widehat B_q(k)S(z,k;q),
\tag{1036.6}
\]

where

\[
\Gamma_q(z)
=\sum_{h,u:\,Nh\bar u\equiv z\,(q)}A_q(h,u),
\qquad
\widehat B_q(k)=\sum_v B_q(v)e_q(-kv).
\tag{1036.7}
\]

After the frozen fixed-target gcd split, congruence collisions in `Gamma_q` lift on every compact strict cell to the integer ratio equation `h_1u_2=h_2u_1`, giving

\[
\|\Gamma_q\|_2^2\ll HU N^{o(1)}.
\tag{1036.8}
\]

Parseval gives

\[
\|\widehat B_q\|_2^2\ll qV N^{o(1)}.
\tag{1036.9}
\]

Since the complete Kloosterman matrix has exact operator norm `q` and `UV=P=Hq`, these energies give

\[
\frac1{Hq}\,q\,
\sqrt{HU}\sqrt{qV}
= qN^{o(1)}.
\tag{1036.10}
\]

Thus the one-factor/ratio reorientation recovers the entire historical half-material loss that the naive full-vector completion paid. But it reaches only the **neutral line** after physical `q` restoration. It does not delete the packet.

G1036 adds a sharper exact description of what is still missing.

Define the ratio Fourier field

\[
\boxed{
\mathcal U_q(x)
:=\sum_{z\bmod q}\Gamma_q(z)e_q(zx)
=\sum_{h,u}A_q(h,u)e_q(Nhx\bar u).
}
\tag{1036.11}
\]

Then expanding the Kloosterman sum in (1036.6) and using finite Fourier inversion for `B_q` gives the exact identity

\[
\boxed{
\sum_{z,k}\Gamma_q(z)\widehat B_q(k)S(z,k;q)
=q\sum_{x\bmod q}^{*}\mathcal U_q(x)B_q(\bar x).
}
\tag{1036.12}
\]

Consequently

\[
\boxed{
T_q
=\frac1H\sum_{x\bmod q}^{*}
\mathcal U_q(x)B_q(\bar x).
}
\tag{1036.13}
\]

This is not a new transform producing cancellation; algebraically it is a de-completion of the one-factor Kloosterman form. Its value is theorem-facing: it isolates the missing resource as an ordinary **physical inversion covariance** between the ratio Fourier field and the complementary Vaughan coefficient.

Put

\[
\kappa_q
:=
\frac{
\left|\sum_{x}^{*}\mathcal U_q(x)B_q(\bar x)\right|
}{
\|\mathcal U_q\|_{2,*}\,\|B_q\|_2
},
\qquad 0\le\kappa_q\le1.
\tag{1036.14}
\]

Parseval and (1036.8) give

\[
\|\mathcal U_q\|_{2,*}
\le \sqrt q\,\|\Gamma_q\|_2
\ll (qHU)^{1/2}N^{o(1)},
\tag{1036.15}
\]

while `||B_q||_2<<V^{1/2}N^{o(1)}`. Since `UV=Hq`, (1036.13) yields the exact neutral calibration

\[
\boxed{
|T_q|\ll q\,\kappa_q N^{o(1)}.
}
\tag{1036.16}
\]

Hence a coefficient-specific theorem

\[
\boxed{\kappa_q\ll H^{-\theta}N^{o(1)}}
\tag{1036.17}
\]

for any fixed `theta>0`, uniformly on the physical moduli, would give `qH^{-theta}` per modulus. More weakly—and more compatibly with the surviving physical modulus sign—it is enough to prove the aggregate theorem

\[
\boxed{
\left|
\frac1H\sum_{q\in\mathcal Q_{\rm phys}} b_q
\sum_{x\bmod q}^{*}\mathcal U_q(x)B_q(\bar x)
\right|
\ll_K N H^{-\theta}N^{o(1)}
}
\tag{1036.18}
\]

for some fixed `theta>0` on every compact

\[
K\Subset(9/16,7/12).
\]

If

\[
\eta_K:=\min_{\beta\in K}(\beta-1/2)>0,
\]

then

\[
NH^{-\theta}
=N^{1-\theta(\beta-1/2)}
\le N^{1-\theta\eta_K}.
\tag{1036.19}
\]

Therefore **any fixed incremental `theta>0` closes the entire chosen compact strict U1 cell after the exact half-material recovery**. This is a different theta ledger from (1036.1):

- `Theta` in (1036.1) is the **total legacy material gain** measured against the old architecture; `Theta=1/2` is needed to reach `7/12` there.
- `theta` in (1036.17)--(1036.19) is the **additional gain after the half-material factor has already been recovered and spent returning to neutral**; any fixed positive value suffices.

These two statements are consistent. Counting both as fresh gains would double-count the same material resource.

There is also a sharp deterministic no-go. No estimate of the form `kappa_q<=H^{-theta}` can hold for arbitrary coefficient vectors merely from their `L2` norms or support sizes: for an arbitrary nonzero field `U_q`, one may choose a coefficient on the unit group with

\[
B_q(\bar x)\propto\overline{\mathcal U_q(x)},
\]

which makes `kappa_q=1`. This is the unit-coordinate version of G1043's exact complete-Kloosterman norm saturation. Therefore the missing theorem must use the **actual physical arithmetic relation** between the ratio field, Vaughan coefficients, the fixed target, and preferably the still-signed `q=rp` family before positivity. A coefficient-uniform Hilbert-space improvement is impossible.

Because (1036.18) acts before Stage A and Stage B exist, a proof would simultaneously:

1. keep the fixed adversarial target and exact physical one-count;
2. retain the surviving modulus/Möbius chronology until the theorem call;
3. avoid recreating prime-residual `A0` as a later positive descendant;
4. remove the old post-`4/7` problem, whose Type-I branch is already power harmless in this orientation.

No current frozen project theorem or audited primary theorem used here proves (1036.17) or (1036.18).

\[
\boxed{\textbf{U1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Status and provenance discipline

G1036 is not STRICT BLIND. Positive project inputs were accepted only after checking read-only state and the standard hash sidecars:

```text
4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5  outputs/G917/RESULT.md
d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69  outputs/G923/RESULT.md
acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8  outputs/G924/RESULT.md
e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616  outputs/G980/RESULT.md
90ed489de50816bae137ef2a2a05817156d1c183a6148e6fb6c2a6c3ba78588f  outputs/G1043/RESULT.md
```

`outputs/G975/RESULT.md` exists but at G1036 completion time is not read-only and has no standard `RESULT.sha256` sidecar. Its content is therefore comparison/provisional only and is not used as positive proof input.

The task and protocol hashes are

```text
3a49eb874058ef9c910f0d3ac31fe30ec2edfd99e81e31aa2ea7e95a9dd75658  tasks/G1036.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

## 2. Primary-source use

The only external theorem used positively by G1036 is Irving's Vaughan/Type-I interface from

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372.

The cached primary TeX `outputs/G584/sources/irving_1301.6372.tex` was read directly. Its relevant printed statements are:

- Section 4: Vaughan is used with `U=V<=x^{1/3}`;
- Type I may be restricted to the short factor `L<=U`, while Type II covers `U<=L<=x/U`;
- the `lm~x` Type-II product restriction may be removed by Fourier analysis;
- Lemma 3.3 / the displayed source bound after summing moduli is
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
  \ll (LM+Q^{3/2}L)Q^\epsilon.
  \]

The current arXiv record was also checked on 2026-09-03. It identifies the same Irving paper and shows no withdrawal/correction notice invalidating the source statement used here.

No Blomer--Pascadi or other external theorem is used positively in the new G1036 unit-coordinate reduction; (1036.11)--(1036.18) are finite algebra plus frozen physical energy input.

---

## 3. Exact derivation of the unit-coordinate identity

Starting from (1036.6), expand

\[
S(z,k;q)=\sum_{x\bmod q}^{*}e_q(zx+k\bar x).
\]

Then

\[
\begin{aligned}
&\sum_{z,k}\Gamma_q(z)\widehat B_q(k)S(z,k;q)\\
&=\sum_x^{*}
\left(\sum_z\Gamma_q(z)e_q(zx)\right)
\left(\sum_k\widehat B_q(k)e_q(k\bar x)\right).
\end{aligned}
\]

The first parenthesis is `U_q(x)`. Since

\[
\widehat B_q(k)=\sum_vB_q(v)e_q(-kv),
\]

complete additive orthogonality gives

\[
\sum_k\widehat B_q(k)e_q(k\bar x)
=qB_q(\bar x).
\]

This proves (1036.12), hence (1036.13), term for term. No Cauchy inequality, positivity, target averaging or sign deletion occurs in this conversion.

The identity also explains the exact complete-operator norm `q`: the Kloosterman matrix is two complete Fourier transforms joined by restriction to the unit graph `x\mapsto\bar x`. At the physical theorem interface the desired improvement is therefore precisely an incoherence/covariance statement on that unit graph.

---

## 4. Why Poisson alone still cannot be the new saving

G924's reverse-Poisson geometry and the provisional G975 diagnostic both point to the same chronology warning: the `H^{-1}` material normalization is already the physical Fourier/Poisson Jacobian. Reversing it returns the original one-count progression/fixed-target additive equation rather than creating a second square root.

G1036 does not use G975 positively. Independently, (1036.13) exhibits the same fact after the legal Vaughan reorientation: once the exact completion is undone, the neutral packet is an ordinary physical covariance. Any additional `H^{-theta}` must come from arithmetic decorrelation of the actual fields, not from charging Fourier inversion, Parseval, or support sparsity a second time.

---

## 5. Two beta-range ledgers

### Legacy direct half-material theorem

If a theorem supplies total gain `H^{-Theta}` relative to the old G924 Type-I placement, then

\[
\beta<\frac{4-\Theta}{7-2\Theta}.
\]

In particular:

```text
Theta = 0     -> beta < 4/7
Theta = 1/2   -> beta < 7/12
```

### After the exact reorientation

The Type-I wall is already power harmless and the Type-II energy has already recovered the total half-material loss. If the new physical covariance (1036.18) saves only

\[
H^{-\theta}
\]

with any fixed `theta>0`, then on every compact strict cell

\[
N H^{-\theta}
\le N^{1-c_K},
\qquad
c_K=\theta\min_{\beta\in K}(\beta-1/2)>0.
\]

Thus the reachable beta range of an incremental positive-theta theorem is the **whole compact strict maintained strip**, up to but not including the endpoints where a uniform compact margin is not asserted.

---

## 6. Weakest sufficient successor theorem

The preferred target is the aggregate version because it retains the physical `q=rp` sign and one-count until the theorem call.

> **G1036 physical inversion-covariance theorem.** For every compact `K subset (9/16,7/12)`, there exists a fixed `theta_K>0` (or one uniform fixed `theta>0`) such that for every sufficiently large adversarial even target `N`, after the exact physical one-count, legal Vaughan cutoff `U_0=H`, finite atom decomposition and good/bad fixed-target gcd separation,
> \[
> \left|
> \frac1H\sum_{q\in\mathcal Q_{\rm phys}}b_q
> \sum_{x\bmod q}^{*}
> \mathcal U_q(x)B_q(\bar x)
> \right|
> \ll_K N H^{-\theta_K}N^{o(1)}.
> \]
> The theorem must use the actual physical coefficient pair and may use the signed cross-`q` aggregate. It is not required, and in coefficient-uniform form is impossible, to improve the complete Kloosterman operator norm for arbitrary vectors.

A stronger pointwise sufficient form is `kappa_q<<H^{-theta}`. It is not logically necessary if cross-modulus cancellation is available.

No present theorem proves either form.

---

## 7. Diagnostics

`outputs/G1036/CHECKER.py` verifies:

1. the exact legacy frontier formula and `Theta=1/2 -> 7/12`;
2. legality of `U_0=H` throughout the maintained strip;
3. the reoriented Type-I top exponent `5/6`;
4. the neutral Type-II norm identity `sqrt(HU)sqrt(qV)=Hq` when `UV=Hq`;
5. by finite exact Fourier/Kloosterman computation for several prime moduli, equality of the original one-factor packet, the completed Kloosterman form, and the unit-coordinate de-completion (1036.13);
6. Parseval for the ratio Fourier field;
7. positivity of the incremental fixed-power exponent on compact strict beta cells.

Recorded output:

```text
G1036_DIAGNOSTICS=PASS
legacy_total_theta_frontier: beta=(4-theta)/(7-2theta), theta=1/2 -> 7/12
reoriented_typeI_top_exponent=5/6
typeII_ratio_energy_plus_completion=neutral_q_per_modulus
exact_unit_coordinate_decompletion=PASS
remaining_incremental_theta: any fixed theta>0 on compact strict beta cells
```

The finite checker validates identities only; it is not evidence for an asymptotic covariance estimate.

---

## 8. Claim ledger

| Claim | G1036 status |
|---|---|
| G924 legacy frontier `beta<(4-Theta)/(7-2Theta)` | frozen proved input / independently rechecked algebra |
| total legacy `Theta=1/2` reaches strict `7/12` | proved consequence |
| exact pre-split reciprocal packet | frozen G923 input |
| cutoff `U_0=H` is Irving-source legal | primary-source checked + exact exponent algebra |
| reoriented Type I is power harmless through strict `7/12` | proved consequence |
| ratio-energy one-factor completion recovers the historical half-material loss | frozen G1043 input + norm algebra rechecked |
| this recovery itself deletes the packet | **NO; it reaches neutral only** |
| exact unit-coordinate de-completion (1036.12)--(1036.13) | **NEW PROVED LEMMA** |
| normalized missing resource is the physical inversion covariance `kappa_q` | **NEW EXACT THEOREM INTERFACE** |
| arbitrary coefficient vectors admit a fixed `H^{-theta}` covariance saving | **FALSE; norm saturation can give `kappa_q=1`** |
| any fixed incremental `theta>0` closes a compact strict beta cell | **PROVED SUFFICIENCY** |
| G975 used as positive input | **NO; provisional comparison only** |
| target averaging used | **NO** |
| sign reused after positivity | **NO** |
| pre-Cauchy covariance theorem proved | **OPEN** |
| U1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

The clean conclusion of G1036 is that the phrase “prove an `H^{-1/2}` pre-Cauchy theorem” now has to be split into two different statements.

In the old G924 architecture, a **total** half-material gain is exactly the amount needed to move the `4/7` frontier to `7/12`. But the later frozen G1043 reorientation recovers that entire factor by exact ratio-energy bookkeeping: choosing the Vaughan cutoff at `H` makes Type I harmless, and completing only one Type-II factor lands at the neutral line.

G1036 then de-completes that neutral Type-II form exactly:

\[
T_q=\frac1H\sum_{x\bmod q}^{*}\mathcal U_q(x)B_q(\bar x).
\]

So the remaining obstruction is not an unidentified complete-Kloosterman estimate. It is a concrete fixed-target inversion covariance of the actual physical ratio field and complementary Vaughan coefficient. Energy alone is exactly neutral and arbitrary vectors can saturate it. The theorem must therefore be coefficient-specific or exploit the surviving signed `q=rp` family before positivity.

After the recovered half-material factor, **any fixed additional `H^{-theta}`, `theta>0`, is sufficient on every compact strict beta cell**. No such arithmetic covariance theorem is proved here.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
