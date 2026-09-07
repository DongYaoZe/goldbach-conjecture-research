# G943 TRACE — canonical hostile integration of the new H4 exceptional deletions

Date: 2026-09-01

## Task and protocol

Read directly:
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G943.md`, SHA-256 `7b59dd21d20a435ac2bda01f50c72c5d70d11572e956a64433fc90a84769c3d9`.

The task is pointwise at one fixed sufficiently large adversarial even target `N`. No target averaging is used as a substitute for pointwise control. No Lean/lake and no push.

## Dependency gate

Frozen/hash-valid positive dependencies used:

- G609 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364` — mixed physical seminorm / material-frequency bookkeeping.
- G610 `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8` — exact same-character `kappa(a,c;q_*)` / 2-adic coherence sign.
- G716 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371` — primitive-label and exact sign chronology; matched/unmatched split.
- G732 `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258` — corrected matched third residue.
- G755 `19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e` — short exceptional primitive-g support.
- G784 `47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e` — matched-long actual-conductor row theorem.
- G831 `5a3353b3ef6439ab003c7d1352b603e3dcc017136778fa63d89154051e8df517` — hostile unmatched pole-centering audit.
- G832 `bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6` — exact physical short primitive-g support / Walsh reduction.
- G835 `61af066b479849ed8c22f69e3b55557900a7d6b2c9916193629f3dbd78f3aa8a` — aggregate matched-long corridor theorem.
- G879 `b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc` — independent hostile duplicate of aggregate corridor.
- G880 `4457b530d2100cf819a05977a25ee4788c8ec63bafa3cd876517f150b30513cf` — derivative-to-physical-k inversion / long-k matched residue deletion.
- G881 `63cf7afee5b55a5f0001124d78e9bd8469a4a5814518d6cb685357077d9b9002` — matched short deep-short-v deletion.
- G882 `d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311` — conductor-1 outer-only convention closure.

G830 is **not** used positively. Current SHA-256 is `87d373a9e6f0b0fd41c665ac8bf44d2e88bc888521c60a3f88e4368ff5b195aa`, but it is writable and has no `RESULT.sha256`. It is therefore only provisional corroboration of the frozen G784 theorem.

## Primary-source/current-status audit

The positive external theorem interfaces inherited by the integrated deletions were re-read from primary/current sources.

1. Benli–Goel–Twiss–Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082. Current arXiv version checked 2026-09-01: v3, submitted 2026-01-08; related published DOI `10.1090/proc/17450`. Cached primary TeX `outputs/G784/sources/benli_src/main-arxiv-v3.tex`, SHA-256 `01059a1a6baadf97f740f2dfdf5651b4add5a796f35c38ac7484ebdad4b4012f`, contains Corollary 1.1 and the primitive-character Phragmen–Lindelof lemma used by G784/G879/G881. No later arXiv revision or withdrawal was listed.
2. Tao–Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, arXiv:2107.02158. Current arXiv version checked: v4 (2023-11-09); published JEMS 27 (2025), DOI `10.4171/JEMS/1404`. Cached primary `outputs/G784/sources/tt_sieve.tex`, SHA-256 `c5d099fa00638e27e4ad3ad6702ee328322e36e5be392539953bd447e99b2d93`, explicitly derives `1/L'(beta_*,chi_*) << 1` near the Siegel zero. No correction/withdrawal notice was found on the current arXiv/journal records checked.
3. Klurman–Mangerel–Teräväinen, *Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280. Current arXiv version checked: v5 (2023-06-19); published PLMS 127 (2023), DOI `10.1112/plms.12546`. Cached primary `outputs/G610/sources/kmt_mainthms.tex`, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`, lines around the proof of the Möbius corollary state that all relevant exceptional moduli are multiples of one `q_0 >> (log X)^A` by Landau–Page plus Siegel. No correction/withdrawal notice affecting this use was found on the current records checked.

G880's new Pólya–Vinogradov estimate is proved internally and does not import a new external theorem.

## Exact chronology reconstructed

On a coherent target-sharing row

`u=hv`, `g_h=(Bh,C)=h t_h`, `a_h=B/t_h`, `c_h=C/(h t_h)`.

The squarefree physical sign is exactly

`mu(hv) mu(g_h) = mu(v) mu(t_h)`.

Thus no independent `mu(h)` survives. The same-character affine factor is the exact G610 coefficient `kappa(a,c;q_*)`; on the fully coherent face it is a unit sign, represented in the later matched formulas by the exact `sigma(r_h^*)`/2-adic orientation factor. It is not an independent averaging sign. Inherited root/collar/root-number factors remain inside the physical row coefficient and are not reused after any positive norm.

The primitive-label split is exact:

- matched: `(xi,eta_d)=(chi_*,chi_*)`;
- projector-only: `xi=chi_*`, `eta_d!=chi_*`;
- outer-only: `xi!=chi_*`, `eta_d=chi_*`.

For genuinely nonprincipal dangerous mask `d>1`, primitive conductor multiplication forces `eta_d!=xi`, so such a mask term cannot be matched. The three label sectors are additive and mutually exclusive.

## Integration findings

Let `L=log N`, `ell=log L`.

### Matched short-v

G881 deletes all rows with

`h >= H_A := exp(D_A ell^2)`

and hence the deep collar `v <= X/H_A`, to `O_A(XY L^{-A})`. The survivor has `h<H_A` and remains a finite short-v object; no third v-pole is inserted.

G832 is compatible with this matched short packet and strictly refines its support: on a nonzero physical state every target-prime valuation in `z=hvn` is at most two; doubled eligible target primes are forced rather than Walsh variables; deep shared target primes are absent; the primitive-g coordinate is `e=e_q(z)D(z)f`, `f|T(z)`, and the shared-simple coordinate is `a=A_2(z)b`, `b|A_1(z)`. Nonzero shared-singleton Walsh modes vanish exactly, but the primitive-g singleton multipliers do not vanish. Intersecting with `h<H_A` gives a smaller exact survivor but no new arbitrary-log bound.

### Matched long-v

G879 certifies aggregate arbitrary-log control of the G784 contour remainder on the genuinely Mellin-admissible corridor

`log V_h >= C_A^sharp (ell^2 + log q_*)`.

The extracted corrected matched residue survives there. G880 then inverts the shifted derivative back to the literal physical factor variable `k` and deletes corridor cells with

`K >= K_A(q_*) := sqrt(q_*) (1+log q_*) L^{B_A}`.

Hence the only matched residue left **inside** the long-v corridor is the short-k endpoint

`K < K_A(q_*)`.

Long-v rows failing the genuine Mellin/corridor gate remain outside this theorem: high actual conductor relative to V, insufficient V, or an unresolved hard breakpoint/non-admissible post-x row. G880 does not act there because the third residue has not been legally extracted.

### Unmatched projector-only

G831 deletes the explicit exceptional projector pole model coefficientwise and leaves the centered fixed-reflection functional `U_proj`. No G879/G880/G881/G882 theorem deletes it.

### Unmatched outer-only

G831 deletes every term containing the macroscopic n-pole model for nonprincipal source projector `q_xi>1`.

- short-v survivor: centered finite correlation `U_out,short`;
- long-v survivor: exact combined functional `U_out,long = b_*(v) b_*^circ(n) Q_{xi,tau}(...)`, equivalently the v-residue plus fully centered remainder.

G882 removes the convention-sensitive source-conductor-one subtype completely to arbitrary fixed logarithmic precision: `xi=1` forces `d=q_*`, and the forced mask coefficient `1/phi(q_*)` is arbitrary-log small after the KMT/Siegel exceptional-conductor lower bound. Therefore the live outer-only frontier may impose `q_xi>1` without relying on terminology.

## Overlap/cancellation audit

No missed legal cross-branch cancellation was found.

1. G879 and G880 are nested, not additive savings: G879 first makes the long-v corridor residue legal; G880 deletes only the long-k part of that extracted residue.
2. G881 is disjoint from G879/G880 at the physical short-v/long-v partition. Their savings cannot be multiplied.
3. G832 is a support refinement of the matched short-v packet, not a new estimate. It may be intersected with G881's `h<H_A` survivor, but the remaining primitive-g singleton Walsh factors are nonzero, so no free cancellation results.
4. G882 is disjoint from the matched sector and from the live `q_xi>1` outer-only sector. Its `1/phi(q_*)` gain cannot be transferred to matched residues because matched primitive-label coherence does not force the dangerous mask identity `d=q_*`.
5. Projector-only and outer-only exceptional terms belong to different primitive-label pairs. They are additive mask summands; they cannot be multiplied to create or cancel a matched pole. No exact sign-reversing involution across these families is present in the audited algebra.
6. The visible `mu(t_h)`, `sigma(r_h^*)`/kappa orientation sign, character signs, and inherited root-number factors are retained until the theorem that uses them. G881/G882 positive deletions explicitly discard signs only after isolating the deleted component; G880 spends `chi_*(k)` in its weighted Pólya–Vinogradov step. None is available for a second cancellation afterward.

## Canonical survivor partition

After all frozen deletions above, the exceptional H4 contribution is reduced, up to `O_A(XY L^{-A})`, to six mutually exclusive live pieces:

1. `M-S`: matched short-v finite packet with `h<H_A`, intersected with the exact G832 forced physical primitive-g support.
2. `M-LC-SK`: matched long-v, genuine G879 corridor, extracted G880 residue restricted to `K<K_A(q_*)`.
3. `M-LO`: matched long-v rows outside the legal G879/G784 corridor or Mellin-admissibility interface.
4. `U-P`: unmatched projector-only centered fixed-reflection remainder.
5. `U-OS`: unmatched outer-only, `q_xi>1`, short-v centered remainder.
6. `U-OL`: unmatched outer-only, `q_xi>1`, long-v combined survivor `b_*(v)b_*^circ(n)Q_{xi,tau}`.

The conductor-one outer-only subtype is deleted and is not a seventh live piece.

## Sharp successor targets

The smallest currently exposed exceptional target is not one scalar object across all branches. The sharp branchwise targets are:

- on the legally extracted matched-long corridor: the short-k signed physical correlation `sum_{k<K_A(q_*)} chi_*(k) log(k) k^{-beta_*} A_N(k)` with the full target-sharing coefficient;
- on matched short-v: cancellation in the finite `h<H_A` packet after the exact G832 singleton-support reduction;
- outside the corridor: either enlarge the actual-conductor/Mellin theorem or control the unextracted long-v finite functional directly;
- unmatched: new centered fixed-reflection correlation estimates for `U-P`, `U-OS`, and `U-OL`.

No current theorem proves all of these. H4 remains OPEN. Binary Goldbach remains OPEN.

## Finalization

- `RESULT.md` frozen read-only.
- Final `RESULT.md` SHA-256: `3aa0814629d267abd9437c3fe0387aaf221a66f3393bb886a0e4aeb0ec0762ef`.
- `RESULT.sha256` matches the frozen file.
- Scope validation: task-owned writes are confined to `outputs/G943/`; final inventory is `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- UTF-8/readback and trailing-whitespace sanity checks passed.
- Secret scan of `outputs/G943` returned no findings.
- No Lean/lake, no push, no target averaging.

