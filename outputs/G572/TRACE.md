# G572 TRACE — independent source audit of G567 centered ratio-Mellin deletion

Date: 2026-08-31
Durable child: `goldbach-g572-260830`
Logical session: `s_60da6e6619222a4a0c74ddf3`

## T00 — durable session and registration repair

Started a new Local Shell MCP logical session in Goal mode before substantive work.

The first official bind

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g572-260830 --session-id s_60da6e6619222a4a0c74ddf3
```

returned

```text
unknown child dispatch: goldbach-g572-260830
```

Read-only registry inspection showed G572 was completely absent from `tasks`, `worker_protocol_tasks`, and `child_dispatches`; this was not a stale partial registration.

I therefore used the official LWS interface

```text
python -m lws child-create goldbach-main-260828 ... --child-task-id goldbach-g572-260830 --prompt-file tasks/G572.md --json
```

with no browser spawn and no prompt replay. It created dispatch

`dispatch_7788332815164c56`.

The official bind was then repeated and succeeded:

```text
goldbach-g572-260830 session=s_60da6e6619222a4a0c74ddf3
```

All persistent project writes are confined to `outputs/G572`. No Lean/lake command was run. No push was performed.

---

## T01 — task, protocol, hashes and blindness rule

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G572.md`, SHA-256
  `ea418cf827d86cb7dec566877e2393f29c923ebee627e47c4192508844933c78`.

G572 requires an **independent source-first audit** of G567. In particular, no G567 formula may be relied on before independently deriving the twisted coprime projector Dirichlet series and ordinary principal pole, and a provisional must be frozen before opening `outputs/G567/RESULT.md` or `TRACE.md`.

Required project ancestry:

- `outputs/G552/RESULT.md`, SHA-256
  `405ea4596ce9363829ee95174c141d8b79cbe2bca9d0fd152a8154d0553a5194`;
- `synthesis/PARENT_ROUTE_232_H4_I30_wave20_frontier.md`, SHA-256
  `7935b5e43c2794826e0031db16f7db46cc82f8113fbf9d220e8731b197248dda`;
- `synthesis/PARENT_ROUTE_240_wave21_maintained_live_frontier.md`, SHA-256
  `9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556`.

Before the blindness fence was lifted, `outputs/G567` was only listed to confirm that its RESULT/TRACE existed; their content was not opened.

---

## T02 — source-first H4 interface from G552 and ancestry

G552 gives

\[
\mathcal P_q^{(\tau)}(m)
=\sum_{kE=m,(k,q)=1}\mu(E)\log k(k/E)^{i\tau}
\]

and for `q=1`

\[
\sum_m\mathcal P_1^{(\tau)}(m)m^{-s}
=-\zeta'(s-i\tau)/\zeta(s+i\tau).
\]

The heavy H4 geometry has

\[
q=Bu,\qquad m=C-Bun,\qquad (q,m)=(Bu,C),
\]

with actual H4 `B,X=N^{o(1)}` and macroscopic `Y`, `BXY~C`. G552 and Routes232/240 keep the exceptional-character main explicit and identify ratio-Mellin stability as the component theorem deficit.

Route208 was later read as a geometry cross-check, SHA-256
`07d81b8b6acae6b7bf98a1b4b9cb21e40cddf41a811eda33de1a9bf500e4cf7b`, confirming actual H4 `X=N^{o(1)}` and the live macroscopic-Y regime.

---

## T03 — primary zero-free/Perron source before unblinding

Before reading G567, directly read

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

SHA-256

`9b9a204484ea053eac27eca53ff515075fb6c48bf29f7550711cfb2983f8ee4f`,

especially source lines 231--365.

The proof:

1. factors a coefficient series through `zeta(1+s)^(-1)`;
2. uses finite Perron on `sigma0=1/log R`;
3. shifts into the classical de la Vallée Poussin zero-free region;
4. bounds `1/zeta` and `zeta'/zeta` there;
5. chooses `T=exp(c sqrt(log R))`;
6. obtains an error of exponential size `exp(-c sqrt(log R))` up to harmless factors.

This is enough to derive the standard Mertens estimate needed in the provisional source-first argument.

---

## T04 — independent exact Dirichlet series

Set

\[
F_q(z)=\prod_{p|q}(1-p^{-z}),
\qquad A_q(z)=\zeta(z)F_q(z).
\]

For `Re s>1`, direct separation gives

\[
D_q(s,\tau)
=-A_q'(s-i\tau)/\zeta(s+i\tau).
\]

The global local factor at the pole is

\[
F_q(1)=\phi(q)/q.
\]

No squarefree hypothesis on `q` occurs.

---

## T05 — independent coefficientwise correction and endpoint

Using

\[
1_{(k,q)=1}=\sum_{r|(k,q)}\mu(r),
\]

and defining

\[
H_\tau(M)=\sum_{ab=M}\mu(b)(a/b)^{i\tau},
\]

I derived

\[
\mathcal P_q^{(\tau)}(m)
=\sum_{r|(q,m)}\mu(r)r^{i\tau}
[\mathcal P_1^{(\tau)}(m/r)+(\log r)H_\tau(m/r)].
\]

At `tau=0`, `H_0=epsilon` and `P_1^(0)=Lambda`, hence

\[
\mathcal P_q^{(0)}(m)
=\sum_{r|(q,m)}\mu(r)\Lambda(m/r)
+1_{m|q}\mu(m)\log m.
\]

A transient finite diagnostic checked the complex coefficient identity for `q<=15`, `m<80`, four twists with maximum error `1.2e-14`, and the zero-twist identity to `7e-16`. No checker file was retained.

---

## T06 — independent nonzero-tau pole and tau=0 collision

For `tau!=0`, put `s_tau=1+i tau`, `w=s-s_tau`. Since

\[
A_q(1+w)=F_q(1)/w+C_q+O(w),
\]

one has

\[
-A_q'(1+w)=F_q(1)/w^2+O(1)
\]

with no simple-pole term in the numerator derivative.

Thus

\[
D_q(s,\tau)
=\frac{F_q(1)a_\tau}{w^2}
+\frac{F_q(1)b_\tau}{w}+O(1),
\]

where

\[
a_\tau=1/\zeta(1+2i\tau),
\qquad
b_\tau=(1/\zeta)'(1+2i\tau).
\]

At `tau=0`, the pole becomes simple with residue `F_q(1)`.

Using `1/zeta(1+z)=z-gamma z^2+O(z^3)`,

\[
a_\tau=2i\tau+O(\tau^2),
\qquad b_\tau=1+O(\tau),
\]

so the local density

\[
p_\tau(x)=x^{i\tau}(a_\tau\log x+b_\tau)
\]

satisfies `p_0=1` in the Mellin-residue sense.

---

## T07 — independent ordinary-principal deletion before G567

For fixed `u`, the H4 principal kernel is smooth in `n` because

\[
m=C-Bun\asymp C,
\qquad BuY/C\asymp1.
\]

For `|tau|<=log^D N`, reciprocal-zeta factors and a fixed number of derivatives are polylogarithmic, while each normalized `n` derivative costs only another fixed polylogarithm.

The classical Mertens estimate

\[
M(t)\ll t e^{-c\sqrt{\log t}}
\]

then gives by partial summation, uniformly in fixed `u`, arbitrary `log^{-A}` cancellation against the surviving `mu(n)` on macroscopic `Y`. The q dependence is frozen on each n-fiber, so no derivative in `u` is required; summing u absolutely costs only its physical X.

This led to the source-first provisional conclusion that the ordinary principal contribution is harmless, but the full centered fixed-target correlation and exceptional main remain open.

---

## T08 — blindness fence frozen

Wrote

`outputs/G572/SOURCE_PROVISIONAL.md`

before opening any G567 RESULT/TRACE.

Frozen SHA-256:

`7cd19071def7fa9419409c8f5081b0ee5566128287865393a7d6d1f73a7540e1`.

The file was set read-only. Only after this freeze did G572 open G567.

---

## T09 — G567 unblinding and exact agreement

After the fence, read:

- `outputs/G567/RESULT.md`, SHA-256
  `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`;
- `outputs/G567/TRACE.md`, SHA-256
  `73ee94260fc180d7517bd7963c0b39dda125307daad3b69ec4b92690c38cb8a2`.

The independent G572 formulas agree exactly with G567 on:

- the general-q series `-A_q'(s-i tau)/zeta(s+i tau)`;
- the coefficientwise divisor correction;
- the tau=0 endpoint atom;
- the double nonzero-tau pole;
- `a_tau=1/zeta(1+2i tau)`;
- `b_tau=(1/zeta)'(1+2i tau)`;
- the removable tau=0 collision;
- the outer-Mobius Mertens strategy;
- the need to retain an explicit exceptional-character main.

The post-fence comparison therefore independently corroborates the main G567 calculations rather than supplying them.

---

## T10 — direct audit of G567's actual primary source

G567 disclosed its exact Mertens/reciprocal-zeta source:

`outputs/G357/sources/lee_leong_2208.06141v4.pdf`

SHA-256

`5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`.

Direct read-only `pdftotext` inspection verified:

- Theorem 1.1: for `x>=x0>=e^363.11`, computable positive constants give
  \[
  |M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x});
  \]
- Corollary 3.2: explicit `1/zeta(sigma+it)` bounds in a Korobov--Vinogradov zero-free region and in particular a `(log t)^(2/3)(log log t)^(1/4)`-type bound on `sigma=1` for sufficiently large t.

This source is adequate for G567's qualitative use. A Cauchy disk inside the zero-free neighborhood adds only polylogarithmic cost for a fixed derivative, and tiny tau is handled by analyticity of `1/zeta` at its simple zero at 1.

---

## T11 — new post-unblinding hostile observation: global versus fixed-gcd center

G567 defines the global polar density

\[
Pi^{global}_{q,\tau}(m)=\phi(q)/q\,p_\tau(m).
\]

This is correct for the global Dirichlet series, but actual H4 fixes

\[
g=(q,m)=(Bu,C).
\]

The auxiliary `H_tau` has Dirichlet series

\[
zeta(s-i tau)/zeta(s+i tau),
\]

and therefore ordinary local density

\[
a_\tau x^{i\tau}
\]

for tau nonzero, continuously zero at tau=0.

Insert both principal pieces into the coefficientwise divisor identity. For every `r|g`,

\[
r^{i\tau}[p_\tau(m/r)+\log r\,a_\tau(m/r)^{i\tau}]
=p_\tau(m).
\]

Hence

\[
Pi^{(g)}_{q,\tau}(m)
=p_\tau(m)\sum_{r|g}\mu(r)
=1_{g=1}p_\tau(m).
\]

This is the precision repair.

A transient algebraic diagnostic with arbitrary complex a,b, twists `0,0.13,1.1`, and `1<=g<=30` confirmed the identity numerically; the proof is exact.

The global factor `phi(q)/q` is recovered by averaging the indicator `(m,q)=1` over all integers m, so there is no conflict with the Laurent calculation.

---

## T12 — why G567's positive deletion survives the repair

The exact physical center is

\[
1_{(Bu,C)=1}p_\tau(C-Bun),
\]

whereas G567 subtracts

\[
\phi(Bu)/(Bu)p_\tau(C-Bun).
\]

Their difference is

\[
[1_{(Bu,C)=1}-\phi(Bu)/(Bu)]p_\tau(C-Bun).
\]

For fixed u, the bracket is bounded and independent of n. The same derivative/variation ledger and Lee--Leong Mertens bound therefore make its sum against mu(n) arbitrary-log negligible, uniformly in the material twist range. Summing u costs X.

Thus G567's global-centered and the exact fixed-gcd-centered theorem targets are equivalent after the physical outer Möbius sum. The repair is conceptual/coefficientwise, not a loss of the aggregate positive theorem.

At tau=0 on the clean gcd layer, the exact Dirichlet-pole center is `Lambda(C-Bun)-1`, while G567 writes `Lambda(C-Bun)-phi(Bu)/(Bu)`. Their difference is a smooth constant in n and is again Mertens-negligible. No prime-AP asymptotic is claimed by this observation.

---

## T13 — exceptional-character audit

G567's character transform

\[
-A_{q,chi}'(s-i tau)/L(s+i tau,chi)
\]

has a possible exceptional pole at

\[
s=beta_chi-i tau
\]

with residue

\[
-A_{q,chi}'(beta_chi-2i tau)/L'(beta_chi,chi).
\]

The algebra is correct. This pole is distinct from the ordinary zeta pole, so neither global nor fixed-gcd ordinary centering can erase it.

The inherited G552/Route232 aligned bad branch remains binding; no sum over mu(u) or mu(n) is asserted to cancel the exceptional main without a separate theorem.

---

## T14 — final mathematical verdict

G572 classification:

- exact G567 Dirichlet series: PASS;
- exact divisor/nonunit correction: PASS;
- tau=0 endpoint: PASS;
- nonzero-tau pole order: PASS;
- a_tau,b_tau: PASS;
- tau->0 collision: PASS with a wording guardrail against false mesoscopic uniform closeness;
- Lee--Leong source and Mertens deletion: PASS;
- derivative/variation and q=Bu dependence: PASS;
- global `phi(q)/q p_tau` as global pole density: PASS;
- same formula as exact fixed-H4-gcd coefficientwise center: REPAIR;
- exact fixed-gcd center: `1_(Bu,C)=1 p_tau`;
- G567 aggregate principal-density deletion: PASS after repair;
- exceptional main retained: PASS;
- centered fixed-target theorem: OPEN;
- whole H4: OPEN;
- Goldbach: OPEN.

---

## T15 — output/freeze ledger

Task-owned intended final artifacts are:

- `SOURCE_PROVISIONAL.md` — frozen pre-G567 blindness artifact;
- `RESULT.md` — final audit;
- `RESULT.sha256` — required frozen-result sidecar;
- `TRACE.md` — this trace.

`SOURCE_PROVISIONAL.md` is already read-only and will not be edited.

Pre-freeze validation then passed:

- exact pre-freeze file set: `RESULT.md`, `SOURCE_PROVISIONAL.md`, `TRACE.md`;
- `SOURCE_PROVISIONAL.md` confirmed read-only;
- strict UTF-8 decode passed for all three files, with no U+FFFD;
- `git diff --check -- outputs/G572` passed;
- secret scan on `outputs/G572/**` found no findings.

`RESULT.md` was then frozen read-only with SHA-256

`cac2ce76dbd141fe9f58ba4b7da6e13c27613034860ce773607fd25db1458ceb`.

The required sidecar `RESULT.sha256` was created with exactly that digest and `RESULT.md` filename.

Official durable completion succeeded:

```json
{
  "child_task_id": "goldbach-g572-260830",
  "durable_task_status": "completed",
  "completion_ref": "outputs/G572/RESULT.md#sha256=CAC2CE76DBD141FE9F58BA4B7DA6E13C27613034860CE773607FD25DB1458CEB",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

Final post-completion integrity check passed:

- exact final file set: `RESULT.md`, `RESULT.sha256`, `SOURCE_PROVISIONAL.md`, `TRACE.md`;
- `RESULT.md` SHA-256 unchanged at `cac2ce76dbd141fe9f58ba4b7da6e13c27613034860ce773607fd25db1458ceb`;
- `RESULT.sha256` content matches the frozen RESULT digest exactly;
- both `RESULT.md` and `SOURCE_PROVISIONAL.md` remain read-only;
- strict UTF-8 decode passed for every final artifact;
- `git diff --check -- outputs/G572` passed;
- final secret scan found no findings.

No Lean/lake was run and no push was performed. Goldbach remains OPEN.
