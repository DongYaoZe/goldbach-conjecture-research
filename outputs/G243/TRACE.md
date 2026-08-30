# G243 TRACE — reflected prime-selector face

Date: 2026-08-30  
Durable child: `goldbach-g243-260830`  
Logical session: `s_b7fcaa43fe1bee2e6d4ac12c`

## 0. Scope and constraints followed

Task: attack
\[
(\Lambda\oplus\nu_R)(N),\qquad
\nu_R(n)=\mu(n)1_{s_R(n)\le R},
\]
by exploiting the exact selector structure and the aggregate `q=sh` representation, rather than stopping at the statement that fixed-shift Möbius-on-primes is open.

Constraints observed:

- read `00_RESEARCH_PROTOCOL.md` before substantive work;
- read task G243 and cited project routes/results independently;
- write only under `outputs/G243`;
- no Lean / `lake` commands;
- no Git push;
- preserve `TRACE.md` and `RESULT.md`;
- distinguish proved reductions, literature inputs, sanity checks, and open steps;
- Goldbach remains open.

Because the task explicitly restricts child writes to `outputs/G243`, no shared `audit/ACTIVITY.jsonl` mutation was made; this TRACE is the child-local audit record.

---

## 1. Project sources read independently

### Protocol

`00_RESEARCH_PROTOCOL.md`  
SHA-256 observed: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Relevant rules: no fake proof, literature provenance, no shared synthesis edits, no local Lean, child owns only its output directory.

### Task packet

`tasks/G243.md`  
SHA-256 observed: `0d888408cf17b7d9b0c7cd2dd76ba6620330e322bccd967102bf539dcc2de56e`.

The explicit requested avenues were: expand the selector, preserve the `q=sh` average, apply Vaughan/Heath--Brown before Cauchy, compare exactly to Lichtman's averaged shifted-prime theorem, isolate sieve parity, try dispersion, and seek a theorem uniform for every fixed `N`.

### Route109

`synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`  
SHA-256 observed: `0e4fcaddd895ed0d49b4c2df9ff66e07e4de72f95a8354e16d7e677543149fe5`.

Key imported exact input:
\[
\nu_R=b_R*a_R,
\quad b_R(s)=\mu(s)1_{s\le R},
\quad a_R(u)=\mu(u)1_{P^-(u)>R}.
\]
Route109 also proves very strong one-variable Fourier cancellation for `nu_R`, but explicitly warns that this does not bound the fixed-target additive convolution by itself.

### Route116 / G236

`synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md` and `outputs/G236/RESULT.md` were read in full.

`outputs/G236/RESULT.md` SHA-256 observed: `f40c0cb053d23f5c98220d06e64b41283381da8fa7b7dc663c48bf454c75cd99`.

Key inputs/reductions independently used:

- exact `a_R=h_R*mu`, where `h_R(h)=1_{P^+(h)<=R}`;
- one-small-prime nonboundary class already closed;
- rough logarithmic component already closed;
- remaining face is `(Lambda oplus nu_R)(N)` up to arbitrary-log error;
- proper prime powers are negligible at scale `N/log N`;
- Murty--Vatwani Proposition 3 is the maximal all-residue Möbius BV input;
- G236 used an `h<=N^{1/8}` truncation as a convenient corridor, but G243 tests whether the prime face itself permits a much shorter direct `q` cutoff.

### Route117 / G238

`synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md` and `outputs/G238/RESULT.md` were read in full.

`outputs/G238/RESULT.md` SHA-256 observed: `24a3d7aad35ee97132e1902773629f7660e4abf829135c95ecbda2e32f565418`.

Key comparison point: an independent route already showed that, after legal divisor expansions and maximal Möbius BV, the real obstruction becomes a square-root-scale affine two-Möbius Type-II core.  G243 checks whether the prime-selector face lands on the same anatomy after expanding `Lambda`.

---

## 2. Primary literature checked independently

### 2.1 Murty--Vatwani / Siebert--Wolke Möbius BV

Cached primary PDF:

`literature/murty_vatwani_chowla.pdf`.

Read directly with `pdftotext -layout` and searched around Proposition 3.  The source says it uses a result of Siebert and Wolke, “thought of as a Bombieri--Vinogradov type theorem for the Möbius function.”  Proposition 3 states: for every `A>0` there is `B>0` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\bmod q}\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv a\pmod q}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

Crucial verified feature: **the maximum is over all residue classes**, not only reduced residues.  This is exactly what is needed after the gcd reduction in G243.

Bibliography in that PDF identifies the original source as H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341.

### 2.2 Jared Duker Lichtman, averaged Möbius on shifted primes

Primary theorem checked via the arXiv/publication source:

J. D. Lichtman, *Averages of the Möbius function on shifted primes*, arXiv:2009.08969; Q. J. Math. 73 (2022), 729–757.

Theorem 1.1 averages
\[
\left|\sum_{p\le X}\mu(p+h)\right|
\]
over many additive shifts `h<=H`; qualitatively, the required shift range satisfies `log H/log_2 X -> infinity`.  The quantitative theorem gives stronger bounds when `H=X^theta`.

The higher-correlation theorem (Theorem 1.3 in the publication) likewise averages Möbius shifts `h_j`, while the von-Mangoldt offsets `a_i` are fixed.

This exact direction of averaging is decisive: it is not an average over a dilation coefficient in `Lambda(qn+r)`.

### 2.3 Lichtman, primes in AP to large moduli / Goldbach beyond square root

Cached source archive:

`literature/lichtman_2309.08522_source.tar`.

Archive was listed without extraction; `primesAPGold2.tex` was read directly with `tar -xOf`.

Title in source: *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*.

Verified theorem interface:

- prime distribution with triply well-factorable weights beyond level `1/2`;
- uniformity in a fixed residue `a` through a large range;
- proof expands `Lambda` using Heath--Brown's identity with `k=3`, dyadically decomposes, and applies Type-II dispersion/Kloosterman technology;
- the source explicitly notes that `mu(n)` is a Siegel--Walfisz sequence in its AP framework.

This is methodologically close to G243, but its bilinear form is an AP discrepancy for a product `nm mod q`, not the fixed-target two-sign equation `dk+qm=N` that remains here.

### 2.4 Fouvry--Radziwiłł

Cached primary TeX:

`literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`.

Verified definition:
\[
E(\alpha,\beta,M,N,q,a)
=\sum_{mn\equiv a(q)}\alpha_m\beta_n
-\frac1{\phi(q)}\sum_{(mn,q)=1}\alpha_m\beta_n.
\]
Their principal theorem/derived propositions average the absolute AP discrepancy over outer moduli `q`, with divisor-bounded sequences and a Siegel--Walfisz hypothesis on one sequence in the relevant form.  This confirms the mismatch recorded in RESULT: G243's second Möbius sign depends on the reflected quotient imposed by a fixed additive target and is not a fixed convolution coefficient in that theorem.

### 2.5 Thomas Wright 2026

Cached primary TeX:

`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.

Verified that Wright refines the Fouvry--Radziwiłł dispersion estimate by improving trilinear/Kloosterman-fraction bounds.  The central quantity remains
\[
\Delta(\alpha,\beta,M,N,Q,a)
=\sum_{q\sim Q}\left|
\sum_{mn\equiv a(q)}\alpha_m\beta_n-\text{main term}
\right|.
\]
Thus it extends ranges for an AP-discrepancy problem, but does not directly bound a selected fixed-target affine correlation with two Möbius signs.

### Current-theorem search conclusion

No established theorem was identified that gives, uniformly for every fixed target `N`, the needed cancellation in
\[
\sum_m\mu(m)\Lambda(N-qm)
\]
for all relevant growing coefficients `q`, or the weaker selector-weighted Type-II aggregate isolated below.  The search was deliberately not treated as proof of nonexistence; the claim is only “no audited applicable theorem identified.”

---

## 3. First structural move: aggregate `q=sh` exactly before any triangle inequality

From Route109/G236,
\[
\nu_R=b_R*(h_R*\mu).
\]
Associativity suggests defining
\[
c_R:=b_R*h_R.
\]
Then exactly
\[
\nu_R=c_R*\mu.
\]

Coefficient calculation:
\[
\begin{aligned}
c_R(q)
&=\sum_{s\mid q}\mu(s)1_{s\le R}
  1_{P^+(q/s)\le R}.
\end{aligned}
\]
Because `s<=R` itself has no prime factor `>R`, a nonzero term forces all primes of `q` to be `<=R`.  Hence
\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s).
\]

Substitution into the additive convolution gives the exact compressed form
\[
(\Lambda\oplus\nu_R)(N)
=\sum_{q<N}c_R(q)
  \sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]

This step was not present in Route116's sufficient pointwise formulation and is selector-specific.

---

## 4. Exact low-`q` annihilation

If `rad(q)<=R` and `q>1`, every squarefree divisor of `q` is at most `rad(q)<=R`.  Since only squarefree `s` have `mu(s) != 0`, the cutoff `s<=R` removes no nonzero term.  Therefore
\[
c_R(q)=\sum_{s\mid q}\mu(s)=0.
\]

Consequences:

- `c_R(1)=1`;
- `c_R(q)=0` for every `2<=q<=R`;
- more generally, all `q>1` with `rad(q)<=R` vanish;
- any surviving `q>1` is `R`-smooth but has `rad(q)>R`.

Important methodological consequence: triangle-summing the original `(s,h)` terms can manufacture an apparent collection of difficult small slopes which the exact selector cancels identically.  Future work should preserve `c_R(q)` for as long as possible.

---

## 5. Reciprocal moments of `c_R`

For later absolute-error steps, undo the grouping only in a majorant:
\[
|c_R(q)|\le
\sum_{sh=q,\ s\le R,\ P^+(h)\le R}|\mu(s)|.
\]
Thus
\[
\sum_q\frac{|c_R(q)|}{q}
\le
\left(\sum_{s\le R}\frac{|\mu(s)|}{s}\right)
\left(\sum_{P^+(h)\le R}\frac1h\right)
\ll(\log R)^2.
\]

Similarly,
\[
\sum_q\frac{|c_R(q)|\tau(q)}q
\le
\sum_{s\le R}\frac{|\mu(s)|\tau(s)}s
\sum_{P^+(h)\le R}\frac{\tau(h)}h.
\]
The second Euler product is
\[
\prod_{p\le R}(1-1/p)^{-2}\ll(\log R)^2,
\]
and the first is bounded by
\[
\prod_{p\le R}(1+2/p)\ll(\log R)^2.
\]
Hence the total is `O((log R)^4)`.

This confirms that the grouped selector has the same favorable reciprocal aggregation philosophy as Route109/G236.

---

## 6. High-`q` tail without the old `N^{1/8}` convenience cutoff

For
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
trivially
\[
|S_q(N)|\ll NL/q.
\]

For the tail `q=sh>Q`, use the ungrouped majorant:
\[
\sum_{q>Q}|c_R(q)S_q(N)|
\ll NL
\sum_{s\le R}\frac{|\mu(s)|}{s}
\sum_{h>Q/R,\ P^+(h)\le R}\frac1h.
\]

A Rankin argument gives
\[
\sum_{h>T,\ P^+(h)\le R}\frac1h
\ll (\log R)^{O(1)}
\exp(-c\log T/\log(2R)).
\]
Therefore for each desired final logarithmic saving `A`, taking
\[
Q_A=R\exp(C_A\log(2R)\log L)
\]
with `C_A` large enough makes the tail `O_A(NL^{-A})`.

Since `log R=(loglog N)^3`,
\[
\log Q_A=O_A((\log\log N)^4)=o(\log N).
\]
So the true needed `q` range for this face is subpower, much shorter than `N^{1/8+o(1)}`.

---

## 7. Expand `Lambda` before Cauchy

Instead of a full Vaughan/Heath--Brown partition, first use the exact convolution identity
\[
\Lambda=\mu*\log.
\]
Then
\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]

This was chosen because it exposes the actual progression modulus exactly and permits maximal Möbius BV before any Cauchy step.

For fixed `q,d` set `g=(d,q)`.  If `g` divides `N`, division gives
\[
\frac d g k+\frac q g m=\frac N g,
\]
with coprime coefficients `d/g` and `q/g`.  Thus `m` occupies one residue class modulo
\[
a=d/(d,q).
\]
The residue can be nonprimitive; Murty--Vatwani Proposition 3 is valid for it.

The `m` endpoint is at most `X_q=N/q`.  The weight
\[
\log((N-qm)/d)
\]
is monotone, of total variation `O(L)`, so Abel summation loses only one logarithm.

For fixed `q,a`, values of `d` with `d/(d,q)=a` correspond to `d=ag`, `g|q`, with an additional gcd compatibility; hence at most `tau(q)` possibilities.  This is the only multiplicity cost needed before applying the BV sum in the actual modulus `a`.

---

## 8. Type-I elimination

Let `B=B(C)` be from the maximal Möbius BV theorem and define
\[
D_q:=X_q^{1/2}/(\log X_q)^B.
\]
The portion with
\[
d/(d,q)\le D_q
\]
has, for each fixed `q`, the bound
\[
\ll L\tau(q)X_q(\log X_q)^{-C}.
\]

Since the high-`q` truncation gives `q<=Q_A=N^{o(1)}`, `log X_q` is comparable to `L`.  Multiply by `|c_R(q)|`, sum over `q`, and invoke the reciprocal `tau(q)` moment above.  The result is
\[
\ll N L^{1-C}(\log R)^4,
\]
which is `O_A(NL^{-A})` after requesting spare powers in the literature theorem.

This is an unconditional nontrivial component of the prime-selector face and directly fulfills one branch of the G243 task.

---

## 9. Surviving exact Type-II aggregate

After low-`q` cancellation, high-`q` truncation, and Type-I elimination,
\[
(\Lambda\oplus\nu_R)(N)
=
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\d/(d,q)>D_q}}
\mu(d)\mu(m)\log k
+O_A(NL^{-A}).
\]

Only
\[
q=1
\quad\text{or}\quad
R<q\le Q_A,\ P^+(q)\le R,\ rad(q)>R
\]
actually survives.

The Type-II inequality implies
\[
k<N/d<\sqrt{Nq}(\log X_q)^B=N^{1/2+o(1)}.
\]

At `q=1` this is the same square-root-scale affine two-Möbius anatomy highlighted in Route117/G238.  This convergence of two different routes is strong evidence that the remaining obstruction is not an artefact of a particular decomposition.

Claim status: exact algebraic reduction + literature-dependent Type-I estimate; the final Type-II cancellation is open.

---

## 10. Detailed test against Lichtman's shifted-prime theorem

Start from
\[
S_q(N)=\sum_m\mu(m)\Lambda(N-qm).
\]
Equivalently, setting `p=N-qm`,
\[
S_q(N)=\sum_{p<N,\ p\equiv N(q)}
\Lambda(p)\mu((N-p)/q).
\]
Write `N=qM+r`, `0<=r<q`, and `p=qn+r`:
\[
S_q(N)=\sum_{n<M}\Lambda(qn+r)\mu(M-n).
\]

Lichtman's averaging variable is an additive translation `h` in `mu(p+h)` (and in higher correlations, several additive `h_j`).  Here varying `q`:

- changes the slope multiplying `n` inside `Lambda`;
- changes the residue `r=N mod q`;
- changes the reflected target `M=floor(N/q)`;
- changes the length;
- restricts `q` to divisors arising from the small-radical selector and attaches the signed coefficient `c_R(q)`.

No direct change of variables keeps a common prime interval and turns this into a family indexed by additive `h`.  Thus the `q`-average does not supply Lichtman's shift average.

This conclusion is stronger than the generic phrase “fixed shift is conjectural”: it identifies the exact variable mismatch.

---

## 11. Test against large-modulus prime/AP dispersion

### Lichtman 2309.08522

His proof itself uses Heath--Brown before Cauchy/dispersion, so it is a natural candidate.  But its theorem controls AP discrepancy of a product sequence with an outer modulus and a fixed residue.  After G243's `Lambda` expansion, the Type-I part indeed becomes such a one-Möbius progression problem and is already removed.  In the complement, the coefficients `mu(d)mu(m)` are coupled by the additive fixed-target equation; there is no directly substitutable theorem statement.

### Fouvry--Radziwiłł / Wright

Same mismatch: their modulus average is over a discrepancy for fixed sequences `alpha,beta`.  Turning `dk+qm=N` into a congruence leaves the other Möbius sign depending on the quotient/reflected variable.  Cauchy then exposes off-diagonal two-Möbius correlations rather than a classical large-sieve diagonal.

Conclusion: these are templates for how a future proof might proceed, not current closure lemmas.

---

## 12. Beta-sieve test and parity localization

A beta/linear sieve on the prime variable was considered only with the sign issue explicit.

G236's successful beta sieve approximates `1_{P^-(u)>R}` at a depth with `log D/log R -> infinity`; upper/lower weights give a very small absolute approximation error, and the Möbius partner stays signed in the main term.

For actual primality, the linear sieve hits the parity endpoint.  The lower sieve cannot furnish a nontrivial two-sided approximation at the required critical parameter; against a signed partner one cannot simply insert upper/lower inequalities.  Therefore beta-sieving `Lambda` does not close the reflected face.

The exact `Lambda=mu*log` expansion localizes the parity defect: it is the surviving two-Möbius Type-II sum after all one-Möbius BV cancellation has been extracted.

---

## 13. Minimal theorem sharpened

Route116's pointwise sufficient condition
\[
S_q(N)\ll_A N/(qL^A)
\]
asks for much more than the selector requires.

G243's minimal natural target is the signed residual aggregate
\[
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
\mu(d)\mu(m)\log k=o(N/L).
\]

This theorem is allowed to exploit cancellation across the special `q` coefficients.  It is strictly weaker than termwise estimates.

Caution: because `c_R(1)=1`, an estimate that takes absolute values separately in `q` still contains a hard singleton `q=1`.  A successful genuinely aggregate proof must either handle that slice itself or produce cancellation with the `q>R` correction before absolute values.

---

## 14. Finite sanity checks

A dependency-free Python check was run without writing project files.

Verified:

1. for test `R=5,7,11,20`, the grouped coefficient satisfies `c_R(1)=1` and `c_R(q)=0` for every `2<=q<=R`;
2. for `n<=150`, `R=5,7,11`, the identity `nu_R=(c_R*mu)` holds coefficientwise (implemented with the finite divisor range sufficient for each `n`);
3. for `N<50`, `q<10`, the numerical identity
   \[
   \sum_m\mu(m)\Lambda(N-qm)
   =\sum_{dk+qm=N}\mu(d)\mu(m)\log k
   \]
   holds to floating-point tolerance.

The first attempted check imported `sympy` and failed because that optional package is absent in the Local Shell Python environment.  It produced no project modification and no mathematical counterexample.  The dependency-free rerun passed all assertions.

These finite checks are **sanity checks only**, not evidence for the infinite analytic estimates.

---

## 15. Failed / non-closing routes recorded

1. **One-variable Fourier cancellation for `nu_R`:** known strong, but fixed-target convolution loses too much under naive Cauchy/Parseval.  Already flagged by Route109.
2. **Pointwise treatment of every `q`:** unnecessarily strong and destroys exact selector cancellation `2<=q<=R`.
3. **Re-label selector `q` as Lichtman shift `h`:** invalid; varying `q` changes dilation/residue/length, not an additive Möbius shift.
4. **Ordinary prime BV / large-modulus prime AP theorem directly on `S_q`:** controls prime discrepancy in AP but not the Möbius weight on the quotient `(N-p)/q`.
5. **Fouvry--Radziwiłł/Wright directly:** theorem object is an outer-modulus AP discrepancy for fixed convolution sequences; post-expansion G243 has a coupled two-sign fixed-target equation.
6. **Cauchy immediately after `Lambda` expansion:** exposes a two-Möbius off-diagonal and loses the advantage of first applying maximal Möbius BV.  Better order is exact expansion -> gcd -> Type-I BV -> only then contemplate dispersion.
7. **Prime-variable beta sieve:** parity endpoint prevents a sufficiently accurate signed approximation; only the roughness sieve from G236 is safely on the deep-sieve side.

---

## 16. Final claim ledger

### Proved internally

- `nu_R=c_R*mu` and explicit `c_R(q)`.
- `c_R(q)=0` for all `q>1` with `rad(q)<=R`; in particular `2<=q<=R`.
- reciprocal aggregate bounds for `c_R` and `c_R*tau`.
- high-`q` tail `q>exp(O_A((loglog N)^4))` arbitrary-log negligible.
- exact `Lambda=mu*log` transformation to `dk+qm=N`.
- exact progression modulus `d/(d,q)`.
- Type-I aggregate is arbitrary-log negligible given the cited maximal Möbius BV theorem.
- exact reduction to the selector-weighted Type-II core.

### Literature-dependent

- Murty--Vatwani Proposition 3 / Siebert--Wolke maximal all-residue Möbius BV.
- Lichtman averaged-shift theorem and higher-correlation averaging geometry.
- Lichtman's large-modulus prime AP theorem and its Heath--Brown/dispersion structure.
- Fouvry--Radziwiłł and Wright AP-discrepancy theorem interfaces.

### Open

- cancellation of the Type-II aggregate to `o(N/log N)` for every fixed even `N`.
- any theorem converting the selector coefficient average into a usable affine-Chowla/dispersion estimate including the `q=1` slice.
- Goldbach conjecture.

No claim of a Goldbach proof is made.


---

## 17. Durable completion recovery

The first `child-complete` attempt was correctly rejected because the old child-spawn record `spawn_49eee6baf14148a7` was still `WINDOW_BOUND`.  Its durable record had no `conversation_url` and no `worker_id`; read-only `child-spawn-reconcile` moved it to `RECONCILE_REQUIRED`.  No prompt open/send replay was attempted.

A read-only exact-HWND check then showed that the original bound HWND `4588740` was already absent.  Chrome tab inspection showed that the remaining local Goldbach tabs were not a G243 child conversation: one was G236, one was the parent `Goldbach continue` thread (which itself recorded that G243 had hit the dispatch rate-limit / side-effect fence), and one belonged to the independent Goldbach project.

During reconciliation, one existing Goldbach-project conversation was briefly adopted as the G243 protocol worker before its document text was inspected strongly enough; that inspection proved it was G236, not G243.  The mistaken worker `worker_9d3e0ffa32ee` was therefore explicitly transitioned to `abandoned` through LWS's typed worker protocol, leaving no current worker.  It was not used as evidence that the G243 spawn succeeded.

The stale G243 spawn was known to be pre-send: it had originally been `WINDOW_BOUND`, had never acquired a conversation URL or worker id, and the only subsequent transition before cleanup was the read-only reconciliation to `RECONCILE_REQUIRED`.  Following the successful G236 recovery precedent, the spawn was restored through the allowed typed transition to `WINDOW_BOUND` solely for exact owned-page cleanup.  LWS's exact HWND/PID/expected-URL closer returned:

```text
exact child window already absent
```

with `side_effect_possible=False`.  The dead pre-send spawn was then terminalized `FAILED`; this records absence/cleanup, not prompt delivery.  No browser Send was replayed.

The frozen RESULT hash was then accepted by LWS:

```text
child_task_id: goldbach-g243-260830
durable_task_status: completed
completion_ref: sha256:6873a685a3ddefc493688c77b9ab928680ecfa1d6b99d89749aee7abfc0de04c
generation: 1
protocol_revision: 4
legacy_task_state: COMPLETED
```

`RESULT.md` was not modified after hashing.
