# G278 RESULT — complementary-divisor switch exposes a prime–Möbius hard face

Date: 2026-08-30  
Durable child: `goldbach-g278-260830`  
Logical session: `s_ad730e04d55a09c0eeefd18d`  
Session run: `r_d3262a7d88c8d346ce3b2c55`

## Verdict

**PARTIAL REGION + NEGATIVE CERTIFICATE.**

Complementary divisors do produce a genuine second Type-I deletion inside the highly unbalanced Route117 survivor, but only for the complementary **low-`d` completion**. After that legal deletion, the remaining large-`bd`/small-`m` slice reassembles exactly into a fixed-target affine prime–Möbius correlation

\[
\mathcal P_m(N):=\sum_{q<N/m}\Lambda(q)\mu(N-mq).
\]

For every fixed `C>0` and every desired fixed `A>0`, after choosing the inherited Route111/117 square-root collar with enough spare logarithmic strength, the entire polylogarithmic small-`m` sector satisfies

\[
\boxed{
\mathcal R_{m\le (\log N)^C}(N)
=-\sum_{2\le m\le (\log N)^C}\mathcal P_m(N)
+O_{A,C}\!\left(\frac{N}{(\log N)^A}\right).
}
\tag{G278.1}
\]

Thus complementary-divisor switching **does not** turn all highly unbalanced survivors into an ordinary one-Möbius Type-I family. It consumes the remaining divisor factorization and leaves a reflected prime selector.

The diagnostic `m=2` slice is especially sharp:

- if `N≡2 (mod 4)`, parity forces the prime variable to be an even prime power, so the `m=2` slice is arbitrary-log negligible after the BV error;
- if `4|N`, then with `X=N/2`,
  \[
  \boxed{
  \mathcal R_{m=2}(N)
  =(\Lambda\oplus\mu)(X)
  +O_A\!\left(\frac{N}{(\log N)^A}\right),
  }
  \tag{G278.2}
  \]
  up to an `O(log N)` power-of-two correction absorbed by the displayed error.

But
\[
(\Lambda\oplus\mu)(X)
=\sum_{dk+y=X}\mu(d)\mu(y)\log k
\]
is exactly the naked `q=1` two-Möbius face identified in Route121 before its square-root collar. Hence any localization-stable claim that the fixed `m=2` unbalanced survivor is negligible for all even targets would already solve that existing fixed-target hard slice on every even `X`.

A more general diagnostic holds for every fixed squarefree `m_0`: if `m_0^2|N`, then
\[
\boxed{
\mathcal P_{m_0}(N)
=\mu(m_0)(\Lambda\oplus\mu)(N/m_0)+O_{m_0}(\log N).
}
\tag{G278.3}
\]
So the obstruction is not an accident of `m=2`.

Goldbach remains **OPEN**.

---

## 1. Starting point: the certified Route117 survivor

Write
\[
L=\log N,
\qquad
Q_0=N^{1/2}L^{-B_0},
\qquad
Q_1=N^{1/2}L^{-B_1},
\]
where `Q_0` is the original Route111 high-`a` collar and `Q_1` is the transformed Route117 `bd` Type-I threshold. Route117 gives, after arbitrary-log-negligible endpoint removal,

\[
\mathcal R(N)
=-\!\!\sum_{\substack{b\ge2,d\ge1,m\ge2\\
dm>Q_0,\ bd>Q_1,\ bdm<N-R}}
(\log b)\mu(d)\mu(N-bdm)
+O_A(NL^{-A-1}),
\tag{G278.4}
\]
with the central restriction
\[
bdm,\ N-bdm>N/L^H
\tag{G278.5}
\]
available for an arbitrarily large fixed `H` after paying another arbitrary-log error.

The point of G278 is that `(b,d)` should first be recombined through
\[
q=bd,
\tag{G278.6}
\]
while **keeping `m` fixed**.

---

## 2. Exact complementary-divisor kernel

Fix `m` and set
\[
D_m:=Q_0/m.
\]
For a fixed product `q=bd`, the coefficient of `\mu(N-mq)` in (G278.4) is

\[
K_m(q)
:=\sum_{\substack{d\mid q\\d>D_m}}
\mu(d)\log\frac qd.
\tag{G278.7}
\]
(The omitted case `b=1` has weight `log 1=0`, so it does not alter the divisor identity.)

Using the exact von Mangoldt divisor identity
\[
\Lambda(q)=\sum_{d\mid q}\mu(d)\log\frac qd,
\]
we obtain

\[
\boxed{
K_m(q)
=\Lambda(q)
-\sum_{\substack{d\mid q\\d\le D_m}}
\mu(d)\log\frac qd.
}
\tag{G278.8}
\]

This is the decisive hyperbola switch. The high-`d` survivor is the **full prime-selector coefficient minus a complementary low-`d` completion**.

No absolute values have been taken in (G278.8).

---

## 3. The complementary low-`d` completion really is Type I

Insert the second term of (G278.8) into the fixed-`m` slice. Writing `q=db`, it becomes sums of the form

\[
\sum_{d\le Q_0/m}\mu(d)
\sum_b (\log b)\mu(N-mdb),
\tag{G278.9}
\]
with only interval restrictions inherited from `q>Q_1` and the central endpoints.

For fixed `(m,d)`, put
\[
a=md,
\qquad y=N-ab.
\]
Then `y` lies in the single residue class
\[
y\equiv N\pmod a,
\tag{G278.10}
\]
and
\[
a=md\le Q_0.
\tag{G278.11}
\]
Moreover
\[
\log b=\log\frac{N-y}{a}
\]
has endpoint size and total variation `O(L)` on every relevant interval. Abel summation therefore gives

\[
\left|\sum_b(\log b)\mu(N-ab)\right|
\ll
L\max_{Y\le N}
\left|\sum_{\substack{y\le Y\\y\equiv N\pmod a}}\mu(y)\right|.
\tag{G278.12}
\]

The maximal all-residue Möbius Bombieri–Vinogradov theorem applies because `a<=Q_0`, provided `B_0` is chosen for the desired spare exponent. There is no primitive-residue requirement.

For one fixed `m`, (G278.12) summed over `d` is arbitrary-log negligible. For
\[
2\le m\le M_0:=L^C,
\tag{G278.13}
\]
I take absolute values **only after** the exact reassembly (G278.8) and only on this already-Type-I completion. This costs at most the explicit factor `M_0=L^C`; requesting `C+O(1)` additional powers in the BV input absorbs it. Hence

\[
\boxed{
\sum_{m\le L^C}\text{(complementary low-`d` term)}
\ll_{A,C} NL^{-A}.
}
\tag{G278.14}
\]

This is a real second Type-I region, but it is only the completion term, not the whole small-`m` survivor.

---

## 4. Endpoint restoration and the small-`m` hyperbola lemma

On `m<=L^C`, choose `H` so large that
\[
H>A+C+10.
\]
The central condition `qm>N/L^H` implies
\[
q>N/(mL^H),
\]
which is much larger than `Q_1` for all sufficiently large `N`; hence the transformed `q>Q_1` condition is redundant in this small-`m` central sector.

After (G278.14), the main term is
\[
-\sum_{2\le m\le L^C}
\sum_{q\ \text{in central range}}
\Lambda(q)\mu(N-mq).
\tag{G278.15}
\]

The two omitted endpoint ranges each have length at most `O(N/(mL^H)+1)` in `q`. Using only
\[
0\le\Lambda(q)\le L
\]
gives total loss
\[
\ll
\sum_{m\le L^C}
\left(\frac{NL}{mL^H}+L\right)
\ll_{A,C} NL^{-A}.
\tag{G278.16}
\]
Thus one obtains the reusable lemma (G278.1):

> **Small-`m` complementary-divisor lemma.** For every fixed `A,C>0`, after choosing the inherited square-root collar with enough spare logarithmic strength,
> \[
> \mathcal R_{2\le m\le L^C}(N)
> =-\sum_{2\le m\le L^C}
> \sum_{q<N/m}\Lambda(q)\mu(N-mq)
> +O_{A,C}(NL^{-A}).
> \]

The fixed target `N` has not been averaged at any point.

---

## 5. Why the reassembled main is not another ordinary Type I sum

For fixed `m`, the surviving main can be written in either of the exact forms

\[
\mathcal P_m(N)
=\sum_{q<N/m}\Lambda(q)\mu(N-mq),
\tag{G278.17}
\]

or

\[
\mathcal P_m(N)
=\sum_{\substack{0<y<N\\y\equiv N\pmod m}}
\mu(y)\Lambda\!\left(\frac{N-y}{m}\right).
\tag{G278.18}
\]

Equation (G278.18) does have a small modulus `m`, but the coefficient on the progression is now the **prime selector** `Lambda((N-y)/m)`. It is not a smooth weight that Abel summation can remove. Expanding that `Lambda` gives

\[
\mathcal P_m(N)
=\sum_{dk+my=N}\mu(d)\mu(y)\log k,
\tag{G278.19}
\]
which returns a fixed-target two-Möbius affine equation.

So the hyperbola switch has not produced a second complete one-Möbius Type-I estimate. It has transformed the unbalanced survivor into the same kind of two-sign obstruction seen elsewhere in the parent.

There is **no averaging variable** in (G278.17)–(G278.19) that removes the fixed target `N`. The `q` sum is an actual prime–Möbius correlation at that target; treating `q` by primality and `y=N-mq` simultaneously is exactly the missing issue.

---

## 6. Diagnostic `m=2`: one parity class closes, the other is the q=1 core

Let
\[
X=N/2.
\]
Then
\[
\mathcal P_2(N)
=\sum_{q<X}\Lambda(q)\mu(2(X-q)).
\tag{G278.20}
\]
Use the exact identity
\[
\mu(2r)=
\begin{cases}
-\mu(r),&r\text{ odd},\\
0,&r\text{ even}.
\end{cases}
\tag{G278.21}
\]

### 6.1 `4|N`

Now `X` is even. The condition `X-q` odd is equivalent to `q` odd, so

\[
\mathcal P_2(N)
=-\sum_{\substack{q<X\\q\text{ odd}}}
\Lambda(q)\mu(X-q).
\tag{G278.22}
\]
The only even integers with nonzero von Mangoldt weight are powers of `2`. Therefore

\[
\boxed{
\mathcal P_2(N)
=-(\Lambda\oplus\mu)(X)+O(\log N).
}
\tag{G278.23}
\]

Since the Route117 slice has the outer minus sign,

\[
\boxed{
\mathcal R_{m=2}(N)
=(\Lambda\oplus\mu)(N/2)
+O_A(NL^{-A}).
}
\tag{G278.24}
\]

Finally,
\[
(\Lambda\oplus\mu)(X)
=\sum_{dk+y=X}\mu(d)\mu(y)\log k,
\tag{G278.25}
\]
which is exactly Route121 equation (121.8), the naked `q=1` selector-expansion face, at the smaller fixed target `X`.

This is the first exact obstruction to a universal “all small `m` are a second Type-I regime” claim.

### 6.2 `N≡2 (mod 4)`

Now `X` is odd. The condition `X-q` odd forces `q` even. Hence `Lambda(q)` is supported only on powers `q=2^j`, and

\[
\boxed{
\mathcal P_2(N)=O(\log N).
}
\tag{G278.26}
\]
Consequently
\[
\boxed{
\mathcal R_{m=2}(N)=O_A(NL^{-A})
}
\tag{G278.27}
\]
for every fixed `A`, after taking enough spare logarithms in the BV completion.

So `m=2` is a useful guardrail in both directions: it proves one genuine local closure and simultaneously disproves a global closure claim.

---

## 7. Similar diagnostic slices: fixed squarefree `m_0` with `m_0^2|N`

Let `m_0` be a fixed squarefree integer and suppose
\[
m_0^2\mid N.
\]
Write
\[
X=N/m_0.
\]
Then `m_0|X`, and
\[
N-m_0q=m_0(X-q).
\]
Because `m_0` is squarefree,
\[
\mu(m_0(X-q))=
\mu(m_0)\mu(X-q)
1_{(X-q,m_0)=1}.
\tag{G278.28}
\]
Since `m_0|X`, the coprimality condition is equivalent to `(q,m_0)=1`. Therefore

\[
\mathcal P_{m_0}(N)
=\mu(m_0)
\sum_{\substack{q<X\\(q,m_0)=1}}
\Lambda(q)\mu(X-q).
\tag{G278.29}
\]

If `(q,m_0)>1` and `Lambda(q) != 0`, then `q` is a prime power of one of the finitely many primes dividing `m_0`. Their total contribution is `O_{m_0}(log N)`. Hence

\[
\boxed{
\mathcal P_{m_0}(N)
=\mu(m_0)(\Lambda\oplus\mu)(X)
+O_{m_0}(\log N).
}
\tag{G278.30}
\]

Thus an infinite family of fixed small-`m` slices contains the same q=1 fixed-target obstruction on suitable target subsequences.

This does **not** prove that every fixed `m` slice is hard. The `m=2`, `N≡2 mod4` closure above is the explicit counterexample to that overstatement.

---

## 8. Averaging source

There are two distinct stages.

1. **Complementary low-`d` completion:** the averaging source is the divisor/modulus variable `d`, equivalently `a=md`, summed up to the classical square-root Möbius-BV level. The maximal endpoint variable in the theorem allows all moving interval boundaries. Fixed `N` is harmless here because the theorem maximizes over every residue class `N mod a`.
2. **Reassembled main `P_m(N)`:** no theorem-provided averaging source remains that neutralizes fixed `N`. The prime variable `q` and reflected Möbius value `mu(N-mq)` are coupled at one fixed target.

No target average over `N` is introduced.

---

## 9. Fixed-N audit

Every transformation preserves the same even target `N`.

- `q=bd` is an exact divisor reassembly, not an average.
- For the low-`d` completion, `y=N-mdb` lies in the fixed residue class `N mod md`; Murty–Vatwani Proposition 3 is uniform over **all** residues and all endpoints, so no averaging over `N` is hidden.
- The surviving `P_m(N)` is explicitly pointwise in `N`.
- The diagnostic reduction `4|N => R_{m=2}(N)=(Lambda⊕mu)(N/2)+small` is also pointwise; it changes the target from `N` to the specific fixed integer `N/2`, not to an average over targets.

Thus fixing `N` is not fatal to the new Type-I completion, but it remains fatal to the reassembled prime–Möbius main with currently audited tools.

---

## 10. Quantitative ledger

Let the final target be
\[
o(N/L).
\]
The lemma is proved with the stronger error `O_A(NL^{-A})` for arbitrary fixed `A`.

| Quantity | Size / range | Role |
|---|---:|---|
| `Q_0` | `N^{1/2}L^{-B_0}` | original Route111 collar; condition `dm>Q_0` |
| `Q_1` | `N^{1/2}L^{-B_1}` | Route117 transformed Type-I threshold `bd>Q_1` |
| small `m` cutoff | `M_0=L^C` | genuinely highly unbalanced sector |
| complementary divisor | `d<=Q_0/m` | new low-`d` completion |
| actual Möbius modulus | `a=md<=Q_0` | inside maximal Möbius-BV |
| weight | `log b` | endpoint size and total variation `O(L)` |
| absolute-value loss over `m` | at most `L^C` | paid only on the Type-I completion; absorbed by spare BV powers |
| central cutoff | `qm, N-qm>N/L^H` | choose `H>A+C+10` |
| endpoint restoration | `O(NL^{-A})` | from interval length times `Lambda<=L` |
| surviving main | `sum_{m<=L^C} P_m(N)` | no proved saving from the switch |
| required main bound for closure | `o(N/L)` | still open |

The important scale fact is that the hyperbola completion loses only fixed powers of `L`; it does **not** lose a power of `N`. So (G278.1) is a rigorous reduction at the required Goldbach scale.

---

## 11. Primary-source ledger

### Maximal all-residue Möbius Bombieri–Vinogradov

**M. Ram Murty and Akshaa Vatwani**, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. **33** (2018), 111–123, **Proposition 3, p.115**, explicitly attributed there to Corollary 1 of Siebert–Wolke.

The source states: for every fixed `A>0` there exists `B>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|
\sum_{\substack{n\le y\\n\equiv a\pmod q}}
\mu(n)
\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{G278.31}
\]

Source audit relevant to G278:

- theorem/page: Proposition 3, p.115;
- modulus range: `q<=x^{1/2}/(log x)^B`;
- endpoint: maximal over every `y<=x`;
- residues: maximal over **all** `a mod q`, not only primitive residues;
- coefficients: bare Möbius function in one arithmetic progression; G278 introduces `log b` only afterward by Abel summation;
- uniformity: `B` may depend on the desired fixed `A`, which is exactly what is needed to pay the `L^C` small-`m` aggregation loss;
- target dependence: the residue `a=N mod q` may depend on the fixed Goldbach target `N`; the theorem is uniform in the residue;
- application here: take `x=N` and modulus `q=md` (renamed `a` in Sections 3/8), with `md<=Q_0`.

Bibliographic source for the attributed original result: **H. Siebert and D. Wolke**, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. **122** (1971), 327–341.

No other non-elementary external theorem is used in the G278 reduction.

---

## 12. Reusable statement

> **Reusable G278 hyperbola/no-go statement.** Fix `A,C>0`. In the certified Route117 survivor, choose the inherited square-root Möbius-BV collar with enough spare logarithmic exponent. Then the entire sector `2<=m<=(log N)^C` admits the exact complementary-divisor decomposition
> \[
> \mathcal R_{m\le(\log N)^C}(N)
> =-\sum_{2\le m\le(\log N)^C}
> \sum_{q<N/m}\Lambda(q)\mu(N-mq)
> +O_{A,C}(N\log^{-A}N).
> \]
> The error is a genuine second Type-I piece, controlled by maximal all-residue Möbius BV through moduli `md<=N^{1/2}log^{-B}N`. The remaining main is not Type I: expanding `Lambda` gives a fixed-target affine two-Möbius correlation. In particular, on `4|N` the localized `m=2` main is the Route121 naked `q=1` core at target `N/2`, up to `O(log N)`. Therefore no theorem stable under fixed-`m` localization can dispose of all highly unbalanced Route117 survivors by complementary-divisor/BV switching alone unless it also supplies the missing fixed-target q=1 prime–Möbius/two-Möbius estimate.

What remains logically possible is cancellation in the **one specific aggregate over many `m`** without localization stability. G278 does not rule that out.

---

## 13. Classification

| Claim | G278 verdict |
|---|---|
| Large-`bd`, small-`m` survivor has a useful complementary-divisor switch | **yes** |
| Exact high-`d` coefficient is `Lambda(q)` minus a low-`d` completion | **proved exact** |
| Low-`d` completion is a second Type-I regime | **proved for `m<=log^C N` with arbitrary-log aggregate error** |
| Whole small-`m` survivor is thereby negligible | **no** |
| Resulting hard main is `sum Lambda(q)mu(N-mq)` | **proved exact up to arbitrary-log endpoint/BV error** |
| Fixed `N` is averaged away | **no** |
| `m=2` is always hard | **refuted**; it closes when `N≡2 mod4` |
| `m=2` is harmless for all even `N` | **refuted**; when `4|N` it is the q=1 core at `N/2` |
| Similar hard diagnostic exists beyond `m=2` | **yes**; fixed squarefree `m_0` with `m_0^2|N` gives (G278.30) |
| Complementary divisor switching alone supplies `o(N/log N)` for all unbalanced survivors | **no** |
| A nonlocalized signed aggregate over `m` could still cancel | **open** |
| Goldbach conjecture | **OPEN** |

## Goldbach

**OPEN.** No closure is claimed.
