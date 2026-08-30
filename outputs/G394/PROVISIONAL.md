# G394 PROVISIONAL — blind nonprimitive direct-FS descent audit

Date: 2026-08-30
Status: **blind provisional derivation, frozen before reading G383/G388/G389. Goldbach OPEN.**

## 1. Inputs independently read

Before this file was frozen I read only:

- `tasks/G394.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- `synthesis/PARENT_ROUTE_153_certified_direct_FS_Lemma24_signed_residual.md`;
- the cached primary PDF Fouvry--Shparlinski, *A ternary quadratic form over primes* (2011), SHA-256 `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`, in particular Lemmas 2.3--2.4 and Corollary 2.6.

I did **not** read G383/G388/G389 RESULT/TRACE before freezing this provisional derivation.

## 2. Exact phase descent

At the primitive-squarefree Route153 root write

\[
Q=N^{1/2},\qquad M=PR=N^\beta,\qquad P=N^\tau,\qquad R=N^{\beta-\tau}.
\]

The Route125 nonzero phase is

\[
e_q(Nj\,\overline{pr}),\qquad (pr,q)=1.
\]

Set

\[
d=(Nj,q),\qquad q'=q/d,\qquad a'=Nj/d.
\]

Then `(a',q')=1`. If `x=pr`, an inverse modulo `q` reduces to an inverse modulo `q'`, hence exactly

\[
\boxed{
e_q(Nj\,\bar x_q)=e_{q'}(a'\,\bar x_{q'}) .
}
\]

No averaging over the fixed Goldbach target `N` is introduced.

For fixed material frequency `j`, the condition `(Nj,q)=d` can be reorganized by divisors `d|Nj` as `q=dq'`, with `(Nj/d,q')=1`; all original squarefree/coprimality restrictions may be retained or discarded when taking an upper bound. Uniformly for polynomial-size `j`,

\[
\tau(Nj)=N^{o(1)},
\]

so the divisor-family restoration is subpower.

## 3. Material-frequency restoration

At `Q=N^{1/2}` the Route125 Poisson prefactor and material-frequency length are

\[
\frac{N}{QM}=N^{1/2-\beta},
\qquad
H\asymp\frac{QM}{N}=N^{\beta-1/2}.
\]

Thus at power scale

\[
\boxed{(N/(QM))\,H\asymp1.}
\]

After applying a modulus-average estimate separately for each `j` and divisor `d|Nj`, summing all material nonzero frequencies therefore only restores `N^{o(1)}` beyond the source bound. The smooth large-frequency tail remains rapidly negligible by Route125 Poisson decay.

## 4. Descended direct-FS bounds improve with d

Write

\[
d=N^\lambda,\qquad Q'=Q/d=N^{1/2-\lambda}.
\]

As long as `P,R<=Q'`, Lemma 2.4 + Lemma 2.3 gives the same two averaged branches as Route153 with `Q` replaced by `Q'`:

\[
Q'^{5/4}P^{1/2}R^{3/4}+Q'PR^{3/4},
\]
\[
Q'^{5/4}P^{3/4}R^{1/2}+Q'P^{3/4}R.
\]

Their powers of `N` are

\[
E_{3,1}(\lambda)=\frac58-\frac54\lambda+\frac34\beta-\frac14\tau,
\]
\[
E_{3,2}(\lambda)=\frac12-\lambda+\frac34\beta+\frac14\tau,
\]
\[
E_{2,1}(\lambda)=\frac58-\frac54\lambda+\frac12\beta+\frac14\tau,
\]
\[
E_{2,2}(\lambda)=\frac12-\lambda+\beta-\frac14\tau.
\]

Every exponent is strictly decreasing in `lambda`. Therefore every fixed-margin primitive Route153 cell remains power-saving after descent for as long as the source length hypotheses remain valid.

## 5. Large-d sectors are trivial before any source-length failure

Put

\[
h=\beta-\frac12>0.
\]

For fixed `j,d`, absolute summation of the descended modulus family and the `p,r` variables gives

\[
\sum_{q'\asymp Q/d}\sum_{p\asymp P}\sum_{r\asymp R}|\kappa(r)|
\ll N^{o(1)}\frac Qd PR
=N^{o(1)}\frac{QM}{d}.
\]

After material-frequency/prefactor cancellation, this has exponent

\[
E_{\rm triv}(\lambda)=\frac12+\beta-\lambda=1+h-\lambda.
\]

Hence every fixed-margin sector

\[
\boxed{\lambda>h}
\]

is already power-saving trivially.

Now rewrite the two Route153 windows using `beta=1/2+h`:

\[
3h<\tau<\frac12-3h,
\]
or
\[
4h<\tau<\frac12-2h.
\]

Thus throughout their union one always has

\[
\boxed{\tau>3h,\qquad \tau<\frac12-2h.}
\]

The residual length `R=N^{beta-tau}` first exceeds `q'` only when

\[
\lambda>\lambda_R:=\frac12-(\beta-\tau)=\tau-h.
\]

But `tau>3h` implies

\[
\lambda_R>2h>h.
\]

Similarly `P>q'` first occurs at

\[
\lambda>\lambda_P:=\frac12-\tau,
\]

and `tau<1/2-2h` implies

\[
\lambda_P>2h>h.
\]

Therefore **both source-length failures occur strictly inside a sector already disposed of by trivial summation.** Equivalently, in the only nontrivial descent range `lambda<=h`,

\[
P,R<Q'
\]

with fixed power margin inherited from the Route153 cell.

### Provisional conclusion on periodization

The nominal transition `R>q', P<q'` does **not** need a periodized pointwise-FS argument for Route153. It occurs only after trivial large-`d` saving has already taken over.

If one nevertheless periodizes a hypothetical long residual, Lemma 2.4 is pointwise in `q` and accepts an arbitrary finite complex sequence `beta_m`; hence a sequence constructed separately for one `q'` (and one separately treated period/block) is legal **for that invocation**, provided it remains independent of the outer variable `ell`. However Corollary 2.6 is literally formulated with one parameter sequence across the `q`-average. A `q'`-dependent periodized coefficient should therefore not be inserted into Corollary 2.6 verbatim; one would have to return to the pointwise Lemma 2.4 and redo the Lemma-2.3/Hölder average with a uniform sup-norm bound. This issue is moot for the actual Route153 descent because the long-residual sector is already trivial.

## 6. Exact benchmark beta=10/19, tau=1/4

Take

\[
\beta=\frac{10}{19},\qquad \tau=\frac14.
\]

Then

\[
h=\beta-\frac12=\frac1{38},
\qquad
R=N^{\beta-\tau}=N^{21/76},
\qquad
H=N^{1/38},
\]

and the Poisson prefactor is `N^{-1/38}`.

The primitive direct-FS exponents are

\[
E_{3,1}(0)=E_{3,2}(0)=\frac{291}{304}<1,
\]
\[
E_{2,1}(0)=\frac{289}{304},
\qquad
E_{2,2}(0)=\frac{293}{304}.
\]

At the exact trivial-onset scale `lambda=h=1/38`, the third-branch exponents improve to

\[
E_{3,1}(h)=\frac{281}{304},
\qquad
E_{3,2}(h)=\frac{283}{304},
\]

and the second-branch exponents to

\[
E_{2,1}(h)=\frac{279}{304},
\qquad
E_{2,2}(h)=\frac{285}{304}=\frac{15}{16}.
\]

At this same transition

\[
q'=N^{1/2-h}=N^{9/19}=N^{36/76},
\]

so the source-length margins are

\[
36/76-21/76=15/76\quad\text{for }R,
\]
\[
36/76-19/76=17/76\quad\text{for }P.
\]

By contrast, the nominal length-failure thresholds are

\[
\lambda_R=\frac{17}{76},
\qquad
\lambda_P=\frac14=\frac{19}{76},
\]

whereas trivial power saving begins already at

\[
\boxed{\lambda>\frac1{38}=\frac2{76}.}
\]

Thus the purported `R>q',P<q'` transition is separated from the actual analytic/trivial handoff by a huge fixed-power gap.

## 7. Provisional verdict

**Proved from Route125 algebra + primary FS interface, modulo the already-certified Route153 primitive weight reduction:** nonprimitive descent does not open a new direct-FS collar. Split by `d=N^lambda`: direct FS handles `lambda<=beta-1/2` (indeed its exponents improve with descent), while crude summation handles `lambda>beta-1/2` by fixed margin. Every potential `P` or `R` overlength occurs only in the latter sector. Fixed `N`, the full material-frequency family, and divisor restoration cost no target average and only `N^{o(1)}` beyond the displayed powers.

This remains a component statement, not a whole-modulus-anatomy or Goldbach proof.

**Goldbach remains OPEN.**
