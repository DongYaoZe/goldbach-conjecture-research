# G990 RESULT — centered inverse-prime partial-Fourier spectralization: literal sample-density normalization is impossible, but the required `d/log^2` restriction remains open

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g990-260901`  
Logical session: `s_226b03f584f0e19ebcc980bd`

## Executive verdict

\[
\boxed{\textbf{EXACT MATRIX/KLOOSTERMAN SPECTRALIZATION + SHARP NORMALIZATION OBSTRUCTION; NO M2 CLOSURE.}}
\]

G990 starts from frozen G933's exact restricted-Parseval identity on one fixed adversarial hard M2 level `d`:

\[
\mathcal M_d=n_2E_d+\mathcal D_d.
\]

The centered discrepancy can indeed be spectralized exactly, but the exercise reveals that there are **two different normalization questions** which must not be conflated.

1. A coefficient-uniform restriction theorem whose operator norm is normalized only by the actual number `n_2` of inverse-prime samples is impossible.  The physical column family has
   \[
   m\asymp H n_2,
   \]
   so the rectangular partial-Fourier matrix has operator norm squared at least `m` by a trace/rank argument.  Since `H=d^{2\beta-1+o(1)}` is a fixed power, an `n_2 L^C` bound fails for every fixed `C`.
2. This **does not** obstruct the theorem G933 actually needs.  A coefficient-uniform estimate
   \[
   \|K_d\|_{op}^2\ll d(\log P)^{-2}
   \]
   is still dimensionally possible, because the unavoidable floor `m` is smaller than `d/log^2 P` by a fixed power throughout the M2 strip.
3. Finite Kloosterman completion turns the centered inverse-prime Fourier coefficient into an exact fixed-modulus Kloosterman bilinear form, but a formal Kuznetsov/spectral change of basis followed by positive Cauchy gives back the same G933 additive-energy norm.  Spectralization alone creates no logarithm.
4. Pascadi's 2026 frequency-concentrated exceptional-Maass large sieve is the closest literal “sparse Fourier transform” theorem.  It does see the prime density in the `B_2`-vector norm, but its base right-hand side remains the ordinary `L^2` norm; its gain is in how much exceptional spectral weight `X^{2\theta_j}` may be tolerated.  It therefore does not prove the required restriction operator bound.
5. The now-frozen independent G994 calculation gives the sharp coefficient-uniform successor: ordinary additive energy / Schatten-4 is one moment too weak, while a diagonal-scale **sixth singular moment**
   \[
   \operatorname{tr}((K_dK_d^*)^3)\ll n_2m^3L^C
   \]
   would imply the full G933 second-log target with a fixed-power margin.

Thus the right successor is not “a spectral large sieve normalized by `n_2`.”  It is either a theorem directly for the actual factorable physical vector, or a coefficient-uniform partial-Fourier restriction/six-cycle theorem at the `d/log^2 P` scale.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen starting point and fixed-target chronology

The positive project input used here is frozen/hash-valid G933:

- `outputs/G933/RESULT.md`, SHA-256  
  `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`.

On one G867/G933 hard large-divisor cell, with the fixed adversarial even target `N` retained in the harmless unit `C_d`, define

\[
A_d(x)
=\sum_{h\asymp H}a_h\sum_{p_1\asymp P}b_1(p_1)
 e_d(C_dh\overline{p_1}x),
\]

\[
E_d=\sum_{h,p_1}|a_hb_1(p_1)|^2.
\]

Let

\[
S_d:=\{\overline{p_2}\pmod d:p_2\in\mathcal P_2\},
\qquad n:=|S_d|=n_2.
\]

G867 injectivity on the hard cell makes

\[
U_d:=\{C_dh\overline{p_1}\pmod d\}
\]

a genuine set, and if

\[
m:=|U_d|,
\]
then in prime-indicator normalization

\[
n\asymp \frac P{\log P},
\qquad
m\asymp \frac{HP}{\log P}=Hn.
\tag{990.1}
\]

The M2 power geometry is

\[
P=d^{\beta+o(1)},
\qquad
H=d^{2\beta-1+o(1)},
\qquad
\frac47<\beta<\frac7{12}.
\tag{990.2}
\]

No target average is introduced anywhere in G990.  G990 starts after the positive sampled second moment has already been formed, so no Möbius/kappa/root-number sign erased by that positivity is reused.

---

## 2. Exact partial-Fourier matrix formulation

Define the unnormalized restricted Fourier matrix

\[
\boxed{
K_d(s,u)=e_d(us),
\qquad s\in S_d,\ u\in U_d.
}
\tag{990.3}
\]

Put the physical factorable coefficients into the column vector

\[
c_u=a_hb_1(p_1),
\qquad u=C_dh\overline{p_1}.
\tag{990.4}
\]

Then exactly

\[
(K_dc)(s)=A_d(s),
\]

so

\[
\boxed{
\mathcal M_d=\|K_dc\|_2^2,
\qquad
E_d=\|c\|_2^2.
}
\tag{990.5}
\]

Every column has squared row norm `n`, hence

\[
K_d^*K_d=nI+G_d,
\tag{990.6}
\]

where the centered matrix has entries

\[
G_d(u,v)
=\begin{cases}
0,&u=v,\\
\widehat\mu_d(u-v),&u\ne v,
\end{cases}
\tag{990.7}
\]

with

\[
\mu_d(x)=1_{S_d}(x)-\frac nd,
\qquad
\widehat\mu_d(k)=\sum_{p_2\in\mathcal P_2}e_d(k\overline{p_2})\quad(k\ne0).
\tag{990.8}
\]

Therefore G933's discrepancy is exactly

\[
\boxed{\mathcal D_d=c^*G_dc.}
\tag{990.9}
\]

This is the literal centered inverse-prime sampling matrix requested in the objective.

**Classification:** exact algebra / proved lemma.

---

## 3. Literal `n_2`-normalized large sieve is coefficient-uniform impossible

Let

\[
R_d:=K_dK_d^*.
\]

This is an `n\times n` positive semidefinite matrix.  Every row of `K_d` has exactly `m` entries of modulus one, hence

\[
\boxed{\operatorname{tr}R_d=nm.}
\tag{990.10}
\]

Since `rank(R_d)\le n`,

\[
\boxed{
\|K_d\|_{op}^2
=\lambda_{\max}(R_d)
\ge \frac{\operatorname{tr}R_d}{n}
=m.
}
\tag{990.11}
\]

Thus any coefficient-uniform theorem of the form

\[
\|K_d\|_{op}^2\ll nL^C
\tag{990.12}
\]

would force

\[
H\ll L^C,
\]

contradicting (990.2) on every fixed strict M2 cell.

There is an equally sharp centered statement.  Since `K_d^*K_d` has rank at most `n`, the centered matrix

\[
G_d=K_d^*K_d-nI_m
\]

has at least `m-n` eigenvalues equal to `-n`.  The remaining eigenvalues must have total sum `n(m-n)`, so

\[
\boxed{
\|G_d\|_{op}\ge \max(n,m-n).
}
\tag{990.13}
\]

For `m=Hn`, this is again of order `m` at power scale.

This is a strict no-go only for **coefficient-uniform literal sample-density normalization**.  It does not rule out a theorem for the actual rank-one tensor vector `c=a\otimes b_1`, and it does not rule out the weaker operator scale G933 actually needs.

**Classification:** new proved trace/rank obstruction.

---

## 4. The G933 target is much weaker than `n_2` normalization and remains dimensionally possible

G933's full second-prime-log target is

\[
\mathcal M_d\ll \frac{dE_d}{(\log P)^2}.
\tag{990.14}
\]

A clean coefficient-uniform sufficient theorem is therefore

\[
\boxed{
\|K_d\|_{op}^2\ll \frac d{(\log P)^2}.
}
\tag{990.15}
\]

The trace/rank floor (990.11) does **not** threaten (990.15).  Indeed,

\[
\frac{m}{d/(\log P)^2}
\asymp
\frac{HP\log P}{d}
=d^{3\beta-2+o(1)}.
\tag{990.16}
\]

At the M2 endpoints

\[
3\beta-2=-\frac27\quad\text{and}\quad-\frac14.
\tag{990.17}
\]

Hence the unavoidable operator floor is smaller than the required bound by a fixed power.

This is the correct normalization lesson:

- `n` alone is too small because there are `m=Hn` physical columns;
- `m` is the unavoidable rectangular-density scale;
- `d/log^2 P` is still much larger than `m` and is sufficient for G933;
- a random-matrix-style restriction theorem of size `(m+n)L^C` would be vastly stronger than required, but no such theorem is proved here.

So the G990 objective should not be interpreted as demanding literal `n_2` normalization.  The correct density-aware spectral target must at least respect the column density `m`.

**Classification:** new exact scale calibration.

---

## 5. Exact Kloosterman spectralization of the centered sampling Fourier coefficient

For

\[
B_2(b):=\sum_{p_2\in\mathcal P_2}e_d(-bp_2),
\tag{990.18}
\]

finite Kloosterman completion gives, for every `k\ne0 mod d`,

\[
\boxed{
\widehat\mu_d(k)
=\sum_{p_2}e_d(k\overline{p_2})
=\frac1d\sum_{b\bmod d}S(k,b;d)B_2(b).
}
\tag{990.19}
\]

Indeed, expanding

\[
S(k,b;d)=\sum_{y\bmod d}^{*}e_d(k\bar y+by)
\]

and summing `b` forces `y=p_2`.

Let

\[
C_d(k)=\sum_{u-v\equiv k\,(d)}c_u\overline{c_v}.
\tag{990.20}
\]

Then the centered discrepancy has the exact Kloosterman bilinear form

\[
\boxed{
\mathcal D_d
=\frac1d\sum_{k\ne0}C_d(k)
\sum_{b\bmod d}S(k,b;d)B_2(b).
}
\tag{990.21}
\]

This is a genuine spectralizable object: the centered sampling matrix, rather than the original reciprocal packet, has been converted to a fixed-level Kloosterman kernel.

Two exact norms calibrate what a positive spectral argument can see:

\[
\boxed{
\sum_{b\bmod d}|B_2(b)|^2=dn,
}
\tag{990.22}
\]

and, by Parseval for the centered sample measure,

\[
\boxed{
\sum_{k\ne0}|\widehat\mu_d(k)|^2=dn-n^2.
}
\tag{990.23}
\]

Thus the prime density is already present exactly in the `B_2`-side `L^2` norm.

**Classification:** new exact Kloosterman/spectralization lemma.

---

## 6. Why formal Kuznetsov + positive Cauchy does not create the missing log

Equation (990.21) is useful only if the spectral theorem exploits more than the ordinary two marginal `L^2` norms.  If one applies a unitary/positive transform and then Cauchy without additional arithmetic structure, one gets exactly the G933 covariance bound

\[
|\mathcal D_d|
\le
\left(\sum_{k\ne0}|C_d(k)|^2\right)^{1/2}
\left(\sum_{k\ne0}|\widehat\mu_d(k)|^2\right)^{1/2},
\]

hence

\[
\boxed{
|\mathcal D_d|
\le
\sqrt{dn-n^2}
\left(\sum_{k\ne0}|C_d(k)|^2\right)^{1/2}.
}
\tag{990.24}
\]

So a formal Kloosterman/Kuznetsov reparameterization followed by ordinary positive spectral large sieve is simply a change of basis for the same centered covariance.  It cannot by itself supply the second prime-density logarithm.

This is consistent with frozen G936/G996: current fixed-modulus Kloosterman bilinear theorems have strong local power, but the physical Fourier vector is full modulo `d`, and generic positive reconstruction loses a fixed power unless a new near-isometric compression theorem is supplied.

**Classification:** proved no-free-gain statement for positive spectralization.

---

## 7. Primary/current source audit: Pascadi 2026 frequency concentration

The closest literal literature match to “spectral large sieve for a coefficient vector with sparse Fourier transform” is:

Alexandru Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of `n^2+1`*, Forum of Mathematics, Pi **14** (2026), e8, DOI `10.1017/fmp.2026.10025`, published online 24 February 2026.

The current Cambridge publisher record and Theorem 5.2 were checked directly on 2026-09-01.  The theorem allows

\[
a_n=f(n/N)\widetilde\mu(n)
\]

and bounds the exceptional Maaß spectrum by

\[
(q a N X)^{o(1)}\left(1+\frac{aN}{q}\right)A^2,
\]

subject to a lower bound on `A` containing `\|a_n\|_2` and a range for `X` depending on the frequency-concentration energy `\mathcal I_N(\mu)`.

For the G990 `B_2`-vector, take one full period of length

\[
N=q=d,
\]

and represent

\[
B_2(b)=\int e(b\alpha)\,d\mu(\alpha),
\qquad
\mu=\sum_{p_2\in\mathcal P_2}\delta_{-p_2/d}.
\tag{990.25}
\]

Then exactly

\[
|\mu|(\mathbb R/\mathbb Z)=n,
\qquad
\|B_2\|_2^2=dn.
\tag{990.26}
\]

Therefore Theorem 5.2's natural `A` already satisfies

\[
A^2\gtrsim dn.
\tag{990.27}
\]

The theorem may enlarge the admissible exceptional weight `X` when the Fourier measure is favorably concentrated, but it does **not** replace the base `L^2` normalization by something smaller than `dn`.  In particular, it does not imply either

\[
\|K_d\|_{op}^2\ll dL^{-2}
\]

or a new estimate for the physical difference-spectrum vector `C_d(k)`.

The more recent general exceptional-spectrum large sieve in Valentin Blomer--Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (submitted 27 July 2026), has the same relevant feature: its base right-hand side is

\[
(qN)^{o(1)}\left(1+\frac Nq\right)\|\alpha\|_2^2,
\]

while the improvement is in the admissible exceptional weight `X`.  The task-local cached primary TeX has SHA-256

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

No current correction/withdrawal notice affecting these cited theorem statements was located in the publisher/arXiv records checked on 2026-09-01.  Neither theorem is used positively to claim a G990 logarithmic saving; they are exact no-match/interface comparisons.

**Classification:** primary/current-source interface audit; no positive M2 theorem attachment.

---

## 8. Frozen post-dispatch cross-check: G994 identifies the first sufficient matrix moment

After the G990 derivation had already established Sections 2--7, neighboring G994 became frozen/hash-valid:

- `outputs/G994/RESULT.md`, SHA-256  
  `783e936ae429ceeb8bb10c8819b1532579c010d58e9c1391612f436864212a46`.

Its independent partial-Fourier calculation is fully consistent with G990 and sharpens the successor theorem.

Let again

\[
R_d=K_dK_d^*.
\]

A diagonal-scale Schatten moment theorem

\[
\operatorname{tr}(R_d^r)\ll n m^rL^C
\tag{990.28}
\]

would imply

\[
\|K_d\|_{op}^2
\le \operatorname{tr}(R_d^r)^{1/r}
\ll m n^{1/r}L^{C/r}.
\tag{990.29}
\]

For `r=2` this is one moment too weak on the M2 interval.  For `r=3`,

\[
\frac{m n^{1/3}}d
=d^{\frac{10}{3}\beta-2+o(1)},
\tag{990.30}
\]

and the exponent ranges from

\[
-\frac{2}{21}\quad\text{to}\quad-\frac1{18}.
\tag{990.31}
\]

Hence any fixed logarithmic loss is swallowed by a fixed-power margin, and

\[
\boxed{
\operatorname{tr}((K_dK_d^*)^3)
\ll n m^3L^C
}
\tag{990.S6}
\]

would imply (990.15), hence the full G933 second sampled logarithm.

This six-cycle theorem is coefficient-uniform and therefore stronger than the direct physical-vector target, but it has the correct normalization and is not ruled out by the trace/rank floor.

**Classification:** frozen independent successor theorem cross-check; the estimate (990.S6) itself remains OPEN.

---

## 9. Sharp successor formulations

G990 leaves three nested theorem targets.

### 9.1 Weakest direct physical-vector theorem

For every legal hard cell, prove directly for the actual factorized vector `c_{h,p_1}=a_hb_1(p_1)` that

\[
\boxed{
\|K_dc\|_2^2
\ll \frac d{(\log P)^2}\|c\|_2^2.
}
\tag{990.PHYS}
\]

This is exactly sufficient for G933 and need not hold for arbitrary column coefficients.

### 9.2 Coefficient-uniform restriction theorem

Prove

\[
\boxed{
\|K_d\|_{op}^2
\ll \frac d{(\log P)^2}.
}
\tag{990.OP}
\]

The dimension floor is only `m`, and (990.16) leaves fixed-power room, so there is no algebraic obstruction.

### 9.3 Six-cycle/Schatten-6 theorem

Prove (990.S6).  This is a concrete sufficient route to (990.OP), and G994 proves that among natural integer Schatten moments at diagonal scale it is the first one sufficient over the full strict M2 strip.

A theorem merely saying “the inverse-prime sample has `n` points,” a standard positive spectral large sieve, or a frequency-sparse exceptional-spectrum estimate that leaves the base `L^2` norm unchanged is not enough.

---

## 10. Diagnostics

`outputs/G990/CHECKER.py` and `CHECKER.txt` verify finite instances of:

- complete Parseval for the injective physical frequency set;
- the exact split `M_d=nE_d+D_d`;
- the exact difference-spectrum formula for `D_d`;
- finite Kloosterman completion (990.19);
- `sum_{k!=0}|muhat(k)|^2=dn-n^2`;
- the trace/rank operator floor `\|K_d\|_{op}^2\ge m`;
- the centered coefficient-uniform floor `\|G_d\|_{op}\ge\max(n,m-n)`;
- M2 endpoint exponents.

The recorded terminal line is

```text
G990_SAMPLING_SPECTRAL_CHECK_PASS
```

The computation is diagnostic only.  The promoted identities and trace/rank bounds are proved algebraically above.

---

## 11. Claim ledger

| Claim | G990 status |
|---|---|
| G933 restricted-Parseval identity | frozen/hash-valid input |
| exact partial-Fourier matrix `K_d` | **NEW PROVED LEMMA** |
| `M_d=||K_dc||_2^2`, `D_d=c^*(K^*K-nI)c` | **NEW exact reformulation** |
| coefficient-uniform `||K||^2 << n L^C` | **REFUTED by trace/rank** |
| coefficient-uniform centered norm can be `o(m)` | **REFUTED in general by (990.13)** |
| G933 target `||K||^2 << d/log^2 P` is dimensionally impossible | **NO; fixed-power room remains** |
| exact Kloosterman spectralization of `muhat_d(k)` | **NEW PROVED LEMMA** |
| formal spectralization + ordinary positive Cauchy creates a log | **NO; returns G933 covariance norm** |
| Pascadi 2026 frequency-concentrated large sieve lowers the base `B_2` `L^2` norm | **NO** |
| Blomer--Pascadi 2026 general exceptional large sieve proves G990.OP | **NO** |
| G994 Schatten-4 diagonal-scale moment is sufficient | **NO; frozen G994 proves it is one moment too weak** |
| G994 diagonal-scale Schatten-6 theorem would imply G990.OP | **YES, conditional sufficient criterion** |
| Schatten-6 theorem itself | **OPEN** |
| direct factorable-vector theorem G990.PHYS | **OPEN** |
| M2 closed | **NO** |
| binary Goldbach | **OPEN** |

---

## 12. Parent-facing conclusion

G990 resolves the normalization ambiguity in the phrase “spectral large sieve for inverse-prime sampling.”

The inverse-prime sample has `n~P/log P` rows, but the physical `(h,p_1)` spectrum has `m~Hn` columns.  Consequently a coefficient-uniform matrix theorem normalized purely by `n` is algebraically impossible: the partial-Fourier matrix already has squared operator norm at least `m`, and its centered Gram matrix has norm at least `max(n,m-n)`.

That negative statement is **not** the end of the route.  G933 only needs squared operator norm `d/log^2 P`, and the unavoidable floor `m` is smaller by `d^{1/4-o(1)}` to `d^{2/7-o(1)}`.  There is therefore substantial power room for a genuine arithmetic restriction theorem.

The centered matrix spectralizes exactly through finite Kloosterman completion, but standard positive Kuznetsov/large-sieve Cauchy simply re-expresses the same additive-energy covariance.  Pascadi's 2026 sparse-frequency large sieve and the newer Blomer--Pascadi exceptional large sieve improve exceptional-spectrum weights while preserving the base `L^2` normalization; they do not supply the required restriction norm.

The sharpest current coefficient-uniform successor is the six-cycle theorem

\[
\operatorname{tr}((K_dK_d^*)^3)\ll n m^3L^C,
\]

which would force the desired `d/log^2 P` bound with a fixed-power margin.  Alternatively, a theorem only for the actual rank-one tensor coefficient vector may be weaker and more attainable.

\[
\boxed{\textbf{G990: exact spectralization and normalization barrier; new restriction/six-cycle theorem still required.}}
\]

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]
