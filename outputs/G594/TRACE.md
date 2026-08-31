# G594 TRACE

Date: 2026-08-31
Durable child: `goldbach-g594-260831`
Logical session: `s_5181034bc8c2721c05f27896`

## 0. Session / durable binding

User requested `G594` in the ongoing Goldbach child workflow.

A fresh durable logical session was started in Goal mode:

- session: `s_5181034bc8c2721c05f27896`
- label: `Goldbach G594 exploration child`

Initial inference used the previous-day naming convention `goldbach-g594-260830`; LWS correctly rejected it as unknown. I then inspected `tasks/G594_PROMPT.txt` and recovered the exact current id:

`goldbach-g594-260831`.

The Wave24 manifest identifies parent durable task `goldbach-wave24-260831`. The batch had already been registered concurrently; attempted duplicate register/create calls therefore emitted uniqueness errors, but the subsequent bind succeeded:

`goldbach-g594-260831 session=s_5181034bc8c2721c05f27896`.

`child-status` confirms the G594 dispatch is open and bound to this exact logical session.

No browser mutation was needed.

## 1. Protocol / task

Read directly:

- `00_RESEARCH_PROTOCOL.md`
  - SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G594.md`
  - SHA-256 `378afaba9518c0e0dd6a8c74c550eafc09820d787f6ab4da93fb84ade3610f70`
- `tasks/G594_PROMPT.txt`
  - SHA-256 `18b5fb0558f3027122535c4197f27103ef5c733cb685b259d52ab8062f1781bd`

Hard constraints followed:

- fixed adversarial target;
- no target averaging;
- preserve Möbius/kappa signs until a legal positive norm;
- only write under `outputs/G594`;
- no Lean/lake;
- no push;
- primary-source inspection for positive theorem claims;
- Goldbach remains open absent a complete audited proof.

## 2. Project source inventory

Direct structural parents:

- `synthesis/PARENT_ROUTE_243_hostile_certified_repaired_fixed_small_m_M2_near_top_frequency.md`
  - SHA-256 `810e612796e112c59d042662e88a7f4e759b0786876514d43923fc55213a659b`
- `synthesis/PARENT_ROUTE_255_hostile_certified_M2_m3_power2_2adic_localization.md`
  - SHA-256 `15de21e70e8aaed4d24b122be87ee95bba4beef4ce781a79b721a86f7e14a029`

Cited G565--G577 RESULT hashes:

- G565 `a19b9b50681bdebf3e7aa93eee6217ada020c3c58787e1c17e89733186132dfc`
- G566 `96a92668e57437ada21224912e88eb0881f137922185a5b3412a485e15029129`
- G567 `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`
- G568 `f789be7bb4de02e5c17b65a472ced65550a43176a64a5507137bf12aef48cb90`
- G569 `14c5077898b937a5e4cbc6d6aeae97803836c35382ff5975b5a32f8c72886ad4`
- G570 `e42a358536874adc9b2a914c094aaa730666c665b0aef7231d2d3f2ba3e18e10`
- G571 `b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624`
- G572 `cac2ce76dbd141fe9f58ba4b7da6e13c27613034860ce773607fd25db1458ceb`
- G573 `24ef9a144dabf70e22de50b2ae74f19892bf15582012b01f2decc26aed8dfce3`
- G574 `be0e13ba60798d6fc0bcfc4b4d8d7ce2541d478e22e091b11030d9f0dab1bca0`
- G575 `9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`
- G576 `ab2546013a3b4fa0a6a23f3a67309aa2ad9bf42e67f0877b5590ed47f5cb4764`
- G577 `0373c7aaef9d3ce4cb471051e954775fd17be6642f70c6b86febb37a7dc961af`

I checked the opening statements of all G565--G577 results. Only G565 and G577 are direct Route255 evidence; G566--G576 mostly concern parallel M2/H4/U1/M1/I30 routes, so their unrelated conclusions were not imported as premises.

Full G565 and G577 were then read for comparison after the independent Route243 derivation was reconstructed.

## 3. Wright 2608.27732 primary-source audit

Cached source archive supplied by the project:

`outputs/G577/sources/wright_2608.27732v1_source.tar`

SHA-256:

`493e1e72fd66dce080f5e24cef7f358ae729e270bb65bec53b568f117477eee8`

Independently unpacked under the G594-owned directory:

`outputs/G594/sources/wright/b-c_subdyadic_6_8-19.tex`

SHA-256:

`9ff5963ea621d44d980bd8d07a2994e93e9e0f66ef2a3e69c5a33efc28b24769`

Directly inspected the primary TeX around the theorem statements.

Wright restates the predecessor hypotheses:

- real `alpha_m`, `beta_n`;
- dyadic support `[M,2M]`, `[N,2N]`;
- fixed `k>=1` with `|alpha_m|<=tau_k(m)`, `|beta_n|<=tau_k(n)`;
- `beta` Siegel--Walfisz.

Wright's theorem labelled `FRch` states arbitrary-log discrepancy uniformly in

`N^34 X^(-17+epsilon) <= Q <= N X^(-epsilon)`

and `1<=|a|<=X`.

No positive attachment is made without these hypotheses.

## 4. Independent Route243 -> Route255 derivation

Route243 gives, after exact `h` coprimality expansion:

- `d=cd'`, `h=ct`;
- squarefree sign `mu(d)mu(c)=mu(d')`;
- Poisson amplitude `H/c`;
- `d'~D/c`;
- dual scale `(D/c)/(H/c)=K=D/H` independent of `c`;
- incidence `d' | N0 ∓ m0 k p1 p2`.

Specialized:

`m0=3`, `N0=2^j`, `D=Q/3`.

Because the full physical modulus `3d` is squarefree, `(d,6)=1`. Thus every `d'` is odd and prime to 3.

### Unit support

If a prime `r|d'` divided `k`, `p1`, or `p2`, the incidence would force `r|2^j`; contradiction because `r` is odd.

Therefore `(k p1 p2,d')=1` exactly.

### Resonance

`2^j=±3kp1p2` would force `3|2^j`; impossible.

### Mod 3

`2^j∓3kp1p2 ≡ 2^j ≡ ±1 (mod 3)`, so the full difference is prime to 3.

## 5. Exact 2-adic identity

For nonzero `k`, let `t=v2(k)` and `k=2^t k0`, `k0` odd.

The repaired live collar has `|k|=K N0^o(1)=N0^(1-beta+o(1))`, so `t<j` for large targets. The prime variables are odd.

Exact factorization:

`2^j ∓ 3kp1p2 = 2^t (2^(j-t) ∓ 3k0p1p2)`.

The parenthesis is odd. Therefore

`v2(2^j∓3kp1p2)=t`.

Since `d'` is odd, the divisor condition is equivalent to

`d' | 2^(j-t) ∓ 3k0p1p2`.

Finite diagnostic, both signs:

- checked 357,632 tuples;
- no resonance found;
- exact `v2` identity held throughout.

The proof is algebraic; the finite check is diagnostic only.

## 6. Literal `+1` endpoint / all-c ledger

Use upper collar `|k|<=K L^C0`, `L=log N0`.

For `2^T|k`:

`#k << K L^C0 / 2^T + 1`.

For one `c` layer the absolute incidence ledger is

`(H/c)(D/c)(#k)(U/(D/c)+1)`

up to fixed logarithmic losses.

Because `U=QH=3DH`, `U/(D/c)~cH`.

Using `K=D/H`, expansion gives exactly four scales:

1. `D^2 H L^C0 /(c 2^T)`;
2. `D^2 L^C0 /(c^2 2^T)`;
3. `D H^2 / c`;
4. `D H / c^2`.

Summing `c<<H` gives

`D^2 H 2^-T L^C1 + D^2 2^-T L^C2 + D H^2 L^C3 + D H L^C4`.

The third/fourth terms are the literal endpoint remnants. This independently reproduces G577's repair and refutes G565's smaller displayed endpoint remainder.

Ratios to target `D^2H`:

- `DH^2/(D^2H)=H/D=N0^(beta-1+o(1))`, fixed-power small;
- `DH/(D^2H)=1/D=N0^(-1/2+o(1))`.

Therefore choosing `2^T=L^B(A)` with `B(A)` large gives arbitrary-log high-`v2` deletion despite the endpoint terms.

No Möbius cancellation is used after positivity.

## 7. Bounded-v2 survivor

Restrict to `t<T_A=O_A(loglog N0)`.

For fixed `t`, the short variable length is `K/2^t`. Thus

`(K/2^t) P^2 = 3D^2/2^t`.

At `t=0`, conductor-square is exact; for bounded `t`, only polylog factors change. No fixed-power saving follows.

## 8. Wright comparison and new combined criterion

Let

`delta=beta-1/2 in (1/14,1/12)`.

### Main favorable layer t=0,c=1

Take short factor `M1=3K`, long factor `N1=U`.

Then

`X=M1*N1=(3K)U=N0`.

So

`M1=X^(1/2-delta)`, `N1=X^(1/2+delta)`.

The modulus `d'~D~X^1/2`.

Wright lower condition:

`N1^34 X^-17+epsilon <= X^1/2`

becomes

`34 delta + epsilon <= 1/2`, hence `delta<1/68` with fixed margin.

No overlap with `delta>1/14`.

### General t,c

Write

`2^t=N0^tau`, `c=N0^gamma`.

After exact 2-adic division, the natural product scale is

`X_t=(3K/2^t)U=N0/2^t=2^(j-t)`.

This equals the descended target exactly, so the theorem residue is `a=±X_t`, which is the legal endpoint `|a|=X_t`. Since `d'` is odd, `(a,d')=1`.

The modulus is `Q_tc~D/c~N0^(1/2-gamma)` and long factor is `U=N0^beta`.

Wright's lower condition becomes

`N0^(34 beta -17(1-tau)+epsilon) <= N0^(1/2-gamma)`.

Equivalently:

`34 delta + 17 tau + gamma + epsilon <= 1/2`.

This is the new G594 simplification.

Because `tau,gamma>=0`, `t=0,c=1` is the most favorable descendant. Failure there implies failure of every positive-t or positive-c layer under the current theorem.

At deepest formal `c~H=N0^delta`, t=0, the criterion is `35delta<1/2`, i.e. `delta<1/70`.

## 9. Coefficient interface

The stripped binary coefficient model has easy fixed divisor bounds:

- bounded short `k0` coefficient;
- semiprime representation coefficient bounded by a fixed divisor function.

Real/imaginary separation is constant cost for an already-separable complex weight.

However, hostile-certified Route243 only exposes a coupled localizer across `c,d',k,p1,p2`. It does not itself prove a bounded-mass factorization into modulus-independent dyadic `alpha_m beta_n` pairs, nor a full Siegel--Walfisz statement for the exact inherited semiprime weight with auxiliary coprimalities.

Therefore full positive Wright attachment remains open independently of the exponent failure.

The 2-adic localization itself creates no new coefficient obstruction: fixed `t` only restricts the short variable and descends the target.

## 10. Diagnostic computation output

Stdlib diagnostic printed:

- `v2 identity cases 357632`
- delta interval `(1/14,1/12)` numerically `0.071428...` to `0.083333...`
- `1/68 = 0.014705...`
- endpoint `H/D` exponent from `-3/7` to `-5/12`
- `1/D` exponent `-1/2`.

This computation is not used as proof.

## 11. Output / audit state

Owned writes only:

- `outputs/G594/sources/wright/00README.json`
- `outputs/G594/sources/wright/b-c_subdyadic_6_8-19.tex`
- `outputs/G594/RESULT.md`
- `outputs/G594/TRACE.md`
- `outputs/G594/RESULT.sha256` (written only after RESULT freeze)

No Lean/lake. No push.

Final verdict before freeze:

- Route255 arithmetic localization: PASS;
- G577 endpoint repair: PASS;
- high-`v2` tail: arbitrary-log negligible;
- bounded/odd core: still open;
- Wright source comparison: no overlap;
- new combined criterion: `34delta+17tau+gamma+epsilon<=1/2`;
- fixed `m=3` M2: OPEN;
- Goldbach: OPEN.

## 12. Freeze / durable completion

`RESULT.md` was set read-only before final hashing.

Frozen RESULT SHA-256:

`fb5a83b9006e29b30964cfe7815c4e09502f38db42f7f0c48cfac7a38710f714`

`RESULT.sha256` was written with that exact digest.

LWS durable completion succeeded:

- child: `goldbach-g594-260831`
- durable status: `completed`
- legacy state: `COMPLETED`
- completion ref: `fb5a83b9006e29b30964cfe7815c4e09502f38db42f7f0c48cfac7a38710f714`

RESULT was not modified after freezing.
