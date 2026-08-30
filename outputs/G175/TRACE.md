# G175 TRACE

## Durable session

- Durable child task: `goldbach-g175-260829`
- New Goal-mode logical session: `s_4594f95fcc040a9411de6fde`
- Active run: `r_f8d40ac04d23b6974d4be47d`
- Binding succeeded from the LWS repository with:
  `cmd /c "set PYTHONPATH=src&& python -m lws child-bind-session goldbach-g175-260829 --session-id s_4594f95fcc040a9411de6fde"`

## Protocol and task

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G175.md` before substantive audit work. Honored the task constraints: write ownership restricted to `outputs/G175`; no Lean; no `lake`; no push.

## Local cited inputs read

SHA-256 fingerprints recorded during the audit:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G175.md` — `ce19c67ce177e69ccf95c4f5f43e1c5d947d6439deabf4b7c7737bf763d9b39d`
- `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md` — `2362b63ac798318b0e6d64761c437e41111e69d5d93c9619b9f44b3e8bb05a9e`
- `synthesis/PARENT_ROUTE_090_high_high_short_factor_second_moment_target.md` — `7a01b322984d3dd808ff9b10e51e7f050031274813b412c5ed9716b9a79f0f2b`
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md` — `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`
- `outputs/G167/RESULT.md` — `08b85fdca345df4623a34fb1f8c5277822b6f23ce23b4a92d480b608c5e6bf74`
- `outputs/G168/RESULT.md` — `1e9c7cd4af179a5a2685fa75aafed42f52fee3ac536ad3b349f38fabe040ec77`
- `outputs/G169/RESULT.md` — `609be6eff28b0e6ba3056bf9b2b75dba28d99ea7a5101ab34607059db59ab92a`

Also inspected the corresponding G167–G169 traces and prior G69/G71/G87 Banks–Shparlinski source notes for comparison, while re-deriving the G175 verdict independently.

## Primary source audit

### Full arXiv primary text

Opened `https://arxiv.org/html/2506.08787` in the Local Shell persistent browser and read the full primary HTML.

Checked directly:

1. Title/authors and arXiv version: *Multiple sums with the Möbius function*, William D. Banks and Igor E. Shparlinski, arXiv:2506.08787v1, 10 June 2025.
2. General sum: `f(n1)+g(n2)+P(n3)=M` with bounded outer weights and integrand `mu(n1 n2 n3)`.
3. Theorem 2.1: outer intervals `[1,A]`, `[1,B]`, third interval `[1,H]`, condition `log H >= (log max(A,B))^epsilon`, bound `(A+B)H(log H)^(-J)` for arbitrary fixed `J`.
4. Theorem 2.4: third-variable short interval `(X,X+H]`, ordinary polynomial phase, threshold `H >= X^(5/8+epsilon)`.
5. Section 7.6: restricted-third-variable ternary sum `n1+n2+n3=N`, `n3<=H`; unconditional physical range down to `H >= exp((log N)^epsilon)`.
6. The paper explicitly states that `H=1` / the binary analogue remains out of reach.
7. Proof of Theorem 2.1: the decisive logarithmic cancellation is obtained from one-variable Möbius exponential-sum bounds in the genuinely varying third coordinate.

### Current formal QJM record

Resolved DOI `10.1093/qmath/haaf049` through the Local Shell browser. The Oxford article and direct PDF endpoints were Cloudflare-blocked (HTTP 403), so I do not claim to have read an inaccessible journal PDF. I then queried the current DOI metadata via Crossref in the same Local Shell browser.

Verified:

- *The Quarterly Journal of Mathematics*, volume 77, issue 1;
- pages 109–127;
- online publication 2026-01-16;
- print publication 2026-04-15;
- DOI `10.1093/qmath/haaf049`;
- the version-of-record abstract retained the statement that binary versions remain out of reach and that the partial progress comes from restricting the third variable.

Thus the theorem-level audit is grounded in the full primary arXiv text, with the formal QJM record used to verify current publication metadata and the persistence of the binary qualification.

## Independent mathematical checks

### Route090 lattice normalization

Re-derived:

- `g=(b,d)|N`;
- `b=g b0`, `d=g d0`;
- `a=a_*+d0 t`, `c=c_*-b0 t`;
- `T_g ~ N g/(BD)`;
- if `BD=N^(1-delta)`, generic `T=N^delta`;
- diagonal aggregate is order `N` up to divisor/polylog factors;
- trivial full second moment is order `N^2/(BD)=N T` up to divisor factors.

### Exact binary-slice test

Used the source-legal linear polynomial `P(n3)=Q(n3-1)` with `Q` larger than the target, forcing only `n3=1` to solve the equation. Theorem 2.1 still pays `(A+C)H(log H)^(-J)`. Since `H/(log H)^J -> infinity` for every fixed `J`, this does not yield a useful binary estimate. The same remains true under generous relabeling of the valid lattice into outer intervals of length `T`.

### Moving-target test

With `P(h)=h-1`, the theorem controls a signed average over targets `N-(h-1)`, not the fixed target `N`. No slice-extraction or deconvolution theorem is supplied.

### Varying short-factor test

Tried to identify `b` or `d` with the theorem's third variable. The products `ba` and `dc` are not additively separable across independent source coordinates. Fixing `b,d` makes the slopes legal but leaves the binary problem. Pair encoding has injectivity/multiplicity and normalization costs and still does not provide an `L^2` average over `(b,d)`.

### Second-moment near-match

Constructed an explicit source-legal encoding:

- parameterize a fixed `(b,d)` lattice by `t`, length `T`;
- split `t1>t2`, let `h=t1-t2`;
- label the two outer copies by two disjoint prime sets above `T`, with maximum label `X << T log T`;
- define `f(p_t)=t`, `g(q_s)=-s`, `P(h)=-h`, `M=0`;
- put the entire Route endpoint sequence `F(t)` in the arbitrary bounded outer weights.

Then `mu(p_t q_s h)=mu(h)`, and Theorem 2.1 with a fixed source `epsilon<1` gives, after absorbing the label overhead into its arbitrary log-saving parameter,

`sum_{t1>t2} F(t1) conj(F(t2)) mu(t1-t2) <<_J T^2 (log T)^(-J)`.

This is a genuine theorem application. It is not Route090 because Route090 requires weight `1` on the difference variable, and Banks–Shparlinski has no arbitrary third-variable weight that can cancel `mu(h)`. Nonsquarefree differences are also deleted by the source Möbius factor but remain in the desired second moment.

### Exponent comparison

- Power box: `T=N^delta`; idealized weighted aggregate `N T(log T)^(-J)=N^(1+delta)(log N)^(-J)`, not the requested `N(log N)^C` second moment.
- Fixed logarithmic collar: `T=(log N)^K`; idealized weighted aggregate `N(log N)^K(log log N)^(-J)`, so no fixed `J` reduces the `log N` exponent and Cauchy gives only `log log` savings.
- Exact root `T=O(1)`: no new saving; already the Route088/BC boundary.

RESULT.md explicitly notes the nuance that arbitrary `J` could hypothetically yield a final logarithmic gain after Cauchy in a fixed power box if the theorem controlled the correct unweighted statistic. It does not. This prevents overstating the quantitative objection.

## Write history

The first attempted combined Python write failed **before any result file was written** because braces in TRACE Markdown were interpreted by a Python f-string. A directory listing immediately afterward confirmed `outputs/G175` was empty. I then switched to direct UTF-8 file writes.

Only these workspace artifacts were created by this child:

- `outputs/G175/RESULT.md`
- `outputs/G175/TRACE.md`

No Lean command was run. No `lake` command was run. No git push was run.

## RESULT hash

`SHA-256(outputs/G175/RESULT.md) = ae52ded6595f7f41dc74d57290c78882505f497bd2b3cc5627ca0ee72ff1d716`
