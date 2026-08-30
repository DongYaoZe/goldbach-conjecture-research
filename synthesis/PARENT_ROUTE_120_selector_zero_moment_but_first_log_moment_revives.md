# Parent Route 120 — selector reciprocal zero moment cancels, but the first logarithmic moment revives

Date: 2026-08-30
Status: **source-certified by independent G246; redundant hostile audit G251 remains desirable before labeling HOSTILE-CERTIFIED.** G246 rederived the zero-free/Mertens inputs, the first derivative, the Mellin scaling profile, and the exact divisor-localization no-go independently. Goldbach remains open.

Route118 defines
\[
c_R=b_R*h_R,
\qquad
b_R(s)=\mu(s)1_{s\le R},
\qquad
h_R(h)=1_{P^+(h)\le R},
\]
with
\[
R=\exp((\log\log(3N))^3).
\]
Its Dirichlet series factors exactly, for `Re z>1` and by finite-product continuation near `z=1`, as
\[
\boxed{
C_R(z):=\sum_{q\ge1}\frac{c_R(q)}{q^z}
=M_R(z)H_R(z),
}
\tag{120.1}
\]
where
\[
M_R(z)=\sum_{s\le R}\frac{\mu(s)}{s^z},
\qquad
H_R(z)=\prod_{p\le R}(1-p^{-z})^{-1}.
\tag{120.2}
\]

## 1. Reciprocal zero moment
The same zero-free Perron argument already hostile-audited in G106/G227 gives, for every fixed `A`,
\[
M_R(1)=\sum_{s\le R}\frac{\mu(s)}s
\ll (\log R)^C e^{-c\sqrt{\log R}}
\ll_A L^{-A}.
\tag{120.3}
\]
Mertens' product theorem gives
\[
H_R(1)=\prod_{p\le R}(1-1/p)^{-1}
\sim e^\gamma\log R.
\tag{120.4}
\]
Therefore
\[
\boxed{
C_R(1)=\sum_q\frac{c_R(q)}q=O_A(L^{-A}).
}
\tag{120.5}
\]
Thus a genuinely constant reciprocal `q` kernel is annihilated to arbitrary logarithmic order.

## 2. First derivative of the truncated Möbius factor
Differentiate the finite sum:
\[
M_R'(1)=-\sum_{s\le R}\frac{\mu(s)\log s}{s}.
\tag{120.6}
\]
For the infinite Dirichlet series,
\[
\zeta(z)^{-1}=(z-1)-\gamma(z-1)^2+O((z-1)^3),
\]
so
\[
(1/\zeta)'(1)=1.
\]
The same zero-free Perron contour as in (120.3), now with one logarithmic derivative in the coefficient, gives
\[
\boxed{M_R'(1)=1+O((\log R)^C e^{-c\sqrt{\log R}}).}
\tag{120.7}
\]
In particular `M_R'(1)=1+o(1)`.

## 3. The Euler-product derivative cannot cancel the leading term
From
\[
\log H_R(z)=-\sum_{p\le R}\log(1-p^{-z}),
\]
we have
\[
\frac{H_R'(1)}{H_R(1)}
=-\sum_{p\le R}\frac{\log p}{p-1}
=-\log R+O(1).
\tag{120.8}
\]
Hence
\[
H_R'(1)=O((\log R)^2).
\]
Multiplying by the arbitrary-log-small `M_R(1)` shows
\[
M_R(1)H_R'(1)=O_A(L^{-A}).
\tag{120.9}
\]
By the product rule,
\[
C_R'(1)=M_R'(1)H_R(1)+M_R(1)H_R'(1),
\]
so (120.4), (120.7), (120.9) yield
\[
\boxed{
C_R'(1)=(e^\gamma+o(1))\log R.
}
\tag{120.10}
\]
Since
\[
C_R'(1)=-\sum_q\frac{c_R(q)\log q}{q},
\]
we obtain the decisive signed moment
\[
\boxed{
\sum_q\frac{c_R(q)\log q}{q}
=-(e^\gamma+o(1))\log R.
}
\tag{120.11}
\]

## 4. Guardrail for Route118
Suppose, only as a local model, that after all other variables are legally recombined a `q` kernel has reciprocal form
\[
F_N(q)=\frac Nq
\left(A_0+A_1\frac{\log q}{L}
+O\left(\frac{(\log q)^2}{L^2}\right)\right)
\tag{120.12}
\]
with bounded `A_j`. The constant term is killed by (120.5), but the first variation contributes
\[
-\,(e^\gamma+o(1))A_1\frac{N\log R}{L}.
\tag{120.13}
\]
This is **not** `o(N/L)` when `A_1` is a nonzero constant; it is larger than the target by the growing factor `log R`.

By contrast, terms carrying an extra `1/L` may be harmless: fixed higher logarithmic selector moments grow only poly-`log R`, while `(log R)^C=o(L)` for every fixed `C`. The exact higher-moment ledger should be checked before any such use.

Therefore Route118 cannot be closed merely by saying that `q<=N^{o(1)}` makes the Type-II kernel slowly varying and replacing it by its `q=1` value. Any legitimate signed-`q` cancellation must establish at least one of:

1. the first `log q` Taylor coefficient vanishes by additional algebra;
2. the first variation carries another `1/L` (or stronger) suppression;
3. a non-Taylor oscillatory mechanism cancels the surviving first moment jointly with the two Möbius variables.

This is closely analogous to Route115/G240, where reciprocal-zeta zero moments killed lower Taylor terms but a mixed derivative revived a genuine singular-series residue.

## 5. G246 scaling profile: the zero is narrow
G246 strengthens the derivative statement. For fixed complex `u` with `Re u>=0`, standard PNT/Mertens partial summation gives
\[
H_R(1+u/\log R)\sim e^\gamma\log R\,\Phi(u),
\qquad
\Phi(u)=\exp\!\left(\int_0^1\frac{e^{-uv}-1}{v}\,dv\right),
\]
while
\[
M_R(1+u/\log R)=\frac{u}{\log R}+o(1/\log R).
\]
Hence
\[
\boxed{C_R(1+u/\log R)\to e^\gamma u\Phi(u).}
\tag{120.14}
\]
So reciprocal-zeta smallness is confined to the exact harmonic frequency: at Mellin distance `1/log R` the transform is already order one.

## 6. A genuine smooth-test cancellation class
Let `J>=2` be fixed and truncate the absolute reciprocal tail at
\[
Q=\exp(O_{A,J}((\log\log N)^4)).
\]
If `G` is `C^J` and
\[
G^{(r)}(0)=0\qquad(1\le r<J),
\]
then G246 proves
\[
\boxed{
\sum_{q\le Q}\frac{c_R(q)}q
G\!\left(\frac{\log q}{L}\right)
=O_{A,G}(L^{-A})
}
\tag{120.15}
\]
after taking `J>A+1`. For a general `C^2` test instead,
\[
\boxed{
\sum_{q\le Q}\frac{c_R(q)}q
G\!\left(\frac{\log q}{L}\right)
=-e^\gamma G'(0)\frac{\log R}{L}(1+o(1))
+O_G(\ell^{14}/L^2)+O_A(L^{-A}).
}
\tag{120.16}
\]
Thus high-order-flat smooth kernels are a real cancellation class, but generic first-order variation is not.

## 7. Why the actual Route118 kernel is outside that class
At fixed `(d,k)` the `q` dependence in Route118 is not a smooth function of `log q/L`; it is the divisor spike
\[
1_{q\mid N-dk}\mu((N-dk)/q),
\]
and after Type-I deletion it also carries the jumping threshold
\[
1_{d/(d,q)>\sqrt{N/q}/L^B}.
\]
Indeed, before deletion the complete signed `q` sum is exactly
\[
\sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y),
\qquad y=N-dk,
\]
so hyperbola/Mellin reassembly returns the selector itself rather than a new small error. Route121/G247 sharpens this into the support-gap no-free-lunch theorem.

Therefore Route120 is both a positive smooth-test lemma and a guardrail: a future proof may exploit the simple Mellin zero only after proving that the **actual arithmetic kernel** belongs to an appropriate high-order-flat class, which is currently not known. Goldbach remains open.
