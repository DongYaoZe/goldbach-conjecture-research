# G219 TRACE — independent hostile audit of Route100 delicate inputs

Date: 2026-08-30
Durable child: `goldbach-g219-260830`
Logical session: `s_7b758b50d8a5d3fd5d252e0c`
Goal plan: `04eadbd20a5a422ba1f99ef26ab89e8f`

## Protocol / isolation

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G219.md` before substantive work.
- Started a new Local Shell durable Goal session and bound it to `goldbach-g219-260830`.
- No Lean/lake, no push, no destructive git operation.
- Writes confined to `outputs/G219/`.
- A later LWS run handoff superseded the first active run; the attempted first RESULT/TRACE write was rejected before execution. The same durable logical session was reclaimed with `takeover=true` and final artifacts were then written normally.
- Finite numerical calculations below are corroboration only.

## Project material read

- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`
- `outputs/G106/RESULT.md`
- `outputs/G116/RESULT.md`
- `outputs/G170/RESULT.md`, `TRACE.md`
- `outputs/G171/RESULT.md`, `TRACE.md`

G218 was checked only **after** my independent derivation; at that time its RESULT/TRACE did not exist, so no sibling conclusion was imported.

## Primary source audit

### Murty–Vatwani

Read `literature/murty_vatwani_chowla.pdf`, SHA-256
`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.
All 13 pages were rendered to `outputs/G219/pdf_render_murty_vatwani/` for visual review. Proposition 3 is on PDF p.5 / journal p.115.

Exact source content relevant to G219: for every fixed `A>0`, there exists `B=B(A)>0` with

`sum_{q<=x^(1/2)/(log x)^B} max_{a mod q} max_{y<=x} |sum_{n<=y,n=a mod q} mu(n)| << x/(log x)^A`.

Checked points:

1. all residue classes, not reduced residues only;
2. `max y<=x` present;
3. square-root level with logarithmic loss;
4. no `(a,q)=1` condition;
5. `B` depends on requested accuracy.

Project source hygiene: `outputs/G112/sources/murty_vatwani_twin_parity.txt` is the wrong Murty–Vatwani paper (2017 JNT, *Twin primes and the parity problem*) and cannot support this proposition. Route100 itself references the correct 2018 PDF.

### Siebert–Wolke

Independently followed the citation to EUDML and the Göttingen Digitalisierungszentrum volume. The article *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341 appears on scans 345–359. Printed p.328 / scan `00000346` states that the Möbius function satisfies Theorem 1 and therefore gives Corollary 1. The old OCR formula is noisy, so the exact modern clean restatement is taken from Murty–Vatwani Prop.3; the original scan verifies the citation chain.

## A. Low-a Möbius packet

For fixed `a`, set `m=N-ab`, so `m=N (mod a)`, and

`w_a(m)=log((N-m)/a)`.

Then `w_a(N-a)=0`, `w_a'(t)=-1/(N-t)`. With

`B_a(y)=sum_{m<=y,m=N mod a} mu(m)`, Abel/Stieltjes gives

`|sum_{b<N/a} log b mu(N-ab)| <= max_{y<=N}|B_a(y)| * int_0^(N-a) dt/(N-t)`

`= log(N/a) max_{y<=N}|B_a(y)|`.

No factor `a`: the derivative is in the progression variable `m`. No factor `R`: the BV theorem is already averaged over the moduli, so one does not multiply a pointwise bound by `R`.

Range check:

`log(N^(1/2)L^-B/R)=0.5 log N-B loglog N-ell^3 -> +infinity`, so every `a<=R=exp(ell^3)` lies in the theorem range for any fixed chosen spare accuracy.

Conclusion: centered Möbius contribution in the low-`a` packet is `O_A(NL^-A)` after taking spare logarithms. No coprimality split is needed for this part because the source maximum includes nonprimitive residues.

## B. Two-variable Euler series

Re-derived from scratch

`F_N(s,t)=sum mu(a)mu(c) 1_{(a,c)|N}/([a,c] a^s c^t)`.

Absolute convergence on positive real parts follows from gcd expansion. Local squarefree states give:

- `p not|N`: `1-p^(-1-s)-p^(-1-t)`;
- `p|N`: `1-p^(-1-s)-p^(-1-t)+p^(-1-s-t)`.

Factor

`F_N(s,t)=Z(s)Z(t)H_N(s,t)`, `Z(s)=1/zeta(1+s)`.

For `u=p^(-1-s)`, `v=p^(-1-t)`:

- generic normalized factor is `1-uv/((1-u)(1-v))`;
- target-prime factor is `1+(p-1)uv/((1-u)(1-v))`.

At `(0,0)` the product is exactly the standard even Goldbach singular series. The target `p=2` factor is `2`; an odd target prime changes the generic factor by `(p-1)/(p-2)`.

### Growing target uniformity

Let `eta=delta_s+delta_t`. Generic primes are absolutely `1+O(p^-2+eta)`; target primes cost `O(p^-1+eta)`. If `eta*ell=O(1)`, split target primes at `2L`:

- small target primes: `p^eta=O(1)`, Mertens sum gives `O(log ell)`;
- large target primes: there are at most `L/log(2L)` since their product divides `rad(N)<=N`; monotonicity gives `O(1)` (or fixed poly-ell with log derivatives).

Thus `H_N` and each required fixed derivative are poly-ell on the actual contour.

Take `T=exp(c sqrt(log R))`, `delta_j~1/sqrt(log R)`. At `log R=ell^3`, `(delta_s+delta_t)ell=O(ell^-1/2)`. This is ample slack.

Hostile correction: fixed negative-strip uniformity is not the theorem one should claim. Shrinking-contour uniformity is enough and is proved.

## C. Mixed Perron kernels

Conventions used:

`K10=sum_{a,c<=R} coeff*log(R/a)`;
`K01` symmetric;
`K00=sum coeff`;
`K11=sum coeff*log(R/a)log(R/c)`.

Perron kernels are respectively `1/(s^2 t)`, `1/(s t^2)`, `1/(s t)`, `1/(s^2 t^2)`.

Since `Z(z)=z+O(z^2)` near zero:

- K10: `Z(s)/s^2` has one simple pole. Its residue leaves `Z(t)H(0,t)R^t/t`, and `Z(t)/t` is analytic. Therefore no final residue.
- K01: symmetric.
- K00: both `Z(s)/s`, `Z(t)/t` analytic, so no residue.
- K11: sequential simple residues leave `H(0,0)=S(N)`.

### Finite Perron check for the sharp `1/t`

The residue argument alone is insufficient because `1/t` is not absolutely integrable at infinite height. Used standard finite Perron on `sigma=1/log R`:

`error_n << (R/n)^sigma min(1,1/(T|log(R/n)|))`, with half weight at equality.

For fixed `c`, gcd expansion gives

`sum_{a<R} gcd(a,c)/(ac) log(R/a) << (log R)^2 tau(c)/c`.

For K00 the same estimate loses one fewer log. Hence the sharp-variable Perron error reduces to a weighted divisor sum.

- Outside `[R/2,2R]`: `|log(R/c)|` bounded below, Dirichlet sum of `tau(c)c^(-1-sigma)` is `O((log R)^2)`, hence `polylog/T`.
- Boundary window `|c-R|<=R/T`: since `T=exp(c sqrt(logR))`, its length is much larger than `sqrt(R)`. The classical divisor summatory formula yields `sum tau(c)<< (R/T)logR+sqrtR`. Dividing by `c~R` gives `O(logR/T+R^-1/2)`.
- Dyadic annuli outward from the boundary acquire factor `R/(TH)` and give `O(logR/T)` per annulus, with only `O(log T)` annuli.

Thus sharp Perron truncation is `O((logR)^C/T+R^-1/2(logR)^C)`, not `R/T`. Apply sequentially for K00; the logarithmic 1/s^2 side is absolutely truncatable.

### Exact integer cutoff

If R is integer, finite Perron gives half weight on a boundary face. For example

`sum_{a<=R} gcd(a,R)/(aR) << tau(R) logR / R`.

With fixed log weights this is `R^-1+o(1) polylog`. Since `logR=ell^3`, this beats every fixed `L^-A`. Route100's literal `R^-1 polylog` endpoint phrase can be weakened to this safer bound without any consequence.

### Contour sizes

On the left zero-free sides one gains `R^-delta=exp(-c sqrt(logR))`; horizontals carry `T^-1` and only powers of logs. Target-prime factors are poly-ell by the shrinking-contour calculation above. Therefore

`K10,K01,K00 << poly(logR,ell) exp(-c sqrt(logR)) + R^-1+o(1) polylog`.

At `logR=ell^3`, `exp(-c sqrt(logR))=exp(-c ell^(3/2))=L^(-c sqrt ell)`, hence for each fixed A

`K10,K01,K00=O_A(L^-A)`,

while `K11=S(N)+O_A(L^-A)`.

## D. Lattice-to-integral check

Fix `a,c<=R`, `g=(a,c)`, `g|N`. The d solutions form one class modulo `q=a/g`, density `g/a`.

Weight

`f(d)=log((N-cd)/a) log d`

on its physical interval is nonnegative and vanishes at the two logarithmic endpoints. Its derivative sign is controlled by

`h(d)=(N-cd)log((N-cd)/a)-cd log d`,

and

`h'(d)=-c(log((N-cd)/a)+log d+2)<0`.

So f is unimodal; `sup f=O(L^2)` and total variation `O(L^2)`.

For one progression, `A_r(x)-x/q=O(1)`. Stieltjes summation therefore yields

`sum_{d=r mod q} f(d) - q^-1 int f = O(L^2)`

uniformly. Summing at most R^2 pairs gives `O(R^2 L^2)`.

Scale verification:

`log(R^2 L^(A+C)/N)=2ell^3+(A+C)logL-logN -> -infinity`.

Therefore `R^2 L^C=o_A(NL^-A)` for every fixed A,C.

After `y=cd`, `(g/a)dd=g/(ac)dy=dy/[a,c]` exactly.

## E. Central kernel / collars / one-main ledger

On `R<=y<=N-R`, all a,c<=R are physically admissible. With `A_X=log(X/R)`, `A_Y=log(Y/R)`,

`J_R=K11+A_X K01+A_Y K10+A_X A_Y K00=S(N)+O_A(L^-A)`

using spare logarithms since `|A_X|,|A_Y|<=L`.

Presentation caveat: outside the central interval the physical integral must keep support `a<=N-y`, `c<=y` (positive logarithmic parts); one must not extend the raw central formula with negative logs. The collars are still negligible: gcd expansion gives `sum gcd(a,c)/(ac)<<L^3`, hence weighted kernel `O(L^5)`, and width O(R) costs `O(RL^5)`.

The separate centered d=1 low-low atom is `O(S(N)R^2L)`. Together with lattice error these are arbitrary-log negligible. Hence

`L_ac(R)=S(N)N+O_A(NL^-A)`.

The source-audited low-a Möbius piece is negligible, so Route100's low-a main remains `S(N)N`. Together with its separately cited standard low-c prime-progression input:

`L_a=S N+small`, `L_c=S N+small`, `L_ac=S N+small`.

Exact inclusion-exclusion gives

`U_R=L_a+L_c-L_ac=S(N)N+O_A(NL^-A)`.

Thus the raw low-boundary union has exactly **one** ordinary Goldbach main.

## Hostile corrections recorded

1. G112 source file mismatch: wrong Murty–Vatwani paper; Route100's actual 2018 PDF is correct.
2. Growing target: use actual shrinking contours, not a fixed negative strip.
3. Route100's mixed Perron paragraph needs a finite-Perron truncation proof for each `1/t`; the proof succeeds.
4. Integer cutoff correction is safely `R^-1+o(1) polylog`, slightly weaker than literal `R^-1 polylog`.
5. Endpoint collars require physical positive-support constraints, but are absolutely negligible.

No repair changes the target asymptotic.

## Numerical diagnostics only

Direct sums for sample even targets showed K10/K01/K00 decreasing with R. For N=30, K10 at R=100,300,800,1500,3000 was about 0.1687, 0.07745, 0.04161, 0.01983, 0.01092; K00 was about 0.02408, 0.002666, -0.000716, -0.000897, -0.000747. Similar decay occurred for N=210 and N=1000. These were not used as proof.

## Final classification

- Möbius-BV exact source hypotheses: **PASS**.
- Abel conversion: **proved; PASS**.
- Mixed local Euler factors / S(N): **proved; PASS**.
- Target factors on actual shrinking contours: **proved; PASS**.
- K10/K01/K00 arbitrary-log: **proved after finite-Perron repair; PASS**.
- Endpoint conventions: **proved negligible**.
- Lattice error O(R^2L^2): **proved and arbitrary-log negligible**.
- Low-low main: **exactly one S(N)N**.
- Route100 low-boundary union within G219 scope: **survives, exactly one S(N)N**.
- Goldbach: **open**.

## Completion record

- RESULT.md SHA-256: `E3013B29FA2E0FE2D7855051DB71C64854DED5D812760A9EFFE3DF7F88A9D198`
- `git diff --check -- outputs/G219`: clean at freeze time.
- No Lean/lake. No push.


## Durable completion / LWS recovery note

After `RESULT.md` was frozen, `child-complete` was initially blocked by pre-existing spawn `spawn_3b7abe24839e4485`. The durable record had never reached `PROMPT_SUBMITTED`; a read-only exact-HWND/PID observation showed the same window had canonicalized from the project root to `https://chatgpt.com/c/6a932199-0ed4-83e8-8a1f-1f69b28617ef`. UIA title/text then independently verified that this exact window was the G219 conversation and contained the exact persisted G219 task prompt. No resend or window close was performed. The existing conversation was adopted with official `child-adopt`; the registry's allowed `RECONCILE_REQUIRED -> COMPLETED` transition was then used with the verified HWND/PID/conversation/worker identity. Finally `child-complete` succeeded with completion ref `sha256:E3013B29FA2E0FE2D7855051DB71C64854DED5D812760A9EFFE3DF7F88A9D198` and legacy task state `COMPLETED`.
