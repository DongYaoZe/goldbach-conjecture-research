# Route398 — repaired Li--Liu G8 sieve interface

Status: **LOCAL SOURCE REPAIR PASS; WHOLE PAPER NOT RE-AUDITED.**

G760's reported mismatch in the printed Li--Liu `G8` invocation is real: the displayed `z=N^{1/2}` does not satisfy the stated `Sieve-WF` condition `z<=Q^{1/2}`, and the formal `s` is outside the printed range.

G810 supplies a clean source-internal repair. By monotonicity, lower the upper-sieve sifting threshold to

\[
z_0=Q^{1/2}.
\]

Then the same well-factorable lemma applies legally at its endpoint `s=2`, the arithmetic-progression level `Q` is unchanged, and

\[
V(Q^{1/2})F(2)=(8+o(1))C(N)/\log N.
\]

Hence the limiting `g_8<=0.60962` coefficient is unchanged up to `o(1)`, and the final `4D` reserve tends to `0.00172>0.0016`; the published `0.0004` theorem constant survives this local defect asymptotically.

Classification: the printed G8 line is **invalid as written but locally repairable**. This should not be used either to reject the whole `(1+1.9)` theorem or to claim full source certification of every other `G_i`.
