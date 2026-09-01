# G754 SOURCE_AUDIT

Date: 2026-09-01 (+08:00)

## Positive/structural project inputs used before blind freeze

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G754.md`, SHA-256 `53e835bf281365d313ccba928f2852faacab8e5fa01583d1672fd32f096a8533`.
- Route194, SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`.
- Route201, SHA-256 `d7ff913e9e1e32b2463be5e775f2eacf7ef09c2a0fd093892d054579a579f404`.
- Route204, SHA-256 `72f6814c81327637c814ef99cd08c1e275a396e436037a1259d184a896f31f0f`.
- Route206, SHA-256 `3c015cc956e009b8cb7852cc600ff182b1cf0b99812c08384e75121709f40fc1`.
- Route371, SHA-256 `13932c1b362d311156036537a44523213006537d391a0319a515038f140a354c`.
- Frozen G462 RESULT, SHA-256 `5cf953e51d31926570b17b32aecc861bd22e8548f89b6667c71885613e301392`.
- Frozen G679 RESULT, SHA-256 `db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3`.
- Frozen G718 RESULT, SHA-256 `56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`.
- Frozen G740 RESULT, SHA-256 `cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72`.

The decisive epsilon-squared/Kloosterman-shell identity itself is proved from finite character orthogonality and CRT in G754; it does not import an external theorem.

## Current fixed-modulus Kloosterman primary source read directly

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311. Cached source archive:

`literature/blomer_pascadi_2607.24311_source`

SHA-256:

`8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`.

The source was read directly from `main.tex` in the archive.

### General bilinear theorem

Theorem `thm:bilinear-forms-general` states, for intervals of lengths `M,N<=c`,

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\ll \|\alpha\|\|\beta\|c^{1+o(1)}H(M,N,c),
\]

with, among its explicit positive summands,

\[
\boxed{\frac{M^{1/15}+N^{1/15}}{c^{1/15}}.}
\]

This one printed summand is sufficient for G754's full-Fourier restoration no-go. On a Fourier block of length `M=c^theta` and the physical material-frequency interval `N=H=c^eta`, `eta=2 beta-1 in (1/7,1/6)`, the theorem can certify at most a local power saving

\[
\delta_{loc}\le \frac{1-\max(\theta,\eta)}{15}.
\]

The exact Fourier vector has `c^(1-theta)` such blocks. Even granting the best positive Cauchy restoration costs only the square root of the block count, it costs

\[
c^{(1-\theta)/2}.
\]

If `theta>=eta`, the net exponent is bounded above by

\[
\frac{1-\theta}{15}-\frac{1-\theta}{2}
=-\frac{13}{30}(1-\theta)<0.
\]

If `theta<eta`, then

\[
\frac{1-\eta}{15}-\frac{1-\theta}{2}
\le
\frac{1-\eta}{15}-\frac{1-\eta}{2}<0.
\]

At `theta=1`, the displayed theorem summand equals `1`, so there is no local saving to begin with. Thus this current general-modulus fixed-c theorem cannot survive positive restoration of the exact full prime-Fourier width.

### Pólya--Vinogradov complement

Theorem `polyaV` gives

\[
\sum_{m,n}\alpha_m\beta_nS(am,n;c)
\ll \|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{(MN)^{1/2}}{c^{3/4}}+
\frac{N^{1/2}}{c^{1/2}}+
\frac{M^{1/2}}{c^{1/4}}
\right).
\]

At full Fourier width `M=c`, its last term is `c^{1/4}`, so it does not save either.

No theorem from this source is claimed to control the whole G754 packet. The source is used only to classify the literal top-shell fixed-modulus interface and to prove a negative architecture statement for blockwise/direct-sum positive restoration.

## Strict-blind freeze and post-freeze comparison

Before opening any G742 or Route376 material, `outputs/G754/PROVISIONAL.md` was made read-only and hashed:

`6a25f0a9d768fc0eb99edbf211ad5aac81beb3eb5fb14b55c8659a9533477635`.

Only afterward was frozen `outputs/G742/RESULT.md` validated. Its actual SHA-256 equals its declared hash:

`3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e`.

Post-freeze comparison found exact agreement on the main algebra:

\[
\frac{\mu(r)}{\phi(r)}\sum_{\chi\bmod r}^{*}\varepsilon_\chi^2\chi(t)
=
\frac1{r\phi(r)}\sum_{d\mid r}\mu(d)\phi(d)
S(1,\overline{(r/d)}^2\bar t;d).
\]

G754's independently derived coefficient

\[
\frac1r\sum_{dt=r}\frac{\mu(d)}{\phi(t)}S(1,\cdots;d)
\]

is identical because `phi(r)=phi(d)phi(t)` for squarefree `r=dt`.

G742 independently reaches the same full-Fourier-width obstruction using a different theorem-facing audit. Route376 records the same maintained frontier. Those are comparison evidence only; they were not inputs to the strict-blind derivation.

## Withdrawn/corrected sources

No withdrawn or corrected result is used positively by G754. No target averaging is used.
