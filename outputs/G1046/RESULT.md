# G1046 RESULT — hostile audit of G997 central factor-count band

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g1046-260901`
Logical session: `s_84b1cc509231a4f17c6be04a`
Target: one fixed sufficiently large adversarial even integer `N` throughout.

## Verdict

\[
\boxed{\textbf{PASS}}
\]

for G997's arbitrary-fixed-log ultra-high-`omega` deletion, polylogarithmic complementary-divisor collar, central factor-count reduction, and super-polylogarithmic largest-prime consequence.

The hostile audit found no missing `H` restoration, no lost dyadic shell factor, no extra Route125 logarithm, and no illegal reuse of the physical Mobius/root-number/kappa sign after positivity.

The only clarification needed is quantifier notation for the residual polylogarithmic restoration exponent. Frozen G868 certifies a fixed `L^{O(1)}` restoration for the already-fixed legal packet architecture. If the tensor truncation is reselected as the requested final logarithmic accuracy `R` changes, one should write that exponent as `C_rest(R)` rather than pretending a single numerical `C_rest` was explicitly extracted once and for all. This does not weaken G997: after fixing `R`, `C_rest(R)` is finite and fixed, and the thresholds `B_R` and `a_R` are chosen afterwards.

Thus the strongest corrected statement is:

> For every fixed `R>0`, after fixing one legal separated pre-`h`-Poisson M2 packet and its finite polylogarithmic restoration budget `L^{C_R}`, there exist fixed constants `B_R,a_R>0` such that the entire G997 large-divisor contribution outside
> \[
> v\le L^{B_R},\qquad \omega(d)<a_R\log L
> \]
> is `O_R(Q^2L^{-R})`. Together with frozen G868's small-divisor power deletion, every survivor has `omega(r)=O_R(log L)=O_R(log log N)` and contains a prime factor
> \[
> P^+(d)\ge \exp(c_R L/\log L)
> \]
> for some fixed `c_R>0`.

Here

\[
L=\log N,\qquad Q=N^{1/2},\qquad P=Q^\beta,\qquad H=Q^{2\beta-1},
\qquad \frac47<\beta<\frac7{12},
\]
so `P^2=QH`.

This is a genuine component theorem, not a whole-M2 logarithmic theorem. M2 remains open, and binary Goldbach remains open.

---

## 1. Evidence gate

G1046 has no STRICT BLIND fence.

Frozen/read-only/hash-valid evidence rechecked directly:

- `outputs/G997/RESULT.md`
  SHA-256 `7b3629fe37d7ad0a76563761ada3c984edf2a558e96ce7ddea845a529f34e6e7`;
- `outputs/G868/RESULT.md`
  SHA-256 `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`;
- `outputs/G418/RESULT.md`
  SHA-256 `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`;
- `outputs/G794/RESULT.md`
  SHA-256 `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`.

G997 is the object being audited. G868 is the controlling hostile-certified shell/restoration input. G418 is used only for the already-frozen Route125 macroscopic logarithm and fixed tensor/localizer budget. G794 is a chronology/normalization cross-check; no G794-only theorem is required for the new audit.

No new external analytic theorem is used positively by G1046. The decisive deductions are elementary consequences of the frozen G868 shell theorem, so there is no new primary-source theorem interface to audit here.

---

## 2. Exact master inequality behind G997

Frozen G868 gives, on every legal separated pre-`h`-Poisson cell and every large divisor

\[
d>C_*HP,
\]

the clean pointwise estimate

\[
|S_d|\ll \frac{P\sqrt{Hd}}{\log P}.
\tag{2.1}
\]

The physical squarefree conductor is written exactly as

\[
r=vd,\qquad (v,d)=1,
\tag{2.2}
\]

and the divisor-shell coefficient is `1/phi(v)`. The pre-Poisson lift restoration contributes

\[
H^{-1}\sum_s\frac1{\phi(s)},
\tag{2.3}
\]

with

\[
r\asymp Q/s.
\tag{2.4}
\]

Therefore any subset `E` of the large-divisor states may, after the local positive estimate (2.1), be bounded by

\[
\boxed{
\mathcal B_E^{\rm clean}
\ll
\frac{P}{\sqrt H\log P}
\sum_s\frac1{\phi(s)}
\sum_v\frac1{\phi(v)}
\sum_{\substack{d:\ svd\asymp Q\\d>C_*HP}}
\sqrt d\,1_E(s,v,d).
}
\tag{2.5}
\]

This is the correct G997 master inequality.

Because `P/sqrt(H)=sqrt(Q)`, all subsequent exponents can be audited directly from (2.5).

### No hidden independent `d`-shell count

A central hostile check is that one must not multiply (2.5) by an extra `O(log Q)` number of divisor shells.

For fixed `(s,v)`, the exact relation `r=vd` together with `r\asymp Q/s` already forces

\[
d\asymp \frac{Q}{sv}.
\tag{2.6}
\]

Thus `d` lies in one interval of bounded dyadic ratio. Summing `d` directly over that interval is the entire restoration. There is no second independently chosen dyadic `d` scale to count.

This point is consistent with frozen G868's no-double-count rule: pre-Poisson `(r,s,d)` coordinates and post-Poisson descendant coordinates parameterize the same physical packet and must not be stacked.

---

## 3. Polylogarithmic `v` collar — PASS

Let `V>=1` and restrict (2.5) to `v>V`.

For fixed `(s,v)`, put

\[
X\asymp Q/(sv).
\]

If the original large-divisor state is nonempty then `X>=1`; otherwise there is nothing to bound. Trivially

\[
\sum_{d\asymp X}\sqrt d\ll X^{3/2}.
\tag{3.1}
\]

Hence

\[
\begin{aligned}
\mathcal B_{v>V}^{\rm clean}
&\ll
\frac{P}{\sqrt H\log P}
\sum_s\frac1{\phi(s)}
\sum_{v>V}\frac1{\phi(v)}
\left(\frac Q{sv}\right)^{3/2}\\
&=
\frac{Q^2}{\log P}
\left(\sum_s\frac1{s^{3/2}\phi(s)}\right)
\left(\sum_{v>V}\frac1{v^{3/2}\phi(v)}\right).
\end{aligned}
\tag{3.2}
\]

Both steps are legal positive enlargements. Using only `phi(n)>=1`,

\[
\sum_s\frac1{s^{3/2}\phi(s)}<\infty,
\qquad
\sum_{v>V}\frac1{v^{3/2}\phi(v)}
\ll V^{-1/2}.
\tag{3.3}
\]

Therefore

\[
\boxed{
\mathcal B_{v>V}^{\rm clean}
\ll \frac{Q^2}{\log P}V^{-1/2}.
}
\tag{3.4}
\]

This exactly matches G997. No provisional stronger `V^{-3/2}` estimate is needed.

---

## 4. Route125 and residual restoration — exact exponent audit

Frozen G868/G418 give the physical macroscopic Route125 weight

\[
W_{125}\asymp L,
\tag{4.1}
\]

while on M2

\[
\log P=(\beta/2)L,
\qquad
L/\log P=2/\beta\asymp1.
\tag{4.2}
\]

Thus Route125 contributes exactly one positive logarithm and consumes exactly the clean prime-density factor `1/log P`. It does not introduce another `+1` after that cancellation.

Let the remaining legal tensor/Fourier/Mellin/localizer/endpoint/cell restoration for the fixed requested accuracy be bounded by

\[
L^{C_R}
\tag{4.3}
\]

for some fixed finite exponent `C_R>=0`. If one has already fixed a universal packet decomposition with exponent `C_rest`, simply take `C_R=C_rest`.

Applying (4.1)--(4.3) to (3.4) gives

\[
\boxed{
\mathcal B_{v>V}^{\rm full}
\ll Q^2L^{C_R}V^{-1/2}.
}
\tag{4.4}
\]

Choose

\[
V=L^{B_R},
\qquad
\frac{B_R}{2}>C_R+R.
\tag{4.5}
\]

Then

\[
\boxed{
v>L^{B_R}\Longrightarrow O_R(Q^2L^{-R}).}
\tag{4.6}
\]

G997's collar exponent is therefore correct.

---

## 5. Ultra-high-`omega(d)` deletion — PASS

On the physical support `r` is squarefree, hence every divisor `d|r` is squarefree. Therefore

\[
\tau(d)=2^{\omega(d)}.
\tag{5.1}
\]

For every `Y>=1`, elementarily

\[
\sum_{n\le Y}\tau(n)
=
\sum_{a\le Y}\left\lfloor\frac Ya\right\rfloor
\le Y(1+\log Y).
\tag{5.2}
\]

Fix `a>0` and set

\[
T=a\log L.
\tag{5.3}
\]

On a shell `d\asymp X<=Q`, Markov gives

\[
\begin{aligned}
\#\{d\asymp X:\mu(d)^2=1,\ \omega(d)\ge T\}
&\le
2^{-T}\sum_{d\le C X}\tau(d)\\
&\ll X L\,2^{-T}\\
&=X L^{1-a\log2}.
\end{aligned}
\tag{5.4}
\]

Here `log X<=log Q<=L`; changing the fixed dyadic constant `C` only changes the implied constant.

Consequently

\[
\sum_{\substack{d\asymp X\\\omega(d)\ge a\log L}}
\sqrt d
\ll X^{3/2}L^{1-a\log2}.
\tag{5.5}
\]

Insert (5.5) into the exact master inequality (2.5). The same absolutely convergent `s,v` sums as above yield

\[
\boxed{
\mathcal B_{\omega(d)\ge a\log L}^{\rm clean}
\ll
\frac{Q^2}{\log P}L^{1-a\log2}.
}
\tag{5.6}
\]

Now restore Route125. The factor `L/log P` is a constant by (4.2), so the Markov `+1` in (5.6) remains and no second `+1` appears. After the residual `L^{C_R}` budget,

\[
\boxed{
\mathcal B_{\omega(d)\ge a\log L}^{\rm full}
\ll
Q^2L^{C_R+1-a\log2}.
}
\tag{5.7}
\]

Thus it is sufficient to choose

\[
\boxed{
a_R\log2>C_R+R+1.}
\tag{5.8}
\]

Then

\[
\boxed{
\omega(d)\ge a_R\log\log N
\Longrightarrow
O_R(Q^2(\log N)^{-R}).
}
\tag{5.9}
\]

This is the exact G997 threshold. The hostile audit finds no missing logarithm in (5.7).

---

## 6. Restoration quantifier clarification

G997 writes a single symbol `C_rest` for the remaining fixed restoration exponent. Frozen G868 gives the needed fact only in the form `L^{O(1)}` for the legal fixed packet architecture, while G418's rapidly truncated tensor decomposition allows arbitrary-power tails.

The logically safest quantifier order is therefore

\[
\boxed{
R\ \text{fixed}
\;\Longrightarrow\;
\text{choose the legal finite restoration }C_R
\;\Longrightarrow\;
B_R,a_R.
}
\tag{6.1}
\]

If the same frozen decomposition has a single universal exponent `C_rest`, then `C_R=C_rest` for all `R` and G997's notation is literal.

If a chosen tensor-tail accuracy makes the displayed seminorm exponent depend on `R`, (4.5) and (5.8) simply use that finite `C_R`. Since `B_R` and `a_R` were already allowed to depend on `R`, the arbitrary-fixed-log deletion survives unchanged.

This is a notation/quantifier clarification, not a repair to the mathematical theorem.

---

## 7. Combined central factor-count band — PASS

Frozen G868 already makes

\[
d\le C_*HP
\tag{7.1}
\]

fixed-power negligible, hence smaller than `Q^2L^{-R}` for every fixed `R` after any fixed legal polylogarithmic restoration.

Combine that with (4.6) and (5.9). For each fixed `R`, all surviving states may be restricted to

\[
\boxed{
 d>C_*HP,
 \qquad
 v\le L^{B_R},
 \qquad
 \omega(d)<a_R\log L.
}
\tag{7.2}
\]

Because the physical conductor is squarefree and `r=vd` with `(v,d)=1`,

\[
\omega(r)=\omega(v)+\omega(d).
\tag{7.3}
\]

Moreover

\[
\omega(v)\le\frac{\log v}{\log2}
\le\frac{B_R}{\log2}\log L.
\tag{7.4}
\]

Hence

\[
\boxed{
\omega(r)
\le
\left(a_R+\frac{B_R}{\log2}\right)\log L
=O_R(\log\log N).
}
\tag{7.5}
\]

No physical representation multiplicity is introduced: `v=r/d` is uniquely determined by each divisor state `(r,d)`. The partition by `v` and `omega(d)` is applied to the exact divisor-shell family before the final positive restoration.

---

## 8. Super-polylogarithmic prime factor — PASS

On the large branch

\[
d>C_*HP,
\qquad
HP=Q^{3\beta-1}.
\tag{8.1}
\]

Since `beta>4/7`,

\[
3\beta-1>5/7.
\tag{8.2}
\]

Therefore, uniformly in the maintained strict M2 region,

\[
\log d\ge\left(\frac57-o(1)\right)\log Q.
\tag{8.3}
\]

For squarefree `d>1`, if `p=P^+(d)`, then

\[
d\le p^{\omega(d)},
\tag{8.4}
\]

so on the survivor (7.2)

\[
\log P^+(d)
\ge\frac{\log d}{\omega(d)}
\ge
\left(\frac{5}{14a_R}+o(1)\right)
\frac{L}{\log L},
\tag{8.5}
\]

because `log Q=L/2`.

Thus for some fixed `c_R>0`,

\[
\boxed{
P^+(d)
\ge
\exp\!\left(c_R\frac{\log N}{\log\log N}\right).
}
\tag{8.6}
\]

This really is super-polylogarithmic: for every fixed `K>0`,

\[
\frac{c_RL/\log L}{K\log L}
=
\frac{c_R}{K}\frac{L}{(\log L)^2}
\longrightarrow\infty,
\tag{8.7}
\]

so eventually `P^+(d)>(log N)^K`.

It is not a fixed positive power of `N`; indeed the lower bound is still `N^{o(1)}`. G997 states this limitation correctly.

---

## 9. Sign chronology and one-count audit

The G997 deletion is compatible with the physical sign firewall.

1. `N` is fixed and adversarial; no target averaging occurs.
2. G868's fixed-`d` Cauchy/Parseval estimate is applied first.
3. The `v` and `omega(d)` restrictions are subsets of the exact physical divisor-shell family.
4. After (2.1), G997 takes absolute values only for the components it intends to delete.
5. At that point the outer `mu(r)` and any surviving linear kappa/root-number phase are spent and are never reused to claim cancellation.
6. Dropping squarefreeness, `(v,d)=1`, unit masks, or upper cutoffs occurs only inside positive majorants. For the high-`omega` Markov step, squarefreeness is deliberately retained until `tau(d)=2^{omega(d)}` has been used.
7. The pre-Poisson shell restoration is used once. Post-Poisson descendant families are not multiplied on top of it.

Verdict: PASS.

---

## 10. Independent finite diagnostics

`outputs/G1046/audit_g997.py` is a diagnostic checker, not the proof. It verifies finite instances of:

- `tau(d)=2^omega(d)` on squarefree `d`;
- `omega(vd)=omega(v)+omega(d)` for coprime squarefree pairs;
- `P^+(d)^omega(d)>=d`;
- `sum_{n<=X}tau(n)<=X(1+log X)`;
- the crude `v`-tail envelope;
- the restored exponents `C_R-B_R/2` and `C_R+1-a_R log2`;
- the fact that fixed `(s,v)` already determines one bounded-ratio `d` interval;
- the asymptotic comparison `exp(cL/log L)>>(L)^K` for fixed `K`.

Recorded output ends with

`G1046_G997_AUDIT_DIAGNOSTICS=PASS`.

Finite checks are only sanity checks. Sections 2--9 contain the proof/audit.

---

## 11. PASS / REPAIR / FAIL ledger

| Item | G1046 verdict |
|---|---|
| frozen G868 local large-`d` bound used by G997 | **PASS / admissible frozen input** |
| exact `r=vd`, coefficient `1/phi(v)` restoration | **PASS** |
| extra independent `d`-shell count required | **NO** |
| `v>V` clean tail `<<Q^2 V^-1/2/log P` | **PASS** |
| Route125 adds exactly one `+L` | **PASS** |
| `L/log P` is bounded on M2 | **PASS** |
| residual restoration may be represented by a finite log exponent | **PASS; write `C_R` if tail accuracy changes it** |
| collar threshold `B_R/2>C_R+R` | **PASS** |
| squarefree `tau=2^omega` Markov step | **PASS** |
| high-omega clean exponent `1-a log2` | **PASS** |
| full restored exponent `C_R+1-a log2` | **PASS** |
| threshold `a_R log2>C_R+R+1` | **PASS** |
| central survivor `omega(r)=O_R(loglog N)` | **PASS** |
| `P^+(d)>=exp(c_R logN/loglogN)` | **PASS** |
| fixed-positive-power designated prime follows | **NO, correctly not claimed by G997** |
| whole M2 logarithmic deletion | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Parent-facing conclusion

G997's central-band reduction survives hostile audit.

The clean master shell after frozen G868 is

\[
\frac{P}{\sqrt H\log P}
\sum_s\frac1{\phi(s)}
\sum_v\frac1{\phi(v)}
\sum_{svd\asymp Q}\sqrt d.
\]

There is no missing dyadic `d`-shell multiplier because `r=vd\asymp Q/s` already fixes `d\asymp Q/(sv)`. The `v` tail is therefore genuinely `V^{-1/2}` at the crude level. On squarefree `d`, one divisor-moment Markov step contributes exactly `L^{1-a log2}`. Route125's physical `+L` cancels the existing `1/log P` and nothing else, leaving the full high-omega exponent `C_R+1-a log2`. Hence, after fixing the finite residual restoration cost for the requested accuracy, choosing

\[
B_R/2>C_R+R,
\qquad
a_R\log2>C_R+R+1
\]

deletes both complements to arbitrary prescribed fixed logarithmic order.

The surviving conductor has only `O_R(loglog N)` prime factors. Because its large divisor still has size at least `Q^{5/7-o(1)}`, one of those factors is at least `exp(c_R logN/loglogN)`, which beats every fixed power of `log N` but may remain subpower in `N`.

So G997 does not close M2, but it correctly removes the genuinely high-factor-count tail and leaves a central factor-entropy problem. The successor target remains a theorem that exploits the physical signed/covariance structure or the guaranteed subpower designated prime before positivity.

\[
\boxed{\textbf{G1046 verdict: PASS. M2 OPEN. Goldbach OPEN.}}
\]
