# G281 TRACE — q=sh/divisor-family averaging under the selector projection

Date: 2026-08-30
Durable child: `goldbach-g281-260830`
Logical session: `s_042a6dd3769d1c455732ca49`
Session run: `r_f279f7054644b06b32474764`
Role: research

## 0. Scope and discipline

Task packet: `tasks/G281.md`.

Write scope: only `outputs/G281/`.

Constraints observed:
- fixed even target `N` preserved throughout;
- no Lean/lake command;
- no push;
- no contemporaneous sibling RESULT/TRACE read;
- no termwise absolute value or Cauchy used in the proof of the new statement;
- external theorem use avoided in the new argument, so the main result is an exact algebraic lemma built on the already-certified selector identities.

The shared protocol asks children to leave an activity record, but the child-specific write-scope rule forbids writes outside `outputs/G281`; therefore this TRACE is the G281 activity record and no shared `audit/` file was modified.

## 1. Durable-session setup

Started a fresh Local Shell durable logical session in Goal mode:

- session id: `s_042a6dd3769d1c455732ca49`
- active run id: `r_f279f7054644b06b32474764`

Bound it in the LWS repository by

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g281-260830 --session-id s_042a6dd3769d1c455732ca49
```

The command exited 0 and printed the expected binding.

## 2. Sources read independently

Read directly:

1. `00_RESEARCH_PROTOCOL.md`.
2. `tasks/G281.md`.
3. `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`.
4. `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`.
5. `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`.
6. `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`.
7. `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`.
8. `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`.
9. `outputs/G243/RESULT.md`, the exact selector-compression source.
10. `outputs/G246/RESULT.md`, the reciprocal-zeta/simple-zero and selector-projection source.
11. `outputs/G247/RESULT.md`, the independent q=1/q>R no-free-lunch audit.

No current high-concurrency sibling RESULT/TRACE was opened.

No external theorem is newly invoked in the G281 rigidity proof. The post-Type-I residual is accepted as certified parent context exactly as allowed by the task. Thus no additional primary-source theorem audit is required for the new lemma.

## 3. Starting algebra

Use the certified definitions

\[
R=\exp((\log\log(3N))^3),
\qquad
b_R(s)=\mu(s)1_{s\le R},
\qquad
h_R(h)=1_{P^+(h)\le R},
\]

and

\[
\nu_R=b_R*(h_R*\mu)=c_R*\mu,
\qquad c_R=b_R*h_R.
\]

Hence

\[
c_R(q)=1_{P^+(q)\le R}
\sum_{\substack{s\mid q\\s\le R}}\mu(s).
\]

The uncompressed representation is

\[
\nu_R(y)
=
\sum_{\substack{s\le R,\ h\ge1\\P^+(h)\le R\\sh\mid y}}
\mu(s)\mu(y/(sh)).
\]

The assigned question is whether keeping the `q=sh` family uncompressed exposes a legal averaging variable before Route121's support gap isolates `q=1`.

## 4. First key observation: arbitrary product-weighting still compresses fiberwise

Fix an additive share

\[
y=N-dk>0.
\]

Let `W(q;d,k,y)` be any scalar multiplier depending on the representation `(s,h)` only through the product

\[
q=sh.
\]

No smoothness, dyadic stability, positivity, or regularity is assumed. Then exactly

\[
\begin{aligned}
&\sum_{\substack{s\le R,\ h\ge1\\P^+(h)\le R\\sh\mid y}}
\mu(s)\,W(sh;d,k,y)\,\mu(y/(sh))\\
&\qquad=
\sum_{q\mid y}c_R(q)W(q;d,k,y)\mu(y/q).
\end{aligned}
\]

This is just grouping the `q=sh` representations by their exact product. Therefore an average over `s` or `h` is not an independent family if the arithmetic kernel only sees their product `q`.

The actual Route118 kernel has precisely this property: the equation is `dk+qm=N`, the progression length is `N/q`, the actual modulus is `d/(d,q)`, and the post-BV survivor threshold depends on `q` and `(d,q)` but not on a chosen factorization `q=sh`.

## 5. Retained-share rigidity

Assume now

\[
s_R(y):=\prod_{p\mid y,\ p\le R}p\le R.
\]

Let `q>1` divide `y` and suppose `c_R(q)` can be nonzero. Then `P^+(q)\le R`, so every prime factor of `q` is among the small prime factors of `y`; hence

\[
\operatorname{rad}(q)\mid s_R(y)\le R.
\]

Every squarefree divisor of `q` is therefore at most `rad(q)<=R`. Thus the truncation `s<=R` includes every divisor on which `mu(s)` can be nonzero, and

\[
c_R(q)=\sum_{s\mid q}\mu(s)=0
\qquad(q>1).
\]

Consequently, on every selector-retained share,

\[
\boxed{
\sum_{\substack{s\le R,\ h\ge1\\P^+(h)\le R\\sh\mid y}}
\mu(s)W(sh;d,k,y)\mu(y/(sh))
=
W(1;d,k,y)\mu(y).
}
\]

This is stronger than the ordinary q-localizer statement in Route121/G247: it holds for an arbitrary fixed product-weight `W`, even one specifically engineered not to belong to a localization-stable family.

### Post-Type-I specialization

Take

\[
W(q;d,k,y)=
1_{q\le Q_A}
1_{d/(d,q)>D_q},
\qquad
D_q=(N/q)^{1/2}(\log(N/q))^{-B}.
\]

On `s_R(y)<=R`, the exact q=sh sum becomes

\[
\mu(y)1_{d>N^{1/2}(\log N)^{-B}}.
\]

Thus the discontinuous gcd-dependent Type-II cutoff does not revive a q=sh average on retained support. The q=1 atom is still exact there.

## 6. Can decomposition-sensitive weights evade the rigidity?

Consider a weight that genuinely distinguishes different factorizations `q=sh`:

\[
W=W(s,h).
\]

Its compressed coefficient is

\[
c_{R,W}(q)
=
1_{P^+(q)\le R}
\sum_{\substack{s\mid q\\s\le R}}
\mu(s)W(s,q/s).
\]

The resulting arithmetic function after the final Möbius convolution is

\[
\nu_{R,W}=c_{R,W}*\mu.
\]

If this deformation is claimed to be an exact rewriting of the original selector for all integers, then

\[
c_{R,W}*\mu=c_R*\mu.
\]

Dirichlet convolution by `mu` is injective because `mu*1=epsilon`. Convolving by the constant-one function gives

\[
\boxed{c_{R,W}=c_R.}
\]

So an exact one-packet deformation cannot produce new nonzero q>1 coefficients on retained shares. If `c_{R,W}` differs from `c_R`, it has changed the selector rather than discovered an average in it.

### Packetization variant

One may split the uncompressed representations into packets `W_j(s,h)` with

\[
\sum_jW_j(s,h)=1.
\]

Then their compressed coefficients obey

\[
\sum_j c_{R,W_j}(q)=c_R(q).
\]

For every q>1 with `rad(q)<=R`, the right side is zero. Hence any nonzero q>1 coefficient created in one packet is canceled by other packets at the same q before the arithmetic kernel is used. Estimating packets separately, or taking their absolute values, destroys an exact algebraic cancellation and does not create a new averaging variable.

This does not prove that no clever multi-packet analytic recombination can ever help; it proves that the help cannot be attributed to an intrinsic q=sh average of the selector. The recombination must restore the exact zero coefficients or use additional variables outside the divisor-family coordinate.

## 7. Quantitative ledger and absolute-value warning

Inherited Route118/G243 scales:

\[
L=\log(3N),\qquad
R=e^{(\log\log(3N))^3},
\]

\[
q=1\quad\text{or}\quad
R<q\le Q_A,
\qquad
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)},
\]

and after Type-I deletion

\[
\frac d{(d,q)}>rac{(N/q)^{1/2}}{(\log(N/q))^B}.
\]

The target is

\[
o(N/L).
\]

The certified reciprocal coefficient norms are

\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\]

With the exact counting bound

\[
|S_q(N)|\le \frac{NL}{q},
\]

termwise absolute values would give only

\[
\sum_q|c_R(q)S_q(N)|
\ll NL(\log R)^2.
\]

Relative to `N/L`, this loses a factor

\[
L^2(\log R)^2\to\infty.
\]

Therefore no triangle-inequality step over the q=sh family is used in the G281 proof, and such a step would be quantitatively fatal at the target scale.

## 8. Fixed-N audit

Every identity above is coefficientwise for the fixed integer `N` and a fixed additive share `y=N-dk`. There is no averaging over `N`, no exceptional-target set, and no replacement of fixed `N` by an averaged shift.

The would-be averaging variables are only `s`, `h`, or `q=sh`. The conclusion is that on selector-retained shares these variables provide no independent product-level average at all: exact divisor compression leaves only q=1.

Global cancellation between the retained q=1 contribution and q>R terms on different, selector-excluded additive shares is not ruled out. That remaining possibility is exactly the single fixed signed `c_R` aggregate already identified by Route118/G247; it is not a same-share divisor-family average.

## 9. Finite sanity check

Ran a package-free Python enumeration for `R=5,7,10,12`, `y<250`.

For each retained `y` with `s_R(y)<=R`, checked the deliberately non-flat weight

\[
W(q)=q^2+3q+1.
\]

The identity

\[
\sum_{q\mid y}c_R(q)\mu(y/q)W(q)=\mu(y)W(1)
\]

had zero failures for all tested `R`.

A separate test with a decomposition-sensitive deformation

\[
W(s,h)=s+h
\]

produced compressed coefficients different from `c_R`, confirming at finite level that such weighting changes the selector unless compensated by other packets.

An initial attempt used `sympy`, which is not installed in the Local Shell environment and failed before any computation; the successful check used a self-contained factor/divisor/Möbius routine. No project file was written by either check.

The finite test is evidence only; the proof is the exact divisor argument above.

## 10. Pre-write repository status

Captured `git status --porcelain=v1 -uall` before creating G281 files. The workspace already contained a very large set of unrelated untracked/shared files from the multi-child research project. This means global cleanliness is not a meaningful scope test.

The G281 scope audit will therefore use:

1. Local Shell write history for this logical session;
2. exact path inspection under `outputs/G281/`;
3. `git status --short -- outputs/G281`;
4. no Git mutation, reset, clean, commit, or push.

## 11. Working conclusion

The natural `q=sh` divisor family does **not** supply a new averaging variable on the hard selector-retained support, even if one deliberately avoids any theorem stable under q-localization.

The reusable statement is stronger:

> Any multiplier that sees `(s,h)` only through `q=sh` collapses exactly to the q=1 atom on every retained share `s_R(N-dk)<=R`, regardless of smoothness or of the post-Type-I gcd threshold. A decomposition-sensitive multiplier can produce extra q terms only by changing the selector, or as an artificial packetization whose extra coefficients cancel at the same q when the exact selector is reassembled.

The only unresolved cross-q possibility left is global cancellation across **different additive shares** in the one fixed full `c_R` aggregate. That is still a fixed-target affine two-Möbius problem and is not estimated here.

Goldbach remains OPEN.

## 12. Final freeze and scope audit

Final validation completed after `RESULT.md` readback:

- `RESULT.md` was not edited after its full verification readback.
- Frozen SHA-256: `e8df8d27b416b9914af85f120e51aa28c5d581df0aebc46720e421e5b5454080`.
- `RESULT.sha256` stores the same digest and an independent `Get-FileHash -Algorithm SHA256` comparison exited 0.
- `RESULT.md` was set read-only; the hash remained unchanged after the attribute change.
- Exact child-owned file set at freeze: `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- Scoped Git status: `?? outputs/G281/`; the pre-write global status already contained extensive unrelated concurrent changes, so global cleanliness is not attributed to this child.
- Goldbach-workspace mutation calls from this logical session created/updated only `outputs/G281/TRACE.md`, `outputs/G281/RESULT.md`, and `outputs/G281/RESULT.sha256`. The required LWS bind/completion bookkeeping occurs in the separate LWS durable registry/repository by explicit user instruction.
- No Lean/lake command and no push were used.

The frozen RESULT is ready to be supplied to LWS as completion reference `sha256:e8df8d27b416b9914af85f120e51aa28c5d581df0aebc46720e421e5b5454080`.
