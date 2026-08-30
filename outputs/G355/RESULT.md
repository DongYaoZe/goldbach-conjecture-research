# G355 RESULT — Fouvry–Shparlinski closes the Route139 giant peeled-prime tail through the 13/24 root boundary

Date: 2026-08-30
Status: **NEW POSITIVE COMPONENT LEMMA, literature-dependent on Fouvry–Shparlinski 2011 Theorem 3.3; pending independent hostile duplication.** Goldbach remains **OPEN**.

## Executive result

In the Route125 H5 nonzero-Poisson box, retain the exact Route139 prime peel of `kappa=mu*mu`. Let

\[
A=N^\alpha,\qquad M=N^\beta,
\]

and let the peeled prime have scale `P`, while the reduced Möbius modulus `a_0` has scale

\[
Q=A/g.
\]

Then the complete **upper/giant peeled-prime component** with peeled-prime scale at least the reduced-modulus scale (`P\gtrsim Q`; the comparable cell is taken wholesale, avoiding a sharp triangular `p>q` localization) is power-saving whenever

\[
\boxed{\beta+\frac{11}{12}\alpha<1}
\]

with fixed margin, together with the harmless condition `\beta<3/5` used only for the too-giant/nonprimitive fallback branch.

In particular, at the square-root Route125 edge

\[
\alpha=\frac12,
\]

for every fixed `\sigma>0`, all these upper/giant peeled-prime dyadic blocks satisfy

\[
\boxed{\mathcal G_{A,M}^{\rm upper/giant}(N)
\ll_{\sigma}N^{1-c(\sigma)}}
\]

uniformly for fixed even `N`, whenever

\[
\boxed{\beta\le \frac{13}{24}-\sigma.}
\]

Here `c(\sigma)>0`; one may take any sufficiently small fixed fraction of `\sigma` after absorbing the source `N^\varepsilon` and polylogarithmic smooth-partition losses.

Since Route135 already closes the complete smooth box for

\[
\beta<\frac{10}{19},
\]

this gives a genuine new H5 **component** region throughout

\[
\boxed{\frac{10}{19}<\beta<\frac{13}{24}}
\]

of exact width

\[
\frac{13}{24}-\frac{10}{19}=\frac7{456}>0.
\]

This does **not** close the full H5 box: lower peeled-prime cells remain, in particular the all-small-prime complement. It does, however, close the giant-prime complement requested by G355 at the same `13/24` root boundary as Route139's hostile-certified comparable upper-prime component.

---

## 1. Exact anatomy and all outer-family counts

On nonzero `\mu(a)\kappa(m)` support, `a` is squarefree and `m` is cube-free. Put

\[
g=(a,m),\qquad a=g a_0,\qquad m=g m_0,
\qquad (a_0,m_0)=1.
\]

The divided additive equation implies

\[
\boxed{g\mid N.}
\]

Thus `g` has only `\tau(N)=N^{o(1)}` possible values for the fixed target `N`; it is not a missing polynomial outer family.

As in Route139, write uniquely

\[
g=h g_1,\qquad m_0=h m_1,
\]

and then

\[
m=h^2g_1m_1,\qquad m_1=u v^2,
\]

with the relevant factors squarefree/coprime. Since

\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,
\]

we have

\[
\kappa(m)=\kappa(g_1)\kappa(u).
\]

For squarefree `u>1`, Route139's exact prime-only identity is

\[
\boxed{
\kappa(u)=-\frac{2}{\log u}
\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{G355.1}
\]

Write `u=rp`. On one dyadic block set

\[
g=N^\delta,\quad h=N^\eta,\quad v=N^\nu,
\quad r=N^\rho,\quad p=N^\tau.
\]

Because

\[
m=h^2g_1rpv^2,
\]

and `g_1` has power scale `N^{\delta-\eta}`, the exact power relation is

\[
\boxed{
\tau=\beta-\delta-\eta-2\nu-\rho.
}
\tag{G355.2}
\]

The reduced modulus is

\[
\boxed{Q=A/g=N^{\alpha-\delta}.}
\tag{G355.3}
\]

The Route125 nonzero Poisson phase is

\[
e_{a_0}\!\left((N/g)j\,\overline{hrpv^2}\right).
\tag{G355.4}
\]

For fixed `g,h,g_1,r,v,j`, all factors except `p` are fixed and invertible modulo `a_0`. Hence the `p`-sum is exactly a reciprocal-prime sum modulo `q=a_0`.

The remaining family-count ledger is:

1. `g|N`, and `h,g_1` are divisor splittings of `g`: total `N^{o(1)}` multiplicity.
2. Route125 Poisson prefactor is `\asymp gN/(AM)` while the nonzero frequency length is `\asymp AM/(gN)`; they cancel at power scale. When this dual length is `<1`, nonzero modes are already rapidly negligible by the inherited smooth-Poisson argument.
3. The `v` family costs `V=N^\nu`.
4. The residual `r` family costs only `R=N^\rho` up to logs, because elementarily
   \[
   \sum_{r\sim R}|\kappa(r)|
   \le \sum_{n\le2R}2^{\omega(n)}
   =\sum_{n\le2R}\sum_{d\mid n}\mu^2(d)
   \ll R\log R.
   \]
5. The factor `2\log p/\log(rp)` in (G355.1) is bounded; smooth Route125 weights and partial summation cost only powers of `\log N`.
6. The exact squarefree/coprimality restrictions such as `p\nmid r` may be removed from the inner prime sum only after accounting for the omitted finitely many prime divisors. Their correction has no `P`-family factor: after summing `r` it is at most `N^{o(1)}QVR`, whose upper/giant power is `\le \beta-\delta-\eta-\nu+o(1)<1` in the root region. The same argument treats exclusions coming from the fixed `h,v,g_1` factors.

Thus no hidden `g,h,j,r,v` family remains uncounted.

---

## 2. The decisive primary theorem

Let

\[
S_q(a;x)=\sum_{x<p\le2x\atop (p,q)=1}e_q(a\bar p).
\]

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. **150** (2011), 285–314, DOI `10.4064/aa150-3-5`, prove in **Theorem 3.3, printed p.301** (proof pp.301–304) that for every `\varepsilon>0`,

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\varepsilon,
}
\tag{G355.5}
\]

uniformly for

\[
\boxed{1\le x\le Q^{3/2}.}
\tag{G355.6}
\]

Crucially, `q` is an arbitrary integer, not a prime. Printed p.296 also notes that the dyadic prime interval may be changed to an initial prime interval with the same type of upper bounds; standard partial summation therefore permits the normalized smooth `p`-weights occurring here with only logarithmic losses.

This theorem is stronger for the G355 purpose than stopping at Baker 2012 Theorem 2: Baker's theorem is confined to `Q^{1/2}\le x\le2Q`, whereas (G355.5) continues the averaged modulus family into the true giant-prime range `x>Q` up to `Q^{3/2}`.

Cached primary source:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

---

## 3. Full Fouvry–Shparlinski exponent ledger

First suppose the phase numerator is primitive modulo `q=a_0`. Apply (G355.5) to the complete modulus family **before** discarding the Möbius sign `\mu(a_0)`. The theorem's modulus-average maximum then legally permits taking absolute values outside this reciprocal-prime block.

Restoring the full `r` and `v` families, the first Fouvry–Shparlinski term has power

\[
E_1=\frac{13}{10}(\alpha-\delta)+\frac35\tau+\nu+\rho,
\]

hence by (G355.2)

\[
\boxed{
E_1=\frac{13}{10}\alpha+\frac35\beta
-\frac{19}{10}\delta-\frac35\eta
-\frac15\nu+\frac25\rho.
}
\tag{G355.7}
\]

The second term has

\[
E_2=\frac{13}{12}(\alpha-\delta)+\frac56\tau+\nu+\rho,
\]

so

\[
\boxed{
E_2=\frac{13}{12}\alpha+\frac56\beta
-\frac{23}{12}\delta-\frac56\eta
-\frac23\nu+\frac16\rho.
}
\tag{G355.8}
\]

For the upper/giant peeled-prime cells, `P` is at least the reduced-modulus scale at power level:

\[
\tau\ge\alpha-\delta.
\]

Together with (G355.2), this says

\[
\boxed{
\rho\le\beta-\alpha-\eta-2\nu.
}
\tag{G355.9}
\]

Both (G355.7) and (G355.8) increase with `\rho`. Therefore the worst upper/giant cell is the comparable boundary `P\asymp Q`; genuinely larger primes only improve the estimate. Substituting (G355.9) gives

\[
\boxed{
E_1\le
\beta+\frac9{10}\alpha
-\frac{19}{10}\delta-\eta-\nu,
}
\tag{G355.10}
\]

and

\[
\boxed{
E_2\le
\beta+\frac{11}{12}\alpha
-\frac{23}{12}\delta-\eta-\nu.
}
\tag{G355.11}
\]

Thus every gcd-overlap or square-part power improves the estimate. The worst layer is the primitive squarefree one `\delta=\eta=\nu=0`.

The binding sufficient condition is therefore

\[
\boxed{
\beta+\frac{11}{12}\alpha<1
}
\tag{G355.12}
\]

with fixed margin.

---

## 4. Correct nonprimitive phase descent

The phase numerator in (G355.4) need not be coprime to `q`. This cannot be ignored.

Put

\[
K_0=(N/g)j,
\qquad c=hrv^2.
\]

Since `(c,q)=1`, multiplication by `\bar c` does not change the gcd with `q`. Hence, for the numerator `A_q\equiv K_0\bar c\pmod q`,

\[
\boxed{D=(A_q,q)=(K_0,q).}
\tag{G355.13}
\]

In particular `D|K_0`. For fixed nonzero frequency `j`, the integer `K_0` is polynomially bounded in `N`, so

\[
\sum_{D\mid K_0}1\le\tau(K_0)=N^{o(1)}.
\]

Group the modulus family by `D` and write

\[
q=Dq'.
\]

Then exactly

\[
e_q(A_q\bar p)=e_{q'}((A_q/D)\bar p),
\]

and `(A_q/D,q')=1`. The original condition `(p,q)=1` is slightly stronger than `(p,q')=1`; primes dividing `D` form only the finite-divisor correction just described and are negligible. The new modulus family has length

\[
Q'=Q/D.
\]

There are two cases.

### 4.1 The reduced modulus remains in the theorem range

If

\[
P\le(Q')^{3/2},
\]

apply Fouvry–Shparlinski Theorem 3.3 at `Q'`. Relative to (G355.7)–(G355.8), the two terms acquire respectively the improving factors

\[
D^{-13/10},\qquad D^{-13/12}.
\]

Thus the primitive `D=1` ledger is genuinely worst.

### 4.2 Reduced modulus too short / prime too giant

If

\[
P>(Q')^{3/2},
\]

then

\[
Q'<P^{2/3}.
\]

The complete `q'` family and prime family may now be summed trivially:

\[
Q'P<P^{5/3}.
\]

Restoring `R,V` gives the power

\[
E_{\rm bad}=\frac53\tau+\nu+\rho
\]

or, using (G355.2),

\[
\boxed{
E_{\rm bad}
=\frac53\beta-\frac53\delta-\frac53\eta
-\frac73\nu-\frac23\rho
\le\frac53\beta.
}
\tag{G355.14}
\]

Thus the exact place where the Fouvry–Shparlinski range fails is automatically an easier small-modulus-family sector. This simultaneously handles:

- nonprimitive descent that shrinks `q` too far;
- genuinely enormous peeled primes `P>Q^{3/2}`.

No Cauchy, BDH, or positive quadraticization is used.

---

## 5. Root-scale theorem and the requested interval

Take

\[
\alpha=\frac12,
\qquad
\beta\le\frac{13}{24}-\sigma
\]

with fixed `\sigma>0`.

From (G355.10),

\[
E_1\le\beta+\frac9{20}
\le\frac{119}{120}-\sigma.
\tag{G355.15}
\]

From (G355.11),

\[
E_2\le\beta+\frac{11}{24}
\le1-\sigma.
\tag{G355.16}
\]

And from (G355.14),

\[
E_{\rm bad}\le
\frac53\left(\frac{13}{24}-\sigma\right)
=\frac{65}{72}-\frac53\sigma.
\tag{G355.17}
\]

All three branches therefore save a fixed power. The theorem-source `Q^\varepsilon`, divisor multiplicities, smooth/Mellin decompositions, and `R\log R` coefficient cost are `N^{o(1)}` and are absorbed inside the fixed margin.

Consequently the upper/giant prime-peel component is `o(N/\log N)` — indeed power-saving — for every fixed even target `N` in the full strict range

\[
\boxed{\beta<13/24.}
\]

The endpoint `\beta=13/24` is a genuine theorem boundary for this ledger: the second Fouvry–Shparlinski term has exponent exactly `1` there. No logarithmic saving at the endpoint is claimed.

Because

\[
\frac{10}{19}<\frac{13}{24},
\qquad
\frac{13}{24}-\frac{10}{19}=\frac7{456},
\]

G355 supplies exactly the requested nonempty complement beyond the Route135 BC wall, for the giant peeled-prime anatomy.

---

## 6. Why direct reciprocity to Möbius does not beat this

If one instead reciprocates the **whole** inverse factor,

\[
e_q(K\overline{m_0})
=e_{m_0}(-K\bar q)e\!\left(\frac{K}{qm_0}\right),
\qquad
m_0=hrpv^2,
\tag{G355.18}
\]

the variable with Möbius sign is `q=a_0\asymp Q`, while the new modulus is the generally composite `m_0`.

This direction was source-audited and is weaker on the full family:

- **Deng 1999, theorem p.285:** requires modulus `\le Q/(\log Q)^{3/4}`. Giant `p>Q` forces `m_0>Q`, so the hypothesis fails identically.
- **Gong–Jia, main theorem arXiv p.3:** permits general multiplicative weights and large composite moduli, but contains a generic `Q/\sqrt{\log\log Q}` term. Restoring `p,r,v` leaves the primitive fixed-power size `N^{\alpha+\beta+o(1)}`, too large in H5 where `\alpha+\beta>1`.
- **Korolev, Theorem 1:** gives only logarithmic saving for general composite modulus. Its Möbius power-saving Theorem 5 requires prime modulus, which the full `m_0=hrpv^2` family does not have.
- **Fouvry–Kowalski–Michel 2014, Theorem 1.7, p.3:** is a Möbius/trace theorem modulo a prime. CRT splitting `m_0=cp` leaves a second reciprocal factor modulo `c` and an affine/restricted Möbius sequence, not the stated theorem interface.

Thus the direct prime-variable average (G355.5), before reciprocity and before any positive norm, is the strongest clean mechanism found here.

No DRZ v1 input was used.

---

## 7. Exact checker and provenance

`outputs/G355/check_giant_fs.py`

SHA-256

`62741C945CD1A1210C5EABA0E0D05CBCEDDB73A4675CD24AD5EFA7F7E1D69BFD`.

The checker verifies:

- `\kappa=\mu*\mu` local anatomy and cube-free support for `n<1000`;
- the exact squarefree logarithmic prime-peel local identity for **every** prime divisor `p|u`;
- the exact linear-form expansions (G355.7)–(G355.8);
- giant-boundary reductions (G355.10)–(G355.11);
- the nonprimitive fallback (G355.14);
- exact limiting fractions:
  \[
  \frac{13}{24}-\frac{10}{19}=\frac7{456},\quad
  E_1(1/2,13/24)=\frac{119}{120},\quad
  E_2(1/2,13/24)=1,\quad
  E_{\rm bad}\le\frac{65}{72}.
  \]

It exits successfully with `all exact checks passed`.

Primary source cache hashes:

- `fouvry_shparlinski_2011.pdf` — `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`
- `baker_2012.txt` — `A5A1B4B338A9645DC2B15BD02B1C9B914F7657FA737376D13BA3B0FB5FCBF8F6`
- `deng_1999.pdf` — `190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`
- `gong_jia_1401.4556.pdf` — `68C427FE6088CA33AB79CC2ED306E5FA3F1285A5FB0F5170FAF58FC04FFD6945`
- `korolev_1610.09171.tex` — `7FEC569881822E0EFC731E2875301E2553E3BF1D7E426C04BEB841D78F17A9E5`
- `fouvry_kowalski_michel_2014.pdf` — `DD20E1B9ADD1CBABBD724D63979FEA4C498A6F9D783A809E1210D31CFBE6357E`

---

## 8. What this changes in the parent obstruction map

Route139's corrected hostile-certified result controls only its Baker-accessible upper peeled-prime component near the reduced-modulus scale. G355 identifies the natural continuation theorem already present in Fouvry–Shparlinski 2011:

\[
\text{Baker comparable scale}
\quad\longrightarrow\quad
\text{Fouvry--Shparlinski average up to }P\le Q^{3/2}
\quad\longrightarrow\quad
\text{trivial short-modulus family beyond }Q^{3/2}.
\]

After the exact nonprimitive descent, these three pieces have matching or stronger exponent margins. Hence the **giant peeled-prime tail is no longer a separate H5 obstruction below `13/24` at `A\asymp\sqrt N`.**

The surviving prime-peel obstruction is pushed into the **lower-prime side** (`P` below the reduced-modulus scale, with the lower blocks worsening as `P` shortens). This is a materially sharper anatomy, but it is not a complete Route125 exterior deletion.

Goldbach remains **OPEN**.
