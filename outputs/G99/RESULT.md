# G99 RESULT — exact least-prime-face reduction and the true short-factor modulus

Date: 2026-08-29
Durable child: goldbach-g99-260829
Logical session: s_9020408cd6e6554b550cf5f4

**Status: proved exact coefficient and modulus decomposition; analytic closure remains open. This is not a proof of Goldbach.**

No Lean/lake command was run. No push was performed. All G99-created files are under outputs/G99.

## Executive verdict

Let
\[
\alpha=N^\eta,\qquad 0<\eta<\tfrac12
\]
and take \(\eta=1/100\) when a numerical margin is useful. Restrict the exact Route006 physical high-divisor sum to squarefree composite complements
\[
m=N-n,\qquad p=P^-(m)\le\alpha,\qquad m=pr.
\]
Then \(r>1\) is squarefree and \(P^-(r)>p\).

The least prime produces a genuine exact face cancellation which is stronger than simply writing the whole high coefficient as minus the low coefficient. For every divisor \(u\mid r\), compare the two physical factorizations
\[
(d,k)=(pu,v),\qquad (d,k)=(u,pv),\qquad uv=r.
\]
Their combined coefficient is
\[
\boxed{
\mu(u)\left(
{\bf 1}_{pu>\alpha}\log(pu)
-
{\bf 1}_{u>\alpha}\log u
\right).
}
\tag{1}
\]
Thus
\[
\boxed{
H_\alpha(pr)
=
\sum_{u\mid r}\mu(u)B_p(u),
}
\tag{2}
\]
where
\[
\boxed{
B_p(u)
=
{\bf 1}_{u>\alpha}\log p
+
{\bf 1}_{\alpha/p<u\le\alpha}\log(pu).
}
\tag{3}
\]

Equation (3) is the main exact result. On the entire bulk \(u>\alpha\), the derivative-sized \(\log u\) cancels and only the genuinely short coefficient \(\log p\) remains. The only unpaired moving-endpoint strip is
\[
\alpha/p<u\le\alpha.
\]

After retaining the canonical least-prime condition and expanding squarefree support, write the complementary variable as
\[
v=gc^2\ell,\qquad g\mid u,\qquad (c,pu)=1.
\]
The prime is then
\[
n=N-pugc^2\ell,
\]
so the actual arithmetic-progression modulus is
\[
\boxed{
q=pugc^2=[pu,t^2],
\qquad t=gc.
}
\tag{4}
\]
The residue is \(N\bmod q\). The short factor \(p\) therefore lies on the modulus side and, through \(B_p(u)\), on the coefficient side simultaneously. These are not two independent savings: they are the same canonical least prime occurring in a coupled product.

The transition strip has \(p,u\le\alpha\). After the standard polylogarithmic \(g,c\) truncation its moduli satisfy
\[
q\le \alpha^2(\log N)^{O(1)}
=N^{2\eta}(\log N)^{O(1)},
\]
hence are strictly inside classical Bombieri–Vinogradov for \(\eta=1/100\). Its complete estimate, including roughness weights, tails, and main-term cancellation, is not proved here, but its modulus geometry is BV-compatible.

The hard bulk has \(u>\alpha\) and coefficient \(\log p\), but
\[
q=pugc^2
\]
can still be far above \(\sqrt N\). A short \(p\) does not force a short modulus because the long factor \(u\) remains. This is exactly the Route058 warning in the least-prime coordinates.

Reciprocal pairing gives one further exact reduction. On the fully mutual-high face \(u,v>\alpha\), all four divisors
\[
u,\ pu,\ v,\ pv
\]
are high. The four-face coefficient is
\[
\boxed{
(\mu(u)+\mu(v))\log p
=
\mu(u)(1+\mu(r))\log p.
}
\tag{5}
\]
Hence it vanishes when \(\Omega(r)\) is odd. When \(\Omega(r)\) is even it retains only \(\pm2\log p\). The reciprocal partner is absent at the low-complement boundary \(\min(u,v)\le\alpha\), so that boundary remains a genuine analytic survivor.

The exact parent-ready physical target is therefore the sum of:

1. a BV-compatible transition strip \(\alpha/p<u\le\alpha\);
2. a mutual-high bulk with only even \(\Omega(r)\) surviving and coefficient \(\log p\);
3. a low-complement boundary with coefficient \(\log p\), where the actual modulus is still controlled by the long factor \(u\).

Any attempt to finish by completing the full divisor sum collapses back to the forbidden low-divisor tautology. Because \(r>1\),
\[
\sum_{u\mid r}\mu(u)=0,
\]
and (2) becomes
\[
H_\alpha(pr)
=
-\log p\sum_{\substack{u\mid r\\u\le\alpha/p}}\mu(u)
+
\sum_{\substack{u\mid r\\\alpha/p<u\le\alpha}}\mu(u)\log u
=
-W_{\rm low,\alpha}(pr).
\tag{6}
\]
Thus the least-prime decomposition is a legitimate analytic interface, but not an algebraic proof. It makes progress only if one estimates the bulk and boundary before using (6).

Goldbach remains open.

---

## 1. Starting point: the exact physical high sum

The primary Huang–Li source defines
\[
S_2(\alpha)
=
\sum_{n<N}\Lambda(n)\mu^2(N-n)
\sum_{\substack{d\mid N-n\\d>\alpha}}\mu(d)\log(1/d).
\]
Route006 keeps the repaired strict moving endpoint. Writing \(m=N-n=dk\),
\[
d>\alpha
\iff
k<\frac m\alpha
\iff
n<N-\alpha k.
\]
Equivalently, before any centering or rectangularization,
\[
\boxed{
S_2(\alpha)
=
-\sum_{d>\alpha}\mu(d)\log d
\sum_{k<N/d}\mu^2(dk)\Lambda(N-dk).
}
\tag{7}
\]
All statements below concern this physical sum. The original whole Route006 mean must remain unfiltered, as required by G70/G74/G91.

## 2. Canonical least-prime partition

On the surviving Route059 composite sector, let
\[
p=P^-(m)\le\alpha,\qquad m=pr.
\]
Since \(m\) is squarefree composite,
\[
r>1,\qquad \mu^2(r)=1,\qquad P^-(r)>p.
\]
For each ordered factorization \(r=uv\), exactly one of \(d,k\) contains \(p\).

### Face A: \(p\mid d\)

Put
\[
d=pu,\qquad k=v.
\]
The high condition is
\[
pu>\alpha,
\]
and
\[
-\mu(pu)\log(pu)=\mu(u)\log(pu).
\tag{8}
\]

### Face B: \(p\mid k\)

Put
\[
d=u,\qquad k=pv.
\]
The high condition is
\[
u>\alpha,
\]
and the coefficient is
\[
-\mu(u)\log u.
\tag{9}
\]

The two terms have the same total complement \(puv\), the same prime weight \(\Lambda(N-puv)\), the same squarefree support, and the same positivity endpoint \(puv<N\). Adding (8) and (9) proves (1).

There are exactly three endpoint regions:

\[
B_p(u)=
\begin{cases}
0,&u\le\alpha/p,\\
\log(pu),&\alpha/p<u\le\alpha,\\
\log p,&u>\alpha.
\end{cases}
\tag{10}
\]

Equality is retained correctly: \(u=\alpha\) belongs to the second line because the divisor \(u\) is low, while \(pu\) is high.

## 3. Exact analytic double sum

Define
\[
F_N(p,u,v)
=
{\bf 1}_{puv<N}\,
{\bf 1}_{P^-(uv)>p}\,
\mu^2(puv)\,
\Lambda(N-puv).
\tag{11}
\]
The surviving squarefree-composite physical high sector is exactly
\[
\boxed{
\mathcal H_{\rm lpf}(N;\alpha)
=
\sum_{\substack{p\le\alpha\\p\ {\rm prime}}}
\sum_{\substack{u,v\ge1\\uv>1}}
\mu(u)B_p(u)F_N(p,u,v).
}
\tag{12}
\]
No low-divisor identity has been used in deriving (12).

Splitting (3),
\[
\mathcal H_{\rm lpf}
=
\mathcal H_{\rm bulk}
+
\mathcal H_{\rm tr},
\tag{13}
\]
with
\[
\mathcal H_{\rm bulk}
=
\sum_{p\le\alpha}(\log p)
\sum_{u>\alpha}\sum_v
\mu(u)F_N(p,u,v),
\tag{14}
\]
and
\[
\mathcal H_{\rm tr}
=
\sum_{p\le\alpha}
\sum_{\alpha/p<u\le\alpha}\sum_v
\mu(u)\log(pu)F_N(p,u,v).
\tag{15}
\]

These are the two minimal sums left by the least-prime face cancellation.

## 4. Reciprocal faces

The reciprocal of \((d,k)=(pu,v)\) is \((v,pu)\). It is present exactly when
\[
pu>\alpha,\qquad v>\alpha.
\]
Their coefficient is
\[
\mu(u)\log(pu)-\mu(v)\log v.
\tag{16}
\]
Since \(\mu(v)=\mu(r)\mu(u)\), this is
\[
\begin{cases}
\mu(u)\log(pu/v),&\mu(r)=+1,\\
\mu(u)\log(pr),&\mu(r)=-1.
\end{cases}
\tag{17}
\]
This is the usual Route053/G70 parity dichotomy, now with the least prime explicit.

The reciprocal of \((u,pv)\) is \((pv,u)\). When \(u,v>\alpha\), all four terms are legal. Combining both reciprocal pairs gives (5). Thus the full derivative disappears on the entire four-face mutual-high sector; only \(\log p\) remains, and even that cancels when \(\mu(r)=-1\).

A one-dimensional dyadic localization in the original complementary modulus does not automatically preserve this cancellation. The two least-prime faces have complementary moduli \(v\) and \(pv\), and the reciprocal faces exchange \(u\) and \(v\). Pairing may therefore cross \(O(\log p)\) dyadic blocks. It must be done before blockwise absolute values.

## 5. Squarefree expansion and the actual modulus

Fix \(p,u\) with \(P^-(u)>p\). The inner squarefree-supported sum is
\[
\sum_{\substack{v\\P^-(v)>p}}
\mu^2(puv)\Lambda(N-puv).
\tag{18}
\]
Expand
\[
\mu^2(puv)=\sum_{t^2\mid puv}\mu(t).
\]
Because \(p\nmid uv\), every contributing \(t\) is coprime to \(p\). Since \(\mu(u)\ne0\), \(u\) is squarefree. Write uniquely
\[
t=gc,\qquad g=(t,u),\qquad g\mid u,\qquad(c,pu)=1.
\]
Then
\[
t^2\mid puv
\iff
v=gc^2\ell.
\tag{19}
\]
Retaining the roughness conditions,
\[
\boxed{
\begin{aligned}
&\sum_{\substack{v\\P^-(v)>p}}
\mu^2(puv)\Lambda(N-puv)\\
&\quad=
\sum_{g\mid u}\mu(g)
\sum_{\substack{c\ge1\\(c,pu)=1\\P^-(c)>p}}\mu(c)
\sum_{\substack{\ell\ge1\\P^-(\ell)>p}}
\Lambda(N-pugc^2\ell),
\end{aligned}
}
\tag{20}
\]
with the same upper endpoint \(pugc^2\ell<N\).

For fixed \(p,u,g,c\), the prime progression is
\[
n\equiv N\pmod q,
\qquad
q=pugc^2.
\tag{21}
\]
If \((q,N)>1\), nonzero \(\Lambda(n)\) forces the standard prime-power/nonprimitive degeneration and must be carried separately. On the primitive main sector, (21) is the exact AP modulus.

There is no transform-independent object called “the Kloosterman modulus” beyond this point. In a standard dispersion cross term, two progressions combine modulo
\[
\operatorname{lcm}(q_1,q_2),
\]
and subsequent gcd extraction may replace that by a divisor or quotient. Therefore any assertion that the Kloosterman modulus is merely \(p\), merely \(u\), or \(ugc^2\) with \(p\) omitted is false unless a specific transform proves such a reduction. The exact arithmetic input is (21).

## 6. Where the short factor can sit

### Coefficient side

The exact bulk coefficient is \(\log p\), a real derivative-log gain over \(\log u\). The transition coefficient remains \(\log(pu)\), but its long factor is bounded by \(u\le\alpha\).

### Modulus side

The actual modulus contains \(p\):
\[
q=pugc^2.
\]
This is true whether the original term had \(p\mid d\) or \(p\mid k\). In the latter description, summing only complementary variables divisible by \(p\) forces the progression parameter to be a multiple of \(p\), which restores \(p\) in the AP modulus.

### Both sides

Yes, equations (3) and (4) place \(p\) on both sides. But counting this as two independent gains is invalid. The coefficient, modulus, roughness condition, and moving endpoint all depend on the same \(p\).

In particular,
\[
p\le N^\eta
\]
does not imply
\[
q\le N^{1/2}(\log N)^{-A}.
\]
The bulk factor \(u\) may be long. Classical BV applies automatically only after an additional restriction making \(pug c^2\) small, such as the transition strip or Route011's high-complementary-variable wedge.

## 7. Minimal surviving sectors

After the exact least-prime and reciprocal cancellations, the physical obstruction is localized as follows.

### Transition sector

\[
\alpha/p<u\le\alpha.
\]
Its coefficient is \(\log(pu)\). After polylogarithmic \(g,c\) truncation,
\[
q\le\alpha^2(\log N)^{O(1)}.
\]
For \(\eta=1/100\), this is safely BV-sized. A dedicated proof must still control the roughness selector, truncation tails, nonprimitive terms, and AP main term.

### Mutual-high bulk

\[
u>\alpha,\qquad v>\alpha.
\]
Symmetrization shows that only \(\mu(r)=+1\), equivalently even \(\Omega(r)\), survives. Its coefficient is only \(\log p\).

### Low-complement boundary

\[
u>\alpha,\qquad v\le\alpha
\]
and its transpose bookkeeping. The reciprocal four-face is incomplete. The coefficient is still reduced to \(\log p\), but the squarefree-expanded modulus contains the long factor \(u\). Route058's warning remains in force.

These are the smallest honest complement-side short-factor targets obtained without invoking the full low/high identity.

## 8. Tautology boundary

The low coefficient of \(pr\) is
\[
W_{\rm low,\alpha}(pr)
=
\log p\sum_{\substack{u\mid r\\u\le\alpha/p}}\mu(u)
-
\sum_{\substack{u\mid r\\\alpha/p<u\le\alpha}}\mu(u)\log u.
\tag{22}
\]
Since \(r>1\),
\[
\sum_{u\mid r}\mu(u)=0.
\]
Using this in (2) gives exactly
\[
H_\alpha(pr)=-W_{\rm low,\alpha}(pr).
\]
Thus:

- deriving (1)–(5) is a legal high-side reorganization;
- estimating (14)–(15) by new distribution input could be progress;
- replacing their complete sum by (22) and quoting the known low-side evaluation is precisely the Goldbach tautology warned about in Route059.

## 9. Parent-ready theorem target

A valid next theorem should keep the original whole Route006 mean unfiltered and estimate the physical form (12), preferably after removing the BV-compatible transition strip, in the following order:

1. partition canonically by \(p=P^-(m)\);
2. perform the \(p\)-face cancellation before absolute values;
3. symmetrize reciprocal mutual-high faces before dyadic localization;
4. expand squarefree support and retain the exact modulus \(q=pugc^2\);
5. prove a one-sided or absolute saving for the even-parity mutual bulk and the low-complement boundary;
6. do not complete the divisor sum by \(\sum_{u\mid r}\mu(u)=0\).

No currently audited theorem supplies step 5. The result is therefore an exact, parent-ready complement-side short-factor target, not an analytic closure.

## 10. Reproducibility

A dependency-free finite diagnostic checked:

- the direct high coefficient against (1) for 11,438 squarefree-composite/cutoff cases;
- the two-piece formula (3) in all of those cases;
- the rough least-prime squarefree expansion (20) in four independent finite cases.

All assertions passed. An initial diagnostic attempt failed only because SymPy was unavailable; it made no project-file change and was immediately replaced by the dependency-free check.

## Final classification

| Claim | G99 verdict |
|---|---|
| Canonical least-prime partition is exact | **proved** |
| \(p\mid d\) and \(p\mid k\) faces have coefficients (8)–(9) | **proved** |
| Bulk derivative \(\log u\) survives | **refuted; it cancels to \(\log p\)** |
| Only moving transition is \(\alpha/p<u\le\alpha\) | **proved exact** |
| Reciprocal fully mutual four-face leaves \((\mu(u)+\mu(v))\log p\) | **proved exact** |
| Odd \(\Omega(r)\) mutual four-face survives | **refuted; it cancels** |
| Transition-strip moduli are BV-sized after standard polylog truncation for \(\eta=1/100\) | **verified modulus geometry; full estimate not proved** |
| Actual AP modulus after squarefree expansion | **\(q=pugc^2=[pu,t^2]\)** |
| Short \(p\) can be on coefficient side | **yes, as \(\log p\) in the bulk** |
| Short \(p\) can be on modulus side | **yes, as a factor of \(q\)** |
| These yield two independent savings | **refuted** |
| Small \(p\) alone puts \(q\) in BV range | **refuted** |
| There is a canonical transform-independent smaller Kloosterman modulus | **not established; depends on the chosen dispersion transform** |
| Completing all divisor sums gives new information | **refuted; it gives \(-W_{\rm low}\)** |
| Exact parent-ready short-factor target exists | **yes: (12)–(15), with sectors in Section 7** |
| Existing theorems close the hard bulk/boundary | **open** |
| Goldbach conjecture | **open** |

## Bottom line

The Route059 survivor does admit a clean exact least-prime decomposition that does more than rename the low divisor identity. Pairing the two \(p\)-faces cancels the full high-divisor derivative on \(u>\alpha\), leaving only \(\log p\), and reciprocal pairing removes the odd-\(\Omega(r)\) fully mutual sector. After squarefree expansion, however, the actual modulus is \(pugc^2\), so the long factor \(u\) remains and the short \(p\) cannot be claimed twice.

The useful output is a sharply localized analytic target: a BV-compatible transition strip plus an even-parity mutual bulk and a low-complement boundary with coefficient \(\log p\). Any purely algebraic completion of those sums returns \(-W_{\rm low}\) and is the forbidden Goldbach tautology.