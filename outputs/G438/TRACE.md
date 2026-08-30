# G438 TRACE

Date: 2026-08-30
Durable child: `goldbach-g438-260830`
LWS session: `s_7ac6ce076009915fc761c6ab`

## Independence fence

The task explicitly forbids reading G427 or Parent Route181 before freezing `PROVISIONAL.md`. Before the provisional freeze I read only:

- `tasks/G438.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_115_Baker_Route106_boundary_sector_candidate.md`;
- `synthesis/PARENT_ROUTE_180_reopened_Baker_later_U1_upper_candidate.md` only for nearby non-forbidden context;
- Irving 2013 primary source `outputs/G423/sources/irving2013.pdf` and its text extraction, especially Section 3 and page 10.

No G427 RESULT/TRACE and no Parent Route181 was opened before provisional freeze. Other sibling RESULT/TRACE files were not used.

## Primary-source audit

Primary paper: A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (29 Jan 2013).

The existing text extraction loses some overbars, so pages 6–10 of the primary PDF were rendered under the child directory and inspected visually. This confirmed:

- Section 3 uses the Kloosterman fraction `e(a \overline{lm}/q)`;
- Lemma 3.2 statement and exponents;
- the proof's internal reciprocity and summation-by-parts conductor factor;
- removal of the temporary coefficient-coprime-to-a assumption;
- Lemma 3.4's max-over-coprime-numerator form and fixed-a form;
- page 10's Vaughan decomposition, divisor-bounded coefficient statement, Type-I/II ranges, and treatment of `lm ~ x`.

## Independent algebra

For `(c,q)=1` and `(p,cq)=1`, reciprocity gives

`bar(c)/q + bar(q)/c = 1/(cq) (mod 1)`.

Multiplying by `A bar(p)` gives the exact identity

`e_q(A overline(c p)) = e_{cq}(A bar(p)) e_c(-A bar(q) bar(p))`.

A finite Python sanity check over many small coprime `(c,q,p,A)` examples found maximum floating discrepancy about `2.1e-15`, confirming the sign/normalization.

After fixing `q=r (mod c)`, the residual mod-c factor is Fourier-expanded over Dirichlet characters. With normalized coefficients `gamma`, Parseval gives `sum |gamma|^2=1` and hence `sum |gamma| <= sqrt(phi(c))`.

## Independent Irving-interface findings

1. **Type II:** After a fixed `(h,r,chi)` packet, the fixed character twist factorizes over Vaughan variables as `chi(lm)=chi(l)chi(m)`. Thus the alpha/beta arrays are fixed with respect to the transformed modulus `C=cq`. Irving Lemma 3.2 permits arbitrary bounded arrays and has no `L,M <= Q` hypothesis.
2. **Subset enlargement:** `q~Q` maps exactly to `C=cq~cQ`. After absolute values, the transformed subset may be enlarged to all `C~cQ`. On enlarged moduli not divisible by `c`, a Dirichlet character modulo `c` can vanish on non-units; this only decreases coefficient magnitude and remains source-legal.
3. **Material frequency:** Route115 gives `H = PQ/N * N^{o(1)}` at the power scale. On a fixed nonzero frequency packet `A=A_h=h N_0` with `N_0=N^{1+o(1)}` fixed after small-gcd data are frozen, so `|A| <= PQ N^{o(1)}`. With `LM~P`, transformed scale `Q'=cQ`, Irving's factor `(1+A/(LMQ'))^{1/2}` is uniformly `N^{o(1)}` over all material frequencies.
4. **Type I:** Leave the original modulus untouched. `e_q(A overline(c n))=e_q((A bar c) bar n)`, and on the primitive family `(A,q)=1`, so Irving Lemma 3.4's `max_(a,q)=1` absorbs the varying numerator.
5. **Vaughan:** Irving page 10 explicitly allows divisor-bounded coefficients to be absorbed into the epsilon factor. Fixed character/copimality twists preserve this. The transformation does not alter `x`, `LM~x`, or the Vaughan cutoff ranges.
6. **c-loss:** crude total Type-II cofactor loss after residue splitting, character L1, and `Q->cQ` is `c^{5/2+eps}` for the first Lemma-3.2 term and `c^{2+eps}` for the second. Since `c=N^{o(1)}`, both are subpower.

## Provisional freeze

`PROVISIONAL.md` was written independently with SHA-256:

`22548827568e071bf20e51e166d7ab226c018238a2c421d5fc67ba66782d99b8`

It is to be made read-only before any G427/Route181 comparison is opened.

Goldbach remains OPEN.

## Post-freeze comparison

After PROVISIONAL was frozen read-only, G427 RESULT and Parent Route181 were opened. They agree with the independent audit on the exact reciprocity identity, character split, fixed Type-II numerator, subset enlargement, untransformed Type-I Lemma-3.4 use, and material-frequency conductor ledger.

The exact project packet in G427 is `A=nh/s`, `q=p1*a/s`, `s=(nh,a)`. This sharpens the provisional generic notation and confirms that A is fixed for each frozen `(g,a,c,s,h)` packet. The literal Lemma-3.2 denominator after transfer is `LM*cQ`; suppressing the factor c in a fixed-power ledger only weakens the conductor bound and is harmless because `c=N^{o(1)}`.

G438 does not independently re-run the complete Route119 exponent restoration; its final result certifies the narrow theorem interface requested by the task.

## Finalization

- RESULT SHA-256: `67c8913305b2c24f68a5499eea8fef0fd10a7c8a575aa10e3d788f10badeaa61`
- RESULT frozen read-only and hash re-verified.
- PROVISIONAL SHA-256: `22548827568e071bf20e51e166d7ab226c018238a2c421d5fc67ba66782d99b8`; PROVISIONAL remains read-only.
- Final restricted scope contains only PROVISIONAL.md, RESULT.md, TRACE.md under outputs/G438.

