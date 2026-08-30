# G466 TRACE — blind duplicate of the Vaughan cutoff conservation lemma

Date: 2026-08-30
Durable child: `goldbach-g466-260830`
Logical session: `s_cc5330d0481e765908e69591`
Active run: `r_27e599cb936f7980bd07986c`
Write scope: **only `outputs/G466/`**.

No Lean/lake command was used. No push was performed. Goldbach remains OPEN.

## T00 — bind / task / protocol

Started a fresh Goal-mode logical session and successfully bound

```text
goldbach-g466-260830 session=s_cc5330d0481e765908e69591
```

The task packet `tasks/G466.md` is UTF-8 with BOM but contains a stray NUL in the literal `00_RESEARCH_PROTOCOL.md` reference, so the generic text reader classified it as binary. It was decoded read-only; the task meaning is unambiguous and the task file was not modified.

Task goal reconstructed verbatim in substance:

- blindly test the structural claim behind Route202;
- before freezing `PROVISIONAL.md`, do **not** read `synthesis/PARENT_ROUTE_202*`;
- start from the literal two-parameter Vaughan identity and G451's scale only;
- test whether fixed-power `UV/P -> infinity`, hence `UV>2P` on the dyadic block, makes the high-high term `1*mu_{>U}*Lambda_{>V}` empty and forces full `A-B` recombination back to the original `Lambda` projector;
- track dyadic constants, cutoffs, prime powers, and whether any nontrivial analytic coefficient survives;
- return PASS/REPAIR/FAIL.

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`

Task SHA-256:

`81bf0633f0d6b7fc83f3dd57584ce2f4a83641a2da04341bfc1d760d10efbcc6`

## T01 — blind-source fence

Before the provisional freeze, no `PARENT_ROUTE_202*` file was opened.

The only mathematical inputs used were:

1. Helfgott's literal two-parameter Vaughan identity, from the cached primary-source TeX
   `outputs/G451/sources/helfgott/introductionp.tex`, equation `eq:vaughan`;
2. G451's scale
   \[
   P=N^\beta,
   \quad 9/16<\beta<7/12,
   \quad U=P^{2/5},
   \quad V=P^{5/8}.
   \]

Helfgott source SHA-256:

`8633322d33dc746d571899c2a144217f363412bed5e637b49ae185b6b00d2056`

G451 RESULT SHA-256:

`938f63e8b7b5a3bfcf82a2f6850128da4414b5feb2a5f4f45062a7d82324dee4`

G451 RESULT/TRACE were opened to recover the exact scale and source location; no downstream theorem conclusion from G451 was imported into the blind algebra.

## T02 — literal identity and notation

The primary source states

\[
\Lambda
=\mu_{\le U}*\log
-\Lambda_{\le V}*\mu_{\le U}*1
+1*\mu_{>U}*\Lambda_{>V}
+\Lambda_{\le V}.
\]

Set

\[
A:=\mu_{\le U}*\log,
\quad
B:=\Lambda_{\le V}*\mu_{\le U}*1,
\quad
C:=1*\mu_{>U}*\Lambda_{>V},
\quad
D:=\Lambda_{\le V}.
\]

All convolutions here are Dirichlet convolutions. Signs are preserved exactly.

## T03 — stronger exact conservation identity

Use the elementary exact identity

\[
\log=1*\Lambda.
\]

Then, by commutativity and associativity of Dirichlet convolution,

\[
\begin{aligned}
A-B
&=\mu_{\le U}*1*\Lambda
  -\mu_{\le U}*1*\Lambda_{\le V}\\
&=(\mu_{\le U}*1)*\Lambda_{>V}.
\end{aligned}
\]

Now write

\[
\mu_{\le U}=\mu-\mu_{>U}.
\]

Since

\[
\mu*1=\varepsilon,
\]

where `epsilon(1)=1` and `epsilon(n)=0` for `n>1`, one gets

\[
\mu_{\le U}*1
=\varepsilon-\mu_{>U}*1.
\]

Hence the exact arithmetic-function identity

\[
\boxed{
A-B=\Lambda_{>V}-1*\mu_{>U}*\Lambda_{>V}
=\Lambda_{>V}-C.
}
\tag{T03.1}
\]

This identity is valid for every integer `n`, with no asymptotics and no dyadic assumption.

Therefore on any support where `n>V`,

\[
\boxed{A(n)-B(n)=\Lambda(n)-C(n).}
\tag{T03.2}
\]

The structural issue is thus exactly equivalent to whether `C` is zero on the packet.

## T04 — exact dyadic cutoff condition

For the standard compact dyadic support

\[
P\le n\le2P,
\]

every summand in

\[
C=1*\mu_{>U}*\Lambda_{>V}
\]

has a factorization

\[
n=k d\ell,
\qquad k\ge1,
\quad d>U,
\quad \ell>V.
\]

Hence

\[
n\ge d\ell>UV.
\]

Thus

\[
\boxed{UV\ge2P\Longrightarrow C(n)=0\text{ for all }P\le n\le2P.}
\tag{T04.1}
\]

The strict inequalities `d>U`, `ell>V` mean equality `UV=2P` is already sufficient.

The low Vaughan term satisfies

\[
D(n)=\Lambda_{\le V}(n)=0
\]

throughout the same packet as soon as

\[
\boxed{V<P.}
\tag{T04.2}
\]

Combining (T03.2), (T04.1), and (T04.2):

\[
\boxed{
V<P,\ UV\ge2P
\Longrightarrow
A(n)-B(n)=\Lambda(n)
\quad(P\le n\le2P).
}
\tag{T04.3}
\]

More generally, for compact support

\[
c_-P\le n\le c_+P,
\]

fixed positive constants `c_-<c_+`, the corresponding exact sufficient conditions are

\[
V<c_-P,
\qquad
UV\ge c_+P.
\]

Thus a fixed-power condition `UV/P -> infinity` is stronger than needed and eventually beats every fixed upper dyadic constant.

## T05 — G451 scale

G451's cutoffs give

\[
UV=P^{2/5+5/8}=P^{41/40},
\]

so

\[
\frac{UV}{P}=P^{1/40}=N^{\beta/40}\to\infty.
\]

Also

\[
\frac VP=P^{-3/8}\to0.
\]

For the literal `[P,2P]` block,

\[
UV>2P
\iff
P^{1/40}>2
\iff
P>2^{40}.
\]

Thus G451 lies in the conservation regime by a fixed power for sufficiently large `N`:

\[
\boxed{A-B=\Lambda\quad\text{pointwise on the whole packet}.}
\tag{T05.1}
\]

## T06 — complete Möbius inversion in theorem-facing coordinates

The same conclusion can be seen directly in the factorization used by Route202.

From

\[
A-B=\mu_{\le U}*\Lambda_{>V}*1,
\]

write a surviving summand as

\[
n=d\ell k,
\qquad \ell>V.
\]

Set

\[
r=n/\ell=dk.
\]

If `n<=2P` and `UV>2P`, then

\[
r<\frac{2P}{V}<U.
\]

Consequently every divisor `d|r` automatically satisfies `d<=U`, so the cutoff on the Möbius sum disappears:

\[
\sum_{d\mid r,\ d\le U}\mu(d)
=\sum_{d\mid r}\mu(d)
=1_{r=1}.
\]

Only `r=1` survives, hence `ell=n` and

\[
\sum_{\ell\mid n,\ \ell>V}
\Lambda(\ell)1_{n/\ell=1}
=\Lambda(n).
\]

This proves that no nontrivial Möbius/Type-III coefficient remains after **complete** recombination.

## T07 — prime powers

The exact identity is an identity for the von Mangoldt function, not the characteristic function of primes:

\[
\Lambda(p^j)=\log p
\qquad(j\ge1).
\]

Therefore prime powers must remain in `Lambda_{<=V}` and `Lambda_{>V}` during the exact algebra.

On a prime-power packet element `n=p^j>V`, once `C(n)=0`, the conservation result is

\[
A(n)-B(n)=\Lambda(n)=\log p.
\]

In the direct `r`-collapse proof, `r=1` forces `ell=n`; `ell` is allowed to be the prime power `p^j`, and the surviving weight is exactly `Lambda(p^j)`.

Thus Route202's phrase “original primality projector” should be read precisely as the original **von Mangoldt projector**. There is no mathematical prime-power gap in its displayed formulas. A primes-only replacement would require a separate prime-power correction and would not be the literal Vaughan identity.

## T08 — finite exact-convolution guardrail

A dependency-free finite convolution checker was run for artificial dyadic packets satisfying the exact inequalities:

```text
P,U,V 100 20 11  UV/(2P)=1.10
P,U,V 250 30 18  UV/(2P)=1.08
P,U,V 500 40 26  UV/(2P)=1.04
```

For every `n` in each `[P,2P]` block it verified numerically to floating-point roundoff:

\[
C(n)=0,
\qquad
A(n)-B(n)=\Lambda(n),
\qquad
A(n)-B(n)+C(n)+D(n)=\Lambda(n).
\]

Explicit prime-power checks passed for

\[
121=11^2,
\quad125=5^3,
\quad128=2^7,
\quad169=13^2.
\]

These computations are algebra guardrails only, not Goldbach evidence.

## T09 — dyadic-constant counterexample

The condition `UV>P` alone is insufficient on `[P,2P]`.

A finite test with

\[
P=100,
\quad U=10,
\quad V=11,
\quad UV=110>P,
\quad UV<2P
\]

found the first high-high counterexample at

\[
n=143=11\cdot13.
\]

The exact values satisfy

```text
C(143) = -log(13)
Lambda(143) = 0
A(143)-B(143) = log(13) = Lambda(143)-C(143).
```

So the upper dyadic constant is substantive. Route202 explicitly assumes `UV>2P`, therefore it passes this hostile boundary test.

## T10 — fixed target / families / principal terms

(T03.1) is pointwise in the physical integer `n`, before any analytic transform. Therefore multiplying by any inherited smooth weight, fixed-target phase, modulus indicator, gcd-descent layer, or frequency weight preserves it exactly.

Consequences:

- fixed adversarial Goldbach target `N` remains fixed;
- no average over `N` is introduced;
- no modulus family is discarded or created;
- no material-frequency family is discarded or created;
- signs are essential: it is `A-B`, not `|A|+|B|`, that recombines;
- zero/principal-frequency pieces recombine to those of the original `Lambda` packet as well;
- a component-level principal estimate cannot be imported from a whole-packet theorem without its own justification.

Thus the lemma is a coefficient-level conservation statement, not merely an exponent estimate.

## T11 — blind provisional freeze

Before opening Route202, the independent provisional verdict was written and frozen read-only:

`outputs/G466/PROVISIONAL.md`

SHA-256:

`97e9865aae9035823278155d8a0eb399d27bc7d6ebc3be60fb2b13dde3287dec`

Its verdict was **PASS with explicit support/cutoff guardrails**.

## T12 — post-freeze Route202 comparison

Only after the freeze, read

`synthesis/PARENT_ROUTE_202_main_Vaughan_cutoff_conservation_lemma.md`

SHA-256:

`c5e748e191828435d8e70d61e56468a68885537ae42202a074ce57307943b5f3`

Route202 states:

1. literal Vaughan identity;
2. `V=o(P)` and `UV>2P`;
3. `C` empty and `D` unsupported;
4. `A-B=mu_{<=U}*Lambda_{>V}*1`;
5. for `ell>V`, `r=n/ell<2P/V<U`;
6. complete Möbius inversion gives `1_{r=1}`;
7. the result is exactly `Lambda(n)`;
8. therefore pure cutoff tuning gives no analytic deletion after full recombination.

This matches the blind derivation exactly. The independent identity (T03.1)

\[
A-B=\Lambda_{>V}-C
\]

is a useful slightly stronger formulation because it identifies the correction exactly even before `C` is empty.

No substantive repair is required. The only terminology precision worth carrying forward is to say “von Mangoldt projector” rather than “primality projector” when prime powers matter.

## T13 — final mathematical classification before RESULT freeze

- Literal Vaughan identity: **literature / primary checked**.
- Exact global identity `A-B=Lambda_{>V}-C`: **proved_lemma**.
- Exact compact-dyadic high-high emptiness under `UV>=2P`: **proved_lemma**.
- Complete Möbius inversion collapse under G451 cutoffs: **proved_lemma**.
- Prime-power compatibility: **proved_lemma**.
- `UV>P` without the dyadic upper constant is enough: **FALSE**, finite exact counterexample supplied.
- Any nontrivial arithmetic coefficient survives **complete** `A-B` recombination: **NO**.
- Separate analytic treatment of `A` and `B` is ruled out: **NO; not claimed by the lemma**.
- Route202 main structural claim: **PASS**.
- Goldbach conjecture: **OPEN**.
