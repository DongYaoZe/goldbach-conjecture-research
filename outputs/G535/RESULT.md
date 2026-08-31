# G535 RESULT — blind duplicate PASS for nonprimitive-lift proper-projector reassembly

Date: 2026-08-31  
Durable child: `goldbach-g535-260831`  
Logical session: `s_b1147e762235ab069dc386e3`

## Verdict

**BLIND DUPLICATE PASS, with one scope clarification. Goldbach remains OPEN.**

G535 independently reconstructed the conductor-lift reassembly **before** reading G517, Route225, Route227, or any G517-derived synthesis. The independent derivation was frozen read-only in `PROVISIONAL.md` with SHA-256

```text
45094C054A4BDC86828BE041970C85C4B7E63F1CF94B0C792B770CB7D176FD2C
```

Only after that freeze was the blindness fence lifted. The later comparison shows that G517's main exact theorem is correct.

For a squarefree physical modulus `q`, write an exact conductor lift as
\[
q=rs,
\]
where `r` is the primitive conductor and `s` the lift. On the retained coprime physical support, define
\[
\mathcal K_{q,s}(A,B)
:=
\frac{\mu(q)}{\phi(q)}
\sum_{\substack{\chi\bmod q\\\operatorname{cond}(\chi)=q/s}}
\tau_q(\chi)\chi(A)\overline{\chi(B)}.
\tag{1}
\]

The exact induced-Gauss identity and primitive-character projector give
\[
\boxed{
\mathcal K_{q,s}(A,B)
=
\sum_{\substack{n\mid q\\s\mid n}}
\frac{\mu(q/n)\mu(n/s)}{\phi(n)}
 e_{q/n}\!\left(B\overline{nA}\right).
}
\tag{2}
\]

Summing **all** lifts gives
\[
\boxed{
\sum_{s\mid q}\mathcal K_{q,s}(A,B)
=\mu(q)e_q(B\bar A),
}
\tag{3}
\]
so the full conductor decomposition followed by full linear reassembly is simply the original signed physical reciprocal kernel.

For the primitive lift `s=1`, (2) is the primitive divisor projector. Therefore
\[
\boxed{
\sum_{\substack{s\mid q\\s>1}}
\mathcal K_{q,s}(A,B)
=
-
\sum_{\substack{n\mid q\\n>1}}
\frac{\mu(q/n)\mu(n)}{\phi(n)}
 e_{q/n}\!\left(B\overline{nA}\right).
}
\tag{4}
\]

Thus:

1. **All nonprimitive lifts `s>1` are exactly the negative proper primitive-projector correction.**
2. **The nonprimitive `s>1` aggregate contains no `m=1` / physical face.**
3. **The full all-lift reassembly does not annihilate the physical face:** primitive plus nonprimitive lifts reduce exactly to that `m=1` physical kernel, by (3).

This third sentence is the necessary wording clarification. G517/Route225 say that the `m=1` physical face “cancels exactly from the nonprimitive target”; that statement is correct. It must not be broadened into “the `m=1` face cancels from the complete conductor reassembly.”

---

## 1. Exact induced-character algebra

For squarefree `q=rs`, `(r,s)=1`, and a character modulo `q` induced from primitive `chi^* mod r`, the Gauss sum obeys
\[
\tau_q(\chi)
=\mu(s)\chi^*(s)\tau_r(\chi^*).
\tag{5}
\]
Since
\[
\mu(q)=\mu(r)\mu(s),
\qquad
\phi(q)=\phi(r)\phi(s),
\]
(1) becomes
\[
\mathcal K_{q,s}(A,B)
=
\frac{\mu(r)}{\phi(s)}
\frac1{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(sA)\overline{\chi^*(B)}.
\tag{6}
\]

For squarefree primitive conductor `r`, the exact primitive Gauss projector is
\[
\frac1{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(X)\overline{\chi^*(Y)}
=
\sum_{m\mid r}\frac1{\phi(m)}
 e_{r/m}\!\left(Y\overline{mX}\right).
\tag{7}
\]
Putting `X=sA`, `Y=B`, then writing `n=sm`, gives (2).

No Cauchy, positivity argument, or analytic estimate enters this derivation. It is a pointwise finite identity at one fixed physical `q` and fixed adversarial target.

---

## 2. Full Möbius reassembly

Sum (2) over every `s|q`:
\[
\sum_{s\mid q}\mathcal K_{q,s}
=
\sum_{n\mid q}
\frac{\mu(q/n)}{\phi(n)}
\left(\sum_{s\mid n}\mu(n/s)\right)
 e_{q/n}(B\overline{nA}).
\tag{8}
\]
The inner sum is
\[
(1*\mu)(n)=1_{n=1}.
\]
Hence all proper divisor-projector faces cancel in the complete conductor sum and only the physical face remains, proving (3).

This is the exact “no free lunch” statement: conductor decomposition and exact cross-lift reassembly are inverse coordinate changes.

---

## 3. Nonprimitive aggregate and the `m=1` wording

The primitive `s=1` projector is
\[
\mathcal K_{q,1}
=
\sum_{n\mid q}
\frac{\mu(q/n)\mu(n)}{\phi(n)}
 e_{q/n}(B\overline{nA}).
\tag{9}
\]
Its `n=1` term equals
\[
\mu(q)e_q(B\bar A),
\]
the original physical M2 kernel. Subtracting (9) from (3) proves (4).

Consequently the following two statements are simultaneously true:

\[
\boxed{
\text{nonprimitive }s>1\text{ target has no }m=1\text{ face},
}
\tag{10}
\]
while
\[
\boxed{
\text{complete all-lift reassembly equals the physical }m=1\text{ face}.
}
\tag{11}
\]

This distinction is essential when passing between “delete the nonprimitive family” and “delete the whole M2 packet.” G517 and Route225 use (10), not a claim contradicting (11).

---

## 4. Truncated lift divisor transform

For a hard lift cutoff `S>=1`, summing the lifts `s|q`, `s<=S`, gives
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
\tag{12}
\]
where
\[
\boxed{
\kappa_S(n)
:=
\sum_{\substack{s\mid n\\s\le S}}
\mu(n/s).
}
\tag{13}
\]

Properties:

- `kappa_S(1)=1` for every `S>=1`;
- if `1<n<=S`, then every divisor of `n` is included and
  \[
  \kappa_S(n)=0;
  \tag{14}
  \]
- for `n>1`,
  \[
  \kappa_S(n)
  =-
  \sum_{\substack{s\mid n\\s>S}}
  \mu(n/s).
  \tag{15}
  \]

Thus the full truncated reassembly cancels every proper face whose divisor size is already at most `S`; the residual projector transform is supported on larger divisor faces.

For the **nonprimitive-only** truncated family `1<s<=Y`, G517 uses the equivalent selector
\[
M_Y(m):=\sum_{d\mid m,d\le Y}\mu(d),
\qquad
\Lambda_Y(m):=1-M_Y(m),
\tag{16}
\]
and obtains
\[
\boxed{
\mathcal L_{1<s\le Y}
=-\mu(q)
\sum_{\substack{m\mid q\\m>1}}
\frac{\Lambda_Y(m)}{\phi(m)}
 e_{q/m}(B\overline{mA}).
}
\tag{17}
\]
The two formulas are the same divisor transform after separating the primitive `s=1` term.

Important guardrail: these coefficients are not a monotone damping mechanism. As the cutoff crosses divisors of a fixed `m`, a face can disappear and temporarily reappear before the full divisor lattice has been assembled. Hence one may use the exact whole residual transform, but not infer facewise monotone smallness from increasing `Y`.

---

## 5. Conductor-one / principal lift

The extreme lift `s=q`, conductor `r=1`, is the principal character modulo `q` induced from the trivial primitive character modulo `1`. Formula (6) gives
\[
\boxed{
\mathcal K_{q,q}(A,B)=\frac1{\phi(q)}.
}
\tag{18}
\]
Although analytically small facewise, it is algebraically essential: it completes the finite Möbius inversion and cancels the deepest proper projector face. Dropping the conductor-one component before linear reassembly destroys the exact identity.

This is one reason the zero/principal component must be kept until the finite reassembly has been performed.

---

## 6. Fixed lift test `q=3p`, `s=3`

Let `p>3` be prime, `q=3p`, and take units `A,B mod q`. For the exact lift `s=3`, primitive conductor `r=p`, (2) has two faces and gives
\[
\boxed{
\mathcal K_{3p,3}(A,B)
=-\frac12 e_p\!\left(B\overline{3A}\right)
-rac1{2(p-1)}.
}
\tag{19}
\]

The primitive projector contains corresponding proper terms
\[
+\frac12 e_p(B\overline{3A})
\]
and
\[
+\frac1{2(p-1)},
\]
so the `s=3` lift cancels those two proper faces exactly.

Moreover
\[
\left|\mathcal K_{3p,3}(A,B)\right|
\ge
\frac12-rac1{2(p-1)},
\tag{20}
\]
which tends to `1/2`. Thus a fixed small lift is not automatically small because of its `1/phi(s)` factor.

The induced conductor-`p` character subspace has relative rank
\[
\frac{p-2}{\phi(3p)}
=
\frac{p-2}{2(p-1)}
\to\frac12.
\tag{21}
\]
So low-rank projector intuition also fails.

This is only a kernel/rank obstruction; it is not a lower bound for the complete M2 physical sum, whose phases could still cancel jointly.

---

## 7. Independent finite character check

Before unblinding, G535 directly enumerated Dirichlet characters for squarefree moduli
\[
q=15,21,35
\]
and tested coprime pairs `(A,B)`. Numerical errors were below `10^{-15}` for:

- all-lift reassembly (3);
- each individual exact lift formula (2);
- nonprimitive = negative proper projector (4);
- primitive plus nonprimitive = original physical face.

This was only a finite sign/orientation check. The infinite statement is the exact algebra above.

---

## 8. Comparison with G517 after unblinding

G517 defines, for a lift weight `omega`,
\[
\mathcal L_\omega(q;a,b)
=
\sum_{s\mid q}
\omega(s)
\frac{\mu(q/s)}{\phi(q/s)\phi(s)}
K_{q/s}(sa,b)
\tag{22}
\]
and proves
\[
\boxed{
\mathcal L_\omega(q;a,b)
=
\mu(q)
\sum_{m\mid q}
\frac{\widehat\omega(m)}{\phi(m)}
 e_{q/m}(b\overline{ma}),
}
\tag{23}
\]
with
\[
\widehat\omega(m)
=
\sum_{s\mid m}\omega(s)\mu(s).
\tag{24}
\]

For squarefree `m`, this is exactly equivalent to G535's blind formula because
\[
\mu(m/s)=\mu(m)\mu(s),
\qquad
\mu(q/m)\mu(m)=\mu(q).
\]

All specializations match:

- all lifts recover the physical kernel;
- primitive lift is the primitive projector;
- all `s>1` lifts equal minus the proper projector;
- truncated selector agrees after removing the primitive term;
- the `q=3p,s=3` formula agrees exactly.

Therefore G535 returns **PASS** on G517's structural theorem.

---

## 9. Route206 consequence and the remaining theorem

Route206 proves that, for every requested fixed logarithmic accuracy, one may choose
\[
Y=(\log N)^{B(A)}
\]
so that the lift tail `s>Y` is arbitrary-log negligible at the theorem-facing scale. Combining this with the exact all-nonprimitive identity gives
\[
\boxed{
\mathfrak G_{1<s\le Y}
=-\mathfrak C_{\rm proper}
+O_A(Q^2H(\log N)^{-A}),
}
\tag{25}
\]
where
\[
\boxed{
\begin{aligned}
\mathfrak C_{\rm proper}
:={}&
\sum_{\substack{dm\asymp Q\\m>1}}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{dm,h}(u)\\
&\qquad\qquad\times
 e_d\!\left(Nh\overline{mu}\right).
\end{aligned}
}
\tag{26}
\]

Thus the remaining nonprimitive-lift theorem is strictly narrower than the full primitive M2 theorem: its original physical `m=1` face is absent. However fixed proper quotients remain at constant strength, as (19)--(21) demonstrate.

G535 finds no analytic theorem proving
\[
\mathfrak C_{\rm proper}
\ll_A Q^2H(\log N)^{-A}.
\tag{27}
\]
Therefore the structural reassembly does **not** delete all nonprimitive lifts by itself.

Route225 correctly keeps the proper-projector estimate as one of the live M2 theorem coordinates. Route227 correctly summarizes that the `m=1` physical face is cancelled **from the nonprimitive target**, while the remaining fixed proper quotients are still critical.

---

## 10. Hostile classification

| Claim | G535 verdict |
|---|---|
| exact conductor-lift transform | **proved independently** |
| all lifts recover physical reciprocal kernel | **proved independently** |
| all `s>1` lifts = negative proper primitive projector | **PASS / proved independently** |
| nonprimitive `s>1` aggregate contains `m=1` face | **NO; coefficient is exactly zero** |
| full all-lift reassembly kills `m=1` physical face | **NO; `m=1` is exactly what survives** |
| G517's wording “m=1 cancels” is correct | **YES, when scoped to the nonprimitive target** |
| truncated lift divisor transform | **proved independently; equivalent to G517 selector** |
| fixed `q=3p,s=3` formula | **proved independently and finite-checked** |
| fixed `1/phi(s)` yields asymptotic deletion | **NO** |
| fixed-lift projector is low rank | **NO** |
| conductor-one/principal lift may be discarded before reassembly | **NO** |
| Route206 + reassembly deletes all `s>1` automatically | **NO; reduces them to proper-projector theorem** |
| proper-projector arbitrary-log estimate proved | **NO / OPEN** |
| primitive `s=1` / whole M2 solved | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

G535 blind-reproduces and confirms G517's central structural reduction:
\[
\boxed{
\text{nonprimitive conductor lifts}
=
-\text{ proper primitive-projector correction}.
}
\]
The nonprimitive target has no `m=1` physical face, but the complete all-lift reassembly is exactly the original `m=1` physical kernel. The distinction is purely one of which family is being reassembled and should be kept explicit in all parent summaries.

No phase-sensitive estimate for the proper projector is obtained. M2 remains open, and Goldbach remains open.
