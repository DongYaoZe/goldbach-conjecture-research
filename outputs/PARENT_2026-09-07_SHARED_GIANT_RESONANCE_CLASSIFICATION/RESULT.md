# U65 — exact classification of shared-giant resonance

Date: 2026-09-07. Status: **proved classification on the centered physical sector; its principal block remains a separate ledger item**.

Let the two physical moduli share the same giant prime,
\[
q_1=r_1\pi,qquad q_2=r_2\pi,qquad r_1=ga,\quad r_2=gb,\quad (a,b)=1,
\]
with (r_i\asymp R=H^2), (\pi\asymp G), and assume (\pi\nmid N), as in the giant-prime-centered packet. The A016 numerator is
\[
A_N=N\bigl(bh_1-ah_2\bigr).
\]

Then every shared-giant active resonance
\[
[q_1,q_2]\mid A_N
\]
is exactly proportional:
\[
\boxed{bh_1=ah_2.}
\tag{U65.1}
\]
Indeed, the giant-prime part of the resonance forces (\pi\mid bh_1-ah_2), while
\[
|bh_1-ah_2|\ll (R/g)H/g^0=RH/g\ll G\asymp\pi
\]
throughout (\beta<7/12), since (G/(RH)=N^{3-5\beta+o(1)}\to\infty). Hence the difference is zero; the residual part of the resonance is then automatic.

Writing (h_1=ak), (h_2=bk), the complete resonance family is therefore
\[
\boxed{r_1=as,\quad r_2=bs,\quad h_1=ak,\quad h_2=bk,}
\tag{U65.2}
\]
with ((a,b)=1), and with the squarefree physical support forcing ((s,ab)=1). For (Omega(r_i)=7), one has
\[
\Omega(a)=\Omega(b),qquad \mu(r_1)\mu(r_2)=+1.
\tag{U65.3}
\]
Thus the shared-giant resonance has no residual Möbius sign cancellation. Its reciprocal kernel is the principal length-(P) sum because (A_N=0). It must be handled by the already separate shared-giant/principal ledger; it is not part of the U62 distinct-giant deletion.

This completes the resonance classification relevant to U1:

- distinct giants: no active resonance (U62);
- shared giant: exactly the proportional fibers (U65.2).

Goldbach remains **OPEN**.

## 1. Scale inequality

With (H=N^{\beta-1/2}), (R=H^2), and (G=N^{3/2-2\beta}),
\[
\frac{G}{RH}=N^{3-5\beta}.
\tag{U65.4}
\]
Since (\beta<7/12), this exponent is at least (1/12). Therefore (RH=o(G)), uniformly on every compact substrip and eventually on the full open strip.

## 2. Resonance implication

For shared (pi),
\[
[q_1,q_2]=\pi [r_1,r_2]=\pi gab,
\]
and
\[
A_N=N\left(\frac{[q_1,q_2]}{q_1}h_1-
\frac{[q_1,q_2]}{q_2}h_2\right)
=N(bh_1-ah_2).
\]
If ([q_1,q_2]\mid A_N), then (\pi\mid N(bh_1-ah_2)). Since (\pi\nmid N), (\pi\mid(bh_1-ah_2)). The active ranges imply
\[
|bh_1-ah_2|\ll (a+b)H\ll RH/g<G
\]
for large (N), so the only divisible value is zero. Once (bh_1-ah_2=0), (A_N=0), and the residual factor (gab) divides (A_N) automatically.

## 3. Primitive parametrization and sign

From (bh_1=ah_2) and ((a,b)=1), there is an integer (k) with (h_1=ak), (h_2=bk). The residual relation (r_1=as,r_2=bs) is the definition of (g=(r_1,r_2)). Squarefree support gives ((a,b)=(s,ab)=1). If (Omega(r_i)=7), then
\[
\Omega(a)+\Omega(s)=\Omega(b)+\Omega(s)=7,
\]
so (Omega(a)=Omega(b)), and both residual Mobius factors have product (+1).

## 4. Scope

U65 is an exact classification of the raw A016 resonance condition in the shared-giant sector under the physical exclusions. It does not claim that the proportional principal block survives the exact giant-prime centering; rather, it identifies the only block that the centering ledger must remove or estimate. No new estimate for that block is asserted here.

## 5. Status table

| item | status |
|---|---|
| shared-giant resonance implies (bh_1=ah_2) | **proved** |
| converse proportional fibers are resonant | **proved** |
| (Omega=7) Mobius pair sign is (+1) | **proved** |
| no other shared-giant resonance | **proved** |
| proportional principal block deletion by existing centering | **inherited ledger; not reproved here** |
| nonresonant aggregate covariance | **OPEN** |
| binary Goldbach | **OPEN** |
