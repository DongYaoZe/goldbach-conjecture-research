# G436 RESULT — residual-free later-U1 prime average

Status: **POSITIVE CANDIDATE / literature-dependent proved attachment from Irving's published lemmas; not yet hostile-duplicated.** Goldbach remains OPEN.

## 1. Verdict

For the exact residual-free primitive-squarefree U1 atom
\[
r=1,\qquad \tau=\beta,\qquad Q=N^{1/2},\qquad P=N^\beta,
\]
Route175 leaves the range
\[
\frac{11}{20}<\beta<\frac{7}{12}.
\]
Reopening the proof machinery behind A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes* (arXiv:1301.6372v2, 2013), rather than using his Theorem 1.1 as a black box, gives the following specialized averaged reciprocal-prime bound:

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
Q^\varepsilon\Bigl(
Q^{5/4}x^{2/3}
+Qx^{7/8}
+Q^{3/2}x^{1/3}
+x
+Qx^{1/2}
\Bigr),
}
\tag{G436.1}
\]
for the fixed-power regime used below, with
\[
Q<x\le Q^{3/2},
\]
and smooth dyadic prime weights allowed at only logarithmic/subpower cost. The last term records the harmless prime-power removal when passing between \(\Lambda\) and primes.

Putting \(x=P=N^\beta\), the power exponents relative to \(N\) are
\[
\frac58+\frac{2\beta}{3},\qquad
\frac12+\frac{7\beta}{8},\qquad
\frac34+\frac\beta3,\qquad
\beta,\qquad
\frac12+\frac\beta2.
\]
The first is binding, and it is strictly below \(1\) exactly when
\[
\boxed{\beta<\frac{9}{16}.}
\]
Therefore the residual-free later-U1 atom is deleted with a fixed power saving on the genuinely new nonempty strip
\[
\boxed{
\frac{11}{20}<\beta<\frac{9}{16},\qquad r=1,\quad \tau=\beta.
}
\tag{G436.2}
\]
This goes beyond the hostile-certified Route175 endpoint \(11/20\), but does **not** close the full interval to \(7/12\).

## 2. Re-derivation of the old Fouvry--Shparlinski barrier

Fouvry--Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), Theorem 3.3, gives
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\varepsilon,
\qquad 1\le x\le Q^{3/2}.
\tag{G436.3}
\]
At \(Q=N^{1/2},x=P=N^\beta\), this becomes
\[
N^{13/20+3\beta/5+o(1)}
+
N^{13/24+5\beta/6+o(1)}.
\]
The second term reaches exponent \(1\) at
\[
\beta=\frac{11}{20}.
\]
At the top \(\beta\to7/12\), its exponent is
\[
\frac{13}{24}+\frac56\frac7{12}
=\frac{37}{36}
=1+\frac1{36}.
\]
Thus the raw missing saving in the task packet is exactly
\[
N^{-1/36-\varepsilon}
=P^{-1/21-\varepsilon}
\qquad(\beta=7/12).
\]

## 3. The literal Irving Theorem 1.1 already crosses 11/20

Irving Theorem 1.1 states, uniformly for
\[
Q^{2/3}\le x\le Q^{3/2},
\]
that
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(
Q^{5/4}x^{5/8}
+Qx^{9/10}
+Q^{7/6}x^{13/18}
\right)Q^\varepsilon.
\tag{G436.4}
\]
For \(Q=N^{1/2},x=N^\beta\), the exponents are
\[
\frac58+\frac{5\beta}{8},\qquad
\frac12+\frac{9\beta}{10},\qquad
\frac7{12}+\frac{13\beta}{18}.
\]
The middle term binds and yields the immediate legal range
\[
\beta<\frac59.
\]
So even the published theorem, without reopening its proof, already proves a nonempty residual-free extension
\[
11/20<\beta<5/9.
\]
The stronger \(9/16\) endpoint below comes from using the full parameter freedom of Irving's underlying bilinear lemma instead of the uniform choices made in Theorem 1.1.

## 4. Reopening Irving's Vaughan proof

Irving's Section 4 passes from the prime sum to a von Mangoldt sum, removes prime powers, and applies Vaughan's identity with
\[
U=V\le x^{1/3}.
\]
For G436 take the extremal balanced choice
\[
U=V=x^{1/3}.
\]
The resulting Type I and Type II pieces can be estimated directly by Irving Lemmas 3.4 and 3.1.

### 4.1 Type I

Irving Lemma 3.4 gives, for a Type-I block \(LM\asymp x\),
\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_\varepsilon
(LM+Q^{3/2}L)Q^\varepsilon.
\]
Since the Type-I short variable satisfies \(L\le U=x^{1/3}\),
\[
\boxed{
T_I\ll Q^\varepsilon\left(x+Q^{3/2}x^{1/3}\right).
}
\tag{G436.5}
\]

### 4.2 Type II

Irving Lemma 3.1 applies to arbitrary bounded coefficient sequences in the reciprocal-product phase. With \(k=2\), it gives
\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_\varepsilon
Q^{1+\varepsilon}
\left(
Q^{1/4}L^{3/4}M^{1/2}
+L^{3/4}M
\right),
\tag{G436.6}
\]
provided the physical lengths are at most \(Q\).

In Vaughan Type II,
\[
LM\asymp x,\qquad x^{1/3}\le L\le x^{2/3}.
\]
The reciprocal-product phase is symmetric in the two variables and the coefficients are arbitrary in the lemma, so orient the larger factor as \(L\). Then
\[
x^{1/2}\le L\le x^{2/3},\qquad M\asymp x/L.
\]
Substitution in (G436.6) yields
\[
Q^{5/4}x^{1/2}L^{1/4}
+QxL^{-1/4}.
\]
The first term is largest at \(L=x^{2/3}\), while the second is largest at \(L=x^{1/2}\). Hence
\[
\boxed{
T_{II}\ll Q^\varepsilon
\left(Q^{5/4}x^{2/3}+Qx^{7/8}\right).
}
\tag{G436.7}
\]
The length hypothesis is legal because
\[
x^{2/3}\le Q
\iff x\le Q^{3/2},
\]
which is exactly the source range needed here.

Combining (G436.5), (G436.7), prime-power removal, the logarithmic dyadic decomposition and partial summation gives (G436.1).

Classification: (G436.1) is a **proved lemma from stated literature inputs**. The source lemmas are imported literature; the parameter optimization and exponent elimination above are internal. It has not yet undergone an independent hostile duplicate and therefore is not promoted to the parent as hostile-certified.

## 5. Why 9/16 is the sharp barrier of this exact Irving-Lemma-3.1/Vaughan interface

This is not merely a poor choice \(k=2\).

Write
\[
x=Q^\sigma,
\qquad \sigma=2\beta.
\]
Because Vaughan requires \(U\le x^{1/3}\), the Type-II geometry necessarily reaches the endpoint
\[
L_{\rm big}=x^{2/3},\qquad M_{\rm small}=x^{1/3}
\]
when one takes the best balancing choice \(U=x^{1/3}\). Choosing smaller \(U\) only enlarges the imbalance.

At this endpoint Irving Lemma 3.1 with general integer \(k\ge1\) produces the two \(Q\)-exponents
\[
A_k
=1+\frac1{2k}
+\sigma\left(\frac56-\frac1{3k}\right),
\]
\[
B_k
=1+\sigma\left(1-\frac1{3k}\right).
\]
The target \(N\) is \(Q^2\). At
\[
\sigma=\frac98
\quad\Longleftrightarrow\quad
\beta=\frac9{16},
\]
we have
\[
A_2=2,
\qquad
B_3=2.
\]
For \(k=1\), \(A_1>2\); for \(k\ge3\), \(B_k\ge B_3\). Therefore for every
\[
\sigma>\frac98
\]
there is **no integer \(k\)** for which both source terms are power-saving at this mandatory Type-II endpoint.

Thus
\[
\boxed{\beta=9/16}
\]
is a sharp no-go boundary for the precise attachment “Irving Lemma 3.1 + standard Vaughan identity with its allowed \(U\le x^{1/3}\)”, unless one adds genuinely new input or changes the decomposition.

## 6. Improvement at the hostile top and the exact remaining gain

At \(\beta=7/12\), the binding specialized Irving term is
\[
Q^{5/4}P^{2/3}
=N^{5/8+7/18}
=N^{73/72}.
\]
Therefore reopening Irving halves the old top deficit:
\[
N^{37/36}\longrightarrow N^{73/72}.
\]
Equivalently, relative to the old FS binding term,
\[
\frac{Q^{5/4}P^{2/3}}{Q^{13/12}P^{5/6}}
=\left(\frac QP\right)^{1/6}.
\]
At \(P=N^{7/12}\), this gain is
\[
N^{-1/72}=P^{-1/42}.
\]
The exact missing gain after the best legal Irving attachment found here is therefore
\[
\boxed{
N^{-1/72-\varepsilon}
=P^{-1/42-\varepsilon}
\quad\text{as }\beta\to7/12.
}
\tag{G436.8}
\]
So the task's old \(P^{-1/21}\) target is reduced by a factor of two in the exponent, but not eliminated.

## 7. Route125 normalization and material frequencies

For the residual-free atom the primitive Route125 scales are
\[
A=Q=N^{1/2},\qquad M=P=N^\beta.
\]
The nonzero Poisson frequency length is
\[
H\asymp\frac{AM}{N}=\frac PQ=N^{\beta-1/2},
\]
and the Fourier prefactor is \(H^{-1}\) at power scale. For each fixed material frequency \(j\), the theorem-facing prime sum is exactly of the form
\[
\sum_{p\sim P\atop(p,q)=1}w(p/P)
 e_q(K_j\bar p),
\]
with the fixed adversarial target \(N\) appearing only inside \(K_j\).

Irving's estimates already average the **varying modulus family** \(q\sim Q\) and are uniform in the primitive numerator through \(\max_{(a,q)=1}\). Hence summing the \(H\) material frequencies and restoring the original \(H^{-1}\) prefactor cancels exactly at power scale. No averaging over the Goldbach target or over the material frequency is invented.

The smooth dyadic prime weight is legal by Abel/partial summation; Route175 already hostile-certifies the corresponding Route125 BV/Abel transfer, and Irving's own proof also uses dyadic decomposition/partial summation.

## 8. Exact numerator descent

For a fixed material frequency let
\[
d=(K_j,q),\qquad q=dq',\qquad K_j=dK'_j.
\]
Then
\[
(K'_j,q')=1,
\qquad
 e_q(K_j\bar p)=e_{q'}(K'_j\bar p).
\]
For a fixed exact \(d\), the map \(q\mapsto q'\) is injective and the restricted family can be enlarged to the full dyadic family \(q'\asymp Q/d\). Only \(N^{o(1)}\) exact divisor values occur for each fixed \(K_j\).

On layers satisfying
\[
P^{2/3}\le Q'=Q/d,
\]
the specialized Irving proof remains source-legal and every displayed positive power of \(Q'\) improves as \(d\) grows.

If instead
\[
Q'<P^{2/3},
\]
trivial summation over the descended moduli and primes gives
\[
\ll Q'P=\frac{QP}{d}.
\]
This is already power-saving relative to \(N=Q^2\) whenever
\[
d>\frac P Q.
\]
The theorem-failure threshold and the trivial-saving threshold overlap throughout G436 because
\[
\frac Q{P^{2/3}}\ge\frac P Q
\iff P^{5/3}\le Q^2
\iff \beta\le\frac35,
\]
and \(\beta<7/12<3/5\).

Thus arbitrary exact numerator descent introduces no new polynomial loss and does not shrink (G436.2).

## 9. Other theorem interfaces checked

### Baker

Baker's 2012 averaged prime-variable Kloosterman theorem is strongest in the prime-length regime around/below the modulus. The G436 residual-free atom has \(P/Q=N^{\beta-1/2}\to\infty\), so the literal Baker theorem range cannot be stretched to provide the required upper-U1 estimate. No new legal range beyond the Irving result was obtained.

### Irving fixed-numerator theorem

Irving Theorem 1.3 gives a stronger-looking fixed-numerator average after additional reciprocity, but on the Route125 scales its first source term is power-saving only below \(\beta=6/11\), which is already below the G436 starting point \(11/20\). It therefore does not improve the residual-free upper collar.

### Bourgain--Garaev reciprocal-set technology

Bourgain--Garaev's prime-field reciprocal-set and multilinear Kloosterman estimates, and their residue-ring extensions, supply powerful pointwise/multilinear input but not the exact varying-composite-modulus prime average
\[
\sum_{q\sim Q}\max_{(a,q)=1}\left|\sum_{p\sim P}e_q(a\bar p)\right|
\]
with the needed normalization. No legal attachment beating (G436.1) was found.

### 2025--26 bilinear complete-Kloosterman advances

Current papers checked include Pascadi's *Non-abelian amplification and bilinear forms with Kloosterman sums* (arXiv:2511.08445), Milićević--Qin--Wu's *Bilinear forms with Kloosterman sums and moments of twisted L-functions* (arXiv:2511.07550), Fouvry--Kowalski--Michel--Sawin's *Bilinear forms with trace functions* (arXiv:2511.09459), and Blomer--Pascadi's *Bilinear forms with Kloosterman sums via quadratic characters* (arXiv:2607.24311).

These are not silently importable here. Direct completion of the incomplete reciprocal-prime sum modulo each \(q\) creates a full dual array whose coefficients depend on \(q\); the prime-support advantage and the existing modulus average are then lost. The recent theorems are fixed-modulus complete/bilinear interfaces, often strongest for physical variable lengths near the square-root scale, not a theorem for this varying-\(q\), prime-supported incomplete sum. Applying them modulus-by-modulus and then summing \(q\) does not reproduce Irving's prime-modulus-average saving. Therefore they are recorded as **no legal current attachment found**, not as impossibility theorems.

## 10. Scope and parent-safe statement

What is proved from the stated literature inputs:

\[
\boxed{
11/20<\beta<9/16,\quad r=1,\quad\tau=\beta
}
\]
is deleted with fixed power saving at the primitive-squarefree later-U1 root after full Route125 material-frequency restoration and exact numerator descent.

What is not proved:

- the boundary \(\beta=9/16\);
- any portion \(9/16<\beta<7/12\);
- non-residual-free U1 fibers \(r>1\) beyond the already certified Route175 theorem;
- squarepart or other H5 survivor shapes;
- a complete H5 theorem;
- Goldbach.

The sharpest remaining target identified by this audit is to beat
\[
Q^{5/4}P^{2/3}
\]
by enough to cross the Irving/Vaughan endpoint \(P=Q^{9/8}\). At the hostile top \(P=Q^{7/6}\), the exact deficit is \(N^{1/72}\), i.e. a further
\[
P^{-1/42-\varepsilon}
\]
saving is still required.

**Goldbach remains OPEN.**
