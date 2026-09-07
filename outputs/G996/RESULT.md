# G996 RESULT — 2026 source raid for restricted-Parseval matrix theorems

Date: 2026-09-01
Durable child: `goldbach-g996-260901`
Logical session: `s_8da92285851ac13cb005a886`

## Verdict

\[
\boxed{\textbf{NO CURRENT BLACK-BOX THEOREM LOCATED THAT LITERALLY CLOSES G933 OR THE G925 COLLAR.}}
\]

The 2026 literature raid does find one genuinely new theorem slice that is numerically compatible with the M2 conductor range: Tao's current 2026 prime-character large-spectrum lemma controls **ultra-large** prime-character coefficients for cubefree conductors up to `P^{3.09}`. Since the M2 hard squarefree level satisfies

\[
P=d^{\beta+o(1)},\qquad \frac47<\beta<\frac7{12},
\qquad d=P^{1/\beta+o(1)},
\]

and

\[
\frac{12}{7}<\frac1\beta<\frac74<3.09,
\]

the conductor range is genuinely legal after grouping imprimitive level-`d` characters by their primitive conductor.

However, this does **not** solve the restricted-Parseval/fourth-moment problem. Tao calls a character exceptional only when its normalized dyadic prime sum has size at least

\[
|s_P(\chi)|\ge P^{-0.008}.
\]

For a prime cell of cardinality

\[
M\asymp P/\log P,
\]

the G935 normalized spectral energy is

\[
X(\chi)=\frac{|\sum_{p\sim P}\chi(p)|^2}{M}.
\]

Tao's threshold corresponds to

\[
\boxed{X\gtrsim M P^{-0.016}\asymp P^{0.984}/\log P,}
\]

whereas the M2 fourth moment is controlled by the **square-root spectrum** `X~1`. Thus the new theorem starts a fixed power too high in spectral amplitude.

More decisively, even after granting its full exceptional-character `L^2` conclusion, the remaining fourth-moment ledger is still fixed-power supercritical:

* on the unexceptional spectrum,
  \[
  \frac1{\phi(d)}\sum |S_\chi|^4
  \ll M^3P^{-0.016}d^{o(1)}
  =P^{2.984+o(1)}(\log P)^{-3},
  \]
  which exceeds the desired `P^2(\log N)^{-B}` by the fixed power `P^{0.984}` up to logs;
* on the exceptional spectrum, grouping by primitive conductor gives
  \[
  \sum_{\rm exc}|s_P(\chi)|^2\ll d^{o(1)},
  \]
  hence only
  \[
  \frac1{\phi(d)}\sum_{\rm exc}|S_\chi|^4
  \ll \frac{M^4}{d}d^{o(1)}.
  \]
  Relative to `P^2(\log N)^{-B}`, this still carries the fixed-power excess
  \[
  \boxed{P^{\,2-1/\beta+o(1)}},
  \]
  whose exponent runs from
  \[
  \boxed{\frac14\quad\text{to}\quad\frac27}
  \]
  across the M2 strip.

So even **one** nearly maximally correlated exceptional character is too expensive for the diagonal-strength fourth moment. Tao's theorem is therefore a real extreme-tail input, but not the square-root-scale joint-spectrum theorem required by G933/G935.

The other 2026 sources inspected do not fill the gap:

1. **Darbar–Kerr–Munsch–Shparlinski 2026, Theorem 2.7** gives a strong first mean for character sums over a character set with small multiplicative doubling. For the entire character group it is essentially square-root first-moment strength. It is not an upper fourth moment, and applying it to the M2 large spectrum would first require a new theorem proving that that large-spectrum set has small multiplicative doubling. The source does not supply such a structural statement. It is also stated for prime modulus, while the hard M2 level is general squarefree.
2. **Munsch–Shparlinski–Sun–Xiao 2026 v3** gives a second moment, and under GRH higher moments, for short Legendre-symbol sums averaged over prime moduli. This has the wrong character family and wrong quantifier: modulus averaging cannot replace the every-fixed-adversarial-squarefree-`d` theorem.
3. **Harper 2026 v1** concerns sharp **lower bounds for low moments** `0<=q<=1` for prime moduli, with the published v1 length restricted to `x<=r^{0.499}`. M2 has `P=d^beta` with `beta>4/7>0.499`; moreover low-moment lower bounds are not the required upper fourth moment.
4. **Blomer–Brumley–Radziwill 2026** supplies strong smoothed prime-character cancellation under a quantitative zero-free hypothesis. Its theorem is a nonexceptional/zero-free result for a special `1/p`-weighted logarithmic prime window; it neither eliminates the exceptional-character contribution nor gives the every-character fourth moment.
5. **Milićević–Robinson–Shupe 2026**, submitted in late August, proves strong complete products of shifted Kloosterman sums to odd high prime-power moduli `p^n`. The physical hard levels here are rough squarefree levels; the theorem is not a varying-squarefree-level restricted-Parseval matrix theorem and does not retain the outer `mu(D)` family.
6. **Milićević–Qin–Wu 2025** and **Blomer–Pascadi 2026** remain the strongest locally relevant bilinear Kloosterman inputs. Their local parameter ranges overlap M2, but the frozen G936/G844 interface audit remains binding: the physical prime box produces a full additive Fourier vector modulo `d`, and faithful positive block restoration costs a fixed power. For MQW the retained deficit is
   \[
   d^{68/175}\ \text{to}\ d^{223/600}.
   \]
   No 2026 source found here supplies the missing prime-Fourier compression theorem.
7. The current generalized PBK/spectral-reciprocity literature remains architecturally suggestive but positive/fixed-family at the theorem interface. No inspected theorem creates the needed non-diagonal rough-level `D_1,D_2` kernel while keeping the physical `mu(D)` coefficient linear before positivity.

Accordingly the sharp post-raid successor theorem remains one of three genuinely new interfaces:

### A. Fixed-level square-root-spectrum prime fourth moment

For every hard squarefree `d`, every legal physical prime weight `b`, and

\[
P=d^{\beta+o(1)},\qquad 4/7<\beta<7/12,
\]
prove for some fixed legal `B>0`

\[
\boxed{
\frac1{\phi(d)}
\sum_{\chi\ne\chi_0\ (d)}
\left|\sum_{p\asymp P}b(p)\chi(p)\right|^4
\ll P^2(\log N)^{-B}.
}
\]

Equivalently, in G935 coordinates, prove the joint square-root-scale tail

\[
\boxed{
|\mathcal S_1(t)\cap\mathcal S_2(u)|
\ll \frac{\phi(d)L^C}{tu},\qquad t,u\ge1,
}
\]

including all induced/imprimitive slices of the squarefree level.

### B. Signed rough-level covariance before modulus positivity

If the currently provisional G925 collar localization survives parent audit, prove uniformly for `v,s<=L^{O(1)}`

\[
\boxed{
\left|
\sum_{D\asymp X\atop(D,vs)=1}^{\rm sf}
\mu(D)\rho_{s,v,D}S_D
\right|
\ll
\frac{P\sqrt H}{\log P}X^{3/2}L^{-A}
}
\]

with enough `A` to pay the fixed restoration budget. The theorem must generate cross-level interaction before a triangle inequality spends `mu(D)`.

### C. Prime-Fourier compression for the current Kloosterman bilinear theorems

Prove that the exact full additive Fourier vectors arising from the physical prime packets decompose into MQW/Blomer–Pascadi-admissible blocks with total reconstruction cost only `d^{o(1)}` (or a negative logarithm), rather than the generic `d/P=d^{1-beta}` cost.

No current primary theorem inspected on 2026-09-01 supplies A, B, or C.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate and exact theorem interfaces

The fixed adversarial sufficiently large even target `N` is kept throughout. No target average is substituted.

### Frozen project inputs used positively

- G933 `RESULT.md`, SHA-256 `4C47A5B181067E17E8DE53CBEBBED2C3B3E620B4E98ED84ADF952902CF725AF4`.
- G935 `RESULT.md`, SHA-256 `36DC6B386A97D7F48AF3612BE56A996730C7E6A9F02EA40F7D989709311C14A2`.
- G936 `RESULT.md`, SHA-256 `C7ACA191228A46B89A22679532AFC7750B96410A6326FDFDAF7423FC4422D5C3`.

G933 gives the exact restricted-Parseval split

\[
\mathcal M_d=n_2E_d+\mathcal D_d,
\]

and the matrix discrepancy

\[
\mathcal D_d
=\sum_{k\ne0}C_d(k)\widehat\mu_d(k).
\]

A sufficient additive-energy theorem is

\[
\sum_{k\ne0}|C_d(k)|^2
\ll
\frac{dE_d^2}{n_2(\log P)^4}.
\]

G935 gives the exact character-coordinate equivalent: after normalizing

\[
X_i(\chi)=|P_i(\chi)|^2/B_i,
\]

the desired variance is a same-character average of `X_1X_2`, and diagonal strength is equivalent up to dyadic logs to the joint tail `phi(d)/(tu)`.

G936 supplies the previously frozen current-source audit and proves that the attractive 2025–2026 local Kloosterman bilinear power does not survive the existing full-Fourier positive restoration.

### Provisional project input

G925 was present but, at the G996 evidence check, its `RESULT.md` was writable and had no `RESULT.sha256` sidecar. Its collar theorem is therefore used only as an explicitly **provisional theorem-facing target**, not as a frozen mathematical premise. G996's negative literature conclusion about Target B should be read conditionally: *if G925's localization is later frozen/certified, no source found here already proves its signed modulus-family successor.*

No physical Möbius/kappa/root-number sign is reused after a positive norm has erased it.

---

## 2. Tao 2026: a genuine extreme-spectrum theorem that is still far above the M2 scale

Primary source inspected directly:

Terence Tao, *Products of consecutive integers with unusual anatomy*, arXiv:2603.27990, current retrieved version v2.

Section 5 defines

\[
s_Z(\chi)
=\frac{\sum_{Z\le p<2Z}\chi(p)}{\#\{Z\le p<2Z:p\text{ prime}\}}.
\]

A nonprincipal character is called exceptional when

\[
|s_Z(\chi)|\ge Z^{-0.008}.
\]

Lemma 5.1 states, for cubefree `q_1<=Z^{3.09}`, that if exceptional primitive characters have periods `q_1q_{2,j}` with cubefree

\[
q_{2,j}\le (Z^{3.09}/q_1)^{1/2},
\]

and `(q_1,q_{2,j})=1`, then

\[
\sum_j|s_Z(\chi_j)|^2\ll1.
\]

It also gives the tail form: for `Z^{-0.008}<=lambda<=1`, all but `O(lambda^{-2})` of these characters have `|s_Z|<=lambda`.

### 2.1 Literal M2 conductor attachment

Let `f|d` be the primitive conductor of a character modulo the physical squarefree level `d`. Since `d` is squarefree, `f` is cubefree. Apply Tao's lemma conductor by conductor with

\[
q_1=f,\qquad q_2=1,
\]

and `Z=P`. On M2,

\[
f\le d=P^{1/\beta+o(1)}\le P^{7/4+o(1)}<P^{3.09}.
\]

Thus the source conductor range is legal throughout the hard strip. On the physical unit prime support, an imprimitive level character agrees with its inducing primitive character, so this grouping preserves the prime packet. Summing over the `tau(d)=d^{o(1)}` possible conductors yields

\[
\boxed{
\sum_{\chi\bmod d\atop\chi\ \rm exceptional}|s_P(\chi)|^2
\ll d^{o(1)}.
}
\]

This is a **new positive source attachment** in G996: the extreme prime-character spectrum is sparse in an `L^2` sense at every physical squarefree hard level.

### 2.2 Why it does not imply the fourth moment

Let `M` be the prime count in the cell and `S_chi=sum_p chi(p)`. Then

\[
S_\chi=M s_P(\chi),\qquad M\asymp P/L.
\]

For unexceptional characters,

\[
|S_\chi|^2\le M^2P^{-0.016}.
\]

Complete character Parseval gives average second moment `ll M d^{o(1)}` on the physical `P<d` support. Hence

\[
\frac1{\phi(d)}\sum_{\rm unexc}|S_\chi|^4
\ll M^3P^{-0.016}d^{o(1)}.
\]

This is the `P^{2.984}` scale above.

For exceptional characters, use `|s|<=1` and the new `L^2` bound:

\[
\sum_{\rm exc}|S_\chi|^4
=M^4\sum_{\rm exc}|s_P(\chi)|^4
\le M^4\sum_{\rm exc}|s_P(\chi)|^2
\ll M^4d^{o(1)}.
\]

After division by `phi(d)=d^{1-o(1)}`, the excess over diagonal scale has exponent `2-1/beta`, equal to `1/4` at `beta=4/7` and `2/7` at `beta=7/12`.

So the theorem controls an extreme tail that is simply too high. G935 needs control beginning already when

\[
|S_\chi|\asymp\sqrt M,
\]

while Tao's exceptional threshold is

\[
|S_\chi|\asymp M P^{-0.008}
\gg \sqrt M
\]

by a fixed power.

This is the sharpest new source-level conclusion of G996.

---

## 3. Darbar–Kerr–Munsch–Shparlinski 2026

Primary source inspected directly:

P. Darbar, B. Kerr, M. Munsch, I. Shparlinski, *Large values of L(sigma,chi) for subgroups of characters*, arXiv:2604.02960v1.

Theorem 2.7 assumes a prime modulus `q` and a character set `A` satisfying small multiplicative doubling

\[
|A\cdot A|\le K|A|.
\]

For arbitrary bounded coefficients on an interval of length `N<=q`, it bounds the **first mean** over `chi in A`; in the large-`A`/large-`N` range it simplifies to square-root scale plus the usual density term.

For `A` equal to the complete character group, `K=1` and `|A|asymp q`, so at `N=P` the leading scale is `P^{1/2}q^{o(1)}`. This is useful first-moment information, but it does not give an upper fourth moment.

Trying instead to let `A` be a G935 large-spectrum set is circular: the theorem becomes strong only after one knows that the set has small multiplicative doubling. No inspected result proves that the square-root-scale prime-character large spectrum has such doubling. Abstract Parseval does not imply it.

Additionally, Theorem 2.7 is prime-modulus, whereas Target A requires every hard squarefree level including induced character slices.

**Verdict:** real character-family technology, but no literal G933/G935 attachment.

---

## 4. Other new 2026 character-moment and prime-sum sources

### 4.1 Munsch–Shparlinski–Sun–Xiao, arXiv:2604.23661v3

The current v3 source gives an unconditional second moment for short Legendre-symbol sums averaged over primes `p in [Q,2Q]`; higher moments are conditional on GRH. This cannot replace a theorem for every fixed adversarial squarefree level and all nonprincipal characters. It is a modulus-average quadratic-character theorem, not the G935 same-level fourth moment.

### 4.2 Harper, arXiv:2607.01184v1

The source proves sharp **lower bounds** for low moments of character sums for prime modulus, `0<=q<=1`, with the stated v1 range `x<=r^{0.499}`. The M2 prime length lies above `d^{4/7}`, so the v1 range is already too short. More fundamentally, lower low moments do not upper-bound the required fourth moment. The paper announces a companion extending the unweighted low-moment range, but no companion theorem was promoted in G996 without a current primary source matching the required upper fourth moment.

### 4.3 Blomer–Brumley–Radziwill, arXiv:2603.05609v1

The current source contains strong smoothed prime sums under quantitative zero-free hypotheses. Such an input can control nonexceptional character modes in an appropriate weighted window, but it is not unconditional over every character and explicitly leaves the zero-free/exceptional issue. No theorem in the inspected source transfers it to Target A with the physical dyadic prime weights and all induced squarefree-level characters.

These sources reinforce a common diagnosis: current zero-free/typical/low-moment technology can shrink large portions of the spectrum, but the M2 theorem is determined by an upper fourth moment at the square-root scale, where a tiny exceptional set is still too expensive.

---

## 5. Very recent matrix Kloosterman source: prime-power modulus mismatch

Primary source inspected directly:

D. Milićević, M. Robinson, C. Shupe, *Sums of products of Kloosterman sums to prime power moduli*, arXiv:2608.21346v1.

Theorem 1.1 is built for odd high prime powers `q=p^n` and controls complete products of additively shifted Kloosterman sums via p-adic stationary phase and an alignment parameter.

This is genuinely relevant to the phrase “matrix Kloosterman” and postdates much of the earlier source raid. But it does not match G933/G925:

- the physical hard level is rough squarefree, not a high prime power;
- the G933 vector is an incomplete inverse-prime sampling measure coupled to the physical `(h,p_1)` difference spectrum;
- the G925 successor, if certified, needs signed cancellation across varying squarefree `D` with `mu(D)` left linear;
- a fixed-prime-power complete product theorem does not create that level covariance.

Therefore no positive attachment is claimed.

---

## 6. Recheck of the strongest local bilinear Kloosterman route

Task-owned current copies of the following primary sources were archived and rechecked:

- D. Milićević, X. Qin, X. Wu, arXiv:2511.07550v1;
- V. Blomer, A. Pascadi, arXiv:2607.24311v1.

MQW Theorem 1.1 is uniform in all positive integer moduli and has a genuine local power saving when both block lengths are `P=d^beta` on all of M2. The bottleneck local saving is

\[
\delta_{MQW}(\beta)=\frac{21\beta}{50}-\frac15,
\]

namely `1/25` to `9/200` at the M2 endpoints.

But frozen G936's exact interface calculation remains unchanged: the physical additive Fourier vector has full length `d`. Positive tiling by `P`-blocks incurs `d/P`, leaving the fixed-power deficits

\[
\boxed{d^{68/175}\ \text{to}\ d^{223/600}}.
\]

The Blomer–Pascadi theorem is also locally powerful for arbitrary moduli; no new source found in G996 supplies a near-isometric prime-Fourier compression that removes the full-vector reconstruction loss.

No source inspected turns these positive fixed-level estimates into a signed rough-level covariance that exploits `mu(D)` before taking absolute values.

---

## 7. Current-version / correction audit

The primary copies archived under `outputs/G996/sources` are:

- `tao_2603.27990v2.pdf`;
- `dkms_2604.02960v1.pdf`;
- `mssx_2604.23661v3.pdf`;
- `harper_2607.01184v1.pdf`;
- `bbr_2603.05609v1.pdf`;
- `mrs_2608.21346v1.pdf`;
- `mqw_2511.07550v1.pdf`;
- `bp_2607.24311v1.pdf`.

Current arXiv records were rechecked on 2026-09-01 for the recent sources used in the raid. In particular, the Legendre-symbol paper is used at current v3 rather than an older version; Tao is used at the retrieved current v2; the very recent MRS source is v1. No correction or withdrawal notice affecting the theorem statements used in the G996 classifications was found in the current records inspected. This statement is an audit report, not a claim that no future correction can appear.

The exact PDF hashes are recorded in `TRACE.md` and can be reproduced from the task-owned copies.

---

## 8. Exact diagnostic ledger

`outputs/G996/checker.py` uses exact rational arithmetic and verifies:

- `1/beta` runs from `7/4` down to `12/7`, entirely below Tao's `3.09` conductor ceiling;
- Tao's unexceptional fourth-moment max-times-second-moment bound remains above the diagonal target by the fixed exponent `123/125=0.984` before logarithms;
- the exceptional contribution retains fixed-power excess exponent `1/4` to `2/7`;
- the M2 material exponent `2 beta-1` is `1/7` to `1/6`;
- MQW local saving is `1/25` to `9/200`;
- faithful positive full-vector reconstruction still loses `68/175` to `223/600`.

The checker ends with

```text
G996 exponent ledger: PASS
```

Finite/exponent diagnostics support the symbolic ledger but are not proofs of any asymptotic number-theory theorem.

---

## 9. Claim ledger

| Claim | G996 status |
|---|---|
| G933 restricted-Parseval discrepancy reduction | frozen/hash-valid project input |
| G935 square-root joint-spectrum/fourth-moment equivalence | frozen/hash-valid project input |
| G936 local Kloosterman full-vector interface no-go | frozen/hash-valid project input |
| G925 signed `v`-collar successor | **provisional only at G996 audit time** |
| Tao Lemma 5.1 reaches every M2 primitive conductor after conductor grouping | **NEW positive primary-source attachment** |
| Tao extreme exceptional `L^2` bound closes the M2 fourth moment | **NO; fixed-power supercritical** |
| Tao threshold reaches the material square-root spectrum | **NO; begins at `X~P^0.984/L` rather than `X~1`** |
| DKMS Theorem 2.7 is an upper fourth moment for the complete M2 character family | **NO** |
| G935 large-spectrum set is known to have small character-product doubling | **NO theorem located** |
| MSSX v3 gives the required fixed-`d` all-character fourth moment | **NO; modulus average + quadratic characters** |
| Harper v1 gives the required upper fourth moment | **NO; lower low moments and shorter range** |
| BBR zero-free prime sum eliminates all exceptional characters | **NO** |
| MRS 2608.21346 gives squarefree varying-level matrix covariance | **NO; prime-power complete-product theorem** |
| MQW/BP local power now attaches after exact physical Fourier restoration | **NO; fixed-power reconstruction loss remains** |
| current literature supplies Target A | **NO theorem located** |
| current literature supplies Target B | **NO theorem located** |
| current literature supplies Target C | **NO theorem located** |
| M2 closed | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

The 2026 raid narrows the gap substantially. The strongest genuinely new attachment is Tao's cubefree-conductor theorem: the **ultra-large** prime-character spectrum is sparse in exactly the physical M2 conductor range, including induced squarefree-level characters after primitive-conductor grouping. But the threshold is far above the square-root spectrum that controls the restricted-Parseval fourth moment, and its exceptional `L^2` bound still permits a fourth-moment contribution larger than the target by `P^{1/4}` to `P^{2/7}`. Thus “only a few exceptional characters remain” is not enough.

The other fresh character results either give first/second/low moments, average the modulus, require extra doubling structure, or assume zero-free/GRH hypotheses. The freshest Kloosterman product theorem is a prime-power theorem rather than a rough-squarefree varying-level theorem. Meanwhile the strongest all-modulus bilinear Kloosterman estimates continue to have ample **local** power but no source-legal interface through the physical full Fourier vector or the signed `mu(D)` level family.

So the missing input is now very explicit: either a fixed-squarefree-level prime fourth moment/joint `1/(tu)` spectrum theorem beginning at square-root scale, a genuinely signed rough-level relative-trace covariance, or a prime-Fourier compression theorem that lets the existing bilinear Kloosterman technology attach at `d^{o(1)}` reconstruction cost.

\[
\boxed{\textbf{No such theorem was located. M2 and Goldbach remain OPEN.}}
\]
