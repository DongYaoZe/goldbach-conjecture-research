# G665 independent moving-level check (frozen before Route309)

Date: 2026-08-31

Starting only from hostile-certified Route305, the explicit DFI block
\[
\mathcal K^{\pm}_{q,r}(d,k;\xi)=\sum_{s,c\asymp P^{1/2}}\alpha_s^{\pm}\beta_c^{\pm}V^{\pm}(s,c)e_q(\pm rsc)S(A\bar d,k;sc),
\]
and the ABL primary Kuznetsov proof, the effective additive conductor for fixed `(q,r,s)` is
\[
q_s=q/(q,rs).
\]
Splitting `c` modulo `q_s`, the Kloosterman moduli `sc` run in a cusp-progression of modulus `s q_s`. In ABL's notation the automorphic level is the product of the congruence conductor and cusp denominator. Therefore the literal moving level is
\[
\boxed{L_s=s\,q/(q,rs).}
\]
If the DFI residue `r` is primitive modulo q, this is `lcm(s,q)`.

For the two balanced sides this yields
\[
\boxed{L_+=s_1q/(q,rs_1),\qquad L_-=s_2q/(q,rs_2).}
\]
They share the same `q,r,d,k` but depend on independent balanced variables `s_1,s_2`; hence a coefficient-preserving spectral transform naturally produces a Hadamard/product of two spectra at separately moving levels.

Since `s_i\asymp P^{1/2}` and `q\le P^{1/2+o(1)}`, always `L_\pm\le P^{1+o(1)}`. The statement `L_\pm\asymp P^{1+o(1)}` is literally true only on the critical top-conductor / subpower-gcd blocks (`q=P^{1/2-o(1)}`, `(q,rs_i)=P^{o(1)}`). Lower-q or large-gcd blocks have lower level and should be kept distinct unless separately shown subcritical.

This moving-level derivation is independent of Route309 and was frozen before Route309 was opened.
