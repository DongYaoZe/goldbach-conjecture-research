# G404 TRACE — remaining one-medium collar / signed residual absorption

Date: 2026-08-30
Durable child: `goldbach-g404-260830`
Logical session: `s_e3e5b80cb9c993820c75d5f4`

## 0. Protocol and task

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G404.md` before mathematical work. The task is the post-G396 candidate residual

\[
\frac7{13}<\beta<\frac{13}{24},\qquad
1-\beta\le \tau\le 12\beta-6,
\qquad Q=N^{1/2},\ P=N^\tau,\ R=N^{\rho},\ \rho=\beta-\tau.
\]

The requested benchmark is a Baker-compatible replacement

\[
QP^{11/12}R\rightsquigarrow QP^{11/12}R^{1-\sigma},
\]

with

\[
\sigma>\frac{12\beta-6-\tau}{12(\beta-\tau)}.
\]

G396 shows the worst required value tends to `1/24` as `beta -> 13/24^-`.

No target averaging over the fixed even Goldbach integer `N` is allowed. `r` may be prime. No Lean/lake and no push.

## 1. Project inputs read

Read:

- `outputs/G396/RESULT.md`, SHA-256 `06db11e147fcc3e209399543280a0e1e680f93b0dac29d09723da25abffcd8e8`;
- `synthesis/PARENT_ROUTE_162_certified_selector_compressed_H5_survivor_anatomy.md`, SHA-256 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`;
- `outputs/G375/RESULT.md`, for the earlier literature/interface search. G404 is not an independent duplicate, so this was legal.

Inherited guardrails:

1. this is only the selector-compressed primitive squarefree one-medium anatomy `u=pr`;
2. `r` is short but need not have any useful internal factor; it may be prime;
3. G396's FS Lemma-2.7 method already deletes `tau<1-beta`;
4. the surviving collar is exactly the range above;
5. the Baker first term is already power-saving on every fixed-margin cell below `beta=13/24`; the critical loose black-box term is the second term `QP^(11/12)R`.

## 2. Primary-source audit

### Baker 2012

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372.

Cached primary PDF:
`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`
SHA-256:
`2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.

Independently inspected the proof, not only Theorem 2:

- Heath–Brown decomposition: printed pp.361–362, equations (2.24)–(2.25). Type-II blocks have divisor-bounded coefficients, product `MN ~ x`, and after symmetry `x^(1/2) <= N <= x^(2/3)` when Baker takes lambda=1/3.
- Lemma 9, printed p.363:
  \[
  |S_{II}(q,a)|\ll q^{1/8+\epsilon}(MN)^{1/2}J_M(q)^{1/8}J_N(q)^{1/8}
  \]
  for `M,N<=q`, primitive numerator. Baker explicitly notes the prime-modulus restriction in Garaev's source plays no role.
- Lemma 10, printed p.363:
  \[
  \sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\epsilon.
  \]
- Lemma 11, printed pp.363–364, follows by Holder from Lemmas 9–10.
- Theorem 2, printed p.352, and proof pp.362–364.

Critical observation from the proof: the displayed `QP^(11/12)` term is genuinely forced by the Type-II range. Baker's Type-I Case 2 before the final common envelope is bounded by

\[
Q^{9/8}P^{3/4}+Q^{11/10}P^{4/5},
\]

not intrinsically by `QP^(11/12)`. Therefore one may safely leave Type I as Baker estimates it and attack only Type II jointly with `r`.

### Fouvry–Shparlinski 2011

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Cached PDF SHA-256:
`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Independently inspected Corollary 2.6 and Lemma 2.7, printed pp.295–296. Lemma 2.7 is exactly the G396 input

\[
S(a,q,\gamma,L,M,(M_\ell))
\ll \|\gamma\|_\infty q^\epsilon
(LM^{1/2}+q^{1/4}L^{1/2}M),
\]
for `L,M<=q`.

### Bettin–Chandee

Primary source `outputs/G333/bettin_chandee_source.tex`, SHA-256
`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.
Theorem 1 was re-read. It is generic trilinear Kloosterman-fraction technology already used by Route135; it does not by itself use the prime/residual structure needed here.

### Maynard

Primary PDF `outputs/G347/sources/maynard_2006.08250.pdf`, SHA-256
`561508e19cd9b56a8cbb68be5c238b213f58aa3973dbec3eb201b7834ad56f4c`.
Re-read Propositions 5.1–5.4. Their factorization is of the physical progression modulus, not of the varying residual inside the reciprocal product. No new direct G404 attachment was found there.

### Current 2026 literature checked

Also checked the current interfaces of:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA, published 21 Aug 2026;
- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311;
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177.

These are strong complete-Kloosterman or progression-discrepancy results. The direct G404 kernel is the incomplete reciprocal product `e_q(A overline{rp})`. Completing one variable introduces an extra Fourier/Kloosterman variable and does not turn the varying inverse residual into an interval variable in the cited theorems. No positive result below relies on these sources.

The withdrawn DRZ arXiv:2601.00292v1 is not used.

## 3. First new step: do not freeze the residual before Baker

The naive Route139/G396 Baker mapping fixes `r`, applies a prime theorem in `p`, and only afterwards pays

\[
\sum_{r\sim R}|\kappa(r)|=R N^{o(1)}.
\]

Instead, first replace the genuine prime weight `log p` by `Lambda(p)` plus the prime-power correction, and apply Baker's own Heath–Brown decomposition to the `p` variable.

For one Type-II block write

\[
p=mn,\qquad m\sim M_0,\quad n\sim N_0,
\qquad M_0N_0\asymp P,
\]
with

\[
P^{1/2}\lesssim N_0\lesssim P^{2/3},\qquad M_0\le N_0.
\]

The reciprocal phase with the signed residual is

\[
e_q(A\overline{rmn}).
\]

Absorb the entire residual into the shorter HB factor:

\[
u=rm,\qquad U=RM_0,\qquad V=N_0.
\]

The new coefficient is a Dirichlet-convolution block

\[
c_u=\sum_{rm=u}\kappa(r)a_m\,(\text{one-variable smooth/tensor factors}).
\]

Since `|kappa(r)|<=tau(r)` and Baker's `a_m` is divisor-bounded,

\[
|c_u|\le u^{o(1)}.
\]

This does not assume `r` has a nontrivial factor and is equally valid for prime `r`.

The exact G396/Route125 smooth weights and `log p/log(pr)` normalization are first separated by the already-certified smooth Mellin/tensor interface. For a Mellin mode, for example,

\[
m^{it}=(u/r)^{it}=u^{it}r^{-it},
\]
so after absorption the coefficient remains one-variable in `u`. Thus the HB product cutoff does not create a hidden `u,n` coefficient coupling.

## 4. Reusable Baker-energy lemma

From Baker Lemmas 9 and 10 alone, for `U,V<=Q` and divisor-bounded coefficients,

\[
\sum_{q\sim Q}\max_{(a,q)=1}
\left|
\sum_{u\sim U}\sum_{v\sim V\atop(uv,q)=1}
\alpha_u\beta_v e_q(a\overline{uv})
\right|
\]

is

\[
\ll N^{o(1)}\Big(
Q^{9/8}(UV)^{3/4}
+Q U^{3/4}V
+Q UV^{3/4}
+Q^{7/8}UV
\Big).
\tag{T4.1}
\]

Derivation: Lemma 9 gives the pointwise factor
`Q^(1/8)(UV)^(1/2) J_U^(1/8) J_V^(1/8)`. Holder over `q` contributes `Q^(3/4)`, and Lemma 10 gives

\[
(\sum J_U)^{1/8}\ll N^{o(1)}(U^{1/4}Q^{1/8}+U^{1/2}),
\]

and similarly for `V`; expanding the product gives exactly the four terms above.

No positivity, Cauchy-first loss of `kappa(r)`, or target average is introduced.

## 5. Length check in the G404 collar

Write

\[
N_0=N^\eta,\qquad \tau/2\le\eta\le2\tau/3.
\]

Then

\[
V=N^\eta,\qquad U=N^{\beta-\eta},\qquad UV=N^\beta.
\]

On the full collar,

\[
V\le N^{1/3},
\]
while

\[
U\le N^{\beta-\tau/2}
\le N^{3\beta/2-1/2}<N^{5/16}.
\]

Hence both are comfortably below `Q=N^(1/2)`, so Baker's literal `U,V<=q` condition is legal on the primitive branch.

## 6. Four physical exponents

Applying (T4.1) gives

\[
E_A=\frac9{16}+\frac{3\beta}{4},
\]

\[
E_B(\eta)=\frac12+\frac{3\beta}{4}+\frac\eta4,
\]

\[
E_C(\eta)=\frac12+\beta-\frac\eta4,
\]

\[
E_D=\frac7{16}+\beta.
\]

The worst eta endpoints are

\[
E_B\le\frac12+\frac{3\beta}{4}+\frac\tau6,
\qquad
E_C\le\frac12+\beta-\frac\tau8.
\]

At the limiting boundary `beta=13/24`, the four hostile landmarks are respectively

\[
\frac{31}{32},\qquad
\frac{95}{96},\qquad
\frac{63}{64},\qquad
\frac{47}{48}.
\]

Thus all Type-II material is power-saving throughout the open collar.

## 7. Exact sigma envelope

The four-term Type-II bound can be written uniformly in the requested Baker-compatible form

\[
\boxed{
\mathcal T_{II}
\ll N^{o(1)} QP^{11/12}R^{37/48}.
}
\tag{T7.1}
\]

Equivalently

\[
\boxed{\sigma=11/48.}
\]

To see this without decimal optimization, first envelope the HB factor range as

\[
Q^{9/8}(PR)^{3/4},
\quad QP^{11/12}R^{3/4},
\quad QP^{7/8}R,
\quad Q^{7/8}PR.
\]

Compare each with `QP^(11/12)R^(37/48)`:

1. first term requires `P^8R>=Q^6`, i.e. `beta+7tau>=3`; from `tau>=1-beta`, the margin is `4-6beta>0`;
2. second term is stronger by `R^(-1/48)`;
3. third term requires `P^2>=R^11`, i.e. `13tau>=11beta`; from `tau>=1-beta`, this is exactly implied by `beta<=13/24`;
4. fourth requires `P^4R^11<=Q^6`, i.e. `11beta-7tau<=3`; at `tau=1-beta` this follows from `beta<5/9`.

The third term is limiting: at the formal endpoint `(beta,tau)=(13/24,11/24)`, its effective residual exponent is exactly `sigma=11/48`. Thus `11/48` is the sharp uniform sigma certified by this four-term envelope; no claim of global optimality is made.

This is far larger than G396's required limiting `1/24`.

## 8. Type-I restoration

Do not apply the joint trick where it is unnecessary. Restore `r` absolutely in Baker's Type-I pieces.

Baker Type-I Case 1 gives

\[
Q^{11/10}P^{4/5}R,
\]
with exponent

\[
E_{I,1}=\frac{11}{20}+\beta-\frac\tau5.
\]

This is largest at `tau=1-beta`, where

\[
E_{I,1}\le\frac7{20}+\frac{6\beta}{5}<1
\]
for every fixed margin below `beta=13/24`.

Baker's actual Type-I Case-2 term before its loose common envelope is

\[
Q^{9/8}P^{3/4}R,
\]
with

\[
E_{I,2}=\frac9{16}+\beta-\frac\tau4
\le\frac5{16}+\frac{5\beta}{4}\le\frac{95}{96}+o(1).
\]

Therefore Type I does not reopen the collar.

## 9. Prime powers

Replacing the prime log weight by `Lambda` introduces only prime powers. Trivially, after all `q,r` families their scale is

\[
QRP^{1/2}N^{o(1)},
\]
with exponent

\[
E_{pp}=\frac12+\beta-\frac\tau2
\le\frac{3\beta}{2}<\frac{13}{16}.
\]

Hence they are harmless.

## 10. Nonprimitive phase descent

Let `D=(Aj,q)=N^lambda`, `q=Dq'`. After exact descent the new numerator is primitive modulo `q'`.

If `U,V<=q'`, apply the same lemma to the descended family. The four positive powers of `Q` decrease respectively by `9lambda/8`, `lambda`, `lambda`, and `7lambda/8`; descent only helps.

If `q'<max(U,V)`, then since `U<N^(5/16)` and `V<N^(1/3)`, necessarily `lambda>1/6`. A trivial bound for the complete descended modulus family is

\[
(Q/D)UV N^{o(1)}
=N^{1/2-\lambda+\beta+o(1)}
<N^{1/3+\beta+o(1)}<N^{7/8+o(1)}.
\]

The divisor family in `D` and the Route125 material-frequency family cost only `N^{o(1)}` as in G396. No fixed-target average is introduced.

## 11. Finite/exact checks

Created `outputs/G404/check_g404.py`.

It checks:

- exact coefficient-by-residue equality before/after `u=rm` absorption on several finite moduli;
- exact limiting landmarks `31/32,95/96,63/64,47/48`;
- exact algebra for the `11/48` envelope;
- the G396 required sigma is `<1/24` throughout sampled rational open cells;
- all Type-I, Type-II, and prime-power exponents are `<1` on a dense exact-rational hostile scan.

Output at draft time:

```
exact absorption identity: PASS
sampled minimum effective sigma: 91/396 0.2297979797979798
uniform certified sigma: 11/48 0.22916666666666666
G396 required limiting sigma: 1/24 0.041666666666666664
limiting energy landmarks: 31/32, 95/96, 63/64, 47/48
G404 checks passed
```

The sampled minimum lies above `11/48` because the exact endpoint is excluded; analytically the limiting third term gives exactly `11/48`.

## 12. Status before freeze

The mathematical conclusion is a **positive theorem-interface lemma / candidate component closure**, conditional only on the stated G396/Route162 starting anatomy and the already-used smooth/gcd restoration interfaces. It should receive an independent hostile duplicate before parent promotion because the new step changes where the residual is inserted inside Baker's proof.

It closes the post-G396 **one-medium collar only**. It does not delete the all-tiny core, squarepart roots outside the primitive squarefree anatomy, the whole H5 exterior, or Goldbach.

Goldbach remains OPEN.
