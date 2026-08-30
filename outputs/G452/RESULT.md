# G452 RESULT — signed-modulus residual-free U1 attack preserving `mu(q)` and `h`

Date: 2026-08-30
Durable child: `goldbach-g452-260830`
Logical session: `s_403996a8603ccc4000714d3e`

## Final verdict

**No new `beta>9/16` substrip is proved from currently legal published inputs.**  However, preserving the physical `mu(q)` sign and the complete material-frequency family produces a substantially sharper theorem target than the Route188 pointwise-in-`h`, absolute-in-`q` formulation.

For the residual-free primitive-squarefree U1 atom

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q=N^{\beta-1/2},
\qquad 9/16<\beta<7/12,
\]

the exact off-zero packet, after the already-certified Route125 logarithmic/smooth separation and up to `N^{o(1)}`-mass tensor localizers, may be kept in the form

\[
\boxed{
\mathcal U(N;Q,P,H)
=
rac1H
\sum_{q\asymp Q}\mu(q)
\sum_{0<|h|\asymp H}c_h
\sum_{p\asymp P}(\log p)\,w_{q,h}(p/P)
 e_q(Nh\bar p),
}
\tag{452.1}
\]

where `N` is one fixed adversarial even target.  The dyadic/smooth weights in (452.1) are restricted to the already hostile-certified Route125 separated/Mellin/Abel class; their total separation mass is `N^{o(1)}`.  Since `P>Q`, the prime `p` is automatically coprime to every `q` in the dyadic support.

Route188 first fixes `h`, takes absolute values in `q`, and invokes Irving.  That gives the certified Type-II contribution

\[
Q^{5/4}P^{2/3}+QP^{7/8},
\tag{452.2}
\]

and loses the two pieces of structure highlighted by this task: `mu(q)` and joint `q\times h` oscillation.

The strongest conclusion of G452 is the following exact theorem target.

### Signed `q x h` Irving-strength target

Suppose there is a theorem, uniform for fixed adversarial `N`, which on every Vaughan Type-II cell `LM\asymp P`,

\[
P^{1/2}\le L\le P^{2/3},\qquad M\asymp P/L,
\]

proves

\[
\boxed{
\begin{aligned}
&\frac1H\left|
\sum_{q\asymp Q}\mu(q)
\sum_{h\asymp H}c_h
\sum_{\ell\asymp L}\alpha_\ell
\sum_{m\asymp M}\beta_m
 e_q(Nh\overline{\ell m})
\right|\\
&\qquad\ll N^{o(1)}H^{-\theta}
\left(
Q^{5/4}P^{1/2}L^{1/4}
+QP L^{-1/4}
\right),
\end{aligned}
}
\tag{452.3}
\]

for the divisor-bounded Vaughan coefficients and Route125 frequency weights.  Then after maximizing over `L`,

\[
\mathcal U_{II}\ll N^{o(1)}H^{-\theta}
\left(Q^{5/4}P^{2/3}+QP^{7/8}\right).
\tag{452.4}
\]

The exact gain required at a fixed `beta` is

\[
\boxed{
\theta>	heta_{\rm req}(\beta)
:=\frac{16\beta-9}{12(2\beta-1)}.
}
\tag{452.5}
\]

The second Irving Type-II term requires only

\[
\theta>\max\left(0,\frac{7\beta-4}{4(2\beta-1)}\right),
\]

and throughout `9/16<beta<7/12` this is strictly weaker than (452.5), because their difference is

\[
\frac{3-5\beta}{12(2\beta-1)}>0.
\]

Thus (452.5) is the unique threshold for a common `H^{-theta}` gain on the Type-II packet.

Consequences:

- **any fixed `theta>0`** opens a nonempty interval past `9/16`;
- `theta=1/12` reaches `beta<4/7`;
- `theta=1/8` reaches
  \[
  \boxed{\beta<15/26};
  \]
- `theta=1/6` reaches the full hostile top
  \[
  \boxed{\beta<7/12}.
  \]

Indeed the equality boundary furnished by (452.5) is

\[
\boxed{
\beta_\theta=\frac{9-12\theta}{16-24\theta}.
}
\tag{452.6}
\]

At `beta=7/12`,

\[
H=N^{1/12}=P^{1/7},
\]

so

\[
H^{-1/6}=P^{-1/42}.
\]

Hence the Route188 top target `P^{-1/42-epsilon}` is **exactly** the same as a joint material-frequency saving `H^{-1/6-epsilon}` on the Irving Type-II packet.  This is the cleanest quantitative reformulation obtained by G452.

Goldbach remains **OPEN**.

---

## 1. Exact Route125 packet before Irving majorization

Route125 starts from the fixed-target logarithmic lift.  On a dyadic block, after gcd extraction and Poisson in the smooth additive variable, the nonzero phase is

\[
e\!\left(\frac Ng h\frac{\overline{m_0}}{a_0}\right),
\qquad H\asymp \frac{AM}{gN}.
\]

On the residual-free U1 root, `g=1` at power scale, `A=Q=N^{1/2}` and the surviving prime variable has scale `M=P=N^beta`.  Consequently

\[
H\asymp P/Q.
\]

The physical coefficient on the modulus-side variable is Möbius.  Specializing the prime residual-free atom therefore gives (452.1), up to the certified finite/rapid smooth tensor expansions and harmless local factors.

Two bookkeeping points matter.

1. `h` is a genuine Poisson variable, not a target average.  The target `N` remains fixed throughout.
2. There is no need to perform primitive numerator descent before attempting a signed theorem.  The phase `e_q(Nh\bar p)` only requires `(p,q)=1`, which is automatic here.  Early descent by `(Nh,q)` would unnecessarily entangle the `q` and `h` families and destroy exactly the structure G452 is asked to retain.

Irving's theorem-facing route instead fixes `h`, enlarges to a maximum over primitive numerators after exact descent, and obtains

\[
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;P)|.
\]

Restoring all `H` frequencies then cancels the Poisson factor `H^{-1}`.  This is legal and gives Route188, but it deliberately cannot exploit cancellation between different `q` or different `h`.

---

## 2. Additive reciprocity exposes a literal Möbius-trace sum

For coprime positive integers `p,q`,

\[
\frac{\bar p}{q}+\frac{\bar q}{p}
\equiv \frac1{pq}\pmod 1.
\]

Therefore

\[
\boxed{
e_q(Nh\bar p)
=e\!\left(\frac{Nh}{pq}\right)
 e_p(-Nh\bar q).
}
\tag{452.7}
\]

This is useful because the varying Möbius variable `q` has become the argument of a rational trace function modulo the **prime** `p`.

The extra Archimedean factor in (452.7) is exceptionally benign.  On the physical scales,

\[
\frac{NH}{PQ}=\frac{N}{Q^2}=1.
\]

Hence after normalizing `p,q,h` to their dyadic intervals, all derivatives of

\[
e(Nh/(pq))
\]

are `O_j(1)`.  It belongs to the existing Route125 smooth separation class and introduces no polynomial loss.

If `p\nmid N`, then `0<|h|<p` and the finite-field weight

\[
K_{p,N,h}(x)=e_p(-Nh/x)
\]

is a bounded-conductor nonexceptional rational additive trace function.  It has a pole at `x=0`, so it is not an exceptional weight of the Fouvry--Kowalski--Michel form `chi(x) psi(x)` with a linear additive character in `x`.

If `p|N`, the weight degenerates to the constant function.  Since `P>N^{1/2}`, at most one prime `p\asymp P` can divide `N`; its complete contribution to (452.1) is at most `Q(log N)^{O(1)}`, negligible relative to `N`.

Thus the reciprocity transformation is literal for the whole packet after one harmless exceptional prime.

---

## 3. Positive but insufficient published input: Fouvry--Kowalski--Michel

The primary TeX of Fouvry--Kowalski--Michel, *Algebraic trace functions over the primes* (arXiv:1211.6043), was independently read.  Their theorem labelled `moebiussumthm` gives, for a nonexceptional trace weight `K` modulo a prime `p`, a smooth compactly-supported `V`, and any `eta<1/24`,

\[
\sum_n\mu(n)K(n)V(n/X)
\ll
Q_V X(1+p/X)^{1/6}p^{-\eta},
\tag{452.8}
\]

where `Q_V` is the smoothness/Sobolev parameter of `V`.  For the Route125 weights after (452.7), `Q_V=N^{o(1)}` and in fact is bounded at fixed derivative order.

Take `X=Q` and modulus `p\asymp P`.  Since `P>Q`, (452.8), with `eta` arbitrarily close to `1/24`, yields for each fixed `p,h`

\[
\boxed{
\sum_{q\asymp Q}\mu(q)V_{p,h}(q/Q)e_p(-Nh\bar q)
\ll N^{o(1)}Q^{5/6}P^{1/8}.
}
\tag{452.9}
\]

The source length is fully legal: in the desired strip

\[
Q=P^{1/(2\beta)},
\qquad 6/7<1/(2\beta)<8/9,
\]

well above the `p^{3/4+epsilon}` scale where the FKM power-saving theorem is nontrivial.

So G452 does obtain a genuine published **signed-`q` power saving** after reciprocity.

However, it is not enough.  Summing the prime variable trivially and restoring the `H` frequencies cancels `H^{-1}`, giving

\[
\boxed{
\mathcal U
\ll N^{o(1)}Q^{5/6}P^{9/8}.
}
\tag{452.10}
\]

In `N`-exponents this is

\[
\frac5{12}+\frac{9\beta}{8}.
\]

At the old wall `beta=9/16`, this is

\[
\frac{403}{384}>1,
\]

and at `beta=7/12` it is

\[
\frac{103}{96}>1.
\]

Therefore FKM alone proves **no part** of `9/16<beta<7/12` for the full U1 packet.

The q-saving in (452.9), expressed as an `H`-power relative to trivial q summation, is

\[
\boxed{
\theta_{\rm FKM}(\beta)
=\frac{2-3\beta}{12(2\beta-1)}.
}
\tag{452.11}
\]

It decreases from `5/24` at `beta=9/16` to `1/8` at `beta=7/12`.

A useful calibration follows: if one had a **joint theorem** which retained the full Irving Type-II saving and, without additional loss, also retained the FKM Möbius-q gain, then comparing (452.11) with (452.5) gives

\[
\theta_{\rm FKM}>\theta_{\rm req}
\iff
\beta<11/19.
\]

At `beta=11/19` both exponents equal `5/36`.  Thus the natural “Irving times FKM” benchmark would extend the residual-free atom to

\[
9/16<\beta<11/19,
\]

but **this multiplication of gains is not a theorem**.  It is only a quantitative target showing how much of the desired joint mechanism is already visible in separate published inputs.

At the hostile top, FKM supplies at most `H^{-1/8}`, while the exact requirement is `H^{-1/6}`; even a lossless combination of those two existing strengths would still not close the entire strip.

---

## 4. Why Irving and FKM cannot simply be stacked

The obstruction is structural, not just an exponent mismatch.

Irving obtains his stronger prime-side estimate by replacing the prime sum by a von Mangoldt sum and applying Vaughan.  A Type-II prime variable is then factorized as

\[
n=\ell m,
\qquad LM\asymp P.
\]

If reciprocity is applied **after** this factorization, the modulus on the trace-function side is `n=lm`, a varying composite number.  FKM's theorem (452.8) is a theorem for a fixed **prime modulus**.  It is no longer a literal attachment.

Conversely, if reciprocity is applied **before** Vaughan, then `p` remains prime and FKM is literal, but its theorem controls only the q-sum.  Restoring the prime family without Irving costs the full `P`, leading to (452.10).

Thus the two methods act on opposite sides of a decomposition boundary:

\[
\boxed{
\text{Irving keeps prime-side bilinear structure but absolute-values q;}
}
\]

\[
\boxed{
\text{FKM keeps Möbius-q cancellation but requires the prime p to remain the modulus.}
}
\]

A new theorem must genuinely couple these mechanisms; there is no justified interpolation or multiplication of their savings.

---

## 5. Multiplicative-character completion also exposes a critical wall

For prime `p` and `p\nmid Nh`, multiplicative Fourier inversion gives exactly

\[
\boxed{
 e_p(-Nh\bar q)
 =\frac1{p-1}
 \sum_{\chi\bmod p}
 \tau_p(\chi)\overline{\chi(-Nh)}\chi(q),
}
\tag{452.12}
\]

with the convention

\[
\tau_p(\chi)=\sum_{x\bmod p}\chi(x)e_p(x).
\]

After the legal Route125 smooth tensor separation, (452.1) therefore becomes schematically

\[
\boxed{
\frac1H\sum_{p\asymp P}
\frac{\log p}{p-1}
\sum_{\chi\bmod p}
\tau_p(\chi)\bar\chi(-N)
H_{\bar\chi}M_\chi,
}
\tag{452.13}
\]

where

\[
H_\chi=\sum_{h\asymp H}c_h\chi(h),
\qquad
M_\chi=\sum_{q\asymp Q}\mu(q)V(q/Q)\chi(q).
\]

The principal character is harmless: `tau(chi_0)=-1` and the smooth Möbius sum `M_{chi_0}` has arbitrary-log cancellation by the standard zero-free-region/PNT machinery.

For nonprincipal characters, separate multiplicative large-sieve second moments give only

\[
\sum_{p\asymp P}\sum_{\chi\bmod p}|H_\chi|^2
\ll N^{o(1)}P^2H,
\]

\[
\sum_{p\asymp P}\sum_{\chi\bmod p}|M_\chi|^2
\ll N^{o(1)}P^2Q.
\]

Since `|tau_p(chi)|=P^{1/2+o(1)}` and `(p-1)^{-1}=P^{-1+o(1)}`, Cauchy gives

\[
\boxed{
\mathcal U\ll N^{o(1)}PQ
=N^{1+o(1)}H.
}
\tag{452.14}
\]

This is worse than the target by the full factor `H`.  In particular, character completion followed by separate second moments destroys the Irving saving instead of augmenting it.

The same diagnosis applies to ordinary separate Hölder/fourth-moment refinements unless they preserve a genuinely joint correlation between the Gauss phase, the short `h` polynomial, and the Möbius `q` polynomial.  Equation (452.13) is therefore a second, equivalent theorem interface, but it is not the weakest quantitative target: (452.3) asks for only a fractional `H`-saving on top of already-known Irving strength.

---

## 6. Current spectral / complete-Kloosterman literature does not literally attach

A current literature scan through 2026-08-30 included recent bilinear complete-Kloosterman advances, in particular Alexandru Pascadi's 2026 *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*.  These results give strong fixed-modulus complete-Kloosterman bilinear estimates, including savings for composite moduli near square-root variable lengths.

They do not directly estimate (452.1) or (452.3).  Completing the short reciprocal `q`-sum after Vaughan creates a full dual coefficient array depending on the varying composite modulus `lm`; one no longer has a common coefficient sequence across the modulus family.  This is the same completion obstruction already visible in the hostile-certified Route125/G273 spectral audit.  Applying a fixed-modulus complete theorem modulus-by-modulus and then restoring `q,h` does not supply the signed varying-modulus gain (452.3).

The 2025/2026 Banks--Shparlinski work on multiple Möbius sums was also checked at the theorem-description level.  It gives broad Möbius cancellation for additive equations but explicitly notes that binary analogues remain out of reach; no literal theorem for the reciprocal varying-modulus packet (452.1) was found.

Accordingly G452 records **no legal existing signed `q x h` theorem attachment**, not an impossibility theorem for future spectral/dispersion methods.

---

## 7. Weakest useful new theorem, stated parent-safely

The most economical target is not a global Goldbach estimate and not even a theorem for all U1 fibers.  It is the following local Type-II statement.

### G452 signed Type-II target

Let

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q,
\qquad 9/16+\delta\le\beta\le7/12-\delta.
\]

For every Route125-admissible smooth tensor block, every Vaughan Type-II cell

\[
P^{1/2}\le L\le P^{2/3},\quad LM\asymp P,
\]

and divisor-bounded coefficient sequences `alpha_l,beta_m`, prove at one fixed even `N`

\[
\frac1H\left|
\sum_{q\asymp Q}\mu(q)
\sum_{h\asymp H}c_h
\sum_{\ell\asymp L}\alpha_\ell
\sum_{m\asymp M}\beta_m
 e_q(Nh\overline{\ell m})
\right|
\]

\[
\boxed{
\ll N^{o(1)}H^{-\theta}
\left(
Q^{5/4}P^{1/2}L^{1/4}
+QP L^{-1/4}
\right)
}
\tag{452.15}
\]

for some fixed `theta>0`, without averaging `N` and without replacing `mu(q)` by absolute values.

Then:

- any `theta>0` proves a genuinely new residual-free U1 substrip beyond `9/16`;
- `theta=1/12+epsilon` reaches past `4/7`;
- `theta=1/8+epsilon` reaches past `15/26`;
- `theta=1/6+epsilon` deletes the whole residual-free interval through `7/12`.

This theorem may arise from dispersion in `q`, additive reciprocity plus a composite-modulus Möbius-trace theorem, a joint `(q,h)` Kuznetsov/large sieve, or a hybrid character moment retaining the Gauss phase.  What is essential is that the theorem operate **before** the two destructive moves

\[
\sum_q\mu(q)(\cdots)\to\sum_q|\cdots|
\]

and

\[
H^{-1}\sum_h(\cdots)\to H^{-1}H\max_h|\cdots|.
\]

A theorem that only improves one fixed `h`, or only gives a q-local bound after absolute-value prime restoration, is not enough.

---

## 8. Classification

### Proved / literature-dependent positive statements

1. The signed residual-free packet can be retained in the form (452.1) with fixed `N` and `H=P/Q`.
2. Additive reciprocity gives (452.7), with a uniformly harmless smooth Archimedean factor.
3. FKM's published Möbius-trace theorem applies literally to the resulting q-sum for every nonexceptional `p\nmid N`, yielding (452.9).
4. The exceptional `p|N` layer is negligible.
5. Character expansion (452.12) is exact; standard separate large-sieve moments give only the critical/worse bound (452.14).
6. The exact weakest common `H^{-theta}` gain needed on the Irving Type-II pair is (452.5), with boundary (452.6).

### Open

No published theorem located in this audit legally combines the Irving prime-side Type-II saving with enough of the Möbius-q / material-h cancellation to prove any fixed interval above `beta=9/16`.

### Do not promote

- Do **not** multiply Irving and FKM savings as if independent.
- Do **not** average over the fixed Goldbach target `N`.
- Do **not** perform primitive numerator descent before a joint `q x h` theorem unless its interaction with `h` is explicitly preserved.
- Do **not** cite fixed-modulus complete-Kloosterman bilinear theorems as estimates for (452.15) without resolving the modulus-dependent completion array.

## Goldbach status

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
