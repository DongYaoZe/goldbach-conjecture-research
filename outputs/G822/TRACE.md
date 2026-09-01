# G822 TRACE — mask-aware h-Poisson after coherent G790 contraction

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g822-260901`  
Logical session: `s_c80162d19ffb6d3e65416852`  
Write scope: `outputs/G822/` only

## T00 — protocol and durable session

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G822.md`. Started a fresh Local Shell logical session in Goal mode and bound durable child `goldbach-g822-260901` to session `s_c80162d19ffb6d3e65416852`.

Hard rules retained:

- fixed adversarial even `N` throughout;
- no target average;
- preserve physical Mobius/kappa/root-number signs and one-count chronology;
- retain `(h,s)=1` exactly;
- no Lean/lake;
- no push;
- all task-owned writes under `outputs/G822` only;
- Goldbach remains open unless a complete proof is independently audited.

No installed Local Shell agent skill was relevant to this mathematical task.

## T01 — frozen evidence check

Read and hash-validated the three task-named comparison results:

- G790 RESULT: `4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252`;
- G718 RESULT: `56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`;
- G789 RESULT: `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`.

All three RESULT files were read-only and their sidecars matched.

Also read the exact G742 pre-Poisson cell and G571 descendant common-frequency formulas. No unfinished sibling result was used positively.

No external theorem is needed for the new G822 claim.

## T02 — identify the G790 divisor complement with the old projector variable

G790's exact kernel is

`K_r(z)=mu(r) sum_{D|r} 1/phi(r/D) e_D(overline(r/D) bar z)`.

Set `v=r/D`. For physical `z=s u overline(Nh)`, `u=p1p2`, the phase becomes

`e_D(bar v N h overline(su))`.

This is already the exact pre-Poisson primitive-projector phase of the G718 clean state, with projector/common-frequency factor `v` and true incidence modulus `D`.

This was the first central finding: the G790 coherent contraction has not removed the G718 state; it has summed it into a reciprocal-divisor basis.

## T03 — masked finite Fourier transform

For `(D,s)=1`, computed the finite Fourier transform of

`1_{(h,s)=1} e_D(Ah)`

over one period `Ds`:

`sum_{x mod Ds,(x,s)=1} e_D(Ax)e_{Ds}(-kx) = D 1_{k=As (mod D)} c_s(k)`.

Therefore

`sum_{(h,s)=1} W(h/H)e_D(Ah)`

`= (H/s) sum_{k=As (mod D)} c_s(k) hat W(Hk/(Ds))`.

No positivity is used; this is exact finite Fourier algebra plus ordinary Poisson.

## T04 — apply masked Poisson to G790

For

`A = bar v N overline(su) (mod D)`,

the congruence becomes

`k = bar v N bar u (mod D)`,

hence

`D | N-vku`.

Set `j=vk`. Since `q=svD`,

`Hk/(Ds)=Hj/q`.

So the common dual variable has the same physical `J=Q/H` scale as the maintained M2 frontier.

On the unit layer `(k,D)=1`, hence no critical `k=0` mode exists for `D>1`.

## T05 — Ramanujan/gcd state and coefficient match

Write

`g=(s,k)`, `s=gw`, `k=g ell`.

Squarefreeness gives

`c_s(k)=mu(w)phi(g)`.

Then

`q=vgwD`, `j=vg ell`,

so

`(q,j)=vg`, `q/(q,j)=wD`, `(ell,wD)=1`.

Including the exact physical inducing-lift coefficient `1/phi(s)`, the post-Poisson G790 coefficient (common `H` removed) is

`mu(r)c_s(k)/(s phi(s) phi(v))`.

Algebra gives

`= mu(wD)/(vg) * mu(v)v/[w phi(v)phi(w)]`,

which is exactly G718 (718.18).

The sign audit is important: `mu(w)` is produced by the Ramanujan sum. It is not the old lift Mobius sign, which had already canceled in the hostile-certified conductor decomposition.

## T06 — centering and G789 active split

Let `M=N-ju`. The true incidence modulus is `D`, and its principal baseline is `1/phi(D)`.

The centered clean state is

`mu(v)mu(w)/(s phi(v)phi(w)) * mu(D)(1_{D|M}-1/phi(D))`.

For `D=xy`, exact CRT expansion gives

`mu(D)(1_{D|M}-1/phi(D))`

`= sum_{xy=D,x>1} mu(x) Delta_x(M) mu(y)/phi(y)`.

This is exactly the clean specialization of G789's active-subset formula.

## T07 — restore G571 descendants

Because G790's coherent transform was performed inside one fixed legal descendant cell, the frozen G571 target/coprimality coordinates are external to the transform and can be restored exactly.

Using G789 notation:

`q=A t c v g w D`,

`j=A v g ell`,

`Gamma=A v g`.

The incidence is

`D | N/A-vg ell u`,

and the exact coefficient is the G789 coefficient with `mu(A)mu(t)` and `1/(tc)` restored.

No sign is duplicated.

## T08 — hard-collar invariance

Apply frozen G789's proved effective-small-active deletion:

`Gamma x <= J L^{-B}` is arbitrary-fixed-log negligible.

For a survivor,

`Gamma x > J L^{-B}`.

Since `q=Gamma t c w x y ~ Q`,

`tcwy=q/(Gamma x) << H L^B`.

Thus the hard collar is literally the frozen G789 collar. The G790 coherent contraction changes the basis, not the collar.

## T09 — no-double-count conclusion

The same exact linear packet now has two continuations:

1. stay in the G790 inverse-prime/divisor basis and apply the prime-Kloosterman theorem before positive restoration;
2. mask-Poisson `h`, recovering the G718/G789 incidence and hard collar.

These are alternative orderings. No argument found permits multiplying the G790 fixed-power saving with the G789 active-collar saving as if they were independent.

This does not refute G790. It identifies exactly where G790's candidate breakthrough lives: in choosing continuation (1) rather than returning to continuation (2).

## T10 — diagnostic checker

Created `outputs/G822/CHECKER.py` to test:

- masked finite Fourier identity;
- coefficient equality with G718;
- gcd state map;
- active-subset identity;
- full descendant collar algebra.

The first version used an unnecessarily large quadratic Fourier grid and hit the shell 60-second timeout without output or assertion failure. The grid was reduced to a representative exact sample; no mathematical identity changed.

Successful run:

```text
PASS masked finite Fourier cases=1377 maxerr=7.406e-13
PASS G790-to-G718 coefficient/gcd cases=288
PASS active-subset identities=771
PASS collar algebra cases=192
G822 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)
```

The checker is diagnostic only; all infinite/exact identities are proved symbolically in RESULT.

## T11 — final mathematical classification

New G822 proved content:

1. exact mask-aware h-Poisson transform of the coherently contracted G790 divisor kernel;
2. exact incidence `D|N-vku` and common frequency `j=vk`;
3. exact Ramanujan/gcd state `(q,j)=vg`, `q/(q,j)=wD`;
4. exact equality of the post-Poisson G790 coefficient with G718 (718.18);
5. exact reassembly into the G789 active-subset state after centering;
6. exact invariance of the full descendant G789 hard collar;
7. no-double-count warning between the G790 prime-estimate route and G789 h-Poisson route.

Still not proved by G822:

- a new extra-log theorem on the G789 hard collar;
- a new joint theorem combining G790 prime cancellation with G789 active cancellation;
- global hostile/integrator promotion of the G790 candidate into a complete M2 deletion;
- binary Goldbach.

## T12 — completion operations pending

After writing RESULT/TRACE:

- rerun checker and py_compile;
- save checker output;
- scan control bytes;
- run scoped git diff/status validation;
- run task-local secret scan if available;
- freeze RESULT.md read-only;
- write RESULT.sha256 from frozen bytes and recheck;
- mark durable child complete with the frozen hash;
- finish Goal/session.


## T13 — final freeze and pre-completion validation

Final task-owned checks completed before durable child completion:

- `python -m py_compile outputs/G822/CHECKER.py`: PASS; generated `__pycache__` removed;
- exact diagnostic checker rerun: PASS, with output preserved in `checker.txt`;
- byte-level control-character scan of RESULT/TRACE: zero non-whitespace control bytes;
- `git diff --check -- outputs/G822`: PASS;
- scoped `git status --short -- outputs/G822`: only the task-owned untracked `outputs/G822/` tree;
- Local Shell `secret_scan` on `outputs/G822/**`: zero findings;
- `RESULT.md` frozen read-only;
- frozen RESULT SHA-256:

`b5e40c4828d1f8e9cfb6c1aa50cf8c1c9314a0875d7bdb3596979050d87722c8`;

- `RESULT.sha256` matches the frozen bytes exactly.

The mathematical status is unchanged by finalization: exact G790 -> G718/G789 reassembly is proved, the active hard collar is unchanged under later mask-aware h-Poisson, no independent double-count of G790 and G789 savings is justified, global M2 promotion still awaits hostile/integrator audit, and binary Goldbach remains OPEN.


## T14 — durable completion receipt

LWS durable child completion succeeded:

- `child_task_id`: `goldbach-g822-260901`;
- `durable_task_status`: `completed`;
- `completion_ref`: `sha256:b5e40c4828d1f8e9cfb6c1aa50cf8c1c9314a0875d7bdb3596979050d87722c8`;
- `generation`: `0`;
- `protocol_revision`: `1`;
- `legacy_task_state`: `COMPLETED`.

No files outside `outputs/G822/` were written by this child. No Lean/lake and no push were used. Goldbach remains OPEN.
