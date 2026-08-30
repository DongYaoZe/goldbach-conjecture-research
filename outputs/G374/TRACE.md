# G374 TRACE — constructive H4 short-collar complement

Date: 2026-08-30
Durable child: `goldbach-g374-260830`
Logical session: `s_4ff956dbcf2ae53ebedfe63f`
Active run: `r_7d7b913bd2282e01da44945a`
Write boundary: **only `outputs/G374/` inside the Goldbach workspace**.

## T00 — durable session, partial-registration repair, binding

Started a NEW Local Shell MCP logical session and Goal-mode plan before substantive mathematical work.

The first requested bind

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g374-260830 --session-id s_4ff956dbcf2ae53ebedfe63f
```

returned `unknown child dispatch`. Read-only registry inspection showed that `goldbach-g374-260830` already existed as a queued task, but the corresponding `worker_protocol_tasks` and `child_dispatches` rows had not been created. Adjacent G367/G368 records documented the same partial-registration repair pattern.

The missing protocol lineage and child dispatch were added in the LWS registry only, with parent/root `goldbach-main-260828`, child key `g374`, and metadata recording that no browser replay occurred. No Goldbach project file was changed by this repair. The subsequent bind succeeded:

```text
goldbach-g374-260830 session=s_4ff956dbcf2ae53ebedfe63f
```

No browser prompt was opened or replayed by this repair.

## T01 — protocol/task and independent-source reads

Read independently:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G374.md`;
- `synthesis/PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`;
- `synthesis/PARENT_ROUTE_132_withdrawn_DRZ_v1_guardrail.md`;
- `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`;
- `synthesis/PARENT_ROUTE_136_wave3_live_obstruction_map.md`;
- `synthesis/PARENT_ROUTE_144_derivative_pivotal_collar_partial_deletion.md`;
- `synthesis/PARENT_ROUTE_145_wave4_live_obstruction_map.md`;
- `tasks/G344.md`, `outputs/G344/RESULT.md`, `outputs/G344/TRACE.md`;
- the relevant exact Route127/pivotal formulas in `outputs/G295/RESULT.md` and `TRACE.md`;
- adjacent non-duplicate hostile audit `tasks/G345.md` and the relevant `outputs/G345/RESULT.md` sections on gated pivotal reassembly.

G374 is not designated as a blind duplicate. G373 is the blind duplicate in the current wave; **G373 RESULT/TRACE were not read**.

Route135's zero mode was treated as already closed. The withdrawn Dong--Robles--Zeindler v1 theorem was excluded by Route132 and the task.

## T02 — primary-source cache and theorem audit

Primary sources independently read/cached under the owned tree:

1. `literature/murty_vatwani_chowla.pdf`, SHA-256 `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`; text extraction stored at `outputs/G374/sources/murty_vatwani_chowla.txt`.
2. Granville--Shao arXiv:1706.05710 source payload, SHA-256 `4F255258BE87C8F944703D421738FF0E6725C578EA1373509C36A8276CBAB63A`; decompressed primary TeX `gs_when.tex`, SHA-256 `974D9F68390DD5AD22DDE2CA6206CA11E991C783EEB5F508736C3DE8EAC5638A`.
3. Granville--Shao arXiv:1703.06865 source payload, SHA-256 `546E2A0409BD8FD99B68EFD8AE40241310A30A5ABABD3C3B396D6B2FE3AD97AA`; decompressed primary TeX `gs_beyond.tex`, SHA-256 `56F2ADABEBE540E84802095920BF1D55E5CD0FF167F92161F4D9ED627E535EC2`.

The arXiv export responses for these two old papers are single gzip-compressed TeX files rather than tar archives; the initial `tar` extraction attempt failed before any source was read, after which their gzip signatures were identified and they were decompressed directly.

### Murty--Vatwani exact interfaces

Journal p.114 records the classical all-residue small-modulus Möbius progression estimate for moduli up to any fixed power of `log x`, with `x exp(-c sqrt(log x))` decay and `c` independent of the particular modulus in the stated range.

Proposition 3, journal p.115, quotes Siebert--Wolke and gives for every fixed `A` a `B(A)` with

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\bmod q}\max_{y\le x}
\left|\sum_{n\le y,n\equiv a(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

It is directly all-residue and maximal in the endpoint.

### Granville--Shao exact interfaces

`gs_when.tex` defines discrepancy only for `(a,q)=1`, class `C` by `|Lambda_f(n)|<=Lambda(n)`, and its uniform theorem `thm: mr2` (Theorem 2.1, printed pp.3--4) is a square-root BV theorem conditional on a prime-restriction BV input plus a strong pointwise SW input.

`gs_beyond.tex` gives:

- general class-C beyond-root theorem `Cor:Result2+` (Theorem 1.8, printed p.8): `Q<=x^(20/39-delta)`, one common fixed residue integer, only `x/log^(1-epsilon) x` saving under 1-SW;
- smooth-supported theorem `MathResult3+` (Theorem 1.9, printed p.8): arbitrary-log saving to the same `20/39` exponent, but only for `y`-smooth-supported multiplicative functions.

These theorem shapes are recorded explicitly because the H4 projected coefficient is modulus-dependent and rough-supported rather than smooth-supported.

## T03 — exact starting algebra

Route127 leaves

\[
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{dk+qm=N\atop d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B_\partial}}
\mu(d)\mu(m)\log k,
\]
with `q<=Q_partial=N^o(1)` and no q=1 atom.

The pivotal identity is

\[
D_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}*r_R),
\]
\[
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1},
\qquad
r_R(z)=\mu(z)1_{P^-(z)>R},
\]
and `c_R log=beta_R*h_R`. Hence the physical slope has the nonunique representation `q=p^e v h` with signed coefficient `(log p)mu(v)`.

## T04 — complementary-modulus reparameterization

In `(d,q)=1`, put

\[
g=(d,m),\quad d=gD,\quad m=gn.
\]
For nonzero Möbius terms, `g,D,n` are pairwise coprime and

\[
\mu(d)\mu(m)=\mu(D)\mu(n).
\]
The equation becomes

\[
Dk+p^evhn=N/g,
\]
forcing `g|N`. Since `(D,p^ehn)=1`, fixed outer variables put `v` in one residue class modulo `D`.

This is the correct complement to G344's rough-d dichotomy. If `d` is R-rough, `D=1` or `D>R`; for general coprime `d`, however, small primes not present in q may make a genuinely small `D>1` possible.

## T05 — new long-enough collar threshold

The G344 proof used `v>=sqrt(R)`, but its zero-free/Mertens input only needs the v-scale to beat powers of `log N` after family restoration.

Choose

\[
V_*=\exp((\log\log(3N))^{5/2}).
\]
Then `V_*<<sqrt(R)`. For every fixed `A,J`, the small-modulus progression decay

\[
V e^{-c_J\sqrt{\log V}}
\]
at `V>=V_*` beats `L^{-A}` even after multiplying by `L` and any fixed power of `log R`.

The `(v,p)=1` restriction is handled without enlarging the modulus: for `(p,D)=1`,

\[
M_{D,p}(r;X)=M_D(r;X)+M_{D,p}(rp^{-1};X/p).
\]
Iterating until length `V^(1/2)` and using the p.114 estimate at every intermediate scale gives

\[
M_{D,p}(r;X)
\ll_J V e^{-c_J\sqrt{\log V}}+V^{1/2}\log V
\]
for `D<=(log V)^J`.

Abel summation costs one `L` for `log k`.

## T06 — family ledger for the complementary collar

For one fixed `(p,e,h,g,V)`, positivity gives

\[
n\ll N/(g p^e h V).
\]
Summing `D<=(log V)^J` after the legal v-progression estimate gives

\[
\ll N L\varepsilon_J(V)
(\log p)/(g p^e h)\,(\log V)^J.
\]
Outer ledgers:

- `sum_e p^{-e}=1/(p-1)`;
- `sum_{p<=R} log p/(p-1)<<log R`;
- `sum_{P^+(h)<=R}1/h<<log R`;
- `sum_{g|N}1/g<<loglog(3N)`;
- `O(log R)` dyadic V blocks.

Therefore

\[
\mathcal T_{\partial}^{comp,J}
\ll_J NL(\log R)^{J+3}\loglog(3N)\varepsilon_J(V_*)
\ll_{A,J}NL^{-A}.
\]

This is the first new positive G374 lemma.

## T07 — higher pivotal prime powers

For fixed delta>0, if `e>=2` and `v<=R^(1-delta)`, the collar `R/p<v` forces `p>R^delta`.

Define the signed partial physical-q coefficient by summing exactly these raw representations. Its reciprocal mass is bounded by

\[
\sum_q |omega_delta(q)|/q
\ll R^{-delta}(\log R)^3,
\]
and the tau-weighted mass by

\[
\sum_q |omega_delta(q)|tau(q)/q
\ll R^{-delta}(\log R)^5.
\]
The nonunique representation is therefore harmless on this packet because the full raw absolute ledger itself is tiny.

For fixed q, exact d,k reassembly gives

\[
S_q(N)=\sum_m\mu(m)\Lambda(N-qm),
\qquad |S_q|\le NL/q.
\]
Hence the complete representation packet is `O_A(NL^-A)`. Its Route127 Type-I part is also `O_A(NL^-A)` by Murty--Vatwani Proposition 3 plus the tau-weighted ledger. Full minus Type-I is exactly Type-II, proving the second new positive lemma.

For delta=1/2, every e>=2 representation in `v<sqrt(R)` is gone. Thus the short-collar core is e=1.

## T08 — scale barrier for ultra-short v

A theorem used only on v at scale V with error `V/log^C V` would yield after family restoration roughly

\[
N L(\log R)^{O(1)}/(\log V)^C.
\]
For `V<V_*`, `log V` is only a fixed power of `loglog N`. No fixed C can overcome the factor `L=log N`, let alone give arbitrary powers of `L`. Therefore ordinary power-log BV at the v-scale is not the missing theorem.

## T09 — projected coefficient and Granville--Shao obstruction

G345's exact identity gives

\[
K_{a,d,Q}(z)=
\sum_{hm=z,P^+(h)\le R,ah\le Q}W(ah,d)\mu(m).
\]
For the Route127 Type-II gate this depends on d,a,N and is nonmultiplicative. In the coprime e=1 short-collar core the exact kernel is the `K^perp` written in RESULT.

Granville--Shao does not attach:

- the 2018 square-root theorem is for one multiplicative f, reduced-residue discrepancy, with substantial hypotheses;
- the 2019 `20/39` general-f result has a common fixed residue and only one-log saving;
- its arbitrary-log beyond-root result is smooth-supported, opposite the rough coefficient geometry.

A new theorem must genuinely control the modulus-dependent projected kernel, or retain the outer d sign in a still weaker signed statement.

## T10 — pivotal-prime principal term warning

After deleting higher powers, the short collar is

\[
dk+p v h m=N.
\]
A prime-in-AP theorem for p produces a principal term; it does not create a zero-mean estimate. Existing selector analysis also shows the first reciprocal log moment of `c_R` is of order log R, so there is no global first-log zero available to erase this principal part automatically.

This is a theorem-interface warning, not a lower bound on H4.

## T11 — finite exact checker

`outputs/G374/CHECKER.py` SHA-256:

`B1ABC071D039FBF17CD876A0998E3BA6D9FE4EE1E12523740212ECFDD2EA16EA`

It returned:

```text
OK: short-collar e>=2 representation split and Lambda reassembly checked on 184 (R,N) pairs
OK: complementary-modulus reparameterization/sign checked on 14340 exact tuples
```

No Lean/lake command was used.

## T12 — pre-freeze verdict

Certified advances:

1. strict Route144 extension from `v>=sqrt(R), D=1` to `v>=V_*` and every fixed `D<=(log v)^J` in the coprime sector;
2. all e>=2 pivotal prime powers removed from the entire short collar;
3. sharpened residual: e=1, with ultra-short v or large complementary modulus;
4. exact projected-coefficient theorem interface and published Granville--Shao mismatch.

H4 remains open; Goldbach remains OPEN.

Final validation/hash/completion evidence is appended only after RESULT.md is frozen.

## T13 — frozen RESULT / write-scope validation

`RESULT.md` is frozen at SHA-256:

`83409B618CA4A55BEB9EB448F3CA927F7DB42F10364B1919FDDAFC0E3B5B7AF7`

Final owned-tree validation before durable completion:

- `python outputs/G374/CHECKER.py` passed both exact checks (184 `(R,N)` pairs and 14,340 complementary-modulus tuples).
- `git status --short -- outputs/G374` reports only the owned untracked tree `?? outputs/G374/`.
- `git diff --check -- outputs/G374` is clean.
- Every project-workspace mutating command issued by this G374 logical session targeted `outputs/G374`; no shared synthesis/task/literature file was edited. The only mutation outside the project workspace was the required LWS registry repair in the separate `localshell-web-supervisor` state, with `browser_replay_performed=false`.
- No Lean/lake command was used; no push was performed.

The RESULT hash will be rechecked after TRACE receives durable-completion evidence; RESULT itself will not be edited.

## T14 — durable completion

LWS completion command succeeded with:

- `child_task_id`: `goldbach-g374-260830`
- `durable_task_status`: `completed`
- `completion_ref`: `sha256:83409B618CA4A55BEB9EB448F3CA927F7DB42F10364B1919FDDAFC0E3B5B7AF7`
- `generation`: `0`
- `protocol_revision`: `1`
- `legacy_task_state`: `COMPLETED`
- pre-completion `child-spawn-status`: empty list (`[]`), so no spawn reconciliation or browser replay was required.

After appending this completion evidence to TRACE, `RESULT.md` was rehashed and remains exactly:

`83409B618CA4A55BEB9EB448F3CA927F7DB42F10364B1919FDDAFC0E3B5B7AF7`

G374 is frozen and durable-complete. Goldbach remains **OPEN**.
