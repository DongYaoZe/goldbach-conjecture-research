# G720 PROVISIONAL — strict-blind FS2011 attack on prescribed U1 J=7

Date: 2026-08-31
Durable child: `goldbach-g720-260831`
Logical session: `s_17bdaff68d74a7b48d885e0c`

## Blind status

This provisional was derived without opening `outputs/G687`. The task's literal STRICT BLIND fence is therefore preserved. A broad filename/text search did expose one parent-frontier sentence saying only that unfinished G687 had an attempted Fouvry--Shparlinski reattachment with some local fixed-power exponent saving; no G687 file, formula, checker, verdict, or detailed exponent was read. Nothing below is derived from that sentence.

## Provisional verdict

**EXACT FS REATTACHMENT FOUND, BUT SOURCE-LEVEL FS2011 IS STILL FIXED-POWER SUPERCRITICAL ON THE MAINTAINED J=7 STRIP. NO J=7 DELETION.**

The strongest positive point is an exact reciprocity identity that makes the old Fouvry--Shparlinski 2011 prime-reciprocal theorem attach directly to the *original pre-positive U1 equality packet*, without first opening the Irving positive square.

On the hostile-certified strict equality strip
\[
\frac9{16}<\beta<\frac7{12},\qquad
Q_0=N^{1/2},\quad P=N^\beta,\quad H=P/Q_0,
\quad R=H^2,\quad RG=Q_0,\quad HRG=P,
\]
write
\[
d=rp\asymp Q_0,
\]
where `r` is the prescribed-seven-prime residual and `p\asymp G` is the giant prime. G562's inherited exact pre-triangle phase is
\[
e_n(-Nh\overline d)\,e\!\left(\frac{Nh}{dn}\right),
\qquad n\asymp P.
\]
For `(n,d)=1`, additive reciprocity gives
\[
\frac{\overline d}{n}+\frac{\overline n}{d}\equiv\frac1{dn}\pmod1,
\]
and hence the two physical phase factors cancel exactly:
\[
\boxed{
e_n(-Nh\overline d)e(Nh/dn)=e_d(Nh\overline n).
}
\tag{P.1}
\]
Thus the hard-prime `n` variable is literally the prime reciprocal variable of Fouvry--Shparlinski.

This is a genuine structural attachment. It nevertheless does not reach `N/log N`.

## 1. Primary FS2011 theorem interface

Primary source read directly: E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314, DOI `10.4064/aa150-3-5`.

Their central prime reciprocal sum is
\[
S_q(a;x)=\sum_{x<p\le2x,(p,q)=1}e_q(a\overline p).
\]
Theorem 3.1 states, uniformly for `(a,q)=1` and `x^{3/4}\le q\le x^{4/3}`,
\[
\boxed{
S_q(a;x)\ll_\varepsilon
(x^{15/16}+q^{1/4}x^{2/3})q^\varepsilon.
}
\tag{P.2}
\]
Theorem 3.3 gives the average-modulus estimate, uniformly for `x\le Q^{3/2}`,
\[
\boxed{
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon.
}
\tag{P.3}
\]
The proof of Theorem 3.3 is the source's optimized Vaughan reassembly using its Corollary 2.6 average double-exponential estimate. The pointwise `15/16` branch comes from Corollary 2.5 / Lemma 2.4. Hence (P.2)--(P.3) are the strongest ready-made FS2011 black boxes that preserve the hard prime rather than replacing it by an arbitrary integer sequence.

For G720 take `x=P`, `q=d\asymp Q_0`. The source ranges are automatic on the whole maintained strip:
\[
P^{3/4}<Q_0<P^{4/3},\qquad P<Q_0^{3/2}.
\]

## 2. Coprimality and exceptional gcd layers

The prime hard modulus satisfies `n\asymp P>Q_0\asymp d`, hence `(n,d)=1` automatically.

FS requires `(Nh,d)=1`. This is the generic physical face; the complement is fixed-power sparse on prescribed positive-power windows.

Let a prescribed residual prime lie in a fixed window `X_j=N^{\theta_j}` with `\theta_j>0`.

- If that prime divides `N`, there are only `O_{\theta_j}(1)` candidates instead of `\asymp X_j/L`, a fixed-power loss.
- If it divides `h`, then
  \[
  \sum_{\ell\asymp X_j,\ \ell\ prime}\#\{h\ll H:\ell|h\}
  \ll H/L,
  \]
  versus the independent `H X_j/L` scale, again losing `X_j` as a fixed power. If `X_j>H`, the layer is empty.
- For the giant prime, `G/H=N^{2-3\beta}` is a fixed positive power on `\beta<7/12`, so `p>H`; hence `p|Nh` forces `p|N`, giving only `O_\beta(1)` giant primes instead of `G/L`.

A fixed union over the seven residual windows therefore makes every `(Nh,d)>1` layer fixed-power negligible relative to the generic J=7 cell. No cancellation sign is reused in this deletion.

The hard prime `n|N` layer is also fixed-power sparse (`O_\beta(1)` possible hard primes); moreover Route335's nonprincipal reciprocal component is exactly zero there.

## 3. Pointwise FS3.1 with the actual seven-window density retained

The hard prime may be reassembled to the genuine von Mangoldt family with zero fixed-log cost in the hostile-certified equality normalization. Partial summation of (P.2) therefore gives, for each primitive `(h,d)` face,
\[
\sum_{n\asymp P}\Lambda(n)e_d(Nh\overline n)
\ll
L\bigl(P^{15/16}+Q_0^{1/4}P^{2/3}\bigr)N^{o(1)}.
\tag{P.4}
\]
On `\beta>9/16`, the first term is larger because
\[
\frac{15\beta}{16}>\frac18+\frac{2\beta}{3}.
\]
Thus
\[
\boxed{(P.4)\ll P^{15/16}L\,N^{o(1)}.}
\tag{P.5}
\]

For exactly seven residual primes in fixed prescribed positive-power windows,
\[
\#\mathcal R_7\ll R L^{-7+o(1)},
\qquad
\#\{p\asymp G\}\ll G/L.
\]
The normalized `H^{-1}\sum_h` has bounded total material mass at this stage. Since `RG=Q_0`, summing (P.5) over the *actual* residual/giant family yields the normalized pre-restoration linear bound
\[
\boxed{
\mathcal T^{pt}_{J=7}
\ll Q_0P^{15/16}L^{-7+o(1)}.
}
\tag{P.6}
\]
The hostile-certified full-central *linear* restoration budget is at most `L^3`. Hence the fully restored pointwise-FS bound is
\[
\boxed{
\mathcal T^{pt,full}_{J=7}
\ll Q_0P^{15/16}L^{-4+o(1)}
=N^{1/2+15\beta/16}L^{-4+o(1)}.
}
\tag{P.7}
\]
Against `N/L`, its ratio is
\[
N^{15\beta/16-1/2}L^{-3+o(1)}.
\]
The power gap is strictly positive throughout the maintained strip:
\[
\boxed{
\frac7{256}<\frac{15\beta}{16}-\frac12<\frac3{64}
}
\tag{P.8}
\]
(with the endpoint values understood as limiting values). Therefore no fixed logarithmic gain can repair (P.7).

## 4. Average-modulus FS3.3 is stronger, but still power-supercritical

The exact reciprocity coordinate has varying modulus `d=rp\asymp Q_0`. Because the prescribed representation is bounded, after taking absolute values of the `d`-weights one may enlarge the sparse physical modulus set to all `d\asymp Q_0` and use (P.3). This discards the J=7 and giant-prime density logs, but gains the source's modulus average.

After the von Mangoldt partial-summation factor `L`, the normalized `H^{-1}\sum_h` cancels its own material length, giving
\[
\mathcal T^{av}_{J=7}
\ll
L\left(
Q_0^{13/10}P^{3/5}
+Q_0^{13/12}P^{5/6}
\right)N^{o(1)}.
\tag{P.9}
\]
After the same legal `L^3` linear restoration,
\[
\boxed{
\mathcal T^{av,full}_{J=7}
\ll
L^{4+o(1)}\left(
Q_0^{13/10}P^{3/5}
+Q_0^{13/12}P^{5/6}
\right).
}
\tag{P.10}
\]
On `9/16<\beta<7/12`, the second power term dominates. Its N-exponent is
\[
\frac{13}{24}+\frac{5\beta}{6}
=1+\left(\frac{5\beta}{6}-\frac{11}{24}\right).
\]
The fixed power excess is
\[
\boxed{
\frac1{96}<\frac{5\beta}{6}-\frac{11}{24}<\frac1{36}.
}
\tag{P.11}
\]
Thus the strongest ready-made average theorem is closer than the pointwise theorem but remains fixed-power above `N` everywhere in the maintained strip. Even *optimistically granting back all eight physical prime-density logs* that (P.3) does not actually preserve would leave a positive N-power gap, so no fixed logarithm can close it.

## 5. Other FS2011 black boxes do not beat the average barrier

Theorem 3.2 gives
\[
S_q(a;x)\ll \tau(q)^{1/2}q^{-1/2}xL^2+	au(q)q^{1/4}x^{4/5}L^{3/2}.
\]
At `q=Q_0`, `x=P`, its second term divided by the natural hard-prime scale `P` has N-exponent
\[
\frac18-\frac\beta5,
\]
which is positive on the entire `\beta<7/12` strip (limiting range `1/120` to `1/80`). Thus it is not a saving here.

Corollary 2.5(a) gives the `15/16` bilinear power underlying (P.2); Corollary 2.6 is the average bilinear input underlying (P.3). A direct invocation cannot legally encode both sparse prescribed-factor restrictions as arbitrary coefficients: Lemma 2.4 allows only one arbitrary `\beta_m` sequence and a dense outer variable. The source-safe prime reassembly is therefore precisely Theorems 3.1/3.3. No stronger exponent from FS2011 has been identified for the actual packet.

## 6. Principal centering is not the obstruction

Route335's exact nonprincipal kernel is
\[
K_n(\rho)=e_n(-N\rho)+\frac1{n-1}.
\]
The reciprocal exponential part is exactly (P.1). The principal correction retains the smooth physical factor `e(Nh/dn)` but is absolutely tiny:
\[
\frac1H\sum_h
\sum_{r\in\mathcal R_7}\sum_{p\asymp G}
\sum_{n\asymp P}
\frac{\Lambda(n)}{n-1}
\ll
Q_0L^{-8+o(1)},
\tag{P.12}
\]
because `\sum_{n\asymp P}\Lambda(n)/(n-1)\ll1`, `RG=Q_0`, and the seven residual plus giant-prime densities give `L^{-8+o(1)}`. After `L^3` restoration this is `Q_0L^{-5+o(1)}=o(N/L)` by a fixed power.

Hence principal centering can be restored exactly; it does not consume the attempted FS saving.

## 7. Claim classification at provisional freeze

| Claim | Provisional status |
|---|---|
| exact physical reciprocity (P.1) | **proved_lemma / exact** |
| FS2011 Theorems 3.1, 3.2, 3.3 / Cor.2.5--2.6 statements | **literature, primary source read directly** |
| source range `P^{3/4}<Q0<P^{4/3}`, `P<Q0^{3/2}` | **proved arithmetic** |
| noncoprime `(Nh,d)>1` layers fixed-power sparse on prescribed positive-power windows | **proved counting** |
| pointwise FS full J=7 bound (P.7) | **proved from source + hostile-certified restoration** |
| pointwise route reaches `o(N/L)` | **NO; fixed-power supercritical** |
| average FS full bound (P.10) | **proved safe upper bound after dropping sparse modulus restriction** |
| average route reaches `o(N/L)` | **NO; fixed-power supercritical by (P.11)** |
| principal correction is binding | **NO; fixed-power negligible** |
| any fixed logarithm from FS2011 closes J=7 | **NO** |
| whole U1 equality / Goldbach | **OPEN** |

## 8. Provisional conclusion

The FS2011 attachment itself is real and cleaner than the post-Cauchy use: additive reciprocity transforms the complete physical pair of phases into the exact prime reciprocal sum with modulus `d=rp`. But the source exponents are not strong enough.

- Preserving the actual J=7 modulus density via pointwise Theorem 3.1 leaves a fixed-power excess `N^{7/256+o(1)}` already at the bottom of the strip.
- Sacrificing the sparse modulus density and using the stronger Theorem 3.3 average lowers the excess to `N^{1/96+o(1)}` at the bottom, but it remains positive everywhere.
- Principal centering and nonprimitive numerator-gcd faces are not the problem.

Therefore the provisional hostile verdict is:
\[
\boxed{\textbf{FS2011 attaches exactly, but does not make prescribed U1 J=7 }o(N/\log N).}
\]
A genuine successor would need either an improvement of the average reciprocal-prime exponent beyond the FS2011 `Q^{13/12}P^{5/6}` term on this anisotropic `P=Q_0^{2\beta}` range, or a theorem that simultaneously exploits the seven-prime sparse modulus factorization *and* the hard-prime reciprocal oscillation strongly enough to remove the fixed N-power gap.

Goldbach remains OPEN.
