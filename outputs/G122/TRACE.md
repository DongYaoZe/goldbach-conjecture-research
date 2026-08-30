# G122 TRACE — eta>1/3 Chen/Wu/beta-sieve closure audit

Date: 2026-08-29
Durable child: `goldbach-g122-260829`
Logical session: `s_734951a42b8e00e5c6d38fd1`
Session run: `r_4c3c34b1d7998463b3971c0b`

## Trace

- Started a fresh Local Shell durable logical session in Goal mode and bound it with
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g122-260829 --session-id s_734951a42b8e00e5c6d38fd1`.
- Read `00_RESEARCH_PROTOCOL.md`, `tasks/G122.md`, Routes 006, 009, 010, 026, 035, 062, 064, 068, and hostile audits G97/G98/G108/G119/G120 plus parity/sieve audits G27/G31/G38.
- During G122, G121 completed. I then read G121 RESULT+TRACE. This matters: G121 proves the rough deletion is legal at `eta>=1/3`, but refutes the stronger localization “all remaining negative mass has `a>alpha` or `W_high!=0`.”
- G119/G120 independently confirm the Route064 bulk centered formula (after globally negligible primitive/nonprimitive bookkeeping): for squarefree composite `m`,
  `E_m(alpha)=W_high,alpha(m)+S(N) mu(m)+O_A(log^{-A} N)` in the valid bulk range.
- Route010 supplies the sharp worst-case reserve
  `S(N)(1-A(N))N >= (e^gamma-o(1)) N/log N`, with equality scale on even primorial targets; `e^gamma=1.781072417990...`.

### 1. Earliest structural support failure: nonrough negativity is not P2-only and not crossing-only

G121 gives the exact identity for `m=a r`, where `a` is the product of all prime factors `<=alpha` and `P^-(r)>alpha`: if `a<=alpha`, then

`W_low,alpha(m)=Lambda(a)`.

Hence for squarefree composite `m`, `W_high=-Lambda(a)`. If `a=p1 p2<=alpha` is a squarefree composite and `r=q>alpha` is prime, then

`W_high=0`, `mu(m)=-1`, and in the bulk

`E_m(alpha)=-S(N)+o(1)<0`.

This is an `Omega(m)=3` parity-only negative cell with **zero derivative weight** and no smooth-core crossing `a>alpha`. It is outside the `P2` support of Chen/Wu's Goldbach certificate. Therefore a closure plan that attacks only P2 semiprime crossings or only `a>alpha` sectors is incomplete before any numerical sieve constant is considered.

G121 gives an exact finite primitive witness at `N=10^6`, `eta=0.4`, `alpha=251.1886...`:
`m=7*31*311=67487`, `a=217<=alpha`, `r=311>alpha`, `N-m=932513` prime, `W_high=0`, `mu(m)=-1`, and the complete finite mean gives centered coefficient `-1.751174803523...<0`.

Thus the G122 target must be the **whole nonrough sector**, not merely smooth-core product crossings.

### 2. Linear beta-sieve calibration

For the reflected prime sequence in the complement variable, ordinary BV gives level
`D=N^{1/2} log^{-B}N`. With `z=alpha=N^eta`,

`s=log D/log z = 1/(2 eta)+o(1)`.

Since `1/3<eta<1/2`, `1<s<3/2`. The standard linear sieve functions satisfy
`f(s)=0` for `0<s<=2` and `F(s)=2e^gamma/s` for `0<s<=3` (Matomaki–Zuniga Alterman, *Weighted sieves with switching*, Lemma 2.5 / equations (2.4)-(2.5), ultimately Friedlander–Iwaniec). Hence the ordinary lower beta-sieve is identically zero in the entire eta>1/3 phase. A positive lower sieve would require a legal level exponent `theta>2 eta>2/3`.

Even hypothetically inserting the structured-modulus `theta=5/8` exponent gives `s=(5/8)/eta<15/8<2`, so the lower function is still zero. More importantly, G38 already shows that the exact Route006 weights are not the well-/triply-well-factorable weights to which the 5/8-type prime-distribution theorems apply.

The exact Goldbach local survival product for the unswitched one-dimensional complement sieve is

`V_N(z)=prod_{3<=l<z, l∤N} (l-2)/(l-1)`

because `A_d ~ N/phi(d)` for `(d,N)=1`. Using
`(l-2)/(l-1)=(1-1/l)(1-1/(l-1)^2)` and Mertens,

`V_N(N^eta)=(e^{-gamma}/(eta log N)+o(1/log N)) S(N)`.

Thus the BV upper linear-sieve main constant is
`F(s) V_N(alpha) N = (4+o(1)) S(N) N/log N`.
This records the exact local/sieve scale: ordinary one-sided sieving naturally carries the full Goldbach singular factor `S(N)`, whereas the Route010 worst-case reserve is only `e^gamma N/log N`.

### 3. Exact Wu switching constants and the clean P2 witness cell

Route009 reconstructs Wu 2008 Lemma 2.2 with residual-cofactor semantics. With
`a=1/11.49=0.087032201915...`, `b=1/6.18=0.161812297735...`, and
`g=1/2-3a=0.238903394256...`, the exact semiprime certificate has weight profile
`0,1,2,3,4`, and every semiprime `rs` with `r,s>=N^{1/3}` has weight exactly `4`, the same as a prime complement. This is the parity-blind large-large cell.

Take any fixed `eta>1/3` and choose `beta` with `1/3<beta<eta`; for example at `eta=2/5`, take `beta=11/30`. Consider squarefree complements

`m=pq`, `p~N^beta`, `q>N^eta`, `pq<N`.

Then `p<=alpha<q`, so the only low divisors are `1,p` and exactly
`W_high(m)=-log p`. Since `mu(m)=+1`,

`E_m(alpha)=S(N)-log p+o(1)=-(beta+o(1))log N`,

because uniformly `S(N)=O(log log N)=o(log N)` by the usual support-budget/Mertens bound (also visible from Route010's primorial extremizer). Hence this is a genuinely negative nonrough P2 crossing sector. But both `p` and `q` exceed `N^{1/3}`, so Wu assigns it the maximal weight `4`, exactly the same weight as a prime complement. Chen/Wu switching therefore does not distinguish or suppress this Route006-negative sector.

The newest unconditional `(1+1.9)` theorem is compatible with the same witness: choose additionally `beta<9/19`. Then for the main-scale relation `q=N^{1-beta+o(1)}` one has `p<=q^{0.9}`. Since `9/19>1/3`, such a beta exists for every `eta>1/3`. Thus the 2026 `p+rq`, `r<=q^0.9` advance does not exclude the G122 negative semiprime geometry.

Finite sanity witness (not used as proof): for `N=10^8`, `eta=0.4`, `alpha=1584.893...`, the prime pair `p=859`, `q=11909` has `N^{1/3}<p<=alpha<q`, `m=pq=10229831`, and `N-m=89770169` prime. Direct divisor algebra gives
`W_high=log q-log(pq)=-log 859=-6.7557689...`.

### 4. Local factor of the witness prime-pair sector and reserve mismatch

For fixed odd `p∤N`, the two forms in the residual variable are `q` and `N-pq`. Their local forbidden-residue count is: one class at `l=2`, one class for odd `l|N`, one class at `l=p`, and two classes otherwise. Therefore their exact Hardy–Littlewood/Selberg local product is

`S_p(N)=S(N)*(p-1)/(p-2)=(1+o(1))S(N)`

for `p~N^beta` (and for primorial targets `p` is far larger than every prime factor of `N`). Any positive termwise upper-sieve majorant of this shell therefore retains the full `S(N)` local factor.

A single multiplicative dyadic shell `p in (P,2P]`, `P=N^beta`, already has the natural weighted scale `constant(beta)*S(N)N/log N`: the `log p` derivative cancels the prime-density logarithm from summing over `p`. Summing the fixed exponent interval `1/3<log p/log N<eta` contains `Theta(log N)` such shells and naturally reaches `S(N)N` scale under termwise upper bounds. This is the same derivative/log-budget mechanism isolated abstractly in Route026.

Along the Route010 extremizing even primorials, `S(N)~e^gamma log log N`, while the available reserve is only `(e^gamma+o(1))N/log N`. Thus a pure local upper-sieve estimate of fixed positive constant times `S(N)N/log N` cannot prove the requested uniform `<e^gamma N/log N` budget; it needs an additional nonlocal cancellation/gain of order at least `1/log log N` even for a single fixed shell on the extremal sequence. Across a fixed exponent interval it needs an additional full logarithm beyond termwise counting.

This is a method failure statement. A Hardy–Littlewood estimate for the actual witness mass would be heuristic and is not promoted to a theorem.

Finite stress test (evidence only), using only clean prime `n=N-pq` and `N^{1/3}<p<=N^0.4<q`, summing `Lambda(n)*(log p-S(N))_-`:
- `N=100000`: negative mass / `(e^gamma N/log N)` = `0.672`;
- `N=200000`: `0.791`;
- `N=500000`: `0.782`;
- `N=1000000`: `0.964`.
This does not establish an asymptotic lower bound, but it strongly rejects any claim that the clean witness cell is numerically negligible.

### 5. Smooth-core crossing a>alpha

Let `m=a r`, where `a` is the complete product of prime factors `<=alpha` and `P^-(r)>alpha`. If `a>alpha`, every low divisor is exactly a divisor `d|a` with `d<=alpha`, so for squarefree composite `m`

`W_high(m)=sum_{d|a, d<=alpha} mu(d) log d`,

and

`E_m=W_high(m)+S(N)mu(a)mu(r)+small`.

This truncated Boolean sum has no fixed sign. A clean negative crossing is
`a=p1 p2>alpha` with `p1,p2<=alpha`, and rough remainder `r=q` prime. If the only low divisors of `a` are `1,p1,p2`, then
`W_high=-log(p1p2)` and `mu(m)=-1`, hence
`E_m=-log(p1p2)-S(N)+small<0`.

Finite sanity witness at `N=10^8`, `eta=0.4`: `p1=41`, `p2=43`, `a=1763>alpha`, `q=5953>alpha`, `m=10495139`, and `N-m=89504861` prime. The exact high coefficient is `-log 1763=-7.474772...`, and the centered parity term has the same negative sign.

Route062/G108 shows why this crossing cannot be dismissed by the earlier boundary-support trick: for a selected small `p`, boundary high divisors satisfy `d<=alpha^2`, so low complementary modulus only gives `m<=alpha^2 sqrt(N) polylog = N^{1/2+2eta+o(1)}`, which is vacuous rather than power-small for `eta>1/3`. Factor-restricted Route011 centering is illegal; only whole unfiltered high-k blocks may use Route011.

### 6. Literature calibration

- Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), 367–387; arXiv:0709.3764.
- K. Matomaki and S. Zuniga Alterman, *Weighted sieves with switching*, arXiv:2405.19063. Linear sieve: `f(s)=0` for `s<=2`, `F(s)=2e^gamma/s` for `s<=3`.
- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28 (2026), 39–61, DOI 10.59277/mrar.2026.28.78.1.2.39: `D_{1,2}(N)>=1.9728 C(N)N/log^2N`; the proof uses weighted sieve, switching, modern distribution levels, Chen double sieve, and Harman sieve. This is a P2 lower bound, not a sign estimate for `W_high+S(N)mu(m)`.
- Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026): `N=p+rq` with `r=1` or prime and `r<=q^0.9`; it remains an almost-prime conclusion and permits the witness exponent geometry above.

## Emerging disposition

No closure. There are three nested failures, in chronological logical order:

1. **support failure of a P2/crossing-only attack:** G121's `a=p1p2<=alpha`, rough-prime remainder cell is negative with `W_high=0` and lies outside P2 support;
2. **beta-sieve parity failure:** at `z=N^eta`, `eta>1/3`, the legal ordinary sieve parameter satisfies `s<2`, so `f(s)=0`; even a hypothetical `5/8` level would leave `s<2`;
3. **Chen/Wu and constant failure after switching:** the large-large P2 witness has Wu weight exactly `4` (prime/semiprime blind), while termwise upper bounds retain the full `S(N)` local factor and derivative log weight, missing the Route010 `e^gamma N/log N` reserve without genuinely signed cross-sector cancellation.

The only plausible rescue is a new signed parity-sensitive coupling across nonrough `Omega` layers / Buchstab cells, not a stronger numerical evaluation of the same nonnegative Chen/Wu or beta-sieve majorants.

## Freeze / completion

Final `RESULT.md` SHA-256 independently matched by PowerShell `Get-FileHash` and Python `hashlib`:

`eb61c638fcc6268e75fa50a304c7a45af0cbf4989da6b20638f3ce94de8c65d4`

Persisted in `RESULT.sha256`. Completion reference: `sha256:eb61c638fcc6268e75fa50a304c7a45af0cbf4989da6b20638f3ce94de8c65d4`.
LWS `child-complete` returned `durable_task_status=completed`, `generation=1`, `protocol_revision=4`, `legacy_task_state=COMPLETED`, with the completion reference above.

Constraints observed: only `outputs/G122` was written; no Lean/lake; no git push.
