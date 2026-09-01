# G873 POSTFREEZE COMPARISON — G824

Date: 2026-09-01  
G873 RESULT was frozen before this comparison.  
Frozen G873 SHA-256: `43d63c38c30594a7c8bb9bf8df0e6742d8e74c2f3ead1946cfeb7a3dc35a0b46`.  
Frozen G824 SHA-256: `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.

## Comparison verdict

\[
\boxed{\textbf{G873 AND G824 ARE COMPLEMENTARY; G824 REFINES THE INNER TOP DEFICIT, WHILE G873 DELETES NEW COMPLEMENT-PRIME COMPONENTS.}}
\]

No frozen G873 theorem is refuted by G824. The important integration correction is semantic:

- G873's `H^{1/2}` is the **exact top-shell deficit of the Bourgain--Garaev prime--prime insertion**;
- after unblinding G824, it is **not** the best currently certified all-method top-shell deficit for strict `eta<1/6`.

G824's direct proof-level Bettin--Chandee insertion keeps `h,p_1,p_2` coherent and gives on `E=Q^xi`

\[
\Delta_{BC}(\eta,\xi)
=-\frac1{20}+\frac45\eta-\frac34\xi
\]

for the binding inner-collar branch, while G823/G873's prime--prime Bourgain--Garaev insertion gives

\[
\Delta_{BG}(\eta,\xi)=\frac{\eta-3\xi}{2}.
\]

Therefore the best frozen G823+G824 generic deficit is

\[
\boxed{
\Delta_{\rm generic}(\eta,\xi)
=\min\left\{\frac{\eta-3\xi}{2},
-\frac1{20}+\frac45\eta-\frac34\xi\right\}.
}
\]

At the literal top `E=1` (`xi=0`), G824 improves the generic deficit to

\[
\boxed{
\min\left\{\frac\eta2,\frac45\eta-\frac1{20}\right\},
}
\]

which is the BC branch for every strict `eta<1/6` and ties Bourgain--Garaev at `eta=1/6`. At the lower maintained endpoint `eta=1/7`, this is `9/140` rather than `1/14`.

## G873's new component theorem survives intact

G824 does not spend any prime factor of the complementary conductor `e`. G873's independent prime/almost-prime Bourgain--Garaev attachment therefore remains genuinely additional.

For

\[
E=Q^\xi,\qquad P^+(e)=Q^\rho,
\]

G873 gives the component exponent

\[
\boxed{
\Delta_{\rm mark}(\eta,\xi,\rho)
=\frac{\eta-3\xi-\rho}{2}.
}
\]

Thus

\[
\boxed{
\rho>\eta-3\xi
\iff
P^+(e)>H/E^3
}
\]

still yields a new fixed-power component deletion. In particular, prime complements (`rho=xi`) are deleted for `xi>eta/4`, i.e. `E>H^{1/4}`. G824 contains no theorem that produces this divisor-component frontier.

On a nontrivial complement component, the parent should therefore use

\[
\boxed{
\Delta_{\rm combined}(\eta,\xi,\rho)
=\min\left\{
\Delta_{BC}(\eta,\xi),
\Delta_{BG}(\eta,\xi),
\Delta_{\rm mark}(\eta,\xi,\rho)
\right\},
}
\]

with the marked term available only on the legally marked squarefree complementary-prime cell. Since

\[
\Delta_{\rm mark}=\Delta_{BG}-\rho/2,
\]

it always improves the generic Bourgain--Garaev exponent whenever a positive-size marked prime is available.

Relative to the BC branch,

\[
\Delta_{\rm mark}<\Delta_{BC}
\]

exactly when

\[
\boxed{10\rho+15\xi+6\eta>1.}
\]

This is only a comparison of already proved component bounds; no extra theorem is introduced here.

## Wright II comparison

Both children independently checked Wright II, arXiv:2608.27732, after it appeared on 2026-08-27.

- G873 classified it as not a literal fixed-`d` prime--prime / prime--almost-prime replacement.
- G824 performed the deeper subdyadic-restoration ledger and showed that artificial partition of the full dyadic physical families loses more than the theorem's subdyadic gain.

These conclusions agree. Parent integration should prefer G824's more detailed Wright-II no-go ledger.

## Parent-facing integrated statement

> G873 hostile-certifies G823's Bourgain--Garaev divisor frontier and proves that `(k_1,k_2)=(1,1)` is source-parameter optimal. Its new contribution beyond G823/G824 is the marked complementary-prime theorem: if `E=Q^xi` and `P^+(e)=Q^rho`, then the component has excess `(eta-3xi-rho)/2`, so `P^+(e)>H/E^3` is fixed-power deleted; in particular prime complements are deleted for `E>H^(1/4)`. After unblinding G824, the generic literal top-shell deficit should no longer be reported as Bourgain--Garaev's `eta/2` alone: the proof-level Bettin--Chandee insertion improves it to `min(eta/2,4eta/5-1/20)`, equal to the BC branch for strict `eta<1/6`. The combined theorem interface is therefore the minimum of the generic BG, proof-level BC, and legally available marked-prime exponents. None closes `E=1`; M2 and Goldbach remain open.

\[
\boxed{\textbf{M2 OPEN; Goldbach OPEN.}}
\]
