# G803 RESULT — exact rational audit of `K(221/125)<1.9728`

**Verdict: PASS for the numerical inequality, with one harmless endpoint-notation REPAIR. Goldbach remains OPEN.**

## Scope

This task audits only the load-bearing numerical step in Idriss Olivier Bado's August 2026 author-uploaded preprint *Restricted almost-prime representations in the binary Goldbach problem* (DOI `10.13140/RG.2.2.17384.64003`): the claimed comparison

\[
K(221/125)<1.9728.
\]

The source is a fresh preprint, not promoted here to verified literature. G803 does **not** certify the analytic distribution-transfer propositions, the double Heath–Brown decomposition, singular-series normalization, or Runbo Li's `D_{1,2}` lower bound. The conclusion below is therefore: **given the source's stated formula for `K(a)` and its correction region, its advertised numerical comparison at `a=221/125` is rigorously correct.**

No floating-point quadrature, numerical plot, or approximate logarithm is load-bearing.

## 1. Exact parameter

Set

\[
a=\frac{221}{125}=1.768.
\]

Then exactly

\[
a-1=\frac{96}{125},\qquad
\tau(a)=\frac{a-1}{a}=\frac{96}{221},\qquad
\frac1a=\frac{125}{221}.
\]

The largest rectangle endpoint satisfies

\[
\frac1a-\frac{27}{50}
=\frac{283}{11050}>0.
\]

Thus `221/125` is the literal rational parameter used by the proof, not a decimal proxy for an optimized floating-point value.

## 2. The two certified rectangles

The source lower-bounds the correction integral on

\[
R_1=\left[\frac7{40},\frac9{50}\right]
\times\left[\frac12,\frac{21}{40}\right],
\]

\[
R_2=\left[\frac9{50},\frac{37}{200}\right]
\times\left[\frac12,\frac{27}{50}\right].
\]

The required region inequalities are satisfied with exact margins:

\[
\frac7{40}-\frac19=\frac{23}{360}>0,
\qquad
\frac{25}{128}-\frac{37}{200}=\frac{33}{3200}>0,
\]

\[
\frac{125}{221}-\frac{27}{50}=\frac{283}{11050}>0.
\]

For the condition `s>2L-1`, even the deliberately stronger cross-rectangle worst-case check gives

\[
\frac7{40}-\left(2\frac{27}{50}-1\right)
=\frac{19}{200}>0.
\]

The condition `L\le 3s` is sharp at the appropriate corners:

\[
\frac{21}{40}=3\frac7{40},\qquad
\frac{27}{50}=3\frac9{50}.
\]

There is one literal endpoint defect in the paper's wording. The admissible region is written with strict `L>1/2`, while the displayed rectangles are closed and include `L=1/2`. Hence the sentence that the closed rectangles lie inside the open region is literally false on their bottom edges. Replace them by the corresponding half-open rectangles with `L>1/2`, or truncate at `1/2+\varepsilon` and pass to the limit. This removes the defect without changing the integral or any area-based lower bound. It is not a numerical failure.

## 3. Exact integrand bounds

The correction integrand on these rectangles is

\[
8\,\frac{\log((1-3s)/(2s))}
{s(1-s)L(1-L)}.
\]

The factor `8` can be reconstructed algebraically from the source's correction formula: in this region the relevant sieve function contributes

\[
h\!\left(\frac{1-s}{2s}\right)
=\frac{2s}{1-s}\log\frac{1-3s}{2s},
\]

which, combined with the prefactor `4/s^2`, yields the stated `8/[s(1-s)]` factor.

The function `(1-3s)/(2s)` decreases in `s`. Therefore

\[
\frac{1-3s}{2s}\ge \frac{23}{18}\quad(R_1),
\qquad
\frac{1-3s}{2s}\ge \frac{89}{74}\quad(R_2).
\]

Also `s(1-s)` increases for `0<s<1/2`, so

\[
\frac1{s(1-s)}\ge\frac{2500}{369}\quad(R_1),
\qquad
\frac1{s(1-s)}\ge\frac{40000}{6031}\quad(R_2).
\]

And universally on the relevant interval,

\[
\frac1{L(1-L)}\ge4.
\]

The exact areas are

\[
|R_1|=\frac1{8000},\qquad |R_2|=\frac1{5000}.
\]

## 4. The logarithms are certified without floating point

For `0<x<5`, the exponential series gives the rational upper enclosure

\[
e^x<1+x+\frac{x^2}{2}+\frac{x^3}{6}
+\frac{x^4/24}{1-x/5}.
\]

At `x=6/25`, exact subtraction is

\[
\frac{23}{18}-
\left(1+x+\frac{x^2}{2}+\frac{x^3}{6}
+\frac{x^4/24}{1-x/5}\right)
=\frac{218503}{33468750}>0.
\]

Hence

\[
\log\frac{23}{18}>\frac6{25}.
\]

At `x=9/50`, exact subtraction is

\[
\frac{89}{74}-
\left(1+x+\frac{x^2}{2}+\frac{x^3}{6}
+\frac{x^4/24}{1-x/5}\right)
=\frac{48912681}{8917000000}>0,
\]

so

\[
\log\frac{89}{74}>\frac9{50}.
\]

Finally, with `z=33/125`, the positive exponential series gives

\[
1+z+\frac{z^2}{2}+\frac{z^3}{6}+\frac{z^4}{24}
-\frac{125}{96}
=\frac{789559}{23437500000}>0.
\]

Therefore

\[
\log\frac{125}{96}<\frac{33}{125}.
\]

These three rational margins independently reproduce the source's Appendix D certificates.

## 5. Exact correction from the rectangles

The first rectangle gives strictly

\[
E_1>
8\cdot\frac6{25}\cdot\frac{2500}{369}\cdot4\cdot\frac1{8000}
=\frac4{615}.
\]

The second gives strictly

\[
E_2>
8\cdot\frac9{50}\cdot\frac{40000}{6031}\cdot4\cdot\frac1{5000}
=\frac{1152}{150775}.
\]

Thus

\[
E(a)>\frac4{615}+\frac{1152}{150775}
=\frac{262316}{18545325}.
\]

## 6. Final exact inequality and certified slack

The uncorrected term is

\[
4(2-a-\log(a-1))
=4\left(\frac{29}{125}+\log\frac{125}{96}\right)
<\frac{248}{125}.
\]

Hence the source's `K` satisfies

\[
K\!\left(\frac{221}{125}\right)
<\frac{248}{125}-\frac4{615}-\frac{1152}{150775}
=\frac{182658044}{92726625}=:U.
\]

The target constant is exactly

\[
1.9728=\frac{1233}{625}.
\]

The envelope gap is

\[
\frac{1233}{625}-U
=\boxed{\frac{1365209}{463633125}}>0.
\]

Therefore

\[
\boxed{K(221/125)<1.9728}.
\]

More quantitatively, because the bound `K<U` is strict,

\[
1.9728-K(221/125)
>\frac{1365209}{463633125}.
\]

The decimal `0.00294458900019...` is merely a diagnostic rendering of this exact rational slack and is not used in the proof.

## 7. Reproducibility and claim status

`outputs/G803/verify_exact.py` uses only Python `fractions.Fraction` for the load-bearing calculations and asserts every rational identity above. It reproduces

- `E1 = 4/615`,
- `E2 = 1152/150775`,
- `U = 182658044/92726625`,
- `1233/625-U = 1365209/463633125`.

**Claim ledger**

- `proved_lemma`: conditional on the source's analytic formula defining the correction, the entire numerical comparison at `a=221/125` is proved by exact rational arithmetic.
- `repair`: the closed rectangles include the excluded measure-zero boundary `L=1/2`; half-open rectangles repair this exactly.
- `open`: all non-numerical Bado interfaces assigned to the other hostile audits, the full `(1+1.768)` claim until those interfaces pass, and binary Goldbach itself.

No first false numerical enclosure was found. No Lean/lake command was run. No push was performed. **Goldbach remains OPEN.**
