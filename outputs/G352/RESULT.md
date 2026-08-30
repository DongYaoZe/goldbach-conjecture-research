# G352 RESULT — Route139 Baker gain survives only for an upper-prime subwindow

Date: 2026-08-30
Durable child: `goldbach-g352-260830`
Status: **HOSTILE REFUTATION OF THE FULL PRIME-WINDOW READING; NARROWER TOP-PRIME COMPONENT SURVIVES.**

## Verdict

The algebraic prime peel in Route139 is sound, and its displayed Baker exponents are correct **for one fixed dyadic peeled-prime scale**. The first exact fatal error appears in the optimization over Baker's permitted prime interval.

After all `r`/`v` family counts are restored, the Baker exponents get *worse* as the peeled prime gets shorter. Therefore a claim controlling the whole Baker window

\[
Q^{1/2}\lesssim P\lesssim Q,
\qquad Q=A/g,
\]

must take its worst dyadic block at `P~Q^{1/2}`, not at `P~Q`. At that lower endpoint the primitive layer has exponent

\[
\boxed{E_{\rm window}=\alpha+\beta,}
\]

so every live Route125 off-zero cell with `alpha+beta>=1` has no fixed power saving there. In particular, the Route139 sentence that Baker controls the peeled-prime terms merely because the peeled prime lies in `[Q^{1/2},Q]` is not valid at the required `o(N/log N)` scale.

The advertised

\[
\alpha=\tfrac12,\qquad \beta<\tfrac{13}{24}
\]

is nevertheless a correct exponent for the **top-prime dyadic subcomponent** `P~Q` (subject also to the primitive-numerator or properly descended-modulus theorem interface). It is not the sharp exponent for the union of all Baker-admissible peeled-prime dyadic blocks and therefore does not delete the full prime-window component.

Goldbach remains **OPEN**.

---

## 1. Algebraic peel audit

Put `kappa=mu*mu`. At prime powers,

\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^e)=0\quad(e\ge3).
\]

Hence every `m` with `kappa(m) != 0` is cube-free and has the unique form

\[
m=u v^2,
\qquad u,v\text{ squarefree},\quad (u,v)=1,
\]

with

\[
\boxed{\kappa(m)=\kappa(u)=(-2)^{\omega(u)}.}
\]

For squarefree `u>1`,

\[
\sum_{p\mid u}\log p=\log u,
\qquad
\kappa(u/p)=(-2)^{\omega(u)-1},
\]

so exactly

\[
\boxed{
\kappa(u)=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{352.1}
\]

There is no prime-square contamination in (352.1). The case `u=1` is outside the identity and remains a separate arithmetic component.

A finite exact checker in `checker.py` verifies these statements throughout a nontrivial finite range.

---

## 2. Route125 gcd-overlap audit

In the Route125 lift let

\[
g=(a,m),\qquad a=g a_0,\qquad m=g m_0,\qquad (a_0,m_0)=1.
\]

Since `mu(a) != 0`, `a` and `g` are squarefree. Since `kappa(m) != 0`, `m` is cube-free. Let `h` consist of the primes of `g` which occur to exponent two in `m`. Then uniquely

\[
g=h g_1,\qquad m_0=h m_1,
\]

and therefore

\[
m=h^2 g_1m_1.
\]

The factors `h,g_1,m_1,a_0` have the expected coprimalities. Write

\[
m_1=u v^2,
\qquad u,v\text{ squarefree},\quad(u,v)=1.
\]

Then

\[
\boxed{\kappa(m)=\kappa(g_1)\kappa(u).}
\]

The nonzero Route125 Poisson phase is

\[
e_{a_0}\!\left((N/g)j\,\overline{h u v^2}\right).
\]

After (352.1), write `u=rp`, with `p` prime. For fixed `g,h,v,r,j`, every one of `h,r,v,p` is invertible modulo `a_0`, so the `p`-dependence is

\[
e_{a_0}(K\bar p)
\]

for a numerator `K` independent of `p`. Thus the Baker prime-variable interface is algebraically genuine.

The factors `kappa(g_1)` and the divisor choices `g|N`, `h|g` cost only `N^{o(1)}`; they do not produce a hidden polynomial family.

---

## 3. Primary Baker theorem and exact interface

The external theorem used here is:

**Roger C. Baker, “Kloosterman sums with prime variable,” Acta Arithmetica 156.4 (2012), 351–372.**

Baker defines

\[
S_q(a;x)=\sum_{x<p\le2x\atop (p,q)=1}e_q(a\bar p).
\]

**Theorem 2, printed p. 352**, states

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon
}
\tag{352.2}
\]

for

\[
\boxed{Q^{1/2}\le x\le2Q.}
\tag{352.3}
\]

The theorem averages over the complete varying **modulus** family `q~Q`; it does not average the Goldbach target. The maximum in (352.2) gives uniformity in every **primitive numerator** `(a,q)=1`.

For smooth prime weights, Section 3 of the same primary paper works with

\[
S_q(a;x,\theta)=\sum_{x<p\le(1+\theta)x}e_q(a\bar p)
\]

and proves the same displayed average in equation `(3.1)`, printed p. 362. Standard partial summation therefore handles the fixed-shape dyadic smooth/logarithmic prime weight in Route139 with only logarithmic/total-variation cost. This is not the source of the fatal exponent loss.

---

## 4. Recompute the full fixed-prime-scale exponent

Write

\[
A=N^\alpha,\quad M=N^\beta,
\]

and on a dyadic arithmetic layer write

\[
g=N^\delta,\quad h=N^\eta,\quad v=N^\nu,
\quad r=N^\rho,\quad p=N^\tau.
\]

The physical relation `m/g = h r p v^2` is

\[
\boxed{\rho=\beta-\delta-\eta-2\nu-\tau.}
\tag{352.4}
\]

The reduced modulus has scale

\[
Q=A/g=N^{\alpha-\delta}.
\]

The Route125 Poisson prefactor is `~gN/(AM)` and the number of material frequencies is `~AM/(gN)`; after restoring all frequencies these cancel at the power level. For a fixed `r,v` block, Baker contributes

\[
Q^{11/10}P^{4/5}+QP^{11/12}.
\]

Restoring `v` costs `V=N^nu`; restoring `r` after Baker costs

\[
\sum_{r\asymp R}|\kappa(r)|\ll R(\log N)^{O(1)},
\]

so the two exponents are exactly

\[
E_1
=\frac{11}{10}\alpha+\frac45\beta
-\frac{19}{10}\delta-\frac45\eta-\frac35\nu+\frac15\rho,
\tag{352.5}
\]

\[
E_2
=\alpha+\frac{11}{12}\beta
-\frac{23}{12}\delta-\frac{11}{12}\eta-\frac56\nu+\frac1{12}\rho.
\tag{352.6}
\]

Thus Route139's displayed fixed-`rho` formulas are correct.

Substituting (352.4) is the decisive step. One obtains the sharper theorem-facing form

\[
\boxed{
E_1(\tau)=\frac{11}{10}\alpha+\beta
-\frac{21}{10}\delta-\eta-\nu-\frac15\tau,
}
\tag{352.7}
\]

\[
\boxed{
E_2(\tau)=\alpha+\beta
-2\delta-\eta-\nu-\frac1{12}\tau.
}
\tag{352.8}
\]

Both exponents **decrease** as `tau` increases. Equivalently, both increase as the residual `r`-length `rho` increases. Therefore the top-prime block is the *best* Baker block, not the worst block that must be checked when summing the complete prime window.

---

## 5. The first exact fatal error: optimize at the wrong end of Baker's window

At the power level, Baker's condition (352.3) is

\[
\boxed{
\frac{\alpha-\delta}{2}\le\tau\le\alpha-\delta.
}
\tag{352.9}
\]

If one wants an `o(N/log N)` theorem for the **whole** peeled-prime family in (352.9), every dyadic `tau` must be controlled. Since (352.7)–(352.8) decrease with `tau`, the sharp worst block is

\[
\tau=\frac{\alpha-\delta}{2},
\qquad P\asymp Q^{1/2}.
\]

There

\[
\boxed{
E_1^{\rm low}=\alpha+\beta-2\delta-\eta-\nu,
}
\tag{352.10}
\]

\[
\boxed{
E_2^{\rm low}=\frac{23}{24}\alpha+\beta
-\frac{47}{24}\delta-\eta-\nu.
}
\tag{352.11}
\]

Moreover

\[
E_1^{\rm low}-E_2^{\rm low}
=\frac{\alpha-\delta}{24}>0
\]

for a nontrivial modulus. Hence the sharp Baker bound for the complete theorem window is controlled by (352.10).

In the primitive squarefree layer

\[
\delta=\eta=\nu=0,
\]

this becomes

\[
\boxed{E_{\rm full\ Baker\ window}=\alpha+\beta.}
\tag{352.12}
\]

The live Route125 nonzero-frequency problem has `alpha+beta>=1`; when `alpha+beta<1` the nonzero frequencies were already rapidly negligible by smooth Poisson decay. Therefore Baker's Theorem 2 plus the Route139 absolute `r`-family restoration gives **no fixed power saving for the entire Baker prime window in any genuinely live primitive H5 cell**.

This is the first exact fatal error in any reading of Route139 as a deletion of all terms with `Q^{1/2} <= P <= Q`.

### Exact witness across the BC wall

Take

\[
\alpha=\frac12,
\qquad
\beta=\frac8{15}.
\]

Then

\[
\frac8{15}>\frac{10}{19},
\qquad
\frac8{15}<\frac{13}{24},
\]

so this lies in the advertised Baker crossing region.

For the **top** Baker block `tau=alpha=1/2`,

\[
E_1=\frac{59}{60},
\qquad
E_2=\frac{119}{120},
\]

so this one dyadic component is power-saving.

For the **lower** Baker block `tau=alpha/2=1/4`,

\[
\boxed{E_1=\frac{31}{30}>1,}
\qquad
\boxed{E_2=\frac{81}{80}>1.}
\]

Thus the same Baker window contains a legal dyadic prime scale for which the cited theorem, after the mandatory `r`-family restoration, is worse than the target scale. The `13/24` number cannot be assigned to the whole prime-window component.

This is a theorem-attachment counterexample, not a lower bound for the original Goldbach sum: it proves that the proposed Baker deduction does not establish `o(N/log N)` for that complete arithmetic component.

---

## 6. Corrected positive statement: an upper-prime subwindow

For the primitive layer `delta=eta=nu=0`, a fixed prime block `P=N^tau` is Baker-power-saving exactly when both

\[
\frac{11}{10}\alpha+\beta-\frac15\tau<1,
\]

\[
\alpha+\beta-\frac1{12}\tau<1
\]

hold with fixed margin. Equivalently,

\[
\boxed{
\tau>\max\!\left(
\frac{11}{2}\alpha+5\beta-5,
\ 12(\alpha+\beta-1)
\right).
}
\tag{352.13}
\]

This must be intersected with Baker's window

\[
\alpha/2\le\tau\le\alpha.
\]

At `alpha=1/2`, a nonempty favorable upper-prime subwindow exists precisely up to the top-block condition

\[
\beta<\frac{13}{24}
\]

(the second Baker term binds at the top endpoint). This recovers the Route139 `13/24` only as an **existence boundary for some sufficiently large peeled-prime scales**.

For the exact witness `beta=8/15`, (352.13) becomes

\[
\boxed{\tau>\frac5{12},}
\]

so only

\[
P>N^{5/12+\varepsilon}=Q^{5/6+2\varepsilon}
\]

is deleted by this Baker calculation. The substantial legal interval from `P~Q^{1/2}` up through the threshold remains.

---

## 7. Nonprimitive numerator audit

The phase numerator after fixing `h,r,v` differs from `(N/g)j` by a unit modulo `a_0`. Thus

\[
d_0:=\gcd((N/g)j,a_0)
\]

is the exact primitivity obstruction. Baker Theorem 2 requires `(a,q)=1`.

If `d_0>1`, the phase factors through the reduced modulus

\[
q'=a_0/d_0.
\]

This descent is algebraically legal, but Baker's size condition must then be checked at the **reduced** modulus scale:

\[
(q')^{1/2}\le P\le2q'.
\]

It does not follow merely from `Q^{1/2}<=P<=Q` for the unreduced `Q=A/g`. One must split the `d_0` family, restore the associated modulus/frequency multiplicities, and invoke an estimate valid in every resulting reduced range. Route139 as presently written does not supply that ledger.

This is a separate unresolved theorem-interface gap. It is not needed for the fatal exponent mismatch above, because (352.12) already fails in the ideal primitive layer `d_0=1`.

No averaging over the fixed Goldbach target `N` is introduced anywhere in this audit.

---

## 8. Signs, weights, and outer-family ledger

- The `kappa` sign is preserved exactly through the prime identity (352.1). Only after fixing the outer `r,v,g,h` block and invoking Baker for the `p,a_0` family is it legal to take absolute values over the remaining outer blocks.
- `sum_{r~R}|kappa(r)| << R(log N)^{O(1)}` is the polynomial family cost responsible for the positive `rho` coefficients in (352.5)–(352.6). Omitting it would incorrectly favor short peeled primes.
- The square-part `v` family costs `V`; that count is explicitly present in (352.5)–(352.6). Positive `nu`, as well as positive gcd overlap `delta,eta`, improves the final exponent, so the primitive squarefree layer is the hostile power layer.
- The Route125 Poisson prefactor and the full material-frequency count cancel at power scale. No extra `H` factor is missing from (352.5)–(352.8).
- Baker's primary Section 3 interval form supports the fixed smooth prime weight by partial summation; the logarithmic factor `log p/log u` has bounded variation at the power scale. Smooth weights do not repair the exponent failure.

---

## 9. Distinction between peel terms and all `m`

Even the corrected upper-prime statement is only an exact arithmetic subcomponent. It does not control:

1. the `u=1` component, where (352.1) does not apply;
2. peeled primes below the favorable threshold (which includes a nonempty part of Baker's own theorem window in every live primitive cell);
3. peeled primes below `Q^{1/2}`;
4. giant peeled primes above `Q`;
5. nonprimitive phase layers until the reduced-modulus ledger is supplied;
6. any recombination that would claim the whole Route125 exterior box has been deleted.

Accordingly, no whole-`m`, whole-prime-window, or whole-box conclusion follows from the `13/24` top-prime exponent.

---

## Reusable corrected statement

### Baker prime-peel dyadic component lemma — corrected scope

Let a central/macroscopic Route125 nonzero-frequency box have fixed even target `N`, `A=N^alpha`, `M=N^beta`. On a `kappa`-supported gcd/square layer with `g=N^delta`, overlap-square factor `h=N^eta`, square-part factor `v=N^nu`, peel the squarefree core by (352.1) and restrict the peeled prime to `P=N^tau`. Assume the Baker numerator is primitive modulo `a_0` (or has been legally reduced with all new families restored), and assume

\[
(\alpha-\delta)/2\le\tau\le\alpha-\delta.
\]

Then Baker 2012 Theorem 2 plus complete `r,v` and Poisson-frequency restoration gives

\[
\mathcal B_{\tau}
\ll
N^{\max(E_1(\tau),E_2(\tau))+o(1)},
\]

with (352.7)–(352.8). Hence this **one dyadic peeled-prime component** is `o(N/log N)` whenever both exponents are `<1` by fixed margin.

For the union of the whole Baker prime interval, the theorem's worst primitive exponent is `alpha+beta`; therefore this method alone supplies no power-saving whole-window theorem in the live `alpha+beta>=1` region.

## Goldbach

**OPEN.** G352 refutes an overextension of the Route139 Baker component, not Goldbach and not the narrower top-prime dyadic estimate.
