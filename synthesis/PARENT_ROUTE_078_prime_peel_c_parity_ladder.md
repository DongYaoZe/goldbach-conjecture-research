# Parent Route 078 — prime-divisor peel exposes an exact `c`-parity ladder

Date: 2026-08-29

Status: **exact structural synthesis of G126/G131/G137/G138/G145; G146 cross-band audit pending. Prime-only `c` boxes are favorable; the negative endpoint is `c=1`, followed by even-parity composite `c`. No Goldbach closure.**

## 1. Exact peeled packet

After the G126 identity
\[
\mu(r)\log r=-(\mu*\Lambda)(r)
\]
and the exact prime-divisor normalization, a canonical least-prime block has the form
\[
\boxed{
-\sum_{p,c,d}
\omega_p\,
\mu(c)\,
\frac{\Lambda(d)}{\log(cd)}
\Xi(p,c,d)
\Lambda(N-pcd),
}
\tag{1.1}
\]
where

- `p` is the selected least prime;
- `P^-(c)>p` on the canonical rough quotient;
- `d` is prime on the `Lambda(d)` support, with the exact squarefree/coprimality selectors retained;
- `omega_p=1` for the canonical centered packet (an extra `log p` may be used only as a stress weight/local derivative factor in other representations).

All displayed factors except `-mu(c)` are nonnegative after the reflected Vaughan pieces are recombined to `Lambda(N-pcd)`.

Therefore the peeled sign is exactly
\[
\boxed{\operatorname{sgn}= -\mu(c).}
\tag{1.2}
\]

## 2. Exact parity ladder

On squarefree support:

| `Omega(c)` | `mu(c)` | peeled sign | interpretation |
|---:|---:|---:|---|
| 0 (`c=1`) | `+1` | negative | minimal quotient-prime / semiprime complement `pd` |
| 1 | `-1` | positive | prime-only `c`; complement `pcd` has three selected prime factors |
| 2 | `+1` | negative | first adverse composite-`c` layer |
| 3 | `-1` | positive | favorable next layer |
| 4 | `+1` | negative | adverse |
| ... | ... | alternating | original Möbius parity transferred to `c` |

This is not a new source of cancellation. Summing over all prime divisors `d` recombines exactly to the original rough Möbius weight:
\[
\sum_{cd=r}\mu(c)\Lambda(d)
=-\mu(r)\log r.
\tag{2.1}
\]
The prime peel redistributes parity into an alternating hierarchy indexed by `Omega(c)`.

## 3. The `c=1` endpoint is the minimal negative semiprime survivor

When `c=1`, equation (1.1) becomes, schematically,
\[
-\sum_{p,d}\omega_p\Lambda(N-pd),
\]
with `p,d` prime and the exact least-prime ordering. This is precisely the quotient-prime semiprime sector isolated in Routes069/073/076 and G137/G138.

It cannot be declared a small error. G138 proves unconditionally that a fixed box around
\[
p\asymp N^{1/6},\qquad d\asymp N^{5/6}
\]
has negative mass at least `cN/log N` for some targets at every large scale, and after a small-primorial target restriction the negative constant is unbounded. Thus any successful use of the peel must retain positive `c`-odd layers or other Route006 positive states in the same coarse theorem.

## 4. Prime-only `c` is favorable and locally easy

Suppose `c` lies in a fixed exponent box with
\[
P^-(c)>p,
\qquad c<p^2
\]
(up to fixed dyadic endpoint shrinkage). Then `c>1` cannot be composite, hence `c` is prime and
\[
\mu(c)=-1.
\]
The peeled packet is nonnegative.

G145 independently audits the G132 example
\[
p\asymp N^{1/10},
\qquad c\asymp N^{3/20},
\qquad d\asymp N^{3/4}.
\]
After recombining the reflected Vaughan pieces, fixing `p,c` leaves two prime linear forms in the long variable `d`:
\[
d,\qquad N-pcd.
\]
A classical dimension-two Selberg upper sieve gives the fixed-box bound
\[
\mathcal T_{\mathcal B}^{(1)}
\ll
\mathfrak S(N)\frac N{\log^3N}
+N^{7/20}\log^{O(1)}N
=o(N/\log N).
\tag{4.1}
\]
Even an additional `log p` stress weight remains `o(N/log N)`.

For a lower-bound argument the stronger point is simply the sign: these odd-`Omega(c)` blocks are favorable and do not need to be paid as negative errors.

G132's phase-blind `L^2 x L^2` endpoint at `N/log N` remains a valid warning about that **method**, but is not a local arithmetic obstruction.

## 5. First adverse composite layer

The next negative layer has
\[
\Omega(c)=2,
\qquad c=\ell_1\ell_2,
\qquad p<\ell_1<\ell_2.
\]
Such a `c` requires scale at least roughly `p^2`. The peeled complement contains
\[
p\ell_1\ell_2 d,
\]
with reflected prime `N-p\ell_1\ell_2d`.

This layer is genuinely different from the prime-only block:

- its sign is adverse;
- a positive upper sieve may estimate its magnitude but need not fit Route010 uniformly after summing the factor scales;
- summing it independently risks the same main-term problem exposed by Route076;
- exact Buchstab recombination with the adjacent odd `Omega(c)` layers may restore part of the original Möbius cancellation, but only if done before absolute values.

G146 is tasked with determining whether a nontrivial finite range of `c`-layers can be recombined into a shorter/signed coefficient without simply undoing the entire prime peel.

## 6. Fixed exponent boxes versus global factor-scale accumulation

G145's fixed-box gain must not be multiplied by a crude `O((log N)^2)` count of dyadic `p,c` boxes. In a broad prime-only region the upper-sieve structure behaves schematically like
\[
\frac N{\log N}
\sum_p\frac1p
\sum_c\frac1c,
\tag{6.1}
\]
so harmonic mass across factor scales can return to the parent `N/log N` scale (and carry target local factors).

For a lower bound, positivity of the odd `c` layers avoids this issue; for an asymptotic or two-sided estimate, aggregation remains nontrivial.

## 7. Revised Route070 target

The pre-Cauchy target should therefore not ask for a uniform estimate over all `c`. The structurally minimal adverse packet is
\[
\boxed{
\text{`c=1` endpoint}
\quad+\quad
\text{even-`Omega(c)` rough composite layers},
}
\tag{7.1}
\]
with neighboring odd layers retained when needed for main cancellation.

A useful theorem must either

1. prove a one-sided lower bound for a coarse union of adjacent `c`-parity layers, or
2. give an explicit main + error formula in which negative even-layer mains cancel against positive odd-layer / smooth-core mains before Cauchy.

The `c=1` endpoint cannot be removed by a shell-only smallness theorem, by Route076. The prime-only `c` layer is not an obstruction, by G145. The open frontier begins with their **coupling** and the next even-parity composite layer.

Goldbach remains open.
