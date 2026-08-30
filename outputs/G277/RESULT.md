# G277 RESULT — gcd stratification and actual-modulus recombination give no new fixed-target escape

Date: 2026-08-30  
Durable child: `goldbach-g277-260830`  
Logical session: `s_61fce2cbcd48878278f6efff`  
Session run: `r_6deb54dfdeb6c31c38ad27cc`

## Verdict

**Negative certificate, with one reusable exact gcd-normal-form lemma.**

Stratifying every relevant gcd in the Route118 affine equation does expose a formally smaller primitive modulus, but the gain is illusory under the currently audited Möbius-BV input. The second gcd forces an exact coprimality condition on the rescaled Möbius variable; when that condition is recombined by its actual CRT moduli, the missing gcd factor returns. The strongest directly legal maximal Möbius-BV application is therefore the one Route118 already uses, with actual modulus

\[
\frac d{(d,q)}.
\]

Likewise, expanding the selector coefficient as `q=sh` and stratifying gcds of `d,s,h` separately creates no new arithmetic family. For fixed product `q=sh`, the affine inner sum depends only on `q`; recombination over all formal pairs `(s,h)` gives exactly the Route118 coefficient `c_R(q)`. Thus all cancellation available from the `s,h` labels is already encoded in `c_R(q)`, including the exact vanishing for `2<=q<=R`.

Most importantly, the stratum

\[
q=1,\qquad (d,N)=1
\]

has no nontrivial gcd to exploit. After the Route118 square-root collar it is exactly

\[
\sum_{dk+m=N\atop d>N^{1/2}L^{-B},\ (d,N)=1}
\mu(d)\mu(m)\log k,
\]

up to the already-certified endpoint bookkeeping. This is the fixed-target affine two-Möbius core of Routes111/117/121. Hence gcd stratification cannot by itself remove the hard `q=1` atom or turn the problem into a dense family of new BV-compatible primitive moduli.

Goldbach remains open.

---

## Averaging source

The only unconditional averaging source used in this coordinate system is the **sum over arithmetic-progression moduli** supplied by maximal Möbius Bombieri–Vinogradov. It averages moduli up to square-root scale and maximizes over both the residue class and the endpoint.

There is **no averaging over the fixed Goldbach target `N`**. After the square-root Type-I range is deleted, the `q=1` hard stratum still has fixed `N` and contains two Möbius signs coupled by

\[
m=N-dk.
\]

The formal factorization `q=sh` does not supply an independent averaging variable, because all pairs with the same product `q` multiply the same affine inner sum and recombine exactly to `c_R(q)`.

---

## Fixed-N audit

Fix even `N` throughout.

Route118 writes

\[
\mathcal P_R(N)=\sum_q c_R(q)S_q(N),
\qquad
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
\tag{1}
\]

with the relevant `q` support equal to the isolated atom `q=1` together with a subpower band `R<q<=Q_A`.

Every gcd manipulation below is internal to (1) and leaves `N` fixed. No step replaces the pointwise target by an average over shifts or over nearby targets.

The final obstruction survives exactly at fixed `N`: taking `q=1` and `(d,N)=1` forces every gcd parameter introduced below to equal `1`, so the transformed equation is simply

\[
dk+m=N.
\]

The remaining post-BV range is the same fixed-target two-Möbius correlation already isolated in Route111. Thus fixing `N` is still fatal to all currently audited one-Möbius AP machinery.

---

## 1. Exact recombination of the formal selector factors `q=sh`

Route118 starts from

\[
\nu_R=(b_R*h_R)*\mu,
\qquad
b_R(s)=\mu(s)1_{s\le R},
\qquad
h_R(h)=1_{P^+(h)\le R},
\]

and therefore

\[
c_R(q)=(b_R*h_R)(q)
=
1_{P^+(q)\le R}
\sum_{s\mid q,\ s\le R}\mu(s).
\tag{2}
\]

If one delays the convolution and writes `q=sh`, then exactly

\[
\mathcal P_R(N)
=
\sum_{s\le R}\mu(s)
\sum_{P^+(h)\le R}
S_{sh}(N).
\tag{3}
\]

For fixed `q`, the inner affine equation

\[
dk+qm=N
\]

contains only the product `q=sh`. It contains no separate occurrence of `s` or `h`. Therefore grouping (3) by the **actual affine coefficient** `q` gives

\[
\sum_{sh=q}\mu(s)1_{s\le R}1_{P^+(h)\le R}
=c_R(q),
\]

and (3) returns (1) exactly.

Hence any gcd stratification involving `(d,s)`, `(d,h)`, `(s,h)`, etc., must finally be recombined by the actual product coefficient `q` before an AP theorem is invoked. Otherwise identical progressions are being treated as distinct formal labels. After exact recombination the only selector coefficient is `c_R(q)`, precisely as in Route118.

In particular, there is no additional `s,h`-density theorem to harvest: the exact low-`q` cancellation

\[
c_R(q)=0\qquad(2\le q\le R)
\]

is already the full cancellation from these formal factor labels.

---

## 2. Exact gcd normal form for one affine slice

Consider one nonzero term of

\[
S_q(N)=\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\]

Because `mu(d)mu(m) != 0`, both `d` and `m` are squarefree.

Define

\[
g=(d,q),
\qquad
d=ga,
\qquad q=gb.
\]

Then `(a,b)=1`. The equation implies `g|N`; otherwise this cell is empty. Put

\[
M=N/g.
\]

The equation becomes

\[
ak+bm=M.
\tag{4}
\]

Now extract the second relevant gcd

\[
t=(a,M).
\]

Because `(a,b)=1`, equation (4) implies

\[
t\mid m.
\]

Write

\[
a=tA,
\qquad m=tn,
\qquad C=M/t=N/(gt).
\]

Then

\[
\boxed{Ak+bn=C.}
\tag{5}
\]

The squarefree support gives the exact relations

\[
(A,Nq)=1,
\qquad (t,q)=1,
\qquad (n,t)=1,
\tag{6}
\]

and in particular

\[
(A,b)=(A,C)=1.
\tag{7}
\]

The Möbius signs simplify nontrivially. Since

\[
d=gtA,\qquad m=tn,
\]

and all displayed factors are pairwise coprime where required,

\[
\boxed{
\mu(d)\mu(m)=\mu(g)\mu(A)\mu(n).
}
\tag{8}
\]

The `t` sign cancels as `mu(t)^2=1`.

Conversely, every tuple satisfying the squarefree/coprimality conditions (6), the divisor conditions `g|rad(q)`, `g|N`, `t|rad(N/g)`, and equation (5), reconstructs uniquely

\[
d=gtA,\qquad m=tn
\]

with `(d,q)=g` and `(d/g,N/g)=t`.

Thus we obtain the exact identity

\[
\boxed{
\begin{aligned}
S_q(N)
={}&
\sum_{\substack{g\mid \operatorname{rad}(q)\\g\mid N}}
\mu(g)
\sum_{\substack{t\mid \operatorname{rad}(N/g)\\(t,q)=1}}
\sum_{\substack{Ak+(q/g)n=N/(gt)\\
(A,Nq)=1,\ (n,t)=1}}
\mu(A)\mu(n)\log k.
\end{aligned}
}
\tag{9}
\]

This identity was also finite-checked exhaustively for all even `20<=N<=80` and `1<=q<12`; every test agreed with the original `S_q(N)` to numerical precision. The finite check is corroboration only; (4)--(9) are the proof.

---

## 3. The apparent primitive-modulus gain

Equation (5) gives, for fixed `q,g,t,A`,

\[
bn\equiv C\pmod A.
\]

By (7), both `b` and `C` are invertible modulo `A`, so

\[
\boxed{
n\equiv Cb^{-1}\pmod A}
\tag{10}
\]

is a **primitive residue class modulo `A`**.

The natural length of `n` is

\[
Y_{q,t}\asymp \frac{N}{qt}=rac{X_q}{t},
\qquad X_q=N/q.
\tag{11}
\]

If the exact weight were merely `mu(n)`, maximal Möbius-BV would suggest the larger-looking Type-I condition

\[
A\le \frac{Y_{q,t}^{1/2}}{(\log Y_{q,t})^B}
=
\frac{(X_q/t)^{1/2}}{(\log Y_{q,t})^B}.
\tag{12}
\]

Since the Route118 modulus before this second gcd extraction is

\[
a=tA=rac d{(d,q)},
\]

(12) appears to gain a factor about `sqrt(t)` over the Route118 condition when expressed as a bound on `A`.

This is the tempting coordinate-change gain. It is not legal for the exact sum.

---

## 4. Why the gain disappears: the forced coprimality weight

The rescaled variable in (9) is not weighted by `mu(n)` alone. It is weighted by

\[
\mu(n)1_{(n,t)=1}.
\tag{13}
\]

That restriction is forced by the original squarefree condition on `m=tn`; dropping it changes the affine slice.

The exact inclusion-exclusion is

\[
1_{(n,t)=1}=
\sum_{e\mid (n,t)}\mu(e).
\tag{14}
\]

Because `(A,t)=1`, combining (10) with `e|n` by the Chinese remainder theorem gives one residue class modulo

\[
\boxed{Ae,\qquad e\mid t.}
\tag{15}
\]

Thus, if one insists on applying the quoted maximal Möbius-BV theorem directly to the original Möbius sequence `mu(n)`, the exact coprimality selector produces a family of **actual CRT moduli** `Ae`. The largest formal divisor is `e=t`, hence the family reaches

\[
At=a=\frac d{(d,q)}.
\tag{16}
\]

Moreover this rescaled variable has only length `Y_{q,t}=X_q/t`. A termwise BV treatment of all `e|t` would require in particular

\[
At\le \frac{(X_q/t)^{1/2}}{(\log Y_{q,t})^B},
\tag{17}
\]

which is actually **more restrictive** than Route118's direct use of the original `m` variable.

The better choice is exactly Route118's: do not quotient out `t`; use (4) directly. For fixed `g,a`, the original variable `m` lies in one possibly nonprimitive residue class modulo

\[
\boxed{a=d/(d,q)}
\]

and has length `X_q`. The all-residue maximal Möbius-BV theorem permits nonprimitive residues, so no primitive reduction is needed. It gives the larger legal range

\[
\boxed{
\frac d{(d,q)}
\le
\frac{X_q^{1/2}}{(\log X_q)^B},
}
\tag{18}
\]

which is precisely Route118.

Therefore the second-gcd quotient does not enlarge the currently provable Type-I wedge. The primitive residue in (10) comes with an exact local selector whose actual-modulus resolution restores the discarded gcd information.

A new theorem for the family

\[
\mu(n)1_{(n,t)=1}
\]

uniformly in growing `t`, with a level measured only by `A` rather than the CRT moduli `Ae`, would be genuinely new input. The audited maximal Möbius-BV statement does not provide such a theorem.

---

## 5. The hard primitive stratum already equals Route118

The preceding discussion concerns `t>1`. But the whole gcd program already contains the stratum

\[
t=1.
\]

There the exact local selector `(n,t)=1` disappears and the primitive modulus is simply

\[
A=a=d/(d,q).
\]

Hence gcd stratification gives **exactly** the Route118 actual modulus, not a smaller one.

At `q=1`, necessarily `g=1`. The `t=1` stratum is exactly `(d,N)=1`, and (9) becomes

\[
\boxed{
S_1^{(t=1)}(N)
=
\sum_{dk+m=N\atop(d,N)=1}
\mu(d)\mu(m)\log k.
}
\tag{19}
\]

After the maximal Möbius-BV collar is deleted, the survivor is

\[
\boxed{
T_{1,\mathrm{hard}}(N)
=
\sum_{dk+m=N\atop(d,N)=1,\ d>N^{1/2}L^{-B}}
\mu(d)\mu(m)\log k.
}
\tag{20}
\]

up to the already-certified harmless endpoint choices.

This is the Route111 affine two-Möbius residual in the same coordinates, and Route121 identifies it as the isolated `q=1` hard atom of the selector expansion.

No gcd is left to extract in (20):

\[
(d,q)=(d,1)=1,
\qquad
(d,N)=1.
\]

Therefore even a hypothetical perfect treatment of every `t>1` nonprimitive cell would leave (20) untouched.

---

## Quantitative ledger

Let

\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3).
\]

Inherited hostile-certified Route118 bounds give, for every fixed requested logarithmic saving:

- selector support after high-`q` truncation:
  \[
  q=1\quad\text{or}\quad R<q\le Q_A,
  \qquad
  Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)};
  \]
- hence
  \[
  X_q=N/q=N^{1-o(1)};
  \]
- selector reciprocal multiplicity budget:
  \[
  \sum_q |c_R(q)|\tau(q)/q\ll(\log R)^4;
  \]
- high-`q` tail:
  \[
  O_A(NL^{-A});
  \]
- current legal actual-modulus Möbius-BV Type-I range:
  \[
  a=rac d{(d,q)}
  \le X_q^{1/2}L^{-B};
  \]
- hard survivor:
  \[
  a>X_q^{1/2}L^{-B}.
  \]

Under the second gcd `t=(a,N/(d,q))`, the quotient variables have

\[
A=a/t,
\qquad
Y_{q,t}\asymp X_q/t.
\]

The naive primitive threshold would be `A<=Y_{q,t}^{1/2}L^{-B}`, but the exact coprimality resolution uses CRT moduli `Ae`, `e|t`, reaching `At=a`. Direct application to the original `m` variable therefore remains quantitatively superior and reproduces Route118.

The required Goldbach-scale target is

\[
\boxed{o(N/L).}
\]

All already-deleted Type-I and high-`q` pieces can be made `O_A(NL^{-A})`, but no bound of size `o(N/L)` is obtained here for the hard `q=1,t=1` slice (20).

---

## Primary-source ledger

### Maximal Möbius Bombieri–Vinogradov

Source independently inspected locally:

M. Ram Murty and Akshaa Vatwani, **“A remark on a conjecture of Chowla,”** *J. Ramanujan Math. Soc.* **33** (2018), no. 2, 111–123.

- Exact location: Proposition 3, printed p. 115 (PDF page 5).
- Attribution in the paper: “c.f. Corollary 1” of H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341.
- Statement used/audited:
  for every `A>0` there exists `B>0` such that
  \[
  \sum_{q\le x^{1/2}/(\log x)^B}
  \max_{a\pmod q}\max_{y\le x}
  \left|
  \sum_{n\le y\atop n\equiv a\pmod q}\mu(n)
  \right|
  \ll_A \frac{x}{(\log x)^A}.
  \]
- Residues: **all residue classes**; no `(a,q)=1` hypothesis.
- Endpoint: maximal over `y<=x`.
- Coefficient: the ordinary Möbius function `mu(n)` itself.
- Modulus range: square-root divided by a fixed logarithmic power depending on the requested saving.
- Target parameter: the theorem is uniform in residues/endpoints but does not average the external fixed Goldbach target `N`.

This exact coefficient hypothesis is why `mu(n)1_{(n,t)=1}` cannot simply be substituted into the theorem without first resolving the coprimality condition into actual progressions.

No other external theorem is newly invoked in the proof of the gcd no-go. The selector support and existing Type-I deletion are inherited project results from hostile-certified Parent Routes118/121.

---

## Reusable statement

### G277 gcd-descent / no-free-modulus lemma

Let `N,q>=1` be fixed and consider a nonzero squarefree-supported cell

\[
dk+qm=N,
\qquad \mu(d)\mu(m)\ne0.
\]

Set

\[
g=(d,q),
\quad a=d/g,
\quad t=(a,N/g),
\quad A=a/t.
\]

Then `g|N`, `t|m`, and after writing

\[
q=gb,\qquad m=tn,\qquad C=N/(gt),
\]

one has exactly

\[
Ak+bn=C,
\]

with

\[
(A,Nq)=1,\qquad (n,t)=1,
\]

and

\[
\mu(d)\mu(m)=\mu(g)\mu(A)\mu(n).
\]

Thus the rescaled Möbius variable lies in a primitive residue class modulo `A`, but carries the exact local restriction `(n,t)=1`. Resolving that restriction by Möbius inclusion-exclusion produces CRT progressions modulo `Ae`, `e|t`, and hence reaches the original factor

\[
At=d/(d,q).
\]

Consequently, **under any argument that invokes the currently audited maximal Möbius-BV theorem only after resolving all exact local restrictions into ordinary Möbius progression sums, the second-gcd descent does not enlarge Route118's Type-I range**. The direct `m`-progression modulo `d/(d,q)` is already the strongest legal use of that theorem.

Furthermore, the `q=1,t=1` stratum is exactly the fixed-target hard two-Möbius slice (20), so no gcd-only refinement can close the selector face.

---

## Classification

- Recombination of `q=sh` by actual affine coefficient: **proved exact; returns `c_R(q)` and Route118**.
- Full `(d,q)` then `(d/g,N/g)` gcd normal form: **proved exact**.
- Primitive residue modulo the quotient modulus `A`: **proved exact**.
- Apparent `sqrt(t)` enlargement of the BV range after quotienting: **not legal for the exact sum** because `(n,t)=1` survives.
- CRT resolution of `(n,t)=1` restores moduli `Ae`, `e|t`: **proved exact**.
- Current maximal Möbius-BV yields a strictly larger Type-I region after this gcd descent: **no**.
- Route118's modulus `d/(d,q)` is merely a formal overestimate: **no; it is the strongest directly legal modulus for the quoted all-residue theorem**.
- Some `t=1` cells form primitive residue families: **yes, but exactly the already-known Route118 family; BV removes only its square-root collar**.
- `q=1,t=1` hard atom removed by gcd stratification: **no; it is unchanged**.
- New averaging variable overcoming fixed `N`: **none**.
- Goldbach: **OPEN**.

## Bottom line

The coordinate change clarifies the arithmetic but does not break the obstruction. There is a genuine exact primitive quotient hidden inside each nonprimitive affine progression, yet the quotient inherits an equally genuine local coprimality selector. Treating that selector honestly restores the gcd information that the quotient appeared to remove. Therefore the best currently justified one-Möbius BV step is already Route118's actual-modulus deletion.

Formal selector factors `s,h` likewise carry no independent progression geometry: after grouping by their actual product `q=sh`, their cancellation is exactly `c_R(q)`.

The decisive fixed-target obstruction is untouched: `q=1`, `(d,N)=1` has no gcd left to exploit, and after the square-root collar it is the same two-Möbius hard slice identified by Routes111/117/121. Any genuine improvement now needs new cancellation for that fixed-target two-sign correlation, or a theorem for locally restricted Möbius progressions that is strong enough to survive the isolated `q=1` atom. Goldbach remains open.
