# G117 RESULT — Wright 2026 exact mapping audit for the least-prime Goldbach packet

Date: 2026-08-29
Durable child: `goldbach-g117-260829`
Logical session: `s_1b22a1241d1b988211c8905f`

**Status: no legal insertion of Wright Corollary 1.1.5, `dispthm`, the truncated-divisor corollary, or Wright's fixed-factor Bettin–Chandee theorem into the exact Route006/G99 least-prime packet was found. Two independent source-level interface failures occur before any claimed saving reaches the Goldbach object. This is not a proof of Goldbach.**

No Lean/lake command was run. No push was performed. All G117-created files are under `outputs/G117`.

## Executive verdict

Let the Goldbach target be denoted by \(N_0\), to keep it distinct from Wright's convolution-length variable \(N\). On the G99 squarefree-composite least-prime sector,
\[
m=N_0-n=puv,\qquad p=P^-(m)\le \alpha,\qquad P^-(uv)>p,
\]
and the exact physical prime is
\[
\boxed{n=N_0-puv.}
\tag{1}
\]
After the exact least-prime two-face pairing, G99 gives
\[
\mathcal H_{\rm lpf}
=\sum_{p\le\alpha}\sum_{uv>1}
\mu(u)B_p(u)
{\bf 1}_{puv<N_0}{\bf 1}_{P^-(uv)>p}\mu^2(puv)\Lambda(N_0-puv),
\tag{2}
\]
with
\[
B_p(u)=
\begin{cases}
0,&u\le \alpha/p,\\
\log(pu),&\alpha/p<u\le\alpha,\\
\log p,&u>\alpha.
\end{cases}
\tag{3}
\]
The physical pairing in (2) is legal and must occur before centered absolute values.

Expanding squarefree support exactly as in G99, write
\[
t=gc,\qquad g\mid u,\qquad (c,pu)=1,
\]
so that the quotient variable becomes \(v=gc^2\ell\). The prime progression is then
\[
\boxed{n=N_0-q\ell,\qquad q=pugc^2=[pu,t^2],}
\tag{4}
\]
with the surviving exact rough selector
\[
P^-(u)>p,\qquad P^-(c)>p,\qquad P^-(\ell)>p.
\tag{5}
\]
On the primitive sector \((q,N_0)=1\), a fixed \((p,u,g,c)\) cell is therefore of the exact form
\[
\boxed{
T_q=
\sum_{\substack{n<N_0\\ n\equiv N_0\pmod q}}
\Lambda(n)\,
ho_{p,u,g,c}\!\left(\frac{N_0-n}{q}\right),
}
\tag{6}
\]
where \(\rho\) contains at least the exact condition \(P^-(\ell)>p\), the positivity endpoint \(\ell\ge1\), and the remaining localized support. This quotient weight is not optional: deleting it changes the least-prime packet.

Wright's basic object is instead
\[
E(\alpha,\beta,M,N,Q,a)
:\quad
\sum_{mn\equiv a\pmod q}\alpha_m\beta_n
-rac1{\varphi(q)}\sum_{(mn,q)=1}\alpha_m\beta_n,
\tag{7}
\]
with \(m,n\) multiplicative factors of the progressed integer and with the sequences independent of \(q\).

If a Vaughan/Heath–Brown block decomposes the Goldbach prime variable as \(n=ab\), then (6) becomes
\[
\boxed{
T_q^{\rm block}
=
\sum_{\substack{ab\equiv N_0\pmod q}}
\alpha_a\beta_b\,
\rho_{p,u,g,c}\!\left(\frac{N_0-ab}{q}\right).
}
\tag{8}
\]
The first illegal equation would be to replace (8) by Wright's product-AP convolution
\[
\sum_{ab\equiv N_0\pmod q}\alpha_a\beta_b.
\tag{9}
\]
Equation (9) has deleted a coefficient depending jointly on \(a,b,q\) through the **reflected quotient** \((N_0-ab)/q\). Divisor-boundedness of the values of \(\rho\) would not fix this: Wright requires separated \(q\)-independent convolution coefficients. Thus the object has already changed before `dispthm`, before the fixed-factor Kloosterman theorem, and before any absolute value supplied by Wright.

There is a second independent issue with the direct prime-side map. Wright really is uniform in a growing fixed integer residue; Route067 correctly rejected the claim that Wright is merely a fixed-small-residue theorem. But its stated ranges are still not large enough for the **exact Goldbach representative** in this mapping:

- Corollary `cor1.1.5` assumes \(1\le |a|\le X/12\).
- Theorem `dispthm` assumes \(1\le |a|\le X/3\).

In a direct prime-side application Wright's product variable is the Goldbach prime \(ab=n\), and the corollary localizes it by \(X<ab\le2X\). Since
\[
ab=n=N_0-puv<N_0,
\]
we have \(X<N_0\). Therefore taking the common residue integer \(a=N_0\) gives
\[
|a|=N_0>X,
\]
which violates both \(|a|\le X/12\) and \(|a|\le X/3\) outright.

Reducing \(N_0\) separately modulo each \(q\) does not repair the stated theorem: Wright's \(\Delta(\alpha,\beta,M,N,Q,a)\) uses one fixed integer \(a\) across the whole \(q\)-sum, and the proof carries that same \(a\) into the Fourier/Kloosterman phase. A modulus-dependent representative \(a_q\equiv N_0\pmod q\) is a different theorem.

Hence Route067's source-level correction should be refined as follows:

> Wright has genuine large-\(a\) uniformity, but the direct Goldbach prime-side residue \(a=N_0\) is larger than Wright's own convolution scale \(X\), so the stated \(X/12\) and \(X/3\) ranges still do not contain the exact least-prime Goldbach application.

The quotient-weight failure (8) is more structural and remains fatal even if a future version removes this residue-size restriction.

Goldbach remains open.

---

## 1. Exact variable map: Goldbach side versus Wright side

To avoid the recurrent side confusion, the variables are:

| Role | Exact G99/Route006 variable | Wright product-AP role if prime side is used |
|---|---|---|
| fixed Goldbach target | \(N_0\) | proposed fixed residue \(a=N_0\) |
| Goldbach prime | \(n=N_0-puv\) | progressed integer \(ab\) |
| least prime of complement | \(p=P^-(N_0-n)\) | **not** a factor of \(ab\) |
| least-prime face factor | \(u\mid (N_0-n)/p\) | part of AP modulus, not a factor of \(ab\) |
| complement quotient | \(v=(N_0-n)/(pu)\) | reflected quotient, no Wright coefficient slot |
| squarefree factors | \(g\mid u,c\) | enlarge AP modulus |
| exact AP modulus | \(q=pugc^2\) | Wright outer modulus \(q\) only after the squarefree expansion |
| rough selector | \(P^-(u),P^-(c),P^-(\ell)>p\) | q-dependent quotient selector, not \(\alpha_a\beta_b\) |

The primitive condition \((q,N_0)=1\) is compatible with Wright's \((q,a)=1\) after the standard nonprimitive prime-power sector is removed. In particular, for even \(N_0\), the \(p=2\) cell is nonprimitive and belongs to that bookkeeping; it is not the hard interface.

## 2. Why putting \(p,u,v\) on Wright's multiplicative side does not work

One can try to avoid (8) by declaring complement variables to be Wright's convolution variables. Every such attempt moves the failure rather than removing it.

For example, if Wright's product is chosen as \(pu\), \(uv\), or \(puv=N_0-n\), then the prime factor becomes
\[
\Lambda(N_0-puv),
\tag{10}
\]
an additive shift of that product. It is not a separated multiplicative coefficient \(\alpha_m\beta_n\). Choosing \((p,u)\) or \((p,v)\) as the two Wright variables leaves the third complement factor and the shifted prime jointly coupled. Choosing the full complement as Wright's progressed integer eliminates the AP interpretation of the prime condition entirely.

Thus there is no orientation in which both

1. the primality weight \(\Lambda(N_0-puv)\), and
2. the least-prime/squarefree/rough quotient selector

simultaneously become the two divisor-bounded sequences in Wright's product convolution.

## 3. Corollary 1.1.5: source theorem is strong, exact map still fails

Wright's improved unbalanced-convolution corollary states an arbitrary-logarithmic saving
\[
\sum_{q\sim Q,(q,a)=1}|E_q|
\ll_A X(\log X)^{-A}
\tag{11}
\]
for divisor-bounded \(\alpha_m,\beta_n\), with \(\beta_n\) Siegel–Walfisz, under one of three size regimes. The two large-residue cases have \(|a|\le X/12\).

The useful numerical gates are real. If
\[
Q=X^{1/2+\delta},
\]
case (i) gives for Wright's **short multiplicative convolution length** \(Y\)
\[
Y\le Q^{-33/28}X^{17/28-\varepsilon}
=X^{1/56-(33/28)\delta-\varepsilon}.
\tag{12}
\]
At exact root level, this is \(Y\le X^{1/56-\varepsilon}\). Case (ii), available while
\[
Q\le X^{45/89-\varepsilon},
\]
permits
\[
Y\le X^{7/90-\varepsilon}.
\tag{13}
\]
So the numerical statement used in G100 for a fixed-power \(X^{0.01}\) factor is sound as an **upper-length gate**.

However, Wright also assumes
\[
\exp((\log X)^\varepsilon)\le Y.
\tag{14}
\]
At Route064's cutoff
\[
\alpha=\exp((\log\log N_0)^3),
\tag{15}
\]
we have, for every fixed \(\varepsilon>0\) and every polynomially comparable \(X\),
\[
\log \alpha=(\log\log N_0)^3=o((\log X)^\varepsilon).
\]
Hence eventually
\[
p\le\alpha<\exp((\log X)^\varepsilon).
\tag{16}
\]
So if one tries to identify the complement least prime \(p\) itself with Wright's short convolution variable, the entire Route064 subpower range fails Wright's **lower** length hypothesis. This is separate from, and weaker than, the side mismatch: \(p\) is not a factor of the Goldbach prime variable in the first place.

For comparison only, at a fixed-power cutoff \(\alpha=N_0^\eta\), a dyadic block \(p\asymp X^\pi\) can satisfy the numerical length conditions when it also lies above (14), e.g. at root level \(\pi<1/56\) in case (i), or \(\pi<7/90\) in case (ii). There is still **no target saving**, because (8) and the residue condition fail.

**Verdict for Corollary 1.1.5:** arbitrary logarithmic saving on Wright's own product-AP convolution; **zero proved saving on the exact G117 target**.

## 4. `dispthm`: large-residue dispersion does not absorb a reflected quotient

Wright defines
\[
\Delta(\alpha,\beta,M,N,Q,a)
=\sum_{q\sim Q,(q,a)=1}|E(\alpha,\beta,M,N,q,a)|
\tag{17}
\]
and proves `dispthm` for \(1\le |a|\le X/3\), with \(M>QX^\varepsilon\) and \(M>N>D^{10}\).

The exact G117 block after prime-side factorization is not (17); it is (8). The reflected weight
\[
\rho_q(a,b)=\rho\!\left(\frac{N_0-ab}{q}\right)
\tag{18}
\]
depends on both convolution variables and the outer modulus. After Cauchy–Schwarz it cannot be treated as the single \(q\)-independent Siegel–Walfisz sequence \(\beta_b\) occurring in Wright's \(\mathcal E^*(\beta,N,Q)\).

This is exactly where the standard Fouvry–Radziwiłł/Wright dispersion algebra stops matching the least-prime packet. The later `W(Q)` and Kloosterman-fraction steps never become available for the exact object.

Independently, the direct common residue \(a=N_0\) violates \(|a|\le X/3\) because the product block is supported on \(ab=n<N_0\).

**Verdict for `dispthm`:** no legal insertion before absolute values; no Goldbach saving established.

## 5. Wright's truncated-divisor corollary is on the wrong integer

Wright also proves a corollary for
\[
\sum_{\substack{X<n\le2X\\n\equiv a\pmod q}}
\sum_{\substack{d\mid n\\d\le z}}\lambda_d,
\tag{19}
\]
again compared with the corresponding AP mean.

This looks superficially attractive because the Goldbach complement has truncated divisor structure. The exact variable check kills the identification in both orientations:

- If Wright's progressed integer in (19) is the Goldbach prime \(n\), then \(d\mid n\) is a divisor of the **prime side**, whereas G99's least-prime/high-divisor coefficient is a divisor function of \(N_0-n\) and its quotient.
- If Wright's progressed integer is the complement \(m=N_0-n\), then truncated divisors can live on the correct integer, but the target still contains the shifted prime weight \(\Lambda(N_0-m)\), absent from (19).

The modulus ranges are also unrelated to the root packet. Wright's three cases require respectively
\[
Q>X^{529/630+\varepsilon},\qquad
Q>X^{83/90+\varepsilon},\qquad
Q>X^{(55+66\delta)/56+\varepsilon},
\tag{20}
\]
with \(0<\delta<1/66\) in the third case. Numerically these lower exponents begin at about \(0.83968\), \(0.92222\), and \(0.98214\), far above a generic root-size \(Q\asymp X^{1/2}\) cell. Cases (ii) and (iii) allow \(|a|\le X^{1-3\varepsilon}\), which still excludes a Goldbach-sized \(a=N_0>X\) in the direct prime-side orientation.

**Verdict for the truncated-divisor corollary:** wrong progressed integer or missing shifted-prime weight, plus incompatible modulus/residue geometry; no target saving.

## 6. Wright's fixed-factor Bettin–Chandee theorem is downstream, not a direct shifted-prime theorem

Wright's Theorem `BCimprovement` bounds
\[
\mathcal B(M,N,A;R)
=
\sum_{a,m,n}
\alpha_m\beta_n\nu_a
\,e\!\left(\vartheta\frac{a\overline m}{nR}\right),
\tag{21}
\]
under \(M\ll N^2\) and \(R\ll M^A\), with an explicit saving factor depending on \(M,N,A,R\).

The factor \(R\) is genuinely useful once a valid dispersion/Poisson reduction has already produced (21). In a hypothetical quotient-free dispersion for moduli \(pu\), fixing a dyadic least prime \(p\) makes \(R=p\) a syntactically plausible denominator factor, and Route064's \(p=N_0^{o(1)}\) would satisfy the very loose polynomial upper condition \(R\ll M^A\) in ordinary power-scale cells.

That observation is **not an application**. The exact G117 sum has no Kloosterman phase to which (21) can be applied directly. To reach (21), Wright starts from the separated product-AP discrepancy (7), performs Linnik dispersion, Fourier expansion, and Cauchy–Schwarz, and only then reaches the fixed-factor trilinear form. For (8), the quotient factor (18) survives into the Cauchy expansion as a joint \((a,b,q)\)-weight. No source identity in Wright moves it into one of \(\alpha_m,\beta_n,\nu_a\) while preserving the least-prime face pairing.

Therefore the fixed-factor theorem is a potentially relevant **downstream ingredient for a future reflected-quotient dispersion theorem**, not a theorem that can presently be inserted into Route006/G99.

## 7. Sieve-expanding the rough quotient does not restore Wright's object

A natural attempted repair is to expand the rough condition on
\[
\ell=\frac{N_0-n}{q}.
\]
An exact divisor condition \(d\mid\ell\) is equivalent to
\[
n\equiv N_0\pmod{qd}.
\tag{22}
\]
Thus quotient sieving turns the single modulus \(q=pugc^2\) into a signed family of enlarged moduli \(qd\), with \(d\) constrained by a \(p\)-dependent rough/smooth structure.

This still does not produce Wright's product convolution with fixed coefficients:

1. the outer modulus weight now depends jointly on \(p,u,g,c,d\);
2. exact roughness requires an untruncated inclusion–exclusion whose large \(d\) are not automatically in Wright's admissible modulus range;
3. truncating the sieve changes the exact packet and introduces a remainder requiring a separate signed estimate;
4. after a prime-side factorization \(n=ab\), the common residue remains \(N_0\), so the stated large-residue restriction remains;
5. the Route006 centered mean is the original **whole** mean, not the mean obtained after silently imposing the least-prime/rough quotient filter.

Hence the slogan “expand roughness, then apply Wright” is not an exact mapping.

## 8. Centered-mean compatibility is an additional obstruction

Route064's full centered kernel is
\[
\mathcal E_\triangle(N_0;\alpha)
=
\sum_{m<N_0}\Lambda(N_0-m)
\bigl(W_{\rm high,\alpha}(m)+\mathfrak S(N_0)\mu(m)\bigr)
+O_A(N_0\log^{-A}N_0).
\tag{23}
\]
G99 reorganizes only the physical \(W_{\rm high}\) part by least prime. The original Route006 mean must remain unfiltered.

Even a hypothetical quotient-weighted AP theorem for (6) would naturally compare (6) with the **filtered** mean
\[
\frac1{\varphi(q)}
\sum_{(n,q)=1}
\Lambda(n)\rho\!\left(\frac{N_0-n}{q}\right),
\tag{24}
\]
not automatically with Route006's whole mean. A legal closure would still need an exact recombination proving that the sum of (24) matches the original mean to the required accuracy. Wright does not supply this identity.

This is why performing the G99 physical face cancellation first is necessary but not sufficient for a centered theorem application.

## 9. Exact first-failure equations

There are two clean orientations, and each has a first failure.

### Prime-side orientation

Start from the exact AP cell (6), decompose the prime variable multiplicatively, and obtain (8). The first illegal step is
\[
\sum_{ab\equiv N_0\,(q)}
\alpha_a\beta_b\,
\rho((N_0-ab)/q)
\quad\Longrightarrow\quad
\sum_{ab\equiv N_0\,(q)}\alpha_a\beta_b.
\tag{25}
\]
The arrow deletes the reflected quotient selector. This is the earliest point where the object becomes Wright's product-AP convolution.

### Complement-side orientation

Start from (2) and try to make \(p,u,v\) Wright convolution variables. The first illegal step is
\[
\sum_{p,u,v}c_{p,u,v}\Lambda(N_0-puv)
\quad\Longrightarrow\quad
\sum_{m,n}\alpha_m\beta_n{\bf 1}_{mn\equiv a\,(q)}.
\tag{26}
\]
The arrow replaces a shifted-prime correlation by a multiplicative AP convolution.

No algebraic re-labeling avoids both (25) and (26).

## 10. Saving and alpha-range ledger

Because no legal target mapping exists, the rigorous saving on the exact Route006/G99 packet from the audited Wright results is:
\[
\boxed{\text{no proved logarithmic or power saving.}}
\tag{27}
\]

For calibration only, on Wright's own objects:

- Corollary 1.1.5 gives \(X(\log X)^{-A}\) for every fixed \(A\) under its hypotheses.
- At \(Q=X^{1/2+\delta}\), case (i) permits a short convolution exponent
  \[
  \sigma<\frac1{56}-\frac{33}{28}\delta,
  \]
  up to the stated \(\varepsilon\)-loss.
- Case (ii) permits \(\sigma<7/90\) while \(Q\le X^{45/89-\varepsilon}\).
- On every fixed power-scale prime block \(X=N_0^{\theta+o(1)}\) with \(\theta>0\), the Route064 subpower least prime \(p\le\exp((\log\log N_0)^3)\) lies **below** Wright's fixed-\(\varepsilon\) lower short-length threshold if \(p\) is identified with that convolution variable.
- Wright's truncated-divisor corollary operates at very large outer moduli (20), not at a generic root cell.
- The fixed-factor Bettin–Chandee theorem may tolerate a subpower fixed denominator factor \(R=p\) after a future legal reduction, but no target exponent follows before such a reduction is proved.

Thus there is **no nonempty alpha range for a proved exact Wright insertion**. Fixed-power \(\alpha=N_0^\eta\) can pass some numerical length inequalities counterfactually; subpower Route064 does not even pass the lower short-factor gate when \(p\) is used that way. Neither fact repairs the exact-variable mismatch.

## 11. Final classification

| Claim | G117 verdict |
|---|---|
| Wright 2026 is restricted to a fixed small residue independent of \(X\) | **refuted**; it has genuine growing-\(a\) uniformity |
| Wright Cor. 1.1.5 directly accepts the Goldbach representative \(a=N_0\) on the prime-side product scale | **refuted**; \(N_0>X\), while source requires \(|a|\le X/12\) |
| `dispthm` directly accepts \(a=N_0\) on that scale | **refuted**; source requires \(|a|\le X/3\) |
| Reducing \(N_0\) modulo each \(q\) preserves Wright's stated theorem | **no**; Wright uses one fixed integer \(a\) across the \(q\)-sum |
| Exact fixed-\(q\) G99 cell is an ordinary prime AP sum | **no**; it is prime AP times reflected quotient weight (6) |
| Prime-side HB/Vaughan decomposition removes the quotient weight | **no**; it gives (8) |
| First product-AP mismatch | **equation (25)** |
| Mapping \(p,u,v\) themselves to Wright convolution variables works | **no**; the prime becomes the additive shift \(\Lambda(N_0-puv)\) |
| Cor. 1.1.5 upper short-factor geometry can fit a fixed-power \(X^{0.01}\) factor | **yes, counterfactually** |
| Route064 subpower \(p\) meets Wright's lower short-factor hypothesis on a fixed power-scale prime block | **no**, for every fixed source \(\varepsilon>0\) eventually |
| Truncated-divisor corollary matches the divisor structure of the exact packet | **no**; divisor is on the wrong integer or shifted-prime weight is missing |
| Truncated-divisor corollary has root-modulus geometry | **no**; its stated \(Q\) lower exponents are \(>0.839\) |
| Wright fixed-factor BC theorem can be applied directly to (2)/(6) | **no**; it is a downstream Kloosterman form requiring a prior legal dispersion reduction |
| Choosing fixed denominator factor \(R=p\) might be relevant in a future bespoke dispersion theorem | **plausible downstream interface, not an application** |
| Wright supplies the pre-centering G99 face cancellation | **no**; G99 supplies it algebraically before theorem use |
| Wright supplies compatibility with the original unfiltered Route006 mean | **no** |
| Current audited Wright results close any hard G99/Route064 sector exactly | **no** |
| Goldbach conjecture | **open** |

## Bottom line

Wright 2604.25177 is stronger on large residues than G100's original fixed-residue description suggested, but that does not produce an exact Goldbach insertion. In the only natural prime-side AP orientation, the source residue range still misses the exact common representative \(N_0\), and the exact G99 cell carries the more fundamental coefficient
\[
\rho\!\left(\frac{N_0-ab}{q}\right)
\]
after prime-side multiplicative decomposition. Deleting that coefficient is the first equation at which the shifted-prime quotient-weighted packet becomes Wright's product-AP convolution.

The fixed-factor Bettin–Chandee estimate remains potentially relevant technology for a **new large-residue dispersion theorem with reflected quotient weights**, especially if a canonical least prime can be held as a fixed denominator factor. But such a theorem is not present in Wright's source, and on the fixed power-scale prime blocks relevant to root-modulus geometry the Route064 subpower cutoff also lies below the short-factor lower range of Corollary 1.1.5 when the least prime itself is naively used as that factor.

The parent-facing correction is therefore sharper than Route067: Wright's large-residue technology is real, but neither its stated residue range nor its coefficient interface matches the exact least-prime Goldbach packet. No current Wright theorem supplies a proved saving for the target.