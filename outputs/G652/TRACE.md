# G652 TRACE

Date: 2026-08-31
Durable child: `goldbach-g652-260831`
Logical session: `s_197049e48dd89b72b6367962`

## 1. Durable/session setup

The user requested child G652 under the same long-running Goldbach child protocol used in this conversation.

I first resolved the current batch metadata rather than guessing an old date suffix.

- Task packet: `tasks/G652.md`.
- Batch manifest: `tasks/BATCH_19_G650_G665_MANIFEST.md`.
- Durable parent: `goldbach-wave28-260831`.
- Official durable child: `goldbach-g652-260831`.
- Initial durable state: `QUEUED`, durable task `open`, no worker, no bound LSM session.
- `outputs/G652` was absent before this child wrote anything.

A new Local Shell logical session was started in Goal mode:

- session: `s_197049e48dd89b72b6367962`.

It was bound successfully with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g652-260831 --session-id s_197049e48dd89b72b6367962
```

No Lean/lake and no push were used.

## 2. Strict blindness fence

`tasks/G652.md` required strict blindness before provisional freeze:

- forbidden: `outputs/G646`, Route307, Route310, and syntheses derived from them;
- allowed starting point: hostile-certified Routes262/291/293 and the physical prime-residual affine equation.

Before the provisional freeze I read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G652.md`;
- `synthesis/PARENT_ROUTE_262_hostile_certified_U1_equality_nonzero_shift_two_prime_sieve.md`;
- `synthesis/PARENT_ROUTE_291_hostile_certified_U1_equality_density_ratio_hierarchy.md`;
- `synthesis/PARENT_ROUTE_293_U1_prime_residual_affine_E2_covariance_target.md`;
- earlier allowed G617/G628 material consistent with those promoted routes.

I did **not** open G646, Route307, or Route310 during the independent derivation.

## 3. Independent derivation

The hostile-certified physical equation is

\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad k\ne0,
\]

with prime residuals `r_i~R`, giant primes `p_i~G`, and prime `n~P`.

Put

\[
g=(h_2r_1,h_1r_2).
\]

Route262 supplies `g|k`. I independently defined

\[
A=h_2r_1/g,
\quad
B=h_1r_2/g,
\quad
C=(k/g)n,
\]

with the inherited certified properties

\[
(A,B)=1,
\qquad
(AB,C)=1.
\]

This gives

\[
Ap_1-Bp_2=C.
\]

Choosing one solution `Au-Bv=C` gives all integer solutions as

\[
p_1=u+Bt,
\qquad
p_2=v+At.
\]

For a prime `ell`, I then derived exactly

\[
\nu(\ell)=
\#\{t\bmod\ell:\ell\mid p_1(t)p_2(t)\}
=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}
\]

The proof separates `ell|A`, `ell|B`, and `ell∤AB`; in the final case the two roots coincide iff the determinant/resultant `C` vanishes modulo `ell`.

Parity gives `2|ABC` on every populated giant-prime cell.

Hence the local singular Euler product is

\[
\mathfrak S(A,B,C)
=
2C_2
\prod_{\ell\mid ABC,\ell>2}
\frac{\ell-1}{\ell-2}.
\]

I also independently derived the individual-affine-marginal normalization

\[
\mathfrak R(A,B,C)
=
\frac{\mathfrak S(A,B,C)}{(|A|/\phi(|A|))(|B|/\phi(|B|))},
\]

with local factors

\[
\mathfrak R_\ell=
1\ (\ell|AB),
\quad
\ell/(\ell-1)\ (\ell|C,\ell\nmid AB),
\quad
\ell(\ell-2)/(\ell-1)^2\ (\ell\nmid ABC).
\]

This was kept as a normalization guardrail: the ratio can lie on either side of `1`, so the project-level positive singular gap must be scoped specifically to the flat principal/uniform normalization.

## 4. Diagnostic finite checks

Finite computations were used only to check algebra and orientation.

A first Python run exactly checked local root counts on examples such as

- `(A,B,C)=(3,5,14)`;
- `(6,5,7)`;
- `(15,7,22)`;
- `(10,21,11)`.

For primes `2,3,5,7,11,13,17,19`, the brute-force root count agreed with `nu(ell)=1` on divisors of `ABC` and `2` otherwise.

That first script attempted to import `sympy` for a truncated Euler product and failed because `sympy` is not installed in the Local Shell Python environment. No mathematical step depended on it.

A second self-contained Python script used an elementary sieve of Eratosthenes and successfully checked truncated Euler products. A third diagnostic showed the marginal-normalized ratio can have either sign relative to `1`; e.g. truncations gave approximately

- `R(202,103,107)=0.6666`;
- `R(101,103,214)=1.3332`.

These are finite diagnostics only, not asymptotic prime-count theorems or physical lower bounds.

## 5. Blind provisional freeze

The independent derivation was written to

`outputs/G652/PROVISIONAL.md`

and frozen read-only before the forbidden comparison sources were opened.

Frozen SHA-256:

```text
dbd6adad1cb93e77121a25cd4d7fcf186e30672391ef311732651ac7aad24f05
```

The provisional already contained the affine parameterization, exact local root count, parity, singular series, flat and marginal centering discussion, coefficient-blind positive-sieve no-free-log conclusion, and the physical-sign guardrail.

## 6. Post-freeze comparison

Only after the provisional was read-only did I read:

- `outputs/G646/RESULT.md`;
- `synthesis/PARENT_ROUTE_307_candidate_U1_affine_E2_singular_series_obstruction.md`;
- `synthesis/PARENT_ROUTE_310_wave27_partial_maintained_frontier.md`.

The independent derivation matches G646/Route307 on the central theorem.

I then independently reproduced G646's fixed numerical gap. Since every exceptional factor is `>1`,

\[
\mathfrak S\ge2C_2.
\]

Writing

\[
C_2=\frac34\prod_{\ell\ge5}(1-(\ell-1)^{-2}),
\]

and bounding

\[
\sum_{\ell\ge5}(\ell-1)^{-2}
\le\sum_{m=4}^\infty m^{-2}<5/16,
\]

gives

\[
C_2>33/64,
\qquad
\boxed{\mathfrak S>33/32}.
\]

So the flat principal/uniform mode leaves a fixed same-scale positive singular-series bias on each coefficient-blind cell.

I also reproduced the exact Ramanujan/divisor decomposition

\[
\mathfrak S(A,B,C)
=
\frac{m}{\phi(m)}
\sum_{(d,m)=1}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2},
\qquad m=\operatorname{rad}(AB),
\]

and its expanded divisor form. The `(1,1)` term is the flat uniform mode; the remaining modes are the arithmetic covariance. Parity always supplies one same-scale nonuniform mode.

The low Ramanujan modes are coherent in `C=cn`: for `d<n`, `(d,n)=1`, one has `c_d(cn)=c_d(c)`.

## 7. Current primary-source comparison

Because the problem is niche/current, I independently searched current primary literature.

The primary arXiv record for Natalie Evans, *Correlations of Almost Primes*, arXiv:2102.12297, states an E2--E2 Hardy--Littlewood-type asymptotic for **almost all additive shifts** in a specified shift range, with factor-size restrictions. It is not a fixed-adversarial-target theorem for this growing unequal-slope, root-number weighted packet.

A current arXiv search through 2026-08-31 did not identify a source whose stated hypotheses match the G652 Stage-A/Stage-B theorem target. This is a search result, not an impossibility theorem.

No external theorem is used positively in the core G652 proof; the central statements are exact local algebra from certified project inputs.

## 8. Final hostile verdict

The comparison is a **PASS with normalization clarification**.

G646/Route307 correctly identify that:

- principal/uniform centering is not arithmetic centering;
- `S-1` has a fixed positive gap in the flat normalization;
- a coefficient-blind positive Selberg/ideal HL refinement cannot itself create the missing log;
- the physical signed coefficient must be retained for arithmetic-main cancellation/compensation;
- a singular-series-centered covariance theorem is then still needed;
- no positive lower bound for the physical packet follows.

G652's additional clarification is that after factoring the two separate affine progression densities, the relative local covariance can lie above or below `1`. This does not contradict the intended G646 theorem and should only be used to prevent normalization drift in future parent summaries.

## 9. Source hashes

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
02b347f6855a71b3a9b6bedc1daedf862679910b20ee0984f2a57b6c06668cd9  tasks/G652.md
f6c67be01de73fed110627b30556ecdf03a060830bb95fa42aa9e666a0978322  tasks/BATCH_19_G650_G665_MANIFEST.md
2d568a8bd77426111b0bed8f6080c09d0d3f02fdf7bed5784b129677f67f723e  Route262
d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2  Route291
43be62e1af798930a3ab19378b0a35e15b107200dd4c4afe74285ea9fc4345a4  Route293
a061116e23e39b0c2f503a5c8eac560945c699330886778cfb87ba484731d2d8  outputs/G617/RESULT.md
ce135378d3e58026e3fbc154896fce87ae906166b6c1cf237b00bfdfb19b2773  outputs/G628/RESULT.md
993a90f3961877ec06df354cf6101cd951ffa5d8e6d4b3d13cff2f48ce1ecfc0  outputs/G646/RESULT.md
f1f27ff04150b85f0ca10e94a391d6a108da3bcd37f780f8e3e1d57ac9ed7661  Route307
cef0c0c1295b84faada2adf6d21911d565c580ea11d3a414e75eea91280c221c  Route310
dbd6adad1cb93e77121a25cd4d7fcf186e30672391ef311732651ac7aad24f05  outputs/G652/PROVISIONAL.md
```

## 10. Completion state before freeze

At the time this TRACE body was written:

- `PROVISIONAL.md` was already read-only and frozen;
- `RESULT.md` had been written but not yet final-frozen/hashed;
- no files outside `outputs/G652` had been written by this child;
- no Lean/lake and no push were performed.

The final RESULT hash, scope validation, secret scan, durable completion, Goal completion and session completion are appended/recorded by the final verification phase without modifying frozen RESULT.

## 11. Final verification and durable completion

Final frozen `RESULT.md` SHA-256:

```text
776d1e4c02ede99f79e2fcffb53b92d73ab23f634bbdab6cc15b01349a455d11
```

`RESULT.sha256` matches this digest and `RESULT.md` is read-only. `PROVISIONAL.md` remained read-only with unchanged blind-freeze SHA-256 `dbd6adad1cb93e77121a25cd4d7fcf186e30672391ef311732651ac7aad24f05`.

Final task-owned files are exactly:

- `PROVISIONAL.md`;
- `RESULT.md`;
- `RESULT.sha256`;
- `TRACE.md`.

Scoped `git status -- outputs/G652` showed only the new G652 directory. `git diff --no-index --check` on editable files returned exit `1` only because a no-index diff exists / line-ending warning was emitted; no whitespace-error lines were reported. Secret scan found no findings. `child-spawn-status` returned an empty list, so no unresolved spawn existed.

Durable completion command:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g652-260831 --completion-ref 'sha256:776d1e4c02ede99f79e2fcffb53b92d73ab23f634bbdab6cc15b01349a455d11' --json
```

accepted with durable status `completed`, protocol revision `1`, legacy task state `COMPLETED`.

Frozen RESULT was not modified after hashing/completion.
