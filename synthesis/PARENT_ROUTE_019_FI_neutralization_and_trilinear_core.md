# Parent Route 019 — FI neutralization identity and the exact trilinear parity core

Date: 2026-08-28

Status: **[proved algebraic interface + literature comparison]**. This note explains why the Route006 outer Möbius sign does not automatically supply the inner Möbius cancellation used by the Friedlander--Iwaniec asymptotic sieve. It also records the exact `Lambda*mu` trilinear rewrite. No new cancellation theorem is proved.

## 1. Start from the exact Route011 physical block

After the already-controlled noncoprime/bookkeeping errors,
\[
P_H=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{H\le k<2H\\dk<N}}
\mu^2(dk)\Lambda(N-dk).
\tag{1}
\]

For all positive integers `d,k`,
\[
\boxed{
\mu(k)\mu(dk)=\mu(d)\mu^2(dk).
}
\tag{2}
\]
Indeed, if `dk` is not squarefree both sides vanish; if it is squarefree then `(d,k)=1` and multiplicativity gives the identity.

Therefore (1) is exactly
\[
\boxed{
P_H=-\sum_{\alpha<d<N/H}\log d
\sum_{\substack{H\le k<2H\\dk<N}}
\mu(k)\mu(dk)\Lambda(N-dk).
}
\tag{3}
\]
No approximation or conjecture is used here.

## 2. Comparison with the Friedlander--Iwaniec bilinear axiom

For a generic sifted sequence `a_r`, Friedlander--Iwaniec's asymptotic sieve assumes a bilinear estimate of the form
\[
\sum_m\left|
\sum_{N_0<n\le2N_0}
\gamma(n)\mu(mn)a_{mn}
\right|
\ll A(x)(\log x)^{-2},
\tag{FI-B}
\]
through the relevant central range, with their specific coefficient
\[
\gamma(n,C)=\sum_{c\mid n,\ c\le C}\mu(c).
\]
The primary text explicitly states that the source of cancellation in (B) is the sign change of `mu(mn)` in the inner sum. It then warns that the Möbius factor occurring inside `gamma(n,C)` must be much smaller than the inner variable so that it does not **completely neutralize** `mu(n)`.

For the reflected Goldbach sequence one would take schematically
\[
a_r=\Lambda(N-r).
\]
Equation (3) superficially resembles `(FI-B)` with the dyadic variable `n=k`, outer variable `m=d`, and
\[
\gamma(k)=\mu(k).
\]
But this is exactly the extreme neutralizing choice:
\[
\boxed{
\gamma(k)\mu(dk)
=\mu(k)\mu(dk)
=\mu(d)\mu^2(dk).
}
\tag{4}
\]
Thus the `k`-component of the inner Möbius phase is not available for FI-style cancellation at all. The entire parity sign is transferred back to the high divisor `d`.

This is the algebraic content of Route006's earlier warning that its outer `mu(k)` is not a free random phase, now matched directly to the mechanism emphasized in the FI primary text.

Consequently, invoking the FI philosophy does not by itself prove a Route006 block estimate: one would need a new bilinear theorem for the specific neutralized coefficient (3), or a different decomposition that retains a non-neutralized inner Möbius phase while still reconstructing the exact block.

## 3. Exact Lambda*mu rewrite

The Dirichlet-convolution identity
\[
\boxed{
(\Lambda*\mu)(d)=-\mu(d)\log d
}
\tag{5}
\]
holds for every positive integer `d`. Substituting it into (1),
\[
P_H=
\sum_{\substack{H\le k<2H}}
\sum_{ab>\alpha}
\Lambda(a)\mu(b)\mu^2(abk)
\Lambda(N-abk),
\tag{6}
\]
with the implicit positivity restriction `abk<N`.

On the `mu^2(abk)` support, any nonzero `Lambda(a)` forces `a` to be a prime (a higher prime power would make `abk` nonsquarefree). Hence
\[
\boxed{
P_H=
\sum_{\substack{H\le k<2H}}
\sum_{pb>\alpha}
(\log p)\mu(b)\mu^2(pbk)
\Lambda(N-pbk),
}
\tag{7}
\]
again with `pbk<N`.

So the exact parity core has two prime weights (`p` and the reflected prime `N-pbk`) and one remaining Möbius variable `b`, averaged also over the squarefree complementary variable `k`.

## 4. The parity ladder is unchanged

Equation (7) does not create a favorable sign theorem:

- `b=1` corresponds to prime `d=p` and is positive;
- `b=r` prime corresponds to semiprime `d=pr` and is negative;
- `Omega(b)=2` gives the next positive layer;
- signs continue to alternate with the parity of `Omega(b)`.

For semiprime `d=pr`, the two possible prime choices in `(Lambda*mu)(d)` give
\[
-(\log p)-(\log r)=-\log(pr),
\]
so the dangerous semiprime coefficient is reconstructed exactly, not diluted.

Route018 further shows that for every fixed `0<eta<1/2` there are actual prime-reflected terms for which the corresponding `m=kpr` has only one divisor `k` in its dyadic shell. Hence neither the divisor lattice nor the `Lambda*mu` expansion supplies an automatic same-`m` cancellation.

## 5. Strength comparison with FI-B

The Route006 target is not literally the FI axiom:

1. FI-B takes an `L^1` norm in the outer variable, while Route006 ultimately needs one signed scalar, so FI-B is stronger in that respect.
2. FI uses the special truncated-divisor coefficient `gamma(n,C)`, whereas Route006 has the fully neutralizing `gamma(k)=mu(k)` in the representation (3).
3. The reflected target `a_r=Lambda(N-r)` is fixed-target and target-dependent; verifying a FI-strength bilinear axiom for it would itself be a parity-breaking theorem of essentially the desired kind.

Thus Route019 does **not** claim logical equivalence between FI-B and the Route006 block. The rigorous conclusion is narrower: the obvious identification of Route006's outer Möbius with the FI source of cancellation fails exactly because it neutralizes the inner Möbius phase.

## 6. Revised analytic target

Any successful continuation of this route must establish cancellation **between different products `m`**, not merely between divisor decompositions of one `m`. Equivalent useful formulations include:

- a fixed-target signed estimate for (3);
- a trilinear/quadrilinear estimate for (7) retaining the `mu(b)` sign;
- a dispersion theorem that treats the rough-semiprime `b`-prime layer together with adjacent parity layers instead of bounding them separately.

Known unsigned prime-pair upper bounds or one-sided deletion of favorable layers are insufficient at the Route007/014 witness scale.

## 7. Classification

- identity (2): **exact**;
- FI-like form (3): **exact**;
- Route006 outer `mu(k)` preserves FI inner Möbius randomness: **false; it exactly neutralizes the k-parity**;
- `(Lambda*mu)` form (7): **exact**;
- extra prime variable breaks parity automatically: **false**;
- FI asymptotic-sieve axiom already verified for the reflected Goldbach sequence: **false/open**;
- new fixed-target signed bilinear/trilinear estimate still required: **open**;
- Goldbach conjecture: **open**.
