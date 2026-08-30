# G44 RESULT — hostile audit of the per-dyadic high-k BV wedge

Date: 2026-08-28

Status: **Route011 proof refuted as written; high-k lemma repaired and survives.**

No proof or counterexample to binary Goldbach is claimed here.

## Executive verdict

The proposed per-dyadic statement
\[
H\ge \sqrt N(\log N)^{R(A)}
\quad\Longrightarrow\quad
\mathcal E_{\triangle,H}(N)
=O_A\!\left(\frac N{(\log N)^A}\right)
\]
appears **valid after repair**. The mean cancellation, exact squarefree expansion, physical interval, polylogarithmic tails, weighted maximal-Bombieri–Vinogradov argument, noncoprime removal, and endpoint bookkeeping all survive hostile checking.

However, `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md` is **not a valid proof as presently written**. The first substantive defect is in the AP main-term transition from Section 4 to Section 5: after separating `(q,N)>1`, the proof silently drops the resulting restrictions `(d,N)=1` and `(c,N)=1`. Consequently its equation (9) is not the actual AP main term.

The corrected coefficient is N-dependent and its `1/d` logarithmic partial sum tends to `-\mathfrak S(N)`, rather than decaying to zero. Huang–Li Lemma 2 gives exactly this constant. Fortunately, because the high-k physical interval is a difference of two nearby endpoints, the same `-\mathfrak S(N)` constant occurs at both endpoints and cancels. Thus the lemma survives, but by a different main-term argument than Route011 states.

## 1. Block mean: valid, including partial top blocks

Let
\[
I_H=[H,2H)\cap[2,K),\qquad K=(N-1)/\alpha,
\]
and
\[
M_H=
\sum_{\substack{k\in I_H\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}
\sum_{n<N-\alpha k}\Lambda(n)\mu(N-n)
\log\frac{k}{N-n}.
\]
Put `m=N-n` and
\[
x_m=\left\lceil\frac m\alpha\right\rceil-1.
\]
Then the exact integer block is
\[
\lceil H\rceil\le k\le
U_m:=\min\{x_m,\lceil2H\rceil-1\}.
\]
The top cutoff `k<K` is redundant after swapping because every contributing `n>=2` gives `m<=N-2` and hence `k<m/alpha<K`.

Define
\[
F_N(R;m)=
\sum_{\substack{k\le R\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]
For `R>=N^{1/3}`, Huang–Li Lemma 1 gives
\[
F_N(R;m)=-\mathfrak S(N)
+O\!\left(\log N\,e^{-c\sqrt{\log R}}\right).
\]
For every nonempty high block both `U_m` and `ceil(H)-1` are `asymp H`, so
\[
J_{H,m}=F_N(U_m;m)-F_N(\lceil H\rceil-1;m)
\ll \log N\,e^{-c'\sqrt{\log N}}.
\]
Thus the two `-\mathfrak S(N)` main terms really do cancel, even for a partial top block or a block containing only a few integers. Hence
\[
M_H=O_A(N/\log^A N).
\]

## 2. Exact physical block and squarefree expansion: valid

Writing `m=N-n=kd`,
\[
\mu(k)\mu(kd)=\mu^2(kd)\mu(d),
\qquad
\log\frac{k}{kd}=-\log d.
\]
After adding/removing the raw noncoprime prime-power cases, which are power-negligible,
\[
P_H=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{H\le k<2H\\dk<N}}
\mu^2(dk)\Lambda(N-dk)+O_A(N/\log^A N).
\]
Expand
\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b).
\]
Since d and b are squarefree on support, put
\[
g=(b,d),\qquad b=gc,\qquad g\mid d,\qquad(c,d)=1.
\]
Then exactly
\[
b^2\mid dk\iff gc^2\mid k.
\]
Writing `k=gc^2 ell` gives
\[
\boxed{q=dgc^2=[d,b^2].}
\]
Finite stress tests in `outputs/G44/audit_checks.py` checked these identities and the endpoint equivalence on thousands of small configurations.

## 3. Physical AP interval: valid and independent of g,c

From
\[
H\le gc^2\ell<2H
\]
and `q=dgc^2`,
\[
dH\le q\ell<2dH.
\]
With `n=N-q ell`, this is exactly
\[
\boxed{
\max(0,N-2dH)<n\le N-dH,
\qquad n\equiv N\pmod q.
}
\]
Thus the real endpoints do not depend on g or c. The interval length is
\[
W_H(d)=
\begin{cases}
dH,&d\le N/(2H),\\
N-dH,&N/(2H)<d<N/H.
\end{cases}
\]
Using `psi(y;q,a)` with real y handles all strict/closed endpoint conventions exactly; no floor error of relevant size occurs.

## 4. First failure in Route011: the AP main term loses coprimality with N

For `(q,N)=1`, maximal BV may replace the AP sum by `W_H(d)/phi(q)` plus discrepancy. For `(q,N)>1`, the AP contains only prime powers of primes dividing N and should be separated before BV.

But
\[
q=dgc^2,\qquad g\mid d,
\]
so after this separation the BV main term satisfies
\[
(d,N)=1,\qquad(c,N)=1.
\]
Therefore the actual c-sum is
\[
\sum_{\substack{(c,dN)=1}}
\frac{\mu(c)}{c\varphi(c)}
=
\prod_{p\nmid dN}
\left(1-\frac1{p(p-1)}\right),
\]
not the unrestricted product over `p\nmid d` used in Route011 (8)-(9).

The local g-collapse itself is correct:
\[
\varphi(dgc^2)=\varphi(d)\,g\,c\varphi(c),
\]
and
\[
\sum_{g\mid d}\frac{\mu(g)}{\varphi(dgc^2)}
=\frac1{dc\varphi(c)}.
\]
The invalid inference is the subsequent identification of the actual AP main term with Route011 equation (9).

## 5. Corrected AP main term and the Huang–Li constant cancellation

For even N define
\[
\mathcal A(N)=
\prod_{p\nmid N}
\left(1-\frac1{p(p-1)}\right)
\]
and for squarefree `(d,N)=1`,
\[
h(d)=\prod_{p\mid d}
\left(1-\frac1{p(p-1)}\right)^{-1}.
\]
Then
\[
\prod_{p\nmid dN}
\left(1-\frac1{p(p-1)}\right)
=\mathcal A(N)h(d).
\]
The corrected full AP main term is
\[
P_{H,\mathrm{main}}^{\mathrm{corr}}
=-\mathcal A(N)
\sum_{\substack{\alpha<d<D\\(d,N)=1}}
\mu(d)h(d)\log d\,\frac{W_H(d)}d,
\qquad D=N/H.
\]

Set
\[
U_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\mu(d)h(d)\log d
\]
and
\[
V_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log d}{d}.
\]
The unweighted sum satisfies
\[
U_N(R)\ll R e^{-c\sqrt{\log R}}
\]
uniformly in the present range by the classical zeta zero-free-region argument with the same N-dependent Euler factors handled in Huang–Li.

More importantly, Huang–Li Lemma 2 applies exactly because
\[
\frac{h(p)}p=
\frac{p-1}{p^2-p-1}
=
\frac{g_N(p)}{\varphi(p)}.
\]
It gives
\[
\boxed{
V_N(R)=-\mathfrak S(N)
+O(e^{-c\sqrt{\log R}}).
}
\]
So the corrected `1/d` partial sum does **not** decay to zero.

Nevertheless, the constant cancels in the physical interval difference. If `D>=2alpha`, the d-sum equals
\[
H\{U_N(D/2)-U_N(\alpha)\}
+N\{V_N(D)-V_N(D/2)\}
-H\{U_N(D)-U_N(D/2)\}.
\]
If `alpha<D<2alpha`, it equals
\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\}.
\]
In both cases the two copies of `-\mathfrak S(N)` cancel and, since all relevant logarithms are comparable to `log N`,
\[
P_{H,\mathrm{main}}^{\mathrm{corr}}
\ll N e^{-c'\sqrt{\log N}}
=O_A(N/\log^A N).
\]

This is the key repair.

## 6. Large-g and large-c tails: per H-block, not merely aggregate

Let
\[
G=(\log N)^u,\qquad C=(\log N)^v.
\]
The trivial AP bound
\[
\sum_{\ell<N/(dgc^2)}\Lambda(N-dgc^2\ell)
\le \frac{N\log N}{dgc^2}
\]
gives directly on one fixed H-block
\[
T_{g>G}\ll \frac{N(\log N)^3}{G},
\qquad
T_{c>C}\ll \frac{N(\log N)^3}{C}.
\]
The extra logarithm compared with G38's displayed dyadic-d estimate is simply the cost of summing the possible dyadic d-ranges inside the fixed H-block. It is harmless. For example `u=v=A+8` gives more than enough saving.

The same bounds justify extending the **truncated corrected main term** back to the full g/c sums. Thus the logically correct order is

`truncate g,c -> apply BV to truncated coprime moduli -> extend main-term tails -> collapse Euler products`.

## 7. Weighted maximal BV: valid per H-block

After truncation,
\[
q=dgc^2\le DGC^2,\qquad D=N/H.
\]
For one q the number of squarefree triples `(d,g,c)` with `q=dgc^2`, `g|d`, `(c,d)=1` is at most `tau_3(q)`: exponent-1 primes of q are forced into `d\setminus g`, and each exponent-2 prime has only the two choices g or c.

Let
\[
E^*(q)=\max_{y\le N}
\left|\psi(y;q,N)-\frac y{\varphi(q)}\right|
\]
for `(q,N)=1`. The interval discrepancy is at most `2E^*(q)`, hence
\[
E_{BV,H}
\ll \log N\sum_{q\le Q}\tau_3(q)E^*(q),
\qquad Q=DGC^2.
\]
Using
\[
E^*(q)\ll \frac{N\log N}{q},
\qquad
\sum_{q\le Q}\frac{\tau_3(q)^2}{q}\ll(\log N)^9,
\]
and Cauchy–Schwarz exactly as in Huang–Li Section 3.1,
\[
E_{BV,H}
\ll N(\log N)^{6-B/2}
\]
whenever maximal BV supplies
\[
\sum_{q\le Q}E^*(q)\ll N/(\log N)^B.
\]
Thus `B=2A+20` is ample.

This argument is for a **single fixed H**. No summation over H is used. Therefore the claimed estimate is genuinely per-dyadic-block.

## 8. Noncoprime terms and endpoints

It is safest to remove `(dk,N)>1` before squarefree expansion. Then `n=N-dk` with `Lambda(n)!=0` must be `p^j` for a prime `p|N`. Trivially bounding the possible d's by `D=N/H<=sqrt(N)` gives
\[
\ll D(\log N)^3
\ll \sqrt N(\log N)^3
=O_A(N/\log^A N)
\]
for every fixed A.

All floor/ceiling checks are exact:
\[
k<m/\alpha\iff k\le\lceil m/\alpha\rceil-1,
\]
\[
k<2H\iff k\le\lceil2H\rceil-1,
\]
and the AP interval `(max(0,N-2dH),N-dH]` matches the original k-block exactly.

## 9. Explicit dependency structure for R(A)

Let `beta(B)` be any fixed exponent in a standard maximal Bombieri–Vinogradov theorem such that
\[
Q\le \frac{\sqrt N}{(\log N)^{\beta(B)}}
\]
implies
\[
\sum_{q\le Q}E^*(q)\ll N/(\log N)^B.
\]
A safe concrete bookkeeping choice is
\[
u=v=A+8,\qquad B=2A+20.
\]
Since
\[
Q\le \frac{N}{H}(\log N)^{u+2v},
\]
it suffices to take
\[
\boxed{
R(A)=\beta(2A+20)+3A+34
}
\]
(the final `+10` is only slack). Then
\[
H\ge\sqrt N(\log N)^{R(A)}
\]
forces all truncated moduli into the required BV range. Finally choose the fixed Route006 parameter
\[
L>R(A).
\]
No effective optimization of these log exponents is intended.

## 10. Final classification

- `M_H` cancellation: **proved_lemma**.
- exact `b=gc`, `k=gc^2 ell`, `q=dgc^2`: **proved_lemma**.
- g,c-independent physical endpoints: **proved_lemma**.
- Route011 equation (9) as the AP main term: **refuted as written**.
- corrected coprime AP main term: **proved_lemma**, using Huang–Li Lemma 2 plus the same classical zero-free-region machinery.
- large-g/large-c tails: **proved_lemma**, per H-block with fixed extra log slack.
- weighted maximal-BV reduction: **proved_lemma conditional only on the standard classical maximal BV theorem**, with explicit multiplicity/Cauchy bookkeeping.
- noncoprime and endpoint errors: **proved_lemma / power-negligible**.
- repaired high-k BV-small lemma: **candidate_proved_lemma**, suitable for parent integration after checking the rewritten coprimality-aware proof.

Primary literature used: Jing-Jing Huang and Huixi Li, *On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture*, arXiv:2005.03811; published in *Combinatorial and Additive Number Theory IV* (2021), especially Lemma 1, Lemma 2, and Section 3.1.

Finite corroboration: `audit_checks.py`; corrected run reports `all finite audit checks passed`. The first failed run was an enumeration-order artifact and is recorded in `TRACE.md`.
