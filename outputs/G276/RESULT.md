# G276 RESULT — selector convolution orders do not remove the fixed-target unit fibre

## Verdict

**Negative certificate / proved algebraic no-go for convolution reordering.**

For the selector factorization

\[
\nu_R=b_R*a_R=b_R*h_R*\mu=(b_R*h_R)*\mu,
\]

all associative/commutative convolution orders were audited, together with the natural cross-side gcd coordinate change. None produces a new theorem-facing form with two genuinely long independent averaging variables while eliminating the hard unit selector fibre.

The strongest new structural point is that opening `q=sh` into separate selector variables does **not** enlarge the Möbius-BV range: the progression modulus and length remain exactly

\[
\frac d{(d,sh)}=\frac d{(d,q)},\qquad X=\frac N{sh}=\frac Nq.
\]

Thus the Route118 Type-I deletion is invariant under this coordinate change. The alternative order `h_R*mu=a_R` only hides the unit fibre inside rough Möbius; the available one-variable Fourier cancellation then incurs an unavoidable `N^{1/2}` loss under the natural Fourier/Cauchy pairing with the reflected prime sequence. The third binary grouping `(b_R*mu)*h_R` is worse: on the entire `R`-rough sector, `(b_R*mu)(t)=mu(t)` exactly.

Goldbach is not closed.

## Averaging source

**No new macroscopic averaging source exists in these coordinate changes.**

The exact fully opened identity is

\[
\boxed{
\mathcal P_R(N)
=
\sum_{dk+shm=N}
\mu(d)\mu(s)\mu(m)(\log k)
1_{s\le R}1_{P^+(h)\le R}.
}
\tag{G276.1}
\]

Three groupings are relevant:

\[
\mathcal P_R(N)
=
\sum_{dk+su=N}\mu(d)\mu(s)a_R(u)\log k,
\tag{G276.2}
\]

\[
\mathcal P_R(N)
=
\sum_q c_R(q)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k,
\tag{G276.3}
\]

and, with `e_R=b_R*mu`,

\[
\mathcal P_R(N)
=
\sum_{dk+th=N}\mu(d)e_R(t)h_R(h)\log k.
\tag{G276.4}
\]

In (G276.2), a cross-side gcd change gives a small exact simplification. Put

\[
g=(d,s),\qquad d=g\alpha,\qquad s=g\beta.
\]

On nonzero Möbius terms, `g,alpha,beta` are pairwise coprime and squarefree, and

\[
\mu(d)\mu(s)=\mu(\alpha)\mu(\beta).
\]

The additive equation becomes

\[
\alpha k+\beta u=N/g,
\tag{G276.5}
\]

so `g|N` and `g beta<=R`. The shared gcd sign is removed, but the new target family is only the deterministic divisor family `N/g` with `g<=R=N^{o(1)}`. For fixed `(g,alpha,beta)`, all solutions lie on one lattice line

\[
k=k_0+\beta t,\qquad u=u_0-\alpha t.
\tag{G276.6}
\]

Hence the Diophantine equation contributes only one free solution parameter. The selector-derived variables `g,beta` are subpower, not a macroscopic second averaging family.

After the Route118 signed tail, the compressed selector variable satisfies

\[
q=1\quad\text{or}\quad R<q\le Q_A,
\qquad
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\]

So the same conclusion holds in (G276.3): the selector itself supplies no polynomial-length averaging variable.

## Fixed-N audit

Fixing the even target `N` remains fatal throughout.

### 1. Compressed order `(b_R*h_R)*mu`

The support gap `c_R(q)=0` for `2<=q<=R` leaves the exact atom `q=1`. Its contribution is

\[
\boxed{
U(N)=
\sum_{dk+m=N}\mu(d)\mu(m)\log k
=
\sum_{d,k}\mu(d)\mu(N-dk)\log k.
}
\tag{G276.7}
\]

After the certified square-root Möbius-BV collar, this is the Route111/121 fixed-target two-Möbius hard slice, up to the negligible endpoint `m<=R`.

### 2. Rough order `b_R*a_R`

Here the atom is syntactically hidden in

\[
a_R=h_R*\mu,
\]

but Route109 only gives one-variable Fourier cancellation for `a_R`. For fixed `s`, set

\[
T_s(N)=\sum_{u<N/s}a_R(u)\Lambda(N-su).
\]

Using the Route109 bound

\[
\|S_{a,s}\|_\infty\ll_B \frac{N}{sL^B}
\]

and only the trivial `Lambda(n)<=L`,

\[
\|S_\Lambda\|_1
\le \|S_\Lambda\|_2
\le N^{1/2}L.
\]

Therefore

\[
|T_s(N)|
\ll
\frac{N^{3/2}}{sL^{B-1}},
\]

and even after reciprocal summation over `s<=R`,

\[
\sum_{s\le R}|T_s(N)|
\ll
\frac{N^{3/2}\log R}{L^{B-1}}.
\tag{G276.8}
\]

Compared with the required `N/L`, the loss factor is

\[
N^{1/2}\frac{\log R}{L^{B-2}},
\]

which diverges for every fixed `B`. Thus hiding the atom in `a_R` does not make fixed `N` harmless.

### 3. Grouping `(b_R*mu)*h_R`

Let

\[
e_R(t)=\sum_{s\mid t,\ s\le R}\mu(s)\mu(t/s).
\]

If `P^-(t)>R`, the only divisor `s<=R` is `1`, so

\[
\boxed{e_R(t)=\mu(t).}
\tag{G276.9}
\]

For squarefree `t` more generally,

\[
e_R(t)=\mu(t)\#\{s\mid t:s\le R\},
\tag{G276.10}
\]

so the internal Möbius terms reinforce rather than cancel. This grouping supplies no new fixed-target cancellation theorem.

### 4. Fully opened order

Keeping `h` long does not change the progression geometry. With `q=sh`, `g=(d,q)`, `d=ga`, `q=gb`, one gets

\[
a k+b m=N/g,
\qquad
(a,b)=1,
\]

and the progression modulus is exactly

\[
a=d/(d,q).
\]

Hence maximal Möbius-BV reaches exactly the same actual-modulus range as Route118. Treating `h,k` as independent instead forces

\[
m=\frac{N-dk}{sh}
\]

with the divisor spike `1_{sh\mid N-dk}`; this is a factorization of a fixed polynomial value, not a macroscopic common-shift average.

No examined coordinate change averages `N` over an interval. The only target variation is `N/g` with `g|N` and `g=N^{o(1)}`-bounded.

## Quantitative ledger

Let

\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3)=N^{o(1)}.
\]

The required final scale is

\[
\boxed{o(N/L).}
\]

Imported, parent-certified selector ledger:

- `c_R(q)=0` for `2<=q<=R`.
- Signed high-`q` tail:
  \[
  q>Q_A,
  \qquad
  Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)},
  \]
  contributes `O_A(NL^{-A})`.
- Reciprocal coefficient norms:
  \[
  \sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
  \qquad
  \sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
  \]
- For `X_q=N/q`, the certified maximal Möbius-BV Type-I range is
  \[
  \frac d{(d,q)}
  \le
  \frac{X_q^{1/2}}{(\log X_q)^B}.
  \]
  Opening `q=sh` leaves both this modulus and `X_q` unchanged.
- At `q=1`, the collar threshold is
  \[
  d\le N^{1/2}L^{-B}.
  \]
  After deleting it, the hard range has `d>N^{1/2}L^{-B}` and consequently
  \[
  k<N/d<N^{1/2}L^B.
  \]
- The `m<=R` difference between the exact `q=1` prime-face slice and the Route111 `m>R` residual is bounded trivially by
  \[
  \sum_{m\le R}|\Lambda(N-m)|\le RL=o(N/L).
  \]
- The `b_R*a_R` Fourier route gives only (G276.8), larger than the target by a factor `N^{1/2}` up to logarithms.

No signed aggregate was replaced by termwise absolute values as a proof step toward closure. The absolute/Cauchy calculation in (G276.8) is explicitly a quantified failure certificate.

## Primary-source ledger

### External theorem actually used for the certified collar geometry

**M. Ram Murty and Akshaa Vatwani, “A remark on a conjecture of Chowla,” J. Ramanujan Math. Soc. 33 no. 2 (2018), 111–123. Proposition 3, printed p. 115.**

The proposition states that for every fixed `A>0` there is `B=B(A)>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\bmod q}
\max_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv a\pmod q}}\mu(n)
\right|
\ll_A \frac{x}{(\log x)^A}.
\]

Audit points:

- **Residues:** maximum over all residue classes `a mod q`; no primitive/reduced-residue condition.
- **Endpoints:** maximum over all `y<=x`, so Abel/partial summation with varying physical endpoint is legal.
- **Weights:** theorem is for unweighted `mu`; logarithmic/smooth weights require Abel summation and their total variation ledger.
- **Modulus range:** `q<=x^{1/2}/(log x)^B` with `B` depending only on the requested fixed `A`.
- **Uniformity:** the displayed maxima provide uniformity in residue and endpoint; parameters may vary with `N` provided they remain inside the theorem range.
- **Fixed versus averaged target:** the theorem averages moduli, not Goldbach targets; it does not by itself solve the fixed-`N` two-Möbius slice.
- **Attribution:** Murty–Vatwani identify this as cf. Corollary 1 of H. Siebert and D. Wolke, *Math. Z.* 122 (1971), 327–341. The original Siebert–Wolke paper was not present in the local literature archive, so the exact checked statement here is Murty–Vatwani Proposition 3.

No other external theorem is newly invoked by G276; Routes109/111/118/120/121/122 are imported as the task's parent-certified project context.

## Reusable statement

### Lemma — selector convolution-order no-free-lunch

Let

\[
b_R(s)=\mu(s)1_{s\le R},
\qquad
h_R(h)=1_{P^+(h)\le R},
\qquad
a_R=h_R*\mu,
\]

and `nu_R=b_R*h_R*mu`. In the reflected prime-selector convolution `Lambda ⊕ nu_R`:

1. **Compression `b_R*h_R`:** the selector unit fibre `(s,h)=(1,1)` becomes the exact `q=1` term
   \[
   \sum_{dk+m=N}\mu(d)\mu(m)\log k.
   \]
2. **Compression `h_R*mu=a_R`:** the unit fibre is hidden inside `a_R`, but the available one-variable Fourier bound for `a_R`, paired with the reflected prime factor by Fourier/Cauchy, loses `N^{1/2}` and cannot reach `o(N/L)`.
3. **Compression `b_R*mu=e_R`:** on every `R`-rough integer `t`, `e_R(t)=mu(t)` exactly; for squarefree `t`, all contributing divisor terms have the same sign.
4. **No compression:** after writing `q=sh`, the actual progression modulus and ambient length are exactly `d/(d,q)` and `N/q`; hence opening the selector factors does not enlarge the maximal Möbius-BV range.
5. **Cross-side gcd change:** `g=(d,s)` removes the shared sign but forces `g|N`, giving only the fixed divisor targets `N/g` with `g<=R=N^{o(1)}` and one lattice-line parameter for each coefficient tuple.

Therefore associative/commutative reordering of the selector Dirichlet convolutions, with or without the natural gcd coordinate change, does not itself produce two new genuinely long independent averaging variables or eliminate the fixed-target two-Möbius obstruction. Any successful continuation must prove a genuinely new **nonlocal cross-fibre fixed-`N` cancellation theorem** mixing the unit fibre with selector-correction fibres across different additive shares. Route121 rules out same-share cancellation on selector-retained shares.

This lemma is a no-go for coordinate change alone; it is **not** a lower bound and does not rule out a specially weighted global cross-`q` theorem.

## Goldbach

**OPEN.**
