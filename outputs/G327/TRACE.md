# G327 TRACE — independent hostile duplicate of derivative actual-modulus Type-I deletion

Date: 2026-08-30  
Durable child: `goldbach-g327-260830`  
Logical session: `s_082f049733ce98dae2c85daf`

## T0. Isolation / protocol fence

This child is an independent hostile duplicate of G295. Before the independent derivation and verdict below were durably written, I did **not** read `outputs/G295/RESULT.md`, `outputs/G295/TRACE.md`, or `PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md` because Route127's title indicates it could encode the blinded result.

Read independently before the blind verdict:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G327.md`, SHA-256 `5296645b2e148e5709beb5101f5fd06249f1aaa7843aa606215bb806fcc260f6`.
- Routes111/118/121/123/126, hashes recorded in T10.
- Primary maximal Möbius-BV source: H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341, Corollary 1 on original p.328. The cached original-page image was inspected directly.
- Independent restatement/check: M. Ram Murty and A. Vatwani, *A remark on a conjecture of Chowla*, Proposition 3 on journal p.115 (PDF p.5), explicitly citing Siebert–Wolke Corollary 1.

No Lean/lake and no push.

## T1. Starting object

Route123 defines
\[
D_R(y):=\sum_{q\mid y}c_R(q)\mu(y/q)\log q,
\qquad
\mathcal B_1(N):=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk),
\]
where Route118's selector coefficient is
\[
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s),
\qquad
R=\exp((\log\log(3N))^3).
\]
Route118 gives
\[
c_R(q)=0\quad(2\le q\le R),
\]
and, for nonzero `q>1`,
\[
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\]
It also gives the reciprocal family bound
\[
\sum_q \frac{|c_R(q)|\tau(q)}q\ll (\log R)^4.
\tag{T1.1}
\]

The target is to determine whether the derivative correlation has a legal Möbius-BV Type-I deletion in the `q` coordinate, without averaging the fixed even target `N` and without positive Cauchy/BDH.

## T2. Exact q-expansion; log q kills q=1

Open `D_R` before taking absolute values:
\[
\begin{aligned}
\mathcal B_1(N)
&=\sum_{dk<N}\mu(d)\log k
  \sum_{q\mid N-dk}c_R(q)\mu((N-dk)/q)\log q\\
&=\sum_{q\ge1}c_R(q)\log q
  \sum_{\substack{d,k,m\ge1\\dk+qm=N}}
     \mu(d)\mu(m)\log k.
\end{aligned}
\tag{T2.1}
\]
This is an exact finite rearrangement. Since `log 1=0`,
\[
\boxed{\text{the entire }q=1\text{ atom vanishes identically in }\mathcal B_1(N).}
\tag{T2.2}
\]
Thus the Route121 no-free-lunch atom is absent from this derivative itself. No cancellation theorem is being used to remove it.

Using `Lambda=mu*log`, the inner sum is also exactly
\[
S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
\]
so
\[
\mathcal B_1(N)=\sum_{q>1}c_R(q)(\log q)S_q(N).
\tag{T2.3}
\]

## T3. High-q derivative tail is still arbitrary-log negligible

The extra factor `log q` requires rechecking Route118's high-q truncation rather than silently quoting the unweighted tail.

Trivially
\[
|S_q(N)|\le \frac Nq\log N.
\tag{T3.1}
\]
Because `c_R=b_R*h_R`, with `b_R(s)=\mu(s)1_{s\le R}` and `h_R(h)=1_{P^+(h)\le R}`, we have
\[
|c_R|\le |b_R|*h_R.
\]
Take
\[
\sigma=\frac1{2\log R}.
\]
For `p<=R`, `p^\sigma<=e^{1/2}`. Euler-product comparison therefore gives
\[
\sum_q\frac{|c_R(q)|\log q}{q^{1-\sigma}}
\ll (\log R)^{C_0}
\tag{T3.2}
\]
for an absolute fixed `C_0`; the one logarithmic moment costs only an additional `O(log R)` factor since
\[
\sum_{p\le R}\frac{\log p}{p}=O(\log R).
\]
Consequently
\[
\sum_{q>Q}\frac{|c_R(q)|\log q}{q}
\le Q^{-\sigma}(\log R)^{C_0}.
\tag{T3.3}
\]
For every requested final power `A`, choose
\[
Q_A=\exp(C_A\log R\log L),\qquad L=\log(3N),
\tag{T3.4}
\]
with `C_A` large enough. Then
\[
Q_A=N^{o(1)},
\qquad
\sum_{q>Q_A}\frac{|c_R(q)|\log q}{q}\ll_A L^{-A-3},
\tag{T3.5}
\]
and hence by (T3.1)
\[
\boxed{
\sum_{q>Q_A}c_R(q)(\log q)S_q(N)
\ll_A NL^{-A}.
}
\tag{T3.6}
\]
This proof is sign-insensitive only after the exact q-expansion and only for the already-small smooth tail.

## T4. Exact actual modulus

Fix a surviving `q` with `R<q<=Q_A`, and fix `d`. Put
\[
g=(d,q),\qquad d=ga,\qquad q=gr.
\]
Then `(a,r)=1`. The equation
\[
dk+qm=N
\]
has no solutions unless
\[
g\mid N.
\tag{T4.1}
\]
When `g|N`, divide by `g`:
\[
ak+rm=N/g.
\tag{T4.2}
\]
Viewing `m` as the Möbius progression variable, reduce modulo `a`:
\[
rm\equiv N/g\pmod a.
\]
Since `(r,a)=1`, this is one residue class
\[
\boxed{
m\equiv \bar r\,N/g\pmod a,\qquad a=\frac d{(d,q)}.}
\tag{T4.3}
\]
Therefore the **actual progression modulus is**
\[
\boxed{a=d/(d,q),}
\tag{T4.4}
\]
not the physical divisor `d`.

The residue in (T4.3) can be nonprimitive:
\[
\gcd(\bar r N/g,a)=\gcd(N/g,a)
\]
need not equal 1. Hence a reduced-residue Bombieri–Vinogradov theorem would not suffice.

## T5. Primary theorem audit: all-residue maximal Möbius BV

Siebert–Wolke 1971, Corollary 1, original p.328, states that for every `A>0` there is `B=B(A)>0` such that
\[
\boxed{
\sum_{k\le x^{1/2}/(\log x)^B}
\max_{l}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv l\pmod k}}\mu(n)\right|
\ll_A \frac{x}{(\log x)^A}.
}
\tag{T5.1}
\]
The displayed `max_l` has **no coprimality condition**. This is exactly the primitive/nonprimitive feature required by (T4.3). The averaging variable is the modulus `k`; the theorem is maximal in the endpoint `y` and uniform in every residue class `l`.

Murty–Vatwani, Proposition 3, journal p.115 / PDF p.5, restates the same theorem as a Bombieri–Vinogradov result for Möbius and likewise maximizes over all residues `a (mod q)` and all `y<=x`.

For G327 we apply (T5.1) with
\[
x=X_q:=N/q.
\tag{T5.2}
\]
Since `q<=Q_A=N^{o(1)}`, `X_q=N^{1-o(1)}` and `log X_q\asymp L` uniformly.

## T6. Abel summation with the exact endpoint

For fixed `(q,g,a)` satisfying the exact gcd conditions, `d=ga`. In (T4.2),
\[
k=\frac{N/g-rm}{a}=\frac{N-qm}{d}.
\]
The allowed positive integers `m` lie in the single residue class (T4.3) and satisfy
\[
1\le m\le \frac{N-d}{q}<X_q.
\]
The weight
\[
w(m)=\log\frac{N-qm}{d}=\log k
\]
is monotone on the physical interval, has endpoint size `O(L)`, and total variation `O(L)`. Thus partial summation gives
\[
\left|
\sum_{\substack{m\le (N-d)/q\\m\equiv \bar r N/g\,(a)}}
\mu(m)\log\frac{N-qm}{d}
\right|
\ll L\max_{Y\le X_q}
\left|\sum_{\substack{m\le Y\\m\equiv \bar r N/g\,(a)}}\mu(m)\right|.
\tag{T6.1}
\]
This keeps the Möbius sign until the cited maximal theorem legally controls it.

## T7. Complete (q,g) family ledger

Fix `q`. The possible gcd values satisfy
\[
g=(d,q),\qquad g\mid q,\qquad g\mid N,
\]
so there are at most `tau(q)` possible `g`.

For fixed `(q,g)`, writing `d=ga`, the exact condition `(d,q)=g` becomes
\[
(a,q/g)=1.
\tag{T7.1}
\]
Each actual modulus `a` corresponds to exactly one physical `d=ga`; there is no further multiplicity. After applying (T6.1), we may discard the subset condition (T7.1), the coefficient `mu(ga)`, and any zero coefficients by absolute value, because the full modulus sum is exactly what (T5.1) controls.

Hence for any `A_1`, if `B=B(A_1)` is the Siebert–Wolke exponent, the complete Type-I part for fixed `q,g`, namely
\[
\frac d{(d,q)}=a\le \frac{X_q^{1/2}}{(\log X_q)^B},
\tag{T7.2}
\]
is bounded by
\[
\ll_{A_1} L\frac{X_q}{(\log X_q)^{A_1}}.
\tag{T7.3}
\]
Summing over `g` costs at most `tau(q)`. Restoring the exact outer coefficient gives
\[
\ll N L^{1-A_1}
\sum_{R<q\le Q_A}\frac{|c_R(q)|\tau(q)\log q}{q},
\tag{T7.4}
\]
uniformly because `log X_q\asymp L`.

Route118's certified reciprocal family bound (T1.1) yields
\[
\sum_{q\le Q_A}\frac{|c_R(q)|\tau(q)\log q}{q}
\le (\log Q_A)\sum_q\frac{|c_R(q)|\tau(q)}q
\ll (\log Q_A)(\log R)^4=L^{o(1)}.
\tag{T7.5}
\]
Thus choosing `A_1` with a fixed amount of spare logarithmic room gives, for every requested `A`,
\[
\boxed{\mathcal B_{1,\mathrm{TypeI}}(N)\ll_A NL^{-A}.}
\tag{T7.6}
\]
There is no hidden count of all `d`, no `Q_A` cardinality loss, and no positive second moment. The only outer multiplicity is the explicit `tau(q)` from `g|q`, absorbed by (T1.1).

## T8. Blind reusable lemma

For every fixed `A>0` there exist constants `B=B(A)` and `C_A` such that, with
\[
Q_A=\exp(C_A\log R\log L)=N^{o(1)},\qquad X_q=N/q,
\]
one has
\[
\boxed{
\begin{aligned}
\mathcal B_1(N)
&=\sum_{\substack{R<q\le Q_A\\c_R(q)\ne0}}
 c_R(q)\log q
 \sum_{\substack{dk+qm=N\\
d/(d,q)>X_q^{1/2}/(\log X_q)^B}}
 \mu(d)\mu(m)\log k\\
&\qquad+O_A(NL^{-A}).
\end{aligned}
}
\tag{T8.1}
\]
All variables are positive integers. This is uniform for every fixed even `N` once `N` is sufficiently large. No averaging over `N` occurs.

Classification before unblinding: **PROVED LEMMA from the exact expansion, elementary smooth-tail truncation, Route118's certified selector reciprocal bound, and Siebert–Wolke Corollary 1.**

## T9. Does this really go above Route111?

The physical Type-I inequality (T7.2) is equivalent to
\[
\boxed{
d\le g\frac{(N/q)^{1/2}}{(\log(N/q))^B}
=\frac{g}{\sqrt q}\frac{\sqrt N}{(\log(N/q))^B},
\qquad g=(d,q).}
\tag{T9.1}
\]
Thus the gain over a physical square-root collar is the factor
\[
\frac g{\sqrt q}.
\]

- If `g<=sqrt(q)`, there is no power/geometric enlargement relative to the bare square-root scale.
- To lie **above Route111's actual collar** `d<=sqrt(N)L^{-B_0}`, the exact comparison is
\[
\frac{g}{\sqrt q}(\log(N/q))^{-B}>L^{-B_0}.
\tag{T9.2}
\]
Thus `g>sqrt(q)` alone identifies the geometric gain, while (T9.2) is the precise above-Route111 criterion when the two BV logarithmic exponents differ.
- In the extreme `g=q` (possible only when `q|N`; nonzero `mu(d)` further forces compatible squarefreeness), the physical reach is
\[
d\lesssim \frac{\sqrt{Nq}}{L^B},
\tag{T9.3}
\]
which can lie above `sqrt(N)` and certainly above the Route111 logarithmic collar once the `g=q` sector is present: every surviving nontrivial selector `q` is already `q>R`, and `R=exp((log log N)^3)` dominates every fixed power of `log N`.

This is a genuine **coordinate-region deletion when such gcd-heavy terms are present for the adversarial fixed `N`**. It does not assert that every `N` supplies such a large gcd, and it does not delete the original Route111 `q=1` core; here `q=1` vanished because of `log q`.

### Exact finite checker / witness

A pure-integer checker (no numerical logarithms needed) was run on small models. It enumerated the direct divisor definition of `D_R`, the q-expanded equation `dk+qm=N`, and verified term-by-term that the lists coincide; every term also satisfied the reduced congruence (T4.3).

Observed exact counts:

- `N=60, R=5`: 132 nonzero `q>1` terms, exact term bijection.
- `N=90, R=7`: 176 terms, exact term bijection.
- `N=210, R=10`: 384 terms, exact term bijection.

A gcd-heavy no-log geometry witness is
\[
N=210,\ R=10,\ q=g=14,\ d=42,\ k=3,\ m=6.
\]
Then
\[
c_{10}(14)=-1,\quad \mu(42)=-1,\quad \mu(6)=1,
\]
\[
42\cdot3+14\cdot6=210,
\]
and
\[
\frac d{(d,q)}=3,
\qquad
\lfloor\sqrt{N/q}\rfloor=3,
\qquad
d=42>\sqrt{210}.
\]
The reduced congruence modulo 3 is exact. This finite witness is only a check of the gcd geometry (it does not model the asymptotic logarithmic safety margin), while (T8.1) supplies the asymptotic theorem.

Checker logic used:

```python
for each d,k with d*k < N:
    y = N-d*k
    for each q|y with c_R(q)!=0 and q>1:
        m = y//q
        record (d,k,q,m, mu(d)*c_R(q)*mu(m))

compare with enumeration over q,d,k satisfying q | N-d*k;
for every term set g=gcd(d,q), a=d//g, r=q//g and assert
    g | N,
    gcd(a,r)=1,
    (r*m - N//g) % a == 0.
```

## T10. Source hashes before unblinding

- Route111: `fd13a3e30755e0222c2b477323a76a60b358bceda04ff275ae018334fa1e85ea`
- Route118: `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`
- Route121: `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`
- Route123: `2e2695554de60a9cb3ca008c9dfdca848497d2954b2b099e3e712b6e3cab14d5`
- Route126: `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`
- Murty–Vatwani PDF: `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`
- cached original Siebert–Wolke p.328 image: `b49dd4a63e6d3764572109f08b8b9a9bcc95459f09fe4d7e5b5ed06642d9c134`

## T11. Blind verdict, durably written before G295 unblinding

**Blind verdict: POSITIVE LEMMA.** `log q` removes `q=1` exactly; the Möbius progression has actual modulus `d/(d,q)`; all-residue maximal Möbius-BV deletes the complete region (T7.2); the exact `(q,g)` family count costs only `tau(q)` and is absorbed by Route118's reciprocal selector ledger. This genuinely removes gcd-heavy physical-`d` terms beyond the old square-root coordinate whenever `g/sqrt(q)` beats the logarithmic margin. The gain is at most subpower because `q<=N^{o(1)}`. The surviving derivative correlation remains a fixed-target two-sign Type-II object, so Goldbach remains OPEN.

**Only after this T11 verdict and the accompanying RESULT draft were durably written was G295/Route127 unblinded.**

## T12. Post-unblinding comparison with G295 / Route127

After T11 and the blind RESULT draft were written, I read `outputs/G295/RESULT.md`, `outputs/G295/TRACE.md`, and `PARENT_ROUTE_127_derivative_actual_modulus_TypeI_deletion_candidate.md`.

The independent conclusions agree on every theorem-facing point:

1. `log q` kills the `q=1` atom exactly.
2. With `g=(d,q)`, the actual Möbius progression modulus is `a=d/g` and `g|N` is necessary.
3. The Siebert–Wolke/Murty–Vatwani theorem must be used in its all-residue maximal form because the selected residue may be nonprimitive.
4. Fixed `q` has at most `tau(q)` distinct gcd/endpoint families; Route118's `sum |c_R(q)|tau(q)/q` ledger absorbs this.
5. The complete deleted region is exactly
\[
 d/(d,q)\le \sqrt{N/q}(\log(N/q))^{-B}.
\]
6. The derivative high-q tail remains arbitrary-log negligible after paying `log q`.
7. The survivor is the same signed fixed-target Type-II aggregate with the reverse strict inequality.
8. The exact comparison above Route111 is the log-sensitive inequality (T9.2).

G295 additionally proves a useful pivotal-prime / rough-cofactor factorization of `D_R` and repeated-small-prime refinements. Those stronger coefficient-anatomy statements were not needed for G327's independent actual-modulus proof and do not alter its region or family ledger.

Post-unblinding hashes:

- G295 RESULT: `f782990cc2737d41c8caf3034ba816de6b9e6fa4610528f9d52f75da00f74e29`.
- G295 TRACE: `16b8a8e422687f3c07556509c3e7c13edc9687ed0dab92d44359606a26932efd`.
- Route127: `232d2eb024e77efc3f23913a3065fa9993d2fccb0c368dc2728c2657bf7bf260`.

No flaw was found in the blind G327 lemma. The post-unblinding comparison **confirms** the result rather than changing its mathematical content.

## T13. Finalization evidence

- `RESULT.md` was frozen after the post-unblinding hostile comparison and will not be edited further.
- Frozen RESULT SHA-256: `90ad9dad30d45204a81e68f033781f76890d7e23ec53d281a3669db12edf441c`.
- Independent fence satisfied: G295 RESULT/TRACE and Route127 were first opened only after the blind TRACE verdict and RESULT draft had been durably written.
- Post-unblinding comparison found no mathematical disagreement; only the wording of the above-Route111 criterion was tightened to include both logarithmic BV margins explicitly.
- Pre-write baseline: `outputs/G327` was absent and scope-restricted git status was empty.
- Final scope check: `git status --porcelain -- outputs/G327` reports only `?? outputs/G327/`; recursive file count is exactly 2 (`RESULT.md`, `TRACE.md`).
- All Goldbach-workspace mutations in this logical session are confined to `outputs/G327`; LWS bind/completion state belongs to the separate LWS repo and is explicitly required by the task.
- No Lean/lake and no push were run.
