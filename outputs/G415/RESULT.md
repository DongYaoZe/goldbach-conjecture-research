# G415 RESULT — blind hostile PASS of G404 Baker Type-II signed-residual absorption

Date: 2026-08-30
Durable child: `goldbach-g415-260830`
Logical session: `s_1a6e5a6d62709b5c7c6ffb36`

## Verdict

\[
\boxed{\textbf{PASS}}
\]

G415 independently reconstructs, **before reading G404**, the same Baker-Heath–Brown signed-residual mechanism and the same uniform residual exponent

\[
\boxed{R^{-11/48}}.
\]

After the blind `PROVISIONAL.md` was frozen, G415 opened G404 and Route172 and found no substantive discrepancy. The one important directional point was already stated correctly by G404: the residual must be absorbed into the **shorter/smaller Heath–Brown Type-II factor**. Absorbing it into the longer factor is source-legal but gives no uniform residual gain at the `P^{1/3}` HB boundary.

Consequently G404's candidate theorem-interface lemma survives an independent hostile duplicate. On the inherited post-Route170 primitive-squarefree one-medium collar

\[
\boxed{
\frac7{13}<\beta<\frac{13}{24},
\qquad
1-\beta\le\tau\le12\beta-6,
}
\]

with

\[
Q=N^{1/2},\qquad P=N^\tau,\qquad R=N^{\beta-\tau},
\]

all Baker Type-II blocks are power-saving after retaining the complete signed residual inside the reciprocal-energy estimate, while Baker's Type-I pieces, prime powers, exact smooth weights, the complete `q` family, material frequencies, and nonprimitive descent are also harmless on every fixed-margin cell.

Thus the **entire primitive-squarefree one-medium anatomy through `beta<13/24` is now hostile-certified deleted**, conditional on the already certified Route158/Route162/Route170 starting interfaces and their inherited transition/zero-mode collars.

This does not delete the separate all-tiny survivor, does not prove complete H5, and does not prove Goldbach.

**Goldbach remains OPEN.**

---

## Blind-freeze discipline

G415 was assigned as a blind hostile duplicate. Before freezing `PROVISIONAL.md`, it did **not** read:

- `outputs/G404/*`;
- Route172;
- any synthesis derived from G404.

Before the blind freeze it independently used only the task-permitted inputs:

- project protocol;
- Routes153, 158, 162 and 170;
- older certified Routes125 and 156 as interface support;
- G381, G396 and G403;
- Baker 2012 primary source.

The independent conclusion was written to `PROVISIONAL.md` and frozen read-only with SHA-256

`05718b27f322fc3e7dd66f7e2454822179208ba42992d290dd4688a8a85e0757`.

Only afterward were G404 and Route172 opened. This preserves the requested blind-duplicate evidentiary value.

---

## Primary-source ledger

Primary source:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arithmetica **156** (2012), 351–372, DOI `10.4064/aa156-4-4`.

G415 independently checked the official primary PDF rather than importing G404's theorem ledger.

Relevant exact source locations:

1. **Theorem 2, printed p.352.** For `Q^{1/2}<=x<=2Q`, Baker proves
   \[
   \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
   \ll
   \left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon.
   \]
2. **Heath–Brown decomposition, printed p.361, equations (2.24)–(2.25).** The `Lambda` sum is decomposed into `O((log x)^6)` Type-I, Type-I' and Type-II blocks.
3. **Baker's Theorem-2 choice `lambda=1/3`, printed p.362.** After exchanging the two Type-II factors when needed, one may write
   \[
   x^{1/3}\ll M\le x^{1/2},
   \qquad
   x^{1/2}\le L\ll x^{2/3},
   \qquad ML\asymp x.
   \]
4. **Lemma 9, printed p.363.** For `M,L<=q` and primitive numerator,
   \[
   S_{II}(q,a)
   \ll q^{1/8+\varepsilon}(ML)^{1/2}
   J_M(q)^{1/8}J_L(q)^{1/8}.
   \]
5. **Lemma 10, printed p.363.** Baker records
   \[
   \sum_{q\sim Q}J_K(q)
   \ll(K^2Q+K^4)K^\varepsilon.
   \]
6. **Lemma 11, printed p.363.** This is Baker's simplified consequence of Lemmas 9–10. Because residual absorption changes the two source lengths, G415 does not use its already-enveloped form; it re-expands Lemmas 9–10 directly.
7. **Proof of Theorem 2, printed pp.363–364.** The actual pre-envelope Type-I pieces are recovered there and audited separately.

No contemporary theorem beyond Baker is needed for the positive conclusion.

---

## Starting collar

Route170 leaves, on the primitive-squarefree one-medium branch,

\[
\frac7{13}<\beta<\frac{13}{24},
\qquad
1-\beta\le\tau\le c:=12\beta-6.
\]

Put

\[
\rho:=\beta-\tau,
\qquad
Q=N^{1/2},\quad P=N^\tau,\quad R=N^\rho,
\qquad PR=N^\beta.
\]

The medium prime is unique in this anatomy. The residual `r` is short but **may itself be prime**; no useful internal factorization is assumed or needed.

The Route125 material nonzero-frequency reciprocal phase has the form

\[
e_q(K_j\overline{pr}),
\]

where the prescribed even Goldbach target remains fixed inside the numerator `K_j`.

---

## Exact HB orientation

Apply Baker's Heath–Brown decomposition to the prime variable `p` after replacing its prime-log weight by the corresponding `Lambda` weight and subtracting proper prime powers separately.

For one Type-II block write

\[
p=mn,
\qquad
m\asymp M=P^\theta,
\qquad
n\asymp L=P^{1-\theta},
\qquad
\frac13\le\theta\le\frac12,
\]

where `m` is the smaller HB factor.

### Correct orientation

Absorb the complete residual into the smaller factor:

\[
\boxed{u=rm},
\qquad
U=RM,
\qquad
V=L,
\qquad
UV=PR=N^\beta.
\]

The phase becomes

\[
e_q(K_j\overline{uv}).
\]

### Reverse orientation

If instead `r` is always absorbed into the larger HB factor `n`, then at the HB boundary `M=P^{1/3}` the smaller reciprocal-energy variable remains exactly `P^{1/3}`. The resulting worst cross term is

\[
Q P^{11/12}R,
\]

which is precisely Baker's old critical second term after absolute residual restoration. Thus the reverse orientation has **no uniform positive residual exponent**.

This is not a defect in G404: G404 already explicitly uses the shorter HB factor. G415's independent optimization confirms that this choice is essential.

---

## Coefficient-collision audit

Let the complete residual coefficient be

\[
\gamma_r
=\mu^2(r)\kappa(r)\times(\text{selector/support factors}),
\qquad
\kappa=\mu*\mu.
\]

On squarefree support,

\[
|\gamma_r|\le|\kappa(r)|\le\tau(r)=N^{o(1)}.
\]

Let `a_m` be the HB coefficient. After the legal smooth/Mellin separations described below, the absorbed coefficient is

\[
\boxed{
 c_u(t)=
 \sum_{rm=u}\gamma_r a_m\,\omega_{r,m,t}.
}
\]

The HB coefficient and every separated twist are divisor/polylogarithmically bounded. Since the number of representations `u=rm` is at most `tau(u)`, one has uniformly

\[
\boxed{|c_u(t)|\le\tau(u)^C(\log N)^C=N^{o(1)}.}
\]

No coefficient collision produces a polynomial loss.

### Selector coupling

Route158's equal-weight theorem-good-prime selector only multiplies the residual coefficient by a bounded one-variable factor such as

\[
(1+\Omega_G(r))^{-1}.
\]

In the one-medium anatomy the selected medium prime is unique and `r` contains no second selected medium prime, so this factor is actually `1` on the theorem-facing decomposition. In either formulation, it stays entirely within `gamma_r`.

### Smooth-weight coupling

The dangerous possibility is that after `u=rm`, a smooth weight depending originally on both HB variables might turn `c_u` into a coefficient depending on `n` as well.

It does not. The original prime localization `p=mn` is first separated by a standard compact Mellin/Fourier partition. For one Mellin mode,

\[
m^{it}=(u/r)^{it}=u^{it}r^{-it},
\]

so the `r^{-it}` factor is absorbed into `c_u`, `u^{it}` remains a legal one-variable twist, and the independent `n` twist stays on the other coefficient. The Route125 total-product smooth dependence becomes a smooth function of

\[
un=rmn=rp,
\]

which is exactly the type of product cutoff already present in Baker's Type-II setup and is removed by bounded variation/partial summation at polylogarithmic cost.

Hence no hidden representation, selector or BV/Abel coupling invalidates the absorbed two-variable theorem interface.

---

## Re-derived two-variable Baker-energy lemma

### Lemma G415-A

Let `U,V<=Q` and let `alpha_u,beta_v` be divisor-bounded complex sequences on smooth dyadic intervals. Then, uniformly in primitive numerators,

\[
\begin{aligned}
&\sum_{q\sim Q}\max_{(a,q)=1}
\left|
\sum_{u\sim U}\sum_{v\sim V\atop(uv,q)=1}
\alpha_u\beta_v e_q(a\overline{uv})
\right|\\
&\quad\ll N^{o(1)}\left(
Q^{9/8}(UV)^{3/4}
+QU^{3/4}V
+QUV^{3/4}
+Q^{7/8}UV
\right).
\end{aligned}
\]

**Proof.** Baker Lemma 9 supplies

\[
Q^{1/8}(UV)^{1/2}J_U(q)^{1/8}J_V(q)^{1/8}
\]

at each modulus. Hölder over `q` contributes `Q^{3/4}`. Lemma 10 gives

\[
\left(\sum_{q\sim Q}J_U(q)\right)^{1/8}
\ll N^{o(1)}\left(U^{1/4}Q^{1/8}+U^{1/2}\right)
\]

and the analogous formula for `V`. Expanding the product gives exactly the four displayed terms. ∎

This is the same theorem-interface lemma G404 derived independently.

---

## Exact source-length ledger

For correct absorption,

\[
\log_N U=\rho+\theta\tau,
\qquad
\log_N V=(1-\theta)\tau.
\]

Since `theta<=1/2` and `tau>=1-beta`,

\[
\log_NU
\le\beta-\frac\tau2
\le\frac{3\beta-1}{2}
<\frac5{16},
\]

while, since `theta>=1/3`,

\[
\log_NV\le\frac{2\tau}{3}<\frac13.
\]

Thus

\[
\boxed{U,V<Q=N^{1/2}}
\]

with large fixed margins throughout the collar. Baker Lemma 9's literal length hypotheses are satisfied; no extrapolation or completion beyond the primary theorem range is needed.

---

## Exact four-term `q`-average

Apply Lemma G415-A with `UV=PR=N^beta`. The exact four-term average is

\[
\boxed{
Q^{9/8}(PR)^{3/4}
+Q U^{3/4}V
+Q U V^{3/4}
+Q^{7/8}PR.
}
\]

Equivalently, if the larger original HB factor has exponent `eta`, `tau/2<=eta<=2tau/3`, then

\[
U=N^{\beta-\eta},\qquad V=N^\eta,
\]

and the physical exponents are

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

At the limiting upper beta the familiar hostile landmarks are

\[
\frac{31}{32},\qquad
\frac{95}{96},\qquad
\frac{63}{64},\qquad
\frac{47}{48}.
\]

All are below `1`; Type II itself is power-saving everywhere in the stated open collar.

---

## Uniform `R^{-11/48}` gain

The stronger task asks to compare the new Type-II family to the old critical Baker second term

\[
B_2:=QP^{11/12}R.
\]

The HB range envelopes the exact four terms by

\[
Q^{9/8}(PR)^{3/4},
\qquad
QP^{11/12}R^{3/4},
\qquad
QP^{7/8}R,
\qquad
Q^{7/8}PR.
\]

Each is bounded by

\[
\boxed{QP^{11/12}R^{37/48}N^{o(1)}}.
\]

Equivalently the whole Type-II contribution gains

\[
\boxed{R^{-11/48}}
\]

relative to `B_2`.

A convenient exact margin ledger after extracting `sigma=11/48` is:

\[
\Delta_A=\frac{\beta+7\tau-3}{48},
\]

\[
\Delta_D=\frac{-11\beta+7\tau+3}{48},
\]

and for the weakest cross branch

\[
\Delta_\times=\frac{-11\beta+13\tau}{48}.
\]

They are nonnegative on the inherited limiting polygon, and the cross margin becomes zero only at

\[
\boxed{
(\beta,\tau)
=\left(\frac{13}{24},\frac{11}{24}\right).
}
\]

At that point

\[
\rho=\frac1{12},
\qquad
\frac{\tau}{24\rho}=\frac{11}{48}.
\]

Thus `11/48` is the exact sharp uniform residual exponent for this four-term comparison. It is much larger than the `1/24` limiting gain previously isolated as sufficient by G396.

---

## Baker Type-I audit from the pre-envelope proof

This is the second place where a black-box use of Baker Theorem 2 would be misleading. Type I need not inherit the critical `QP^{11/12}` term.

From Baker's proof on pp.363–364, the actual pre-envelope Type-I contributions are

\[
Q^{11/10}P^{4/5}
\]

and

\[
Q^{9/8}P^{3/4}.
\]

Restore the residual absolutely. The physical exponents become

\[
\boxed{E_{I,1}=\frac{11}{20}+\beta-\frac\tau5,}
\]

\[
\boxed{E_{I,2}=\frac9{16}+\beta-\frac\tau4.}
\]

Since `tau>=1-beta`,

\[
E_{I,1}
\le\frac7{20}+\frac65\beta<1
\quad\text{for every }\beta<\frac{13}{24},
\]

and

\[
E_{I,2}
\le\frac5{16}+\frac54\beta
<\frac{95}{96}
\]

at the upper limiting beta.

The first Type-I exponent is exactly `1` at the excluded formal corner

\[
\left(\frac{13}{24},\frac{11}{24}\right).
\]

Therefore the strict upper boundary `beta<13/24` is genuine for the complete Baker architecture even though the absorbed Type-II theorem still has saving there.

Type-I' reduces to Type I by Baker's partial summation and costs only logarithms.

---

## Prime-power subtraction

The Heath–Brown identity acts on a `Lambda` sum. Replacing the original genuine-prime logarithmic weight by `Lambda` creates proper prime powers. Their number in a `P`-cell is `P^{1/2+o(1)}`.

Restoring `q` and `r` absolutely gives

\[
\boxed{QRP^{1/2}N^{o(1)}.}
\]

The exponent is

\[
\frac12+\beta-\frac\tau2
\le\frac32\beta<\frac{13}{16}.
\]

Thus prime powers are safely negligible.

---

## Material-frequency ledger

The inherited Route125 material nonzero-frequency scale is

\[
H=N^{\beta-1/2+o(1)}.
\]

The original Poisson prefactor is `H^{-1}` at power level. Baker's reciprocal estimate is applied frequency by frequency.

Truncate at

\[
|j|\le HN^\eta
\]

with `eta` below the fixed theorem margin. The count times the original Poisson prefactor costs only `N^eta`. Frequencies beyond the cutoff are absolutely summable by arbitrary-order smooth Fourier decay after restoring the complete family.

The algebraic gcd descent below is performed **after** the original Poisson formula; it does not alter the original frequency length or replace the prefactor by one associated with the descended modulus.

The inherited `j=0` zero-mode layer remains a separate parent interface. G415, like G404, audits the material nonzero-frequency reciprocal residual supplied by the Route170 starting geometry.

---

## Nonprimitive numerator descent

For one material frequency put

\[
D=(K_j,q),
\qquad q=Dq',
\qquad K_j=DK'_j,
\qquad(K'_j,q')=1.
\]

Then exactly

\[
e_q(K_j\overline{uv})
=e_{q'}(K'_j\overline{uv}).
\]

### Source-legal descended layers

When `U,V<=q'`, apply the same four-term energy theorem at modulus scale `Q/D`. The four terms improve respectively by

\[
D^{-9/8},\qquad D^{-1},\qquad D^{-1},\qquad D^{-7/8}.
\]

Thus descent only helps.

### Deep descended layers

When `q'<max(U,V)`, use the complete trivial descended-family bound

\[
\frac QD UVN^{o(1)}.
\]

Let `s` be the smaller absorbed-variable exponent. Source failure forces

\[
\log_ND>\frac12-\beta+s.
\]

For the correct HB orientation throughout the G415 collar,

\[
s>4\beta-2>2\beta-1.
\]

Hence every deep layer has

\[
\log_ND>\beta-\frac12,
\]

and the trivial family exponent

\[
\frac12-\log_ND+\beta
\]

is strictly below `1`.

For each frequency, exact gcd values are divisors of `K_j` and hence form only an `N^{o(1)}` family. The fixed target is not averaged: after descent Baker's theorem is uniform in the primitive numerator `K'_j`.

G404 used the coarser sufficient observation `log_ND>1/6` in its deep branch. G415's `s`-based formulation is slightly sharper but produces the same conclusion and does not change the region.

---

## Exact comparison with G404 after the blind freeze

After freezing `PROVISIONAL.md`, G415 read G404 and the current Route172 live map.

The two independent derivations agree on every theorem-critical item:

| Item | G404 | G415 blind result | Audit |
|---|---|---|---|
| residual orientation | absorb into shorter HB factor | same | PASS |
| HB range | `P^(1/3)` to `P^(1/2)` shorter factor | same | PASS |
| Baker inputs | Lemmas 9–10, pre-envelope Type I | same | PASS |
| collision coefficient | divisor-bounded `c_u` | same | PASS |
| exact q-average | four symmetric terms | same | PASS |
| source lengths | both `<Q` | same | PASS |
| uniform residual gain | `R^(-11/48)` | same | PASS |
| limiting corner | `(13/24,11/24)` | same | PASS |
| Type-I terms | `Q^(11/10)P^(4/5)R`, `Q^(9/8)P^(3/4)R` | same | PASS |
| prime powers | `QRP^(1/2)` | same | PASS |
| frequency restoration | power-neutral before cutoff | same | PASS |
| nonprimitive descent | good improves, deep trivial | same | PASS |
| fixed N | no target average | same | PASS |
| scope | one-medium primitive-squarefree collar only | same | PASS |

The only extra information from G415 is the explicit hostile check of the **wrong absorption orientation**, which shows why G404's shorter-factor choice is necessary. Because G404 already made that choice, this is a strengthening of the audit trail, not a correction.

Therefore the requested final classification is **PASS**, not CORRECTED POSITIVE.

---

## Finite exact validation

G415 created `outputs/G415/check_g415.py` independently before unblinding.

It verifies:

- 36,982 exact rational `(beta,tau,theta)` cells;
- both source-length inequalities;
- all four exact Type-II terms;
- the extracted uniform `R^{-11/48}` gain;
- Type-I and prime-power exponents;
- deep-descent overlap;
- exact limiting equality at `beta=13/24`, `tau=11/24`, `theta=1/2`;
- the reverse-orientation no-gain boundary;
- 20,000 finite coefficient-collision divisor bounds.

Output:

```text
rational exponent cells checked: 36982
finite coefficient-collision values checked: 20000
worst sampled residual-gain exponent: 2201/9552 = 0.230422948
target uniform exponent: 11/48 = 0.229166667
worst sampled point beta=2599/4800, tau=2201/4800, theta=1/2
exact limiting sharpness: beta=13/24, tau=11/24, theta=1/2 gives 11/48
reverse absorption no-gain check: PASS
G415 finite exact checks: PASS
```

After unblinding, G404's independent checker was also run and passed, including its exact absorption identity and the same limiting `11/48` constant.

The finite calculations are guardrails; the infinite theorem-interface claim rests on the exact symbolic inequalities above and Baker's cited lemmas.

---

## Reusable promoted statement

### Theorem-interface lemma G415-B — hostile-certified Baker HB signed-residual absorption

Assume the hostile-certified Route158/Route162/Route170 primitive-squarefree one-medium starting interface. Let

\[
\frac7{13}<\beta<\frac{13}{24},
\qquad
1-\beta\le\tau\le12\beta-6,
\]

and

\[
Q=N^{1/2},\qquad P=N^\tau,\qquad R=N^{\beta-\tau}.
\]

For every Baker Heath–Brown Type-II block, order the factors so that

\[
P^{1/3}\ll M\le P^{1/2}\le L\ll P^{2/3},
\qquad ML\asymp P,
\]

and convolve the complete signed divisor-bounded residual sequence on `r~R` into the **smaller** HB factor `M`. Then all exact selector/smooth coefficient collisions remain divisor-bounded one-variable coefficients and Baker Lemmas 9–10 imply

\[
\boxed{
\mathcal T_{II}
\ll
QP^{11/12}R^{37/48}N^{o(1)}.
}
\]

Baker's Type-I pieces may be restored absolutely in `r` and satisfy

\[
\mathcal T_I
\ll N^{o(1)}R
\left(Q^{11/10}P^{4/5}+Q^{9/8}P^{3/4}\right)
=o(N)
\]

on every fixed-margin cell. Prime-power subtraction, material-frequency restoration and all exact nonprimitive numerator-gcd layers are also power-saving. Hence the entire post-Route170 primitive-squarefree one-medium collar is deleted.

The uniform `11/48` residual exponent is sharp for this four-term Baker-energy comparison at the formal limiting corner. No assertion is made at the excluded `beta=13/24` Type-I endpoint.

---

## Promotion consequence

Route172 currently lists G404 as a high-value candidate awaiting hostile duplication. G415 supplies the requested blind duplicate.

Accordingly the parent may promote the G404 mechanism to:

> **HOSTILE-CERTIFIED primitive-squarefree one-medium collar closure:** the Route170 survivor
> \[
> 7/13<\beta<13/24,
> \qquad1-\beta\le\tau\le12\beta-6
> \]
> is deleted on every fixed-margin cell by Baker HB signed-residual absorption.

The live H5 obstruction therefore moves past the one-medium branch; the separate all-tiny, M1/M2, squarepart and other parent-tracked branches are unaffected by this child.

## Goldbach

**OPEN.** G415 certifies a theorem-interface deletion inside the current H5 reduction. It does not establish binary Goldbach.
