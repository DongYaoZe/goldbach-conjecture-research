# G469 TRACE — joint Vaughan–Heath-Brown cross-term cancellation audit

Date: 2026-08-30
Durable child: `goldbach-g469-260830`
Logical session: `s_8e83646dba5a07d1686c30fb`
Run: `r_3919b0fd8f6e0289998912be`

## T00. Protocol and scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G469.md` before substantive work. The task has no blind-sibling restriction.

Project sources read directly:

- `synthesis/PARENT_ROUTE_202_main_Vaughan_cutoff_conservation_lemma.md`;
- `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`;
- `synthesis/PARENT_ROUTE_203_wave16_postacceptance_live_map.md`;
- `outputs/G451/RESULT.md`;
- the exact Vaughan derivation in `outputs/G259/TRACE.md`;
- neighboring Wave16 task definitions G466–G474 for scope separation;
- cached primary-source formulations of the Heath–Brown identity in `outputs/G360/sources/maynard_2006.08250/Uniform.tex` and `outputs/G332/sources/arxiv_1707.01315/source.tex`.

Literature provenance independently checked:

D. R. Heath-Brown, *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*, Canadian Journal of Mathematics **34** (1982), no. 6, 1365–1377, DOI `10.4153/CJM-1982-095-9`.

The result below is algebraic and coefficientwise. No target average, no modulus average, no Cauchy/Hölder, no Poisson principal/zero-mode deletion, and no external analytic theorem are used. Thus every fixed adversarial `N`, outer modulus/frequency cell, principal mode and nonzero mode may be kept outside the identities unchanged.

No Lean/lake. No push.

---

## T01. Exact Vaughan chain, with signs preserved

Let

\[
A:=\mu_{\le U}*\log,
\qquad
B:=\mu_{\le U}*\Lambda_{\le V}*1,
\]
\[
C:=\mu_{>U}*\Lambda_{>V}*1,
\qquad
D:=\Lambda_{\le V}.
\]

The literal Vaughan identity is

\[
\Lambda=A-B+C+D.
\tag{T1}
\]

Do **not** estimate `A` and `B` separately. Since

\[
\log=\Lambda*1,
\]
one has the exact coefficientwise cancellation

\[
\boxed{
A-B
=\mu_{\le U}*\Lambda_{>V}*1.
}
\tag{T2}
\]

Adding the high-high term gives

\[
\boxed{
(A-B)+C
=(\mu_{\le U}+\mu_{>U})*\Lambda_{>V}*1
=\Lambda_{>V},
}
\tag{T3}
\]

because `mu*1=epsilon`. Finally

\[
\boxed{(A-B)+C+D=\Lambda.}
\tag{T4}
\]

This chain is exact for **all** `U,V`; Route202's condition `UV>2P` is needed only to make `C` empty, not for the conservation law itself.

---

## T02. What happens to G451's balanced Type-III cell

G451 chooses

\[
U=P^{2/5},\qquad V=P^{5/8}
\]

on `n~P`. Its apparent obstruction sits in the `-B` term at

\[
d\asymp \ell\asymp k\asymp P^{1/3},
\]
with coefficient

\[
-\mu(d)\Lambda(\ell)
\]
and reciprocal phase depending only on the physical product `n=d ell k`.

But after expanding `A=mu_{<=U}*(Lambda*1)`, **the identical tuple** `(d,ell,k)` occurs in `A` with coefficient

\[
+\mu(d)\Lambda(\ell),
\]
because `ell~P^(1/3)<V`. Thus the balanced G451 cell cancels termwise in `A-B`, including all prime-power values represented by `Lambda(ell)`. The cancellation is visible provided the same dyadic/smooth partition is used on the `Lambda*1` expansion; using different partitions merely hides the coefficientwise cancellation until the partition of unity is recombined.

What remains after this cancellation is not a new trilinear theorem object. It is exactly

\[
\mu_{\le U}*\Lambda_{>V}*1.
\tag{T5}
\]

For the G451 cutoffs, `UV=P^(41/40)>2P` eventually. Hence `C` is empty on `n<=2P`. Also `V<P`, so `D` has no support on `n~P`. Therefore by (T3)–(T4),

\[
A-B=\Lambda
\qquad(n\asymp P).
\tag{T6}
\]

Equivalently, if a surviving term of (T5) is written `n=ell r`, `ell>V`, then

\[
r<2P/V<U.
\]
Thus the cutoff in

\[
\sum_{d|r,d\le U}\mu(d)
\]
is complete, and Möbius inversion gives `1_(r=1)`. This is exactly Route202's collapse, but G469 identifies the stronger precursor: **the balanced Type-III cell itself is not a signed invariant; it cancels exactly with the neighboring Type-I expansion before the final collapse to Lambda.**

So Route200's balanced cell remains a valid obstruction only for architectures that estimate the Vaughan pieces separately or refuse the recombination needed to expose (T2).

---

## T03. Stronger Vaughan no-free-lunch theorem

The exact chain (T2)–(T4) gives a dichotomy for arbitrary `U,V`, stronger than Route202.

On a dyadic block `(P,2P]` with `V<P`:

\[
\boxed{A-B+C=\Lambda.}
\tag{T7}
\]

Hence preserving the algebraic signs yields only two possibilities.

1. **High-high packet survives.**  If `C=mu_{>U}*Lambda_{>V}*1` is nonempty, then cancelling all low-`Lambda` balanced cells between `A` and `B` merely relocates the unresolved structure to the explicit high-high remainder `C`.
2. **High-high packet is killed by support.**  If `UV>2P` (or any stronger fixed-power margin), then `C=0`, and the same cancellation forces `A-B=Lambda` pointwise on the block.

Thus no choice of `U,V` can use **identity signs alone** to both eliminate the balanced low-prime cells and avoid either a surviving high-high packet or reconstruction of the original primality projector.

This exact algebra isolates G470's near-critical `UV~P` direction correctly: any improvement there must be an analytic estimate for the surviving `C` geometry (or some structure coupled to it), not further formal cancellation between Vaughan pieces.

---

## T04. General Heath–Brown notation

Let

\[
\mu_y(n):=\mu(n)1_{n\le y},
\qquad
M_y:=\mu_y*1.
\tag{T8}
\]

Let `epsilon` denote the Dirichlet-convolution identity. Since `mu*1=epsilon`, define the complementary projector

\[
\boxed{
R_y:=\epsilon-M_y
=(\mu-\mu_y)*1
=\mu_{>y}*1.
}
\tag{T9}
\]

The order-`K` Heath–Brown term with `j` short Möbius factors is

\[
H_{K,j}
:=\log*1^{*(j-1)}*\mu_y^{*j}.
\tag{T10}
\]

The standard identity uses the signed binomial combination

\[
\sum_{j=1}^K(-1)^{j+1}\binom Kj H_{K,j}.
\]

The cached Maynard/MRT formulations are equivalent to this after harmless dyadic truncations; G469 derives the needed form directly rather than relying on a notation convention.

---

## T05. Exact order-by-order reassembly

A key identity is

\[
\boxed{H_{K,j}=\Lambda*M_y^{*j}.}
\tag{T11}
\]

Indeed

\[
\begin{aligned}
\Lambda*M_y^{*j}
&=(\mu*\log)*(\mu_y*1)^{*j}\\
&=\log*\mu_y^{*j}*(\mu*1^{*j})\\
&=\log*\mu_y^{*j}*1^{*(j-1)}.
\end{aligned}
\]

Therefore the **entire signed Heath–Brown family** is the binomial polynomial

\[
\begin{aligned}
\mathcal H_{K,y}
&:=\sum_{j=1}^K(-1)^{j+1}\binom Kj H_{K,j}\\
&=\Lambda*\sum_{j=1}^K(-1)^{j+1}\binom Kj M_y^{*j}\\
&=\boxed{\Lambda-\Lambda*R_y^{*K}.}
\end{aligned}
\tag{T12}
\]

This is an exact all-`n` identity with an explicit remainder. It is the higher-order conservation law sought by G469.

---

## T06. Support dichotomy for the Heath–Brown remainder

Since `mu_{>y}` has no divisor `<=y`,

\[
R_y(n)=0\qquad(n\le y).
\tag{T13}
\]

Hence

\[
R_y^{*K}(m)\ne0\Longrightarrow m>y^K.
\tag{T14}
\]

Also `Lambda(a)!=0` implies `a>=2`, so

\[
(\Lambda*R_y^{*K})(n)\ne0
\Longrightarrow n>2y^K.
\tag{T15}
\]

Therefore on `n<=2P`, if

\[
\boxed{y^K\ge P,}
\tag{T16}
\]
then

\[
\boxed{\mathcal H_{K,y}(n)=\Lambda(n).}
\tag{T17}
\]

This includes the usual Heath–Brown cutoff choices with a margin.

If instead `y^K<P`, the exact price of using shorter Möbius factors is

\[
\boxed{\Lambda*R_y^{*K}
=\Lambda*\mu_{>y}^{*K}*1^{*K}.}
\tag{T18}
\]

Every nonzero term of this remainder carries **K Möbius divisors greater than `y`**. Thus higher-order cutoff tuning has exactly the same no-free-lunch structure as Vaughan:

- choose the cutoff product large enough to kill the high-tail remainder, and full signed recombination returns `Lambda`;
- choose it smaller, and a genuine K-fold high-tail packet survives and needs analytic control.

The identity itself supplies no third outcome.

---

## T07. Local meaning of the projector M_y

For a composite variable `r`,

\[
M_y(r)=\sum_{d|r,d\le y}\mu(d).
\tag{T19}
\]

If `r<=y`, the truncation is complete, so

\[
\boxed{M_y(r)=1_{r=1}.}
\tag{T20}
\]

This explains why signed cross-term cancellation can genuinely collapse **unbalanced** cells: once a paired complement falls below the Möbius cutoff, the projector atomizes by complete Möbius inversion.

Balanced cells are different. If the paired composite scale exceeds `y`, then `M_y` is a nontrivial truncated divisor projector. Cross-term recombination may trade explicit Type-I/II/III factors for `M_y` and `R_y` factors, but no atomization follows from (T20). To remove all such truncated projectors by the canonical binomial signs one must proceed to the full identity (T12), whose support-legal endpoint is `Lambda`.

G451 is exactly the `K=one-projector` version of this logic: after `ell>V`, the complementary `r=dk<U`, so its Möbius projector atomizes and returns `Lambda`.

---

## T08. Proper-subcollection uniqueness modulo the high-tail support relation

Let

\[
c_j:=(-1)^{j+1}\binom Kj,
\qquad
Q_S(z):=\sum_{j\in S}c_j z^j
\]
for a subset `S subset {1,...,K}` of complete Heath–Brown orders.

On a block satisfying (T16), the only formal support relation used by the full identity is

\[
\Lambda*(1-M_y)^K=0.
\tag{T21}
\]

Ask whether a **proper** collection of identity orders can collapse to a scalar primality projector using only this relation:

\[
Q_S(z)\equiv c\pmod{(1-z)^K}.
\tag{T22}
\]

Because `deg Q_S<=K`, (T22) forces

\[
Q_S(z)-c=a(1-z)^K
\]
for a constant `a`. Since `Q_S(0)=0`, one has `a=-c`, hence

\[
Q_S(z)=c\bigl(1-(1-z)^K\bigr).
\tag{T23}
\]

Comparing any selected nonzero coefficient gives `c=1`; then every binomial coefficient must be present. Therefore

\[
\boxed{
Q_S\equiv c\pmod{(1-z)^K}
\Longrightarrow
(S,c)=(\varnothing,0)\ \text{or}\ (\{1,\dots,K\},1).
}
\tag{T24}
\]

So **no proper subcollection of the canonical Heath–Brown orders can, by the same support collapse used by the identity, simplify to a scalar multiple of `Lambda`.** The only nonzero scalar collapse is the full identity itself.

This is a formal decomposition-level theorem, not a claim that no future analytic estimate can exploit a proper signed combination.

---

## T09. Partition conservation: at least one packet retains an all-low component

Suppose the `K` canonical order terms are partitioned into groups `S_1,...,S_m`. Let their polynomials be `Q_a(M)`.

Write `M=1-R`. Since

\[
\sum_aQ_a(1-R)=1-R^K,
\tag{T25}
\]
setting `R=0` gives

\[
\sum_aQ_a(1)=1.
\tag{T26}
\]

Hence at least one group has

\[
\boxed{Q_a(1)\ne0.}
\tag{T27}
\]

Equivalently, not every grouped packet can be divisible by the high-tail factor `R_y`. Therefore one cannot partition the Heath–Brown orders into packets **all** of which gain at least one forced divisor `>y` through cross-term cancellation.

This gives the exact decomposition-level dichotomy:

1. some proper grouped packet has `R`-adic order zero, so an all-low/truncated-projector component remains and balanced geometry has not been removed by algebra; or
2. one recombines enough terms to isolate the scalar primality projector, and by (T24) the canonical scalar collapse is the full identity, i.e. `Lambda`.

Thus higher-order Heath–Brown identities can move the location and arity of the balanced packet, but identity signs alone cannot turn **every** surviving packet into a high-tail-forced/easier factorization without reconstructing the original prime projector.

### Concrete K=3 illustration

For `K=3`,

\[
3\Lambda M-3\Lambda M^2+\Lambda M^3
=\Lambda-\Lambda R^3.
\tag{T28}
\]

The first two orders do simplify:

\[
3\Lambda M-3\Lambda M^2
=3\Lambda M R,
\tag{T29}
\]

so this group gains one forced high-tail factor. But the complementary top-order packet `Lambda M^3` remains `R`-adic order zero. Adding it completes the binomial cancellation and, when the support remainder vanishes, returns `Lambda`.

This is the general pattern: local cross-term gains are real, but the obstruction is conserved in the complementary group.

---

## T10. Principal/zero modes and fixed-target embedding

All identities above are coefficientwise identities in the physical prime-variable integer `n`. If the Route125/U1 packet has outer fixed-target data `(N,q,h,...)` and a phase or smooth weight depending on the product `n`, one may multiply (T1) or (T12) by that weight and sum over `n` without altering the identities.

Consequently:

- fixed adversarial `N` is preserved;
- the physical `mu(q)` sign, material `h` sign/weight, primitive/nonprimitive gcd layers, and zero/nonzero Poisson modes may all remain outside the cancellation;
- no extra family cardinality is introduced by the reassembly;
- prime powers cancel/reassemble exactly because the coefficient is the full von Mangoldt function, not a primes-only surrogate;
- any later absolute values/Cauchy/Hölder would be an **analytic choice after** the exact signed conservation law, not part of G469's algebra.

Thus the no-go is compatible with the exact Route200 fixed-target setting.

---

## T11. Finite exact checker

`outputs/G469/CHECKER.py` is stdlib-only and uses formal prime-log symbols, so it does not rely on floating logarithms.

It verifies:

1. for several `U,V`, coefficientwise through `n<=360`,
   \[
   A-B=\mu_{\le U}*\Lambda_{>V}*1,
   \]
   \[
   A-B+C=\Lambda_{>V},
   \qquad
   A-B+C+D=\Lambda;
   \]
2. for `K=2,3,4,5` and several cutoffs `y`,
   \[
   \sum_{j=1}^K(-1)^{j+1}\binom Kj\Lambda*M_y^j
   =\Lambda-\Lambda*R_y^K;
   \]
3. the support vanishing of `R_y^K` through `y^K`;
4. the proper-subcollection uniqueness statement (T24) exhaustively for every subset through `K=9`.

Output:

```text
PASS Vaughan chain; HB conservation; support; subset uniqueness through K=9
```

The checker verifies finite algebra; the displayed convolution proofs establish the general identities.

---

## T12. Final mathematical verdict

G469 finds **real cross-term cancellation but no nontrivial net factorization window generated by identity signs alone**.

- In the concrete G451 Vaughan decomposition, the balanced `P^(1/3)^3` cell cancels exactly against the matching low-`Lambda` part of `A`; it is not a signed invariant.
- That cancellation leaves `mu_{<=U}*Lambda_{>V}*1`. If the high-high complement survives, it is the explicit unresolved packet `C`; if it is killed by `UV>2P`, complete Möbius inversion returns `Lambda`.
- For arbitrary Heath–Brown order `K`, the entire signed family is exactly
  \[
  Lambda-Lambda*R_y^K.
  \]
  Standard support choices kill the remainder and return `Lambda`; shorter cutoffs retain a K-fold high-tail remainder.
- Proper cross-term groupings can force high-tail factors in some packets, but partition conservation guarantees another packet with no forced high-tail factor. The only canonical scalar collapse under the same support relation is the full identity itself.

Therefore the correct stronger-than-Route202 no-go is:

> **Vaughan–Heath–Brown cross-term conservation.**  Algebraic cancellation can relocate balanced Type-I/II/III geometry into truncated low/high divisor projectors. It cannot make every surviving packet analytically simpler by support alone. Killing the complementary high-tail packet forces reconstruction of the original `Lambda` projector; keeping a nontrivial factorization forces a corresponding high-tail or `R`-adic-zero packet to survive.

This does not rule out a genuinely new analytic theorem applied to one of those signed grouped packets. It rules out obtaining the missing post-`9/16` saving from decomposition signs alone.

Goldbach remains OPEN.

## T13. Scope refinement: whole orders versus subcells

The polynomial uniqueness theorem (T24) is stated for complete canonical Heath–Brown orders. A fine dyadic partition may of course create smaller subcells from different orders that cancel locally when their physical convolution variables coincide; G451's balanced Vaughan cell is exactly such an example.

This does not contradict the conservation theorem. After all local cancellations are performed and the dyadic partitions of unity are reassembled, each grouped packet is still represented by a combination of the underlying `M_y` / `R_y` projectors. The partition statement (T27) then says that one cannot cover the **entire identity** by packets all carrying a forced `R_y` factor. Thus G469 does not claim that every individual balanced dyadic cell survives; it claims that local cancellations cannot remove the obstruction globally without transferring it to a complementary packet or reconstructing `Lambda`.

## T14. Final validation and RESULT freeze

Final validation before durable completion:

- `python outputs/G469/CHECKER.py` -> `PASS Vaughan chain; HB conservation; support; subset uniqueness through K=9`;
- owned files are only `outputs/G469/CHECKER.py`, `RESULT.md`, `TRACE.md`;
- `git status --short -- outputs/G469` shows only `?? outputs/G469/`;
- `git diff --check -- outputs/G469` is clean;
- no Lean/lake command was run;
- no push was performed;
- Goldbach remains OPEN.

Frozen RESULT SHA-256:

`B33D0F4EA967199FE9195537A7CC2E28E369DC2C8E981A3EAB1230DD73ECF3F7`

`RESULT.md` is read-only and will not be modified after this freeze.

## T15. Durable completion

LWS accepted the frozen RESULT hash directly:

```text
child_task_id: goldbach-g469-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: sha256:B33D0F4EA967199FE9195537A7CC2E28E369DC2C8E981A3EAB1230DD73ECF3F7
```

No replay or reconciliation was required. `RESULT.md` remains unchanged after freeze.
