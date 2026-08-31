# Route336 — candidate exact U1 affine singular-series arithmetic centering

Status: **NEW EXACT NORMALIZATION CANDIDATE from G674, consistent with hostile-certified Routes316/G671. Needs independent replay before parent promotion as the maintained Stage-A interface.** No U1 deletion.

For each legal nonzero-shift affine cell `omega`, let `S_{E,omega}` be the singular series with every already-conditioned local prime removed and `V_{E,omega}` the matching uniform/archimedean principal model. Retain the exact signed/complex physical coefficient `W_omega`.

Then the principal-centered packet has the exact decomposition

\[
\boxed{
\sum_\omega W_\omega(\mathcal I_\omega-\mathcal V_{E,\omega})
=
\mathcal M_{arith}^{E}
+
\mathcal R_{SS}^{E},
}
\]

with

\[
\boxed{
\mathcal M_{arith}^{E}
=
\sum_\omega W_\omega(\mathfrak S_{E,\omega}-1)\mathcal V_{E,\omega},
}
\]

and

\[
\boxed{
\mathcal R_{SS}^{E}
=
\sum_\omega W_\omega(\mathcal I_\omega-\mathfrak S_{E,\omega}\mathcal V_{E,\omega}).
}
\]

This is a legal arithmetic-centering/compensation identity **before positivity**; it prevents the deterministic singular-series bias from being mislabelled as fluctuation. It does not prove the arithmetic main is small.

The ordered Euler ladder

\[
\mathfrak S_E-1
=
\sum_{j\ge1}S_{j-1}(\sigma_{\ell_j}-1)
\]

is the exact no-double-counting local subtraction ledger. Truncating the Euler main at `z` has logarithmic relative tail

\[
\left|\log\frac{\mathfrak S_E}{\mathfrak S_{E,\le z}}\right|
\ll_K \frac{\log N}{z\log z}+\frac1z.
\]

Thus `z=(log N)^{1+eta}` gives fixed-log arithmetic-main precision, but the corresponding literal primorial is too large to use as one physical modulus; the compensation should be carried analytically in Euler/divisor/Ramanujan form.

Two genuinely open stages remain: signed smallness/cancellation of `M_arith^E`, and an extra fixed logarithm for the singular-series-centered covariance `R_SS^E`.
