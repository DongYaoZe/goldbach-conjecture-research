# G502 RESULT — blind hostile duplicate of G486 fixed-residual Irving extension

Status: **HOSTILE PASS / source-interface duplicate complete. Goldbach OPEN.**

## Verdict

**PASS.** The G486 fixed-residual Irving/Vaughan extension is legal on every compact strict cell

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{6}.
}
\]

G502 reconstructed the mechanism independently from Route205, Route213, and Irving's primary 2013 paper, froze `PROVISIONAL.md` before opening G486/Route217/Route220, and then checked G486 line-by-line. No repair is required for the claimed window.

The result is a **component theorem** on the Route205/213 nonzero giant-prime/tiny-residual core. It is not a whole-U1 theorem and does not prove Goldbach.

## Blindness record

Before unblinding, G502 did not read:

- `outputs/G486/RESULT.md`;
- `outputs/G486/TRACE.md`;
- Parent Route217;
- Parent Route220.

The independent provisional verdict was frozen read-only first.

Frozen provisional SHA-256:

`d55158c358738a1d238435aff0772498264af945ff86781d9f6ebe5a62da07b8`.

Only after that freeze were the blinded artifacts opened.

## Primary-source audit

Primary source: A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013).

Cached primary PDF SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

The following were checked directly in the primary PDF:

1. **Theorem 1.3, PDF p.2**:
   \[
   \sum_{q\sim Q}|S_q(a;x)|
   \ll_\varepsilon
   \left(1+\frac{a}{xQ}\right)^{1/2}
   \left(Q^{1/2}x^{11/8}+Q^{7/6}x^{2/3}\right)(aQ)^\varepsilon,
   \]
   for \(Q^{1/2}\le x\le Q^{4/3}\).
2. **Lemma 3.2, PDF p.6**: for any integer \(a>0\) and any \(L,M,Q\ge1\),
   \[
   \sum_{q\sim Q}|W_{a,q}|
   \ll_\varepsilon
   \left(1+\frac{a}{LMQ}\right)^{1/2}
   \left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\varepsilon.
   \]
   There is **no** hidden \(L,M\le Q\) condition in Lemma 3.2.
3. **Lemmas 3.3/3.4, PDF p.10**: the Type-I pointwise gcd bound and averaged max/fixed-numerator bounds.
4. **Vaughan setup, PDF p.10**: \(U=V\le x^{1/3}\), Type I reducible to \(L\le U\), Type II \(U\le L\le x/U\), divisor-bounded coefficients, and Fourier removal of the hyperbolic cutoff.
5. **Proof of Theorem 1.3, PDF pp.12–13**: direct use of Lemmas 3.2/3.4 and cutoff optimization.

## Exact Route205/213 packet

On the structural complement,

\[
q_{\rm phys}=pr\asymp N^{1/2},
\qquad
r=N^{\rho+o(1)},
\qquad
p\asymp x=N^{1/2-\rho},
\]

and the Route205 additive-reciprocity transfer makes the balanced Type-III product

\[
n\asymp Q_I=N^\beta
\]

the Irving modulus. For one fixed nonzero material frequency the theorem-facing phase is

\[
e_n(A\overline{rp}),
\]

with literal fixed integer numerator \(A=-Nh\) while \(n\) varies.

The grouped \(n\)-coefficient is divisor/log bounded, hence costs only \(N^{o(1)}\) after absolute modulus summation.

## G486 proof checked directly

Fix one exact residual \(r\).

### Type II

Write the Vaughan factorization \(p=lm\), \(LM\asymp x\), orient the variables so \(L\ge\sqrt x\), and put

\[
m'=rm.
\]

The new coefficient is simply the old coefficient on multiples of \(r\), zero elsewhere; this is a legal arbitrary coefficient sequence for Lemma 3.2. The phase becomes literally

\[
e_n(A\overline{lm'}).
\]

Applying Lemma 3.2 with lengths \(L,rM\) gives

\[
T_{II}(L)
\ll N^{o(1)}
\left(
r^{1/2}Q_I x^{1/2}L^{1/2}
+r^{3/2}Q_I^{1/2}x^{3/2}L^{-1/4}
\right).
\]

On \(\sqrt x\le L\le x/U\),

\[
T_{II}
\ll N^{o(1)}
\left(
r^{1/2}Q_IxU^{-1/2}
+r^{3/2}Q_I^{1/2}x^{11/8}
\right).
\]

### Type I

Put the fixed residual into the coefficient-bearing short variable, \(l'=rl\), preserving the required long coefficient \(\beta_m=1\). Lemma 3.4 gives

\[
T_I\ll N^{o(1)}\left(rx+rQ_I^{3/2}U\right).
\]

### Vaughan cutoff

Balance the first Type-II term and the second Type-I term:

\[
r^{1/2}Q_IxU^{-1/2}=rQ_I^{3/2}U.
\]

Hence

\[
\boxed{U=r^{-1/3}Q_I^{-1/3}x^{2/3}.}
\]

This cutoff is source-legal throughout the claimed strict region.

- \(U\ge1\) requires \(\rho\le(1-\beta)/3\). On the claimed upper \(\rho\)-surface, the spare exponent margin is
  \[
  \frac{1-\beta}{3}-\frac{4-7\beta}{6}
  =\frac{5\beta-2}{6}>0.
  \]
- \(U\le x^{1/3}\) is automatic for \(\beta>1/2\); the exponent gap is
  \[
  \frac{2\beta-1}{6}+\frac{2\rho}{3}>0.
  \]

Thus one fixed residual obeys

\[
\boxed{
\sum_{n\sim Q_I}|S_n^{(r)}(A;x)|
\ll N^{o(1)}
\left(
 r^{2/3}Q_I^{7/6}x^{2/3}
 +r^{3/2}Q_I^{1/2}x^{11/8}
 +rx
\right).
}
\]

This is a legal proof-level cofactor extension of Irving's argument; it is not being misquoted as a verbatim statement of Theorem 1.3.

## Full restoration ledger

The giant prime in Route205 is unique, so the factorization \(q_{\rm phys}=pr\) is one-count. Restore the residual family only after proving the fixed-\(r\) estimate. Taking absolute values pays the explicit cost

\[
\sum_{r\sim R}|\kappa(r)|\ll R N^{o(1)}.
\]

No residual Möbius cancellation is assumed.

With

\[
Q_I=N^\beta,
\qquad
x=N^{1/2-\rho},
\qquad
R=N^\rho,
\]

the exact restored G486 exponents are

\[
\boxed{J_1=\frac76\beta+\frac13+\rho,}
\]

\[
\boxed{J_2=\frac12\beta+\frac{11}{16}+\frac98\rho,}
\]

\[
\boxed{J_3=\frac12+\rho.}
\]

Prime powers restore at

\[
\boxed{J_{pp}=\beta+\frac14+\frac\rho2.}
\]

The two nontrivial ceilings are

\[
\rho<\frac{4-7\beta}{6},
\qquad
\rho<\frac{5-8\beta}{18}.
\]

They cross at \(\beta=7/13\), below the Route213 range. Hence for every \(\beta>9/16\), the first branch is binding. The strict positive region is therefore exactly

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{6}.
}
\]

At \(\beta=9/16\) the limiting positive residual ceiling is \(\rho<1/96\). At \(\beta=4/7,\rho=0\), \(J_1=1\), so the theorem margin vanishes and no equality endpoint is claimed.

## Numerator and fixed-target legality

Irving Lemma 3.2 and Theorem 1.3 permit any fixed integer numerator \(a>0\); primitive numerator is not required. Thus \(A=Nh\) is legal for each fixed nonzero material frequency without averaging the adversarial Goldbach target \(N\).

The Type-I use is also legal after inserting \(r\) into the short coefficient variable. G502 additionally found an alternative proof-level Type-I treatment: keeping the original \(L\)-length and using Lemma 3.3's gcd-sensitive bound gives

\[
\sum_{n\sim Q_I}(A,n)\ll Q_I\tau(A),
\]

so no polynomial residual cost is intrinsically necessary in Type I. This optional strengthening is not needed for the G486 window.

## Coprimality, weights, material frequencies, prime powers

- **Coprimality:** original support \((rp,n)=1\) becomes exactly the reciprocal-domain condition after sparse reindexing. Restricting to \((r,n)=1\) and enlarging a nonnegative modulus average is harmless.
- **Smooth weights:** only the inherited Route125/205 controlled smooth/Mellin/Fourier class is claimed. Fixed-\(r\) dyadic prime intervals and Irving partial summation cost \(N^{o(1)}\).
- **Archimedean reciprocity factor:** the material-frequency range has \(|A|\ll N^{\beta+1/2+o(1)}\), while
  \[
  rxQ_I\asymp N^{\beta+1/2},
  \]
  so the Lemma-3.2 conductor and the reciprocity weight have bounded/subpower variation.
- **Material frequencies:** the complete family has
  \[
  H=N^{\beta-1/2+o(1)};
  \]
  restoring all frequencies cancels the inherited Route125/205 \(H^{-1}\) Poisson prefactor at power scale.
- **Prime powers:** their complete restored exponent is \(\beta+1/4+\rho/2<1\) throughout the strict window.
- **Signs:** \(\mu(pr)=-\mu(r)\) on the squarefree complement; the sign is retained until the explicitly costed final absolute residual sum.

## Independent strengthening found by G502

The blind derivation used a different legal hybrid:

- put \(r\) into the **larger** Type-II variable;
- keep the original Type-I length and use the gcd-sensitive proof of Lemma 3.4.

This gives the same binding exponent \(J_1\) but improves the nonbinding terms to

\[
J_2^*=\frac\beta2+\frac{11}{16}+\frac{7\rho}{8},
\qquad
J_I^*=\frac12,
\]

plus the same prime-power term. Since the binding \(J_1\) is unchanged, the certified polygon is unchanged. This is an optional strengthening, not a repair of G486.

## Post-freeze comparison

After the blind provisional was frozen, G502 opened:

- G486 RESULT, SHA-256 `77582a5a3c59c0f9aed77a16248fa06c7ec02d08e6d0ecf3037cf2b7a2792250`;
- G486 TRACE, SHA-256 `23c8aa9e6cc0777d494a36abed51087aac3934d2c9c8e20cd7e1eb944fca476a`;
- Parent Route217, SHA-256 `e60e0614d258427b04d6d3ddf383672626cedcbaf8b4534d6a34cdc14e1532f8`;
- Parent Route220, SHA-256 `ed113e081716b1f7a9725cdc702c779fd4bee79837868144c10f5cd9716e514b`.

The G486 sidecar hash matches its RESULT exactly. Route217 and Route220 both identify this precise G486 window as awaiting a blind hostile source/interface duplicate. G502 supplies that duplicate and returns PASS.

## Reusable statement

**G502 hostile-certified fixed-residual Irving component.** On every compact strict cell of the Route205/213 nonzero giant-prime/tiny-residual core satisfying

\[
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{6},
\]

the complete residual family is fixed-power negligible after Vaughan decomposition, Irving Lemmas 3.2/3.4, exact residual restoration, prime-power removal, controlled smooth-weight restoration, and complete material-frequency restoration.

No claim is made on the equality surfaces, transition collars, the rest of the Route205 complement, or other Goldbach components.

## Goldbach

This closes a genuine strict subregion of one tagged analytic component. Other U1 residual layers, transition collars, H4/M1/M2/I30 sectors, and the global Goldbach problem remain outside this result.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
