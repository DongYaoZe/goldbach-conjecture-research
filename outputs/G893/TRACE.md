# G893 TRACE — strict-blind reconstruction of the G856 support extension

Date: 2026-09-01
Task: G893
Durable logical session: `s_ec5014d61917d04185be4ac3`
Goal plan: `83e31104fd03452f8ac34499efd9c43c`

## 0. Task / protocol gate

Read `tasks/G893.md` and `00_RESEARCH_PROTOCOL.md` first. The task is STRICT BLIND before provisional comparison. I therefore did **not** read `outputs/G856`, Route408, or any identified derivative of either during the reconstruction. The research boundary was: repaired Proposition 4.5^R chain available before G856, original/pre-G856 Bado local coefficient formulas, primary Lichtman source, and Runbo Li's published lower-bound source.

The intended registered LWS child id `goldbach-g893-260901` was not present in the child-dispatch registry when `child-bind-session` was attempted; command returned `unknown child dispatch`. The durable logical Goal session above was therefore retained as the task carrier rather than inventing a registry record.

No Lean/lake command was run. No push was performed. Only `outputs/G893` was written.

## 1. Frozen / source inputs inspected

Read or searched, before any prohibited G856/Route408 comparison:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G893.md`, SHA-256 `824fbc4569b7fd95df5de9bfd0911f65306293fc3069bd9edea970d742c74c59`.
- G798, G801, G802, G803, G806, G807, G850--G855 as pre-G856 project evidence, with frozen hash/read-only status checked where relevant.
- Primary Lichtman TeX: `outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`, SHA-256 `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.
- Preserved primary Lichtman source archive: `literature/lichtman_2309.08522_source.tar`, SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.
- Runbo Li official published PDF: `outputs/G806/sources/li_2026_published.pdf`, SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Relevant frozen RESULT hashes checked in this task:

- G798 `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd`
- G801 `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`
- G802 `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`
- G803 `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`
- G806 `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf`
- G807 `961494ec8a3c6c659faea692997337030ea95862ea06f08e11f0b8a5b8085dfd`
- G850 `ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c`
- G851 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`
- G852 `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`
- G853 `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`
- G854 `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`
- G855 `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a`

All these RESULT files were rechecked as read-only with matching `RESULT.sha256` sidecars.

## 2. Strict-blind support reconstruction

The repaired Proposition 4.5^R certified in G850/G851 is valid on compact subsets of

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\{1/9,1-2\rho\}<s<\frac{19}{96},
\]

with

\[
\vartheta(s)=\min\{(1+s)/2,(32-34s)/39,57/64-3s/2\}.
\]

Writing `L=1-rho`, the full hostile-certified theorem therefore directly gives

\[
\frac12<L<\frac{29}{50}.
\]

This is the maximal theorem support G893 is entitled to promote from the already hostile-certified repaired proposition. A larger source/algebra ceiling exists: ordinary transfer reaches `rho>103/256`, i.e. `L<153/256`, and the anatomy maximum equals `153/256` at `s=25/128`. But the full repaired Proposition 4.5^R was not already hostile-certified on the entire extra strip `29/50<=L<153/256`; G893 therefore records `153/256` only as an **unpromoted algebra/source ceiling**, not as theorem support.

The old `L<=125/221` appearing in the `a=221/125` application is thus not the structural support wall. It is merely the application endpoint `1/a=125/221` for that particular rational parameter.

## 3. Local coefficient / chronology reconstruction

Pre-G856 Bado-axis audits reconstruct the improved local bad coefficient as

\[
4/L-\Delta(L),
\]

where the positive `Delta(L)` is produced by an enlarged lower-sieve main term inside a Buchstab layer that already carries a global minus sign. No Möbius, Heath--Brown, root-number, or other sign erased by a positive/absolute norm is reused.

The physical global coefficient is therefore

\[
K(a)=4(2-a-\log(a-1))
-\int_{1/2}^{1/a}\frac{\Delta(L)}{L(1-L)}\,dL
\]

whenever the entire interval `1/2<L<1/a` lies inside the certified correction support. Since the crossing found below has `1/a≈0.571084<29/50=0.58`, the full integral is source-legal there.

The one-count convention remains `r<=q`. Prime squares are counted once. The fixed adversarial even target `N` is unchanged throughout. No target averaging is introduced.

## 4. Rigorous interval reduction and checker

Created `outputs/G893/CHECKER.py`. It reconstructs the correction integral by reversing the `(L,s)` integration and reducing it to six one-dimensional smooth pieces, using the same anatomy branches and local Bado coefficient formula already visible before G856. `mpmath.iv` interval arithmetic and a panelwise Simpson fourth-derivative error enclosure provide rigorous bounds.

### 4.1 First checker failure and repair

The first run failed its root-sign assertion. Investigation found a task-owned implementation error, not a theorem contradiction: in the final `E_minus` piece, the constant passed to the integrand had been only

\[
C=\log(A/(1-A)),\quad A=1/a,
\]

whereas the reversed integral requires `C+x0`, with `x0=2-a`. This omitted `x0` made the computed correction much too large. The checker was corrected before any RESULT was frozen.

After repair the strict interval run passed.

### 4.2 Certified root bracket

For

\[
a_{lo}=1.7510558011,\qquad a_{hi}=1.7510558012,
\]

the checker proves

\[
1/a_{lo}=0.571084027917\ldots<29/50,
\]

and

\[
K(a_{lo})-1.9728
\in [3.9582278870\ldots,3.9583222835\ldots]\times10^{-10}>0,
\]

while

\[
K(a_{hi})-1.9728
\in [-5.1712463818\ldots,-5.1711519852\ldots]\times10^{-10}<0.
\]

Therefore there is a crossing in

\[
1.7510558011<a_*<1.7510558012.
\]

### 4.3 Why it is the first / unique crossing on the legal branch

A crude exact bound suffices. On the certified support `L<29/50`, the relevant sieve correction satisfies

\[
\Delta(L)<250/57,
\]

while

\[
4/L>200/29.
\]

Hence

\[
4/L-\Delta(L)>
\frac{200}{29}-\frac{250}{57}
=\frac{4150}{1653}>0.
\]

Thus enlarging the lower bad-factor range strictly increases the bad coefficient; equivalently `K(a)` is strictly decreasing in `a` on the branch under consideration. The sign-changing interval above therefore brackets the unique first crossing with Runbo Li's coefficient `1233/625=1.9728`.

## 5. Source-vs-extrapolation classification

- `L<=125/221`: old hand-theorem/application endpoint, **not** the true repaired source wall.
- `1/2<L<29/50`: **hostile-certified repaired Proposition 4.5^R support**, used positively by G893.
- `29/50<=L<153/256`: source/anatomy algebra suggests additional room, but the whole repaired proposition has not been hostile-certified there; **not promoted by G893**.
- crossing strip near `L≈0.571084`: safely inside `L<29/50`; therefore **source-legal, not numerical extrapolation**.

## 6. Primary-source/status boundary

The positive external distribution input was checked in the primary Lichtman TeX. Its relevant propositions are residue-uniform enough for the fixed growing Goldbach residue in the reconstructed chain. The preserved arXiv record used by the project is `2309.08522v1`; the project status check on 2026-09-01 found no correction or withdrawal superseding the used interfaces.

Runbo Li's fixed-target lower coefficient `1233/625=1.9728` is taken from the official 2026 Mathematical Reports publication preserved in G806; G806's project hostile audit and the official PDF hash are recorded above. No correction/retraction affecting this theorem was found in the project status check.

Bado's August-2026 manuscript remains an author preprint/candidate source. G893 does not promote its printed proof verbatim; it uses the independently repaired and hostile-certified pre-G856 chain.

## 7. Output / completion log

- `outputs/G893/CHECKER.py`: rigorous interval certificate; final run prints `G893 CHECKER PASS`.
- `outputs/G893/RESULT.md`: self-contained mathematical result.
- `outputs/G893/TRACE.md`: this trace.
- RESULT freezing, hash sidecar, scope/diff/secret validation and durable Goal completion are performed after this trace is written.

Goldbach remains OPEN.
