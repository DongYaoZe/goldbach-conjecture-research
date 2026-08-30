# G239 TRACE — Baker / Route106 restoration audit

Date: 2026-08-30  
Durable child: `goldbach-g239-260830`  
Logical session: `s_c9e242d3c7655fd6550ab06c`  
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`  
Write scope respected: `outputs/G239/` only.

## 0. Task discipline

Task packet: `tasks/G239.md`.

Required audit object:
\[
\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{p_i\ {m prime},\ p_im_i\asymp C_i}
\sum_{p_1m_1b+p_2m_2d=N}\log b\log d,
\]
where
\[
R=\exp((\log\log N)^3),\qquad C_i=N^{t_i+o(1)},
\qquad \frac{17}{33}<t_i<\frac9{17}.
\]
The task requires a hostile check of the proposed Baker transfer after all cofactors, gcd reductions, nonprimitive phases, dyadic pieces, and Fourier frequencies are restored. `h=0` must be kept separate.

No Lean/lake command was run. No push was performed. No workspace file outside `outputs/G239/` was created or modified by this child.

The durable logical session was started in Goal mode and bound by

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g239-260830 --session-id s_c9e242d3c7655fd6550ab06c`.

## 1. Sources read independently

I read the task and protocol first, then the cited project notes/results and the proposed parent transfer. Relevant hashes observed during this run:

- `tasks/G239.md` — `3A80D4A68155292B29BC0D16F5025956E997D9A9B8514F7E24942925196A22E8`
- `00_RESEARCH_PROTOCOL.md` — `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `synthesis/PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md` — `91C0448B3447AA8A3D3CB367A470A5A2F592809C5DB8C93FB8FCA1339DC6BE87`
- `synthesis/PARENT_ROUTE_103_MR_first_moment_reduced_AP_candidate.md` — `0FADADF2B61A78DDF949AD5A77617B1B454209642858104A84362181EBCFA017`
- `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md` — `81C3A9C53F595003F64712D7792D07BFA390F88C3C745A328D43629E51A3C8B0`
- `synthesis/PARENT_ROUTE_114_Baker_prime_prime_strip.md` — `26EC8ECE6BF4ED6DBDCF8EC0C6B0C1F919A67788B0A89AA6686344A4BD9EB3C5`
- `synthesis/PARENT_ROUTE_115_Baker_Route106_boundary_sector_candidate.md` — `71474A6A88695B1B37B39454CC818E62B720A3103BEC0B299678769918D13747`
- `outputs/G206/RESULT.md` — `9C2613D868394A190E82182ED2B70B80A490F7C554FC838235A34C4403E6EF17`
- `outputs/G227/RESULT.md` — `0FCA9CC76547140DCFFDF2B13C3FEEA0F2BA623DAC5B511A3521CE7DA7A50A98`
- `outputs/G230/RESULT.md` — `ECE40A1396BC4555A037111DA0B2354AD4A3C9CAC9A20DB926F49A22F34E864B`
- `outputs/G206/TRACE.md` — `19FB99784F3C137346FD282D558FB0B5C7422E55C1A9F635EA6C1395BA196B3B`
- `outputs/G230/TRACE.md` — `D8467E3CEEAF0DC52F0E5E858E3BC681203F1CF26FC73C9A5C840E46A4A8DEA1`

The G227 result was read in full; it is relevant because it warns that nonprimitive arithmetic classes can acquire genuine main terms and therefore small gcds cannot be waved away.

## 2. Primary Baker source check

Primary file independently opened during this run:

`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`.

I used local PyMuPDF text extraction from the PDF itself, not the prior child's text transcription. The file has 22 pages and SHA-256

`2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.

On PDF page 2 (printed p.352), Baker's Theorem 2 states for
\[
S_q(a;x)=\sum_{x<r\le2x\atop r\ {m prime},(r,q)=1}e_q(a\bar r)
\]
that
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon
\]
for
\[
Q^{1/2}\le x\le2Q.
\]

On PDF page 12 (printed p.362), the proof of Theorem 2 introduces
\[
S_q(a;x,\beta)=\sum_{x<p\le(1+\beta)x}e_q(a\bar p),
\qquad 0<\beta\le1,
\]
and equation (3.1) gives the same complete-modulus average bound for this interval form. This is sufficient for the smooth fixed-share prime weights after partial summation, provided their normalized total variation is bounded by a fixed/polylogarithmic factor.

The primary-source theorem therefore matches the project quotation. The audit issue is not the theorem statement; it is the restoration map.

## 3. Distinct-prime gcd reduction

Let
\[
c_1=p_1m_1,\qquad c_2=p_2m_2.
\]
Because `m_i<=R=N^{o(1)}` while `p_i=N^{t_i+o(1)}` with `t_i>1/2`, every giant prime exceeds both cofactors.

For `p_1!=p_2`,
\[
(c_1,c_2)=(m_1,m_2)=g.
\]
Write
\[
m_1=ga,\quad m_2=gc,\quad(a,c)=1.
\]
No physical solution exists unless `g|N`. If `g|N`, put `n=N/g`. The primitive additive equation is
\[
q_1b+q_2d=n,
\qquad q_1=p_1a,\quad q_2=p_2c,
\qquad(q_1,q_2)=1.
\tag{T3.1}
\]

This verifies Route115's gcd assertion for distinct giant primes.

## 4. Poisson and the nonprimitive phase

Poisson in `d` modulo `q_1` gives phase
\[
e_{q_1}(nh\overline{p_2c}).
\]
Since `c` is coprime to `q_1`, multiplication by `\bar c` does not affect the gcd of the numerator with the modulus.

The Fourier length is
\[
H\asymp q_1/D_2=N^{t_1+t_2-1+o(1)},
\]
where `D_2=N^{1-t_2+o(1)}`. Since
\[
t_1+t_2-1<t_i
\]
for each `i`, a nonzero admissible `h` is smaller than either giant prime after the usual small truncation epsilon is fixed. Thus `p_i\nmid h`.

If `p_1\nmid N`, then `p_1\nmid nh`; hence
\[
s_1=(nh,q_1)=(nh,a)\mid a.
\]
After cancelling the nonprimitive phase,
\[
q_1'=q_1/s_1=p_1(a/s_1),
\]
and the new phase numerator is coprime to `q_1'`.

Symmetrically, the `b`-Poisson representation has
\[
s_2=(nh,c),
\qquad q_2'=p_2(c/s_2).
\]

This is exactly where G227's nonprimitive warning matters: one must actually reduce the phase; one cannot simply invoke a reduced-residue theorem at the unreduced modulus.

## 5. Hostile finding: Route115's `x<=2Q` sentence is incomplete

Route115 argues that all small-factor cancellations preserve the exponent `T`, then invokes Baker because `S<=T`. This only checks exponent scale. Baker requires the literal range
\[
x\le2Q.
\]

On the diagonal `t_1=t_2`, it is possible to have, for example, `s_1` comparable with `a` while `c=1`. Then
\[
q_1'=p_1(a/s_1)\asymp p_1,
\]
while the opposite prime may be larger than `p_1` by a factor as large as a subpower cofactor ratio. Both still have exponent `t`, but `x<=2Q` need not follow. Thus the parent restoration as written is not complete.

This is a real hypothesis gap, but not a fatal exponent obstruction.

## 6. Repair: use both Poisson orientations

The two lattice-Poisson representations are equivalent term-by-term up to the standard reciprocal phase and Fourier normalization. After the two small gcd reductions,
\[
q_1'=p_1a/s_1,
\qquad
q_2'=p_2c/s_2.
\]
Their pointwise ratio product is
\[
\frac{q_1'}{p_2}\frac{q_2'}{p_1}
=\frac{ac}{s_1s_2}\ge1.
\tag{T6.1}
\]

Therefore the two bad comparability events cannot occur simultaneously. Insert a fixed smooth two-way partition in the ratio `q_1'/p_2`:

- on the part where `q_1'` is at least a fixed fraction of `p_2`, use the `d`-Poisson phase and Baker with modulus `q_1'`;
- on the complementary part, (T6.1) forces `q_2'` to be larger than a fixed fraction of `p_1`; transpose the prime variables and use the `b`-Poisson phase with modulus `q_2'`.

The extra ratio partition is a smooth fixed-variation weight. Baker's interval estimate (3.1), followed by partial summation, permits such a q-dependent smooth inner prime weight with uniform normalized variation. Refining the dyadic/local partition by fixed factors removes endpoint ambiguity at `x=2Q`.

The lower Baker condition survives either orientation. Exponentially,
\[
\log Q/\log N=t_i+o(1),\qquad \log x/\log N=t_j+o(1),
\]
and
\[
\min(t_1,t_2)-\frac12\max(t_1,t_2)
>\frac{17}{33}-\frac9{34}>0.
\]
Thus `Q^{1/2}<=x` holds with a large fixed margin after every subpower factor is restored.

This repairs the only theorem-hypothesis gap I found in the off-zero transfer.

## 7. Complete outer-modulus and repetition ledger

For fixed small data and fixed `h`, the reduced modulus is
\[
q_i'=k_i p_i,
\qquad k_i\le R.
\]
The map `p_i -> q_i'` is injective. Baker sums over every integer modulus in the relevant dyadic interval, so restricting to the special family `k_i * prime` costs nothing.

The same numerical modulus can reappear for different small packets, but I do not merge those packets before invoking Baker. Summing the separate estimates costs at most the total number/weighted complexity of the small choices:
\[
R^{O(1)}(\log N)^{O(1)}=N^{o(1)}.
\]
This covers:

- `m_1,m_2` restoration;
- `g=(m_1,m_2)`;
- `a,c`;
- the small nonprimitive divisors `s_i`;
- smooth ratio/orientation partitions;
- fixed-share/dyadic subdivisions;
- partial summation of smooth prime weights.

There is no additional full outer-family factor after Baker because the theorem already contains `sum_{q~Q}`.

## 8. Frequency restoration

Before phase cancellation, `d`-Poisson contributes a factor
\[
D_2/q_1.
\]
Its effective frequency count is
\[
H=q_1/D_2.
\]
Hence
\[
(D_2/q_1)H=1.
\]
The symmetric `b` orientation has the identical one-dimensional lattice length and the same cancellation. A rapidly decaying Fourier tail may be truncated with a polylogarithmic or `N^epsilon` cushion. This is the only frequency-restoration loss; there is no missing factor `H` in the final exponent.

Small factors common to `h` and a cofactor are precisely the already-reduced `s_i`; no extra family count is introduced by their gcd classification.

## 9. Baker exponent calculation

Let
\[
T=\max(t_1,t_2),\qquad S=\min(t_1,t_2).
\]
The two Baker terms give exponents
\[
E_1=\frac{11}{10}T+\frac45S,
\qquad
E_2=T+\frac{11}{12}S.
\]
After all restorations,
\[
E_{\ne0}
\ll R^{O(1)}L^{O(1)}N^\varepsilon
\left(N^{E_1}+N^{E_2}\right),
\]
so standard notation is
\[
E_{\ne0}\ll N^{\max(E_1,E_2)+o(1)}.
\]

Exact dominance:
\[
E_1-E_2=\frac{6T-7S}{60}.
\]
The worst corridor ratio is
\[
S/T>\frac{17/33}{9/17}=\frac{289}{297}>\frac67,
\]
so `E_1<E_2` everywhere in the open corridor. Thus the exact Baker region there is
\[
T+\frac{11}{12}S<1.
\]

Exact rational endpoint checks performed in local Python:

- diagonal: `T=S<12/23`;
- at limiting `S=17/33`, the second-term boundary is `T=19/36`;
- the first-term boundary there is `T=194/363`, which is looser;
- `289/297-6/7=241/2079>0`;
- at the top corner `T=S=9/17`, `E_2=69/68>1`.

Hence for ordered `S<=T` the covered set is
\[
17/33<S<12/23,
\qquad S\le T<1-11S/12.
\]
For every fixed point in this strict region, the gap
\[
\delta=1-T-11S/12
\]
is positive. Choose Baker/Fourier epsilons smaller than the gap; the `R^{O(1)}L^{O(1)}` factors are `N^{o(1)}`. Therefore
\[
E_{\ne0}=N^{1-\delta+o(1)}=o(N/\log N).
\]
No endpoint little-o is obtained.

## 10. Exceptional giant primes

### `p_1=p_2`
Then the physical equation implies `p|N`. There is at most one `p>N^{1/2}` dividing `N`. Dividing by `p` leaves total scale `N/p`. A crude count over all small cofactors and lattice points is
\[
R^{O(1)}(N/p)(\log N)^{O(1)}
\le N^{16/33+o(1)},
\]
power-negligible.

### `p_i|N`, off diagonal
If `p_1|N` and `p_1!=p_2`, reducing the original equation modulo `p_1` forces `p_1|d`. But central support has
\[
d=N^{1-t_2+o(1)},\qquad p_1=N^{t_1+o(1)},
\]
and `t_1+t_2>1`, so `d<p_1` for large `N`. No such solution exists. The reflected case is identical.

### `p_i|h`
Impossible for nonzero retained frequencies because `H=N^{t_1+t_2-1+o(1)}` has exponent strictly below each `t_i`.

These cases therefore do not spoil the Baker family.

## 11. Zero mode audited separately

I did not use Baker for `h=0`.

For fixed distinct giant primes, the zero lattice density is proportional to
\[
\frac{N}{p_1p_2[m_1,m_2]}
\]
with the physical `log b log d` factor and a fixed smooth function of the normalized giant coefficients.

For fixed `m_i`, macroscopic PNT/harmonic prime summation turns the prime variables into smooth integrals with denominator
\[
(\log(C_1u)-\log m_1)(\log(C_2v)-\log m_2).
\]
After the displayed physical `L^2` factor is extracted, expand through first order in `log m_i/L`.

- constant term -> `K00`;
- linear `log m_1` term -> `(log R)K00-K10`;
- linear `log m_2` term -> `(log R)K00-K01`.

Route100's hostile-certified contour gives `K00,K10,K01=O_A(L^{-A})`.

For the remainder, use
\[
\sum_{m_1,m_2\le R}\frac{(m_1,m_2)}{m_1m_2}\ll(\log R)^3.
\]
The quadratic Taylor numerator costs at most `(log R)^2`, hence the zero-mode remainder is
\[
\ll N\frac{(\log R)^5}{L^2}
=o(N/L).
\]
Macroscopic PNT errors are arbitrary-log small after multiplying by the same absolute reciprocal-cofactor mass. The equal-giant-prime diagonal was already shown power-negligible.

Thus the signed complete zero mode of this fixed smooth block is also `o(N/L)`, but this is a separate Route100-based statement. It is not a consequence of Baker and it is false to regard each local zero term as small before the signed cofactor recombination.

## 12. Final audit conclusion

The proposed Route115 positive sector is analytically real, but its off-zero restoration proof needs the explicit two-orientation comparability repair in Section 6. With that repair:

\[
E_{\ne0}
\ll
N^{\frac{11}{10}T+\frac45S+o(1)}
+
N^{T+\frac{11}{12}S+o(1)},
\]
and the exact corridor region is
\[
T+\frac{11}{12}S<1.
\]

No hidden `m`, gcd, nonprimitive, dyadic, repeated-modulus, or frequency factor changes these powers; all such losses are `R^{O(1)}L^{O(1)}=N^{o(1)}`, together with Baker/Fourier epsilons that can be absorbed on every fixed-margin subregion.

`h=0` remains separate and is small only after the full signed cofactor shell is recombined using Route100's `K00/K10/K01` cancellation.

Goldbach remains OPEN.
