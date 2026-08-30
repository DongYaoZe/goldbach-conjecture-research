# G47 TRACE — hostile audit of Route014 budgeted one-hole extremizer

Date: 2026-08-28
LWS child: `goldbach-g47-260828`
Durable session: `s_50b94ec789b845e916935205`

Write scope: `outputs/G47/` only. The shared protocol asks for `audit/ACTIVITY.jsonl`, but the child packet's stricter isolation rule forbids writes outside `outputs/G47`; therefore all child mathematical activity is recorded here.

## 0. Inputs read

- `00_RESEARCH_PROTOCOL.md` SHA256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G47.md` SHA256 `7a8f5455240aba9ce756c47d522ac0134d7ecf086c0f614d47cee4cccec9a6d4`
- `synthesis/PARENT_ROUTE_014_budgeted_one_hole_extremizer.md` SHA256 `40a831a9ac5343e826490c815cce9e9ca254bbe5d4c6b73194de5e5b636df46c`
- `synthesis/PARENT_ROUTE_013_one_hole_extremizer.md` SHA256 `db15c3df5d64eadccadec74393f4be08e50a7cb890a7905d953b42fec0c27651`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md` SHA256 `fd1e9952719cc89fb19bc0ee4a96eabdd0a4d03c1be894fa53aa74e762d8c980`
- `synthesis/PARENT_ROUTE_012_margin_support_coupling.md` SHA256 `a7406875d549323be900eb0f05bf69b56b7ebe2c5edbca5e6e5eff8624db18fe`
- `outputs/G46/RESULT.md` SHA256 `cf4105a36c38a5e3334b5fb8154411f53f8808873272fc2657e8f740dc31df4f` (prior hostile audit of Route013)

No Lean/lake compilation. No push.

## 1. First-pass audit map

Route014 defines, for fixed odd prime `q` and support-log budget `X`,

\[
M(q,X)=\inf_D F(D),\qquad
\sum_{p\in D}\log p\le X,
\]

under the least-missing constraint `p<q => p in D`, `q notin D`.

Targets:

1. Does deletion/exchange preserve the q-constraint and budget?
2. Does descent to a feasible one-hole prefix imply equality of the global infimum with the feasible-prefix minimum, even if budget is left unused?
3. Exact theta endpoint and the actual-integer substitution `X=log(N/2)`.
4. Uniform cutoff `y_*~min(q^2,Y)` including `Y/q^2->1`.
5. Uniform two-source expansion of `1-b_qB_y^+` when the q-hole and prime-tail terms are very unbalanced.
6. Transfer from the relaxed support minimum to an actual integer `N`, and comparison with Routes010/013.

## 2. Budget-preserving descent: preliminary derivation

Take an inversion above q:

\[
q<p<r,\quad p\notin D,\quad r\in D,
\]

and `D_0=D\setminus{r}`.

- If `F(D_0)<=F(D)`, deletion removes `r`, does not touch any prime `<q`, does not insert `q`, and changes budget by `-log r<0`.
- Otherwise adding `r` to `D_0` was beneficial, hence `A(D_0)>T_r`. Since `T_p<T_r`, Route010's audited exchange lemma gives
  `F(D_0 union {p})<F(D_0 union {r})=F(D)`. The budget changes by `log p-log r<0`.

Thus every move preserves the exact least-missing-q constraint and weakly lowers both objective and support budget. Starting from a finite support, the same lexicographic termination measure as G46 works: number of included primes above q, then sum of their prime ranks.

No flaw found here.

## 3. Does unused budget break the global-minimum reduction?

Potential attack: descent may delete a prime and stop at a prefix far below the budget endpoint. Could a non-prefix with fuller budget beat every feasible prefix, while its descent lands at a prefix with unused budget?

Answer: no. Let `P_feas` be the set of feasible one-hole prefixes and `S_feas` all feasible supports. Since `P_feas subset S_feas`,

\[
\inf_{S_feas}F\le \min_{P_feas}F.
\]

Conversely the descent maps every `D in S_feas` to some `P(D) in P_feas` with `F(P(D))<=F(D)`. Hence

\[
\min_{P_feas}F\le F(P(D))\le F(D)
\]

for every feasible `D`, so `min_{P_feas}F<=inf_{S_feas}F`. Therefore equality holds. The terminal prefix need not saturate the budget. The minimization is over *all* feasible prefixes, not only the longest one.

The only missing side condition in the parent setup is feasibility of the forced prefix below q: for arbitrary `(q,X)` one needs

\[
X\ge \sum_{3\le p<q}\log p=\vartheta(q^-)-\log2.
\]

Otherwise the admissible set is empty. For an actual integer with least missing q this feasibility is automatic.

## 4. Exact theta budget endpoint

For a one-hole prefix through a prime cutoff `y>=q`, the included odd primes are every odd prime `<=y` except q. Therefore

\[
\sum_{p\in D_{q,y}}\log p
=\vartheta(y)-\log2-\log q.
\]

Thus the exact budget condition is

\[
\vartheta(y)-\log2-\log q\le X.
\]

For an actual even integer `N`, `X=log(N/2)=log N-log2`, so cancellation of `-log2` gives exactly

\[
\vartheta(y)-\log q\le\log N.
\]

No missing factor 2 and no missing `log q` found.

If `Y` is the largest feasible prime cutoff, maximality gives the next prime `Y^+` inequality

\[
\vartheta(Y)\le \log N+\log q<\vartheta(Y^+).
\]

Since `q<=(1+o(1))log N`, one has `log q=o(log N)`. PNT and prime-gap-at-relative-scale consequences imply

\[
Y=(1+o(1))\log N.
\]

The parent conclusion is correct for actual feasible sequences with `N,q->infinity`.

## 5. First serious prose inconsistency found

Route014 equation (16) states, in the budget-limited regime `q^2>=log N`,

\[
F(N)\ge(e^\gamma-o(1))\left(\frac1{\log N}+\frac{\log\log N}{q^2}\right).
\]

At the transition `q^2\sim log N=:L`, this becomes

\[
F(N)\ge(e^\gamma-o(1))\frac{1+\log L}{L}
=(e^\gamma-o(1))\frac{1+\log\log N}{\log N}.
\]

But the parent prose immediately says this is "approximately `2e^gamma/log N`". That is false: the leading transition scale is

\[
e^\gamma\frac{\log\log N}{\log N},
\]

with an additive `e^gamma/log N` tail improvement. This is consistent with Route013 because when `q^2=L`,

\[
2e^\gamma\frac{\log q}{q^2}=e^\gamma\frac{\log L}{L}.
\]

So the displayed lower bound is stronger than the mistaken prose description; the error is interpretive/arithmetic, not a failure of the inequality itself.

Next steps: prove the transition-window cutoff carefully, audit uniformity of the two-source margin, and run exact finite budget searches.

## 6. Transition-window proof repair

Route014's sentence for `Y/q^2->1` says that both scales are already `(1+o(1))q^2`, "which is enough" for `y_*~min(q^2,Y)`. By itself this is not logically enough: the minimizer could a priori sit at, say, `0.7q^2` while both the cap and `q^2` are asymptotic.

The missing bridge is available from Route013/G46.

Fix `epsilon>0` and suppose along a subsequence

\[
y_*<(1-\epsilon)\min(q^2,Y).
\]

If `Y<=(1-\epsilon/4)q^2` eventually on a further subsequence, every feasible next-prime addition up to `Y` is beneficial for large q, so the prefix minimum is exactly the endpoint `Y`, contradiction.

Otherwise `Y/q^2->1` (or at least `Y>(1-\epsilon/4)q^2` along the relevant subsequence). Then `min(q^2,Y)=(1+o(1))q^2`, so for large q the alleged minimizer lies below `(1-\epsilon/2)q^2`. PNT supplies primes in a fixed-proportion interval above it but below both the cap and `(1-\epsilon/3)q^2`. Successively adjoining the next primes through such a point strictly lowers F by the uniform Route013 beneficial-addition theorem. Contradiction.

The upper side is simpler. If `Y<=q^2`, then trivially `y_*<=Y=min(q^2,Y)`. If `Y>q^2` and `y_*>(1+\epsilon)q^2`, its last included prime is in the uniformly harmful range, so removing it lowers F. Thus

\[
\boxed{y_*=(1+o(1))\min(q^2,Y)}.
\]

Verdict: the claim survives, but the transition sentence needs the same explicit PNT/beneficial-addition bridge that G46 required for Route013.

## 7. Uniformity of the two-source margin

Set

\[
\delta_q=1-b_q=\frac1{q(q-1)},\qquad
\tau_y=1-B_y^+.
\]

Then exactly

\[
1-b_qB_y^+=\delta_q+\tau_y-\delta_q\tau_y.
\]

Along arbitrary sequences `q,y->infinity`,

\[
\delta_q=\frac{1+O(1/q)}{q^2},
\qquad
\tau_y=\frac{1+o(1)}{y\log y}.
\]

Moreover `delta_q,tau_y->0`, so

\[
\delta_q\tau_y=o(\delta_q)\quad\text{and}\quad
\delta_q\tau_y=o(\tau_y).
\]

Hence the stronger separated statement is valid:

\[
1-b_qB_y^+
=\frac{1+o(1)}{q^2}+\frac{1+o(1)}{y\log y},
\]

with the two `o(1)` terms allowed to be different. No comparability between the two main terms is needed. In particular:

- at `y~q`, the tail term `1/(y log y)` dominates the q-hole term by about `q/log q`;
- at `y~q^2`, the q-hole term dominates the tail by about `2 log q`;
- through the crossover, the exact product cross-term is still lower order than each term separately.

Thus target (5) survives.

## 8. Transfer from relaxed support budgets to actual integers

For an actual even `N` with least missing q, its support `D(N)` satisfies

\[
\sum_{p\in D(N)}\log p\le\log(N/2).
\]

Therefore `D(N)` is one admissible point in the relaxed support problem defining `M(q,log(N/2))`, so exactly

\[
F(N)=F(D(N))\ge M(q,\log(N/2)).
\]

Prime powers and extra powers of 2 only make the inequality between support-product size and N stricter; relaxing away those powers enlarges the feasible support class and can only *lower* M. Thus the derived margin is genuinely a lower bound for the actual integer, not merely for a fictitious support.

The replacement of the exact cap Y by `log N` is safe: `Y=(1+o(1))log N`, and for positive sequences multiplicative `1+o(1)` perturbations are preserved by `min(q^2,.)`. Hence

\[
y_*=(1+o(1))\min(q^2,\log N).
\]

## 9. Algebraic comparison with Routes010 and 013

Let `L=log N` and, in Regime B, `r=q^2/L>=1`. Ignoring the common `e^gamma-o(1)` factor, the Route014 leading expression is

\[
\frac1L\left(1+\frac{\log L}{r}\right).
\]

Route010 gives `1/L`. Route013 gives

\[
\frac{2\log q}{q^2}
=\frac1L\frac{\log L+\log r}{r}.
\]

The new expression exceeds Route010 trivially. Its difference from Route013 is

\[
\frac1L\left(1-\frac{\log r}{r}\right)>0
\]

because `log r/r<=1/e<1` for `r>=1`. Therefore the simultaneous q-hole + tail expression really does strictly improve the maximum of the two older leading bounds throughout Regime B (for growing parameters where the asymptotics apply).

However, at `r=1` the improvement over Route013 is only the additive tail `e^gamma/L`; the total is `(e^gamma/L)(1+log L)`, not `2e^gamma/L`. This confirms the prose error identified in Section 5.

## 10. Reproducible finite falsification suite

Created `outputs/G47/audit_checks.py` and ran it with Python. No Lean/lake commands were used.

The first implementation of the transition scan naively rebuilt a large support for every prefix and would have been unnecessarily expensive. I repaired the harness before execution by caching prefix `a_p` products and suffix `b_p` products; this is a computational-harness optimization, not a mathematical change.

Final run summary:

```text
prime sieve limit=2000000, pi=148933
budget-prefix exhaustive q=3,5,7,11,13: 16 support-product caps each, all passed
random descent: 1000 trials, 3639 deletion/exchange operations passed
transition prefix scans q=47,97,199,307,499,701: no contradiction to y*/min(q^2,Y)->1
uniform margin scans: exact/(delta+tau) -> 1 across tail-dominant and hole-dominant regimes
Regime-B algebraic comparison: new leading expression > max(Route010,Route013) on all tested r
all G47 finite falsification checks passed
```

Selected transition data (the slow convergence is itself useful adversarial evidence):

- q=47, unconstrained/cap-above-threshold `y_*/q^2 ~ 0.863`;
- q=199, ratio `~0.909`;
- q=499, ratio `~0.930`;
- q=701, ratio `~0.942`.

This is consistent with a next-order threshold shift of relative size about `1/log q`, so the parent must not silently interpret `(1+o(1))q^2` as a numerically tight finite-q statement.

For caps far below q^2 (e.g. `Y~0.55q^2` or `0.80q^2` in the tested q range), the finite optimizer was exactly the budget endpoint. Near the transition, the optimizer can sit below the cap even when `Y<q^2` for modest q (e.g. q=47, `Y~0.95q^2`), confirming again that Route014's claims are asymptotic and require the stated sufficiently-large-q qualifier.

The two-source scans also show why one should not demand comparable summands: for y=q the tail dominates strongly, whereas at y=q^2 the q-hole dominates; nevertheless the exact identity differs from `delta+tau` only by the tiny cross term.

Finite computations are evidence/falsification attempts only, not proof of the asymptotic theorem.

## 11. Error precision: the displayed Route014 asymptotic is too coarse to certify every claimed "strict" additive improvement

A second hostile point is about *precision*, not sign.

Route014 states only

\[
M(q,X)=(e^\gamma+o(1))\left(\frac{\log y_*}{q^2}+\frac1{y_*}\right).
\]

At the transition `q^2~y_*~L=log N`, the first term is `~log L/L` while the additive tail is only `1/L`. A generic multiplicative `o(1)` error on the whole bracket can be much larger than `1/L`. Therefore, **from equation (14) at its stated precision alone**, one cannot rigorously advertise the `+e^gamma/L` term as a quantitatively separated improvement over Route013's leading `e^gamma log L/L` lower bound. The nominal main expressions are ordered, but the lower-order positive gap may be swallowed by the unspecified `o(1)`.

This is repairable with a stronger expansion.

## 12. Stronger two-parameter expansion isolating the tail

Let `t=y_*`. In the actual-integer application, the cutoff theorem gives

\[
t=(1+o(1))y,\qquad y=\min(q^2,\log N),
\]

so in particular `t<=(1+o(1))q^2` and `t->infinity` when `q->infinity`.

Use the exact local cancellation

\[
\mathfrak S_{\rm pref}(t)
=\left(\prod_{p\le t}(1-1/p)^{-1}\right)
\left(\prod_{p>t}\left(1-\frac1{(p-1)^2}\right)\right).
\]

The same standard strong Mertens-product remainder invoked in G46 gives

\[
\prod_{p\le t}(1-1/p)^{-1}=e^\gamma\log t+o(1).
\]

The convergent `C_2` tail changes this by `O(1/t)=o(1)`. Also

\[
1/a_q=1-\frac1{q-1},
\]

and because `\log t=O(\log q)` under `t<=(1+o(1))q^2`, division by `a_q` changes the singular factor by `O(log q/q)=o(1)`. Hence

\[
\frac{\mathfrak S_{\rm pref}(t)}{a_q}=e^\gamma\log t+o(1).
\]

For the margin,

\[
\delta_q:=1-b_q=\frac1{q^2}+O(q^{-3}),
\qquad
\tau_t:=1-B_t^+=\frac{1+o(1)}{t\log t},
\]

and

\[
1-b_qB_t^+=\delta_q+\tau_t-\delta_q\tau_t.
\]

Multiplying term by term:

\[
\frac{\mathfrak S_{\rm pref}(t)}{a_q}\,\delta_q
=e^\gamma\frac{\log t}{q^2}+o(1/t),
\]

because `t=O(q^2)` and `t\log t/q^3=o(1)`. Also

\[
\frac{\mathfrak S_{\rm pref}(t)}{a_q}\,\tau_t
=\frac{e^\gamma}{t}+o(1/t),
\]

while the cross term is `O(1/(q^2t))=o(1/t)`. Thus

\[
\boxed{
M(q,X)=e^\gamma\frac{\log t}{q^2}+\frac{e^\gamma}{t}+o(1/t).
}
\]

Since `t/y->1`, replacing `t` by `y` changes `log t/q^2` by `o(1/q^2)=o(1/y)` and `1/t` by `o(1/y)`. Therefore the actual-integer form can be sharpened to

\[
\boxed{
M(q,\log(N/2))
=e^\gamma\frac{\log y}{q^2}+\frac{e^\gamma}{y}+o(1/y),
\qquad y=\min(q^2,\log N).
}
\]

This stronger form makes the additive tail contribution mathematically visible rather than hidden inside a relative `o(1)`.

Classification: the original leading two-parameter formula survives using standard Mertens/PNT; the stronger additive expansion is literature-strength because it uses a strong Mertens-product remainder (the same type already cited by G46).

## 13. Correct transition statement and comparison after the precision repair

Put `L=log N` and suppose `q^2~L`. Then the sharpened expansion gives

\[
\boxed{
M=e^\gamma\frac{\log L+1}{L}+o(1/L)
=e^\gamma\frac{\log\log N+1}{\log N}+o(1/\log N).
}
\]

This is the correct replacement for Route014's sentence "approximately `2e^gamma/log N`".

There is an additional comparison nuance. G46 sharpened the *unbudgeted* Route013 minimum itself to

\[
M(q)=\frac{2e^\gamma\log q+e^\gamma+o(1)}{q^2}.
\]

At the exact scale `q^2~L` where the budget is just at the unconstrained threshold, Route014's `+e^gamma/L` tail is therefore not a new second-order phenomenon relative to the later G46 sharpening; it is the same prime-tail term. The genuine budget effect appears when the cap binds below the unconstrained minimizer.

For `r=q^2/L>1`, compare the sharpened budget expression with the sharpened unbudgeted Route013 expression (both normalized by `e^gamma/L`):

\[
B_{014}=1+\frac{\log L}{r},
\qquad
B_{013}=\frac{\log L+\log r+1}{r}.
\]

Their difference is

\[
1-\frac{\log r+1}{r}=\frac{r-1-\log r}{r}\ge0,
\]

with equality only at `r=1` and strict positivity for fixed `r>1`. This is the clean second-order formulation of the budget gain.

If one compares only the *leading* parent Route013 formula without G46's second term, the nominal Route014 expression is strictly larger for every `r>=1`; but the parent Route014's original coarse `(e^gamma+o(1))` precision does not by itself resolve the lower-order gap when the ratio tends to 1.

## 14. Literature check for the strong Mertens remainder used in Section 12

I independently checked the cited error strength on the web. A 2024 Ramanujan Journal paper states, explicitly citing Dusart [Theorem 5.9, p.245], that for `x>=2,278,383`,

\[
\prod_{p\le x}(1-1/p)^{-1}
=e^\gamma\log x\left(1+O^*\left(\frac1{4\log^3x}\right)\right).
\]

This implies the additive form

\[
\prod_{p\le x}(1-1/p)^{-1}=e^\gamma\log x+O(1/\log^2x)=e^\gamma\log x+o(1),
\]

which is more than sufficient for the stronger two-parameter expansion above.

Bibliographic provenance already present in G46: Pierre Dusart, *Explicit estimates of some functions over primes*, Ramanujan Journal 45 (2018), 227–251, DOI `10.1007/s11139-016-9839-4`, Theorem 5.9. A secondary independent verification is the Ramanujan Journal article *Asymptotics of reciprocal supernorm partition statistics*, Lemma 4.3, which quotes that theorem and derives the reciprocal-product error.

## 15. Operational failures preserved

- First attempt to run `python -m lws child-complete --help` from the Goldbach workspace failed with `No module named lws`. Cause: wrong cwd; repaired by rerunning from `D:\Documents\tools\localshell-web-supervisor` with `PYTHONPATH=src`.
- One Local Shell `file_grep` call against the LWS repo failed with a Windows `FileNotFoundError`; no mathematical data were lost.
- Fallback attempt to use `rg` failed because ripgrep is not installed in the connector environment. Replaced with native PowerShell `Get-ChildItem -Recurse | Select-String`, which located the scheduler documentation and confirmed that an explicit artifact/hash marker is a valid completion reference.

These were tooling issues only; none affected the mathematical audit.

## 16. Durable completion

Final `RESULT.md` SHA256:

`bf072828beffad39e5adea114bc7748d873224917575d3ff9fc81b1a0e0a1889`

Persisted in `outputs/G47/RESULT.sha256` and used as the LWS completion reference:

`sha256:bf072828beffad39e5adea114bc7748d873224917575d3ff9fc81b1a0e0a1889`

`lws child-complete goldbach-g47-260828` returned `durable_task_status=completed` and `legacy_task_state=COMPLETED`.
