# G535 PROVISIONAL — blind independent conductor-lift reassembly

Date: 2026-08-31  
Blindness status: **FROZEN BEFORE READING G517 / Route225 / Route227 / G517-derived synthesis**.

## Provisional verdict

Work throughout on the squarefree near-primitive M2 modulus `q`, with exact coprimality of the physical arguments to `q` retained. Write
\[
q=rs,
\]
where a character modulo `q` has exact primitive conductor `r` and lift `s=q/r`.

Let `A` denote the multiplicative physical variable (in Route190/201, `A=p_1p_2`) and `B` the additive numerator variable (`B=Nh`). Define the outer-signed exact conductor-`r` lift kernel
\[
\mathcal K_{q,s}(A,B)
:=
\frac{\mu(q)}{\phi(q)}
\sum_{\substack{\chi\ (q)\\ \operatorname{cond}(\chi)=q/s}}
\tau_q(\chi)\chi(A)\overline{\chi(B)}.
\tag{P1}
\]

For squarefree `q=rs`, induction from a primitive `chi^* mod r` gives the exact Gauss relation
\[
\tau_q(\chi)=\mu(s)\chi^*(s)\tau_r(\chi^*).
\tag{P2}
\]
Since `mu(q)=mu(r)mu(s)` and `phi(q)=phi(r)phi(s)`, (P1) becomes
\[
\boxed{
\mathcal K_{q,s}(A,B)
=
\frac{\mu(r)}{\phi(s)}
\frac1{\phi(r)}
\sum_{\chi^*\ (r)}^*
\tau_r(\chi^*)\chi^*(sA)\overline{\chi^*(B)}.
}
\tag{P3}
\]

Apply the exact primitive Gauss projector identity at modulus `r`:
\[
\frac1{\phi(r)}
\sum_{\chi^*\ (r)}^*
\tau_r(\chi^*)\chi^*(X)\overline{\chi^*(Y)}
=
\sum_{m\mid r}
\frac1{\phi(m)}
 e_{r/m}(Y\overline{mX}).
\tag{P4}
\]
Here and below inverses are taken only on the retained coprime support.

Putting `X=sA`, `Y=B`, and then `n=sm`, one gets
\[
\boxed{
\mathcal K_{q,s}(A,B)
=
\sum_{m\mid q/s}
\frac{\mu(q/(sm))\mu(m)}{\phi(s)\phi(m)}
 e_{q/(sm)}(B\overline{smA})
}
\tag{P5}
\]
and, because `s,m` are coprime squarefree,
\[
\boxed{
\mathcal K_{q,s}(A,B)
=
\sum_{\substack{n\mid q\\s\mid n}}
\frac{\mu(q/n)\mu(n/s)}{\phi(n)}
 e_{q/n}(B\overline{nA}).
}
\tag{P6}
\]

This is the exact lift-to-divisor-projector transform.

## 1. Full reassembly of all conductor lifts

Summing (P6) over **all** lifts `s|q` gives
\[
\sum_{s\mid q}\mathcal K_{q,s}(A,B)
=
\sum_{n\mid q}
\frac{\mu(q/n)}{\phi(n)}
\left(\sum_{s\mid n}\mu(n/s)\right)
 e_{q/n}(B\overline{nA}).
\tag{P7}
\]
But
\[
\sum_{s\mid n}\mu(n/s)=(1*\mu)(n)=1_{n=1}.
\]
Hence
\[
\boxed{
\sum_{s\mid q}\mathcal K_{q,s}(A,B)
=\mu(q)e_q(B\bar A).
}
\tag{P8}
\]
This is exactly the original signed physical reciprocal kernel. Thus summing conductor lifts linearly before Cauchy is an invertible Möbius reassembly, not an independent cancellation source.

## 2. All nonprimitive lifts are the negative proper primitive-projector correction

The primitive `s=1` term is Route201's divisor-projector expansion:
\[
\mathcal K_{q,1}(A,B)
=
\sum_{n\mid q}
\frac{\mu(q/n)\mu(n)}{\phi(n)}
 e_{q/n}(B\overline{nA}).
\tag{P9}
\]
Its `n=1` term is
\[
\mu(q)e_q(B\bar A),
\]
exactly the original physical M2 face. The terms `n>1` are the proper primitive-projector correction.

Subtracting (P9) from (P8) gives
\[
\boxed{
\sum_{\substack{s\mid q\\s>1}}
\mathcal K_{q,s}(A,B)
=
-
\sum_{\substack{n\mid q\\n>1}}
\frac{\mu(q/n)\mu(n)}{\phi(n)}
 e_{q/n}(B\overline{nA}).
}
\tag{P10}
\]
Therefore the answer to the first requested question is **YES**: after all nonprimitive conductor lifts are assembled linearly, they are exactly the negative of the complete proper-divisor primitive-projector correction.

The answer to the second requested question is **NO** if “m=1 face cancels” means the original physical `m=1` projector face. The nonprimitive sum (P10) has no `n=1` term at all. The `m=1`/`n=1` face survives exactly and is the whole fully reassembled kernel (P8). What cancels are all proper faces `n>1`.

So the correct structural slogan is

\[
\boxed{
\text{primitive projector}
+
\text{all nonprimitive lifts}
=
\text{physical }m=1\text{ face}.
}
\tag{P11}
\]
not “everything cancels”.

## 3. Principal/conductor-one component is essential

The lift `s=q` corresponds to conductor `r=1`, i.e. the principal character modulo `q` induced from the trivial primitive character modulo `1`. Formula (P3) gives
\[
\mathcal K_{q,q}(A,B)=\frac1{\phi(q)}.
\tag{P12}
\]
This term is small facewise but is algebraically necessary for the full Möbius cancellation in (P7). Dropping it before reassembly breaks the exact proper-projector cancellation. Thus the principal/zero-conductor component must remain in the exact linear identity even if a later analytic estimate treats it cheaply.

For the squarefree M2 family there is no extra imprimitive-Gauss zero from repeated lift primes: `(r,s)=1` and `s` is squarefree. Extending (P2) outside that squarefree/coprime setting would be illegal without restoring the usual zero conditions.

## 4. Truncated lift divisor transform

Let `S>=1` and retain only lifts `s|q` with `s<=S`. Summing (P6) gives
\[
\boxed{
\sum_{\substack{s\mid q\\s\le S}}
\mathcal K_{q,s}(A,B)
=
\sum_{n\mid q}
\frac{\mu(q/n)}{\phi(n)}
\kappa_S(n)
 e_{q/n}(B\overline{nA}),
}
\tag{P13}
\]
where
\[
\boxed{
\kappa_S(n):=
\sum_{\substack{s\mid n\\s\le S}}
\mu(n/s).
}
\tag{P14}
\]
This is the requested truncated lift divisor transform.

For `n=1`,
\[
\kappa_S(1)=1
\]
for every `S>=1`, so the physical `m=1` face is always present.

For every proper `1<n<=S`, all divisors of `n` are included and
\[
\kappa_S(n)=\sum_{s\mid n}\mu(n/s)=0.
\tag{P15}
\]
Hence the truncated reassembly cancels **all proper projector faces of divisor size at most `S` exactly**. Residual proper faces are supported on `n>S`:
\[
\kappa_S(n)
=-
\sum_{\substack{s\mid n\\s>S}}
\mu(n/s)
\qquad(n>1).
\tag{P16}
\]

This is an exact linear identity, but the residual coefficients are not monotone in `S`: adding one lift can cancel or temporarily re-create a deeper projector face until the full divisor lattice has been summed. Therefore one must not bound successive lift contributions facewise and infer monotone cancellation.

Route206 says lifts beyond a sufficiently large polylogarithmic cutoff are arbitrary-log negligible **as the original lift family inside the character moment**. Combining that certified tail statement with (P13) is legal only at the level of the whole residual transform: the `n>S` projector packet is another exact coordinate for the omitted large-lift tail. It is not licensed to declare every individual `n>S` projector face negligible.

## 5. Fixed test q=3p, s=3

Let `p>3` be prime, `q=3p`, and consider exactly the lift `s=3`, so `r=p`. Formula (P5) has `m=1,p` and gives
\[
\boxed{
\mathcal K_{3p,3}(A,B)
=-\frac12 e_p(B\overline{3A})
-\frac1{2(p-1)}.
}
\tag{P17}
\]

The primitive projector `s=1` has the corresponding proper faces
\[
+\frac12 e_p(B\overline{3A})
\tag{P18}
\]
from `n=3`, and
\[
+\frac1{2(p-1)}
\tag{P19}
\]
from `n=3p`. Therefore the single fixed lift `s=3` cancels those two primitive proper faces exactly.

For the truncated set `s<=3` (thus `s=1,3` when `p>3`),
\[
\kappa_3(3)=\mu(3)+1=0,
\]
and
\[
\kappa_3(3p)=\mu(3p)+\mu(p)=1-1=0.
\]
The remaining proper face is `n=p`, for which only `s=1` is present and
\[
\kappa_3(p)=\mu(p)=-1.
\]
Thus this fixed test matches the general transform exactly.

A hostile warning appears if the cutoff later passes `p` but not `3p`: then the new `s=p` contribution makes
\[
\kappa_S(3p)=1-1-1=-1,
\]
so the deepest `n=3p` face temporarily reappears; only the conductor-one lift `s=3p` restores the final `+1` needed for total zero. This demonstrates why the cancellation is Möbius-divisor reassembly, not monotone damping.

## 6. Finite direct character-enumeration check

Without reading any blinded G517 material, Dirichlet characters were directly enumerated for squarefree moduli `q=15,21,35`. For coprime test pairs `(A,B)`, the following were checked numerically to errors below `10^{-15}`:

1. the sum of all exact conductor-lift kernels equals `mu(q)e_q(B bar A)`;
2. each individual `s`-lift agrees with (P5)/(P6);
3. the sum of `s>1` lifts equals minus the proper primitive-projector correction;
4. primitive plus nonprimitive lifts leaves the `m=1` physical face.

This finite check is evidence for signs/orientations only; the proof is the exact algebra above.

## 7. Provisional research conclusion

The blind independent conclusion is:

- **proved_lemma:** all nonprimitive `s>1` lifts, reassembled linearly before Cauchy, are exactly the negative proper primitive-projector correction;
- **proved_lemma:** every proper projector face cancels in the full lift sum;
- **refuted wording if proposed:** the `m=1` physical face does **not** cancel; it is exactly what survives;
- **proved_lemma:** the truncated lift transform is (P13)--(P14), with all `1<n<=S` proper faces canceled and only a whole residual `n>S` packet remaining;
- **proved_lemma:** the fixed `q=3p,s=3` lift is (P17) and exactly cancels the primitive `n=3` and `n=3p` faces;
- **guardrail:** the conductor-one/principal lift `s=q` is algebraically necessary for full cancellation of the deepest proper face;
- **strategic consequence:** Route206's polylog lift compression, when combined with linear reassembly, cannot delete M2 by projector cancellation alone. It returns the original physical `m=1` critical packet plus a residual transform equivalent to the already-controlled omitted large-lift tail. The critical physical packet therefore remains.

Goldbach remains open.
