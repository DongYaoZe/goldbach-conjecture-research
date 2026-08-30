# G418 RESULT — character compression of the M2 balanced-semiprime reciprocal core

Status: **POSITIVE CRITICAL-WALL REDUCTION + SHARP NEW THEOREM INTERFACE; NO M2 DELETION. Goldbach OPEN.**

## Verdict

Work on the unavoidable residual-free Route162 M2 core

\[
\boxed{
\frac47<\beta<\frac7{12},\qquad
u=p_1p_2,\qquad
p_1,p_2\asymp N^{\beta/2},\quad p_1\ne p_2.
}
\]

G406 showed that the best direct Fouvry–Shparlinski orientation has exponent

\[
1+\Delta_{FS}(\beta),
\qquad
\Delta_{FS}(\beta)=\frac{7\beta-4}{8},
\]

with worst deficit `1/96` as `beta -> 7/12`.

G418 finds a genuinely different two-prime mechanism. Instead of maximizing away the Poisson frequency and then estimating the two inverse prime variables, perform **exact multiplicative-character Fourier completion of the reciprocal phase first**. This keeps simultaneously

- both prime weights;
- the full varying modulus family;
- the complete Poisson frequency family;
- fixed adversarial `N`;
- the Möbius modulus sign.

Standard multiplicative large sieve then recovers **the entire direct-FS fixed-power deficit** and lands exactly on the critical exponent

\[
\boxed{N^{1+o(1)}}.
\]

It does not cross that wall, so G418 does not prove a nonempty M2 deletion polygon. The first remaining theorem target is now substantially sharper: **any fixed-power gain in one explicit joint Gauss-character moment suffices**.

---

## 1. Exact balanced normalization

Put

\[
Q=N^{1/2},\qquad
P=N^{\beta/2},\qquad
U=P^2=N^\beta,
\]

and let the Route125 material Poisson frequency length be

\[
H=\frac UQ=N^{\beta-1/2}.
\]

Thus

\[
\boxed{U=QH},
\qquad
N^{1/14+o(1)}<H<N^{1/12+o(1)}.
\]

Using the exact M2 ordered-pair selector, one smooth dyadic off-zero block is, up to polylogarithmic smooth factors,

\[
\mathcal B
=H^{-1}\sum_{q\sim Q}\mu(q)
\sum_{h\sim H}
\sum_{p_1,p_2\sim P}
W_{q,h}(p_1,p_2)
 e_q\!\left(Nh\overline{p_1p_2}\right).
\tag{418.1}
\]

The factor `H^{-1}` is the original Route125 Poisson prefactor at fixed-power scale. `N` is fixed throughout.

The transformed weight is not frozen. The same smooth-transform derivative mechanism certified in G381 gives polylogarithmic bounds for normalized derivatives on the compact dyadic `(q,h,p_1,p_2)` box. A standard tensor Fourier/Mellin expansion of that smooth compact-box weight, truncated at polylogarithmic frequencies using rapid coefficient decay, writes it as a `log^C N`-controlled superposition of products of one-variable weights in `q`, `h`, `p_1`, `p_2`, with `N^{-A}` tail for arbitrary fixed `A`. Abel summation handles the remaining sharp prime/frequency endpoints. Thus the character large sieve below is applied only to genuinely separated coefficient sequences; no arbitrary `q`-dependent prime cutoff is smuggled into the theorem.

---

## 2. Exact character completion

On the primitive numerator layer `(Nh,q)=1`, define

\[
\tau_q(\chi;A)
=\sum_{x\in(\mathbb Z/q\mathbb Z)^\times}
\chi(x)e_q(Ax).
\]

For every unit `u mod q`, character orthogonality gives exactly

\[
\boxed{
 e_q(A\bar u)
 =\frac1{\varphi(q)}
 \sum_{\chi\bmod q}\tau_q(\chi;A)\chi(u).
}
\tag{418.2}
\]

Since `(A,q)=1`,

\[
\tau_q(\chi;A)=\overline{\chi(A)}\tau_q(\chi;1).
\]

The modulus coefficient is `mu(q)`, so `q` is squarefree; the standard conductor formula gives

\[
|\tau_q(\chi;1)|\le q^{1/2+o(1)}.
\]

After this tensor separation, for one separated localizer put

\[
H_\chi=\sum_{h\sim H}\overline{\chi(h)},
\qquad
P_{i,\chi}=\sum_{p_i\sim P_i}\chi(p_i).
\]

Then the complete primitive hybrid is

\[
\boxed{
\mathfrak G
=\sum_{q\sim Q}^{sf}
\frac{\mu(q)}{\varphi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
}
\tag{418.3}
\]

This is an exact theorem-facing coordinate system, not a heuristic completion.

The persistent finite checker verifies (418.2) for all units modulo `5,7,11,13` with maximum numerical error below `1e-14`.

---

## 3. Standard large sieve reaches exactly exponent 1

Cauchy applied **after** (418.3) gives

\[
|\mathfrak G|
\ll Q^{-1/2+o(1)}
\left(\sum_{q\sim Q}\sum_\chi|H_\chi|^2\right)^{1/2}
\left(\sum_{q\sim Q}\sum_\chi|P_{1,\chi}P_{2,\chi}|^2\right)^{1/2}.
\]

Since `H<Q`, multiplicative large sieve gives

\[
\sum_{q\sim Q}\sum_\chi|H_\chi|^2
\ll Q^{2+o(1)}H.
\tag{418.4}
\]

Write

\[
P_{1,\chi}P_{2,\chi}
=\sum_{n\ll P_1P_2}c_n\chi(n).
\]

Unique factorization gives bounded ordered-prime representation multiplicity, so at fixed-power scale

\[
\sum|c_n|^2\ll U N^{o(1)}.
\]

Because

\[
U=QH<Q^2,
\]

another multiplicative-large-sieve application gives

\[
\sum_{q\sim Q}\sum_\chi|P_{1,\chi}P_{2,\chi}|^2
\ll Q^{2+o(1)}U.
\tag{418.5}
\]

Therefore

\[
|\mathfrak G|
\ll
Q^{-1/2}(QH^{1/2})(QU^{1/2})N^{o(1)}.
\]

Using `U=QH`,

\[
\boxed{
\mathfrak G\ll Q^2H\,N^{o(1)}.
}
\tag{418.6}
\]

Restoring the original Route125 factor `H^{-1}`,

\[
\boxed{
\mathcal B\ll Q^2N^{o(1)}=N^{1+o(1)}.
}
\tag{418.7}
\]

Hence the character mechanism improves the balanced-semiprime exponent from

\[
1+\frac{7\beta-4}{8}
\]

to exactly

\[
\boxed{1}.
\]

In particular it recovers the full `1/96` top-edge direct-FS deficit, but does **not** produce a strict power saving.

### No hidden logarithmic closure

The prime support supplies roughly a `1/log P` gain after the semiprime second-moment square root, but the original Route125 factor

\[
\frac{\log b\,\log f}{\log(mf)}\asymp\log N
\]

on the macroscopic support consumes that logarithm. Thus the safe conclusion is not `o(N/log N)`; the critical wall is genuine.

---

## 4. Ordinary separate-moment refinements are saturated

The two Cauchy moments in (418.4)–(418.5) have unavoidable diagonal contributions of the same fixed-power sizes:

\[
Q^2H
\]

for the short frequency polynomial and

\[
Q^2U
\]

for the semiprime Dirichlet polynomial.

The products-of-two-primes variance calculation of Friedlander–Kurlberg–Shparlinski is consistent with this scale. Consequently a method that takes absolute values of the Gauss phase and then tries to improve only the separate `H_χ` or `P_χ^2` moments cannot be expected to give the needed fixed-power gain uniformly.

The cancellation that remains must preserve the joint phase

\[
\boxed{
\mu(q)\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
}
\]

---

## 5. Primitive descent is not the obstruction

For arbitrary frequency put

\[
d=(Nh,q),\qquad q=dq',\qquad Nh=dA'.
\]

Then exactly

\[
\boxed{
 e_q(Nh\overline{p_1p_2})
 =e_{q'}(A'\overline{p_1p_2}),
\qquad(A',q')=1.
}
\tag{418.8}
\]

The checker verifies 322,538 finite descent cases.

Write `d=N^{lambda+o(1)}`.

If

\[
0\le\lambda\le\beta-1/2,
\]

then the descended modulus still dominates both sequence lengths in the large-sieve step, and the restored bound improves to

\[
\boxed{N^{1-3\lambda/2+o(1)}}.
\tag{418.9}
\]

If

\[
\lambda>\beta-1/2,
\]

Route156's certified crude descended family

\[
Q'P_1P_2
=N^{1/2-\lambda+\beta+o(1)}
\]

is already power-saving.

Therefore the unique fixed-power worst layer is the primitive `d=1` layer; numerator gcds do not create a hidden obstruction.

---

## 6. Baker Lemma 9 / prime reciprocal energy

G418 explicitly tested the task's suggested “Baker Lemma-9 energy before collapsing the two prime families” direction.

Baker Lemma 9 is

\[
S_{II}(q,a)
\ll q^{1/8+\varepsilon}(MN)^{1/2}
J_M(q)^{1/8}J_N(q)^{1/8}.
\]

Using the ordinary averaged reciprocal energy returns the already-known direct FS/Baker wall. Bourgain–Garaev's prime-restricted reciprocal energy

\[
J_4^{prime}(q)
\ll (P^3/q+1)P^2
\]

is a genuine prime-specific input, but using it modulus-by-modulus loses the strong q-aggregation and does not beat the restored M2 family. No fixed-power deletion results.

---

## 7. Explicit Bourgain–Garaev bilinear inverse bounds still miss

For fixed `q\asymp Q`, the two prime lengths satisfy

\[
P=q^{\beta+o(1)}.
\]

A fixed-q theorem saving `q^{-delta}` must satisfy

\[
\boxed{\delta>2\beta-1}
\tag{418.10}
\]

to survive restoration of the complete modulus family.

Optimizing Bourgain–Garaev's explicit two-variable theorem over all legal fixed integers `k_1,k_2` gives

\[
(k_1,k_2)=(1,2)\quad\text{or }(2,1),
\]

with

\[
\boxed{
\delta_{BG}=\frac{7\beta-3}{12}.
}
\tag{418.11}
\]

This is always below (418.10). The final restored `N`-exponent excess is

\[
\boxed{
\frac{2\beta-1-\delta_{BG}}2
=\frac{17\beta-9}{24}>0.
}
\tag{418.12}
\]

Their other explicit bilinear theorem saves only `q^{-beta/8}`, also insufficient.

The qualitative Bourgain–Garaev theorem does give some `q^{-delta(epsilon)}` on these lengths, but its stated `delta` is not quantitatively lower-bounded strongly enough to verify (418.10). It therefore cannot be used as a rigorous M2 deletion theorem.

---

## 8. Heath-Brown/Vaughan and complete-Kloosterman near-misses

A finite Vaughan/Heath-Brown decomposition of `Lambda` can split a prime variable into several reciprocal factors, making qualitative multilinear inverse-sum theorems formally applicable. But the full material product remains `P^2`, and the explicit available power savings remain below the required restored-q threshold. No certified polygon results.

Additive reciprocity

\[
e_q(Nh\bar u)
=e_u(-Nh\bar q)e(Nh/(qu))
\]

moves the inverse to `q`, but leaves the arithmetic `mu(q)` coefficient and a modulus-dependent completed coefficient array. G418 found no literal map to the theorem-facing complete Kloosterman bilinear forms of Pascadi 2026 (`c^{-1/12}` in a balanced semiprime-modulus example) or Blomer–Pascadi 2026 (`c^{-1/32}` at critical square-root lengths). Those results therefore cannot be imported here.

Matomäki–Teräväinen's strong results on products of primes in residue classes likewise do not control the present signed fixed-target `q × h × Gauss` hybrid.

---

## 9. Sharp new theorem target

Define the primitive joint moment

\[
\boxed{
\mathfrak G(Q,H;P_1,P_2;N)
:=\sum_{q\sim Q}^{sf}
\frac{\mu(q)}{\varphi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
}
\tag{418.13}
\]

On the M2 balanced geometry

\[
Q=N^{1/2},\qquad
P_1,P_2=N^{\beta/2+o(1)},\qquad
H=N^{\beta-1/2+o(1)},
\qquad P_1P_2=QH.
\]

The audited current tools prove only the critical estimate

\[
\boxed{
\mathfrak G\ll Q^2H\,N^{o(1)}.
}
\tag{418.14}
\]

A sufficient new theorem is:

\[
\boxed{
\mathfrak G(Q,H;P_1,P_2;N)
\ll Q^2H\,N^{-\eta}
}
\tag{418.15}
\]

for some fixed `eta>0` on any compact M2 beta-strip, uniformly for fixed adversarial `N` and the legal separated smooth localizers arising from the Route125 tensor expansion.

After the unchanged `H^{-1}` Poisson prefactor,

\[
\mathcal B\ll N^{1-\eta+o(1)},
\]

so (418.15) deletes the balanced residual-free M2 core.

Equivalently, any gain `Q^{-theta}` beyond (418.14) gives a final gain `N^{-theta/2}`. This is the main strategic sharpening from G418:

\[
\boxed{
\text{the old FS architecture needed up to }N^{-1/96};
\quad
\text{after character compression, any positive joint power gain suffices.}
}
\]

What is required is not a better residual estimate or another separate Cauchy moment, but a theorem exploiting cancellation in the **joint Gauss phase across q, characters, h and both prime polynomials**.

---

## 10. Certification / checker

`outputs/G418/checker.py` verifies:

1. the exact character Fourier identity (418.2);
2. 322,538 nonprimitive phase-descent cases;
3. the exact `N^1` character-large-sieve wall and the descent exponent ledger;
4. the Bourgain–Garaev optimization and formula `(17 beta-9)/24`.

Current parent Route184 was re-read before finalization; it still lists M2 as an open sharp reciprocal theorem gap. G418 is compatible with that map and sharpens the theorem-facing coordinate system; it does not contradict or supersede a certified deletion.

## Final status

G418 proves a new critical compression and isolates a narrower joint theorem target. It does **not** prove (418.15), delete M2/H5, or prove binary Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
