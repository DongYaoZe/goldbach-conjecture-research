# G535 TRACE — blind duplicate of G517 nonprimitive-lift proper-projector reassembly

Date: 2026-08-31  
Durable child: `goldbach-g535-260831`  
Logical session: `s_b1147e762235ab069dc386e3`  
Session run: `r_837d41ab443b24073c52c894`

## T00 — task, durable session, Goal plan, write isolation

The G535 task packet was UTF-8-with-BOM and contained a reader-visible binary/control-byte issue; it was decoded read-only without modifying the task file.

The controlling task requires a **blind duplicate** of G517: before freezing `PROVISIONAL.md`, G535 must not read G517 RESULT/TRACE, Route225, Route227, or any G517-derived synthesis. It must begin from Route206 and exact primitive-character/Gauss projector identities, derive the conductor-lift reassembly independently, freeze the provisional result read-only, and only then unblind and compare.

Started a new Local Shell MCP logical session in Goal mode:

- session: `s_b1147e762235ab069dc386e3`;
- run: `r_837d41ab443b24073c52c894`.

Bound the durable child from the LWS repository using

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g535-260831 --session-id s_b1147e762235ab069dc386e3
```

which returned

```text
goldbach-g535-260831 session=s_b1147e762235ab069dc386e3
```

All G535-owned writes are restricted to `outputs/G535/`. No Lean/lake command was run. No push, reset, rebase, clean, or shared synthesis edit was performed.

## T01 — blindness-safe inputs

Before the provisional freeze, read only:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G535.md`;
- Route206, `PARENT_ROUTE_206_M2_polylog_lift_compression.md`, SHA-256 `3C015CC956E009B8CB7852CC600FF182B1CF0B99812C08384E75121709F40FC1`;
- Route201, `PARENT_ROUTE_201_certified_M2_primitive_divisor_projector.md`, SHA-256 `D7FF913E9E1E32B2463BE5E775F2EACF7EF09C2A0FD093892D054579A579F404`;
- Route204, `PARENT_ROUTE_204_certified_M2_Gauss_rootnumber_reassembly_nogo.md`, SHA-256 `72F6814C81327637C814EF99CD08C1E275A396E436037A1259D184A896F31F0F`;
- Route190, `PARENT_ROUTE_190_M2_joint_Gauss_character_critical_target.md`, SHA-256 `92BC30A96972EC5575F51A46C63479C87DCF5A3E2738A8C2659B30981AA28707`.

The filename search showed Route225 exists, but its contents were **not** opened until after the provisional freeze. G517 files were likewise not opened. This preserved the blindness fence.

## T02 — exact induced-character/Gauss lift algebra, derived blind

Let the physical squarefree modulus be
\[
q=rs,
\]
with exact primitive conductor `r` and lift `s`, and retain `(AB,q)=1`. Define
\[
\mathcal K_{q,s}(A,B)
:=
\frac{\mu(q)}{\phi(q)}
\sum_{\substack{\chi\bmod q\\\operatorname{cond}(\chi)=q/s}}
\tau_q(\chi)\chi(A)\overline{\chi(B)}.
\]

For the character modulo `q` induced by primitive `chi^* mod r`, squarefreeness gives `(r,s)=1` and the standard exact Gauss formula
\[
\tau_q(\chi)=\mu(s)\chi^*(s)\tau_r(\chi^*).
\]
Using `mu(q)=mu(r)mu(s)` and `phi(q)=phi(r)phi(s)` yields
\[
\mathcal K_{q,s}
=
\frac{\mu(r)}{\phi(s)}
\frac1{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(sA)\overline{\chi^*(B)}.
\]

Route201/204's exact primitive Gauss projector identity is
\[
\frac1{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(X)\overline{\chi^*(Y)}
=
\sum_{m\mid r}\frac1{\phi(m)}e_{r/m}(Y\overline{mX}).
\]

Putting `X=sA`, `Y=B`, then setting `n=sm`, gives independently
\[
\boxed{
\mathcal K_{q,s}(A,B)
=
\sum_{\substack{n\mid q\\s\mid n}}
\frac{\mu(q/n)\mu(n/s)}{\phi(n)}
 e_{q/n}(B\overline{nA}).
}
\tag{T02.1}
\]

No positive moment, Cauchy, or analytic estimate is involved.

## T03 — all-lift reassembly and the physical face

Sum (T02.1) over all `s|q`:
\[
\sum_{s\mid q}\mathcal K_{q,s}
=
\sum_{n\mid q}
\frac{\mu(q/n)}{\phi(n)}
\left(\sum_{s\mid n}\mu(n/s)\right)
 e_{q/n}(B\overline{nA}).
\]
The divisor sum is `(1*mu)(n)=1_{n=1}`, hence
\[
\boxed{
\sum_{s\mid q}\mathcal K_{q,s}(A,B)
=\mu(q)e_q(B\bar A).
}
\tag{T03.1}
\]

Thus the full conductor decomposition followed by full linear reassembly is the identity map on the original signed physical reciprocal kernel.

## T04 — nonprimitive lifts = negative proper projector

At `s=1`, (T02.1) is the complete primitive divisor projector
\[
\mathcal K_{q,1}(A,B)
=
\sum_{n\mid q}
\frac{\mu(q/n)\mu(n)}{\phi(n)}
 e_{q/n}(B\overline{nA}).
\]
Its `n=1` face is the original physical reciprocal kernel.

Subtracting this from (T03.1) gives
\[
\boxed{
\sum_{\substack{s\mid q\\s>1}}
\mathcal K_{q,s}(A,B)
=
-
\sum_{\substack{n\mid q\\n>1}}
\frac{\mu(q/n)\mu(n)}{\phi(n)}
 e_{q/n}(B\overline{nA}).
}
\tag{T04.1}
\]

Blind verdict:

- all nonprimitive lifts equal the negative proper primitive-projector correction;
- the nonprimitive aggregate contains **no `n=1` / `m=1` face**;
- but the complete all-lift reassembly leaves precisely the physical `m=1` face.

This scope distinction became the central wording guardrail.

## T05 — truncated lift divisor transform

For a hard cutoff `S>=1`, blind derivation gives
\[
\boxed{
\sum_{\substack{s\mid q\\s\le S}}\mathcal K_{q,s}
=
\sum_{n\mid q}
\frac{\mu(q/n)}{\phi(n)}
\kappa_S(n)
 e_{q/n}(B\overline{nA}),
}
\]
where
\[
\boxed{
\kappa_S(n)
=
\sum_{\substack{s\mid n\\s\le S}}
\mu(n/s).
}
\]

Consequences:

- `kappa_S(1)=1`;
- for every `1<n<=S`, `kappa_S(n)=0`;
- for `n>1`, `kappa_S(n)=-sum_{s|n,s>S}mu(n/s)`.

Therefore the truncation kills every proper face whose complete divisor lattice has already entered the lift set. It does **not** give monotone facewise damping: a deeper face can disappear/reappear as the cutoff crosses proper divisors before the last divisor is included.

## T06 — conductor-one/principal lift

The extreme lift `s=q`, conductor `r=1`, contributes exactly
\[
\mathcal K_{q,q}=1/\phi(q).
\]
Although small, it is algebraically essential to the full Möbius inversion. Dropping the conductor-one/principal component before exact reassembly prevents complete cancellation of the deepest proper projector face.

## T07 — fixed lift `q=3p,s=3`

For prime `p>3`, `q=3p`, `s=3`, `r=p`, formula (T02.1) has exactly two terms and gives
\[
\boxed{
\mathcal K_{3p,3}(A,B)
=-\frac12e_p(B\overline{3A})
-\frac1{2(p-1)}.
}
\tag{T07.1}
\]

It exactly cancels the primitive proper faces corresponding to `n=3` and `n=3p`.

Moreover
\[
|\mathcal K_{3p,3}|
\ge\frac12-\frac1{2(p-1)}\to\frac12.
\]
So fixed-lift coefficient size does not tend to zero.

The conductor-`p` primitive characters induced to modulus `3p` occupy relative rank
\[
(p-2)/(2(p-1))\to1/2,
\]
so the fixed-lift projector is not a low-rank perturbation either.

## T08 — independent finite character enumeration

Before unblinding, ran a dependency-free Python finite check that explicitly enumerated Dirichlet characters for the squarefree moduli

```text
q = 15, 21, 35
```

with coprime test pairs `(A,B)`. The following identities were verified to numerical errors below `10^-15`:

1. all conductor lifts sum to `mu(q)e_q(B bar A)`;
2. every individual lift agrees with (T02.1);
3. the nonprimitive sum equals minus the proper primitive projector;
4. primitive plus nonprimitive leaves the physical `m=1` face.

The check is a finite sign/orientation sanity test, not the proof. No checker artifact was retained in the G535 output directory.

## T09 — mandatory PROVISIONAL freeze

Before reading any G517 or G517-derived material, wrote

`outputs/G535/PROVISIONAL.md`

containing the full blind derivation and verdict. It was then set read-only.

Frozen SHA-256:

```text
45094C054A4BDC86828BE041970C85C4B7E63F1CF94B0C792B770CB7D176FD2C
```

`PROVISIONAL.md` was not modified after this point.

## T10 — unblinding and comparison

Only after T09 read:

- G517 RESULT, SHA-256 `7BD1DEFF406D08178A7C05E2CA2E05E0E2C15A023B3A2AA07BC14636200DC331`;
- G517 TRACE, SHA-256 `70BD5EDD3755A12AA1F81C58DC46995E7620C7A4EBB2DB69D80B03CBB5BB656D`;
- Route225, SHA-256 `971EDAED58C2C0F6637CD5D6500F9B44E090A73644613CE5E50680AB3A52276B`;
- Route227, SHA-256 `B8145E8AF40285A6627656046E1F2051ADC7CCB47B14036446A227EAD4C43500`.

G517's weighted transform is
\[
\mathcal L_\omega(q;a,b)
=
\mu(q)\sum_{m\mid q}
\frac{\widehat\omega(m)}{\phi(m)}
 e_{q/m}(b\overline{ma}),
\]
where
\[
\widehat\omega(m)=\sum_{s\mid m}\omega(s)\mu(s).
\]

This is algebraically identical to the blind G535 formula: on squarefree `m`,
\[
\mu(m/s)=\mu(m)\mu(s),
\qquad
\mu(q/m)\mu(m)=\mu(q).
\]

All specializations and the `q=3p,s=3` fixed-lift test match exactly.

## T11 — wording clarification after comparison

G517/Route225 state that the `m=1` physical face “cancels exactly from the nonprimitive-lift target.” G535 confirms this.

The statement must remain scoped:

```text
nonprimitive s>1 aggregate: m=1 coefficient = 0;
complete all-lift aggregate: only m=1 physical face survives.
```

There is no mathematical contradiction; the two statements refer to different reassembled families.

G535 therefore returns **PASS with scope clarification**, not a correction of G517's mathematics.

## T12 — relation of the two truncated selectors

G517 uses, for the nonprimitive hard cutoff `1<s<=Y`,
\[
M_Y(m)=\sum_{d\mid m,d\le Y}\mu(d),
\qquad
\Lambda_Y(m)=1-M_Y(m),
\]
and obtains
\[
\mathcal L_{1<s\le Y}
=-\mu(q)\sum_{m\mid q,m>1}
\frac{\Lambda_Y(m)}{\phi(m)}e_{q/m}(b\overline{ma}).
\]

G535's blind `kappa_S` formula includes the primitive `s=1` term. After subtracting that primitive term, the two selectors agree exactly. Thus the apparent sign/normalization difference is only a choice of whether the primitive lift is included in the truncation.

## T13 — Route206 tail and the actual residual theorem

Route206 proves arbitrary-log negligibility of the large-lift tail `s>Y` for sufficiently large fixed polylogarithmic `Y=(log N)^{B(A)}` at each requested accuracy.

Combining that certified tail with (T04.1) gives
\[
\mathfrak G_{1<s\le Y}
=-\mathfrak C_{proper}+O_A(Q^2H(\log N)^{-A}),
\]
where
\[
\mathfrak C_{proper}
=
\sum_{dm\asymp Q,m>1}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h,u}W_{dm,h}(u)e_d(Nh\overline{mu}).
\]

This is a genuine narrowing because the original `m=1` physical face is absent from the **nonprimitive** target. But the fixed-lift calculation shows proper quotients retain constant-strength kernels.

No current theorem audited here proves the arbitrary-log estimate required to delete `C_proper`. Hence:

- nonprimitive family structurally reduced: yes;
- nonprimitive family analytically deleted: no;
- primitive `s=1` face: still separate and open;
- whole M2: open.

Route225 and Route227 correctly retain the proper-projector theorem as a live M2 coordinate.

## T14 — classification before final freeze

Blind-independent results:

- exact conductor-lift divisor transform: proved;
- all lifts recover physical kernel: proved;
- all `s>1` = negative proper primitive projector: proved;
- nonprimitive `m=1` face: exactly absent;
- full all-lift `m=1` face: exactly survives;
- truncated divisor transform: proved;
- conductor-one lift required: proved;
- `q=3p,s=3` formula: proved and finite-checked.

Post-unblinding comparison:

- G517 structural theorem: PASS;
- Route225/227 summary: PASS with the explicit family-scope wording above;
- proper-projector saving: remains OPEN;
- M2 / Goldbach: OPEN.

## T15 — final output scope before freeze

The intended final G535-owned artifacts are exactly:

- `PROVISIONAL.md` — blind result, already frozen read-only;
- `RESULT.md` — final post-comparison verdict;
- `TRACE.md` — this audit trail;
- `RESULT.sha256` — frozen RESULT digest.

No Lean/lake and no push were used.

## T16 — final freeze, validation, and durable completion

`RESULT.md` was frozen read-only and hashed with SHA-256:

```text
2F10F721935C34274B86DC8959599B6ECE4854DA56F048FC72CAF29BDC05EFF8
```

The digest was written to `RESULT.sha256` and recomputed successfully. `PROVISIONAL.md` remained read-only with its pre-unblinding hash unchanged.

Final pre-completion validation:

- output directory contains exactly `PROVISIONAL.md`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- `PROVISIONAL.md` and `RESULT.md` are read-only;
- `RESULT.sha256` matches the frozen `RESULT.md` byte-for-byte digest;
- all Markdown files decode as strict UTF-8 and contain no U+FFFD or NUL;
- `git diff --check -- outputs/G535` reported no whitespace error;
- scoped Git status shows only the task-owned `outputs/G535/` directory;
- secret scan returned no findings.

LWS durable completion succeeded:

- child task: `goldbach-g535-260831`;
- durable status: `completed`;
- completion ref: `outputs/G535/RESULT.md#sha256=2F10F721935C34274B86DC8959599B6ECE4854DA56F048FC72CAF29BDC05EFF8`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

The frozen RESULT was not modified after hashing. No Lean/lake command was used and no push was performed.
