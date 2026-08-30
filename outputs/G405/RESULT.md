# G405 RESULT — FS Lemma-2.7 deletes the central part of every later Route162 U1 band

Date: 2026-08-30  
Durable child: `goldbach-g405-260830`  
Logical session: `s_4cb99ef1c78f49d4e82c86b1`

## Verdict

**POSITIVE NEW WHOLE-U1-FIBER ATTACHMENT INSIDE THE CERTIFIED Route162 primitive squarefree H5 root. Hostile duplication is still required before parent promotion. Goldbach remains OPEN.**

Starting directly from Fouvry–Shparlinski 2011, Lemma 2.7, printed p.296, and deriving the power region before reading G396, the exact primitive-squarefree Route125 U1 attachment is

\[
\boxed{
2\beta-\frac34<\tau<1-\beta.
}
\tag{1}
\]

Here `u=pr~N^beta`, the unique Route162 upper prime has `p~N^tau`, and `r~N^{beta-tau}` is the complete signed residual.

Intersecting (1) with the certified Route162 U1 intervals gives a new exact crossover at

\[
\boxed{\beta=\frac9{16}},
\]
where the FS lower line reaches the U1 lower edge. The FS window itself collapses at

\[
\boxed{\beta=\frac7{12}}.
\]

Define

\[
b:=\frac32-2\beta,
\qquad
d:=6\beta-\frac{11}{4},
\qquad
\ell:=2\beta-\frac34,
\qquad
h:=1-\beta.
\]

Then the later U1 deletion map is:

\[
\boxed{
\frac{13}{24}<\beta<\frac{11}{20}:
\quad b\le\tau<h
\text{ is deleted, leaving }h\le\tau\le d;
}
\tag{2}
\]

\[
\boxed{
\frac{11}{20}<\beta<\frac9{16}:
\quad b\le\tau<h
\text{ is deleted, leaving }h\le\tau\le\beta;
}
\tag{3}
\]

and

\[
\boxed{
\frac9{16}<\beta<\frac7{12}:
\quad \ell<\tau<h
\text{ is deleted, leaving }
[b,\ell]\cup[h,\beta].
}
\tag{4}
\]

The last statement applies to U1 on both sides of `beta=4/7`; for `4/7<beta<7/12`, the separate M1/M2 anatomy is **not** included.

All theorem inequalities are fixed-margin statements. Equality lines remain collars.

---

## 1. Primary theorem and raw attachment

Primary source independently inspected before consulting G396:

Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. **150.3** (2011), 285–314, DOI `10.4064/aa150-3-5`.

Primary cached PDF SHA-256:

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

On printed pp.294–296 the source defines

\[
\mathfrak S(a,q,\gamma,L,M,(M_\ell))
=
\sum_{\substack{\ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{m\le M_\ell\\(m,q)=1}}
\gamma_m e_q(a\bar\ell\bar m)
\right|,
\]

with `(a,q)=1`, `L,M<=q`, arbitrary row cutoffs `1<=M_ell<=M`, and an arbitrary complex inner sequence `gamma_m`.

**Lemma 2.7, printed p.296**, states

\[
\boxed{
\mathfrak S
\ll_\varepsilon
\|\gamma\|_\infty q^\varepsilon
\left(LM^{1/2}+q^{1/4}L^{1/2}M\right).
}
\tag{5}
\]

It is pointwise for an arbitrary integer modulus `q`; there is no Goldbach-target average.

At the primitive squarefree Route125 root put

\[
Q=A=N^{1/2},
\qquad
u=pr\asymp N^\beta,
\qquad
P=N^\tau,
\qquad
R=N^{\beta-\tau}.
\]

The nonzero Poisson phase is

\[
e_q(K_j\bar p\bar r).
\]

Take `L=P`, `M=R`, place the complete signed residual in the arbitrary inner coefficient slot, and sum (5) over `q~Q`. After the exact Route125 Poisson frequency/prefactor restoration described below,

\[
\boxed{
\mathcal T_{U1}
\ll
N^{o(1)}
\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right).
}
\tag{6}
\]

The two physical exponents are therefore

\[
\boxed{
E_1=\frac12+\frac\beta2+\frac\tau2,
\qquad
E_2=\frac58+\beta-\frac\tau2.
}
\tag{7}
\]

Hence

\[
E_1<1\iff \tau<1-\beta,
\qquad
E_2<1\iff \tau>2\beta-\frac34,
\]

which proves the raw window (1).

This derivation was completed before G396 was read. G396 later supplied an independent agreement check on the same normalization.

---

## 2. Literal source lengths are automatic on the covered U1 cells

Route162 has

\[
b=\frac32-2\beta.
\]

Every U1 prime satisfies `tau>=b`, while `beta<7/12`. Therefore

\[
2\tau-\beta
\ge2b-\beta
=3-5\beta>0,
\]

so `P>R` with fixed margin.

Inside the FS window,

\[
\tau<1-\beta<\frac12,
\]

hence `P<Q`; then also `R<P<Q`. Thus the exact source hypotheses `L,M<=q` introduce no additional primitive-root boundary.

---

## 3. Exact Route162 U1 intersection and all crossovers

The certified U1 input is:

### `13/24<beta<11/20`

\[
\boxed{b\le\tau\le d},
\qquad
d=6\beta-\frac{11}{4}.
\tag{8}
\]

### `11/20<beta<4/7`

\[
\boxed{b\le\tau\le\beta}.
\tag{9}
\]

### `4/7<beta<7/12`

U1 remains

\[
\boxed{b\le\tau\le\beta}.
\tag{10}
\]

The separate middle-prime M1/M2 shapes coexist only in this last regime and are not U1.

The exact crossover equations are:

\[
b=\ell
\iff
\boxed{\beta=\frac9{16}},
\tag{11}
\]

\[
\ell=h
\iff
\boxed{\beta=\frac7{12}},
\tag{12}
\]

and

\[
d=\beta
\iff
\boxed{\beta=\frac{11}{20}}.
\tag{13}
\]

The first-band endpoint would meet the FS upper line at `beta=15/28`, already below the G405 range:

\[
d=h\iff\beta=\frac{15}{28}.
\]

At the earlier Route162 transition

\[
\beta=\frac{13}{24},
\qquad
12\beta-6=d=\frac12,
\]

so the later U1 formula joins the preceding G396 one-medium geometry continuously.

Consequently:

- `13/24<beta<11/20`: `ell<b<h<d`;
- `11/20<beta<9/16`: `ell<b<h<beta`;
- `9/16<beta<7/12`: `b<ell<h<beta`.

This proves (2)–(4).

---

## 4. Exact residual collars

### 4.1 First later band: `13/24<beta<11/20`

Only the upper U1 collar remains:

\[
\boxed{h\le\tau\le d}.
\tag{14}
\]

Its prime-exponent width is

\[
\boxed{d-h=7\beta-\frac{15}{4}}.
\tag{15}
\]

Since `rho=beta-tau`, the residual exponent lies in

\[
\boxed{
\frac{11}{4}-5\beta
\le\rho\le
2\beta-1.
}
\tag{16}
\]

At `beta=13/24`, this matches the limiting G396 collar: its width is `1/24` and `rho` ranges from `1/24` to `1/12`. As `beta` approaches `11/20`, the lower residual endpoint tends to `0`.

### 4.2 `11/20<beta<9/16`

Only the upper collar remains:

\[
\boxed{h\le\tau\le\beta},
\tag{17}
\]
with width

\[
\boxed{2\beta-1}
\tag{18}
\]
and

\[
\boxed{0\le\rho\le2\beta-1}.
\tag{19}
\]

In particular the genuine fiber `r=1` occurs at `tau=beta`.

### 4.3 `9/16<beta<7/12`

Two U1 collars remain:

\[
\boxed{b\le\tau\le\ell}
\tag{20L}
\]
and

\[
\boxed{h\le\tau\le\beta}.
\tag{20U}
\]

The lower width is

\[
\boxed{\ell-b=4\beta-\frac94},
\tag{21}
\]
which is born at zero width at `beta=9/16` and tends to `1/12` at `7/12`.

Its residual exponent satisfies

\[
\boxed{
\frac34-\beta
\le\rho\le
3\beta-\frac32.
}
\tag{22}
\]

The upper collar is still (17)–(19). At `beta=7/12`, `ell=h=5/12`, so the open FS deletion interval has shrunk to zero.

The same U1 statement holds through the anatomy change at `beta=4/7`. G405 makes no M1/M2 claim.

---

## 5. The new bound upgrades from a favorable tag to the whole U1 fiber

Let `G_{2.7}` be a deterministic union of upper-prime dyadic cells lying a fixed positive distance inside the appropriate covered interval in (2)–(4). For squarefree `u` define

\[
\Omega_{G_{2.7}}(u)
=\#\{p\mid u:p\in G_{2.7}\}.
\]

On fibers with `Omega>0`, use the exact selector

\[
\lambda_p(u)
=
\frac{1_{G_{2.7}}(p)}{\Omega_{G_{2.7}}(u)}.
\tag{23}
\]

Since `sum_{p|u} lambda_p(u)=1` and `kappa(u)=-2kappa(u/p)` for every prime divisor of squarefree `u`, exactly

\[
\boxed{
\kappa(u)
=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
}
\tag{24}
\]

A Route162 U1 fiber has exactly one upper prime because `2b>beta`; all prime factors of its residual lie below the U1 lower edge. Therefore, if its unique upper prime belongs to `G_{2.7}`,

\[
\Omega_{G_{2.7}}(r)=0,
\qquad
\boxed{\lambda_p(pr)=1}.
\]

Every other tag of the same fiber has weight zero. Thus (2)–(4) are **whole-U1-fiber deletions**, not merely tagged-prime estimates. No `omega(u)` multiplicity factor is restored.

This second selector is applied only on the Route162 no-old-good survivor; it does not disturb the already-certified Route158 partition.

---

## 6. Exact Route125 smooth cutoffs and frequency family

The exact post-Poisson amplitude cannot simply be frozen into the arithmetic residual coefficient. The certified G381 bounded-variation argument applies to Lemma 2.7 because Lemma 2.7 uses the same source sum and permits the same row-dependent cutoffs `M_ell`.

For fixed `(q,p,j)`, retain the exact Route125 Fourier amplitude as a function of `r`. Its normalized sup norm plus total variation on `r~R` is polylogarithmic. Abel summation gives a maximal partial sum in `r`, and the maximizing endpoint is encoded by the source's legal `M_p`.

The fixed one-variable arithmetic sequence can therefore contain

\[
\mu^2(r)\kappa(r)
\frac1{1+\Omega_{G_{2.7}}(r)}
\]

and any fixed coprimality restrictions. Its sup norm is `N^{o(1)}` because

\[
|\kappa(r)|=2^{\omega(r)}\le\tau(r)=N^{o(1)}.
\]

Only after the signed inner absolute value is formed do we enlarge the outer prime sum to all integers. Outer prime logarithms and smooth factors are absorbed by partial summation at `N^{o(1)}` cost. No prime powers are introduced.

The Route125 Poisson factor is `F/q`, while the material frequency length is

\[
H\asymp q/F=N^{\beta-1/2+o(1)}.
\]

Thus the main material frequencies satisfy

\[
(HN^\eta)(F/q)=N^\eta,
\]

with `eta` chosen below the fixed exponent margin. The remaining Fourier tail is arbitrary-power small. Therefore (6) includes the complete nonzero-frequency family at the power level.

The fixed even Goldbach target `N` is never averaged.

---

## 7. Nonprimitive numerator descent does not shrink the new window

Let

\[
D=(K_j,q),
\qquad
q=Dq',
\qquad
D=N^{\lambda+o(1)}.
\]

Then

\[
\boxed{
e_q(K_j\overline{pr})
=e_{q'}((K_j/D)\overline{pr}),}
\tag{25}
\]

and the descended numerator is primitive modulo `q'`.

For fixed `j`, only `N^{o(1)}` divisor sectors occur.

If `P<=q'`, then U1 has `R<P`, so Lemma 2.7 is literally legal after descent. The complete descended-modulus family changes the two exponents to

\[
\boxed{
E_1(\lambda)=E_1(0)-\lambda,
\qquad
E_2(\lambda)=E_2(0)-\frac54\lambda.
}
\tag{26}
\]

Positive descent improves both terms.

If `P>q'`, bound the complete descended family trivially by

\[
(Q/D)PRN^{o(1)}.
\]

Its exponent is

\[
\frac12-\lambda+\beta.
\]

Since `P>q'` implies `lambda>1/2-tau`,

\[
\frac12-\lambda+\beta
<\beta+\tau<1
\]

by the raw FS upper inequality `tau<1-beta`. Thus deep descent is also power-saving. No nonprimitive collar is created.

---

## 8. Uniform squarepart attachment

There is a genuine theorem-level squarepart extension, but the primitive-root Route162 U1 list must **not** be naively reused as the squarepart survivor map.

On a fixed physical block write

\[
m=uv^2,
\qquad u=pr,
\qquad V=N^\nu,
\qquad R=N^{\beta-2\nu-\tau}.
\]

For fixed `v`, multiplication of the phase numerator by `\overline{v^2}` preserves primitivity. Applying Lemma 2.7 and then restoring the complete `v~V` family gives

\[
\boxed{
V\left(QPR^{1/2}+Q^{5/4}P^{1/2}R\right)N^{o(1)}.
}
\tag{27}
\]

The exponents become

\[
\boxed{
E_{1,\nu}=\frac12+\frac\beta2+\frac\tau2,
\qquad
E_{2,\nu}=\frac58+\beta-\nu-\frac\tau2.
}
\tag{28}
\]

Thus squarepart restoration is neutral on the first term and improves the second term by `nu`. The analytic power window is

\[
\boxed{
2\beta-2\nu-\frac34<\tau<1-\beta,
}
\tag{29}
\]

subject also to the literal support/source conditions `R>=1`, `P,R<=Q`.

The exact Route125 frequency scale continues to depend on the total physical `m~N^beta`, so there is no hidden extra `V` factor.

Freeze the new good-prime set on the physical `(beta,nu)` block before numerator descent. Then the selector residual coefficient is a fixed one-variable sequence for each fixed `(v,D,G)`, exactly as in the certified Route161 compatibility mechanism. Deep descent after restoring `V` has exponent

\[
\frac12-\lambda+\beta-\nu
<\beta+\tau-\nu<1
\]

on the U1 Lemma-2.7 window.

**Guardrail:** (29) is a uniform analytic squarepart attachment, not a claim that the root intervals (8)–(10) remain the squarepart bad set. The actual `(beta,nu)` survivor geometry must be intersected separately.

---

## 9. The two residual collars isolate two different missing gains

A useful feature of G405 is that after the intersection the two remaining collars are controlled by different failing terms.

### 9.1 Lower collar: only the second FS term fails

On

\[
b\le\tau\le\ell
\qquad(\beta>9/16),
\]

the first term in (6) is already saving. The second term exceeds the target exponent by exactly

\[
\boxed{
\Delta_L(\beta,\tau)
=E_2-1
=\frac{\ell-\tau}{2}.
}
\tag{30}
\]

Therefore the **weakest exact pointwise new gain** is

\[
\boxed{N^{-\Delta_L-\varepsilon}}
\]

on `Q^{5/4}P^{1/2}R`.

The worst lower-collar point is `tau=b`, where

\[
\boxed{
\Delta_{L,\max}=2\beta-\frac98.
}
\tag{31}
\]

This grows from `0` at `beta=9/16` to `1/24` as `beta->7/12`. Hence a clean uniform sufficient target is an additional

\[
\boxed{N^{-1/24-\varepsilon}}
\]

on the second term, with the usual interpretation that only fixed margins below `7/12` are claimed.

If one insists on expressing the improvement solely as a residual gain `R^{-sigma}`, the exact local condition is

\[
\sigma>
\frac{\ell-\tau}{2(\beta-\tau)}.
\tag{32}
\]

The worst limiting value is `1/6`, so `R^{-1/6-epsilon}` is a uniform sufficient residual target for the lower collar.

### 9.2 Upper collar: only the first FS term fails

On every later upper collar

\[
h\le\tau,
\]

the second FS term is already saving. The first term exceeds exponent `1` by

\[
\boxed{
\Delta_U(\beta,\tau)
=E_1-1
=\frac{\tau-h}{2}.
}
\tag{33}
\]

Thus the exact weakest pointwise missing gain is

\[
\boxed{N^{-\Delta_U-\varepsilon}}
\]

on `QPR^{1/2}`.

For `13/24<beta<11/20`, the worst point is `tau=d`:

\[
\Delta_{U,\max}
=\frac12\left(7\beta-\frac{15}{4}\right),
\tag{34}
\]

approaching `1/20` at `11/20`.

For `11/20<beta<7/12`, the worst point is `tau=beta`:

\[
\boxed{
\Delta_{U,\max}=\beta-\frac12,
}
\tag{35}
\]

approaching `1/12` at `7/12`.

Hence a clean uniform sufficient first-term target is

\[
\boxed{N^{-1/12-\varepsilon}}.
\]

Equivalently, a prime-side gain `P^{-1/7-epsilon}` is uniformly sufficient; the worst normalized ratio occurs in the limit `beta=tau=7/12`.

Crucially, **a residual-only gain cannot close the upper collar uniformly**. For every `beta>11/20`, the collar contains `tau=beta`, i.e. `R=1`. Any successful upper-collar theorem must supply cancellation that survives a trivial residual.

This sharply distinguishes the two next obstructions:

- lower collar: a small extra signed-residual gain can in principle suffice;
- upper collar: one needs genuine prime/modulus-side improvement.

---

## 10. Combined continuity with G396

This section is only a consistency/integration check; it was not used to derive (1).

G396 had found the same raw Lemma-2.7 window in the earlier one-medium strip. Combining the two maps gives the continuous picture:

- `15/28<beta<7/13`: the G396 one-medium collar is entirely deleted;
- `7/13<beta<13/24`: delete `b<=tau<h`, leaving `h<=tau<=12beta-6`;
- `13/24<beta<11/20`: G405 deletes `b<=tau<h`, leaving `h<=tau<=d`;
- `11/20<beta<9/16`: G405 deletes `b<=tau<h`, leaving `h<=tau<=beta`;
- `9/16<beta<7/12`: G405 deletes only `ell<tau<h`, leaving both lower and upper U1 collars;
- at `beta=7/12`, `ell=h` and the open Lemma-2.7 window vanishes.

At `beta=13/24`, the old upper endpoint `12beta-6` and the new endpoint `d` are both `1/2`, so there is no artificial discontinuity.

---

## 11. Exact diagnostic checks

Exact rational arithmetic independently verified:

- `b=ell` exactly at `9/16`;
- `ell=h` exactly at `7/12`;
- `d=beta` exactly at `11/20`;
- `d=h` exactly at `15/28`;
- `12beta-6=d=1/2` at `13/24`;
- all three interval orderings used above;
- the full squarepart exponent simplification (28);
- lower worst raw deficit `1/24` and upper worst raw deficit `1/12` at the `7/12` limit;
- sufficient normalized targets `R^{-1/6}` for the lower failing term and `P^{-1/7}` for the upper failing term.

These finite symbolic checks verify algebra only; the infinite estimate is the primary-source theorem attachment plus the certified Route125 weight/selector/descent interfaces.

---

## 12. Claim status and scope

### Literature-dependent / internally proved in G405

1. **Literature:** Fouvry–Shparlinski Lemma 2.7, printed p.296, with exact source variables and hypotheses.
2. **Proved theorem map:** (6)–(7) and raw window (1), derived before reading G396.
3. **Proved exact geometry:** all later U1 intersections (2)–(4), including the new `9/16` lower-bound switch and `7/12` collapse.
4. **Proved selector upgrade:** every covered U1 prime cell deletes the complete U1 `u`-fiber, not one tag.
5. **Proved smooth-weight legality:** exact Route125 cutoffs reduce to the FS source class by the certified bounded-variation/Abel `M_ell` interface; all material frequencies are restored.
6. **Proved descent ledger:** arbitrary numerator gcd descent creates no new gap.
7. **Proved squarepart analytic attachment:** (27)–(29), with the explicit guardrail against reusing the root anatomy as a squarepart survivor map.
8. **Proved obstruction quantification:** exact lower/upper collar deficits (30)–(35) and the fact that residual-only cancellation cannot uniformly solve the upper collar.

### Not proved

G405 does **not** delete:

- T0 ultra-smooth fibers;
- M1 or M2;
- the lower U1 collar after `9/16` without a new gain;
- the upper U1 collar;
- arbitrary original physical-modulus overlap outside the reduced Route125 interface;
- the complete H5 strip or the Goldbach conjecture.

**Goldbach remains OPEN.**
