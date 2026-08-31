# G680 TRACE — local p-adic conductor normalization and product-spectrum Hadamard audit

Date: 2026-08-31  
Durable child: `goldbach-g680-260831`  
Logical session: `s_c3aa12c3a421d49482987bae`

## 1. Task and scope

Read `tasks/G680.md` and `00_RESEARCH_PROTOCOL.md`. The task requires:

- use hostile-certified Routes305/319;
- close the overlapping prime-power local conductor/cusp gap first;
- then test whether a product-GL2/PBK/Rankin--Selberg large sieve can deliver the two-spectrum common-`q,r,d,k` covariance target;
- keep fixed adversarial target, both balanced coefficient arrays, same-`b` diagonal, physical signs/one-count structure;
- no target averaging, no reuse of signs after a positive norm, no Lean/lake, no push;
- write only under `outputs/G680`;
- preserve `TRACE.md` + self-contained `RESULT.md`, freeze/hash/scope-validate and durable-complete.

New durable logical session was started and bound to `goldbach-g680-260831` before substantive work.

## 2. Inherited certified interface

Read independently:

- `synthesis/PARENT_ROUTE_305_hostile_certified_I30_split_two_spectrum_interface.md`;
- `synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md`;
- `outputs/G649/RESULT.md`;
- `outputs/G665/RESULT.md`.

Inherited hostile-certified ledger:

\[
\mathcal E_{\rm raw}=P^{6+o(1)},\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},\qquad
\mathcal E_{b_1=b_2}=P^{5+o(1)}.
\]

Thus the genuinely missing off-diagonal covariance gain is

\[
P^{1/2+2\delta}.
\]

Route319/G665 had already established the exact reduced one-side DFI phase conductor in the primitive DFI residue class, but deliberately left overlapping prime-power cells as an unresolved local cusp/conductor normalization problem rather than assigning the coprime ABL level formula blindly.

## 3. Primary-source audit for the local interface

### 3.1 Assing--Blomer--Li

Read primary TeX `literature/assing_blomer_li_2005.13915.tex` directly.

Relevant source facts inspected:

- Theorem `thm-dr` is a one-spectrum Kloosterman-fraction theorem.
- Its spectral normalization has `Q=qrs` with `(s,rq)=1`.
- The moving cusp is `1/s`.
- The proof explicitly uses the generalized cusp Fourier coefficients `rho_{f,1/s}` and spectra at level `qrs`.
- Therefore the literal ABL `level = s * residue_conductor` substitution is source-legal only after the coprimality normalization; it cannot simply be asserted on overlapping cells.

### 3.2 Drappeau general-cusp source

Read cached primary/source TeX `outputs/G56/drappeau_src/divtm-siegel.tex` directly.

Relevant formulas inspected:

- arbitrary cusp representatives `u/w`, `w | level`;
- explicit general scaling matrix involving `[level,w^2]`;
- singular-cusp criterion;
- definition of generalized cusp Kloosterman sums and allowable moduli;
- the special coprime `infinity -> 1/s` Kloosterman identity;
- general-cusp spectral large sieve with cusp factor `mu(a)=(w,level/w)/level`.

This source provides the legal framework needed to replace the undefined overlapping ABL-like cell by an exact generalized-cusp packet.

## 4. Exact fixed-cell residual conductor

For one prime `p`, freeze

\[
e=v_p(q),\qquad a=v_p(s),\qquad f=v_p(c),\qquad m=a+f=v_p(sc).
\]

The variable unit part of `c` sees exact residual DFI phase conductor

\[
p^{(e-m)_+}.
\]

Globally on the fixed valuation cell define

\[
v=\frac{q}{(q,sc)}.
\]

At every prime dividing `v`, absorb the entire corresponding prime-power from the frozen part of `c` into the cusp denominator:

\[
h=\prod_{p\mid v}p^{v_p(c)},\qquad c=h c_0,\qquad S=sh.
\]

Then

\[
Sc_0=sc,\qquad (c_0,v)=1.
\]

This is the first key correction: the residual progression variable is the unit part `c_0`, not the original `c`.

## 5. Exact level and overlap invariants

Set

\[
L=Sv,\qquad g=(S,v),\qquad w=v/g.
\]

At one prime,

\[
v_p(L)=
\begin{cases}
e,&a+f<e,\\a,&a+f\ge e.
\end{cases}
\]

On a live residual-conductor prime (`a+f<e`), the overlap is encoded by

\[
v_p(g)=\min(a+f,e-a-f),
\]

\[
v_p(w)=\max(e-2a-2f,0).
\]

Also

\[
\frac{L}{(S^2,L)}=\frac{v}{(S,v)}=w,
\]

so `w` is exactly the cusp width for denominator `S` at level `L`.

Interpretation: overlapping prime powers do not force an undefined level. They produce a finite packet of cusp numerators modulo `g` plus deterministic Fourier-index dilation `k -> w k`.

## 6. Exploratory correction and finite diagnostics

An initial naive finite model tried to identify each overlapping ordinary Kloosterman term with a single cusp without the full packet/width normalization. It failed explicit assertions on overlap examples. A second attempt also exposed a nonintegral phase mismatch. These failures were retained as diagnostics rather than hidden.

The correction was to:

1. absorb the relevant fixed p-parts of `c` into `S`;
2. use level `L=Sv`;
3. sum coherently over cusp numerators modulo `g=(S,v)`;
4. dilate the second Fourier index by `w=v/g`.

After this correction, exact matrix diagnostics passed on examples including

- `(S,v,c0)=(4,8,3)`;
- `(8,4,3)`;
- `(6,12,5)`;
- `(12,18,5)`;
- `(9,27,4)`;
- `(16,8,3)`;
- `(10,15,7)`;
- `(12,8,5)`;
- `(25,125,3)`;
- `(18,24,5)`.

The reusable checker was then written as `outputs/G680/checker.py`.

## 7. Exact cusp-packet identity

For each reduced numerator class `u mod g`, choose `(u,S)=1` and integers `b_u,d_u` with

\[
u d_u-Sb_u=1.
\]

Use the scaling matrix

\[
\sigma_{u/S}=
\begin{pmatrix}
u\sqrt w & b_u/\sqrt w\\
S\sqrt w & d_u/\sqrt w
\end{pmatrix}.
\]

For every Dirichlet character `chi` of conductor dividing `v`, the cusp is singular at level `L=Sv`, and the exact identity is

\[
\overline\chi(c_0)S(m,k;Sc_0)
=
\sum_{u\bmod g}^{*}
S^{(L,\chi)}_{\infty,u/S}
\left(m,wk;S\sqrt w\,c_0\right).
\]

The proof in `RESULT.md` is term-by-term:

- write `gamma=[[A,B],[C,D]] in Gamma_0(L)` with `C=L tau`;
- the required lower-left entry forces `D=c_0-u v tau`, hence `D == c_0 (mod v)` and the character factor is constant;
- define `X=A u+B S`, `Y=C b_u+D d_u`;
- obtain `XY == 1 (mod Sc_0)` and `Y == c_0 \bar u (mod g)`;
- generalized phase at indices `(m,wk)` becomes exactly `e_{Sc_0}(m \bar Y+kY)`;
- every unit `Y mod Sc_0` belongs to exactly one reduced cusp numerator class modulo `g`, giving a term partition of the ordinary Kloosterman sum.

Classification: algebraic `proved_lemma`. Finite checking is only diagnostic.

## 8. Checker result

`python outputs/G680/checker.py` returned:

```text
p-adic exponent cells: 2197
... ten explicit overlap examples ...
energy-ledger delta cells: 249
G680 LOCAL CONDUCTOR / CUSP-PACKET CHECK PASS
```

The checker verifies:

- residual conductor formula;
- level exponent formula;
- `g,w` formulas;
- matrix determinant and `Gamma_0(L)` divisibility;
- multiplier congruence;
- exact phase identity and partition of all unit Kloosterman variables in the selected examples;
- inherited raw/target/same-`b` exponent inequalities for rational `delta<1/4` checkpoints.

## 9. Refined two-spectrum image

Apply the local normalization separately on plus/minus sides:

\[
(S_\pm,v_\pm,g_\pm,w_\pm,L_\pm).
\]

The common-`k` spectral factor becomes

\[
\rho_{f_+,u_+/S_+}(w_+k)
\overline{\rho_{f_-,u_-/S_-}(w_-k)}.
\]

The cusp packets must remain coherent. Triangle/Cauchy over the cusp labels before exploiting common `k` can introduce artificial `phi(g_+)phi(g_-)` losses and is not part of the physical problem.

The sufficient theorem remains

\[
\sum_{d,k}|\mathscr B_{\rm off}(d,k)|^2
\ll P^{11/2-2\delta+o(1)}.
\]

Therefore the local repair changes the theorem interface but not the covariance exponent target.

## 10. Product-spectrum theorem audit

### General-cusp Kuznetsov / Drappeau

Source-legal for each individual packet, but one spectrum at a time. Applying separate one-spectrum large sieves loses the common-`k` pair covariance and returns the coefficient-blind architecture. No closure.

### Hu--Petrow--Young generalized PBK

Audited as a modern one-PGL2 PBK/relative-trace framework with flexible local data. It is relevant evidence that the local `(g,w,u)` packet can be encoded spectrally, but no located theorem supplies two independently moving PGL2 families sharing the same physical `k` and DFI parameters. No closure.

### Rankin--Selberg large-sieve direction

For a fixed pair, the common-`k` product is Rankin--Selberg flavored. But both partners, levels, cusps, local dilations and shared DFI weights move. The current Pascadi--Thorner interface audited here is moving `pi` against a fixed partner `pi_0`; freezing one G680 family and restoring it afterward by a positive norm is precisely the forbidden separate-family Cauchy. No closure.

No current theorem was located with the exact two-moving pair-family/common-`k` interface.

## 11. Final mathematical verdict

Positive result:

- the precise overlapping prime-power local conductor/cusp gap left by Route319/G665 is closed;
- exact generalized-cusp packet normalization is available at `L=Sv`;
- the future product-spectrum theorem can now be stated without an undefined local interface.

Negative/open result:

- the normalization is lossless reparametrization, not a power saving;
- same-`b` diagonal remains `P^{5+o(1)}`;
- raw energy remains `P^{6+o(1)}`;
- required target remains `P^{11/2-2\delta+o(1)}`;
- required covariance gain remains `P^{1/2+2\delta}`;
- product-spectrum/Hadamard estimate remains OPEN;
- I30 remains OPEN;
- Goldbach remains OPEN.

## 12. Provenance hashes recorded before finalization

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- task G680: `A252655AD01F45F2DB57F34F77FFA49FF5E1AD67132050C5718A078C79970F08`
- Route305: `4693EA31B7AFC84BC9D223139B4E6FB984A00C969221BD011067C44A30454B42`
- Route319: `1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F`
- G649 RESULT: `01AC68604D66A586A18C5D0D99F553868E6923794412924848A25B0625B22493`
- G665 RESULT: `59E8E40138B90C1B9A774B758C19A41DAFEDBE6D0CA2FDA1B02A86BC6B37FB34`
- ABL primary TeX: `5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`
- Drappeau source TeX: `871F1F293D2A72D940E8660804FF000B2A64DE87D0098BA2AAFCB5ECCF69B763`

Final RESULT hash and durable-completion reference are added by the finalization procedure, not guessed in this trace.

No Lean/lake command was run. No push was performed. All G680-created files are confined to `outputs/G680/`.

## 13. Finalization record

Final validation on 2026-08-31:

- `python outputs/G680/checker.py`: PASS (`2197` p-adic exponent cells, ten explicit overlap packets, `249` energy-ledger delta cells).
- strict UTF-8 decode: PASS for `RESULT.md`, `TRACE.md`, `checker.py`.
- unexpected ASCII control-byte scan: PASS.
- `git diff --check -- outputs/G680`: PASS.
- scoped status: only owned `outputs/G680/` tree.
- secret scan on `outputs/G680/**`: no findings.
- no Lean/lake command; no push.

`RESULT.md` was frozen read-only before durable completion.

Final SHA-256:

`6D0344836F9804EE795E68D6E0A5B0EB2838B7719C4C67DB9F109D13FEE58721`

`RESULT.sha256` contains the same digest.

Durable completion succeeded:

- child task: `goldbach-g680-260831`
- durable task status: `completed`
- legacy state: `COMPLETED`
- completion ref: `outputs/G680/RESULT.md#sha256=6D0344836F9804EE795E68D6E0A5B0EB2838B7719C4C67DB9F109D13FEE58721`

Final mathematical status is unchanged by finalization: local overlap interface closed; two-moving-spectrum Hadamard covariance OPEN; I30 OPEN; Goldbach OPEN.
