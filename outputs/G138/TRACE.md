# G138 TRACE — independent direct `n+pq=N` audit

Date: 2026-08-29  
Durable child id: `goldbach-g138-260829`  
Logical session: `s_0095ad3d08330f99783838b0`  
Active run: `r_c7481f4507ce4aa637ea37dc`  
Goal plan: `f64ef08045c940f5a71371621247f9be`

## 1. Session / fencing

- Started a **new** Local Shell durable logical session in Goal mode.
- First binding attempt used a nested PowerShell command; the outer shell consumed `$env:PYTHONPATH`, producing the literal failure `=src` and `No module named lws`. No workspace file was changed by that failed invocation.
- Retried directly from `D:\Documents\tools\localshell-web-supervisor` with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g138-260829 --session-id s_0095ad3d08330f99783838b0
```

- Binding succeeded with stdout:

```text
goldbach-g138-260829 session=s_0095ad3d08330f99783838b0
```

- Goal plan steps: bind; read protocol/sources; independent audit; write task-local artifacts; hash/complete.

## 2. Task / protocol inputs

Read directly:

- `tasks/G138.md`, SHA-256 `FD78946907123296958A1F42A12F0723C8D1C41E7D316678ED18D7FF05D0D187`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.

Task interpretation retained literally:

- analyze the fixed-target `n+pq=N` semiprime packet underlying the Route069 minimal survivor;
- try circle method, dispersion, large sieve, bilinear forms, divisor switching, and prime-pair sieve **before Cauchy**;
- do not assume a general Möbius quotient;
- keep exact dyadic exponents and full normalization;
- compare against Chen/Wu/Runbo `P2` estimates;
- primary sources required;
- write only under `outputs/G138`;
- no Lean/lake; no push.

## 3. Parent routes and hostile audits inspected

### Parent routes

- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`, SHA-256 `FD1E9952719CC89FB19BC0EE4A96EABDD0A4D03C1BE894FA53AA74E762D8C980`.
  - Counterexample reserve: `E_triangle <= -(e^gamma-o(1)) N/log N`.
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`, SHA-256 `95F3A9DA15C4BC252ED20DD00C7364AFDC3F61E48A181E17D3EE47A192DE6106`.
  - Full centered coefficient, including the whole off-divisor mean.
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`, SHA-256 `F0A3540802F9C3358FACB80A210B66DFAABB2644D76F886EB4ADC0C343FDC070`.
  - Endpoint `alpha=N^(1/3)` and minimal negative semiprime `p~N^(1/6),q~N^(5/6)`.
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`, SHA-256 `1C7A1D147A85C9F3CBFC0D4B7C3ABF48E25D9C3E771C06F9679F82EF380DCF86`.
  - Sign-loss warning at outer Cauchy and the `ab+pcd=N` interface.

### Hostile child audits

- `outputs/G128/RESULT.md`, SHA-256 `E4DA7FC21A044E7BFA8B3DA74275332A21AE378081A4041B7052F6366A2F721D`.
- `outputs/G130/RESULT.md`, SHA-256 `95946D3FCBA85959CBF9E00CA0743B9B796EFAFC269824A9529E9537D4EBDCCC`.
- `outputs/G131/RESULT.md`, SHA-256 `81181DEF0E1930CEE55EBB5F1668B25B1EB733F0D9F33C97AC1C5E8BE477FA42`.

These were treated as claims to re-check, not as permission to assume closure.

## 4. Primary sources inspected directly

### Wu 2008

J. Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), 367--387, arXiv:0709.3764, DOI `10.4064/aa131-4-5`.

- PDF: `outputs/G128/wu_0709.3764.pdf`.
- SHA-256: `6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`.
- Checked the introductory parity statement for the linear sieve.
- Checked Lemma 2.2 and its one-sided `4D_{1,2}` certificate.
- Checked the proof immediately after (2.3), where `S4` is explicitly dropped by non-negativity.

Conclusion used in G138: the final Wu coefficient pattern is an inequality for a nonnegative `P2` observable, not an arithmetic-function identity that may be multiplied by `S(N)-log p`.

### Runbo Li 2026

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

- PDF: `outputs/G128/runbo_li_chen_2026.pdf`.
- SHA-256: `1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`.
- Checked definition of `D_{1,2}(N)` and `C(N)`.
- Checked Theorem 1.1: `D_{1,2}(N) >= 1.9728 C(N)N/log^2 N`.
- Verified exact normalization `mathfrak S(N)=2C(N)`.
- Checked Lemma 3.1 with thresholds `1/11.49` and `1/6.18`.
- Checked the stated `19101/32000` distribution parameter in the numerical part.
- Checked the `S11 <= 1.30656 C(N)N/log^2 N` upper estimate.

### Friedlander--Iwaniec 1998

John Friedlander and Henryk Iwaniec, *Asymptotic sieve for primes*, Annals of Mathematics 148 (1998), 1041--1065, arXiv:math/9811186.

- PDF: `outputs/G38/fi_asymptotic_sieve.pdf`.
- SHA-256: `D39F5249D9003A8A7CE121C93E785DCFFA2DFB5CCC9E728820A705826D953D1F`.
- Checked the statement that classical sieve input alone is blocked by parity.
- Checked the additional bilinear axiom `(B)` and the text identifying Möbius sign cancellation as the source of parity-breaking information.

Conclusion used in G138: even a successful FI-type prime-detection theorem would establish the expected `n+pq=N` main; it would not make the isolated semiprime shell small.

## 5. Exact coefficient re-derivation

At `alpha=N^(1/3)`, fix a macroscopic dyadic semiprime cell

```text
P < p <= 2P,   P=N^u,   0<u<1/3,
pq ~ N,        q ~ N^(1-u).
```

Because `p<alpha<q`, `p` is the unique low factor. On primitive squarefree support the full centered coefficient is exactly

```text
C_N(pq) = -log p - J_N(pq).
```

For `pq~N`, the audited full mean gives

```text
J_N(pq) = -S(N) + O_A(log^{-A} N),
```

hence

```text
C_N(pq) = S(N) - log p + o(1).
```

Using `S(N) << log log N`, for every fixed `u>0`,

```text
C_N(pq)=-(u+o(1)) log N < 0.
```

This is already a no-cancellation result inside the isolated `P2` cell.

## 6. Exact fixed-p local singular factor

For the forms `q` and `N-pq`, with odd `p` and `p∤N`, computed the number of forbidden roots mod `ell`:

- `nu_2=1`;
- `nu_ell=1` for odd `ell|N`;
- `nu_p=1`;
- `nu_ell=2` otherwise.

Thus

```text
S_pair(N,p)
 = product_ell (1-nu_ell/ell)/(1-1/ell)^2
 = S(N) (p-1)/(p-2).
```

The p-average therefore carries the same target singular factor with a positive correction `1+O(1/p)`; no local-factor cancellation is available.

## 7. Dyadic normalization audit

For one multiplicative p-shell, the uniform two-prime heuristic gives

```text
sum_{q prime} Lambda(N-pq)
 ~ S_pair(N,p) * (N/p) / log(N/p).
```

Restoring the derivative and summing over primes p uses

```text
sum_{P<p<=2P} log p / p = log 2 + o(1).
```

Therefore the expected derivative shell is

```text
-c_{rho,u} S(N) N/log N.
```

The `+S(N)` centered piece is only `O(S(N)^2 N/log^2 N)`.

A fixed exponent interval contains `Theta(log N)` multiplicative shells, so its expected derivative mass is `S(N)N`.

Normalization against Chen:

- unweighted one-shell triple count: `S(N)N/log^3 N`;
- `Theta(log N)` shells: `S(N)N/log^2 N`, the Chen `P2` scale;
- restoring `Lambda(n)` and `log p` adds two logarithms;
- weighted fixed exponent band: `S(N)N`.

This explains why a strong `P2` theorem can still be many logarithmic units too coarse for the Route006 signed packet.

## 8. Method audit

### Circle method

Wrote the derivative packet schematically as the Fourier integral of

```text
F(theta)=sum Lambda(n)e(n theta)
G_P(theta)=sum_{p~P} log p sum_{q~Q} Lambda(q)/log q e(pq theta).
```

- Major arcs reproduce the nonzero local main and `sum log p/p ~ log2`.
- There is no spare logarithm from the p-average.
- Parseval/Cauchy gives `||F||_2^2 ~ N logN`, `||G_P||_2^2 ~ N`, hence only `O(N sqrt(log N))` globally.

### Dispersion

Separated `A_p=M_p+E_p` conceptually. Even granting `sum_p log p E_p=o(N/log N)`, the sum of `M_p` remains `~S(N)N/log N`. Thus perfect error control does not close an isolated shell.

### Large sieve / Cauchy

The first outer Cauchy creates a positive diagonal and squares the already one-signed shell coefficient. It cannot generate the required cross-sector sign cancellation.

### Prime-pair sieve

A standard nonnegative two-dimensional upper sieve gives, after restoring `Lambda(n)` and `log p`, a shell envelope

```text
O(S(N)N/log N).
```

On primorial-type targets `S(N)~e^gamma loglog N`, this exceeds the sharp Route010 reserve by an unbounded local factor. Summing shellwise through a fixed exponent band loses another logarithm.

### Divisor switching

Rewrote the derivative as

```text
sum_n Lambda(n) sum_{p~P, p|N-n, (N-n)/p prime} log p.
```

Dropping the quotient-prime condition produces an AP object of natural size `N`; the quotient primality supplies the missing `1/log Q`. Keeping it returns the original parity problem.

### Bilinear / Vaughan / asymptotic sieve

Type-I pieces reproduce the main. Type-II/bilinear input can control parity-sensitive errors but does not erase the main. This matches the role of axiom `(B)` in Friedlander--Iwaniec.

## 9. New unconditional target-average obstruction

Defined a fixed box

```text
B(N):
  (1/2)N^(1/6) < p < 2N^(1/6),
  3N/16 < pq < N/3,
  p,q prime.
```

For large N every cell is primitive if `N-pq` is prime, and uniformly

```text
C_N(pq) <= -c0 log N.
```

For large X, selected triples

```text
X^(1/6)<p<2X^(1/6),
X/(4p)<q<X/(3p),
3X/4<n<X,
N=n+pq.
```

Then `X<N<4X/3`, N is even, and all selected `(p,q)` lie in `B(N)`.

PNT gives

```text
sum_{3X/4<n<X} Lambda(n) ~ X/4,
# {q in (X/(4p),X/(3p))} ~ X/(p log X),
sum_{p~X^(1/6)} 1/p ~ 1/log X.
```

Therefore

```text
sum_{N~X, even} T_B(N) <= -c X^2/log X,
```

so some N satisfies

```text
T_B(N) <= -c N/log N.
```

This rigorously refutes a uniform shell-only `o(N/log N)` theorem.

## 10. Small-primorial amplification

Put

```text
y=log log X,
W=product_{ell<=y} ell.
```

Then `W=(log X)^(1+o(1))` and `W/phi(W)~e^gamma log log log X`.

Restrict the target average to `W|N`. Since `p,q>y`, the required prime n lies in the reduced class

```text
n = -pq (mod W).
```

Classical Siegel--Walfisz applies uniformly to this polylogarithmic modulus:

```text
sum_{3X/4<n<X, n=-pq mod W} Lambda(n)
 = X/(4 phi(W)) + O_A(X/log^A X).
```

Repeating the averaging gives some `N~X`, `W|N`, with

```text
T_B(N)
 <= -c (W/phi(W)) N/log N
 ~ -c e^gamma log log log N * N/log N.
```

Therefore even a fixed-constant uniform lower bound `T_B(N)>=-C N/log N` is false for the isolated box.

Qualification recorded explicitly: these N are **not** asserted to be Goldbach counterexamples. The lemma is a theorem-interface obstruction, not a contradiction to Route010.

## 11. Final theorem-design conclusion

The direct G138 shell is not waiting for a sufficiently clever standalone dispersion estimate. Its main has the wrong sign and the wrong size. The next viable theorem must couple it with positive Route069 endpoint sectors before Cauchy/absolute values and prove cancellation of the **explicit mains**, followed by a small joint error.

A shell-only theorem of the form `T_B=o(N/logN)` is false. A viable target is a coupled endpoint lower bound such as

```text
P_{1/3}(N) >= -(e^gamma-delta) N/log N,
```

or a finer cross-sector asymptotic in which the negative semiprime main is visibly canceled before the remainder is estimated.

Goldbach remains open.

## 12. Output / command hygiene

- Wrote only:
  - `outputs/G138/RESULT.md`
  - `outputs/G138/TRACE.md`
- No Lean command was run.
- No `lake` command was run.
- No git push was run.
- No destructive git/workspace operation was run.

`RESULT.md` hash and LWS child-complete receipt are appended below after final verification.

## 13. Completion receipt

FINAL_RESULT_SHA256: `0C6ED54848AB086C5D0826C7813E4E3E81C7A0AFD78727D01E3270CF3AE46210`

LWS_CHILD_COMPLETE: `completed`; generation `1`; protocol revision `4`; completion ref `sha256:0C6ED54848AB086C5D0826C7813E4E3E81C7A0AFD78727D01E3270CF3AE46210`; legacy task state `COMPLETED`.
