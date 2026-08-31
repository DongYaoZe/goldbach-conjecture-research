# G555 TRACE — hostile source/gcd-ledger audit of G553

Date: 2026-08-31
Durable child: `goldbach-g555-260831`
Logical session: `s_7541dbe87870da4dfb2abf09`
Write scope: `outputs/G555/` only

## 0. Protocol and session

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G555.md`, SHA-256 `a99048d6ae94333b02daa98a4e48d2efce2591fb2e609d478d103beaa60a123c`;
- `tasks/G555_PROMPT.txt`, which fixes durable child id `goldbach-g555-260831`;
- Wave22 manifest `tasks/BATCH_13_G554_G569_MANIFEST.md`.

Started a fresh Local Shell logical session in Goal mode and bound

`goldbach-g555-260831 -> s_7541dbe87870da4dfb2abf09`.

No Lean/lake. No push. Fixed adversarial even target `N`; no target averaging.

G555 is not itself blind, but G554 is the independent blind replay of the same G553 claim. I did not read `outputs/G554/RESULT.md` or `TRACE.md`, so that sibling's independence is preserved.

## 1. Sources inspected

### Project/certified packet

- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`, SHA-256 `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`.
- `outputs/G501/RESULT.md`, SHA-256 `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`.
- `outputs/G540/RESULT.md`, SHA-256 `aa1a95b687769acc90007365f3aacc940e1fbf61ad9a5e3aa519690a96b4a1f8`.
- `tasks/G553.md`, SHA-256 `e7bd04fdbfc19da0572c7eaed010212afaff59d95212a6d2690ba4521c1fe711`.
- `outputs/G553/RESULT.md`, SHA-256 `5358dc89eadf473e9214db470ad450498fa169144f7173f5b772e71addc8b028`.
- `outputs/G553/TRACE.md`, SHA-256 `90d5acdf4aad4bfeb71cccdbea8b53d3bcf91a9f7720be16e10f3a0e317b25a4`.

### Primary source

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.

Local extracted primary text:
`outputs/G483/sources/irving1301.6372.txt`, SHA-256
`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

Literal Lemma 2.1:

\[
\sum_{Y<n\le Z\atop(n,q)=1} e_q(a\bar n)
\ll_\eta
\left((a,q)\left(\frac{Z-Y}{q}+1\right)+q^{1/2}\right)q^\eta.
\tag{T1}
\]

This exact version, including the endpoint `+1`, is the source used below.

## 2. Exact theorem-facing packet

Route214/G501 and G540 certify, after all short parameters are frozen, the balanced Type-II packet

\[
W_C=\sum_{l,m\asymp P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\tag{2.1}
\]

with:

- `C` in a transformed family of cardinality `P^{1+o(1)}`;
- actual divisor-bounded `alpha_l,beta_m`, independent of `C` after the certified scalar/twist removal;
- fixed nonzero integer material numerator `A` on the off-zero packet, with `|A|<=P^{2+o(1)}` in the mesoscopic regime;
- inverse condition `(lm,C)=1`;
- legal enlargement of the physical transformed subset to the corresponding full dyadic integer family.

The second-moment target from G540 is

\[
\sum_C|W_C|^2\ll P^{11/4-\delta}.
\tag{2.2}
\]

For bookkeeping set

\[
gamma_n=\sum_{lm=n}alpha_l beta_m.
\]

Then `|gamma_n|<=P^{o(1)}` and `sum |gamma_n|^2<=P^{1+o(1)}`. G553 does not use a generic compressed theorem here; it retains the cross-pair gcd after opening the square.

## 3. Reciprocity audit

Open the off-diagonal and put

\[
g=(n_1,n_2),\qquad n_1=ga,\qquad n_2=gb,\qquad(a,b)=1.
\]

For `(C,n_1n_2)=1`, additive reciprocity in the convention of Irving/G553 is

\[
e_C(A\bar n)=e_n(-A\bar C)e(A/(Cn)).
\]

Therefore

\[
e_C(A\bar n_1)e_C(-A\bar n_2)
=
 e_{ga}(-A\bar C)e_{gb}(A\bar C)
 e\!\left(\frac AC\left(\frac1{n_1}-\frac1{n_2}\right)\right).
\tag{3.1}
\]

The common modulus is

\[
q'={\rm lcm}(ga,gb)=gab.
\]

A single inverse of `C mod q'` reduces to inverses modulo both `ga` and `gb`. Hence the finite phases give exactly

\[
-\frac{A\bar C}{ga}+\frac{A\bar C}{gb}
=
\frac{A(a-b)\bar C}{gab}\pmod 1,
\]

so

\[
e_{ga}(-A\bar C)e_{gb}(A\bar C)
=e_{gab}(A(a-b)\bar C).
\tag{3.2}
\]

No assumption `(g,a)=(g,b)=1` is needed.

I ran an exhaustive small-integer diagnostic for both additive reciprocity and (3.2); no counterexample occurred. This was only a consistency check, not the proof.

## 4. Archimedean weight / partial summation

The flat factor is

\[
w(C)=e\!\left(
\frac AC(1/n_1-1/n_2)
\right).
\]

With `|A|<=P^{2+o(1)}`, `C=P^{1+o(1)}`, `n_i\asymp P`,

\[
|1/n_1-1/n_2|\ll P^{-1}.
\]

Thus its phase size is `P^{o(1)}` and

\[
\int_{C\text{-interval}}|w'(t)|dt\le P^{o(1)}.
\]

Applying Abel/partial summation only asks for Irving Lemma 2.1 on truncated subintervals, which (T1) supplies uniformly. No material-frequency family count is introduced.

## 5. Literal Irving normalization and endpoint `+1`

Set

\[
B=A(a-b),\qquad D=(B,q'),\qquad q'=gab\asymp P^2/g.
\]

Let the exact frozen transformed interval have length `H=P^{1+o(1)}`. From (T1), after partial summation,

\[
S_C
\ll
P^{o(1)}
\left(D(H/q'+1)+q'^{1/2}\right).
\tag{5.1}
\]

Because `g\ll P`,

\[
H/q'\ll P^{o(1)}g/P\le P^{o(1)}.
\]

Since `1<=D<=q'`,

\[
D\le\sqrt{Dq'},
\qquad
\sqrt{q'}\le\sqrt{Dq'}.
\]

Therefore

\[
S_C
\ll
P^{o(1)}\sqrt{Dq'}
\asymp
P^{1+o(1)}g^{-1/2}D^{1/2}.
\tag{5.2}
\]

This is precisely the G553 theorem-facing factor. The source's `+1` has not been dropped.

Clarification: if one interprets `C~P` as literally constant-width dyadic scale then `H/q'=O(1)`; on the exact transformed packet it is safer to retain `P^{o(1)}` because of a frozen subpower cofactor. This is exponent-neutral.

## 6. The key gcd inequality

G553 claims

\[
D=(A(a-b),gab)
\le (A,ab)(A(a-b),g).
\tag{6.1}
\]

Since `(a,b)=1`, `(a-b,ab)=1`.

For each prime set

\[
t=v_p(A),\ u=v_p(a-b),\ v=v_p(ab),\ s=v_p(g).
\]

At least one of `u,v` is zero. The left valuation is

\[
L_p=\min(t+u,s+v),
\]

and the right valuation is

\[
R_p=\min(t,v)+\min(t+u,s).
\]

- If `u>0`, then `v=0` and `L_p=min(t+u,s)=R_p`.
- If `v>0`, then `u=0`; direct subcases `s<=t`, `s>t` give `L_p<=min(t,v)+min(t,s)=R_p`.
- If `u=v=0`, equality holds.

Hence (6.1) is correct valuation by valuation. Exhaustive small-tuple testing also found no failure.

## 7. `S1` audit

Define

\[
S_1=\sum_{g\asymp G}\sum_{a,b\asymp X}(A,ab),
\qquad X=P/G.
\]

After using (6.1) on the actual coprime pairs, dropping `(a,b)=1` enlarges the sum.

For nonzero `A`,

\[
(A,ab)=\sum_{d|A,d|ab}\varphi(d).
\]

For each `d|ab`, split the exponent of every prime in `d` between `d_1|a` and `d_2|b`, `d_1d_2=d`. There are at most `tau(d)` allocations.

A possible hidden endpoint was the count of multiples in a dyadic interval. But every effective `d_i` divides an integer `a` or `b` of size `asymp X`, so `d_i=O(X)` and

\[
\#\{a\asymp X:d_i|a\}=O(X/d_i+1)=O(X/d_i).
\]

Thus

\[
\#\{a,b\asymp X:d|ab\}
\ll X^2\tau(d)/d.
\tag{7.1}
\]

No endpoint is uncharged. Therefore

\[
S_1
\ll GX^2
\sum_{d|A}\frac{\varphi(d)\tau(d)}d
\ll GX^2P^{o(1)}.
\]

For `0<|A|<=P^{2+o(1)}`, the last factor is uniform because `sum_{d|A}tau(d)=P^{o(1)}`. Hence

\[
S_1\ll P^2G^{-1}P^{o(1)}.
\tag{7.2}
\]

PASS.

## 8. `S2` audit

Define

\[
S_2=\sum_{g\asymp G}\sum_{a,b\asymp X}(A(a-b),g).
\]

Expand

\[
(A(a-b),g)
=\sum_{d|g,d|A(a-b)}\varphi(d).
\]

Let

\[
h=d/(d,A).
\]

Valuation by valuation,

\[
d|A(a-b)\iff h|a-b.
\]

Because this is the **off-diagonal**, `a-b!=0`. If the condition is effective then

\[
h\le |a-b|\ll X.
\]

Therefore

\[
\#\{a,b\asymp X:a\ne b,\ h|a-b\}
\ll X(X/h+1)
\ll X^2/h.
\tag{8.1}
\]

The `+1` in the pair count is thus charged by `h=O(X)`.

The number of `g\asymp G` divisible by `d` is

\[
O(G/d+1),
\]

so both pieces give

\[
S_2\ll
GX^2\sum_{d\le O(G)}\frac{\varphi(d)(d,A)}{d^2}
+
X^2\sum_{d\le O(G)}\frac{\varphi(d)(d,A)}d.
\tag{8.2}
\]

For the first divisor sum,

\[
\sum_{d\le O(G)}\frac{\varphi(d)(d,A)}{d^2}
\le
\sum_{d\le O(G)}\frac{(d,A)}d
\ll \tau(A)\log P=P^{o(1)}.
\tag{8.3}
\]

For the second,

\[
\sum_{d\le O(G)}(d,A)
=
\sum_{e|A}\varphi(e)\#\{d\le O(G):e|d\}
\]

is

\[
\ll G\tau(A)
+\sum_{e|A,e\le O(G)}\varphi(e)
\ll GP^{o(1)},
\tag{8.4}
\]

because each divisor in the final sum is `O(G)` and there are `P^{o(1)}` divisors.

Thus both the main `G/d` count and its endpoint `+1` are paid, yielding

\[
S_2\ll GX^2P^{o(1)}=P^2G^{-1}P^{o(1)}.
\tag{8.5}
\]

PASS.

## 9. Fixed adversarial numerator dependence

The task specifically asks whether G553 silently treats `A` as an absolute fixed constant. It does not need to.

For every nonzero integer

\[
|A|\le P^{2+o(1)},
\]

standard divisor estimates give uniformly

\[
\tau(A)^K=P^{o(1)}
\]

for every fixed `K`. The `S1,S2` divisor sums use only this type of dependence. Irving Lemma 2.1 itself contributes `q'^eta` and has no primitive-numerator requirement.

However `A=0` is different: `(0,ab)=ab` and `(0,g)=g`, so the divisor formulas over divisors of `A` are not valid. This is the main wording repair. Route214/G501 places the present Type-II object in the nonzero material-frequency packet and treats zero/principal pieces separately. Therefore the physical G553 component survives, but its standalone lemma statement should say `A!=0`.

## 10. Physical transformed modulus enlargement

G501 independently hostile-certified the exact step used here:

1. all short cofactor/character parameters are frozen;
2. the joint Fourier transform makes the Type-II coefficient arrays independent of transformed modulus `C`;
3. every remaining pure modulus scalar has modulus bounded before enlargement;
4. the physical map from the varying giant-prime modulus to transformed `C` is injective on the packet;
5. therefore for any nonnegative quantity, including `|W_C|^2`,
   \[
   \sum_{C\in\mathcal C(P)}|W_C|^2
   \le
   \sum_{C\text{ in full dyadic interval}}|W_C|^2.
   \]

Added moduli need not correspond to physical quotients: the quotient-dependent twist was already removed. The inverse condition `(C,n_1n_2)=1` remains inside the definition of the added `W_C` and is exactly the restriction accepted by Irving Lemma 2.1 after opening the square.

No extra factor of the number of moduli is restored after (5.2); Irving already sums the full `C` interval.

PASS.

## 11. Final exponent ledger

From (6.1), Cauchy, (7.2), and (8.5),

\[
\sum_{g\asymp G}\sum_{a,b\asymp X}D^{1/2}
\le(S_1S_2)^{1/2}
\ll P^2G^{-1}P^{o(1)}.
\tag{11.1}
\]

Multiply by (5.2):

\[
P^{1+o(1)}G^{-1/2}
\cdot
P^2G^{-1}P^{o(1)}
=
P^{3+o(1)}G^{-3/2}.
\tag{11.2}
\]

Divisor-bounded `gamma_{n_1}gamma_{n_2}` costs only `P^{o(1)}`. The diagonal `n_1=n_2` is excluded and remains `P^{2+o(1)}` separately.

At

\[
G=P^{1/6+epsilon},
\]

(11.2) is

\[
P^{3-(3/2)(1/6+epsilon)+o(1)}
=P^{11/4-(3/2)epsilon+o(1)}.
\]

Only `O(log P)` dyadic `G` layers occur, so summing all larger layers preserves the same fixed power margin.

This confirms both the G553 component exponent and the threshold.

## 12. Component-versus-whole and endpoint discipline

The G553 lemma is not a new physical first-moment partition. The cross gcd

\[
g=(l_1m_1,l_2m_2)
\]

exists only after the positive modulus second moment has been opened. The exact conclusion is that the large-`g` contribution to that second moment is subcritical.

The following remain outside the new lemma and stay in their inherited Route214/G501 ledgers:

- zero frequency / centered zero-mode cancellation;
- principal term;
- nonprimitive and Type-I descents;
- physical prime-power isolation;
- squarefree/diagonal endpoint repairs from the I30/I29D architecture;
- any signed Möbius/kappa cancellation before the positive second moment.

No whole balanced-I30 closure follows.

## 13. Verdict

`M_G^off << P^(3+o(1)) G^(-3/2)` — **PASS WITH SCOPE CLARIFICATIONS**.

`G >= P^(1/6+epsilon)` implies a fixed G540-target saving with `delta=3epsilon/2` — **PASS**.

Required parent-side wording repair if promoted:

- state explicitly `0<|A|<=P^(2+o(1))` on the off-zero packet;
- if writing the literal transformed scale, allow the frozen `P^o(1)` cofactor in the `C` interval and keep it inside the harmless `P^o(1)` loss.

No exponent changes. Whole balanced I30 and binary Goldbach remain **OPEN**.

## 14. Completion discipline

Only `outputs/G555/**` is written. `RESULT.md` and `TRACE.md` are the mathematical artifacts; `RESULT.sha256` will be written after the final result freeze as required by the task packet.

Completion validation performed:

- strict UTF-8/control check: PASS;
- `git diff --check -- outputs/G555`: PASS before freezing RESULT;
- native `secret_scan` over `outputs/G555`: no findings;
- `RESULT.md` frozen read-only;
- frozen `RESULT.md` SHA-256: `760060801cabc90aa2482279fbfdae3df0c9b9e1189287bf9ddd9099f2573d31`;
- `RESULT.sha256` written as `760060801cabc90aa2482279fbfdae3df0c9b9e1189287bf9ddd9099f2573d31  RESULT.md`.

Post-freeze validation passed with exact scope `RESULT.md`, `RESULT.sha256`, `TRACE.md`; the sidecar matches the frozen bytes, `RESULT.md` remains read-only, `git diff --check` passes, and the final secret scan has no findings.

Durable completion accepted:

`goldbach-g555-260831` -> `COMPLETED`, completion ref
`outputs/G555/RESULT.md#sha256=760060801cabc90aa2482279fbfdae3df0c9b9e1189287bf9ddd9099f2573d31`.
