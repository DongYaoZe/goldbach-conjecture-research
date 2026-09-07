# G939 TRACE

Date: 2026-09-01  
Task: `tasks/G939.md` — hostile audit of G880 long-k matched-residue deletion.

## Assignment and hard constraints

Worked at one fixed adversarial sufficiently large even target `N` throughout. No target averaging was used. No Lean/lake command was run. No push/reset/rebase/clean was performed. Writes are restricted to `outputs/G939`.

The audit explicitly preserves one-count and the physical sign chronology. No Möbius/kappa/parity/root-number sign is reused after an absolute estimate.

## Dependency gate

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G939.md`, SHA-256 `7c7471e98d202280c89ab0012fe3c0339267dcde43048138c1c613cebb390ed5`;
- frozen G880 RESULT, SHA-256 `4457b530d2100cf819a05977a25ee4788c8ec63bafa3cd876517f150b30513cf`;
- frozen G879 RESULT, SHA-256 `b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc`;
- frozen G784 RESULT, SHA-256 `47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e`;
- frozen G609 RESULT, SHA-256 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`;
- frozen G716 RESULT, SHA-256 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- frozen G732 RESULT, SHA-256 `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`.

G830 was read because the task specifically asks for its matched-long infrastructure. Current disk state has `outputs/G830/RESULT.md` but no `outputs/G830/RESULT.sha256`; G939 therefore treats it as comparison/provisional evidence only. No positive proof step depends on G830.

## Primary-source audit

### Benli--Goel--Twiss--Zaman

Directly read cached current primary TeX:

`outputs/G784/sources/benli_src/main-arxiv-v3.tex`

SHA-256:

`01059a1a6baadf97f740f2dfdf5651b4add5a796f35c38ac7484ebdad4b4012f`.

Relevant source-facing statements read directly:

- explicit primitive critical-line bound (Proposition 2.4 in current source),
- primitive-character Phragmén--Lindelöf extension (Lemma 2.5).

Live arXiv record checked on 2026-09-01. It lists arXiv:2410.06082v3 as current, last revised 2026-01-08, with no later version/correction/withdrawal displayed.

### Tao--Teräväinen

Directly read cached primary source:

`outputs/G290/sources/tt_2107.02158/sieve.tex`

SHA-256:

`c5d099fa00638e27e4ad3ad6702ee328322e36e5be392539953bd447e99b2d93`.

The source's Siegel-zero section derives

`1/L'(beta,chi_Siegel) << 1`

from the local logarithmic-derivative expansion near the simple exceptional zero.

Live arXiv record checked on 2026-09-01. It lists arXiv:2107.02158v4 as current, last revised 2023-11-09, and links the published JEMS DOI; no later correction/withdrawal displayed.

## Audit chronology

### 1. Rechecked exact derivative expansion

Confirmed that for nonprincipal primitive `chi_*`, bounded periodic partial sums and Abel/summation by parts justify

`L'(s,chi_*) = - sum_k chi_*(k) log(k) k^{-s}`

for `Re(s)>0`, locally uniformly. Thus the G880 expansion at `s=beta_*-2itau` is legal after finite truncation/interchange and tail passage.

### 2. Rechecked exact phase algebra

With

`g_h=h t_h`, `M_h=c_h-a_h v x`,

confirmed

`g_h M_h = C-B h v x`

and

`k^(2itau) g_h^(-itau) M_h^(-itau)
 = exp(i tau log(k^2/(g_h M_h)))`.

No defect here.

### 3. Found the chronology gap

G609's full-line Fourier inversion identifies the actual physical ratio profile. G609's central/far deletion applies to the original physical Fourier contribution.

G880 starts from the already extracted third residue on the G784/G879 material `tau` band, then states that G609's central/far pieces may be put back. This does not follow: smallness of the original full contribution on a frequency band does not imply smallness of an individual residue term after contour decomposition.

Without a separate residue-band estimate, inverse transformation of the material integral gives only a band-limited profile, not the literal compact physical cell. Therefore the phrase "physical dyadic k cell" is not yet justified at that stage.

This is the main hostile defect.

### 4. Repaired the central residue band

Used the current primary near-one bound for the shifted derivative, the frozen reciprocal-derivative bound, and the G879 fixed-polylog/one-count physical restoration to bound the aggregate third-residue density by `XY L^C` for bounded `tau`.

Thus the residue central interval `|tau|<=L^-J` contributes

`<< XY L^{-J+C}`,

and is arbitrary-log small after choosing fixed `J=J(A)`.

### 5. Repaired the far residue band

From BGTZ Lemma 2.5 with `eta ~ 1/log(3q_*(2+|t|))`, followed by Cauchy on radius `~1/log(3q_*(2+|t|))`, obtained

`|L'(beta_*-2it,chi_*)| << (log X_t)^C X_t^{C delta_*}`,

where `X_t=3q_*(2+|t|)` and `delta_*=1-beta_*`.

On the actual-conductor corridor,

`delta_* log q_* = o(1)`, so the conductor part is bounded and the `t` growth is only `|t|^{o(1)}`.

Combined with G609's arbitrary fixed-power Fourier decay

`|W_tau| <<_R L^{C_R}(1+|tau|)^-R`,

a fixed `R>=4` and then fixed sufficiently large `D=D(A)` make the third-residue far band `|tau|>L^D` arbitrary-log small.

This establishes the missing residue-specific full-line extension.

### 6. Restored the actual full physical ratio profile

Only after Step 5 was the full inverse profile defined. G609 then legally identifies it with the actual physical factor cell.

The inverse argument gives

`F(log(k^2/(g_h M_h)))`.

Using `k E_phys = g_h M_h` yields the literal ratio

`log(k/E_phys)`.

### 7. Rechecked weighted primitive-character cancellation

Rechecked G880's finite Fourier/Gauss-sum derivation of a loose Pólya--Vinogradov interval bound and the Abel-summed weighted form. No external theorem is needed.

On physical `k~K`, G609 seminorms give the weighted character sum size

`sqrt(q_*)(1+log q_*) K^-beta_* (1+log K)L^C`,

against absolute same-seminorm envelope

`K^(1-beta_*)(1+log K)L^C`.

Thus the genuine cancellation factor is

`min(1, sqrt(q_*)(1+log q_*)/K)`.

### 8. Rechecked conductor/localizer restoration and threshold

Used frozen G879 rather than provisional G830 for the positive aggregate restoration:

- reciprocal `h` restoration, not divisor-count restoration;
- one synchronized exceptional primitive conductor;
- fixed-polylog material/tensor/localizer/one-count budget;
- genuine Mellin-admissibility gate retained.

The new residue-band repair adds only another fixed logarithmic budget. Therefore for every final `A` there is a fixed `B_A` such that

`K >= sqrt(q_*)(1+log q_*) L^{B_A}`

deletes the complete matched corridor cell to `O_A(XY L^-A)`.

The threshold's `sqrt(q_*)` order is unchanged from G880.

## Final classification

- G880 derivative-to-k expansion: PASS.
- G880 exact phase/ratio algebra: PASS.
- G880 use of G609 to restore central/far bands *after residue extraction*: FAIL as stated.
- residue-specific central/far extension: PROVED in G939.
- full physical ratio inversion after that repair: PASS.
- weighted character-sum theorem: PASS.
- fixed-polylog conductor/localizer restoration: PASS via frozen G879.
- long-k threshold order: PASS.
- repaired long-k matched-residue deletion: PROMOTED as a proved component theorem.
- short-k endpoint: OPEN.
- short-v/high-conductor walls: OPEN.
- H4: OPEN.
- binary Goldbach: OPEN.

No finite diagnostic is used as proof. No target average. No Lean/lake. No push.
