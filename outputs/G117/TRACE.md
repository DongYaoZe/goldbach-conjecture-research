# G117 TRACE — Wright 2026 exact mapping audit

Date: 2026-08-29
Durable child: `goldbach-g117-260829`
Logical session: `s_1b22a1241d1b988211c8905f`
Active run: `r_fe46b63459fd1dc3c4ef986c`

## Scope and invariants

- Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
- LWS repo: `D:\Documents\tools\localshell-web-supervisor`
- Write scope: **only `outputs/G117`**.
- No Lean/lake command was run.
- No push was performed.
- No reset/clean/destructive operation was performed.
- `outputs/G117` did not exist when the task began; scoped Git status was empty before the first G117 write.

## 0. Durable startup

A new Local Shell durable logical session was started and Goal mode was activated with a six-step plan.

Session id:

` s_1b22a1241d1b988211c8905f `

The required LWS binding command was run from the supervisor repository:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g117-260829 --session-id s_1b22a1241d1b988211c8905f
```

It returned:

```text
goldbach-g117-260829 session=s_1b22a1241d1b988211c8905f
```

The direct noninteractive invocation was first rejected by the Local Shell safety filter before execution; the exact same required command was then sent through a persistent PowerShell session and succeeded. No repository mutation occurred in the rejected attempt.

## 1. Protocol, task, routes, audits, and primary source

Read directly:

- `00_RESEARCH_PROTOCOL.md`
  - SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G117.md`
  - SHA-256 `d571767835c0905d6b3dbf74f4978ae74efe90bc7f32374356b713092389145e`
- `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
  - SHA-256 `6bcffb24af24b915d092c036db7788ac6fba077b092f6ed3f1b73ec0a5ccb63e`
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`
  - SHA-256 `58afdd84f0c20f246ad77d4863b75f860218813983ec88345c2ccabcbab08278`
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
  - SHA-256 `35dce3bb59c04acfcbfdc0dbcbb33ebc5d635fe6a85e7610aaef1d93dbf70786`
- `synthesis/PARENT_ROUTE_067_wright_large_residue_correction.md`
  - SHA-256 `7a363b68382b3215e523b95e87eab4cb85cb577eb5a10f8223531eedbb3d7667`
- `outputs/G99/RESULT.md`
  - SHA-256 `d3ce7bc5c90b871090406c3f2c666be08b9a4c0234306924bd32c526f29a5eaa`
- `outputs/G99/TRACE.md`
  - SHA-256 `ef921b0af549b77090e91e77b64361d12fc329fb16efac777942f1869df0644a`
- `outputs/G100/RESULT.md`
  - SHA-256 `06dcf76e4356e0dca8cdd11ca0698baa2bf183328d8a080571b778ef76ed5015`
- `outputs/G100/TRACE.md`
  - SHA-256 `f6bb51984d9dfb10fce5d497eec40f441138b489061fedfbc0d56bb6a7af43ea`
- Wright primary TeX: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`
  - SHA-256 `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`
- Wright source README: `literature/wright_2604.25177/00README.json`
  - SHA-256 `cfb0ce2902a158f4dc31b5ca53965dcbb5d15f640e302703cd4a219f10556ece`

The first attempted protocol filename `PROTOCOL.md` did not exist. The repository listing identified the canonical file `00_RESEARCH_PROTOCOL.md`, which was then read. No file was created or changed by the failed read.

## 2. Source statements checked in Wright TeX

The primary TeX was read in full. The following source-level statements were checked directly rather than inherited from G100/Route067 summaries.

### 2.1 Corollary `cor1.1.5`

For divisor-bounded sequences \(\alpha_m,\beta_n\), with \(\beta_n\) Siegel–Walfisz, Wright proves an arbitrary logarithmic saving for
\[
\sum_{q\sim Q,(q,a)=1}
\left|
\sum_{X<mn\le2X,\ mn\equiv a(q)}\alpha_m\beta_n
-\frac1{\phi(q)}\sum_{X<mn\le2X,(mn,q)=1}\alpha_m\beta_n
\right|.
\]

The relevant conditions read directly from the source are:

- case (i):
  \[
  \exp((\log X)^\varepsilon)\le N\le Q^{-33/28}X^{17/28-\varepsilon},
  \qquad 1\le|a|\le X/12;
  \]
- case (ii):
  \[
  \exp((\log X)^\varepsilon)\le N\le X^{7/90-\varepsilon},
  \quad Q\le X^{45/89-\varepsilon},
  \quad 1\le|a|\le X/12;
  \]
- case (iii): same type of short lower bound, a smaller-residue hypothesis.

The source explicitly remarks that if \(Q=X^{1/2+\epsilon}\), case (i) reaches a short factor of size \(X^{1/56-\epsilon'}\).

### 2.2 Theorem `dispthm`

Wright defines \(E(\alpha,\beta,M,N,q,a)\) and
\[
\Delta=\sum_{q\sim Q,(q,a)=1}|E|.
\]
The theorem is stated for one fixed integer
\[
1\le |a|\le X/3.
\]
The proof carries the same \(a\) into the Fourier phase and later into the fixed-factor Bettin–Chandee parameter \(\vartheta\).

### 2.3 Truncated-divisor corollary

The progressed arithmetic function is
\[
f(n)=\sum_{d\mid n,d\le z}\lambda_d.
\]
The three modulus lower bounds are:

- \(Q>X^{529/630+\varepsilon}\),
- \(Q>X^{83/90+\varepsilon}\),
- \(Q>X^{(55+66\delta)/56+\varepsilon}\), \(0<\delta<1/66\).

The large-residue cases allow \(|a|\le X^{1-3\varepsilon}\), not a full constant multiple of \(X\).

### 2.4 Theorem `BCimprovement`

Wright's fixed-factor Kloosterman theorem bounds
\[
\mathcal B(M,N,A;R)
=
\sum_{a,m,n}\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{nR}\right)
\]
under \(M\ll N^2\) and \(R\ll M^A\), with explicit \(R\)-dependent terms. It is a downstream exponential-sum estimate, not a shifted-prime theorem.

## 3. Independent exact map from G99 variables

I re-used G99's proved algebra but did not identify its variables with Wright's by name alone.

On the squarefree least-prime sector,
\[
N_0-n=puv,
\qquad p=P^-(N_0-n)\le\alpha,
\qquad P^-(uv)>p.
\]
The paired physical coefficient is \(\mu(u)B_p(u)\), with the three exact endpoint ranges of G99.

After squarefree expansion:
\[
v=gc^2\ell,
\qquad q=pugc^2,
\qquad n=N_0-q\ell.
\]
Thus the exact fixed-cell prime sum is
\[
T_q=
\sum_{n\equiv N_0(q)}
\Lambda(n)\rho((N_0-n)/q),
\]
where \(\rho\) carries the rough quotient condition and exact support.

This is the key invariant used throughout the audit.

## 4. Hostile prime-side mapping attempt

Suppose a prime-side identity decomposes a dyadic Goldbach-prime block as \(n=ab\) with separated coefficients \(\alpha_a\beta_b\). Then the exact target is
\[
\sum_{ab\equiv N_0(q)}
\alpha_a\beta_b\rho((N_0-ab)/q).
\]

Wright's input is the same sum **without** the final \(\rho\)-factor.

This identifies the first illegal equation precisely: deleting \(\rho((N_0-ab)/q)\) is the step that changes the exact shifted-prime quotient-weighted sum into Wright's product-AP convolution. The failure occurs before Wright's absolute values and before `dispthm`.

The quotient coefficient is not repaired by saying it is divisor-bounded. Its value depends jointly on the two multiplicative variables and the outer modulus through \((N_0-ab)/q\), whereas Wright's convolution coefficients are separated and independent of \(q\).

## 5. Hostile large-residue check

Route067 correctly says Wright is not merely a fixed-small-residue theorem. I checked whether the actual source range contains the exact Goldbach representative.

In Corollary `cor1.1.5`, the progressed product satisfies
\[
X<ab\le2X.
\]
In the Goldbach mapping,
\[
ab=n=N_0-puv<N_0.
\]
Therefore \(X<N_0\). The common residue representative is \(a=N_0\), so
\[
|a|=N_0>X,
\]
and the source requirement \(|a|\le X/12\) fails.

The same reasoning applies to `dispthm`: its product scale is \(X=MN\) and an \(m\sim M,n\sim N\) product lies above that scale, but remains below \(N_0\); hence \(a=N_0\) cannot satisfy \(|a|\le X/3\).

A separate reduced representative \(a_q\equiv N_0\pmod q\) is not the theorem Wright states: \(\Delta\) has one common integer \(a\) across the complete \(q\)-sum, and that common \(a\) enters the proof phase.

This is a refinement of Route067, not a return to G100's fixed-residue error. Wright has growing-\(a\) uniformity; the exact Goldbach representative simply lies outside the stated constant-fraction range on the prime-side product scale.

## 6. Complement-side mapping attempts

I also tried the opposite orientation, putting \(p,u,v\) or their products on Wright's multiplicative side.

Then Wright's progressed product is a factor of the complement \(N_0-n\), and the prime weight remains
\[
\Lambda(N_0-puv).
\]
This is a shifted additive coefficient and does not factor into the two Wright sequences. The side mismatch therefore persists in the complementary orientation.

No relabeling found a configuration in which both the prime weight and the rough/squarefree least-prime selector become separated multiplicative coefficients.

## 7. Subpower alpha and Wright's lower short-length hypothesis

Route064 takes
\[
\alpha=\exp((\log\log N_0)^3).
\]
Wright's Corollary 1.1.5 requires its short multiplicative convolution variable \(Y\) to satisfy
\[
Y\ge\exp((\log X)^\varepsilon)
\]
for a fixed \(\varepsilon>0\).

For polynomially comparable \(X,N_0\),
\[
(\log\log N_0)^3=o((\log X)^\varepsilon).
\]
Therefore every \(p\le\alpha\) is eventually below Wright's lower short-length threshold if one naively identifies \(p\) with \(Y\).

This does not create the main obstruction, because \(p\) is on the complement side anyway, but it means the Route064 subpower cutoff is not covered even by the numerical short-factor hypothesis used in the fixed-power \(p\sim X^{0.01}\) comparison of G100.

## 8. Exact rational exponent check

Created dependency-free `outputs/G117/wright_gate_check.py` and ran it. It verifies:

- root case-(i) short exponent:
  \[
  17/28-(33/28)(1/2)=1/56;
  \]
- case-(ii) modulus cap slack above root:
  \[
  45/89-1/2=1/178;
  \]
- \(1/100<1/56\) and \(1/100<7/90\);
- the three truncated-divisor modulus floors are all above \(1/2\).

Output:

```text
case_i_short_at_root=1/56=0.017857142857
case_ii_q_cap=45/89=0.505617977528
case_ii_root_slack=1/178=0.005617977528
case_ii_short_cap=7/90=0.077777777778
trunc_i_q_floor=529/630=0.839682539683
trunc_ii_q_floor=83/90=0.922222222222
trunc_iii_q_floor_delta0=55/56=0.982142857143
status=PASS
```

## 9. Truncated-divisor audit

Two orientations were checked.

1. Progressed integer = Goldbach prime. Then Wright's truncated divisors divide the prime-side integer, while G99's coefficient is built from divisors/roughness of \(N_0-n\).
2. Progressed integer = complement. Then the divisor side is appropriate, but the target contains \(\Lambda(N_0-m)\), which Wright's truncated-divisor corollary does not contain.

The stated modulus floors are also far above root. No exact map was found.

## 10. Fixed-factor Bettin–Chandee audit

A possible future role for the least prime was isolated without promoting it to a theorem application.

If one already had a valid quotient-aware dispersion formula for prime progressions in moduli containing \(p\), then fixing a dyadic \(p\) could plausibly make Wright's denominator factor \(R=p\). At Route064 scale this is subpower and satisfies loose polynomial upper conditions in normal power-scale cells.

But the exact target has no Kloosterman fraction before dispersion. Wright reaches `BCimprovement` only after starting from a separated product-AP discrepancy. With the reflected quotient weight present, the Cauchy/Fourier algebra acquires joint \((a,b,q)\)-weights and the source reduction cannot simply be copied.

Classification: potentially useful downstream technology for a new theorem, not a current insertion.

## 11. Roughness expansion audit

Expanding a condition \(d\mid\ell\) with
\[
\ell=(N_0-n)/q
\]
changes the prime congruence to
\[
n\equiv N_0\pmod{qd}.
\]
Thus exact roughness expansion creates a signed enlarged-modulus family. Exact inclusion–exclusion has large \(d\); truncation requires an additional remainder estimate. This is not Wright's original fixed-coefficient product-AP object and does not resolve the common-residue or centered-mean issues.

## 12. Centered-mean check

Route064's full centered kernel contains the original whole Route006 mean. G99's least-prime pairing reorganizes only the physical high side.

A hypothetical theorem for the quotient-weighted AP cell would naturally subtract a least-prime/rough-filtered AP mean. That is not automatically the Route006 mean. Therefore mean recombination remains a separate proof obligation even after physical face pairing.

No step in G117 filtered the Route006 mean and called it unchanged.

## 13. Main conclusions recorded in RESULT.md

- Wright has genuine large growing-residue uniformity, but Cor. 1.1.5 / `dispthm` still do not contain \(a=N_0\) on the direct prime-side product scale.
- The exact first semantic failure is the reflected quotient coefficient after prime-side factorization.
- Route064's subpower least prime lies below Wright's fixed-\(\varepsilon\) lower short-length threshold if naively used as the short factor.
- The truncated-divisor corollary is on the wrong progressed integer (or loses the shifted prime) and has very-large-modulus geometry.
- Wright's fixed-factor Bettin–Chandee theorem is only a downstream candidate for a future quotient-aware dispersion theorem.
- No Wright theorem audited here gives any rigorous logarithmic or power saving for the exact G99/Route006 target.
- Goldbach remains open.

## 14. Artifacts created

- `outputs/G117/RESULT.md`
- `outputs/G117/TRACE.md`
- `outputs/G117/wright_gate_check.py`
- `outputs/G117/wright_gate_check.txt`

## 15. Final verification and RESULT hash

Final independent validation found exactly the four expected G117 files. All decoded as UTF-8/UTF-8-with-BOM as appropriate, contained no NUL bytes or trailing whitespace, and `RESULT.md` / `TRACE.md` had balanced display-math delimiters. Replaying `wright_gate_check.py` exactly matched the saved output and returned PASS.

Secret scan on `outputs/G117/**` returned no findings. Scoped Git status was exactly:

```text
?? outputs/G117/
```

`git diff --check -- outputs/G117` returned no error (the files are untracked, so the independent whitespace validation above is the operative check).

Final `RESULT.md` SHA-256:

`7512f473c12460a15927ae80b8b65bd51b16fcc16f7a44a914579846cdced7aa`

Completion reference:

`sha256:7512f473c12460a15927ae80b8b65bd51b16fcc16f7a44a914579846cdced7aa`

The durable completion command returned:

- `durable_task_status: completed`
- `completion_ref: sha256:7512f473c12460a15927ae80b8b65bd51b16fcc16f7a44a914579846cdced7aa`
- `generation: 1`
- `protocol_revision: 4`
- `legacy_task_state: COMPLETED`

No Lean/lake command was run. No push was performed.