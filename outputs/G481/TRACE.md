# G481 TRACE — I30 exterior and nu-to-zero bridge beyond the Irving polygon

Date: 2026-08-30
Durable child: `goldbach-g481-260830`
Logical session: `s_82f4d84167ffcc185b02a931`

## 0. Protocol / scope

Task `tasks/G481.md` asks for two coupled audits:

1. attack immediately outside the hostile-certified Route196/G455 Irving polygon, especially the binding lines
   \[
   34\alpha+21\nu=18,
   \qquad
   19\alpha+10\nu=10;
   \]
2. determine whether the fixed-positive-power theorem and Route179's subpower first-high theorem can be joined as `nu -> 0` without an uncovered mesoscopic scale.

Fixed adversarial even `N` is retained throughout. Project writes are confined to `outputs/G481`. No Lean/lake and no push/reset/rebase/clean.

The task contained no blind-duplicate fence.

`tasks/G481.md` has a UTF-8 BOM plus one embedded NUL in the string `00_RESEARCH_PROTOCOL.md`; Local Shell's text reader therefore classified it as binary. I decoded the immutable task bytes explicitly as UTF-8 and did not modify the task file.

## 1. Project/source reading

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_196_hostile_certified_Irving_positive_power_first_high.md`;
- `outputs/G455/{RESULT,TRACE}.md`;
- `outputs/G459/{RESULT,TRACE}.md`;
- `synthesis/PARENT_ROUTE_179_hostile_certified_size_biased_first_high_collapse.md`;
- `synthesis/PARENT_ROUTE_166_certified_postroot_QR_reflected_prime_endpoint_import.md`;
- `synthesis/PARENT_ROUTE_185_hostile_certified_Irving_fixed_cofactor_Route119_closure.md`;
- independent imported endpoint proof `...Goldbach conjecture-independent/outputs/I29D/RESULT.md`;
- G437/G438 hostile audits of Route185's fixed-cofactor reciprocity/Vaughan interface;
- G423's literature map for reciprocal-prime and Kloosterman-fraction theorems.

Primary sources read:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013), local extraction `outputs/G423/sources/irving2013.txt`, SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`;
- R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), Theorem 2, cached extraction in G423;
- E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), averaged Theorem 5, cached extraction in G423.

Irving's PDF was visually inspected. Child-owned renders retained:

- `irving_p5.png`: Lemma 3.1, arbitrary coefficients / arbitrary moment `k`;
- `irving_p6.png`: Lemma 3.2, fixed-numerator average;
- `irving_p11.png` and `irving_p12.png`: Theorem 1.1 Vaughan optimization.

## 2. Certified Route196 baseline

Write
\[
P=N^{\alpha+o(1)},\qquad S=N^{\nu+o(1)},
\qquad \alpha>1/2,\quad\nu>0.
\]

G455/G459 use the exact off-diagonal CRT orientation
\[
q=s_1p_2\asymp SP
\]
with reciprocal prime `p_1~P`. Irving Theorem 1.1 gives
\[
B_I(SP,P)
=(SP)^{5/4}P^{5/8}
 +(SP)P^{9/10}
 +(SP)^{7/6}P^{13/18}.
\]
The second-moment normalization is
\[
T_{\rm off}\ll S B_I(SP,P)N^{o(1)},
\qquad T_{\rm target}=NS,
\]
so the exact fixed-power inequalities are
\[
15\alpha+10\nu<8,
\quad19\alpha+10\nu<10,
\quad34\alpha+21\nu<18.
\]
For `alpha>1/2` the first is redundant. The active lines cross at `(30/59,2/59)`, and the open positive-power region has limiting right endpoint `(10/19,0)`.

## 3. Full Irving higher-moment audit: both binding lines survive

Irving Lemma 3.1 is stronger than the printed Theorem 1.1 in that it allows arbitrary integer moment `k>=1`. I checked whether merely reoptimizing all `k` moves either Route196 line.

Put
\[
Q=x^r,\qquad L=x^z,\qquad M=x^{1-z}.
\]
Including the outer modulus factor `Q`, Lemma 3.1's two terms have x-exponents
\[
A_k(r,z)
=r+\frac12+\frac z2+\frac{r-z}{2k},
\]
\[
B_k(r,z)
=r+1-\frac{z}{2k}.
\]
Since both Type-II variables have arbitrary coefficients, one may also use the swapped orientation `z -> 1-z`.

### 3.1 Central block z=2/5

For `z=2/5`,
\[
A_k=r+\frac7{10}+\frac{r-2/5}{2k},
\qquad
B_k=r+1-\frac1{5k}.
\]
For `1<=r<6/5`:

- `k=2` gives `max(A_2,B_2)=r+9/10`;
- for `k>=2`, `B_k>=r+9/10`;
- for `k=1`, `A_1-(r+9/10)=r/2-2/5>0`.

The swapped `z=3/5` orientation has the same minimum (at `k=3`). Hence the full moment hierarchy still contains the unavoidable bound
\[
\boxed{Qx^{9/10}},
\]
which is exactly Route196's line
\[
\boxed{19\alpha+10\nu=10}.
\]

### 3.2 Edge block z=2/3

For `z=2/3`, `k=3` gives
\[
\max(A_3,B_3)=A_3
=\frac76r+\frac{13}{18}.
\]
For `1<=r<7/6`:

- `k<=2` has `A_k>A_3`;
- `k>=4` has `B_k>=r+11/12>A_3`;
- the swapped `z=1/3` orientation is also larger.

Thus the optimal integer moment is still `k=3`, leaving the unavoidable term
\[
\boxed{Q^{7/6}x^{13/18}},
\]
and exactly Route196's line
\[
\boxed{34\alpha+21\nu=18}.
\]

So “use larger k in Irving” does **not** move either current binding line in the relevant `Q/x=S=N^{\nu}` neighborhood.

A structural reason is also visible in Irving Lemma 2.3: its `QM^k` diagonal comes from exact reciprocal identities valid for every modulus. The physical semiprime moduli `s_1p_2` are still a power-dense family, so simply restricting the full q-average to that semiprime subset gives no free power on this diagonal. This is a no-free-gain observation, not an impossibility theorem for a genuinely new structured-modulus estimate.

## 4. Direct Baker / Fouvry-Shparlinski / second-high tests

The same direct orientation `Q=SP,x=P` gives the already source-checked weaker regions:

- Baker Theorem 2:
  \[
  19\alpha+11\nu<10,
  \qquad23\alpha+12\nu<12;
  \]
- Fouvry--Shparlinski averaged theorem:
  \[
  19\alpha+13\nu<10,
  \qquad23\alpha+13\nu<12.
  \]

Thus neither direct average moves the Irving frontier.

A second-high peel of the Route179 residual also does not uniformly move a fixed-power boundary using current interfaces. The second prime above `R` may still have only subpower size `N^{o(1)}`. Such a factor changes the exponent ledger by `o(1)`, not by a fixed amount. A fixed-positive-power second-high gives useful subfamilies, but a finite-depth decomposition cannot assign such a positive exponent uniformly to every residual fiber. No whole-packet exterior theorem follows from that maneuver alone.

No legal signed `s_1,s_2` cancellation was found after the long-variable Cauchy step: the theorem-facing paired form is already nonnegative at the stage where G455 applies the modulus average. A gain from retaining signed pair cancellation would require a new pre-Cauchy or vector-valued theorem, not a rearrangement of the certified scalar estimates.

## 5. New exact joint-product Fourier lemma

The useful new observation comes from reexamining Route185's exact reciprocity rather than character-expanding after a residue split.

For `(cp,q)=1`,
\[
\boxed{
e_q(A\overline{cp})
=e_{cq}(A\bar p)e_c(-A\bar q\bar p).}
\tag{5.1}
\]
Put, on the unit group modulo `c`,
\[
f(u)=e_c(-A\bar u).
\]
Since `\bar q\bar p=\overline{qp}` modulo c,
\[
f(qp)=\sum_{\chi\bmod c}\gamma_\chi\chi(qp)
      =\sum_{\chi\bmod c}\gamma_\chi\chi(q)\chi(p),
\tag{5.2}
\]
where character orthogonality/Parseval gives
\[
\boxed{\sum_\chi|\gamma_\chi|\le\sqrt{\varphi(c)}\le c^{1/2}.}
\tag{5.3}
\]

This is stronger for positive-power `c` than the deliberately crude Route185 implementation that first split `q mod c` and then expanded in p. **No residue-class split modulo c is necessary.** On each physical q, `|chi(q)|=1`, so that factor disappears after the q-level absolute value. In Vaughan Type II,
\[
\chi(lm)=\chi(l)\chi(m),
\]
so the coefficient arrays are fixed and independent of the transformed modulus `C=cq`.

Consequently, when Irving Lemma 3.2 is applied at modulus scale `cQ`, the exact positive-c loss relative to the formal `c=1` Type-II terms is only
\[
\boxed{c^{3/2+\epsilon}}
\]
for `QLM^{1/2}` and
\[
\boxed{c^{1+\epsilon}}
\]
for `Q^{1/2}L^{5/4}M^{3/2}`.
The missing extra factor c is precisely the avoided residue split.

Type I remains on the original modulus and uses Irving Lemma 3.4 with `max_(a,q)=1`, exactly as in hostile-certified Route185. Nonprimitive Type-I layers are descended separately.

`CHECKER.py` verifies (5.1) exactly on 102,004 finite coprime tuples. The character expansion (5.2)--(5.3) is finite-group Fourier orthogonality, not a numerical hypothesis.

## 6. Positive-power hybrid applied to the G455 packet

In the G455 off-diagonal packet fix `(m_1,s_1,s_2,h)`. Its reciprocal phase may be written
\[
e_{q_0}(A\overline{s_2p_1}),
\qquad
q_0=s_1p_2\asymp SP,
\]
\[
A=hN'\frac{s_1-s_2}{m_1}.
\]
Thus (5.1) applies with
\[
c=s_2\asymp S,
\qquad Q\asymp SP,
\qquad x=P.
\]
For fixed `(s_1,s_2,h)`, `A` is literally fixed while `p_2` / the transformed modulus varies. Irving Lemma 3.2 therefore has the required fixed-numerator interface. It does not require `(A,C)=1`.

At the material frequency endpoint,
\[
|A|\ll P^2S^2N^{o(1)},
\qquad
LM\,cQ\asymp P\cdot S^2P=P^2S^2,
\]
so Lemma 3.2's conductor factor
\[
\left(1+\frac{|A|}{LMcQ}\right)^{1/2}
\]
is `N^{o(1)}` (indeed O(1) at the power level).

For Vaughan parameter `U`, the three relevant contributions for a fixed `(s_1,s_2,h)` are
\[
S^{3/2}(SP)P\,U^{-1/2},
\]
\[
S(SP)^{1/2}P^{11/8},
\]
\[
(SP)^{3/2}U
\]
(Type II first, Type II second, Type I respectively).
Balancing the first and Type I would choose
\[
U=S(SP)^{-1/3}P^{2/3}=S^{2/3}P^{1/3}>P^{1/3}.
\]
Vaughan therefore hits the literal cap
\[
\boxed{U=P^{1/3}.}
\]
The Type-I term is then dominated, and the per-pair prime/modulus estimate is
\[
\boxed{
B_{\rm JF}
\ll N^{o(1)}
\left(S^{5/2}P^{11/6}+S^{3/2}P^{15/8}\right).
}
\tag{6.1}
\]

Now restore the **complete** physical `s_1,s_2` families. This costs `S^2`; no hidden cancellation is assumed. The original Poisson prefactor and material-frequency count still cancel exactly:
\[
\frac{L}{m_1P^2}H=1.
\]
Hence the hard-hard second moment satisfies
\[
\boxed{
T_{\rm JF}
\ll N^{o(1)}
\left(S^{9/2}P^{11/6}+S^{7/2}P^{15/8}\right).
}
\tag{6.2}
\]
Against the same target `NS`, the exact new inequalities are
\[
\boxed{11\alpha+21\nu<6,}
\tag{6.3}
\]
\[
\boxed{15\alpha+20\nu<8.}
\tag{6.4}
\]
They cross at `alpha=48/95`. In the only region where this hybrid can improve Route196 (`alpha>12/23`), (6.4) is the binding hybrid line.

## 7. New exterior wedge / union geometry

Route196's right line and (6.4) meet exactly at
\[
\boxed{(\alpha,\nu)=\left(\frac{12}{23},\frac1{115}\right).}
\]
For `alpha>12/23`, the joint-Fourier hybrid lies strictly above Route196's old right boundary. It reaches zero height at
\[
\boxed{\alpha=\frac8{15}.}
\]
At the old limiting endpoint `alpha=10/19`, it still permits
\[
\boxed{0<\nu<\frac1{190}.}
\]

Thus the candidate union envelope becomes
\[
0<\nu<
\begin{cases}
(18-34\alpha)/21,&1/2<\alpha\le30/59,\\[3pt]
(10-19\alpha)/10,&30/59\le\alpha\le12/23,\\[3pt]
(8-15\alpha)/20,&12/23\le\alpha<8/15,
\end{cases}
\tag{7.1}
\]
with strict theorem margins. The old `34alpha+21nu=18` face is not moved; the new gain is specifically on the former right face.

### Nonprimitive/easy sectors in the new right wedge

The old G455 descended estimate `B_I(P,P)` would reimpose `alpha<10/19`, so it cannot simply be inherited past the old endpoint. Re-running the descent with the same joint-Fourier hybrid removes this artifact:

- if `s_1|h` or the fixed target contributes `s_1|N'`, descend exactly to modulus `p_2`; the resulting hybrid requirements are
  \[
  11\alpha+9\nu<6,
  \qquad15\alpha+8\nu<8,
  \]
  both implied on the new right wedge by (6.4);
- a giant `p_2` cannot divide the material frequency or `s_1-s_2` because `H<P` and `S<P`; if `p_2|N'`, there is at most one giant divisor and the direct contribution is power-small;
- `s_1=s_2` remains `NS^{-1/2+o(1)}` after outer Cauchy;
- `p_1=p_2` hard-hard still vanishes on the primitive sector, while mean terms retain a `P^{-1}` gain;
- zero frequency still cancels pointwise between the centered kernels;
- floor/mean errors have relative size `N^{alpha+nu-1+o(1)}`;
- the fixed-positive-power squarefree correction has at least an `S^{-1}` power gain;
- material `H=P^2S/N` remains a fixed positive power for `alpha>1/2`.

So no inherited easy sector restores the old `10/19` wall. This is a **candidate local extension** pending hostile duplication, not a parent-certified theorem.

## 8. nu -> 0: why naive gluing is insufficient

Route179 certifies all subpower `S=N^{o(1)}` blocks pointwise above `R` only on compact
\[
1/2<\alpha<17/33.
\]
Route196 certifies each **fixed** `nu>0` cell in its open polygon. Those two statements alone do not cover an arbitrary mesoscopic sequence
\[
S=N^{\nu(N)},
\qquad \nu(N)\to0,
\]
when `alpha>17/33`: the fixed-positive-power theorem has a margin depending on fixed nu, while Route179's old off-zero theorem has already stopped. Therefore a purely topological “the closures touch” argument is illegal.

## 9. Direct subpower bridge using I29D + joint-Fourier off-zero

The gap can instead be attacked directly at theorem level.

I29D keeps both low divisors inside Cauchy. On an off-diagonal compatible pair write
\[
d_1=g\delta_1,
\qquad d_2=g\delta_2,
\]
and its exact reciprocal phase as
\[
e_{q_0}(A\overline{c p_1}),
\]
where
\[
q_0=s_1\delta_2p_2,
\qquad c=\delta_1s_2,
\qquad A=hN\frac{s_1-s_2}{g}.
\]
When `S=N^{o(1)}` and `d_j<=R`,
\[
q_0=P N^{o(1)},
\qquad c=N^{o(1)}.
\]
The exact same joint-product Fourier / Irving Lemma-3.2 hybrid therefore gives, uniformly after all low/short/frequency families are restored,
\[
\boxed{
T_{\rm off}
\ll N^{o(1)}\left(P^{15/8}+P^{11/6}\right).
}
\tag{9.1}
\]
The `P^{15/8}` term is binding. Against the subpower second-moment target `N^{1+o(1)}`, it is power-saving on every compact
\[
\boxed{\frac12<\alpha<\frac8{15}.}
\tag{9.2}
\]

All endpoint-sensitive non-offzero pieces are inherited from I29D and remain valid because the new alpha range does not alter their mechanism:

- diagonal `s_1=s_2` is controlled by the harmonic-lcm bound
  \[
  N S^{-1/2}\operatorname{polylog}+R\sqrt N\operatorname{polylog};
  \]
- principal term uses Route179's aggregate weighted-Mobius BV before Cauchy;
- zero mode cancels pointwise on each compatible low pair;
- the squarefree `s\nmid\ell` repair uses the `s^2` secondary packet (same power ledger because s is subpower) plus remainder `NR/S^2`, which is at most `N/R` up to the first-block constants;
- low-factor numerator descents cost `N^{o(1)}`; a giant target divisor is isolated directly.

Therefore the natural candidate bridge statement is:

> For every fixed compact `1/2+delta <= alpha <= 8/15-delta'`, every subpower prime block `S=N^{o(1)}` whose complete support lies pointwise in `s>R`, including arbitrary mesoscopic `S` between the literal `(R,2R]` block and positive powers, is negligible after the I29D endpoint architecture with the new hybrid off-zero estimate.

This is a direct theorem argument, not an extrapolation from fixed `nu`. It removes the mesoscopic gap **inside compact alpha<8/15** if the new joint-Fourier hybrid survives independent hostile audit. Equality `alpha=8/15` and shrinking alpha-margin regimes are not claimed.

## 10. Exact checker

`CHECKER.py` verifies:

- full Irving-Lemma-3.1 moment optimization at the `z=2/5` and `z=2/3` extremal Type-II blocks;
- persistence of the `Qx^(9/10)` and `Q^(7/6)x^(13/18)` barriers;
- the hybrid inequalities (6.3)--(6.4);
- hybrid internal crossing `48/95`;
- Route196/hybrid crossing `(12/23,1/115)`;
- new limiting endpoint `8/15` and height `1/190` at `alpha=10/19`;
- descended nonprimitive inequalities implied by the new right wedge;
- exact reciprocity identity on 102,004 finite coprime tuples;
- subpower threshold `15alpha/8<1 iff alpha<8/15`.

Final current checker output:

`PASS: G481 higher-moment no-go, joint-Fourier hybrid wedge, reciprocity, and nu->0 bridge algebra`

The checker is an algebraic guardrail only; the analytic estimates are literature-dependent theorem attachments plus the proved finite-group Fourier reduction above.

## 11. Status before final freeze

- Full-higher-moment attempt: **negative certificate within Irving Lemma 3.1**; both old binding lines persist.
- Direct Baker/FS / second-high attempts: **no whole-packet improvement** with current interfaces.
- Joint-product Fourier reduction eliminating the mod-c residue split: **proved lemma**.
- Fixed-positive-power right-wedge extension to `alpha<8/15`: **candidate_breakthrough / literature-dependent**, requiring independent hostile duplication before parent promotion.
- Direct subpower/mesoscopic bridge on compact `alpha<8/15`: **candidate_breakthrough / literature-dependent**, tied to the same new hybrid interface and requiring hostile audit.
- Whole Goldbach conjecture: **OPEN**.

## 12. Final hostile self-audit before freeze

Before freezing `RESULT.md`, I reopened the hostile-certified Route185/G437-G438 treatment specifically to test two possible hidden losses in the new positive-power-cofactor use.

### 12.1 Modulus-dependent smooth weight

The raw Route196 first CRT factor is `w_q(p)=e(hN'/(m1*q*p))`, so Irving Lemma 3.2 cannot be applied with a genuinely q-dependent Type-II coefficient array. G437/G438 already records the legal repair: on a normalized fixed-share dyadic packet, finite Fourier/Mellin/tensor separation writes the smooth joint amplitude as `N^o(1)` total mass of modulus scalars times prime-side weights. Here the normalized phase is O(1) even at `|h|=H`, so the same separation is uniform. The modulus scalar is harmless after q-level absolute values; the prime-side array is independent of the varying transformed modulus. Thus this issue does not restore a positive power.

### 12.2 Physical prime powers before transformed-modulus enlargement

Prime powers are isolated on the physical `(p2)` modulus family before enlarging `C=cq` to all transformed moduli. For fixed short factors the crude error is `P^(3/2+o(1))`; after restoring the two short families it is `S^2 P^(3/2+o(1))`, negligible against `NS` because `(3/2)alpha+nu<1` throughout the candidate union. This avoids the illegal larger error that would arise from first enlarging the prime-power family to all `C~cQ`.

### 12.3 Numerator sign / primitivity

In the off-zero, off-diagonal sector `A=hN'(s1-s2)/m1` is nonzero and fixed for each theorem packet. Irving Lemma 3.2 is printed for positive `a`; `A<0` is reduced to `|A|` by complex conjugation. Lemma 3.2 itself does not require `(A,C)=1`. Type I remains on the original modulus and is used only on the primitive layer through Lemma 3.4's max; the `s1|h`, `s1|N'`, and giant-target layers are descended/isolated separately.

### 12.4 Exact exterior witness

`CHECKER.py` now also verifies `(alpha,nu)=(21/40,1/250)`: it fails Route196's active right inequality `19alpha+10nu<10` but satisfies both new hybrid inequalities. This is an exact strict witness that the candidate wedge is genuinely exterior.

The result remains deliberately classified `candidate_breakthrough / literature-dependent` pending an independent hostile duplicate. No parent-certified claim or Goldbach claim is made.

## 13. Freeze checkpoint

Final `RESULT.md` was reread in full, triple-hashed before freeze with PowerShell `Get-FileHash`, Windows `certutil`, and Python `hashlib`; all three agreed on the exact 26,560-byte file:

`60952f0dbd07e5140735446eb8f36e0ce705b2ecfd11a9878f957bd63dbdc581`

`RESULT.md` was then marked `ReadOnly, Archive` and the same hash was rechecked. `RESULT.md` will not be modified after this checkpoint.

## 14. Durable completion

`child-complete` succeeded for `goldbach-g481-260830` with

`file:outputs/G481/RESULT.md#sha256=60952f0dbd07e5140735446eb8f36e0ce705b2ecfd11a9878f957bd63dbdc581`.

Returned state: `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1.
