# G822 RESULT — mask-aware h-Poisson after G790 coherent contraction exactly reassembles the G718/G789 hard collar

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g822-260901`  
Logical session: `s_c80162d19ffb6d3e65416852`

## Verdict

\[
\boxed{\textbf{PASS: EXACT REASSEMBLY, NO NEW ACTIVE-COLLAR SAVING}}
\]

G822 performs the operation that G790 deliberately did not perform: after the complete G790 prime-Fourier / primitive-projector contraction, it keeps the `h`-sum linear, retains the exact inducing-lift mask `(h,s)=1`, and Poisson-sums `h` before any positive restoration in `h` or in the contracted divisor shell.

The result is exact and decisive:

> **The mask-aware h-Poisson transform of the G790 coherently contracted reciprocal-divisor kernel is exactly the G718 mask-aware projector/Ramanujan state, and after the frozen G571 descendant reassembly it is exactly the G789 active-subset state.**

In particular, if the G790 divisor complement is written

\[
r=vD,
\]

then masked h-Poisson produces

\[
\boxed{D\mid N-vku,\qquad j=vk,\qquad q=s vD,}
\]

with Poisson weight

\[
\boxed{\frac Hs\,c_s(k)\,\widehat W\!\left(\frac{Hj}{q}\right).}
\]

Writing

\[
g=(s,k),\qquad s=gw,\qquad k=g\ell,
\]

gives

\[
\boxed{(q,j)=vg,\qquad q/(q,j)=wD,}
\]

and the exact arithmetic coefficient, after including the physical lift coefficient `1/phi(s)` and removing the common factor `H`, is

\[
\boxed{
\frac{\mu(r)c_s(k)}{s\phi(s)\phi(v)}
=
\frac{\mu(wD)}{vg}
\frac{\mu(v)v}{w\phi(v)\phi(w)}.
}
\]

This is precisely G718 equation (718.18). The old inducing-lift Mobius sign is not recreated: `mu(w)` comes only from the Ramanujan factor `c_s(k)` produced by the literal `(h,s)=1` mask.

After centering the true incidence modulus `D` and writing `D=xy`, one obtains exactly G789's active-subset kernel. With the full frozen G571 descendants restored,

\[
\boxed{
q=A t c v g w x y,
\qquad
j=A v g\ell,
\qquad
\Gamma=A v g,
}
\]

so the G789 hard collar is unchanged:

\[
\boxed{
\Gamma x>J(\log N)^{-B},
\qquad
t c w y\ll H(\log N)^B,
\qquad J=Q/H.
}
\]

Thus coherent G790 contraction does **not** create a smaller active collar when followed by mask-aware h-Poisson. It exactly changes basis back to the already hostile-certified mask-aware state space.

The genuine new ingredient in G790 is therefore not a modified h-Poisson geometry. It is the decision to stay in the coherently contracted inverse-prime representation and apply the prime-Kloosterman theorem there, before returning to the h-Poisson incidence coordinate. The G790 fixed-power saving and the G789 hard-collar reduction are two different continuations of the same exact linear object; they may not be multiplied as independent savings without a new joint argument.

\[
\boxed{\textbf{M2 remains pending integration/audit. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen inputs and evidence status

G822 directly checked the frozen/hash-valid results:

- G790 RESULT SHA-256 `4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252`;
- G718 RESULT SHA-256 `56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`;
- G789 RESULT SHA-256 `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`.

The exact G571 descendant formulas and G742 pre-Poisson cell were also read. No unfinished sibling output is used positively.

No external analytic theorem is needed for the new G822 claim. The result is exact finite Fourier/CRT/Ramanujan algebra plus attachment to already frozen project theorems. Hence no new primary-source theorem import is required.

---

## 2. Starting point: G790 after coherent contraction, before positivity

Work first on the clean near-primitive state. Let

\[
q=s r,
\qquad
(s,r)=1,
\qquad
r\text{ odd squarefree},
\qquad
u=p_1p_2.
\]

On one legal smooth h-localizer cell, write the h-weight as `W(h/H)`. G790 proves the exact primitive-centered kernel

\[
\mathcal K_r(z)
=
\mu(r)
\sum_{D\mid r}
\frac1{\phi(r/D)}
 e_D\!\left(\overline{r/D}\,\bar z\right).
\tag{822.1}
\]

Set

\[
v:=r/D,
\qquad r=vD.
\]

For the physical argument

\[
z=s\nu\overline{Nh},
\]

(822.1) becomes

\[
\boxed{
\mathcal K_r(s\nu\overline{Nh})
=
\mu(r)
\sum_{vD=r}
\frac1{\phi(v)}
 e_D\!\left(\bar v\,Nh\,\overline{s\nu}\right).
}
\tag{822.2}
\]

The exact physical inducing-lift coefficient preceding the primitive character packet is `1/phi(s)` (up to the frozen smooth lift selector and other fixed external cell factors). Therefore the relevant clean arithmetic packet is

\[
\boxed{
\frac{\mu(r)}{\phi(s)}
\sum_{vD=r}\frac1{\phi(v)}
\sum_{h\in\mathbb Z\atop(h,s)=1}
W(h/H)
 e_D\!\left(\bar v N h\overline{s\nu}\right).
}
\tag{822.3}
\]

All sums in the G790 contraction are finite. No triangle inequality has been used in (822.2)--(822.3). Thus it is legal to apply h-Poisson termwise in the exact divisor expansion while retaining the complete signed sum.

**Classification:** exact reformulation of frozen G790 plus the hostile-certified lift coefficient/mask.

---

## 3. Exact masked h-Poisson lemma

Let `(D,s)=1` and let `A` be any integer. With

\[
e_m(x):=e^{2\pi i x/m},
\qquad
\widehat W(\xi)=\int_{\mathbb R}W(x)e(-x\xi)\,dx,
\]

the periodic function

\[
1_{(h,s)=1}e_D(Ah)
\]

has period `Ds`. Its finite Fourier transform is

\[
\boxed{
\sum_{x\bmod Ds\atop(x,s)=1}
 e_D(Ax)e_{Ds}(-kx)
=
D\,1_{k\equiv As\ (D)}c_s(k).
}
\tag{822.4}
\]

Indeed CRT separates the `D` coordinate, which gives the displayed congruence, from the reduced `s` coordinate, which gives the Ramanujan sum `c_s(k)`.

Finite Fourier expansion followed by ordinary Poisson therefore gives

\[
\boxed{
\sum_{h\in\mathbb Z\atop(h,s)=1}
W(h/H)e_D(Ah)
=
\frac Hs
\sum_{k\equiv As\ (D)}
 c_s(k)
\widehat W\!\left(\frac{Hk}{Ds}\right).
}
\tag{822.5}
\]

The sign convention in the Fourier transform may replace `k` by `-k`; since `c_s(-k)=c_s(k)`, this changes only the harmless naming of the dual variable. G822 uses the convention matching G718.

**Classification:** proved_lemma.

---

## 4. Applying the lemma to the G790 divisor kernel

In (822.3), for one state `r=vD`, take

\[
A\equiv \bar v N\overline{s\nu}\pmod D.
\]

Then

\[
As\equiv \bar v N\bar\nu\pmod D.
\]

Hence the masked Poisson congruence is

\[
\boxed{
k\equiv \bar v N\bar\nu\pmod D,}
\tag{822.6}
\]

or equivalently

\[
\boxed{D\mid N-vk\nu.}
\tag{822.7}
\]

Define

\[
\boxed{j:=vk.}
\tag{822.8}
\]

Since `q=s vD`,

\[
\boxed{
\frac{Hk}{Ds}=\frac{Hj}{q}.
}
\tag{822.9}
\]

Therefore the G790 packet after mask-aware h-Poisson is exactly

\[
\boxed{
H\mu(r)
\sum_{vD=r}
\frac1{s\phi(s)\phi(v)}
\sum_k
c_s(k)
\widehat W\!\left(\frac{Hj}{q}\right)
1_{D\mid N-j\nu},
\qquad j=vk,
}
\tag{822.10}
\]

up to the fixed external tensor/localizer/descendant coefficients suppressed in (822.3).

Two structural consequences are immediate.

1. The lift `s` does **not** multiply the common frequency. It enters through `c_s(k)` and the dual localizer. Thus the obsolete `j=svk` geometry does not reappear.
2. On the unit layer, (822.6) gives `(k,D)=1`. Hence a zero dual frequency can occur in the critical state only when `D=1`; for `D>1` the zero mode is absent.

**Classification:** proved exact h-Poisson transform of the coherently contracted G790 kernel.

---

## 5. Ramanujan/gcd state: literal equality with G718

Put

\[
g:=(s,k),
\qquad
s=gw,
\qquad
k=g\ell.
\tag{822.11}
\]

Because the physical modulus is squarefree, all displayed factors are squarefree and pairwise coprime where required. Since `(k,D)=1`,

\[
(\ell,wD)=1.
\tag{822.12}
\]

For squarefree `s`,

\[
\boxed{c_s(k)=\mu(w)\phi(g).}
\tag{822.13}
\]

Now

\[
q=s vD=g w vD,
\qquad
j=vk=vg\ell.
\]

Therefore

\[
\boxed{(q,j)=vg,}
\qquad
\boxed{q/(q,j)=wD.}
\tag{822.14}
\]

This is exactly G718's distinction between the physical reduced modulus `wD` and the true incidence modulus `D`.

The coefficient in (822.10), after removing the common factor `H`, is

\[
\frac{\mu(r)c_s(k)}{s\phi(s)\phi(v)}.
\]

Using `r=vD`, `s=gw`, and (822.13),

\[
\begin{aligned}
\frac{\mu(r)c_s(k)}{s\phi(s)\phi(v)}
&=
\frac{\mu(v)\mu(D)\mu(w)}
{g w\phi(w)\phi(v)}\\
&=
\boxed{
\frac{\mu(wD)}{vg}
\frac{\mu(v)v}{w\phi(v)\phi(w)}
}.
\end{aligned}
\tag{822.15}
\]

If

\[
G=(q,j)=vg,
\qquad
R_0=q/G=wD,
\]

then (822.15) is literally G718 equation (718.18):

\[
\boxed{
\omega_{v,w}
=
\frac{\mu(R_0)}G
\frac{\mu(v)v}{w\phi(v)\phi(w)}.
}
\tag{822.16}
\]

Thus the G790 coherent divisor complement `v=r/D` is exactly the G718 primitive-projector/common-frequency divisor after h-Poisson. Coherent contraction did not destroy that state; it hid it inside the reciprocal-divisor kernel until the h-transform was taken.

**Classification:** proved exact identification with frozen G718.

---

## 6. Centering and active-subset expansion

Let

\[
M:=N-j\nu.
\]

The true incidence is `D|M`. On exact unit support, the principal multiplicative baseline is `1/phi(D)`, so the centered factor is

\[
\Pi_D^\circ(M)
:=
1_{D\mid M}-\frac1{\phi(D)}.
\tag{822.17}
\]

Separating the `mu(D)` already present in (822.15), the clean centered coefficient becomes

\[
\boxed{
\frac{\mu(v)\mu(w)}{s\phi(v)\phi(w)}
\mu(D)\Pi_D^\circ(M).
}
\tag{822.18}
\]

For `D=xy`, define

\[
\Delta_p(M)=1_{p\mid M}-\frac1{p-1},
\qquad
\Delta_x(M)=\prod_{p\mid x}\Delta_p(M).
\]

Then the exact CRT identity is

\[
\boxed{
\mu(D)\Pi_D^\circ(M)
=
\sum_{xy=D\atop x>1}
\mu(x)\Delta_x(M)
\frac{\mu(y)}{\phi(y)}.
}
\tag{822.19}
\]

Equations (822.18)--(822.19) are precisely the clean `A=t=c=1` specialization of G789 equations (789.5)--(789.6).

**Classification:** proved exact reassembly into the frozen G789 active-subset kernel.

---

## 7. Full G571 descendants and exact recovery of the G789 collar

G790 performs its coherent contraction **inside one fixed legal descendant cell**. Its character/Fourier contraction acts on the primitive character / first-prime coordinates; the target-gcd and coprimality descendant labels remain external. Therefore the exact G571 descendant reparameterization may be restored after (822.19) without changing the derivation.

Use G789's notation for the complete mask-aware state:

\[
q=A t c v g w D,
\qquad
k=g\ell,
\qquad
j=A v g\ell,
\qquad
\Gamma:=A v g.
\tag{822.20}
\]

The true incidence is

\[
\boxed{D\mid N/A-vg\ell\nu,}
\tag{822.21}
\]

and the exact state coefficient is the G789 coefficient

\[
\boxed{
\frac{\mu(A)\mu(t)\mu(v)\mu(w)}
{tc\,s\phi(v)\phi(w)}
\mu(D)
\left(1_{D\mid N/A-vg\ell\nu}-\frac1{\phi(D)}\right).
}
\tag{822.22}
\]

No physical sign is used twice. In particular:

- `mu(v)mu(D)=mu(r)` is the G790 primitive-conductor sign before the active split;
- `mu(w)` is newly generated by the mask Ramanujan sum and is not an inducing-lift Mobius sign;
- the exact G571 `mu(A)mu(t)` and Route125/kappa/root-number factors remain external until their certified use;
- no positive h-restoration occurs before (822.20)--(822.22).

Now write `D=xy`. Frozen G789 proves arbitrary-fixed-log deletion of

\[
\Gamma x\le J(\log N)^{-B},
\qquad J=Q/H,
\tag{822.23}
\]

with all exact descendants restored. Therefore every survivor satisfies

\[
\boxed{\Gamma x>J(\log N)^{-B}.}
\tag{822.24}
\]

But

\[
q=\Gamma t c w x y\asymp Q,
\]

so

\[
\boxed{
 t c w y
=
\frac{q}{\Gamma x}
\ll
H(\log N)^B.
}
\tag{822.25}
\]

Equations (822.24)--(822.25) are exactly G789's corrected hard collar (789.13). No factor is gained or lost by doing G790 coherent contraction first.

**Classification:** proved exact attachment to frozen G571/G789; hard collar invariant.

---

## 8. Why G790 and G789 gains must not be double-counted

There are two legitimate continuations after the exact G790 contraction.

### Route A: G790 continuation

Stay in (822.2), sum the physical prime against the inverse-prime phase, use the Korolev--Changa prime-Kloosterman theorem on large divisor moduli, and only then take positive divisor-shell bounds. This is where G790 obtains its candidate fixed-power saving.

### Route B: G822/G718/G789 continuation

Before positive h-restoration, apply masked h-Poisson. Equations (822.4)--(822.16) convert the same reciprocal-divisor shell back into the product-incidence/Ramanujan/gcd state. Centering and active splitting then produce the G789 hard collar.

These are not two independent sources of cancellation. Mask-aware h-Poisson is an exact invertible reorganization of the linear packet. Once one chooses Route B, the G790 prime-Kloosterman bound has not also been earned on the resulting collar. Conversely, once Route A uses positive divisor-shell bounds after the prime estimate, the cross-state linear coherence needed to claim an additional independent G789 gain has been spent.

Therefore G822 certifies the following no-double-count rule:

\[
\boxed{
\text{G790 fixed-power prime estimate}
\quad\text{and}\quad
\text{G789 hard-collar reduction}
\text{ are alternative continuations, not multiplicative savings.}
}
\tag{822.26}
\]

A future theorem could of course exploit both coordinates jointly, but that would be a genuinely new argument and must preserve the exact signs before positivity.

---

## 9. What G822 changes in the project interpretation

### Positive conclusion

The compatibility question is completely resolved: G790 does not conflict with G718/G789. Its coherent contraction is algebraically compatible with the hostile mask repair. If h-Poisson is performed afterward, the exact G718 Ramanujan state and the exact G789 collar reappear with the correct weights.

### Negative conclusion

Coherent contraction alone does not shrink the active hard collar. In particular it does not remove:

- the lift gcd `g=(s,k)` from the effective active factor;
- the passive Ramanujan quotient `w=s/g`;
- the true incidence modulus `D`;
- the active split `D=xy`;
- the full-active face `y=1`;
- the requirement for an extra logarithmic saving on the surviving primitive-character covariance if one follows the h-Poisson route.

### Status of G790

G822 does **not** refute G790's candidate-breakthrough theorem. It isolates where that candidate is genuinely new: the prime-Kloosterman estimate is applied in the reciprocal-prime coordinate **instead of** h-Poisson reassembly. Hostile/integrator audit is still needed for global M2 promotion.

---

## 10. Finite diagnostics

`outputs/G822/CHECKER.py` checks representative exact cases of:

1. the masked finite Fourier identity (822.4);
2. equality of the G790 post-Poisson coefficient with G718's `omega_{v,w}`;
3. the gcd identities `(q,j)=vg` and `q/(q,j)=wD`;
4. the active-subset identity (822.19);
5. the descendant collar algebra `q/(Gamma x)=tcwy`.

Successful output:

```text
PASS masked finite Fourier cases=1377 maxerr=7.406e-13
PASS G790-to-G718 coefficient/gcd cases=288
PASS active-subset identities=771
PASS collar algebra cases=192
G822 EXACT DIAGNOSTICS PASS (finite checks are diagnostic only)
```

The finite checker is diagnostic only. The identities above are proved symbolically.

---

## 11. Claim ledger

| Claim | G822 status |
|---|---|
| G790 coherent reciprocal-divisor kernel | **frozen input** |
| literal `(h,s)=1` retained through Poisson | **PASS** |
| masked finite Fourier transform (822.4) | **NEW PROVED LEMMA** |
| post-G790 incidence `D|N-vk p1p2` | **NEW PROVED LEMMA** |
| common frequency `j=vk`, not `svk` | **NEW PROVED / G718-consistent** |
| Poisson localizer `Hj/q` | **NEW PROVED** |
| Ramanujan state `c_s(k)=mu(w)phi(g)` | **PROVED** |
| `(q,j)=vg`, physical reduced modulus `wD` | **PROVED** |
| G790 coefficient equals G718 `(718.18)` | **PROVED EXACTLY** |
| centered incidence equals G789 clean state | **PROVED EXACTLY** |
| full G571 descendants restore G789 state | **PROVED ATTACHMENT** |
| G789 collar changes after G790 contraction | **NO** |
| G789 collar exactly reassembles | **YES / PROVED** |
| G790 and G789 savings may be multiplied independently | **NO / NOT JUSTIFIED** |
| G790 candidate fixed-power prime route refuted | **NO** |
| globally integrated M2 deletion | **PENDING HOSTILE/INTEGRATOR AUDIT** |
| binary Goldbach | **OPEN** |

---

## Parent-facing reusable statement

> **G822 proves exact compatibility of G790 with the hostile mask-aware frontier.** Write the G790 divisor shell as `r=vD`. Before any positive h-restoration, retain `(h,s)=1` and apply finite Fourier/Poisson modulo `Ds`. The exact transform is `(H/s)c_s(k) \hat W(Hk/(Ds))` with `k == \bar v N \bar u (mod D)`, hence `D | N-vku`. Setting `j=vk` gives `Hk/(Ds)=Hj/q` for `q=svD`. With `g=(s,k)`, `s=gw`, `k=g ell`, one has `c_s(k)=mu(w)phi(g)`, `(q,j)=vg`, and `q/(q,j)=wD`. After including the physical lift coefficient `1/phi(s)`, the G790 shell coefficient becomes exactly `mu(wD)/(vg) * mu(v)v/[w phi(v)phi(w)]`, i.e. G718 (718.18). Centering the true incidence modulus `D` and splitting `D=xy` gives exactly the clean G789 active-subset state. Restoring the frozen G571 descendants yields `q=A t c v g w x y`, `j=A v g ell`, `Gamma=A v g`; therefore the surviving collar is exactly G789's `Gamma x>J L^{-B}`, `tcwy<<H L^B`. Coherent G790 contraction does not shrink or alter the active collar under later h-Poisson; it merely hides the same projector/Ramanujan state in the reciprocal-prime basis. G790's fixed-power prime-Kloosterman estimate is an alternative continuation taken before this reassembly and must not be multiplied with the G789 collar saving without a new joint theorem. M2 is still pending integration/audit and Goldbach remains open.
