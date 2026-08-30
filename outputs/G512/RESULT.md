# G512 RESULT — hostile source audit of the G496 M1 conductor repair

Date: 2026-08-31
Durable child: `goldbach-g512-260830`
Logical session: `s_8e0e56a490529e1a7f0dfb8e`

## Verdict

\[
\boxed{\textbf{PASS}}
\]

The G496 repair of Route207 is correct at the stated `N^{o(1)}` theorem-facing scale.

Principal centering removes only the principal character modulo `q`. For squarefree `q`, every nonprincipal character induced from a primitive conductor `d|q`, `d>1`, survives. Grouping the `q`-multiples of a fixed primitive conductor gives weight

\[
\boxed{W_d=\frac{N^{o(1)}}d,}
\]

and the primitive multiplicative large sieve on a dyadic block `d~D` gives

\[
\boxed{
V_A(D)\ll (D+X/D)X N^{o(1)}.
}
\]

Since `D<=Q` and

\[
K=X/Q,
\]

the desired `QX` scale is automatic exactly for

\[
\boxed{D\ge K.}
\]

Thus

\[
\boxed{
V_A^{d\ge K}\ll QX N^{o(1)},
}
\]

while the low primitive-conductor spectrum remains a separate obstruction.

Goldbach remains **OPEN**.

---

## 1. Exact low-conductor form

There is one precision refinement to G496's displayed remainder.

If

\[
q=dr
\]

with `chi^* mod d` primitive, the induced character modulo `q` is

\[
\chi(n)=\chi^*(n)1_{(n,r)=1}.
\]

Hence for the actual tensor-separated M1 coefficient

\[
a_{p,t_1}=\alpha_p\beta_{t_1},
\]

the exact induced sum is

\[
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)
=
P_{\chi^*}^{(r)}T_{1,\chi^*}^{(r)},
\]

where

\[
P_{\chi}^{(r)}
=
\sum_{p\asymp P\atop p\nmid r}\alpha_p\chi(p),
\qquad
T_{1,\chi}^{(r)}
=
\sum_{t_1\asymp T_1\atop t_1\nmid r}\beta_{t_1}\chi(t_1).
\]

Therefore the exact remainder is

\[
\boxed{
\mathcal E_{<K}^{\rm exact}
=
\sum_{2\le d<K}
\sum_{\chi\bmod d}^{*}
\sum_{\substack{r:\,dr\sim Q\\(r,d)=1}}
\frac{\mu^2(dr)}{\phi(dr)}
|P_{\chi}^{(r)}T_{1,\chi}^{(r)}|^2.
}
\tag{1.1}
\]

G496 writes the simpler envelope

\[
\boxed{
\mathcal E_{<K}
=
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)
\right|^2.
}
\tag{1.2}
\]

This simplification is valid at power scale. The `q/d` local coprimality only deletes the prime divisors of `r`; the corresponding correction terms are bounded by

\[
P^2N^{o(1)}+T_1^2N^{o(1)}+KN^{o(1)},
\]

which are fixed-power smaller than

\[
QX=QPT_1
\]

throughout M1.

So (1.2) is a legitimate upper envelope, not a fatal loss of exactness.

---

## 2. Re-derivation of the conductor weight

For squarefree `q=dr`,

\[
\frac1{\phi(q)}
=
\frac1{\phi(d)\phi(r)}.
\]

Hence

\[
\sum_{q\sim Q\atop d\mid q}
\frac{\mu^2(q)}{\phi(q)}
=
\frac1{\phi(d)}
\sum_{r\asymp Q/d\atop (r,d)=1}
\frac{\mu^2(r)}{\phi(r)}
=
\frac{N^{o(1)}}d.
\]

This is the induced-character multiplicity that the original Route207/G461 large-sieve line omitted.

Montgomery–Vaughan's 1973 primary paper explicitly groups characters induced by the same primitive character in its Section 8; induced repetitions are not removed for free.

---

## 3. Primitive large-sieve block and threshold

The standard primitive multiplicative large sieve gives

\[
\sum_{d\le D}\frac d{\phi(d)}
\sum_{\chi\bmod d}^{*}
\left|\sum_n c_n\chi(n)\right|^2
\ll
(D^2+X)
\sum_n|c_n|^2.
\]

For the M1 compressed semiprime coefficient,

\[
\sum_n|c_n|^2\ll XN^{o(1)}.
\]

On `d~D`, the additional `1/d` conductor multiplicity contributes a factor `D^{-1}`, so

\[
V_A(D)
\ll
\frac{D^2+X}{D}X N^{o(1)}
=
(D+X/D)X N^{o(1)}.
\]

The term `DX` is harmless because `D<=Q`. The second term is at most `QX` precisely when

\[
X/D\le Q,
\]

i.e.

\[
\boxed{D\ge X/Q=K.}
\]

This part of G496 is fully confirmed.

---

## 4. The physical p*t1 coefficient has structure, but not automatic orthogonality

The hostile arbitrary-sequence stress test in G496 was only a refutation of a coefficient-uniform claim. It was not a counterexample to the physical M1 sequence.

For the actual coefficient one has the exact factorization

\[
\boxed{
\sum_{p,t_1}\alpha_p\beta_{t_1}\chi(pt_1)
=
P_\chi T_{1,\chi}.
}
\tag{4.1}
\]

This is genuine extra structure.

However it does **not** kill the low spectrum automatically:

- neither prime-character sum is identically zero for a nonprincipal character;
- the M1 coefficient has `kappa(u)=-8`, a constant sign on the three-prime fiber;
- the low-conductor object is a sum of positive squares, so outer Möbius signs are no longer available there;
- principal centering projects out only conductor `d=1`;
- a primitive nonprincipal character still induces to every squarefree `q` multiple of its conductor.

Thus any benefit from (4.1) requires an additional analytic theorem for the two prime-character factors or their aggregate variance.

There is no hidden exact orthogonality missing from G496.

---

## 5. Favorable physical scales do not close the theorem by themselves

On the strict M1 strip,

\[
P>K^4,
\qquad
T_1>K^3.
\]

Therefore every low conductor `d<K` satisfies

\[
d<P^{1/4},
\qquad
d<T_1^{1/3}.
\]

This is favorable for future Burgess/zero-density/prime-distribution attacks.

But when `K=N^{\kappa}` has fixed positive exponent, the low-conductor energy must improve from the generic `X^2` scale to

\[
QX=X^2/K,
\]

so one needs a genuine power factor `K^{-1}` in aggregate. Mere principal centering, or a generic logarithmic prime-distribution saving, does not supply that automatically.

Potential real exceptional characters make the polynomial-conductor problem especially nontrivial. The primary literature inspected explicitly isolates such characters rather than treating them as removed by principal centering.

---

## 6. Source audit

### Montgomery–Vaughan

H. L. Montgomery and R. C. Vaughan,
*The large sieve*, Mathematika 20 (1973), 119–134.

Task-owned PDF:

`outputs/G512/sources/montgomery_vaughan_large_sieve.pdf`

SHA-256:

`720058876B871E8D1FEF22ACB285550A227AE9E3B1BEDAA042F6D62F3299E8B9`.

The paper's primitive-character machinery and its explicit grouping of characters induced from a common primitive character support the G496 conductor ledger. Its Theorem 3 discussion also records that a Siegel-zero character can have a von Mangoldt twist of essentially full size, so prime support does not make exceptional nonprincipal characters disappear automatically.

### Klurman–Mangerel–Teräväinen

Oleksiy Klurman, Alexander P. Mangerel, Joni Teräväinen,
*Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280; Proc. London Math. Soc. 127 (2023).

Task-owned source fragments are under `outputs/G512/sources/`.

Their variance formulation subtracts a character chosen to be most correlated with the sequence, not automatically the principal character, and their zero-free analysis explicitly isolates a possible exceptional real character. Their theorem is not directly attached to the present semiprime packet; it is source evidence for the interface diagnosis only.

---

## 7. Reusable audited Route207 statement

A source-faithful version is:

> **Audited M1 conductor repair.** In the strict primitive-squarefree M1 nonresonant packet,
> \[
> V_A\ll QX N^{o(1)}+\mathcal E_{<K},
> \]
> where `K=X/Q`, every primitive conductor `d>=K` is controlled at `QX` scale by the primitive multiplicative large sieve after paying the induced-modulus multiplicity `~1/d`, and `\mathcal E_{<K}` is the low primitive-conductor spectrum. The exact low-conductor identity contains `q/d`-dependent local coprimality as in (1.1), while the simpler G496 formula (1.2) is a valid `N^{o(1)}` upper envelope. The actual `p t_1` coefficient factors into two prime-character sums but has no automatic nonprincipal-character orthogonality. A further low-conductor prime/semiprime theorem, with explicit treatment of real/exceptional characters, is still required.

Consequently the covariance estimate

\[
|\mathcal D_{nr}|
\ll
(QX+\mathcal E_{<K})^{1/2}
(Q^2HT_2)^{1/2}N^{o(1)}
\]

is valid. If

\[
\mathcal E_{<K}\ll QX N^{o(1)},
\]

then the critical `Q^2H` scale follows; without that extra theorem the old `sqrt(K)` defect is not unconditionally removed.

## Classification

- conductor decomposition: **proved lemma**;
- induced q-multiple weight `~1/d`: **proved lemma at power scale**;
- primitive large-sieve block `(D+X/D)X`: **literature-dependent + normalization checked**;
- high-conductor threshold `D>=K`: **proved algebra**;
- exact low-conductor `r`-dependent form: **proved lemma**;
- simplified G496 low-conductor envelope: **PASS**;
- automatic physical orthogonality for nonprincipal `d<K`: **absent**;
- full `E_<K<<QX`: **open theorem target**;
- repaired Route207: **PASS**;
- Goldbach conjecture: **OPEN**.

## Comparison hashes

- G496 RESULT SHA-256: `E7833AF41BC74EB4E419738C1CA8CE2CB423037C9DED5B50D8F1EF6297BD6887`.
- Repaired Route207 SHA-256: `DBF34C4CA0DE5B2AE0DB1BCA1B498EE7F3103ACEFDC402568DC0D7871CCD429D`.

No Lean/lake was run. No push was performed.
