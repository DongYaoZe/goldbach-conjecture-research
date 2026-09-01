# G756 TRACE — hostile source audit of G735 Deuring–Heilbronn H4 quantitative reduction

Date: 2026-09-01  
Durable child: `goldbach-g756-260901`  
Logical session: `s_633fc9b84dc0f009a9db9a8b`

## 0. Scope and protocol

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G756.md` first. G756 is hostile but not STRICT BLIND. I used frozen/hash-validated sibling evidence only as certified evidence and directly re-read the load-bearing literature. No target averaging was introduced. No Lean/lake was run. No push was performed. Writes were confined to `outputs/G756`.

Task objective: hostile-audit G735's H4 Deuring–Heilbronn quantitative reduction, recompute the synchronized N-scale zero-free width, test arbitrary-log versus fixed-power saving for source-legally isolated macroscopic nonexceptional H4 factors, and determine the exact projector-only/outer-only interface frontier.

## 1. G735 certification status before reuse

Read:

- `tasks/G735.md`, SHA-256 `87aba08c6c9351c928c17494e44304cc4fb729b1001a2e9d5248123ca74cd958`;
- `outputs/G735/RESULT.md`, SHA-256 `706aa72ea527bb782d3df9e5c417a4d11bd38ad5561bba56612d608ec4499832`;
- `outputs/G735/TRACE.md`, SHA-256 `e9c25baa9ed5f5b9eb1a12cdd516a05b71974b9ce99f140b3a4ba388fe715cb7`.

Verified independently that `outputs/G735/RESULT.md` has the Windows `ReadOnly` attribute and that `outputs/G735/RESULT.sha256` matches the actual file hash. Therefore G735 is frozen/hash-validated evidence, not provisional planning evidence.

G735's claims under audit were:

1. pairwise common-modulus Deuring–Heilbronn yields
   \[
   1-\Re\rho\gg_A \frac{\log\log N}{\sqrt{\log N}};
   \]
2. every source-legally isolated macroscopic nonexceptional H4 factor then gets arbitrary-log saving;
3. no fixed `N^{-epsilon}` follows;
4. projector-only is reduced to a localization/interface theorem after legal exceptional-projector extraction;
5. outer-only is not deleted by DH alone.

The hostile focus was not to re-derive G735 syntactically, but to test every theorem interface in these implications.

## 2. Certified project scales re-read

### 2.1 Route357

Read `synthesis/PARENT_ROUTE_357_hostile_certified_H4_exceptional_scale_sync.md`, SHA-256

`830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0`.

It fixes

\[
R_N=(\log N)^{1/5},\quad \rho=5/2,\quad \kappa=73/20,
\]

and

\[
T_{N,A}=\mathcal Q_NQ_{\partial,A},
\qquad
\mathcal Q_N=e^{R_N^{5/2}}R_N^2.
\]

Write `L=log N`. Then

\[
\log T_{N,A}=O_A(L^{1/2}),
\]

and the inherited bad-zero depth is

\[
\delta_*:=1-\beta_*\ll_A L^{-73/100}.
\]

Crucial Route357 guardrail retained: the synchronization is a character/zero-window bookkeeping interface only; it does not authorize applying the source growing-shift theorem to the macroscopic physical H4 target.

### 2.2 Route278

Read `synthesis/PARENT_ROUTE_278_hostile_certified_repaired_H4_punctured_tau.md`, SHA-256

`38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a`.

It proves that the physical ratio-Mellin frequency can be restricted to

\[
L^{-J(A)}\le |\tau|\le L^{D(A)}
\]

with arbitrary-log control of the complementary physical sectors.

Hostile note made immediately: this is a statement about the existing H4 ratio variable `tau`. It is not automatically a statement about a later Perron/Mellin height introduced after isolating an `n`, `v`, or reflected-projector factor. This distinction became the principal repair to G735.

### 2.3 G709 two-label algebra

Read frozen `outputs/G709/RESULT.md`, SHA-256

`7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`.

Retained its exact ordered labels `(xi,eta)`:

- projector: `-L'(s-i tau,xi)/L(s+i tau,xi)`;
- moving `n`: `1/L(s,eta)`;
- completed long `v`: another `1/L(s,eta)` times finite target Euler factors.

Pole table:

\[
\begin{array}{c|c|c|c}
\xi&\eta&\text{short }v&\text{long }V\\ \hline
\chi_*&\chi_*&2&3\\
\chi_*&\ne\chi_*&1&1\\
\ne\chi_*&\chi_*&1&2\\
\ne\chi_*&\ne\chi_*&0&0.
\end{array}
\]

Also retained G709's explicit warning: the pole table is a global Dirichlet-series ledger, not a localized contour theorem for the literal fixed-reflection H4 kernel.

## 3. Direct current Deuring–Heilbronn source audit

Downloaded the current arXiv HTML directly to

`outputs/G756/sources/benli_goel_twiss_zaman_2410.06082v3.html`.

SHA-256:

`679af7661a8f76c082e70bbc0bc36b8785ec08e6dc02dd9fbe28d41298fa771f`.

The source itself records:

`arXiv:2410.06082v3 [math.NT] 08 Jan 2026`.

Directly inspected Corollary 1.1. Its hypotheses are exactly:

- `T>=4`;
- integer `q>400000`;
- `mathscr L_q(s)=prod_{chi mod q}L(s,chi)` has a real zero
  \[
  \beta_1>1-\frac1{10\log q};
  \]
- `rho=beta+i gamma` is another zero with `beta>1/2`, `|gamma|<=T`.

The displayed bound is

\[
\beta<1-
\frac{\log\left(\frac{c_4}{(1-\beta_1)(c_1\log q+c_2\log T+c_3)}\right)}
{c_1\log q+c_2\log T+c_3}
\]

with exactly

\[
c_1=10,\quad c_2=1,\quad c_3=107,\quad c_4=1/16.
\]

Conclusion: G735 quoted the current primary theorem accurately. No constant or hypothesis mismatch was found.

## 4. Landau–Page input audit

Directly re-read the cached Ford–Maynard–Tao text

`outputs/G692/sources/landau_page/ford_maynard_tao_1511.04468.txt`,

SHA-256

`91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

Lemma 2.1 states that if a primitive character of modulus at most `Q` has a zero `sigma+it`, then either

\[
1-\sigma\gg \frac1{\log(Q(1+|t|))}
\]

or the zero is the unique quadratic exceptional zero for that cutoff.

At Route357 scale,

\[
\delta_*\log T_{N,A}
\ll_A L^{-73/100+1/2}
=L^{-23/100}\to0.
\]

Thus the inherited bad-zero window is eventually strictly inside the ordinary Landau–Page uniqueness window, regardless of its fixed implicit constant. The one-global-label synchronization is source-safe.

## 5. Pairwise common-modulus attack

Let `q_*` and `q_psi` be primitive conductors, each at most `T_{N,A}`. Define

\[
Q=[q_*,q_\psi]\le T_{N,A}^2.
\]

Checked the induction identity

\[
L(s,\chi_Q)=L(s,\chi^*)
\prod_{p\mid Q,\,p\nmid q_0}(1-\chi^*(p)p^{-s}).
\]

The extra finite Euler factors have zeros on the `Re(s)=0` scale (when nontrivial), not near `Re(s)=1`, and do not cancel primitive near-one zeros. Thus both primitive zero sets embed into zeros of `mathscr L_Q`.

Conclusion: G735's pairwise use of the explicit DH theorem is legal. No lcm of the entire H4 family is needed.

The theorem's phrase “another zero” also covers every other zero of `L(s,chi_*)` itself; only the distinguished `beta_*` is excluded.

## 6. N-scale substitution, first pass

Write

\[
H=10\log Q+\log T+107.
\]

If the relevant DH height obeys

\[
\log T=O_A(L^{1/2}),
\]

then `H=O_A(L^{1/2})` and

\[
\delta_*H\ll_A L^{-23/100}.
\]

Hence

\[
\log\frac1{16\delta_*H}
\ge \frac{23}{100}\log L-O_A(1),
\]

and therefore

\[
1-\Re\rho\gg_A \frac{\log L}{\sqrt L}.
\]

This reproduces G735's numerical width exactly.

## 7. Hostile height-variable check — defect found

G735 substituted a polylogarithmic height by citing Route278's material `tau` range. I checked whether this is actually the same vertical variable needed by a future one-variable Perron/Mellin shift.

It is not automatically the same variable.

Route278 controls the physical ratio Fourier/Mellin coordinate `tau` already present in the H4 projector. If one later isolates the `n` Möbius transform, completes a `v` block, or constructs a transform in the reflected projector coordinate, one generally introduces another complex integration variable and another truncation height.

Therefore the inference

`Route278: |tau|<=polylog  => every later contour has polylog height`

is unsupported.

This is not cosmetic because the explicit DH denominator contains `log T`.

### 7.1 General height exponent

Suppose instead

\[
\log T_c=O_A(L^\theta).
\]

Since `log Q=O_A(L^{1/2})`,

\[
H_c=O_A(L^a),
\qquad
a=\max(1/2,\theta).
\]

The inherited depth yields only

\[
\delta_*H_c\ll_A L^{-73/100+a}.
\]

The explicit DH logarithm is forced to grow only when

\[
a<73/100.
\]

Thus:

- polylogarithmic `T_c`: safe;
- `log T_c=O(sqrt L)`: safe, same width order;
- even `log T_c=O(L^{0.72})`: still quantitatively usable, with a changed denominator scale;
- at exponent `0.73`: inherited information no longer forces a growing logarithm;
- polynomial Perron height `T_c=N^C`, for which `log T_c \asymp L`: G735's direct substitution can be vacuous.

This proved that a separate contour-height guardrail is mathematically necessary.

## 8. Direct analytic-source guardrail check

### 8.1 KMT

Re-read `outputs/G692/sources/kmt/linnik.tex`, SHA-256

`39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

KMT explicitly discusses obtaining cancellation by Perron under a zero-free region and notes the pointwise cost

\[
|L'/L(s,\chi)|\ll \log^2(q(|t|+2))
\]

when the contour remains at the natural logarithmic distance from zeros. Its Rodosskii proof uses smoothing, zero sums, Hadamard factorization and a bounded height adapted to the theorem.

This validates the analytic mechanism but does not itself prove the literal H4 fixed-reflection factorization.

### 8.2 Menon

Re-read `outputs/G690/sources/menon_src/MAIN.tex`, SHA-256

`8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b`.

Lemma `pnt_mobius` gives a clean `1/L` Perron example and arbitrary-log cancellation, but its stated conductor assumption is

\[
q\le (\log X)^B.
\]

The H4 synchronized conductor can be as large as

\[
\exp(O(\sqrt{\log N})),
\]

so Menon's lemma cannot be directly promoted to the H4 conductor range. I therefore use it only as a contour template/ingredient ledger, never as the positive H4 theorem.

An attempted download of a Montgomery–Vaughan book mirror failed at the TLS transport stage; no incomplete file was retained. I did not substitute a tertiary statement as a load-bearing theorem.

## 9. Repaired isolated-factor lemma

The source-safe theorem-interface statement requires:

1. a genuinely isolated smooth one-variable nonexceptional H4 factor;
2. length `Z=N^{1-o(1)}`;
3. an independently justified contour truncation with
   \[
   \log T_c=O_A(L^{1/2});
   \]
4. reciprocal/log-derivative and finite Euler-factor losses smaller than
   \[
   \exp(o(\sqrt L\log L)).
   \]

Then shift a fixed fraction

\[
\Delta_N\asymp_A \frac{\log L}{\sqrt L}.
\]

The geometric gain is

\[
Z^{-\Delta_N}
\le \exp(-c_A\sqrt L\log L),
\]

which dominates every fixed `L^{-B}`.

This proves arbitrary-log quantitative strength **after** the strengthened interface hypotheses.

It also makes clear why the gain is not a fixed power:

\[
\Delta_N=o(1),
\qquad
Z^{-\Delta_N}=N^{-o(1)}.
\]

## 10. No-exceptional-slot comparison

If no exceptional label exists, ordinary Landau–Page at the same synchronized low height gives a width of order at least `1/sqrt L`. A macroscopic isolated factor then gains

\[
\exp(-c\sqrt L),
\]

which is also arbitrary-log.

Therefore explicit DH is important for maintaining strong uniform separation **in the presence of** the synchronized exceptional zero, but arbitrary-log strength for an isolated macroscopic nonexceptional factor is not unique to the exceptional case.

## 11. Projector-only audit

Projector-only:

\[
\xi=\chi_*,\qquad \eta\ne\chi_*.
\]

G709's exact algebra places the exceptional pole in the projector and the nonexceptional label `eta` on the macroscopic moving `n` variable. On long completed `v`, the same `eta` also labels `v`.

Attack:

- If a legal fixed-reflection theorem extracts the exceptional projector residue first, then `n` is a genuinely nonexceptional macroscopic factor.
- Under the repaired low-height isolation guardrail, the DH width gives arbitrary-log cancellation in `n`.
- This works whether `v` is finite/short or long, so short `v` is not a numerical zero-free obstruction.

Conclusion: G735's projector-only classification survives, with the height repair.

The missing theorem is specifically the localized exceptional-projector residue extraction/decoupling with all physical localizers and signs retained.

## 12. Outer-only audit

Outer-only:

\[
\xi\ne\chi_*,\qquad \eta=\chi_*.
\]

Here moving `n` is exceptional, and completed long `v` is exceptional as well. The only nonexceptional label `xi` occurs inside the reflected projector

\[
Q_{\xi,\tau}(c_h-a_hvn).
\]

Therefore the repaired isolated-`1/L` lemma cannot be attached directly to `n` or `v`.

G735's statement “DH alone does not delete outer-only” is correct.

However, I challenged the stronger rhetoric that the exceptional outer pole(s) themselves make outer-only intrinsically undeletable. That does not follow. If a future fixed-reflection theorem legally extracts/controls the exceptional outer residue(s) and exposes a low-height macroscopic nonexceptional `xi` projector transform, the same DH width is numerically ample for arbitrary-log decay.

Thus the exact hostile classification is:

- exceptional outer residue(s): mandatory, must stay explicit;
- no current source theorem isolates the nonexceptional reflected projector through them;
- DH numerical width for `xi`: sufficient if that isolation were achieved;
- whole outer-only branch: OPEN.

This narrows G735's rationale without promoting a new deletion theorem.

## 13. Matched exceptional audit

For `xi=eta=chi_*`, no nonexceptional macroscopic direction is available. G756 leaves the matched short finite main and long exceptional continuation untouched.

No zero repulsion is spent against the distinguished `beta_*`.

## 14. Diagnostic script

Created `outputs/G756/check_g756.py`, SHA-256

`2d4ee9d9ad2d037fd01dbbba33aff375c4628dbbd88e75394ce2cb4f3130db6d`.

It verifies:

\[
\frac{\rho}{\beta}=\frac12,
\qquad
\frac{\kappa}{\beta}=\frac{73}{100},
\qquad
\frac{73}{100}-\frac12=\frac{23}{100},
\]

and tests the height threshold `max(1/2,theta)<73/100` plus the arbitrary-log/no-fixed-power asymptotics.

Output:

```text
PASS exact exponents: log-conductor=1/2, exceptional-depth=73/100, margin=23/100
PASS height guardrail: inherited DH numerator is forced positive for log T_c=O(L^theta) with theta<73/100
PASS default controlled-height gain: exp(-c sqrt(L) log L) is arbitrary-log but Delta=o(1), hence no fixed N-power
G756 DIAGNOSTIC PASS
```

Finite diagnostic only.

## 15. Final hostile disposition of G735 claims

1. **Current explicit DH quotation:** certified.
2. **Landau–Page global exceptional synchronization:** certified.
3. **Pairwise common modulus:** certified.
4. **Width `(log log N)/sqrt(log N)`:** certified at independently controlled height `log T_c=O(sqrt(log N))`.
5. **Using Route278 itself to justify every such height:** rejected / unsupported.
6. **Arbitrary-log isolated-factor saving:** certified only with the explicit low-height smooth-isolation and analytic-loss guardrails.
7. **Fixed `N^{-epsilon}`:** refuted from this width alone.
8. **Projector-only:** numerically solved after legal projector-pole isolation; physical deletion still open at the fixed-reflection interface.
9. **Outer-only:** not deleted by DH alone; nonexceptional numerical strength is ample if a new reflected-projector interface theorem exposes it through exceptional residues.
10. **Matched exceptional:** untouched/open.
11. **H4 / binary Goldbach:** open.

## 16. Provenance hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
795a2e23b87213202434bcb616332a28cdfc7b7d4ba631b142b99073bd107d08  tasks/G756.md
706aa72ea527bb782d3df9e5c417a4d11bd38ad5561bba56612d608ec4499832  outputs/G735/RESULT.md
830cfb331f0b9a01c9cdc85348e4b4928364e5b431c805bc9cbcbaf15efa27e0  synthesis/PARENT_ROUTE_357_hostile_certified_H4_exceptional_scale_sync.md
38e4d89bea102da4ed496c7a4a9b89406ee570a193298c2a1eb09937998b312a  synthesis/PARENT_ROUTE_278_hostile_certified_repaired_H4_punctured_tau.md
7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6  outputs/G709/RESULT.md
91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803  outputs/G692/sources/landau_page/ford_maynard_tao_1511.04468.txt
39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a  outputs/G692/sources/kmt/linnik.tex
8ad390a70b1c2a64a9363e46517538bfef56d4a95e179d4fa39a02c87ae6ae4b  outputs/G690/sources/menon_src/MAIN.tex
679af7661a8f76c082e70bbc0bc36b8785ec08e6dc02dd9fbe28d41298fa771f  outputs/G756/sources/benli_goel_twiss_zaman_2410.06082v3.html
2d4ee9d9ad2d037fd01dbbba33aff375c4628dbbd88e75394ce2cb4f3130db6d  outputs/G756/check_g756.py
```

## 17. Bottom line

The hostile audit found no flaw in the common-modulus Deuring–Heilbronn exponent calculation itself. It found one real theorem-interface gap in how G735 transported that width to a future one-variable H4 contour: the physical Route278 `tau` cutoff is not automatically the vertical cutoff of a newly introduced Perron/Mellin variable.

After adding a separately justified low-height smooth-isolation condition, the arbitrary-log conclusion is sound and the no-fixed-power conclusion is sound. Projector-only is then blocked only by legal exceptional-projector localization. Outer-only remains harder because its nonexceptional direction is the reflected projector trapped behind exceptional outer residue bookkeeping, but there is no evidence that a stronger numerical DH constant is needed.

H4 remains OPEN. Binary Goldbach remains OPEN.

## 18. Pre-freeze validation

Re-ran `check_g756.py`; all exponent/height diagnostics passed.

Ran `secret_scan` recursively on `outputs/G756`; it returned no findings.

Scope validation listed exactly four pre-freeze G756 files: `RESULT.md`, `TRACE.md`, `check_g756.py`, and the cached current Benli–Goel–Twiss–Zaman v3 HTML under `sources/`. `git status --short -- outputs/G756` reported only the untracked `outputs/G756/` subtree. A timestamp scan showed many concurrently modified sibling output directories (G746 onward), so those were treated as independent concurrent children rather than attributed to G756. Every write issued by this child was explicitly under `outputs/G756`.

The failed attempt to fetch an unrelated Montgomery–Vaughan mirror did not leave a file; the final G756 tree contains no incomplete download.

## 19. Freeze record

Final `RESULT.md` SHA-256:

`c64054ca37afeb3b356aaaaf23dfd89ee5ca4aa27e46dbb2a1d23c026bfe1565`

Wrote `RESULT.sha256` with that digest, set `RESULT.md` read-only, and re-hashed after freezing. Post-freeze hash matched exactly.
