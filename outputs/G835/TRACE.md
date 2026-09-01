# G835 TRACE — matched-long H4 actual-conductor corridor integration

Date: 2026-09-01
Durable child: `goldbach-g835-260901`
Logical session: `s_89688ae9f24cf55983a2060b`

## T01 — task and protocol

Read `tasks/G835.md`, `tasks/G835_PROMPT.txt`, `00_RESEARCH_PROTOCOL.md`, and the Wave34 manifest. Constraints observed:

- fixed adversarial even `N` throughout;
- no target averaging as a positive substitute;
- preserve physical Möbius/kappa/root-number signs and one-count chronology;
- unfinished siblings may be used only as explicitly provisional evidence;
- every positive external theorem must be checked in a primary source;
- no Lean/lake; no push;
- only `outputs/G835` may be written;
- final `RESULT.md` must be frozen read-only, SHA-256 sidecar written, scope/secret validation completed, then durable child completion recorded;
- Goldbach remains OPEN unless a complete proof is independently audited.

A new durable logical session `s_89688ae9f24cf55983a2060b` was started and the child `goldbach-g835-260901` was bound to it through LWS.

## T02 — task interpretation

G835 asks whether the rowwise actual-conductor matched-long H4 contour estimates can be integrated over the full physical `h,tau` and localizer family while restoring conductor-state counts honestly. The acceptance question is not merely whether one row satisfies G784. It is whether the arbitrary-log remainder survives complete family restoration, and whether this deletes a nonempty physical portion of the matched-long branch for fixed adversarial targets.

The required distinction was fixed at the start:

1. **contour remainder deletion after exceptional residue extraction**;
2. **deletion/cancellation of the exceptional residue itself**.

Only the first is potentially supplied by G784.

## T03 — frozen/certified ancestry read

Read and checked the following relevant project artifacts:

- hostile-certified Route278, punctured material-`tau` reduction;
- hostile-certified Route279, repaired `r_g in {1,2}` coherent exceptional branch;
- hostile-certified Route288, full coherent bare outer `E/L` pole/no-cancellation obstruction;
- hostile/source-certified Route357, one synchronized primitive exceptional label and scale ledger;
- hostile G716, primitive-label mask audit and smallest honest matched-long functional;
- frozen G732, corrected completed third series `G_C(s)/L(s,chi_*)`, corrected residue, physical `V` ceiling and global-cutoff no-go;
- frozen G784, rowwise actual-conductor contour theorem;
- G609/Route278 for fixed-polylog mixed localizer and material-`tau` restoration.

Hashes checked directly from the frozen sidecars or files include:

- G716 RESULT `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- G732 RESULT `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`;
- G784 RESULT `47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e`;
- Route278 `38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`;
- Route288 `cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89`;
- Route357 `830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0`.

G830, the intended strict-blind duplicate of G784, had no frozen output during the G835 analysis. It was therefore **not used positively** and G784 was not described as G830-certified.

## T04 — primary-source recheck of G784 theorem-facing input

Inspected the cached current v3 TeX source

`outputs/G784/sources/benli_src/main-arxiv-v3.tex`

for Benli--Goel--Twiss--Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*.

Directly rechecked Corollary 1.1:

- `q > 400000`;
- `T >= 4`;
- exceptional real zero `beta_1 > 1 - 1/(10 log q)`;
- every other zero in the stated rectangle obeys the explicit repulsion formula with
  `c1=10`, `c2=1`, `c3=107`, `c4=1/16`.

Also rechecked the primitive-character Phragmen--Lindelof lemma used by G784 for polynomial upper bounds in the shifted strip. The cached v3 source visibly contains the corrected constants and edits used in G784.

No new web theorem was introduced by G835. The source-facing constants were independently checked from the primary cached source.

## T05 — exact matched-long object

From G716/G732/G784, on the matched channel:

`xi=eta=chi_*`, with

\[
r_h^* = q_* /(q_*,c_h) \in \{1,2\}.
\]

The target-sharing split is unique on squarefree support:

\[
u=hv,\qquad h=(u,rad C),\qquad (v,C)=1.
\]

With

\[
g_h=(Bh,C)=h t_h,
\]

the exact sign identity is

\[
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
\]

This was kept as a chronology guardrail: the apparent `mu(h)` sign has already been consumed algebraically and cannot be reused in an aggregate cancellation argument.

After the projector and long-`n` exceptional residues are legally extracted, the remaining target-coprime moving coefficient is `mu(v)chi_*(v)`, and the physical row retains its endpoint, gcd mask, one-count selector, factor/product/ratio localizers and material `tau` kernel.

## T06 — G784 row theorem reconstructed

Frozen G784 proves a genuinely localized Mellin theorem for a smooth physical row `J(v)` supported on `v~V`:

\[
\sum_{(v,C)=1}\mu(v)\chi_*(v)J(v)
=\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}
\int J(v)v^{\beta_*-1}\,dv
+O_{A'}(S_J V^{\beta_*}L^{-A'})
\]

provided

\[
\log V\ge C_{A'}(\ell^2+\log q_*),
\qquad \ell=\log\log N.
\]

The usable displacement is

\[
\Delta_*\asymp
\min\{1/\ell,\ell/(10\log q_*+\log(2H)+107)\}
\]

for fixed Mellin height `H=L^D` and fixed row seminorm budget.

G784 also proves:

- `G_C(s)` is fixed-polylog on the usable strip;
- `1/L(1-Delta_*+it,chi_*)` is fixed-polylog to the required height;
- `L'(beta_*-2i tau,chi_*)` is fixed-polylog on the material H4 `tau` band;
- the corrected residue itself is not shown to vanish.

## T07 — new G835 h-family restoration

The key aggregation issue was whether one pays a generic divisor-state factor such as `tau(C)` or `N^{o(1)}` against the rowwise `L^{-A'}` error.

For one outer block `u~X`, the unique split `u=hv` gives for fixed `h` a moving scale `V_h~X/h`. Thus

\[
\sum_h V_h
\ll X\sum_{h|rad C}1/h.
\]

The reciprocal divisor sum is exactly

\[
\sum_{h|rad C}1/h=\prod_{p|C}(1+1/p).
\]

Elementary domination gives

\[
\prod_{p|C}(1+1/p)\le \sum_{d\le C}1/d\le1+\log C\ll L.
\]

Therefore

\[
\sum_h V_h\ll XL.
\]

This is sufficient to restore rowwise natural-size errors with one fixed extra logarithm. No `mu(t_h)` or other arithmetic cancellation is credited after this positive summation.

Classification: proved lemma.

## T08 — material tau and localizer restoration

Route278/G609 supplies for every desired final precision a fixed punctured material range

\[
L^{-J}\le|\tau|\le L^D,
\]

with center and far tail already negligible. The surviving integral length is fixed-polylog.

G609's hostile functional audit proves that actual H4 factor/ratio cells have fixed-polylog mixed seminorms in the ratio and physical product variable `m=C-Bun`. The primitive collapse does not introduce polynomial `g` loss. On long smooth cells, ordinary subdivision therefore produces the Mellin-admissible row class required by G784. A hard moving endpoint must be split/localized before invoking the row theorem.

The remaining one-count/tensor/localizer bookkeeping is recorded in the maintained H4 architecture as fixed-polylog. Thus the total restoration cost is some fixed `L^{C_rest}`; no bare `N^{o(1)}` factor is allowed or needed.

Given desired final exponent `A`, choose row accuracy

\[
A'=A+C_rest+3.
\]

G784 with this stronger row exponent has the same corridor shape, with an enlarged constant. After summing `h`, tensor/localizer pieces and integrating `tau`, the total remainder is `O_A(XY L^-A)`.

Classification: proved integration theorem from frozen/certified inputs.

## T09 — nonempty corridor audit

The inherited physical maximum is

\[
\log V=O_A(\ell^4).
\]

Therefore the scale interval allowed by the aggregate corridor is nonempty when

\[
\log q_*\lesssim_A\ell^4
\]

with enough slack. In particular, `q_*<=L^K` for fixed `K` gives threshold `log V >>_A ell^2`, strictly below the allowed maximum scale `O_A(ell^4)`.

However, this is only scale nonemptiness. Hostile-certified short-`v` work shows the target-sharing split can leave `V=O(1)` and does not force every adversarial target to populate a corridor row. Hence G835 cannot claim that every fixed `N` loses a positive fraction of its matched-long mass.

For `log q_* >>_A ell^4`, the corridor is empty because the physical maximum length cannot meet the sufficient threshold.

## T10 — fixed-power audit

The contour gain is of shape `exp(-c Delta_* log V)`. Uniformly on the physical branch,

\[
Delta_*\le O(1/ell),\qquad \log V=O(ell^4),
\]

so

\[
Delta_*\log V=O(ell^3)=o(log N).
\]

Thus this contour architecture can beat every fixed power of `log N` on sufficiently favorable rows but cannot by itself produce a uniform fixed `N^{-eta}` saving. This is a quantitative no-go for the requested fixed-power alternative.

## T11 — residue survival

G835 explicitly distinguishes remainder deletion from residue deletion.

The extracted main includes

\[
G_C(beta_*)/L'(beta_*,chi_*).
\]

Existing certified inputs give `G_C(beta_*)>0` and a bound for the reciprocal derivative, not zero. Route288 hostile-certifies that the bare target-sharing outer `E/L` direction is not killed by the full finite target-sharing reassembly. The physical localizers vary by `h`, and G835 derives no exact sign-reversing involution for the corrected residue functional.

Therefore the aggregate corridor theorem leaves an explicit matched exceptional main. Any claim that G835 deletes the whole matched-long corridor would be false.

## T12 — final mathematical verdict

G835 proves:

- a full-family matched-long third-contour remainder theorem on
  `log V >= C_A^sharp(ell^2+log q_*)`;
- exact fixed-log restoration over `h`, `tau`, tensor/localizer and one-count families;
- genuine scale nonemptiness for sufficiently low/medium actual conductor;
- no theorem forcing every fixed adversarial target to populate the corridor;
- no fixed `N`-power saving from this contour mechanism;
- no cancellation/deletion of the matched third residue.

Remaining open pieces are high-conductor rows, short finite exceptional mains and aggregate control/cancellation of the extracted matched residue.

Goldbach remains OPEN.

## T13 — pre-freeze validation

`RESULT.md` and this `TRACE.md` are task-owned under `outputs/G835` only.

Pre-freeze checks completed:

- UTF-8/content validation: PASS; zero U+FFFD replacement characters;
- tabs: zero;
- trailing-whitespace lines after normalization: zero;
- required theorem/guardrail markers present, including `Goldbach remains OPEN`;
- `git status --short -- outputs/G835` reports only `?? outputs/G835/`;
- `git diff --check -- outputs/G835`: clean;
- Local Shell `secret_scan` over `outputs/G835/**/*`: zero findings.

Pre-freeze SHA-256 after whitespace normalization:

- `RESULT.md`: `61af066b479849ed8c22f69e3b55557900a7d6b2c9916193629f3dbd78f3aa8a`;
- `TRACE.md`: `bec420f3ef5c8fcdd8e0672bcf89f599b973d6dea825ef5023b3f57880c9ec7e` before this T13 append.

The final RESULT content is now fixed. The sidecar/freeze verification and durable completion follow; `RESULT.md` is not modified after its final hash is written.
