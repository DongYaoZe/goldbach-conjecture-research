# G466 RESULT — Vaughan cutoff conservation lemma passes blind hostile duplication

Date: 2026-08-30
Durable child: `goldbach-g466-260830`

## Verdict

**PASS. Route202's main Vaughan cutoff conservation / no-free-lunch lemma is correct, with one terminology precision: the reconstructed object is the original von Mangoldt projector, including prime powers. Goldbach remains OPEN.**

The blind phase was completed and `PROVISIONAL.md` frozen read-only before any `PARENT_ROUTE_202*` file was read. The frozen blind verdict was already PASS.

The cleanest independent statement is actually slightly stronger than Route202's blockwise formulation.

Let

\[
A:=\mu_{\le U}*\log,
\qquad
B:=\Lambda_{\le V}*\mu_{\le U}*1,
\qquad
C:=1*\mu_{>U}*\Lambda_{>V},
\qquad
D:=\Lambda_{\le V}.
\]

Then for every integer `n`, with no asymptotics,

\[
\boxed{
A-B=\Lambda_{>V}-C.
}
\tag{466.1}
\]

Consequently, on any packet with `n>V`,

\[
\boxed{
A(n)-B(n)=\Lambda(n)-C(n).
}
\tag{466.2}
\]

Thus the only obstruction to exact `A-B` collapse is precisely the high-high Vaughan term itself. If the high-high term is made empty, full signed recombination returns exactly `Lambda`.

---

## 1. Independent proof from the literal two-parameter Vaughan identity

Helfgott's literal identity is

\[
\Lambda
=\mu_{\le U}*\log
-\Lambda_{\le V}*\mu_{\le U}*1
+1*\mu_{>U}*\Lambda_{>V}
+\Lambda_{\le V}.
\]

Use

\[
\log=1*\Lambda.
\]

Then

\[
\begin{aligned}
A-B
&=\mu_{\le U}*1*\Lambda
 -\mu_{\le U}*1*\Lambda_{\le V}\\
&=(\mu_{\le U}*1)*\Lambda_{>V}.
\end{aligned}
\]

Since

\[
\mu_{\le U}=\mu-\mu_{>U}
\]

and

\[
\mu*1=\varepsilon,
\]

one gets

\[
\mu_{\le U}*1
=\varepsilon-\mu_{>U}*1.
\]

Therefore

\[
A-B
=\Lambda_{>V}-\mu_{>U}*1*\Lambda_{>V}
=\Lambda_{>V}-C,
\]

which proves (466.1).

This is the exact algebraic conservation law behind Route202.

---

## 2. Dyadic constants are substantive

On the literal compact dyadic block

\[
P\le n\le2P,
\]

every term of

\[
C=1*\mu_{>U}*\Lambda_{>V}
\]

has

\[
n=k d\ell,
\qquad
k\ge1,
\quad d>U,
\quad \ell>V.
\]

Hence

\[
n>d\ell>UV.
\]

Thus

\[
\boxed{UV\ge2P\Longrightarrow C=0\text{ on }[P,2P].}
\tag{466.3}
\]

Also

\[
\boxed{V<P\Longrightarrow D=0\text{ on }[P,2P].}
\tag{466.4}
\]

Combining with (466.2),

\[
\boxed{
V<P,\ UV\ge2P
\Longrightarrow
A-B=\Lambda
\text{ pointwise on }[P,2P].
}
\tag{466.5}
\]

For a general compact dyadic support

\[
c_-P\le n\le c_+P,
\]

the corresponding exact conditions are

\[
V<c_-P,
\qquad
UV\ge c_+P.
\]

So the task's fixed-power hypothesis

\[
UV/P\to\infty
\]

is more than enough, but the upper dyadic constant must not be silently dropped.

A finite hostile test shows why. With

\[
P=100,\quad U=10,\quad V=11,
\]

one has `UV=110>P` but `UV<2P`. At

\[
n=143=11\cdot13,
\]

the high-high term is nonzero and

\[
A(143)-B(143)=\Lambda(143)-C(143)=\log13\ne0.
\]

Thus **`UV>P` alone is not enough on `[P,2P]`**. Route202 explicitly uses `UV>2P`, so it passes this boundary audit.

---

## 3. G451 scale lies in the conservation regime

G451 uses

\[
U=P^{2/5},
\qquad
V=P^{5/8}.
\]

Therefore

\[
UV=P^{41/40},
\qquad
\frac{UV}{P}=P^{1/40}\to\infty,
\qquad
\frac VP=P^{-3/8}\to0.
\]

For `[P,2P]`,

\[
UV>2P
\]

once

\[
P>2^{40}.
\]

Hence asymptotically, by a fixed power,

\[
\boxed{
A-B=\Lambda
}
\]

on the entire G451 prime-scale packet.

So killing the rough high-high sector by those asymmetric cutoffs does **not** leave a new global coefficient after complete recombination.

---

## 4. Route202's direct Möbius-collapse proof is also correct

Starting from

\[
A-B=\mu_{\le U}*\Lambda_{>V}*1,
\]

write a summand as

\[
n=d\ell k,
\qquad \ell>V,
\]

and set

\[
r=n/\ell=dk.
\]

If `n<=2P` and `UV>2P`, then

\[
r<\frac{2P}{V}<U.
\]

Thus the Möbius cutoff is no cutoff on the divisor set of `r`:

\[
\sum_{d\mid r,\ d\le U}\mu(d)
=
\sum_{d\mid r}\mu(d)
=1_{r=1}.
\]

Only `r=1` survives, forcing `ell=n`, and the coefficient is

\[
\Lambda(n).
\]

This exactly matches the independent complement identity (466.1).

---

## 5. Prime powers do not create a gap

The literal Vaughan identity is an identity for the von Mangoldt function:

\[
\Lambda(p^j)=\log p
\qquad(j\ge1).
\]

Therefore `Lambda_{<=V}` and `Lambda_{>V}` must retain prime powers during the exact algebra.

For a prime power

\[
n=p^j>V
\]

inside the dyadic packet, once `C(n)=0`,

\[
A(n)-B(n)=\Lambda(n)=\log p.
\]

In the direct Route202 collapse, `r=1` forces `ell=n`; `ell` is allowed to be the whole prime power, and the surviving weight is exactly `Lambda(p^j)`.

Finite convolution checks passed explicitly for

\[
121=11^2,
\quad125=5^3,
\quad128=2^7,
\quad169=13^2.
\]

Therefore there is no prime-power repair to the mathematics. For precision, Route202's phrase “original primality projector” is best read or rewritten as **“original von Mangoldt projector”**.

---

## 6. No analytic coefficient survives complete recombination

This is the central no-free-lunch conclusion.

After complete signed recombination under the empty-high-high hypotheses,

\[
A-B=\Lambda.
\]

There is no residual coefficient of the form

- truncated Möbius convolution;
- balanced Type-III coefficient;
- rough divisor coefficient;
- new selector weight;
- or any other nontrivial arithmetic projector.

The full coefficient is exactly the original `Lambda` sequence.

This does **not** say that `A` and `B` are individually trivial, and it does **not** rule out estimating them separately by different analytic theorems. A genuine improvement could still come from separate coefficient-sensitive estimates and their signed assembly.

What is ruled out is an alleged gain obtained merely by:

1. choosing cutoffs that kill `C`, and then
2. fully Möbius-inverting/recombining `A-B`, while
3. pretending the result is a new structured sequence easier than the original prime reciprocal sum.

It is not new; it is exactly `Lambda`.

---

## 7. Fixed target, family counts, and principal terms

The conservation identity is pointwise in `n`, before any analytic transformation. Hence it survives multiplication by the inherited weight/phase and any unchanged summation family.

Therefore:

- adversarial Goldbach target `N` remains fixed;
- no target averaging is introduced;
- modulus counts are unchanged;
- Poisson/material-frequency counts are unchanged;
- gcd-descent layers are unchanged;
- the `A-B` sign is essential;
- principal/zero-frequency pieces recombine to those of the original `Lambda` packet too.

Thus Route202 is a coefficient-level algebraic lemma, not an averaged exponent claim.

---

## 8. Blind hostile comparison with Route202

The blind provisional was frozen before reading Route202.

Frozen `PROVISIONAL.md` SHA-256:

`97e9865aae9035823278155d8a0eb399d27bc7d6ebc3be60fb2b13dde3287dec`

Only afterward was

`synthesis/PARENT_ROUTE_202_main_Vaughan_cutoff_conservation_lemma.md`

read, SHA-256

`c5e748e191828435d8e70d61e56468a68885537ae42202a074ce57307943b5f3`.

The parent route and the blind derivation agree on every substantive point:

- literal two-parameter Vaughan identity;
- `UV>2P` empties the high-high sector;
- `V=o(P)` removes the low `Lambda` term on the packet;
- complete Möbius inversion forces `r=1`;
- the result is exactly `Lambda(n)`;
- pure cutoff tuning therefore supplies no new analytic deletion after full recombination.

No substantive repair is required.

---

## Final classification

| Statement | G466 verdict |
|---|---|
| literal two-parameter Vaughan identity | **literature / primary checked** |
| exact identity `A-B=Lambda_{>V}-C` | **PROVED** |
| `UV>=2P` empties high-high on `[P,2P]` | **PROVED** |
| `UV>P` alone is enough on `[P,2P]` | **FALSE** |
| G451 cutoffs satisfy the conservation hypotheses | **PROVED** |
| complete Möbius inversion restores `Lambda` | **PROVED** |
| prime powers break the conservation lemma | **NO** |
| nontrivial analytic coefficient survives full `A-B` recombination | **NO** |
| separate analytic treatment of `A` and `B` is impossible | **NO; not claimed** |
| Route202 main structural claim | **PASS** |
| Goldbach conjecture | **OPEN** |

**Bottom line:** Route202 is hostile-certified by G466 at the algebraic level. If an asymmetric Vaughan choice kills the rough high-high sector by a fixed-power cutoff product, complete recombination of the remaining `A-B` terms is tautological: it returns the original von Mangoldt projector. Any progress beyond G451 must therefore come from cancellation **before** that complete recombination, or from a genuinely new treatment of a surviving rough sector.
