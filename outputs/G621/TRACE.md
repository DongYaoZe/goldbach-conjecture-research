# G621 TRACE — extend H4 exceptional outer-pole analysis to the repaired `r_g=2` collar

Date: 2026-08-31
Durable child: `goldbach-g621-260831`
Logical session: `s_0ec790d0974f4665fa8bb05e`

## T00 — task, protocol, session, binding

The parent supplied only `G621`; the durable LWS registry was queried to resolve the exact child record. It is

`goldbach-g621-260831`

under parent `goldbach-wave26-260831`, with objective

> Extend the H4 exceptional outer-pole analysis from q0|c to the repaired r_g=2 collar.

A new Local Shell logical session was started in Goal mode and bound with

`goldbach-g621-260831 -> s_0ec790d0974f4665fa8bb05e`.

Read first:

- `tasks/G621.md`;
- `00_RESEARCH_PROTOCOL.md`.

Hard constraints retained throughout:

- fixed adversarial even target, no target averaging;
- preserve physical Möbius/kappa signs and one-count structure;
- no Lean/lake;
- no push;
- only write under `outputs/G621`;
- exact finite checks diagnostic only;
- freeze/hash/scope/secret/durable completion at the end;
- Goldbach remains open absent a complete audited proof.

No blindness fence in `tasks/G621.md` prohibited reading the required Route279/Route282/G613 inputs. The durable prompt said to preserve every blindness fence; no additional sibling-blindness restriction was present for this task.

## T01 — required project inputs

Read:

- hostile-certified `PARENT_ROUTE_279_hostile_certified_repaired_H4_exceptional_double_pole.md`;
- parent-checked `PARENT_ROUTE_282_parent_checked_H4_fully_aligned_outer_E_over_L_pole.md`;
- `outputs/G613/RESULT.md` and `TRACE.md`;
- underlying hostile duplicate `outputs/G610/RESULT.md`;
- hostile source audit `outputs/G611/RESULT.md`;
- earlier `outputs/G596/RESULT.md` for the pre-repair exceptional anatomy.

The certified coordinate is

\[
g=(Bu,C),\quad Bu=ga,\quad C=gc,\quad (a,c)=1,\quad M=c-an,
\]

with exact primitive collapse

\[
\mathcal P_{Bu}^{(\tau)}(C-Bun)
=1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\]

Route279 repairs the coherent branch to

\[
q_0/(q_0,2)\mid c
\iff r_g\in\{1,2\}.
\]

Route282/G613 explicitly warns that its `E/L` theorem covers only `q0|c`, i.e. `r_g=1`. This is exactly the gap G621 attacks.

## T02 — external primary-source discipline

Directly inspected the preserved published KMT primary TeX archive

`outputs/G610/sources/kmt_1909.12280.tar`

and re-read the explicit-formula passage stating that the possible Landau--Page exceptional zero is real and simple, and can occur for at most one primitive real nonprincipal character in the relevant window. This is the only external positive theorem needed to convert the new exact `E/L` identity into a nonzero residue statement.

The corresponding published paper is Klurman--Mangerel--Teräväinen, *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), DOI `10.1112/plms.12546`.

Also inspected the locally preserved Guo v3 archive because Route279 inherited its one-exceptional-conductor organization. A web check on 2026-08-31 did not give a clean public v3 index result. Therefore G621 deliberately does **not** use that local revision positively for its new theorem. The collar character identities, valuation support, `h-v` factorization, and `E/L` nonvanishing are derived from hostile-certified Route279 plus elementary arithmetic and the published KMT simple-zero input.

This keeps the new proof independent of any uncertain Guo public revision status.

## T03 — isolate the genuine `r_g=2` geometry

Write the primitive real exceptional conductor as

\[
q_0=2^\nu d,
\qquad \nu\in\{0,2,3\},
\]

with `d` odd squarefree. A maximally coherent residual value `r_g=2` is impossible when `nu=0`, so the collar requires

\[
\nu\in\{2,3\}.
\]

The repaired coherence condition and `q0∤c` give exactly

\[
d\mid c,
\qquad v_2(c)=\nu-1.
\]

Thus every odd conductor prime is still fully aligned. Only the primitive 2-primary component is half-aligned.

## T04 — conductor 4 and conductor 8 exact character tables

Re-derived the local multiplicative-Fourier coefficient by literal finite unit-group summation, without importing a theorem.

For `chi_{-4}` modulo 4:

- `4|c`, `a` odd: `kappa_4=chi_{-4}(-a)`;
- `c=2 mod4`, `a` odd: `kappa_4=chi_{-4}(a)=-chi_{-4}(-a)`;
- otherwise zero.

For `chi_8` modulo 8:

- `8|c`, `a` odd: `kappa_8=chi_8(-a)`;
- `c=4 mod8`, `a` odd: `kappa_8=-chi_8(a)=-chi_8(-a)`;
- otherwise zero.

For `chi_{-8}` modulo 8:

- `8|c`, `a` odd: `kappa_{-8}=chi_{-8}(-a)`;
- `c=4 mod8`, `a` odd: `kappa_{-8}=chi_{-8}(a)=-chi_{-8}(-a)`;
- otherwise zero.

Therefore the collar 2-primary phase is uniformly

\[
-\chi_2(-a).
\]

Odd conductor primes contribute `chi_p(-a)`. CRT yields the full pointwise identity

\[
\chi(c-an)=-\chi(-a)\chi(n)
\]

for every integer `n` on the collar. Nonunit layers vanish on both sides.

This is the exact extra sign missing from the fully aligned branch.

## T05 — odd conductor-prime physical support

For an odd `p|d`, set

\[
C_p=v_p(C),\quad b_p=v_p(B),\quad
\varepsilon_p=v_p(u)\in\{0,1\},\quad t_p=b_p+\varepsilon_p.
\]

Since `p|c`, one has `v_p(g)=t_p`; squarefree `g` and `p|c` are exactly

\[
t_p\le1,
\qquad t_p\le C_p-1.
\]

Consequences:

- `b_p>=2`: empty;
- `b_p=1`: only `p∤u`, requiring `C_p>=2`;
- `b_p=0,C_p=1`: only `p∤u`;
- `b_p=0,C_p>=2`: both local `u` choices may survive.

On every surviving row `p∤a` and the local same-character coefficient is unit magnitude `chi_p(-a)`. Hence the collar introduces no odd-prime attenuation.

## T06 — exact 2-adic physical support with `g`, signs, and material tau

Write

\[
b=v_2(B),\quad C_2=v_2(C),\quad
\varepsilon=v_2(u)\in\{0,1\},\quad t=b+\varepsilon.
\]

On the collar, `v2(c)=nu-1`. Because `c` is even, `v2(g)=t`; squarefree `g` gives `t<=1`. Thus

\[
C_2-t=\nu-1,
\qquad t=b+\varepsilon\le1.
\]

This leaves exactly three rows:

1. `b=0,C_2=nu-1,epsilon=0,g_2=0`;
2. `b=0,C_2=nu,epsilon=1,g_2=1`;
3. `b=1,C_2=nu,epsilon=0,g_2=1`.

All other rows are empty.

The collar phase relative to `chi(-a)` is `-1`. Including local `mu(u)mu(g)`, `g^{-i tau}`, and the `h^{-s}` factor in the later outer Dirichlet series gives the three exact normalized factors

\[
-1,
\qquad -2^{-s-i\tau},
\qquad +2^{-i\tau},
\]

respectively.

For conductor 4, `nu=2`, so `v2(C)` must be 1 or 2. For conductor 8, `nu=3`, so `v2(C)` must be 2 or 3.

This is the complete local support table required by G621.

## T07 — exact `h-v` decomposition and why even `u` is not a character-zero problem

For squarefree `u`, split

\[
u=hv,
\qquad h\mid\operatorname{rad}(C),
\qquad (v,C)=1.
\]

Then

\[
g=(Bu,C)=(Bh,C)=g_h,
\]

so the collar condition and squarefree-`g` support depend only on finite `h`. Also

\[
a=(Bh/g_h)v.
\]

On the collar every conductor prime divides `2C`, hence `(v,q0)=1`. Therefore

\[
-\chi(-a)=-\chi(-Bh/g_h)\chi(v).
\]

The full bare outer coefficient becomes

\[
\left[-\mu(h)\mu(g_h)g_h^{-i\tau}\chi(-Bh/g_h)\right]
\mu(v)\chi(v).
\]

This resolves a potential 2-adic trap: some collar rows force `u` even, for which `chi(u)=0`. One must **not** write the moving outer direction as `mu(u)chi(u)`. The factor 2 belongs to target-sharing `h` and simultaneously to `g_h`; it cancels from the primitive slope. The actual moving variable is odd `v`, and its exact direction is `mu(v)chi(v)`.

## T08 — exact collar `E/L` reassembly

Define the finite collar support

\[
\mathcal H_2
=\{h\mid\operatorname{rad}(C):
\mu^2(g_h)=1,
q_0/(q_0,C/g_h)=2\}.
\]

For

\[
A_{2,\tau}(h)
=-\mu(h)\mu(g_h)g_h^{-i\tau}\chi(-Bh/g_h),
\]

the bare outer series is

\[
F_{2,\tau}(s)
=\sum_{h\in\mathcal H_2}A_{2,\tau}(h)h^{-s}
\sum_{(v,C)=1}\mu(v)\chi(v)v^{-s}.
\]

The second factor is

\[
\frac1{L(s,\chi)}
\prod_{p|C}(1-\chi(p)p^{-s})^{-1}.
\]

Hence

\[
F_{2,\tau}(s)=E_2(s)/L(s,\chi).
\]

The proof is exact for `Re(s)>1` and then identifies the meromorphic continuation through the known `L`-factor.

## T09 — nonvanishing of the finite target factor

The finite `h` support is primewise. At `p=2`, the collar support contains exactly one local exponent for fixed `(B,C)`, hence a single nonzero monomial.

At every other target prime the allowed squarefree exponent set is a nonempty subset of `{0,1}`. After a common scalar is removed, each allowed local coefficient is a product of Möbius signs, character phases, and `p^{-i tau}`, hence has modulus one.

Thus a two-term local factor has the form

\[
A_0+A_1p^{-s},
\qquad |A_0|=|A_1|=1.
\]

At real `sigma>0`,

\[
|A_0+A_1p^{-\sigma}|\ge1-p^{-\sigma}>0.
\]

The removed Euler factors `1-chi(p)p^{-sigma}` are also nonzero. Therefore for every nonempty collar support and real material `tau`,

\[
E_2(\beta_0)\ne0.
\]

The KMT simple-zero input gives the nonzero residue

\[
E_2(\beta_0)/L'(\beta_0,\chi).
\]

No uniform lower bound in varying target `C` was claimed.

## T10 — aligned/collar recombination test

A genuine possibility was that the repaired collar might be precisely the missing local term needed to cancel Route282/G613 after both coherent branches are summed.

The only fixed `(B,C)` 2-adic boundary where one `u` parity is aligned and the other is collar is

\[
v_2(B)=0,
\qquad v_2(C)=\nu.
\]

Then:

- odd `u`: aligned local factor `+1`;
- even `u`: collar local factor `-2^{-s-i tau}`.

So the exact combined bare 2-factor is

\[
1-2^{-s-i\tau}.
\]

At `s=beta0>0`,

\[
|1-2^{-\beta_0-i\tau}|
\ge1-2^{-\beta_0}>0.
\]

Therefore there is no local arithmetic cancellation between the aligned and collar bare outer poles.

Important guardrail: this does **not** prove that the complete physical localized H4 mains cannot cancel after all weights and parent-route terms are restored. It proves only that the 2-adic arithmetic coefficient does not force such cancellation.

## T11 — clean collar witnesses

Two literal witnesses were isolated.

1. `q0=4,B=1,C=2`: collar forces odd `u`, `g=1`, and the bare series is exactly
   \[
   1/L(s,\chi_{-4}).
   \]
2. `q0=8,B=1,C=4`: collar forces odd `u`, `g=1`; the bare series is `-1/L(s,chi_8)` for `chi_8` and `+1/L(s,chi_{-8})` for `chi_{-8}`.

Hence the collar cannot be globally deletable by a subtle target-sharing Möbius identity.

## T12 — finite diagnostic checker

Created under the child-owned directory:

- `checker.py`;
- `checker.txt`.

The dependency-free checker verifies:

- all conductor-4/8 collar character values;
- pointwise eigen-identities on complete residue systems;
- the exact six valuation rows across `nu=2,3`;
- 25,468 direct nonzero-`tau` `h-v` factorization cases;
- representative nonvanishing of `1-2^{-beta-i tau}` for positive `beta`.

Final output:

```text
LOCAL_COLLAR_CHARACTER_CASES 10
VALUATION_SUPPORT_ROWS 6
HV_FACTORIZATION_CASES 25468
BOUNDARY_NONVANISH_CASES 12
ALL_G621_DIAGNOSTICS_PASSED
```

This is diagnostic only.

## T13 — exact weakest successor theorem

Let `J^(2)_{tau,h}(v;C)` be the complete physical double-residue density after the projector and long-`n` exceptional poles have been extracted, retaining:

- `q0/phi(q0)`;
- `-L'(beta0-2itau,chi)/L'(beta0,chi)`;
- `(M,g_h)=1` and unit masks;
- exact ratio/factor localizers;
- endpoints;
- exterior logarithmic amplitudes and finite residue factors.

Then the collar has the exact theorem-facing shape

\[
\sum_{h\in H_2}A_{2,\tau}(h)
\sum_{v\asymp X/h,(v,C)=1}
\mu(v)\chi(v)J^{(2)}_{\tau,h}(v;C).
\]

A sufficient next theorem must be exceptional-main aware:

1. extract the additional `v`-exceptional main forced by the new outer `E_2/L` pole;
2. prove arbitrary-log cancellation for the centered remainder;
3. keep the exact `1-2^{-s-i tau}` aligned/collar boundary factor when branches are combined;
4. then show the complete explicit coherent main cancels physically or is within the H4 error budget;
5. control the nonexceptional remainder at the same scale.

A theorem for `r_g=1` alone is now insufficient.

## T14 — claim ledger

New exact/proved claims:

- collar phase is `-chi(-a)`;
- complete conductor-4/8 table;
- exact odd and 2-adic valuation support;
- exact physical `h-v` factorization retaining `mu(u)mu(g)g^{-i tau}`;
- collar bare outer series is `E_2/L`;
- `E_2(beta0) != 0` on nonempty support;
- aligned/collar bare boundary factor is `1-2^{-s-i tau}` and is nonzero at `beta0`;
- explicit collar empty-row deletions.

Literature input:

- published KMT simple real exceptional zero / one exceptional character organization.

Open:

- complete weighted outer exceptional-main theorem;
- complete physical third-pole asymptotic;
- whole H4 closure;
- Goldbach.

## T15 — provenance hashes before freeze

- `tasks/G621.md`: `CAC255D95A219EC8C5A70E8AC920E6AD92559FE1F48AE4C97FF85AE8D4DF4E03`
- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- Route279: `6F1A88DFAF51DF7E77E266726D46306A42236DD3F77BA430709CF36A7E1277DC`
- Route282: `EEE8212466D6E7E68E3CB9DDFA38054A5D95D7D86861D5D721B5378E0A84729F`
- G613 RESULT: `7BEA6A0E6A1A9E202A3FE1CC8FE24750075AFA3316D916B9001B9D3B8ECD46BD`
- G610 RESULT: `BC52EBC223A2EDCD82AA35C2A2E1FA352235FE2D37342B2AC566CAE41A5C7FC8`
- KMT source archive: `FD7F866A7A9FEB16A2341FBB62B66E1272CAE6401A3B8AAD963CFECC026CC7B6`
- local Guo v3 archive: `9DBF542383507343814ACDA2B4DCCB19D81CF6EA77F58C54A5767E807F843EB3` (not needed positively for the new lemma)

No Lean/lake command was run. No push was performed. No shared synthesis file was modified.

## T16 — freeze / validation record before durable completion

Final pre-completion checks:

- `RESULT.md` frozen read-only;
- final `RESULT.md` SHA-256: `6bcb86034bca53102ed878c92ec4fff713f580fd463bbfeaed76c5adc082a9c1`;
- `RESULT.sha256` written under `outputs/G621/`;
- secret scan over `outputs/G621/**`: no findings;
- scoped Git validation: all G621-created research artifacts are under `outputs/G621/`;
- diagnostic checker still reports `ALL_G621_DIAGNOSTICS_PASSED`.

Durable completion result:

- child: `goldbach-g621-260831`;
- durable status: `completed`;
- legacy state: `COMPLETED`;
- protocol revision: `1`;
- completion ref: `sha256:6bcb86034bca53102ed878c92ec4fff713f580fd463bbfeaed76c5adc082a9c1:outputs/G621/RESULT.md`.

Operational note: the first `child-complete` invocation used a PowerShell double-quoted string containing `$h:`; PowerShell interpreted that token as a scoped-variable expression and LWS initially persisted the malformed ref `sha256:/G621/RESULT.md`, although the task status and frozen RESULT hash were already correct. The mistake was detected immediately. No research file or browser state was changed. The single G621 `worker_protocol_tasks.completion_ref` field and its sole `task_completed` event ref were atomically corrected from that exact malformed value to the verified hash-bearing ref, protocol state was reloaded successfully, and `child-complete` was then rerun idempotently with a literal single-quoted correct ref. It returned `durable_task_status=completed` with the exact completion ref above.
