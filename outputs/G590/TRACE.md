# G590 TRACE — blind hostile duplicate of G584 nonzero-shift gcd collapse and two-prime sieve

Date: 2026-08-31  
Durable child: `goldbach-g590-260831`  
Logical session: `s_2810d72bf4941d1f833903c3`

## 0. Durable setup

User continuation key: `G590`.

Started a fresh Local Shell durable logical session in Goal mode:

- session id `s_2810d72bf4941d1f833903c3`;
- Goal plan `3661f8da672a44e888ad0ba5a076241c`.

The older batch guess

`goldbach-g590-260830`

was absent from the LWS registry. The current registered child was then bound successfully:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g590-260831 --session-id s_2810d72bf4941d1f833903c3
```

with output

`goldbach-g590-260831 session=s_2810d72bf4941d1f833903c3`.

Project discipline:

- only writes under `outputs/G590`;
- no Lean/lake;
- no push;
- fixed adversarial even `N` throughout;
- physical Möbius signs retained until an explicitly positive step;
- final `RESULT.md` to be frozen read-only, hashed, sidecar written, scope validated, and durable-completed.

## 1. Task and protocol

Read directly:

- `tasks/G590.md`, SHA-256 `aba05303bb5269838344f237335df62fab7ca1010260b84631f396ac3fb6b1d1`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The task imposed strict blindness before a provisional freeze:

- do not read `outputs/G584`;
- do not read Route258, Route259, Route260 or derived syntheses;
- use only hostile-certified Route253/G562--G575 ancestry permitted by the task;
- independently derive/refute `g|k`, `p1!=p2`, residual Möbius-sign survival, two-linear-form parametrization, the `P/L^2` coefficient-blind support, exact singular-factor uniformity, and fixed-target legality;
- only after freezing the provisional compare with G584.

## 2. Blind ancestry read

Before the provisional freeze, read only the task-permitted equality ancestry:

- `synthesis/PARENT_ROUTE_253_hostile_certified_U1_equality_centered_incidence_interface.md`;
- `outputs/G562/RESULT.md` through `outputs/G575/RESULT.md` as relevant.

The current Route253 file itself contains a later one-sentence pointer that “G584 gives a further candidate refinement”. This was passive contamination from a task-permitted file. No mathematical content from that pointer was used. The G590 nonzero-shift derivation below was reconstructed from the equality incidence and scale identities alone.

The most relevant hostile-certified input is G575, SHA-256

`9b6fdc073149784138ba6c4bd7b173e239b06dba3daa07d27285d1ddbc524b43`.

G575 certifies the equality geometry

`R=H^2`, `RG=Q0`, `HRG=P`,

the full character incidence

`h1*r2*p2-h2*r1*p1 = k*n`,

and the proportional zero-shift family. It also certifies that `k=O(1)` on the actual normalized material packet and records the fixed-power margin

`G/(HR)=N^(3-5 beta)>=N^(1/12+o(1))`

at the hostile top.

No G584 file was accessed in this phase.

## 3. Primary sieve source — direct inspection before provisional

The positive external input needed is only the classical dimension-two Selberg upper-bound sieve.

Primary source:

Robert C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve*, 13 January 2025, author-hosted at Penn State.

The source was inspected directly, including the general Selberg upper-bound setup and Example 5 (binary Goldbach), where the local root model has one bad class at a target-dividing prime and two bad classes generically.

The PDF was also visually inspected pagewise through the PDF screenshot interface as required for PDF analysis.

A reproducible child-owned copy was cached at

`outputs/G590/sources/vaughan_selberg_sieve_2025.pdf`

with SHA-256

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

No withdrawn/corrected theorem is used positively.

## 4. Blind algebra: equality scales and nonzero shift

Use

`Q0=N^(1/2)`, `P=N^beta`, `H=N^(beta-1/2)`,

`R=N^(2beta-1)=H^2`, `G=N^(3/2-2beta)`.

Then

`R=H^2`, `RG=Q0`, `HRG=P`.

For one bounded nonzero shift work with

`h2*r1*p1 - h1*r2*p2 = k*n`, `k!=0`,

where `n~P` is prime, `p_i~G` prime, `r_i~R` squarefree, and `0<|h_i|<<H`.

Let

`g=gcd(h2*r1,h1*r2)`.

Since `g|k*n`, while `g<<HR<n` by a fixed power and `n` is prime, `(g,n)=1`, hence

`g|k`.

This gives immediately

`gcd(r1,r2)|k` and `gcd(h1,h2)|k`.

Thus no macroscopic common proportional factor survives on `k!=0`.

## 5. Blind algebra: prime distinction and primitive linearization

Define

`A=h2*r1/g`, `B=h1*r2/g`, `C=(k/g)*n`.

Then

`gcd(A,B)=1`

and

`A*p1 - B*p2 = C`.

### Equal-prime no-go

If `p1=p2=p`, then

`p(A-B)=(k/g)n`.

Since `p~G<n~P`, `p!=n`; and since `k/g` is bounded while `p` is macroscopic, primality would force `p|(k/g)`, impossible. Therefore `p1!=p2`.

### New exact primitivity fact

G590 independently noticed that every actual solution also has

`gcd(A*B,C)=1`.

If a prime `ell|A,C`, reducing the equation mod `ell` gives `ell|p2` because `ell` does not divide `B`. Hence `ell=p2`. But `ell<=|A|<<HR<<G~p2`, contradiction. The `B` case is symmetric.

This exact fact removes all possible hidden fixed-prime content from the two linear forms and makes the local sieve factor explicit.

## 6. Blind two-linear-form parametrization

Given one integer solution `(u0,v0)` of

`A*u-B*v=C`,

all integer solutions are

`p1=u0+B*t`,
`p2=v0+A*t`.

Choose the prime coordinate whose slope is `max(|A|,|B|)`, keep its full physical dyadic `~G` interval, and discard the other dyadic restriction. This creates a containing parameter interval of natural length

`X~G/max(|A|,|B|)`

(up to absolute dyadic constants).

Because `max(|A|,|B|)<<HR/g` and `G/(HR)>=N^(1/12+o(1))`, this containing interval has fixed-power length and `log X~log N` uniformly on compact strict beta cells.

Important hostile precision: the actual intersection of the two physical prime boxes might be shorter. The sieve is therefore applied to the containing interval, not by asserting that the actual intersection itself has a fixed-power lower length. Dropping the second interval only enlarges the set being upper-bounded.

## 7. Blind exact local roots

For prime `ell`, let

`nu(ell)=#{t mod ell: (u0+B*t)(v0+A*t)=0 mod ell}`.

From `gcd(A,B)=1`, `gcd(AB,C)=1`, and `A*u0-B*v0=C`, G590 derives

`nu(ell)=1` if `ell|ABC`,
`nu(ell)=2` otherwise.

Details:

- `ell|A`: the second form is a nonzero constant; the first has one root;
- `ell|B`: symmetric;
- `ell` divides neither slope: both have one root, and the roots coincide iff `ell|C`.

Parity is automatically admissible on an actual odd-prime solution. If A,B are both odd then C is even; if they have opposite parity then `2|AB`; both cannot be even. Thus `2|ABC` and `nu(2)=1`.

## 8. Blind exact singular product

The dimension-two local product is

`prod_ell (1-nu(ell)/ell)(1-1/ell)^(-2)`.

The exact calculation gives

`S(A,B,C)=2*C2*prod_{ell|ABC, ell>2} (ell-1)/(ell-2)`.

For uniformity use

`(ell-1)/(ell-2) = [ell/(ell-1)]*[1+1/(ell(ell-2))]`.

The second product converges absolutely over all odd primes. The first restricted product is bounded by `rad(ABC)/phi(rad(ABC))`, hence `O(loglog(3|ABC|))`. Since `ABC=N^O(1)`,

`S(A,B,C)<<loglog N`.

The large prime factor `n|C` contributes only `(n-1)/(n-2)=1+O(P^-1)`.

This explicit one-`loglog` bound was obtained blindly and is sharper than the generic iterated-log-power phrasing later found in G584.

## 9. Blind Selberg upper bound

For squarefree `d`, CRT gives on the containing t-interval of length X:

`# {t: d | L1(t)L2(t)} = X*nu(d)/d + O(nu(d))`.

Choose a fixed small power of X as sieve level. The physical giant primes are far above it. Vaughan's classical dimension-two Selberg upper bound therefore gives

`# prime-pair solutions`

`<< [G*g/max(|h2|r1,|h1|r2)] * [loglog N/log^2 N]`.

This step is positive and coefficient-blind. No Möbius cancellation is credited after this point.

## 10. Blind h,r summation

On `r_i~R`,

`max(|h2|r1,|h1|r2) >> R*max(|h1|,|h2|)`.

The exact harmonic identity is

`sum_{a,b<=H} 1/max(a,b) = 2H-H_H << H`.

There are `O(R^2)` residual pairs and one factor `1/R` from the denominator. Because `g|k`, bounded nonzero k gives `g=O_k(1)`. Hence

`I_{n,k}^{!=0} << G*R*H*loglog(N)/log^2(N)`

`= P*loglog(N)/log^2(N)`.

A finite actual bounded shift family has the same scale. A future polylog shift localizer must pay its explicit shift/divisor family count.

## 11. Blind Möbius-sign audit

Let `d=gcd(r1,r2)`. Since `d|g|k`, it is a divisor of bounded k. Write squarefree residuals

`r1=d*u1`, `r2=d*u2`, `(u1,u2)=1`, `(d,u1u2)=1`.

Then

`mu(r1)mu(r2)=mu(d)^2 mu(u1)mu(u2)=mu(u1u2)`.

Only the bounded common divisor loses its sign. The complete macroscopic coprime residual product sign survives on `k!=0`. This is opposite to the proportional zero shift, where the macroscopic common factor is squared out.

Again, the Selberg support bound uses no cancellation from this surviving sign.

## 12. Blind fixed-target audit

No target averaging was introduced.

The sieve is run at fixed actual `n`, fixed actual nonzero k, fixed actual smooth/one-count cell, and fixed adversarial Goldbach target N. Any inherited masks can only reduce the coefficient-blind support after absolute values.

The local factor is uniform in A,B,C. The large prime n inside C contributes `1+O(P^-1)` to the singular correction. The inherited exceptional `n|N` layer is at most one large prime and is lower-dimensional, consistent with G575.

## 13. Blind provisional freeze

Before any G584 access, wrote

`outputs/G590/PROVISIONAL.md`

with SHA-256

`5c057c8f467a47d033720f011f8fe155cc00b15aff14d37540822011d128b89c`.

Also wrote

`outputs/G590/PROVISIONAL.sha256`

and set `PROVISIONAL.md` to Windows read-only.

Only after this freeze was G584 opened.

## 14. Unblinding and G584 comparison

Post-freeze read:

- `outputs/G584/RESULT.md`, SHA-256 `90593ea070cb4295c16f359d6e54232490a39136c8a8d76b98a634c5203c3a44`;
- `outputs/G584/TRACE.md`, SHA-256 `a9e334b398a6c1ff2bf84078d6609e9a80b23579e0a7e1b132dd145e8175a4db`.

Routes258--260 were not needed after unblinding and were not read.

G584 independently contains the same:

- `g|k` collapse;
- `p1!=p2`;
- surviving residual Möbius sign;
- coprime two-linear-form parameterization;
- natural fixed-power sieve length;
- dimension-two sieve support;
- total `P/L^2` times iterated-log factors;
- interpretation that only an additional fixed log saving is genuinely new.

G590 finds no fatal discrepancy.

Two hostile precision improvements are retained in the final result:

1. state the sieve on a containing full t-interval rather than implying that the actual physical intersection has a uniform lower length;
2. use the exact primitivity `(AB,C)=1` to compute the exact local singular product and sharpen the local loss to `O(loglog N)`.

Thus the unblinded verdict is PASS WITH A PRECISION STRENGTHENING.

## 15. Diagnostic checks

Finite diagnostics are explicitly not used as proof.

The first checker version imported optional `sympy`, which is not installed in the current Local Shell Python environment. It exited immediately with `ModuleNotFoundError` and wrote no project file.

A standard-library-only exact checker then verified:

```text
equality exponent identities: PASS
harmonic pair identity: PASS
local root-count checks: 1890 PASS
singular-factor ratio identity: PASS
```

The 1,890 root-count checks used randomly generated coprime `(A,B,C)` triples satisfying the exact primitivity conditions and tested all small primes through 47.

## 16. Research classification

Proved internally:

- nonzero-shift `g|k`;
- equal-prime impossibility;
- `(AB,C)=1`;
- coprime two-linear-form parametrization;
- exact local root count;
- exact local singular product;
- uniform `O(loglog N)` singular-factor bound;
- total coefficient-blind support after the classical sieve;
- residual Möbius-sign survival;
- fixed-target legality.

Literature-dependent:

- classical Selberg dimension-two upper-bound sieve, primary checked directly from Vaughan's notes.

Open / not claimed:

- any cancellation from `mu(u1u2)` after positivity;
- the additional fixed logarithm over the sieve scale;
- a legal physical implementation that projects the complete proportional zero-shift Gram and identifies its compensating main/diagonal term;
- whole U1 equality closure;
- Goldbach.

No Lean/lake was run. No push was performed.
