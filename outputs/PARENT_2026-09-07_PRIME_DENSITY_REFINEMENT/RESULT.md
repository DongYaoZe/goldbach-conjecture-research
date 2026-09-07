# U16 — Brun–Titchmarsh prime-density refinement of the hybrid bound

日期：2026-09-07。状态：**proved partial logarithmic improvement; fixed-power closure remains open**。

## 1. Parameter range

Use the U8 centered packet with

\[
 Q=N^{1/2},\quad P=N^\beta,\quad H=P/Q,
 \quad R=H^2,\quad G=Q/R,
 \qquad 9/16<\beta<7/12.
\]

For \(r\asymp R\), a physical giant prime satisfies \(\pi\asymp G\) and \(\pi\equiv s\pmod r\). Since

\[
 \frac Gr=N^{5/2-4\beta+o(1)},
\]

and (5/2-4\beta>1/6) throughout the open strip, (G/r) is a fixed positive power of (N).

## 2. Prime density in one residual class

For \((s,r)=1\), the Brun–Titchmarsh inequality gives

\[
 \#\{\pi\in(G,2G]:\pi\equiv s\pmod r\}
 \ll \frac{G}{\varphi(r)\log(G/r)}.
 \tag{U16.1}
\]

Classes with \((s,r)>1\) contain no giant prime for sufficiently large (N), because \(\pi>r\). Since \(\log(G/r)\asymp\log N\), write

\[
 M_{r,s}\ll \frac{G}{\varphi(r)\log N}N^{o(1)}.
 \tag{U16.2}
\]

This is a fixed-target estimate; it does not average (N).

## 3. Replacement in the U8 Cauchy ledger

The U8 atom envelope becomes, for each fixed \((r,s)\),

\[
 A_{r,s}^2
 :=\sum_{\substack{\pi\asymp G\\\pi\equiv s(r)}}\sum_h |a_{r\pi,h}|^2
 \ll H M_{r,s}N^{o(1)}
 \ll \frac{HG}{\varphi(r)\log N}N^{o(1)}.
 \tag{U16.3}
\]

The second factor in the U8 Cauchy step is unchanged: the ordinary multiplicative large sieve, with the residue-class restriction discarded, gives

\[
 \sum_{\substack{\pi\asymp G\\\pi\equiv s(r)}}\sum_{\chi\ne\chi_0}
 \left|\sum_{n\asymp P}c_{r,s,h}(n)\chi(n)\right|^2
 \ll (P+G^2)P N^{o(1)}.
 \tag{U16.4}
\]

Substitution into the exact normalized Cauchy calculation used in U8 yields

\[
 |T_{r,s}|
 \ll
 \left(\frac{G(P+G^2)P}{\varphi(r)\log N}\right)^{1/2}N^{o(1)}.
 \tag{U16.5}
\]

Because (P<G^2) on this strip, this is

\[
 |T_{r,s}|
 \ll \frac{G^{3/2}P^{1/2}}{\sqrt{\varphi(r)\log N}}N^{o(1)}.
 \tag{U16.6}
\]

Summing the admissible (s\pmod r) gives a factor \(\varphi(r)\), and then summing \(r\asymp R\) gives

\[
 |T_{\rm cent}|
 \ll
 \frac{G^{3/2}P^{1/2}}{\sqrt{\log N}}
 \sum_{r\asymp R}\sqrt{\varphi(r)}\,N^{o(1)}
 \ll
 R^{3/2}G^{3/2}P^{1/2}(\log N)^{-1/2}N^{o(1)}.
 \tag{U16.7}
\]

Using \(R=H^2\), \(RG=Q\), and (P=QH),

\[
 \boxed{
 |T_{\rm cent}|\ll NH^{1/2}(\log N)^{-1/2}N^{o(1)}.
 }
 \tag{U16.8}
\]

The principal giant-prime sector and the shared-giant correction remain the already-paid U1 terms (N^{3\beta-1+o(1)}) and (N^{2\beta-1/4+o(1)}).

## 4. What this improvement can and cannot do

The factor ((\log N)^{-1/2}) is a genuine fixed-target improvement over U8. It comes solely from prime density in each arithmetic progression; no unproved cancellation of the centered kernel is used.

It does not close U1. For every fixed \(\theta>0\),

\[
 NH^{1/2}(\log N)^{-1/2}\gg NH^{-\theta}
\]

for sufficiently large (N), because (H=N^{\beta-1/2}) is a fixed positive power. Thus prime-density support counting cannot replace the missing factor (H^{-1/2-	heta}).

The result also shows that any future use of a prime-modulus large sieve must gain more than support density. A second independent ((\log N)^{-1/2}) factor would still leave the fixed (H^{1/2}) loss.

## 5. Classification and successor

U16 is a proved partial bound from Brun–Titchmarsh plus the exact U8 character expansion. It preserves the physical one-count and fixed target. The remaining successor is still a signed/conductor-sensitive estimate for the (G^2) dual term before Cauchy, with a required saving of at least (H^{1/2+\delta}) for some fixed \(\delta>0\).

Binary Goldbach remains open.

## 6. 后续账本纠正（U20）

上文的显式 ((\log N)^{-1/2}) 不能由普通大筛单独推出，因为普通大筛的精确系数范数是 (P\log P)，会抵消 Brun–Titchmarsh 的 (1/\log N)。因此 U16 的严格状态应读为幂次级
\[
T_{\rm cent}\ll NH^{1/2+o(1)}.
\]
带一份真实显式 ((\log N)^{-1/2}) 的界需要 U17 的 Iwaniec 素模大筛；详见 `outputs/PARENT_2026-09-07_LOG_LEDGER_CORRECTION/RESULT.md`。这项纠正不改变 U16 的幂次结论，也不关闭固定 (H^{1/2}) 缺口。
