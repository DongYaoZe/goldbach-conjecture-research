# G560 RESULT — blind hostile replay of G549 high-R KxK affine M1 reduction

Date: 2026-08-31
Durable child: `goldbach-g560-260831`
Logical session: `s_61fb24a0c12ca3e092bf77a0`

## Verdict

\[
\boxed{\textbf{PASS WITH STRUCTURAL STRENGTHENING}}
\]

G560 independently reconstructed the G549 high-quotient affine reduction before reading G549 or Route239/240, froze the blind provisional, and then found substantive agreement after unblinding.

The core G549 statement is correct:

- after hostile-certified Route238, the only fixed-power-critical determinant quotient is
  \[
  \boxed{R=QK^{-o(1)}};
  \]
- on `(a,r)=1`, the determinant solutions form a length-K affine q-chain;
- on the hostile top `R\asymp Q`, resolving `r mod a` creates a genuine `K\times K` affine grid;
- opening the j-square preserves an exact shifted determinant with fixed target `N`;
- the full trivial second moment is `ARK^2`, the diagonal is only `ARK`, and **any fixed power saving over the trivial second moment** is sufficient for M1 deletion on the fixed-power-critical collar.

G560 adds two structural facts not made explicit in G549:

1. the full four-corner b-grid satisfies
   \[
   \boxed{b_{11}b_{22}-b_{12}b_{21}=Nh\ell};
   \]
2. the gcd fiber `(a,r)=e>1` is an exact `(Ke)\times K_R` rectangle with physical mass `QR/e`, and its completely trivial second moment is still `ARK^2`, independent of `e`.

These refinements strengthen the theorem target but do not prove the missing mean-square estimate.

**M1 remains OPEN. Goldbach remains OPEN.**

---

## 1. Blind protocol

Before freezing `PROVISIONAL.md`, G560 did not read:

- `outputs/G549/*`;
- Route239;
- Route240;
- any synthesis derived from them.

It independently used only the task-permitted ancestry:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G560.md`;
- hostile-certified Route238;
- G533 RESULT/TRACE;
- hostile duplicate G548 RESULT;
- G514 RESULT as the determinant ancestor already referenced by Route238.

The blind provisional was frozen read-only with SHA-256

`60b3d13cb265502b715887f9ff8cbb87eccdb5c5cf3479c37956e6742737092c`.

Only afterward were G549 and Routes239/240 opened.

No new external literature theorem is invoked in G560. The new material is exact algebra, counting, and theorem-target bookkeeping.

---

## 2. Starting determinant geometry

The hostile-certified Route238 packet is

\[
\mathfrak D_R(N)
=H\sum_{ab-qr=N}
\alpha_a\beta_b\mu(q)W(a,b,q,r),
\]

with

\[
A:=Q/K,
\qquad a\asymp A,
\qquad b\asymp QK,
\qquad q\asymp Q,
\qquad |r|\asymp R\le Q.
\]

The exact signed/divisor-bounded prime-convolution coefficients `alpha_a`, `beta_b` are retained; the Möbius coefficient `mu(q)` is never replaced by a positive model.

Route238 gives

\[
\mathfrak D_R(N)\ll HQRN^{o(1)}.
\]

Therefore every fixed-power lower collar

\[
R\le QK^{-\rho},\qquad \rho>0\text{ fixed},
\]
is already `K^{-rho}`-subcritical. Hence

\[
\boxed{R=QK^{-o(1)}}
\]
is the only fixed-power-critical quotient geometry.

---

## 3. First and second affine coordinates

Assume first

\[
(a,r)=1.
\]

For fixed `(a,r)`, choose `q_0 mod a` satisfying

\[
q_0r\equiv-N\pmod a.
\]

Then every determinant solution in the q-window is

\[
\boxed{
q=q_0+ja,
\qquad b=b_0+jr,
}
\]
with

\[
j\asymp K.
\]

Now resolve r modulo a. Write

\[
\boxed{r=c+ka,\qquad(c,a)=1.}
\]

The second length is

\[
\boxed{
K_R\asymp\frac Ra=\frac{RK}{Q}.
}
\]

Thus:

- at `R\asymp Q`, `K_R\asymp K`: the hostile top is genuinely `K\times K`;
- throughout `R=QK^{-o(1)}`, `K_R=K^{1-o(1)}`.

The q residue now depends only on c:

\[
q_0c\equiv-N\pmod a.
\]

Let

\[
B_0:=\frac{N+q_0c}{a}.
\]

Then the complete two-coordinate packet is exactly

\[
\boxed{
q_j=q_0+ja,
\qquad
r_k=c+ka,
\qquad
b_{j,k}=B_0+q_0k+cj+ajk.
}
\tag{560.1}
\]

Equivalently,

\[
\boxed{b_{j,k}=B_j+q_jk=C_k+r_kj.}
\tag{560.2}
\]

Every corner satisfies

\[
\boxed{ab_{j,k}-q_jr_k=N.}
\tag{560.3}
\]

This is the exact high-R bilinear affine grid.

---

## 4. Complete determinant/difference identity ledger

For

\[
h:=j_1-j_2,
\qquad
\ell:=k_1-k_2,
\]
one has

\[
\boxed{q_{j_1}-q_{j_2}=ah,}
\tag{560.4}
\]

\[
\boxed{r_{k_1}-r_{k_2}=a\ell,}
\tag{560.5}
\]

\[
\boxed{b_{j_1,k}-b_{j_2,k}=r_kh,}
\tag{560.6}
\]

\[
\boxed{b_{j,k_1}-b_{j,k_2}=q_j\ell.}
\tag{560.7}
\]

At fixed k,

\[
\boxed{
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}=Nh.
}
\tag{560.8}
\]

At fixed j,

\[
\boxed{
r_{k_1}b_{j,k_2}-r_{k_2}b_{j,k_1}=N\ell.
}
\tag{560.9}
\]

The mixed discrete derivative is

\[
\boxed{
 b_{j_1,k_1}-b_{j_1,k_2}-b_{j_2,k_1}+b_{j_2,k_2}
 =ah\ell.
}
\tag{560.10}
\]

Finally, the four b-corners themselves satisfy

\[
\boxed{
 b_{j_1,k_1}b_{j_2,k_2}
 -b_{j_1,k_2}b_{j_2,k_1}
 =Nh\ell.
}
\tag{560.11}
\]

This last identity is a new explicit strengthening of the G549 structural ledger.

No target average is introduced: N is fixed adversarially; h and ell are internal difference variables.

---

## 5. Opening the j-square

For fixed `(a,c,k)`, define

\[
S_{a,c,k}
=
\sum_{j\asymp K}
\mu(q_j)\beta(b_{j,k})W_{a,c,k}(j).
\]

Set

\[
\mathcal M_R
=
\sum_{a\asymp A}
\sum_{c\bmod a,(c,a)=1}
\sum_{k\asymp K_R}
|S_{a,c,k}|^2.
\tag{560.12}
\]

The `(a,c,k)` parametrization is one-to-one with the original `(a,r)` family up to dyadic endpoints, so there are

\[
\asymp AR
\]
outer states.

Opening the square gives the exact signed system

\[
q_1-q_2=ha,
\qquad
b_1-b_2=hr_k,
\qquad
\boxed{q_1b_2-q_2b_1=Nh.}
\tag{560.13}
\]

For fixed `(j_1,j_2)`, the k-variable moves

\[
b_i(k)=B_i+q_ik,
\]
while the determinant `Nh` remains invariant. Thus the k-average is itself an affine chain on the nearby determinant generated by the j-difference.

The exact diagonal `h=0` contributes only

\[
\boxed{
\mathcal M_R^{diag}\ll ARK N^{o(1)}.
}
\tag{560.14}
\]

The completely trivial full second moment is

\[
\boxed{
\mathcal M_R\ll ARK^2N^{o(1)}.
}
\tag{560.15}
\]

---

## 6. Weakest sufficient mean-square theorem

A key point independently reproduced by G560 is that random-scale cancellation is not needed.

One outer Cauchy gives

\[
|\mathfrak D_R^{(1)}|
\ll
H(AR)^{1/2}\mathcal M_R^{1/2}N^{o(1)}.
\tag{560.16}
\]

Therefore, for **any fixed** `delta>0`, the estimate

\[
\boxed{
\mathcal M_R
\ll
ARK^{2-\delta}N^{o(1)}
}
\tag{560.17}
\]
is sufficient. Indeed,

\[
\boxed{
|\mathfrak D_R^{(1)}|
\ll
HQRK^{-\delta/2}N^{o(1)}.
}
\tag{560.18}
\]

On the fixed-power-critical collar

\[
R=QK^{-o(1)},
\]
this is

\[
\boxed{
|\mathfrak D_R^{(1)}|
\ll
Q^2H K^{-\delta/2+o(1)},
}
\tag{560.19}
\]
a genuine fixed-power deletion.

The random/large-sieve second-moment scale

\[
ARK
\]
would correspond to `delta=1` and give `K^{-1/2}`; it is substantially stronger than required.

So the sharp successor theorem is simply:

> obtain any fixed power saving over the trivial off-diagonal of the exact signed affine mean square.

No per-h asymptotic and no square-root cancellation theorem is necessary.

---

## 7. Gcd fibers `(a,r)=e>1`

G549 correctly warns that these fibers must not be silently merged with the primitive face. G560 derives their exact geometry.

Let

\[
e=(a,r)>1.
\]

Solvability forces

\[
\boxed{e\mid N.}
\]

Write

\[
a=ea_0,
\qquad r=er_0,
\qquad N=eN_0,
\qquad(a_0,r_0)=1.
\]

Then

\[
\boxed{a_0b-qr_0=N_0.}
\tag{560.20}
\]

Resolve

\[
r_0=c_0+ka_0,
\qquad q=q_0+ja_0.
\]

The exact packet dimensions are

\[
\boxed{J_e\asymp Ke,}
\tag{560.21}
\]

and

\[
\boxed{K_{R,e}\asymp K_R=RK/Q.}
\tag{560.22}
\]

The b-coordinate is

\[
\boxed{
 b_{j,k}=B_0+q_0k+c_0j+a_0jk.
}
\tag{560.23}
\]

The determinant identities rescale exactly:

\[
\boxed{q_1b_2-q_2b_1=(N/e)h,}
\tag{560.24}
\]

and

\[
\boxed{b_{11}b_{22}-b_{12}b_{21}=(N/e)h\ell.}
\tag{560.25}
\]

For fixed e, the number of outer `(a,r)` states is

\[
\asymp AR/e^2.
\]

Multiplying by the j-length gives physical point mass

\[
\boxed{QR/e.}
\tag{560.26}
\]

Thus every

\[
e\ge K^\eta
\]
is already `K^{-eta}`-subcritical by deterministic counting. Only `e=K^{o(1)}` can remain fixed-power-critical; `e=1` is a complete hard witness.

For fixed e, the completely trivial second moment is

\[
\frac{AR}{e^2}(Ke)^2
=
\boxed{ARK^2},
\tag{560.27}
\]
independent of e.

Hence the uniform weak target

\[
\boxed{
\mathcal M_e(R)\ll ARK^{2-\delta}N^{o(1)}
}
\tag{560.28}
\]
for the small critical gcd layers gives

\[
\boxed{
\mathfrak D_{R,e}
\ll
\frac{HQR}{e}K^{-\delta/2}N^{o(1)}.
}
\tag{560.29}
\]

The sum over `e|N` is harmless through

\[
\sum_{e|N}\frac1e=N^{o(1)}.
\]

This does not prove the uniform moment estimate. It makes G549's required gcd descent/restoration theorem quantitatively exact.

---

## 8. Post-unblind comparison with G549

After the blind freeze, G560 read G549 and Routes239/240.

The two derivations agree exactly on:

- `R=QK^{-o(1)}` as the sole fixed-power-critical quotient collar;
- `q=q_0+ja`, `b=b_0+jr`;
- `r=c+ka`;
- k-length `RK/Q`;
- `b_{j,k}=B_j+q_jk`;
- the shifted-determinant j-square;
- diagonal `ARK`;
- trivial moment `ARK^2`;
- sufficiency of `ARK^{2-delta}` for any fixed `delta>0`;
- physical transfer `HQRK^{-delta/2}`;
- fixed adversarial target N;
- need to keep the true semiprime coefficient rather than compress it to an arbitrary sequence if one attacks the analytic theorem itself.

The sign convention differs only by whether the difference is `h=j_1-j_2` or `Delta=j_2-j_1`.

G549 further opens

\[
b_i=p_it_i
\]

to obtain

\[
q_2p_1t_1-q_1p_2t_1'=N\Delta,
\]
with the two difference constraints. This is fully compatible with the blind G560 structure.

No correction to G549 is required.

---

## 9. Finite exact validation

G560 independently created `check_g560.py` before unblinding.

It passes:

```text
primitive KxK corner identities checked: 12879
gcd-fiber rectangular identities checked: 12992
second-moment scale ledgers checked: 75
G560 exact structural checks: PASS
```

After unblinding, G549's independent PowerShell checker also passes:

```text
G549 PowerShell exact algebra/exponent checks: PASS
affine cases checked: 828
2D high-R lift: PASS
j-square determinant/difference identities: PASS
mean-square transfer: PASS
```

These finite checks validate algebra and bookkeeping only; they do not establish the missing mean-square cancellation theorem.

---

## 10. Promotion consequence

G549/Route239 was a one-child structural theorem interface. G560 supplies the requested blind independent replay.

The parent may therefore promote the following statement to a **blind-hostile-certified structural reduction / theorem target**:

> On the M1 high-determinant-quotient critical collar `R=QK^{-o(1)}`, the primitive top has an exact `K\times K_R` affine grid, with `K_R=RK/Q` and `K_R\asymp K` at `R\asymp Q`. Any fixed `K`-power saving over the trivial affine second moment `ARK^2` gives a fixed-power M1 deletion. The whole gcd family requires the explicit rescaled moment restoration above; large gcd layers are already easier by `1/e`.

The analytic bound

\[
\mathcal M_R\ll ARK^{2-\delta}N^{o(1)}
\]
remains OPEN.

## Goldbach

**OPEN.** G560 certifies the structural reduction and theorem threshold only. It does not prove the required affine dispersion estimate, close M1, or prove binary Goldbach.
