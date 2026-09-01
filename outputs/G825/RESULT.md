# G825 RESULT — one-sided Cauchy plus complete inverse-sampling Parseval restores the full M2 material H-power

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g825-260901`
Logical session: `s_1de1b8b16d5389b32478812b`

## Verdict

\[
\boxed{\textbf{NEW PROVED HYBRID LARGE-D LEMMA: ONE POSITIVE OPERATION IN }p_2\textbf{ RECOVERS THE FULL }H\textbf{ POWER}}
\]

on every frozen G790/G794 separated pre-`h`-Poisson tensor cell, up to the already-declared fixed polylogarithmic tensor/lift/restoration budget.

The crucial point is that after the exact G790 coherent contraction, one should **not** expand the `p_2`-Cauchy second moment and then bound every off-diagonal reciprocal-prime sum separately. Instead, for each large divisor shell `d`, use the fact that the sampled points

\[
p_2\longmapsto C_d\overline{p_2}\pmod d
\]

are distinct and dominate their second moment by the complete additive Parseval moment modulo `d`.

For the M2 phase

\[
 e_d\!\left(C_d h\overline{p_1p_2}\right),
\]

the frequency map

\[
(h,p_1)\longmapsto h\overline{p_1}\pmod d
\]

is injective as soon as

\[
 d>C_*HP,
\]

where `C_*` is a fixed support constant. Indeed `HP=Q^{3\beta-1}=o(Q)` on

\[
\frac47<\beta<\frac7{12}.
\]

This turns one-sided Cauchy into the exact bound

\[
\boxed{
\left|\sum_{p_2} b_2(p_2)
\sum_{h,p_1} a_h b_1(p_1)
 e_d(C_dh\overline{p_1p_2})\right|
\le
d^{1/2}\|a\|_2\|b_1\|_2\|b_2\|_2.
}
\tag{825.1}
\]

For cardinality-scale coefficients this is

\[
\ll P\sqrt{Hd},
\]

hence at `d\asymp Q`, using `P^2=QH`,

\[
P\sqrt{HQ}=P^2.
\]

The trivial three-variable mass is `HP^2`, so (825.1) recovers **exactly one full factor `H`**. For normalized smooth prime weights the same calculation gives the corresponding prime-density `L^2` factor before the fixed tensor/restoration logs are returned.

The complementary divisors `d\le C_*HP` are already power-small from the exact G790 shell coefficient

\[
\frac1{\phi(r/d)}.
\]

Indeed

\[
\sum_{d\mid r\atop d\le C_*HP}\frac1{\phi(r/d)}
\ll \frac{HP}{r}Q^{o(1)},
\tag{825.2}
\]

and therefore their trivial contribution, relative to the desired fixed-`r` scale `P^2`, is

\[
\frac{H^2P}{Q}Q^{o(1)}
=Q^{5\beta-3+o(1)}
\le Q^{-1/12+o(1)}.
\tag{825.3}
\]

Thus the whole coherently contracted divisor shell on one fixed `(r,s)` separated tensor satisfies

\[
\boxed{
E_{r,s}\ll P^2L^{O(1)}
}
\tag{825.4}
\]

uniformly for the near-primitive M2 family `r=Q^{1-o(1)}`. More precisely, before allowing the declared tensor/localizer logarithmic budget, normalized prime-indicator weights give a clean `P^2/\log P` scale on the large-divisor part.

Returning to the physical G418/G794 normalization,

\[
H^{-1}
\sum_{s\le L^B}\frac1{\phi(s)}
\sum_{r\asymp Q/s}\mu(r)E_{r,s},
\]

positive restoration **after** (825.4) costs only

\[
H^{-1}\cdot Q\cdot P^2L^{O(1)}
=
\boxed{Q^2L^{O(1)}}.
\tag{825.5}
\]

Hence G825 removes the fixed-power deficit

\[
H Q^{-c_0}
\]

identified by hostile G794. The `H` wall is not intrinsic to the coherent G790 kernel.

However, (825.5) is a critical-scale statement up to fixed logarithms, not yet the missing certified negative logarithm for the complete M2 packet. The tensor/Mellin decomposition and the remaining physical Route125/descendant restoration have a fixed logarithmic budget, and G825 does not prove that a spare `L^{-\delta}` survives all of it. Therefore:

\[
\boxed{\textbf{G794's material-}H\textbf{ power wall is crossed on the frozen separated tensor architecture, but M2 remains OPEN.}}
\]

\[
\boxed{\textbf{Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen starting point

G794 hostile-certified the exact local part of G790 and repaired only its global restoration ledger. After the primitive-character/full-Fourier contraction, one fixed legal pre-Poisson tensor cell has divisor phases

\[
 e_d\!\left(C_dh\overline{p_1p_2}\right),
\qquad d\mid r,
\tag{825.6}
\]

with

\[
C_d\equiv \overline{r/d}\,N\overline{s}\pmod d,
\qquad (C_d,d)=1,
\]

and exact shell coefficient

\[
\frac{1}{\phi(r/d)}.
\tag{825.7}
\]

The physical scales are

\[
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
P^2=QH,
\qquad
\frac47<\beta<\frac7{12},
\tag{825.8}
\]

and the near-primitive conductor satisfies

\[
r\asymp Q/s,
\qquad s\le L^B.
\tag{825.9}
\]

G418, explicitly rechecked for this task, gives a `L^C`-controlled tensor Fourier/Mellin decomposition of the smooth physical weight into products of one-variable weights in `q,h,p_1,p_2`, with arbitrary-power tail. Therefore on one legal separated tensor the inner coefficients really have the form

\[
a_hb_1(p_1)b_2(p_2).
\tag{825.10}
\]

The exact `(h,s)=1` and inherited unit masks may be absorbed into the allowed one-variable/support restrictions; no `h`-Poisson transform is performed here.

**Classification:** frozen/hash-valid G418 + G790 + hostile G794 input.

---

## 2. One-sided Cauchy lemma

Fix one legal `(r,s,d)` shell and write

\[
S_d
:=
\sum_{p_2\asymp P}b_2(p_2)
\sum_{h\asymp H}\sum_{p_1\asymp P}
 a_hb_1(p_1)
 e_d(C_dh\overline{p_1p_2}).
\tag{825.11}
\]

For `a mod d`, define

\[
T_d(a)
:=
\sum_{h,p_1}a_hb_1(p_1)
 e_d(ah\overline{p_1}).
\tag{825.12}
\]

Then

\[
S_d
=
\sum_{p_2}b_2(p_2)
T_d(C_d\overline{p_2}).
\tag{825.13}
\]

Apply Cauchy **only in `p_2`**:

\[
|S_d|^2
\le
\|b_2\|_2^2
\sum_{p_2}|T_d(C_d\overline{p_2})|^2.
\tag{825.14}
\]

This is the only positive quadratic operation in the proof.

---

## 3. Large divisors: the frequency map is injective

Let the fixed dyadic support constants be absorbed into `C_*`, and assume

\[
d>C_*HP.
\tag{825.15}
\]

Because

\[
\frac HP=Q^{\beta-1}\to0,
\]

for sufficiently large `Q` every supported `h` is strictly smaller than every supported prime `p_1`.

Suppose two supported pairs satisfy

\[
h_1\overline{p_1}\equiv h_2\overline{p_1'}\pmod d.
\]

Since the prime variables are units modulo the inherited conductor shell,

\[
d\mid h_1p_1'-h_2p_1.
\tag{825.16}
\]

The fixed dyadic support and (825.15) give

\[
|h_1p_1'-h_2p_1|<d.
\]

Hence

\[
h_1p_1'=h_2p_1.
\tag{825.17}
\]

If `p_1\ne p_1'`, primality forces `p_1\mid h_1`, impossible because `0<h_1<p_1`. Therefore `p_1=p_1'`, then `h_1=h_2`.

Thus

\[
\boxed{
(h,p_1)\mapsto h\overline{p_1}\pmod d
\text{ is injective for }d>C_*HP.
}
\tag{825.18}
\]

Also `d\gg HP\gg P`, so distinct supported `p_2` give distinct residues `C_d\overline{p_2} mod d`.

**Classification:** new elementary proved lemma.

---

## 4. Complete additive Parseval gives the full H gain

Because the `p_2` inverse samples are distinct and the summands in the second moment are nonnegative,

\[
\sum_{p_2}|T_d(C_d\overline{p_2})|^2
\le
\sum_{a\bmod d}|T_d(a)|^2.
\tag{825.19}
\]

Complete additive Parseval gives

\[
\sum_{a\bmod d}|T_d(a)|^2
=
d
\sum_{z\bmod d}
\left|
\sum_{h\overline{p_1}\equiv z\,(d)}
a_hb_1(p_1)
\right|^2.
\tag{825.20}
\]

By injectivity (825.18), every frequency fiber contains at most one pair, so

\[
\sum_{a\bmod d}|T_d(a)|^2
=
d\sum_{h,p_1}|a_hb_1(p_1)|^2.
\tag{825.21}
\]

Combining (825.14), (825.19), and (825.21) proves

\[
|S_d|
\le
\sqrt d\,\|a\|_2\|b_1\|_2\|b_2\|_2,
\]

which is (825.1).

On the bare cardinality scale,

\[
\|a\|_2\ll H^{1/2},
\qquad
\|b_i\|_2\ll P^{1/2},
\]

so

\[
|S_d|\ll P\sqrt{Hd}.
\tag{825.22}
\]

At `d\le r\ll QL^{O(1)}` this is

\[
\ll P\sqrt{HQ}\,L^{O(1)}
=P^2L^{O(1)}.
\tag{825.23}
\]

Compared with the trivial `HP^2`, the saving is exactly `H`.

For normalized smooth prime indicators,

\[
\|b_i\|_2^2\ll \frac P{\log P}L^{O(1)},
\]

so before the declared tensor/restoration budget is reinserted one has the cleaner

\[
|S_d|\ll \frac{P^2}{\log P}L^{O(1)}.
\tag{825.24}
\]

No external analytic theorem is used in (825.18)--(825.24).

**Classification:** new proved hybrid Cauchy/Parseval theorem.

---

## 5. Large-divisor shell restoration

The exact G790 divisor coefficients satisfy

\[
\sum_{d\mid r}\frac1{\phi(r/d)}
=
\frac r{\phi(r)}.
\tag{825.25}
\]

Therefore after proving (825.1) for each `d>C_*HP`, one may restore those divisor shells positively:

\[
\begin{aligned}
E_{r,s}^{\rm large}
&\ll
\|a\|_2\|b_1\|_2\|b_2\|_2
\sum_{d\mid r\atop d>C_*HP}
\frac{\sqrt d}{\phi(r/d)}\\
&\le
\sqrt r\,\frac r{\phi(r)}
\|a\|_2\|b_1\|_2\|b_2\|_2.
\end{aligned}
\tag{825.26}
\]

Since `r/phi(r)=L^{o(1)}` and `r=Q^{1-o(1)}`, this is `P^2L^{O(1)}` on the M2 scale.

The outer physical `mu(r)` has not been used to obtain this gain. One may retain the representation

\[
\sum_r\mu(r)E_{r,s}
\]

linearly after (825.26). If a later positive restoration over `r` is chosen, that sign is spent only **after** the full `H` gain has already been obtained and is never reused.

**Classification:** proved restoration from frozen exact shell mass.

---

## 6. Small divisors are power-small at the new threshold HP

The large-divisor Parseval lemma requires `d>C_*HP`. The complementary shell is much larger than G790's old `P^{3/4}` cutoff, so it must be rechecked rather than assumed harmless.

For `d\mid r` and `d\le D_*:=C_*HP`, put `e=r/d`. Then

\[
e\ge r/D_*.
\]

Using `1/phi(e)\ll e^{-1}L^{O(1)}` on squarefree divisors and `tau(r)=Q^{o(1)}` gives

\[
\boxed{
\sum_{d\mid r\atop d\le D_*}
\frac1{\phi(r/d)}
\ll
\frac{D_*}{r}Q^{o(1)}.
}
\tag{825.27}
\]

Trivially,

\[
|S_d|\ll HP^2L^{O(1)}
\tag{825.28}
\]

on the cardinality scale. Hence, using `r=Q^{1-o(1)}`,

\[
E_{r,s}^{\rm small}
\ll
HP^2\frac{HP}{Q}Q^{o(1)}
=P^2Q^{5\beta-3+o(1)}.
\tag{825.29}
\]

Now

\[
5\beta-3
<5\cdot\frac7{12}-3
=-\frac1{12}.
\tag{825.30}
\]

At the lower edge it equals `-1/7`. Thus the whole small-divisor shell is a genuine fixed-power error relative to the desired `P^2` scale.

This proves (825.2)--(825.4).

**Classification:** new proved M2 shell split.

---

## 7. Global H-restoration ledger

G794's repaired pre-Poisson physical block has the scale

\[
\mathcal B
=
H^{-1}
\sum_{s\le L^B}
\frac{1}{\phi(s)}
\sum_{r\asymp Q/s}
\mu(r)E_{r,s}
\tag{825.31}
\]

up to the fixed exact lift/tensor/descendant coefficients already audited there.

The lift/conductor family satisfies

\[
\sum_{s\le L^B}\frac1{\phi(s)}\#\{r\asymp Q/s\}
\ll
Q\sum_{s\le L^B}\frac1{s\phi(s)}
\ll Q.
\tag{825.32}
\]

Inserting (825.4) and restoring positively only now gives

\[
|\mathcal B|
\ll
H^{-1}\,Q\,P^2L^{O(1)}
=Q^2L^{O(1)}.
\tag{825.33}
\]

This should be compared with G794's pointwise-prime restoration

\[
Q^2H Q^{-c_0}L^{O(1)},
\]

which was worse than critical by a fixed power. G825 removes precisely that material factor `H`.

The gain is not obtained from the cross-conductor Möbius sign and therefore does not force its premature destruction. It comes from exact large-`d` injectivity and one complete Parseval moment after a single Cauchy in one prime.

**Classification:** proved power ledger on the frozen G794 separated architecture.

---

## 8. Why termwise prime-reciprocal estimates are the wrong move after Cauchy

It is instructive to expand (825.14). One gets prime reciprocal sums of the form

\[
\sum_{p_2\asymp P}
 e_d\!\left(
C_d(h_1\overline{p_1}-h_2\overline{p_1'})\overline{p_2}
\right).
\tag{825.34}
\]

If every off-diagonal term is bounded separately by the frozen Korolev--Changa consequence

\[
\ll P d^{-\kappa},
\qquad
\kappa=\alpha_K/20=0.001732\ldots,
\]

then schematically

\[
\sum_{p_2}|T_d(\overline{p_2})|^2
\ll
HP^2+H^2P^3d^{-\kappa},
\tag{825.35}
\]

so Cauchy gives an off-diagonal contribution

\[
\ll HP^2d^{-\kappa/2}.
\tag{825.36}
\]

Thus the source saving is merely halved. To pay the missing `H=Q^{2\beta-1}` at `d\asymp Q` one would need

\[
\frac\kappa2\ge 2\beta-1\ge\frac17,
\]

which is impossible by more than two orders of magnitude.

Even a hypothetical termwise square-root estimate `\ll d^{1/2}` in (825.34) would give only

\[
\frac{d^{1/4}}{P^{1/2}}
\asymp H^{-1/4}
\]

relative to the trivial three-variable mass when `d\asymp Q`; it still would not recover `H`.

The exact complete moment (825.20) is qualitatively stronger because it does **not** bound the off-diagonal pairs separately. Their aggregate cancels by additive orthogonality once the frequency fibers are known to be singletons.

Therefore the correct G825 conclusion is:

\[
\boxed{\textbf{one-sided Cauchy works, but only when followed by complete Parseval/large-sieve orthogonality, not termwise Kloosterman.}}
\]

Korolev--Changa is used here only as a frozen comparison/no-go benchmark, not as a positive input to the G825 theorem.

---

## 9. Symmetry and sign chronology

The phase is symmetric in `p_1,p_2`, so the whole argument may be run with Cauchy in `p_1` instead. The untouched prime then supplies the injective frequency coordinate together with `h`.

Sign/positivity ledger:

1. `N` is fixed and adversarial throughout; there is no target average.
2. G790's primitive/full-Fourier contraction is performed before G825 begins.
3. The exact `(h,s)=1` and inherited unit masks remain in the coefficient support.
4. Cauchy is taken only in one physical prime variable.
5. Any phases/signs inside the separated `(h,p_1)` coefficients are spent once in the resulting `L^2` norm and are never reused.
6. The outer cross-conductor `mu(r)` may remain linear through the entire fixed-`r` proof; it is not the source of the `H` gain.
7. Triangle restoration over divisor shells uses the exact positive shell mass only after each large shell already satisfies (825.1).
8. If one finally restores `r` positively to obtain (825.33), `mu(r)` is then spent and never reused.
9. No prime, sign, or lift is counted twice.

---

## 10. What is proved and what remains open

### Proved in G825

- a one-sided `p_2` Cauchy lemma that keeps the `h x p_1` reciprocal phase intact;
- injectivity of `(h,p_1) -> h inv(p_1) mod d` for `d>C_*HP` on the physical M2 prime/material boxes;
- complete additive Parseval bound (825.1);
- exact full-`H` power recovery on every large divisor shell;
- a new `d<=C_*HP` shell estimate showing the complementary shell is power-small by at least `Q^{-1/12+o(1)}` relative to `P^2` at the upper M2 edge;
- fixed-`(r,s)` bound `E_{r,s}<<P^2 L^{O(1)}`;
- global restoration to `Q^2L^{O(1)}`, removing G794's fixed-power `H` deficit;
- termwise reciprocal-prime estimates after Cauchy are quantitatively insufficient and should not be used in place of the complete moment.

### Not proved in G825

- a spare uniform `L^{-delta}` after **all** Route125 tensor/localizer/descendant restoration;
- a theorem for a genuinely nonseparable physical weight without invoking the frozen G418 tensor expansion;
- automatic deletion of the corrected post-`h`-Poisson G789/G791 hard collar;
- a global M2 deletion;
- binary Goldbach.

The result should therefore be treated as a strong candidate structural advance at the G794 joint-`h` wall, suitable for immediate hostile duplication and parent integration, but not as a completed Goldbach proof.

---

## 11. Diagnostics

`outputs/G825/CHECKER.py` reports:

```text
PASS M2 scale: HP=o(Q) and small-shell ratio <= Q^(-1/12) at upper edge
PASS KC-after-Cauchy comparison: kappa/2=0.000866208648 << 1/7
PASS injective frequency map on composite d=1729, pairs=9
PASS full additive Parseval relerr=1.533e-15
PASS one-sided Cauchy + injective inverse sampling + Parseval bound
ALL_G825_DIAGNOSTICS_PASSED
```

These finite computations are diagnostic only. The infinite injectivity and Parseval statements are proved above.

---

## 12. Provenance

Frozen/hash-valid project evidence used:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
ef709b1fa598ca4b85381f5a2b48524c77edc26b83ba00b9b929cad547811bf3  tasks/G825.md
7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07  outputs/G418/RESULT.md
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  outputs/G679/RESULT.md
989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c  outputs/G789/RESULT.md
4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252  outputs/G790/RESULT.md
f122fe5ec4fa21cbfa57915a46a20974c6ef50e68126e166c63e656264c3e453  outputs/G791/RESULT.md
b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45  outputs/G794/RESULT.md
fcd2eca863752b4b0721ac1f1427d0bdf6f0c2a3d608d4b9a69a853c4ec2d4ea  synthesis/PARENT_ROUTE_394_hostile_repair_M2_G790_joint_h_wall.md
aa23ff2121b5b4793708136f5fcab185a8b4b075f94c34c9027ca05172e9adee  synthesis/PARENT_ROUTE_395_wave33_full_maintained_frontier.md
```

No unfinished sibling output was used.

No external theorem is used positively in the new G825 proof. The Korolev--Changa exponent appears only as a comparison/no-go using G794's already frozen primary-source audit.

No target averaging was used. No Lean/lake command was run. No push/reset/rebase/clean was performed.

---

## Parent-facing bottom line

G794 correctly found that freezing `h` before the reciprocal-prime estimate loses a material factor `H`. G825 shows that the natural asymmetric repair actually works on the frozen separated tensor packet, but for a reason stronger than a new Kloosterman estimate.

After G790's exact coherent contraction, keep `h` and one prime together, Cauchy only in the other prime, and do **not** estimate the resulting off-diagonal reciprocal-prime sums one by one. For every divisor `d>C_*HP`, the physical box has `HP<d` and `H<P`, so `(h,p_1)->h inv(p_1) mod d` is injective. The inverse `p_2` samples are also distinct. Enlarging the sampled second moment to the complete residue system and applying additive Parseval gives `sqrt(d)||a||_2||b_1||_2||b_2||_2`, which at `d~Q` is `P^2`, exactly a full factor `H` below the trivial `HP^2`. The complementary shell `d<=C_*HP` has exact G790 coefficient mass `<<HP/r`, and its trivial contribution is `P^2 Q^{5beta-3+o(1)}`, hence power-small throughout M2. Restoring `r,s` after this gives the critical `Q^2L^{O(1)}` scale instead of G794's `Q^2H Q^{-c0}`.

So the **fixed-power material-H wall is crossed**. What remains is logarithmic/interface certification: prove that enough negative logarithm survives the frozen tensor/localizer and full descendant restoration, or find a way to retain the clean prime-density gain without paying it back. M2 and Goldbach remain open.
