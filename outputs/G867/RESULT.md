# G867 RESULT — strict-blind one-sided Cauchy + complete inverse-sampling Parseval repair

Date: 2026-09-01
Durable child: `goldbach-g867-260901`
Logical session: `s_c729991eeea4e446de177991`

## Verdict

\[
\boxed{\textbf{PASS: the missing }H\textbf{-power in the G794 joint-}h\textbf{ packet can be recovered at critical scale.}}
\]

More precisely, starting only from the frozen/hash-valid G794 joint-`h` packet and without reading G825 or Route401, one may perform exactly one Cauchy--Schwarz step in one prime variable and then complete the remaining inverse-prime samples to a full additive Fourier system modulo the divisor modulus. On the large-divisor branch the resulting Parseval collision relation is forced to be diagonal by the physical size inequality `d > 4HP` and the M2 relation `P >> H`. The large branch therefore satisfies

\[
\boxed{|T_d|\ll P\sqrt{dH}\,L^{O(1)}\le P^2L^{O(1)}}
\tag{867.1}
\]

because

\[
P^2=QH,\qquad d\le r\ll Q.
\tag{867.2}
\]

The complementary small-divisor branch is power-smaller after the exact G794 divisor coefficient is used:

\[
\boxed{
\sum_{\substack{d\mid r\\d\le 8HP}}
\frac{|T_d|}{\phi(r/d)}
\ll
P^2Q^{-1/12+o(1)}.
}
\tag{867.3}
\]

Consequently, for each legal near-primitive conductor/lift cell,

\[
\boxed{|T_{r,s}|\ll P^2L^{O(1)}}.
\tag{867.4}
\]

Restoring the small lift and conductor families only after this joint `h,p_1,p_2` estimate gives

\[
\boxed{
|\mathcal B|\ll Q^2L^{O(1)},
}
\tag{867.5}
\]

including the physical `H^{-1}` prefactor. This matches the hostile-certified G794 critical scale and removes the former extra factor

\[
H=Q^{2\beta-1}.
\]

Thus the G794 `H`-restoration obstruction is a genuine repairable bookkeeping wall rather than a surviving fixed-power obstruction.

However, (867.5) is only **critical scale**. The argument as frozen here does not produce an additional negative logarithm or fixed power. It therefore does not by itself delete the full M2 packet. The next live target is precisely a logarithmic improvement on top of the Parseval repair.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Strict-blind scope

The requested blind fence was obeyed through the freeze of this RESULT:

- read `00_RESEARCH_PROTOCOL.md`;
- read `tasks/G867.md` and the Wave35 manifest;
- read only the frozen/hash-valid G794 RESULT/TRACE as the mathematical starting packet;
- did **not** read G825;
- did **not** read Route401;
- did **not** use G824 or G830 positively;
- no external theorem is required for the new step below: only finite additive-character orthogonality, Cauchy--Schwarz, and elementary divisor estimates are used.

The target is one adversarial fixed even integer `N` throughout. No average over `N` enters.

---

## 2. Frozen G794 packet used

G794 certifies the coherent divisor kernel after primitive-character contraction. On one legal tensor-separated cell, after the small lift `q=rs` has been frozen, the relevant joint packet may be written in the form

\[
T_{r,s}
=
\sum_{d\mid r}\frac{\xi_d}{\phi(r/d)}T_d,
\qquad |\xi_d|=1,
\tag{867.6}
\]

where

\[
T_d
=
\sum_{h\asymp H}a_h
\sum_{p_1,p_2\asymp P}
 b_1(p_1)b_2(p_2)
 e_d\!\left(c_d h\overline{p_1p_2}\right).
\tag{867.7}
\]

Here all fixed-complexity localizer/tensor losses are absorbed into `L^{O(1)}`; after harmless normalization the displayed sequences may be treated as 1-bounded. The legal packet guarantees the inverse variables are units. From the exact G794 kernel, `c_d` is a unit modulo `d`; concretely it consists of the fixed target/lift/conductor factors inherited from

\[
e_d\!\left(\overline{r/d}\,\bar u\right),
\qquad
u=s p_1p_2\overline{Nh}.
\]

The exact G794 coefficient identity is

\[
\sum_{d\mid r}\frac1{\phi(r/d)}=\frac r{\phi(r)}=Q^{o(1)}.
\tag{867.8}
\]

The M2 scale is

\[
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
P^2=QH,
\qquad
\frac47<\beta<\frac7{12}.
\tag{867.9}
\]

In particular

\[
P/H=Q^{1-\beta}\to\infty,
\qquad
HP=Q^{3\beta-1}\le Q^{3/4-o(1)}.
\tag{867.10}
\]

The mask on `h` may be retained inside `a_h`; the proof below never requires the entire dyadic `h` interval to be occupied.

---

## 3. Divisor split

Set

\[
D_*:=8HP.
\tag{867.11}
\]

Since `r\asymp Q/s` with `s\le L^B`, (867.10) implies

\[
D_*<r
\]

for large `Q` uniformly throughout the M2 strip.

We split (867.6) into

\[
d\le D_*
\qquad\text{and}\qquad
d>D_*.
\]

The small branch will be killed by coefficient mass. The large branch is where the one-sided Cauchy plus complete inverse-sampling Parseval step operates.

---

## 4. Small divisors are power-small

For `e=r/d`,

\[
\frac1{\phi(r/d)}
=
\frac d r\frac e{\phi(e)}.
\]

Hence, using squarefree `r` and the standard subpower divisor bounds,

\[
\begin{aligned}
\sum_{\substack{d\mid r\\d\le D_*}}
\frac1{\phi(r/d)}
&\le
\frac{D_*}{r}\,\tau(r)
\max_{e\mid r}\frac e{\phi(e)}\\
&\ll
\frac{HP}{r}Q^{o(1)}.
\end{aligned}
\tag{867.12}
\]

The trivial bound for one physical joint packet is

\[
|T_d|\ll HP^2L^{O(1)}.
\tag{867.13}
\]

Therefore

\[
\begin{aligned}
\sum_{\substack{d\mid r\\d\le D_*}}
\frac{|T_d|}{\phi(r/d)}
&\ll
HP^2\frac{HP}{r}Q^{o(1)}\\
&=
P^2\frac{H^2P}{r}Q^{o(1)}.
\end{aligned}
\tag{867.14}
\]

Since `r\asymp Q/L^{O(1)}` and

\[
\frac{H^2P}{Q}
=Q^{5\beta-3},
\tag{867.15}
\]

we have throughout `\beta<7/12`

\[
5\beta-3<-\frac1{12}.
\tag{867.16}
\]

Thus

\[
\boxed{
\sum_{\substack{d\mid r\\d\le D_*}}
\frac{|T_d|}{\phi(r/d)}
\ll
P^2Q^{-1/12+o(1)}.
}
\tag{867.17}
\]

No cancellation or physical sign is needed on this branch.

---

## 5. Large divisors: one Cauchy in `p_2`

Fix `d\mid r` with

\[
d>D_*=8HP.
\tag{867.18}
\]

Define the complete additive sample

\[
A_d(x)
:=
\sum_{h\asymp H}a_h
\sum_{p_1\asymp P}b_1(p_1)
 e_d\!\left(c_dh\bar p_1x\right),
\qquad x\bmod d.
\tag{867.19}
\]

Then

\[
T_d
=
\sum_{p_2\asymp P}b_2(p_2)A_d(\bar p_2).
\tag{867.20}
\]

This is the only Cauchy--Schwarz operation on a prime family:

\[
|T_d|^2
\le
\left(\sum_{p_2}|b_2(p_2)|^2\right)
\left(\sum_{p_2}|A_d(\bar p_2)|^2\right).
\tag{867.21}
\]

Because `d>8HP>2P` for large `Q`, distinct primes in the dyadic `P`-box give distinct residues modulo `d`, hence distinct inverse residues. Positivity now permits completion from the inverse-prime sample set to the full additive group:

\[
\sum_{p_2}|A_d(\bar p_2)|^2
\le
\sum_{x\bmod d}|A_d(x)|^2.
\tag{867.22}
\]

After this completion there is no further positivity in the `p_1,h` family; the next step is exact orthogonality.

---

## 6. Parseval and the exact collision relation

Expanding (867.19) and summing over the complete additive system gives

\[
\begin{aligned}
\sum_{x\bmod d}|A_d(x)|^2
&=
 d\!\!\sum_{\substack{h,h'\asymp H\\p_1,p_1'\asymp P\\
 h\bar p_1\equiv h'\bar p_1'\pmod d}}
 a_h\overline{a_{h'}}
 b_1(p_1)\overline{b_1(p_1')}.
\end{aligned}
\tag{867.23}
\]

The unit `c_d` disappears from the congruence because `(c_d,d)=1`.

Multiply by `p_1p_1'`, which is also a unit modulo `d`:

\[
hp_1'\equiv h'p_1\pmod d.
\tag{867.24}
\]

But on the dyadic support,

\[
|hp_1'-h'p_1|<4HP<d.
\tag{867.25}
\]

Therefore (867.24) is an equality in the integers:

\[
hp_1'=h'p_1.
\tag{867.26}
\]

Now `P\gg H`. For large `Q`, every prime `p_1,p_1'\asymp P` exceeds `2H`. If `p_1\ne p_1'`, then the two primes are coprime; from (867.26), `p_1\mid h'`, impossible because `0<h'<p_1`. Thus

\[
p_1=p_1',
\qquad
h=h'.
\tag{867.27}
\]

So the Parseval collision energy is **purely diagonal**:

\[
\sum_{x\bmod d}|A_d(x)|^2
=
 d\left(\sum_h|a_h|^2\right)
 \left(\sum_{p_1}|b_1(p_1)|^2\right)
\ll dHP\,L^{O(1)}.
\tag{867.28}
\]

Combining (867.21), (867.22), and (867.28),

\[
|T_d|^2\ll P\cdot dHP\,L^{O(1)}
=dHP^2L^{O(1)}.
\tag{867.29}
\]

Hence

\[
\boxed{|T_d|\ll P\sqrt{dH}\,L^{O(1)}}.
\tag{867.30}
\]

Since `d\le r\ll Q` and `QH=P^2`,

\[
P\sqrt{dH}\le P\sqrt{QH}=P^2.
\tag{867.31}
\]

This is the exact missing `H`-repair: the trivial joint bound is `HP^2`, while a single one-sided Cauchy followed by complete additive orthogonality gives `P^2`.

---

## 7. Summing the large divisor kernel

Using (867.8),

\[
\begin{aligned}
\sum_{\substack{d\mid r\\d>D_*}}
\frac{|T_d|}{\phi(r/d)}
&\ll
P^2L^{O(1)}
\sum_{d\mid r}\frac1{\phi(r/d)}\\
&=
P^2\frac r{\phi(r)}L^{O(1)}\\
&\ll
P^2L^{O(1)}.
\end{aligned}
\tag{867.32}
\]

Together with the power-small small-divisor estimate (867.17), this proves (867.4).

The physical Möbius/projector signs are not reused after positivity. The argument obtains the critical estimate after the single-prime Cauchy step, and only then is the divisor/conductor/lift family restored by absolute values. Hence there is no sign-erasure/reuse defect in this repair.

---

## 8. Global restoration

G794 records the exact small-lift coefficient `\chi^*(s)/\phi(s)` and the harmless conductor/lift counting relation

\[
\sum_{s\le L^B}\frac1{\phi(s)}
\#\{r\asymp Q/s\}
\ll
Q\sum_{s\le L^B}\frac1{s\phi(s)}
\ll Q.
\tag{867.33}
\]

Crucially, the `h` and second-prime families have already been consumed inside (867.4); they are **not** restored positively a second time.

Therefore, including the physical `H^{-1}` prefactor,

\[
\begin{aligned}
|\mathcal B|
&\ll
H^{-1}
\cdot Q
\cdot P^2L^{O(1)}\\
&=
H^{-1}Q(QH)L^{O(1)}\\
&=
\boxed{Q^2L^{O(1)}}.
\end{aligned}
\tag{867.34}
\]

G794's hostile critical benchmark is `Q^2N^{o(1)}` after the same physical normalization. Thus (867.34) matches the critical scale and removes the previously exposed factor `H`.

---

## 9. What is proved and what is not

### Proved from the frozen G794 packet

1. **One-sided Cauchy + complete inverse-sampling Parseval theorem.** For `d>8HP`,
   \[
   |T_d|\ll P\sqrt{dH}L^{O(1)}.
   \]

2. **Diagonal collision theorem.** In that range,
   \[
   h\bar p_1\equiv h'\bar p_1'\pmod d
   \Longrightarrow
   (h,p_1)=(h',p_1').
   \]

3. **Small-divisor deletion.** The complementary divisor range contributes at most
   \[
   P^2Q^{-1/12+o(1)}.
   \]

4. **Full coherent-kernel critical bound.** For one legal conductor/lift cell,
   \[
   T_{r,s}\ll P^2L^{O(1)}.
   \]

5. **Global H-repaired physical bound.** The full near-primitive cell family restores to
   \[
   \mathcal B\ll Q^2L^{O(1)},
   \]
   rather than `Q^2H`.

### Not proved

- no negative logarithm beyond critical scale;
- no fixed-power saving beyond `Q^2`;
- no complete deletion of the M2 near-primitive packet;
- no binary Goldbach proof.

The natural successor is therefore not another attempt to recover `H`: that wall is crossed here. The successor should preserve the same Parseval architecture while extracting at least one genuine negative logarithm from prime density, coefficient normalization, off-diagonal sparsity, or a sharper arithmetic second moment.

---

## 10. Exact exponent diagnostics

For

\[
\frac47<\beta<\frac7{12},
\]

the exponent identities used above are

\[
5\beta-3
\in
\left(-\frac17,-\frac1{12}\right),
\tag{867.35}
\]

so the small branch is uniformly power-small;

\[
3\beta-1<\frac34,
\tag{867.36}
\]

so `HP=o(r)` even with a polylogarithmic lift;

and

\[
\beta+\frac12\bigl(1+(2\beta-1)\bigr)
=2\beta,
\tag{867.37}
\]

which is the exponent form of

\[
P\sqrt{QH}=P^2.
\]

A local Python arithmetic check reproduced these identities exactly; it is diagnostic only and is not part of the proof.

---

## 11. Claim ledger

| Claim | G867 strict-blind verdict |
|---|---|
| G794 missing positive restoration factor is `H` | accepted frozen starting point |
| one Cauchy in one prime can recover it | **YES** |
| completion to all inverse samples costs a second `H` | **NO** |
| complete additive Parseval has off-diagonal collisions for `d>8HP` | **NO; collisions are diagonal** |
| large-divisor bound | **`P sqrt(dH) <= P^2`** |
| small-divisor coefficient mass | **power-small** |
| whole coherent divisor kernel per conductor/lift cell | **`P^2 L^{O(1)}`** |
| full physical restoration after `H^{-1}` | **`Q^2 L^{O(1)}`** |
| former `H`-power wall | **CROSSED / repaired** |
| extra negative logarithm | **NOT OBTAINED** |
| M2 | **OPEN at logarithmic refinement stage** |
| binary Goldbach | **OPEN** |

## Final conclusion

The strict-blind duplicate succeeds. The obstacle identified by G794 was not that the joint reciprocal packet intrinsically costs an extra `H`; it was caused by freezing `h` and restoring it positively. If `h` is kept inside the packet, one Cauchy step in only `p_2`, followed by completion of the inverse-`p_2` samples and exact Parseval, turns the `h,p_1` second moment into a diagonal energy. At the critical identity `P^2=QH`, this recovers exactly the full missing `H` and restores the complete physical packet to `Q^2L^{O(1)}`.

This is a real structural repair, but not yet a deletion theorem: one more negative logarithm is still required. Goldbach remains OPEN.
