# G405 TRACE — FS Lemma-2.7 through Route162 U1

Date: 2026-08-30  
Durable child: `goldbach-g405-260830`  
Logical session: `s_4cb99ef1c78f49d4e82c86b1`

## T00 — protocol / independence

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G405.md` first. The task explicitly required deriving the raw Fouvry–Shparlinski Lemma-2.7 window independently before combining with G396. I therefore inspected the primary FS pages and derived the window in T02–T03 before reading `outputs/G396/RESULT.md`.

No Lean/lake command was run. No push was performed. All temporary files were kept under `outputs/G405` and are removed before freeze.

## T01 — primary source

Primary source inspected directly:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314, DOI 10.4064/aa150-3-5.

Cached primary PDF:

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`

Printed pp.294–296 were independently inspected, including visual rendering of the exact reciprocal bars.

The source defines

\[
\mathfrak S(a,q,\gamma,L,M,(M_\ell))
=
\sum_{\substack{\ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{m\le M_\ell\\(m,q)=1}}
\gamma_m e_q(a\bar\ell\bar m)
\right|,
\]
with `(a,q)=1`, `L,M<=q`, arbitrary `1<=M_ell<=M`, and arbitrary complex inner sequence `gamma_m`.

**Lemma 2.7, printed p.296** states

\[
\boxed{
\mathfrak S
\ll_\epsilon
\|\gamma\|_\infty q^\epsilon
\left(LM^{1/2}+q^{1/4}L^{1/2}M\right).
}
\tag{T01.1}
\]

It is pointwise in the modulus, valid for arbitrary integer `q`, and requires no target average.

## T02 — theorem map before reading G396

On the primitive squarefree Route125 peeled layer, put

\[
Q=A=N^{1/2},\qquad u=pr\asymp N^\beta,
\qquad P=N^\tau,\qquad R=N^\rho,
\qquad \rho=\beta-\tau.
\]

After Poisson in `f`, the nonzero phase is

\[
e_q(K_j\bar p\bar r),
\]
where the fixed Goldbach target is contained in `K_j`; no target averaging is introduced.

Use FS Lemma 2.7 with

\[
L=P,\qquad M=R,
\]
putting the whole signed residual in the arbitrary inner coefficient. Summing the pointwise source bound over the complete modulus family `q~Q` gives, for one material frequency,

\[
\boxed{
QPR^{1/2}+Q^{5/4}P^{1/2}R
}
\tag{T02.1}
\]
up to `N^{o(1)}`.

The exact Route125 Poisson prefactor/frequency ledger is restored later in T07; it adds no polynomial power.

## T03 — raw power window independently derived

Substitute `Q=N^{1/2}` and `R=N^{\beta-\tau}` in (T02.1):

\[
E_1
=\frac12+\tau+\frac{\beta-\tau}{2}
=\boxed{\frac12+\frac\beta2+\frac\tau2},
\]

\[
E_2
=\frac58+\frac\tau2+\beta-\tau
=\boxed{\frac58+\beta-\frac\tau2}.
\]

Therefore

\[
E_1<1\iff \tau<1-\beta,
\]

\[
E_2<1\iff \tau>2\beta-\frac34.
\]

Hence the independently derived fixed-power Lemma-2.7 window is

\[
\boxed{
2\beta-\frac34<\tau<1-\beta.
}
\tag{T03.1}
\]

Only after reaching (T03.1) did I read G396. G396 independently contains the same window, so the raw normalization agrees.

For every Route162 U1 fiber below `beta<7/12`, the upper prime is larger than the residual:

\[
2\tau-\beta\ge2b-\beta=3-5\beta>0,
\qquad b:=\frac32-2\beta.
\]

Inside (T03.1), `P<Q` automatically because `1-beta<1/2`; and `R<P<Q`, so the source length hypotheses are automatic with fixed margin.

## T04 — certified Route162 U1 input

Read the certified Route162 anatomy only after the raw theorem window was fixed.

Define

\[
a=3\beta-\frac32,
\qquad b=\frac32-2\beta,
\qquad d=6\beta-\frac{11}{4},
\]
and the FS lines

\[
\ell=2\beta-\frac34,
\qquad h=1-\beta.
\]

Route162 U1 intervals are:

1. `13/24<beta<11/20`:
   \[
   \boxed{b\le\tau\le d}.
   \]
2. `11/20<beta<4/7`:
   \[
   \boxed{b\le\tau\le\beta}.
   \]
3. `4/7<beta<7/12`:
   U1 is still
   \[
   \boxed{b\le\tau\le\beta},
   \]
   while separate M1/M2 shapes also exist. They are not U1 and are not merged into this audit.

## T05 — exact crossover algebra

Exact crossovers:

\[
b=\ell
\iff
\frac32-2\beta=2\beta-\frac34
\iff
\boxed{\beta=\frac9{16}}.
\tag{T05.1}
\]

\[
\ell=h
\iff
2\beta-\frac34=1-\beta
\iff
\boxed{\beta=\frac7{12}}.
\tag{T05.2}
\]

The Route162 first-band upper endpoint satisfies

\[
d=h\iff\beta=\frac{15}{28},
\]
which is already below the G405 range, so throughout `13/24<beta<11/20` one has `h<d`.

Also

\[
d=\beta\iff\boxed{\beta=\frac{11}{20}},
\tag{T05.3}
\]
so the U1 upper endpoint changes continuously from `d` to `beta` there.

At the earlier anatomy boundary,

\[
12\beta-6=d=\frac12
\quad\text{at}\quad
\beta=\frac{13}{24},
\]
which matches the end of G396's earlier one-medium interval.

The exact orderings are therefore:

### `13/24<beta<11/20`

\[
\boxed{\ell<b<h<d}.
\]

### `11/20<beta<9/16`

\[
\boxed{\ell<b<h<\beta}.
\]

### `9/16<beta<7/12`

\[
\boxed{b<\ell<h<\beta}.
\]

At `beta=7/12`, `ell=h=5/12`; the open Lemma-2.7 power window collapses.

## T06 — exact U1 deletions and residual collars

Intersecting the certified U1 ranges with (T03.1) gives:

### A. `13/24<beta<11/20`

New whole-U1 deletion:

\[
\boxed{b\le\tau<h=1-\beta}.
\]

Residual upper collar:

\[
\boxed{h\le\tau\le d}.
\tag{T06.1}
\]

Its width and residual exponent range are

\[
d-h=7\beta-\frac{15}{4},
\]

\[
\boxed{
\frac{11}{4}-5\beta
\le \rho=\beta-\tau
\le 2\beta-1.
}
\]

### B. `11/20<beta<9/16`

New whole-U1 deletion:

\[
\boxed{b\le\tau<h=1-\beta}.
\]

Residual upper collar:

\[
\boxed{h\le\tau\le\beta},
\tag{T06.2}
\]
with width `2beta-1` and

\[
\boxed{0\le\rho\le2\beta-1}.
\]

Thus `r=1` is genuinely present in the residual U1 anatomy from this band onward.

### C. `9/16<beta<4/7`

The lower FS line has crossed the U1 lower edge. The theorem deletes only

\[
\boxed{\ell<\tau<h}.
\]

Two collars remain:

\[
\boxed{b\le\tau\le\ell}
\tag{T06.3L}
\]
and
\[
\boxed{h\le\tau\le\beta}.
\tag{T06.3U}
\]

The lower-collar width is

\[
\ell-b=4\beta-\frac94,
\]
with

\[
\boxed{
\frac34-\beta\le\rho\le a=3\beta-\frac32.
}
\]

The upper collar again has width `2beta-1` and `0<=rho<=2beta-1`.

### D. `4/7<beta<7/12`

The U1 formula is unchanged:

\[
\boxed{\ell<\tau<h}
\]
is deleted and the same two U1 collars (T06.3L)–(T06.3U) remain.

This says nothing about M1 or M2. Their variables and residual geometry are distinct.

## T07 — exact selector and Route125 smooth-weight restoration

The Lemma-2.7 estimate first controls a selected upper-prime tag. To make it a whole-U1-fiber statement, on each fixed `beta` block choose a deterministic union `G_{2.7}` of upper-prime dyadic cells lying a fixed positive distance inside the relevant intersection in T06.

For squarefree `u`, let

\[
\Omega_{G_{2.7}}(u)=\#\{p\mid u:p\in G_{2.7}\},
\]

\[
\lambda_p(u)=\frac{1_{G_{2.7}}(p)}{\Omega_{G_{2.7}}(u)}
\quad\text{when }\Omega_{G_{2.7}}(u)>0.
\]

Since `sum_{p|u} lambda_p(u)=1` and `kappa(u)=-2kappa(u/p)` on squarefree support,

\[
\kappa(u)=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
\tag{T07.1}
\]

Every U1 fiber has exactly one upper prime because `2b>beta`; its residual has only tiny factors, all below `b`, so it contains no `G_{2.7}` prime. Hence for `u=pr` with the unique upper prime selected,

\[
\boxed{\lambda_p(pr)=1}.
\]

All other tags of the same U1 fiber receive zero weight. Therefore every U1 fiber whose unique upper prime lies in a covered cell is deleted as a whole fiber, with no `omega(u)` loss.

For the exact Route125 weight, the hostile-certified G381 bounded-variation interface applies verbatim to Lemma 2.7 because Lemma 2.7 is a bound for the same source sum with the same arbitrary variable cutoffs `M_ell`. For fixed `(q,p,j)`, retain the exact post-Poisson amplitude as a function of `r`, Abel-sum in `r`, and choose the maximizing source cutoff `M_p`. The fixed arithmetic sequence may contain

\[
\mu^2(r)\kappa(r)\frac1{1+\Omega_{G_{2.7}}(r)}
\]
plus fixed coprimality restrictions; its sup norm is `N^{o(1)}`.

Only after the inner signed absolute value is formed is the outer prime set enlarged to all integers. Outer logarithms/smooth weights cost only `N^{o(1)}` at the power level.

Poisson contributes `F/q`; the material frequency length is

\[
H\asymp q/F=N^{\beta-1/2+o(1)}.
\]
Truncating at `HN^eta` gives

\[
(HN^\eta)(F/q)=N^\eta,
\]
with `eta` chosen below the fixed theorem margin; the remaining Fourier tail is arbitrary-power small by smooth decay. Thus (T02.1) is the complete nonzero-frequency power ledger, not a one-frequency artifact.

The target `N` stays fixed throughout.

## T08 — exact nonprimitive descent

Let the phase numerator have

\[
D=(K_j,q),\qquad D=N^{\lambda+o(1)},
\qquad q=Dq'.
\]

Then exactly

\[
e_q(K_j\overline{pr})
=e_{q'}\left((K_j/D)\overline{pr}\right),
\]
with primitive numerator modulo `q'`.

For fixed `j`, `D|K_j`, so the number of divisor sectors is `N^{o(1)}`.

If `P<=q'`, then U1 has `R<P`, so both source lengths satisfy `P,R<=q'` and Lemma 2.7 applies. The complete descended-modulus powers improve to

\[
E_1(\lambda)=E_1(0)-\lambda,
\qquad
E_2(\lambda)=E_2(0)-\frac54\lambda.
\tag{T08.1}
\]

If `P>q'`, use the trivial complete descended family

\[
\ll (Q/D)PRN^{o(1)},
\]
whose exponent is

\[
E_{\rm deep}=\frac12-\lambda+\beta.
\]
Since `P>q'` means `lambda>1/2-tau`,

\[
E_{\rm deep}<\beta+\tau<1
\]
precisely by the raw upper Lemma-2.7 inequality `tau<1-beta`.

Thus arbitrary numerator descent introduces no new gap inside the G405 window.

## T09 — squarepart attachment that is actually uniform

On a fixed physical squarepart block write

\[
m=uv^2,
\qquad u=pr,
\qquad V=N^\nu,
\qquad R=N^{\beta-2\nu-\tau}.
\]

For fixed `v`, the phase is

\[
e_q(K_j\overline{v^2}\bar p\bar r).
\]
Because `v` is a unit modulo the reduced modulus, it only multiplies the numerator by a unit. Apply Lemma 2.7 for each fixed `v` and restore the full `V` family. This gives

\[
\boxed{
V\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right)N^{o(1)}.
}
\tag{T09.1}
\]

The physical exponents are

\[
\boxed{
E_{1,\nu}=\frac12+\frac\beta2+\frac\tau2
}
\]
(the `nu` powers cancel exactly), and

\[
\boxed{
E_{2,\nu}=\frac58+\beta-\nu-\frac\tau2.
}
\]

Hence the analytic squarepart Lemma-2.7 window becomes

\[
\boxed{
2\beta-2\nu-\frac34<\tau<1-\beta,
}
\tag{T09.2}
\]
plus the literal source-length/support conditions `P,R<=Q`, `R>=1`.

So squarepart restoration never worsens the root window: the first term is neutral and the second improves by `nu` (equivalently the lower FS line moves downward by `2nu`). Exact Route125 frequency normalization uses the total physical `m` scale `N^beta`, so no hidden second `V` occurs.

The selector is legal if `G_{2.7}=G_{beta,nu}` is frozen on the physical `(beta,nu)` block before descent; then the inner sequence is a fixed one-variable sequence for each fixed `(v,D,G)` exactly as in certified Route161. Deep descent remains saving on U1 cells because restoring `V` gives

\[
E_{\rm deep,sq}=\frac12-\lambda+\beta-\nu
<\beta+\tau-\nu<1.
\]

**Scope warning:** Route162's displayed U1 bad intervals are certified only on the primitive squarefree root. Equation (T09.2) is a uniform theorem-level squarepart attachment, but it must be intersected with the actual `(beta,nu)` survivor anatomy; one may not mechanically substitute `beta-2nu` into the root Route162 list.

## T10 — isolated next theorem deficits

The two residual collars are clean one-term failures.

### Lower collar (`tau<=ell`)

Here the first Lemma-2.7 term is saving and only the second term is critical. Its excess exponent is

\[
\boxed{
\Delta_L(\beta,\tau)
=E_2-1
=\frac{\ell-\tau}{2}
=\frac{2\beta-\tau-3/4}{2}.
}
\tag{T10.1}
\]

Thus the exact weakest pointwise extra gain on the second term is any factor

\[
N^{-\Delta_L-\epsilon}.
\]

On the whole lower collar the worst point is `tau=b`, where

\[
\boxed{
\Delta_{L,\max}=2\beta-\frac98.
}
\tag{T10.2}
\]

This grows from `0` at `beta=9/16` to the limiting `1/24` at `beta=7/12`. Therefore a uniform `N^{-1/24-epsilon}` improvement of the second FS term would close every lower U1 collar up to fixed margins below `7/12`.

If the improvement is specifically a residual gain `R^{-sigma}`, the exact local requirement is

\[
\sigma>
\frac{\ell-\tau}{2(\beta-\tau)}.
\]
The worst value tends to `1/6` at `(beta,tau)=(7/12,b)`, so `R^{-1/6-epsilon}` is a clean uniform sufficient target for the lower collar.

### Upper collar (`tau>=h`)

Here the second Lemma-2.7 term is saving and only the first term is critical. Its excess is

\[
\boxed{
\Delta_U(\beta,\tau)
=E_1-1
=\frac{\tau-h}{2}
=\frac{\beta+\tau-1}{2}.
}
\tag{T10.3}
\]

Thus the exact weakest pointwise extra gain on the first term is

\[
N^{-\Delta_U-\epsilon}.
\]

For `13/24<beta<11/20`, the worst point is `tau=d`, giving

\[
\Delta_{U,\max}
=\frac12\left(7\beta-\frac{15}{4}\right),
\]
which approaches `1/20` at `11/20`.

For `11/20<beta<7/12`, the worst point is `tau=beta`, giving

\[
\boxed{
\Delta_{U,\max}=\beta-\frac12,
}
\]
which approaches `1/12` at `7/12`.

A uniform `N^{-1/12-epsilon}` gain on the first term is therefore sufficient across all later upper U1 collars. Equivalently, a uniform prime-side factor `P^{-1/7-epsilon}` would suffice, since the worst normalized ratio occurs at `beta=tau=7/12`.

A residual-only gain cannot close the upper collar uniformly: for every `beta>11/20` the collar includes `tau=beta`, hence `R=1`. The next upper-collar mechanism must therefore produce genuine prime/modulus cancellation that survives a trivial residual.

## T11 — combined continuity with G396, only after raw derivation

After T03 was independently fixed, G396 was read. Its earlier one-medium result is perfectly continuous with G405:

- `15/28<beta<7/13`: G396 deletes the whole one-medium collar;
- `7/13<beta<13/24`: G396 deletes `b<=tau<h` and leaves `h<=tau<=12beta-6`;
- at `beta=13/24`, `12beta-6=d=1/2`;
- G405 continues with `b<=tau<h` deleted for `13/24<beta<9/16`, with the U1 upper endpoint changing from `d` to `beta` at `11/20`;
- at `beta=9/16`, the new lower collar is born because `b=ell`;
- for `9/16<beta<7/12`, only the central U1 window `ell<tau<h` is deleted;
- at `beta=7/12`, `ell=h`, so the open Lemma-2.7 window disappears.

This continuity check is not used to derive the G405 exponents.

## T12 — exact finite diagnostics

Dependency-free exact-rational Python checks returned:

```text
G405 exact crossover/order/squarepart ledger: PASS
crossovers: d=u 15/28; d=beta 11/20; b=FS-lower 9/16; FS window collapses 7/12; c=d at 13/24
lower collar max raw deficit at 7/12: 1/24
upper collar max raw deficit at 7/12: 1/12
uniform residual exponent for lower T2 at endpoint: 1/6
uniform P exponent for upper T1 at endpoint: 1/7
```

These checks are arithmetic diagnostics only; the theorem proof is the primary-source interface plus T02–T10.

## T13 — source fingerprints

- `00_RESEARCH_PROTOCOL.md` SHA-256: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G405.md` SHA-256: `22A8E37FFCEC25A27D9DB4B1B0D4210A653680EBCB41CDAD4423F6A9A38E2A78`
- G381 exact weight audit SHA-256: `C763B78F0B62417A76E487C764120DEFCE6BE0F4D2174ADEB76D75FB55ED0AF9`
- Route153 synthesis SHA-256: `02DD9B8B361CC7A6B11B870A7DD49BED8679894AE67D02E0A7F67393CFB2A025`
- Route160 synthesis SHA-256: `CFABC5A3ABACE276CD0D1E7FE246B8AC22B01605121B55AA0C85912D90367A61`
- Route161 synthesis SHA-256: `94C9CDA8B5CDBE8366308E46FAD85A432634379E81FBB33FAA6D31438E17EE82`
- Route162 synthesis SHA-256: `F59E827CE58928B8C8F1CD55132967BEEEED5D185DB73386BAACCD4CC1757A5D`
- G396 RESULT SHA-256: `06DB11E147FCC3E209399543280A0E1E680F93B0DAC29D09723DA25ABFFCD8E8`
- Route165 synthesis SHA-256: `DAF49A971590105B38A3770EE0FFBB9DB52217554A250C0ECBC41F956B747F91`

## T14 — scope

G405 concerns only the Route162 **U1** one-upper-prime survivor shape and its uniform theorem-level squarepart attachment. It does not delete T0, M1, M2, original nonreduced physical-modulus anatomy, or the full H5 strip.

Equality lines are retained as transition collars unless another certified theorem covers them with its own margin.

Goldbach remains OPEN.

## T15 — freeze record

Final frozen `RESULT.md` SHA-256:

`6D97E59F48637A6479C250D27EFAA7D4F1A3FCB05C8D910081A03321CCD3877F`

Pre-completion checks passed: exact two-file scope, UTF-8/control-character validation, `git diff --check`, and secret scan.

Durable `child-complete` accepted with the same completion hash.
