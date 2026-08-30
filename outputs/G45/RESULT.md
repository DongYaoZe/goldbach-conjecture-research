# G45 RESULT — hostile audit of Route012 margin-support coupling

Date: 2026-08-28
LWS child: `goldbach-g45-260828`
Durable session: `s_61cab911c8507f613039015e`

## Verdict

**ROUTE012 SURVIVES HOSTILE AUDIT WITH ONE DYADIC-PHASE WORDING CORRECTION AND A SMALL EXACT STRENGTHENING.**

I found no counterexample to the least-missing-prime lower bound, support exclusion, primorial consequence, high-block subtraction, or the support-coupled counterexample witness. The constants in the fixed-`q` and primorial-like regimes are consistent.

The one correction is that `q<2H0` does not itself guarantee that a power-of-two dyadic block lies in `(q/2,H0)`. The witness should use the **actual** dyadic count `J_q`; if that count is zero, the Route010 negative baseline and Route011 high-block smallness are already incompatible, so a sufficiently large counterexample is impossible in that dyadic phase. This correction does not weaken any stated asymptotic scale.

A new exact strengthening was obtained:

\[
\boxed{
F(N)>\frac{L(q)}{B_{>q}},
\qquad
B_{>q}:=\prod_{p>q}\left(1-\frac1{p(p-1)}\right).
}
\]

Since `B_{>q}->1`, the main asymptotic remains

\[
L(q)\sim e^\gamma\frac{\log q}{q^2}.
\]

This remains a structural necessary-condition result for a hypothetical Goldbach counterexample; it does not prove Goldbach.

## 1. Exact least-missing-prime lower bound

For even `N`, let

\[
q=q(N):=\min\{p>2:p\text{ prime},\ p\nmid N\}.
\]

Write

\[
a_p=\frac{p-1}{p-2},\quad
b_p=1-\frac1{p(p-1)},\quad
c_p=1-\frac1{(p-1)^2}\qquad(p>2).
\]

Every odd prime `p<q` divides `N`, hence

\[
\mathfrak S(N)
\ge2C_2\prod_{3\le p<q}a_p.
\]

The factor `b_q` occurs in `A(N)`, so

\[
1-\mathcal A(N)\ge1-b_q=\frac1{q(q-1)}.
\]

Therefore

\[
\boxed{
F(N)=\mathfrak S(N)(1-\mathcal A(N))
\ge L(q):=
\frac{2C_2}{q(q-1)}
\prod_{3\le p<q}\frac{p-1}{p-2}.
}
\]

### The `p=2` convention is correct

For odd `p`, `c_pa_p=p/(p-1)`. Thus

\[
2C_2\prod_{3\le p<q}a_p
=
2\prod_{3\le p<q}\frac p{p-1}
\prod_{p\ge q}c_p
=
\left(\prod_{p<q}\frac p{p-1}\right)
\left(\prod_{p\ge q}c_p\right).
\]

The external factor `2` is exactly the missing `p=2` Mertens factor; no `c_2` is used. Mertens' prime-product theorem and convergence of the `c_p` tail give

\[
\boxed{L(q)\sim e^\gamma\log q/q^2.}
\]

## 2. Exact q-only strengthening

Let

\[
B_{>q}=\prod_{p>q}b_p,
\qquad
B_q=b_qB_{>q},
\]
and let `E={p>q:p|N}`. Put

\[
X=\prod_{p\in E}a_p,\qquad
Y=\prod_{p\in E}b_p^{-1}.
\]
Then

\[
\mathfrak S(N)=S_0(q)X,\qquad
\mathcal A(N)=B_qY,
\]
where `S0(q)=2C2 prod_{3<=p<q} a_p`.

For every odd prime,

\[
a_pb_p=\frac{p^2-p-1}{p(p-2)}>1,
\]
so `X>=Y`. Since `E` is finite,

\[
1\le Y<1/B_{>q}.
\]
Also

\[
B_q\ge B_3>1/2,
\]
because `prod(1-x_p)>=1-sum x_p` and

\[
\sum_{p\ge3}\frac1{p(p-1)}
<\sum_{n=3}^\infty\frac1{n(n-1)}=1/2.
\]

Hence `g(y)=y(1-B_qy)` is strictly decreasing for `y>=1`. Therefore

\[
\begin{aligned}
F(N)/S_0(q)
&=X(1-B_qY)\\
&\ge Y(1-B_qY)\\
&>\frac{1-b_q}{B_{>q}}.
\end{aligned}
\]

Thus

\[
\boxed{F(N)>L(q)/B_{>q}>L(q).}
\]

This strengthening is asymptotically lower-order because `B_{>q}->1`. Numerical one-hole-primorial scans suggest a much larger approximately factor-`2` conditional improvement may be true, but I did not prove the required global support optimization and do not claim it.

## 3. Exact support exclusion

If `(k,N)=1` and `k>1`, then `k` is odd because `N` is even. Any prime divisor `r|k` is therefore odd. If `r<q`, then `r|N` by the definition of `q`, contradicting `(k,N)=1`. Consequently

\[
\boxed{
(k,N)=1,\ k>1
\Longrightarrow
P^-(k)\ge q
\Longrightarrow
k\ge q.
}
\]

Even and composite `k` are fully covered.

## 4. Primorial divisibility and size of q

Exactly,

\[
\boxed{
\prod_{p<q}p
=2\prod_{3\le p<q}p\mid N.
}
\]

Hence

\[
\vartheta(q^-)=\sum_{p<q}\log p\le\log N.
\]

PNT gives `theta(q^-)=q+o(q)` when `q->infinity`; bounded `q` is trivial. Therefore along all large-`N` sequences,

\[
\boxed{q\le(1+o(1))\log N.}
\]

The parent note's `+O(1)` is harmless but unnecessary with the standard `theta(q^-)` convention.

## 5. Uniform compatibility of Route010 and repaired Route011

The audited Route010 input gives, for a sufficiently large Goldbach counterexample,

\[
\mathcal E_\triangle(N;\alpha)
\le-(F(N)-o(1/\log N))N.
\]

Since uniformly

\[
F(N)\ge(e^\gamma-o(1))/\log N,
\]
this becomes

\[
\boxed{
\mathcal E_\triangle(N;\alpha)
\le-(1-o(1))F(N)N.
}
\]

The repaired Route011 input says that for any fixed requested `A` there is a fixed `R(A)` such that, after fixing `L>R(A)`, every block with

\[
H\ge H_0:=\sqrt N(\log N)^{R(A)}
\]
has

\[
\mathcal E_{\triangle,H}=O_A(N/\log^A N).
\]

There are only `O(log log N)` such nonempty dyadic blocks before

\[
K\asymp\sqrt N(\log N)^L,
\]
so for fixed large `A`

\[
\sum_{H\ge H_0}\mathcal E_{\triangle,H}
=o(N/\log N)=o(F(N)N).
\]

This subtraction is uniform in `q`. The order of quantifiers is legitimate: fix `A`, then `R(A)`, then fixed `L>R(A)`, then send `N` to infinity.

## 6. Exact dyadic geometry and correction

For `H=2^j`, `j>=1`, the low block `[H,2H)` can contain an eligible `k` only if

\[
H<H_0,\qquad2H>q.
\]

The strict inequality `2H>q` is forced by the open right endpoint; if `2H=q`, all integers in the block are `<q` and are excluded by support.

Thus the exact number of potentially relevant low blocks is

\[
\boxed{
J_q=
\max\left(0,
\left\lceil\log_2H_0\right\rceil
-\left\lfloor\log_2(q/2)\right\rfloor-1
\right).
}
\]

In particular,

\[
J_q\le\frac{\log(2H_0/q)}{\log2}+O(1)
\]
whenever the right side is interpreted as an asymptotic upper envelope.

### Correction

The sentence “if `q<2H0` there are potentially relevant blocks” is too strong if read as an existence claim. Example: `H0=100`, `q=199`; no power of two lies in `(q/2,H0)`. The exact rule is:

- if `J_q=0`, all low blocks are empty and all high blocks are `o(FN)`, contradicting the Route010 counterexample baseline;
- a hypothetical sufficiently large counterexample therefore forces `J_q>=1`;
- if `J_q>=1`, pigeonhole applies exactly.

The simpler parent regime `q>=2H0` remains a valid sufficient contradiction regime, just not the sharp dyadic-phase threshold.

## 7. Support-coupled counterexample witness

After removing the high-block aggregate and the zero `k=1` term, the actual relevant low blocks satisfy

\[
\sum_H\mathcal E_{\triangle,H}
\le-(1-o(1))F(N)N.
\]

For a counterexample `J_q>=1`, so at least one block obeys

\[
\boxed{
\mathcal E_{\triangle,H}
\le-(1-o(1))\frac{F(N)N}{J_q}.
}
\]

This is the correct support-coupled witness. Using the exact strengthening above, one may write

\[
F(N)\ge
\max\left\{
\frac{e^\gamma-o(1)}{\log N},
\frac{L(q)}{B_{>q}}
\right\}
\]
for the same purpose.

## 8. Regime audit

### Fixed q

`L(q)` is a positive constant and

\[
J_q=\frac{\log N}{2\log2}+O(\log\log N),
\]
so

\[
\boxed{
\mathcal E_{\triangle,H}\le-c_qN/\log N
}
\]
for some `c_q>0`. The scale claimed by Route012 is correct.

### Moderately growing q

If

\[
q^2/\log q=o(\log N),
\]
then the local branch dominates the global `1/log N` floor and `log q=o(log N)`. Hence

\[
\boxed{
|\mathcal E_{\triangle,H}|
\gg\frac{N\log q}{q^2\log N}.
}
\]

### Primorial-like q

For `q~log N`, the global Route010 branch dominates, while

\[
J_q\sim\frac{\log N}{2\log2}.
\]
Therefore

\[
\boxed{
\mathcal E_{\triangle,H}
\le-(2e^\gamma\log2-o(1))\frac N{\log^2N}.
}
\]

The Route010 constant `2e^gamma log 2` is recovered exactly at leading order. The dyadic phase contributes only `O(1)` blocks and cannot change the constant.

## 9. Finite/adversarial checks

`outputs/G45/audit_checks.py` reproducibly checks:

- the exact Euler-product identity including the `p=2` convention;
- 255 finite supports built from the first eight odd primes;
- support exclusion for every even `N<500`, `k<500`;
- primorial divisibility for every even `N<5000`;
- the exact dyadic floor/ceiling count on endpoint-heavy grids;
- one-hole primorial scans probing whether `L(q)` is jointly sharp.

Corrected run: `all G45 finite audit checks passed`.

The first saved-script run failed only because the all-selected finite support had no missing prime inside the finite test list (`StopIteration`); this harness error is preserved in `TRACE.md`. An earlier inefficient exploratory scan also timed out and was replaced by an incremental version.

No actual divisor-support counterexample to any stated Route012 scale was found.

## 10. Final classification

- exact `F(N)>=L(q)`: **proved_lemma; survives**.
- `L(q)~e^gamma log q/q^2`: **proved_lemma; survives**.
- `p=2` convention: **correct**.
- exact support exclusion `(k,N)=1,k>1 => k>=q`: **proved_lemma; survives**.
- `prod_{p<q}p|N` and `q<=(1+o(1))log N`: **proved_lemma; survives**.
- uniform combination of Route010 with repaired Route011: **survives** under those audited inputs.
- Route012 dyadic upper-count scale: **survives**.
- literal existence implication from `q<2H0`: **needs wording correction** because of dyadic phase; `J_q=0` gives a stronger contradiction instead.
- support-coupled witness `E_H<=-(1-o(1))FN/J_q`: **survives when `J_q` is the actual positive count; a counterexample forces positivity**.
- fixed-`q` scale `-c_qN/log N`: **survives**.
- primorial-like constant `2e^gamma log2`: **survives**.
- stronger exact bound `F(N)>L(q)/B_{>q}`: **new proved lemma from this audit**; asymptotically same main term as `L(q)`.
- stronger apparent factor near `2` in q-conditioned one-hole scans: **heuristic/open, not claimed**.

No local Lean/lake compilation was used. No push was performed.
