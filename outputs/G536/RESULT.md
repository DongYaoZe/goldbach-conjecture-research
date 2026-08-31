# G536 RESULT — proper primitive-projector tail compresses to polylogarithmically many small quotients; fixed quotients remain critical

Date: 2026-08-31  
Durable child: `goldbach-g536-260831`  
Logical session: `s_3a52cca1d553367772faf9ba`

## Verdict

**PARTIAL POSITIVE COMPONENT REDUCTION / NO COMPLETE PROPER-PROJECTOR DELETION. Goldbach remains OPEN.**

G536 first re-derived the proper-projector coordinate independently, before opening G517. The exact algebra checks out: on a squarefree physical modulus `q`, the linear sum of every nonprimitive conductor lift is precisely the negative `m>1` part of the primitive Gauss divisor projector. The original `m=1` physical M2 face is absent from this nonprimitive target.

The new analytic gain is a direct estimate **in the proper-divisor variable itself**. On the balanced M2 geometry

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad U=P_1P_2=N^\beta=QH,
\qquad \frac47<\beta<\frac7{12},
\]
let `m~M`, `d~D=Q/M`, `q=dm`. For one separated Route125 localizer, the proper block is

\[
\mathfrak C(M)=
\sum_{dm\asymp Q}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}\sum_{u=p_1p_2\asymp U}
W_{d,m,h}(u)
 e_d\!\left(Nh\overline{mu}\right).
\tag{1}
\]

Compress `v=mu` **before Cauchy** and expand the reciprocal phase into all characters modulo `d`. The grouped `v` coefficient satisfies

\[
\sum_v|c_M(v)|^2
\ll N^{o(1)}\frac{U}{M},
\tag{2}
\]
because the representation multiplicity is divisor-bounded and

\[
\sum_{m\asymp M}\frac1{\phi(m)^2}\ll \frac{N^{o(1)}}M.
\tag{3}
\]
The standard multiplicative large sieve then gives, throughout the whole dangerous range `M <= H(log N)^C`,

\[
\boxed{
\mathfrak C(M)
\ll Q^2H\,M^{-2}N^{o(1)}.
}
\tag{4}
\]

After restoring the Route125 `H^{-1}` Poisson factor,

\[
\boxed{
\mathcal C(M)\ll N\,M^{-2}N^{o(1)}.
}
\tag{5}
\]

For larger `M`, direct absolute values give

\[
\mathfrak C(M)\ll \frac{QHU}{M}N^{o(1)}
=rac{Q^2H^2}{M}N^{o(1)},
\tag{6}
\]
so once `M` is above `H` by enough fixed logarithms it is already arbitrary-log negligible. The ranges overlap with a fixed power of room because

\[
H^4/Q=N^{4\beta-5/2}=N^{-1/6+o(1)}
\]
at the hostile upper endpoint and is smaller below it.

Consequently, for every fixed `A>0`, there is `B=B(A)` such that the **entire literal proper-projector tail**

\[
\boxed{m>(\log N)^B}
\]
contributes

\[
\boxed{O_A(Q^2H(\log N)^{-A})}
\tag{7}
\]
before `H^{-1}`, hence `O_A(N(\log N)^{-A})` physically.

This is stronger than merely saying that Route206 compresses the conductor-lift variable `s`: G517's truncated lift selector can still involve large projector divisors `m` having a small divisor. G536 proves directly that **large projector divisors themselves may be deleted**. The remaining nonprimitive M2 target can therefore be stated using only

\[
\boxed{2\le m\le(\log N)^B.}
\tag{8}
\]

The reduction stops sharply at fixed/small quotients. For fixed `m_0`, (4) gives only a constant factor `m_0^{-2}`, not a quantity tending to zero. On the adversarial family `N=2^k`, the exact `q=3p`, `m=s=3` atom has

\[
\boxed{
\mathcal L_{s=3}(3p;a,b)
=-\frac12 e_p\!\left(b\overline{3a}\right)
-rac1{2(p-1)},
}
\tag{9}
\]
so the leading kernel coefficient tends to magnitude `1/2`; on the prime-conductor slice the surviving modulus Möbius sign is constant. No audited reciprocal-prime, Bettin–Chandee, complete-Kloosterman, or h-Poisson theorem supplies the further arbitrary-log saving for this fixed-cofactor geometry.

Thus G536 obtains a genuine new dimensional compression but **does not delete all proper-projector terms**. Deleting the remaining polylogarithmically many small `m` would remove every nonprimitive `s>1` lift (by G517/Route225), but the primitive `s=1` M2 face would still remain.

---

## 1. Independent verification of the coordinate

For squarefree `r` and units `A,B`, let

\[
K_r(A,B)=\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\chi(A)\overline{\chi(B)}.
\]
Primitive-character orthogonality plus CRT gives

\[
\boxed{
\frac{K_r(A,B)}{\phi(r)}
=
\sum_{t\mid r}\frac1{\phi(t)}
 e_{r/t}\!\left(B\overline{tA}\right).
}
\tag{10}
\]

Now fix one squarefree physical `q` and split its character conductors as `q=rs`. The induced Gauss identity leaves the exact lift coefficient `chi^*(s)/phi(s)`; the apparent `mu(s)` cancels. For a lift weight `omega(s)`, direct substitution of (10), followed by `q=sdt` and `m=st`, yields

\[
\boxed{
\mathcal L_\omega(q;a,b)
=
\mu(q)\sum_{m\mid q}
\frac{\widehat\omega(m)}{\phi(m)}
 e_{q/m}\!\left(b\overline{ma}\right),
}
\tag{11}
\]
where

\[
\widehat\omega(m)=\sum_{s\mid m}\omega(s)\mu(s).
\tag{12}
\]

This was derived before G517 was opened. Three specializations then follow without inequalities:

- all lifts: `omega=1`, so `widehat omega(m)=1_{m=1}` and the physical reciprocal kernel is recovered;
- primitive lift only: `omega=1_{s=1}`, so every projector face appears;
- all `s>1`: the `m=1` coefficient is zero and every `m>1` coefficient is `-1`.

Hence

\[
\boxed{
\mathcal L_{s>1}(q;a,b)
=-\mu(q)\sum_{m\mid q,\,m>1}
\frac1{\phi(m)}e_{q/m}(b\overline{ma}).
}
\tag{13}
\]

After this independent derivation, G517 and Route225 were opened and found to agree exactly. `CHECKER.py` independently verifies (13) numerically on squarefree composite moduli.

---

## 2. Exact M2 proper block and normalization

Set `q=dm` in (13), put `a=u=p_1p_2` and `b=Nh`, and restore the physical smooth localizer. Up to the harmless global sign, the proper correction is (1).

The facts that must not be lost are:

- `q=dm` is squarefree;
- `(q,Nh u)=1` on the primitive numerator layer;
- both Möbius signs `mu(d)mu(m)=mu(q)` are retained;
- `h~H` is the full material nonzero frequency family;
- `u=p_1p_2~U` retains the semiprime coefficient, not an arbitrary dense sequence;
- the original Route125 prefactor is `H^{-1}`.

The theorem-facing critical unnormalized scale is therefore

\[
Q^2H,
\tag{14}
\]
and arbitrary-log deletion means `Q^2H log^{-A}N` for every fixed `A`.

The modulus-one face `d=1` (equivalently `m=q`) is harmless separately. Its absolute contribution is at most `HU N^{o(1)}=QH^2N^{o(1)}`, power-smaller than (14). It is retained in the exact identity and only removed after this estimate.

---

## 3. New dyadic proper-quotient large-sieve lemma

Take a smooth dyadic block `m~M`, hence `d~D=Q/M`. As in the already-certified Route125/G418 tensor-localizer treatment, the smooth dependence on `(d,m,h,p_1,p_2)` may be separated with only fixed logarithmic losses. Work with one separated tensor.

Define the grouped product coefficient

\[
c_M(v)=
\sum_{mu=v\atop m\asymp M,\,u=p_1p_2\asymp U}
\frac{\mu(m)}{\phi(m)}c(u),
\tag{15}
\]
with all exact squarefree/coprimality selectors left inside the coefficient. Divisor-bounded representation multiplicity and (3) give (2).

Character Fourier inversion gives

\[
e_d(Nh\bar v)
=rac1{\phi(d)}
\sum_{\chi\bmod d}	au_d(\chi)
\overline{\chi(Nh)}\chi(v).
\tag{16}
\]
For squarefree `d`, `|tau_d(chi)|<=d^{1/2}N^{o(1)}` uniformly. Put

\[
H_\chi=\sum_{h\asymp H}a_h\overline{\chi(h)},
\qquad
V_\chi=\sum_v c_M(v)\chi(v).
\]
The standard multiplicative large sieve gives

\[
\sum_{d\asymp D}\sum_{\chi\bmod d}|H_\chi|^2
\ll(D^2+H)H\,N^{o(1)},
\tag{17}
\]

\[
\sum_{d\asymp D}\sum_{\chi\bmod d}|V_\chi|^2
\ll(D^2+MU)\frac{U}{M}\,N^{o(1)}.
\tag{18}
\]

For every fixed logarithmic `K`, if

\[
M\le H(\log N)^K,
\tag{19}
\]
then

\[
\frac{MU}{D^2}
=rac{M^3H}{Q}
\le \frac{H^4}{Q}(\log N)^{3K}
=N^{4\beta-5/2+o(1)}.
\tag{20}
\]
Uniformly on every fixed-margin M2 strip this is a fixed negative power; at the limiting hostile top `beta=7/12` it is `N^{-1/6+o(1)}`. Also `H<<D^2` with much more room. Thus both conductor terms in (17)--(18) are `D^2`.

Cauchy in (16), **only after the whole `m~M` convolution has been formed**, gives

\[
\begin{aligned}
|\mathfrak C(M)|
&\ll D^{-1/2+o(1)}
(D^2H)^{1/2}
\left(D^2\frac{U}{M}\right)^{1/2}\\
&=D^{3/2}\left(\frac{HU}{M}\right)^{1/2}N^{o(1)}\\
&=\boxed{\frac{Q^2H}{M^2}N^{o(1)}},
\end{aligned}
\tag{21}
\]
because `D=Q/M` and `U=QH`.

This is the main new G536 component lemma.

It is important that `m` is not frozen and then triangle-summed. That would pay the number of `m` values and lose the `U/M` coefficient energy which produces the second power of `M^{-1}`.

---

## 4. Arbitrary-log deletion of the large proper-projector tail

Fix a requested `A`. Choose `B` much larger than the fixed tensor/localizer logarithmic losses and `A/2`. Sum (21) over dyadic blocks

\[
(\log N)^B<M\le H(\log N)^K
\]
with `K` chosen still larger. The dyadic `M^{-2}` tail is geometric, so it is `O_A(Q^2H log^{-A}N)`.

For the remaining large blocks use absolute values. One dyadic block has total incidence mass

\[
\ll \frac{Q}{M}\,H U\,N^{o(1)}
=rac{Q^2H^2}{M}N^{o(1)}.
\tag{22}
\]
Thus when `M>=H log^K N`, with `K` sufficiently large in terms of `A`, (22) is also `O_A(Q^2H log^{-A}N)`. The two ranges overlap. This proves (7).

The endpoint `m=q` is included in the second regime and is even power-smaller as noted above.

---

## 5. Why the small quotient is the real survivor

For a fixed admissible `m_0>1`, (21) becomes only

\[
\mathfrak C(m_0)\ll_{m_0}Q^2H N^{o(1)}.
\tag{23}
\]
This is critical, not arbitrary-log small. The prime-support logarithm does not close it: the same Route125 logarithmic physical weight which was audited in G418 consumes the naive prime-density log gain.

The cleanest hostile atom is `m_0=3`. On targets `N=2^k`, take physical moduli `q=3p`, `p>3` prime. G517's exact formula, independently rechecked by G536, is (9). In particular the coefficient does not tend to zero. The conductor-`p` primitive-character subspace has asymptotic rank density `1/2`, so this is not a low-rank correction either.

On the `q=3p` prime-conductor slice, `mu(q)=+1` is constant. Hence a proof cannot claim that the remaining saving comes for free from random oscillation of the physical modulus Möbius sign.

This does **not** prove a lower bound for the full physical sum. It proves that coefficient size, rank, and separate positive moments do not delete the fixed lift; phase-sensitive cancellation is genuinely still required.

---

## 6. Audit of the requested attack directions

### Fixed/polylog proper quotients

The direct character-large-sieve lemma compresses the literal projector support to `m<=log^B N`, but gives no decay for a fixed `m`. Combining all such small `m` inside one positive second moment does not help: the `m`-coefficient energy

\[
\sum_{m\ge3}\phi(m)^{-2}
\]
is dominated by its first few terms and is a positive constant. This is the same short-lift Gram saturation seen in G492 from the conductor side.

### Conductor reciprocity

For `q=dm`, CRT gives

\[
 e_d(b\overline{ma})
 =e_q(b\bar a)
 e_m(-b\bar a\bar d).
\tag{24}
\]
The extra small-`m` phase is periodic but it is not an independent long oscillation: multiplying it by the physical `q` phase reconstructs the original lower-modulus phase exactly. In particular one may not sum the `m`-phase over `h` independently and claim a complete-period gain.

### Möbius inversion across `m`

The exact cross-lift transform (11)--(13) is already the relevant Möbius inversion. On a truncation `m<=Y`, the character twist `mu(m)chi(m)/phi(m)` is a very short polynomial against conductor `~Q`. Its averaged Gram matrix is diagonal at the present scales and its energy is dominated by fixed small `m`; a zero-free estimate for the untwisted scalar sum cannot be substituted uniformly for arbitrary characters.

### Large-prime / small-prime divisor partition

This is the successful direction: the `1/phi(m)` weight plus product grouping and conductor large sieve yields the `M^{-2}` block gain, while direct incidence counting takes over for `M` above the `H` scale.

### Joint signed Gauss methods

Equation (21) is a joint Gauss/character estimate and is stronger than freezing `m`. But at fixed `m` its Cauchy moments are still diagonal-sized. The exact Gauss transform therefore gives a tail compression, not full deletion.

### Reciprocal-prime / complete-Kloosterman literature

The fixed `m` geometry changes all scales only by constants. G423's primary-source audit through 2026-08-30 finds no theorem giving the missing simultaneous two-prime reciprocal and varying-modulus power gain. The exact fixed-modulus two-prime theorem of Shparlinski, Bourgain–Garaev inverse-set bounds, Baker/Irving one-prime modulus averages, Bettin–Chandee/Wright, and the 2025–26 complete-Kloosterman breakthroughs all miss the required complete fixed-target family in the already-audited normalizations. Multiplying the semiprime modulus by a fixed cofactor does not repair those exponent/interface failures.

---

## 7. Strongest new theorem target after G536

For every fixed `A`, choose `B=B(A)` as in (7). The remaining nonprimitive theorem is now only

\[
\boxed{
\begin{aligned}
&\sum_{\substack{dm\asymp Q\\2\le m\le(\log N)^B}}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}\sum_{u=p_1p_2\asymp U}
W_{d,m,h}(u)
 e_d(Nh\overline{mu})\\
&\hspace{12em}\ll_A Q^2H(\log N)^{-A}.
\end{aligned}}
\tag{25}
\]

It is enough to prove (25) with all exact coprimalities and separated Route125 localizers. By G517/Route225, (25) plus the already-certified lift tail deletes **all `s>1` nonprimitive lifts**.

A still narrower diagnostic theorem is the fixed-cofactor case, already `m=3` on the `N=2^k` family:

\[
\sum_{d\asymp Q/3}\mu(d)
\sum_{h,u}W\,e_d(Nh\overline{3u})
\ll_A Q^2H(\log N)^{-A}.
\tag{26}
\]

No source-legal proof of (26) is obtained here. It is essentially a fixed-cofactor version of the residual M2 signed reciprocal/Gauss problem.

Even a proof of (25) would not delete the primitive `s=1` face. It would be a meaningful component advance, not a Goldbach proof.

---

## 8. Classification

| Claim | G536 verdict |
|---|---|
| exact nonprimitive lifts = negative proper projector | **independently re-derived; finite checked; agrees with G517** |
| nonprimitive aggregate contains the primitive `m=1` face | **NO; it cancels exactly** |
| proper block `m~M` grouped coefficient has `L2^2 << U/M` | **proved** |
| direct proper-block estimate `C(M)<<Q^2 H M^-2 N^o(1)` for `M<=H polylog` | **proved component lemma** |
| large `M` direct incidence handoff | **proved** |
| literal projector tail `m>log^B N` arbitrary-log negligible | **proved** |
| fixed `m` gets an asymptotic saving from `1/phi(m)` | **NO** |
| finite/polylog quotient character energy is automatically small | **NO; dominated by fixed quotients** |
| conductor reciprocity creates a free independent oscillation | **NO** |
| Möbius inversion across short `m` gives uniform zero-free cancellation | **NO** |
| `q=3p,m=3` coefficient/rank is small | **NO; coefficient tends `1/2`, rank density tends `1/2`** |
| all proper-projector terms deleted | **NO / OPEN** |
| all nonprimitive `s>1` lifts deleted | **NO; would follow from the new small-`m` theorem (25)** |
| primitive M2 face | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 9. Sources and provenance

Project sources read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G536.md`;
- Parent Routes201, 204, 206, 218, 225, 227;
- G462, G463, G478, G517, G418, G423, and the relevant direct Fouvry–Shparlinski audit G406.

The exact proper-projector identity was derived before G517 was opened; G517 was used only as a post-derivation cross-check.

Analytic inputs used positively are standard/certified project inputs:

- multiplicative character Fourier inversion of `e_d(A\bar v)`;
- squarefree Gauss bound `|tau_d(chi)|<=d^{1/2+o(1)}`;
- the primitive/all-character multiplicative large sieve in the normalization already source-audited in G418/G478/G517 (Vaughan's Large Sieve notes, Theorem 4, for the primitive version; the all-character dyadic form follows by the standard conductor decomposition);
- divisor-bounded representation multiplicity and `sum_{m~M}phi(m)^{-2} << M^{-1}N^{o(1)}`.

For the fixed-small-quotient no-closure comparison, G423's primary-source audit includes Fouvry–Shparlinski, Shparlinski's exact two-prime reciprocal lemma, Bourgain–Garaev, Baker, Irving, Bettin–Chandee, Wright, and current complete-Kloosterman work through 2026-08-30. No withdrawn source is used positively.

No target averaging is used. No theorem hypothesis is strengthened beyond the cited/project-certified interface.

---

## Bottom line

The proper primitive-projector correction is genuinely easier than the full primitive M2 projector in one precise sense:

\[
\boxed{
\text{all literal proper quotients }m>(\log N)^B
\text{ are arbitrary-log negligible.}
}
\]

This follows from a new direct quotient-block character compression giving `M^{-2}` before the physical normalization, with trivial incidence counting taking over above the material-frequency scale.

But the first few proper quotients are not perturbative. The `m=3` atom is constant-strength and sits in the same fixed-power reciprocal geometry as primitive M2. Therefore G536 narrows the nonprimitive theorem to **polylogarithmically many small fixed-cofactor projectors**, but does not remove them.

**Goldbach remains OPEN.**
