# G437 PROVISIONAL — frozen blind verdict before reading G427 / Route181

Date: 2026-08-30

## Blind verdict

\[
\boxed{\textbf{PASS, provisionally.}}
\]

Starting only from hostile-certified Route115/G239, Route119, the exact Route115 Poisson normalization, and Irving's primary paper, G437 independently finds that the **entire ordinary-central Route119 residual is deletable** at `o(N/log N)` scale by a hybrid use of Irving.

This file is deliberately frozen before reading `outputs/G427/*` or Route181.

## 1. Direct Irving band

For ordered exponents

\[
\frac{17}{33}<S\le T<\frac9{17},
\]

the primitive Route115 nonzero phase is

\[
e_q(A\overline{cp}),
\qquad Q=N^{T+o(1)},\quad x=N^{S+o(1)},
\]

with fixed-target `N`, small fixed cofactor `c=N^{o(1)}`, and `(A c,q)=1` after the hostile-certified primitive reduction.

Irving Theorem 1.1 is source-legal because

\[
\frac ST>\frac{289}{297}>\frac23.
\]

Its three restored exponents are

\[
D_1=\frac54T+\frac58S,
\quad
D_2=T+\frac9{10}S,
\quad
D_3=\frac76T+\frac{13}{18}S.
\]

`D2` dominates throughout the corridor, so the direct theorem deletes

\[
\boxed{T+\frac9{10}S<1.}
\]

This strictly extends the Baker polygon `T+11S/12<1`.

## 2. Exact Type-II fixed-cofactor transfer

On Type II only, with `p` replaced by `lm`, the exact CRT identity is

\[
\boxed{
 e_q(A\overline{c lm})
 =e_{cq}(A\overline{lm})
  e_c(-A\bar q\,\overline{lm}).
}
\]

After splitting `q mod c`, the second factor is a fixed function of `lm mod c`. Multiplicative Fourier inversion over `(Z/cZ)^*` separates it as a sum of character twists

\[
\sum_{\chi\bmod c}\widehat F(\chi)\chi(l)\chi(m),
\]

with total coefficient cost at most `c^{O(1)}=N^{o(1)}`. The twisted Vaughan coefficient arrays are independent of the varying transformed modulus `C=cq`.

Consequently the physical transformed subset can be enlarged monotonically to all `C~cQ`, and Irving Lemma 3.2 applies with fixed numerator `A`.

The conductor is uniformly benign because

\[
\frac{A}{LM\,cQ}\asymp\frac{|h|}{H},
\]

where `H` is the Route115 material-frequency length. No averaging in `N` is used.

## 3. Type I remains original

Type I is **not** transferred. At the original modulus,

\[
e_q(A\overline{c lm})=e_q((A\bar c)\overline{lm}),
\]

and Irving Lemma 3.4's maximum over reduced numerators absorbs the varying residue `A\bar c mod q`.

With Vaughan parameter

\[
U=\min\left(x^{1/3},c^{2/3}Q^{-1/3}x^{2/3}\right),
\]

the combined transformed-TypeII / original-TypeI estimate is

\[
N^{o(1)}\left(Q^{1/2}x^{11/8}+Q^{7/6}x^{2/3}\right).
\]

Thus the two exponents are

\[
H_1=\frac12T+\frac{11}{8}S,
\qquad
H_2=\frac76T+\frac23S.
\]

Since `S/T>289/297>16/17`, `H1` dominates throughout the corridor. At the formal worst corner

\[
S=T=\frac9{17},
\]

one gets exactly

\[
\boxed{
H_1=\frac{135}{136},
\qquad H_2=\frac{33}{34}.
}
\]

Therefore the proposed `135/136` worst exponent survives the blind hostile derivation with a fixed margin `1/136` below the target exponent 1.

## 4. Restoration audit

Before this provisional freeze G437 independently checked:

- the CRT transfer in 39,264 exact finite cases;
- direct and hybrid rational exponent identities;
- fixed-target conductor cancellation;
- Irving Theorem 1.1, Lemma 3.2, Lemma 3.4 and the Vaughan proof from the primary PDF;
- divisor-bounded Vaughan coefficients and character twists;
- prime powers (`Q x^{1/2+eps}`, exponent at most `27/34`);
- full material-frequency restoration (`H^{-1}H=1` at power scale);
- all small gcd/cofactor/residue/character packets (`N^{o(1)}`);
- transformed subset-of-moduli enlargement without a density penalty;
- equal giant prime, giant prime dividing `N`, and giant prime dividing `h` exceptions via G239;
- zero mode kept separate and restored from hostile-certified Route115, giving `o(N/log N)`.

The primary Irving PDF used has SHA-256

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

## 5. Scope

If post-freeze unblinding finds no hidden flaw, Route119's **ordinary-central** residual is closed. This does not resolve the centered residuals elsewhere in the project and does not prove Goldbach.

**Goldbach remains OPEN.**
