# G754 PROVISIONAL — strict-blind replay of the signed epsilon-squared Kloosterman-shell normal form

Date: 2026-09-01 (+08:00)

## Blind status

This provisional was derived without reading `outputs/G742/**` and without reading Route376 or any Route376-derived synthesis. It uses only the pre-Route376 hostile-certified M2 ancestry, in particular Routes194/201/204/206/371 and frozen G462/G478/G490/G679/G718/G740, plus the cached primary source Blomer–Pascadi arXiv:2607.24311. The result is frozen before any comparison.

## Verdict before unblinding

\[
\boxed{\textbf{PASS on the exact epsilon}^2\textbf{ shell; NO current fixed-modulus closure after full Fourier-width restoration.}}
\]

Dualizing one physical prime in the original near-primitive primitive-Gauss M2 tensor, before h-Poisson and before any positive norm, converts the single Gauss factor into the square of the normalized primitive root number. Primitive-character orthogonality then gives an exact divisor shell of complete classical Kloosterman sums.

The shell is not unsigned. If the primitive conductor is squarefree `r=dt`, the primitive projector contributes `mu(t)` while the physical M2 coefficient contributes `mu(r)`. Their product is

\[
\mu(r)\mu(t)=\mu(d),
\]

so the physical conductor Möbius sign is transferred exactly to the Kloosterman modulus `d`. The inducing lift `s` keeps its hostile-certified coefficient `1/phi(s)` and the mask `(h,s)=1`; no old lift Möbius sign reappears.

The transformed formula is exact, but the new complete sums do not by themselves create a usable theorem interface. The dual variable attached to the physical prime is a complete unit-frequency variable modulo `r`, of full width `~r`. The top shell `d=r` therefore contains a full-modulus Fourier vector. On the prime-conductor benchmark its Parseval energy is genuinely full-width. The current Blomer–Pascadi fixed-modulus bilinear Kloosterman theorem is nontrivial for short/critical interval variables but becomes weaker than the trivial/Fourier bound when one variable has restored width `M=c`; even optimistically granting the reciprocal-prime coordinate an interval length `c^beta`, the theorem's general factor contains the positive power `c^{(3 beta-1)/16}`. Their Pólya–Vinogradov complement is also non-saving at `M=c`, because it contains `M^{1/2}/c^{1/4}=c^{1/4}`. Blocking the full Fourier variable into critical-size pieces costs at least the square root of the number of blocks, `c^{(1-beta)/2}`, which is much larger than the available fixed-modulus saving on `4/7<beta<7/12`.

Hence the epsilon-squared transform is a genuine exact coordinate improvement, but current audited fixed-modulus Kloosterman bounds do not survive restoration of all Fourier frequencies. Any use of a short artificial dual-frequency window without paying for the complementary blocks would be nonphysical.

M2 remains OPEN. Binary Goldbach remains OPEN.

---

## 1. Exact starting packet with the corrected lift mask

Use the hostile-certified M2 geometry

\[
Q=N^{1/2},\qquad \frac47<\beta<\frac7{12},\qquad H=Q^{2\beta-1},\qquad P_1\asymp P_2\asymp P=Q^\beta,
\]
so
\[
P_1P_2\asymp P^2=QH.
\]

Write the physical squarefree modulus as
\[
q=rs,
\]
where `r` is the primitive conductor and `s` the inducing lift. Route194/206 gives the exact small-lift tensor

\[
\mathfrak G
=
\sum_{r}^{sf}\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}P_{1,\chi}P_{2,\chi}
\sum_s\frac{W_r(s)\chi(s)}{\phi(s)}H_\chi^{(s)},
\tag{1.1}
\]
with
\[
H_\chi^{(s)}=\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)},
\qquad
P_{i,\chi}=\sum_{p_i\asymp P_i}b_i(p_i)\chi(p_i).
\tag{1.2}
\]
The exact lift mask `(h,s)=1` is retained. The apparent lift sign `mu(s)` was already cancelled by induced Gauss factorization; it must not be restored.

The computation below is termwise in fixed legal `r,s,h,p_1,p_2`, with the inherited localizers suppressed only typographically.

---

## 2. Dualize exactly one physical prime

For a primitive character `chi mod r` and `(p,r)=1`,

\[
\sum_{a\bmod r}\overline{\chi(a)}e_r(ap)=\chi(p)\tau_r(\overline\chi).
\tag{2.1}
\]
Hence
\[
\chi(p)=\frac1{\tau_r(\overline\chi)}
\sum_{a\bmod r}^{*}\overline{\chi(a)}e_r(ap).
\tag{2.2}
\]
For primitive `chi`,
\[
\tau_r(\chi)\tau_r(\overline\chi)=\chi(-1)r.
\tag{2.3}
\]
Writing
\[
\varepsilon_\chi:=\tau_r(\chi)/\sqrt r,
\]
one obtains the exact ratio
\[
\boxed{
\frac{\tau_r(\chi)}{\tau_r(\overline\chi)}
=\chi(-1)\varepsilon_\chi^2.
}
\tag{2.4}
\]
Thus dualizing `p_1` in (1.1) changes the character factor for fixed `a,h,p_2,s` into
\[
\varepsilon_\chi^2\chi(-sp_2)\overline{\chi(aNh)}.
\tag{2.5}
\]
This is the exact source of the epsilon-squared phase. No Cauchy or positivity has been used.

Define the exact prime Fourier transform
\[
\widehat P_{1,r}(a):=\sum_{p_1\asymp P_1}b_1(p_1)e_r(ap_1),
\qquad a\in(\mathbb Z/r\mathbb Z)^\times.
\tag{2.6}
\]
The dualized packet is therefore
\[
\sum_{r,s}\frac{\mu(r)W_r(s)}{\phi(s)}
\sum_{a\bmod r}^{*}\widehat P_{1,r}(a)
\sum_{h\asymp H\atop(h,s)=1}a_h
\sum_{p_2\asymp P_2}b_2(p_2)
\mathcal K_r^{(2)}(-sp_2,aNh),
\tag{2.7}
\]
where
\[
\mathcal K_r^{(2)}(A,B)
:=\frac1{\phi(r)}\sum_{\chi\bmod r}^{*}
\varepsilon_\chi^2\chi(A)\overline{\chi(B)}.
\tag{2.8}
\]

---

## 3. Exact primitive epsilon-squared projector

Let `r` be squarefree and `(AB,r)=1`. Put `c=B\bar A`. Expanding both Gauss sums gives
\[
\sum_{\chi\bmod r}^{*}\tau_r(\chi)^2\chi(A)\overline{\chi(B)}
=
\sum_{x,y\bmod r}^{*}e_r(x+y)
\sum_{\chi\bmod r}^{*}\chi(xyA\bar B).
\tag{3.1}
\]
Primitive orthogonality is
\[
\sum_{\chi\bmod r}^{*}\chi(z)
=
\sum_{d\mid r}\mu(r/d)\phi(d)1_{z\equiv1\pmod d}.
\tag{3.2}
\]
Write
\[
r=dt.
\]
The congruence in the `d`-term is
\[
y\equiv c\bar x\pmod d.
\]
By CRT, the `d`-coordinates give
\[
S(\bar t,c\bar t;d)=S(1,c\bar t^2;d),
\]
while the two unrestricted unit sums modulo `t` contribute
\[
c_t(1)^2=\mu(t)^2=1.
\]
Therefore
\[
\boxed{
\sum_{\chi\bmod r}^{*}\tau_r(\chi)^2\chi(A)\overline{\chi(B)}
=
\sum_{dt=r}\mu(t)\phi(d)
S\!\left(1,B\bar A\bar t^2;d\right).
}
\tag{3.3}
\]
Dividing by `r phi(r)` gives
\[
\boxed{
\mathcal K_r^{(2)}(A,B)
=
\frac1r\sum_{dt=r}\frac{\mu(t)}{\phi(t)}
S\!\left(1,B\bar A\bar t^2;d\right).
}
\tag{3.4}
\]
This is the exact complete Kloosterman divisor shell.

For the physical values `A=-sp_2`, `B=aNh`,
\[
B\bar A\bar t^2
\equiv
-aNh\,\overline{s p_2 t^2}\pmod d.
\tag{3.5}
\]

---

## 4. Exact transformed M2 shell and the physical sign

Insert (3.4) into (2.7). Since `r=dt` is squarefree,
\[
\mu(r)\mu(t)=\mu(d).
\tag{4.1}
\]
Hence the transformed fixed-small-lift packet is
\[
\boxed{
\begin{aligned}
\mathfrak G
={}&
\sum_{r,s}^{sf}\frac{W_r(s)}{r\phi(s)}
\sum_{dt=r}\frac{\mu(d)}{\phi(t)}
\sum_{a\bmod r}^{*}\widehat P_{1,r}(a)\\
&\times
\sum_{h\asymp H\atop(h,s)=1}a_h
\sum_{p_2\asymp P_2}b_2(p_2)
S\!\left(1,-aNh\overline{s p_2 t^2};d\right).
\end{aligned}
}
\tag{4.2}
\]
All inverses are modulo `d` in the shell term.

Thus:

1. epsilon-squared **does** produce a complete Kloosterman divisor shell;
2. the physical conductor sign does not vanish: it becomes `mu(d)`, the Möbius sign of the Kloosterman modulus;
3. the complementary projector divisor has positive weight `1/phi(t)` after the sign transfer;
4. the hostile-certified inducing-lift mask `(h,s)=1` remains exactly in place;
5. the old lift Möbius sign is not resurrected.

The top shell `t=1,d=r` is
\[
\boxed{
\frac{\mu(r)}{r\phi(s)}
\sum_{a\bmod r}^{*}\widehat P_{1,r}(a)
\sum_{h,(h,s)=1}\sum_{p_2}
 a_hb_2(p_2)
S\!\left(1,-aNh\overline{s p_2};r\right).
}
\tag{4.3}
\]
This is a genuine complete Kloosterman coordinate, but it already exhibits the full Fourier-width issue.

---

## 5. The dual prime frequency has full width

The exact dualization in (2.2) runs over every unit residue `a mod r`. There is no theorem-legal truncation to `|a|\ll r/P` in the exact character identity.

On the prime-conductor benchmark `r` prime, Parseval gives
\[
\sum_{a\bmod r}|\widehat P_{1,r}(a)|^2
=r\sum_{p_1}|b_1(p_1)|^2.
\tag{5.1}
\]
Removing the single nonunit frequency `a=0` gives
\[
\boxed{
\sum_{a\bmod r}^{*}|\widehat P_{1,r}(a)|^2
=r\sum_{p_1}|b_1(p_1)|^2-\left|\sum_{p_1}b_1(p_1)\right|^2.
}
\tag{5.2}
\]
Since `P_1<r`, the first term has the full `r` factor and the second is lower order for ordinary normalized prime weights. Thus the complete unit-frequency family carries real energy; it is not an artifact removable by discarding most `a`.

In the top shell, because `h` is a unit modulo the clean primitive conductor, the first Kloosterman argument may be written schematically as the full-width residue
\[
m=ah\pmod r.
\]
For fixed `h`, multiplication by `h` permutes the unit residues, so the `m` variable is still full width `M\asymp r`.

The remaining reciprocal-prime argument is also spread throughout the residue system. Even if one grants optimistically that it behaves like an interval variable of length `P=r^\beta`, the restored full first variable is fatal for the current fixed-modulus theorems below.

---

## 6. Primary-source fixed-modulus audit

Primary source read directly: Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, cached source archive SHA-256

`8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`.

Their general fixed-modulus theorem bounds
\[
\sum_{m\in I,n\in J}\alpha_m\beta_n S(am,n;c)
\ll \|\alpha\|\|\beta\|c^{1+o(1)}H(M,N,c)
\tag{6.1}
\]
for intervals of lengths `M,N<=c`, with
\[
H(M,N,c)\supset
\frac{M^{1/8}((c+MN)(c+N^2))^{1/16}}{c^{1/4}}
\min(c/M,c^{1/2})^{1/16}.
\tag{6.2}
\]
Set, optimistically,
\[
M=c,\qquad N=c^\beta,
\qquad \frac47<\beta<\frac7{12}.
\]
Then (6.2) is
\[
\boxed{c^{(3\beta-1)/16}},
\tag{6.3}
\]
a positive power because `beta>1/3`. Thus the theorem is worse than its `c^{1+o(1)}` trivial/Fourier scale once one variable has the restored full width.

The same paper's arbitrary-modulus Pólya–Vinogradov-type complement gives
\[
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{(MN)^{1/2}}{c^{3/4}}
+\frac{N^{1/2}}{c^{1/2}}
+\frac{M^{1/2}}{c^{1/4}}
\right).
\tag{6.4}
\]
At `M=c`, the last term is
\[
c^{1/4},
\]
so this complement is also non-saving.

Their balanced theorem is powerful when both variables are short; for `M=N=L` it is nontrivial in
\[
c^{13/28+\epsilon}<L<c^{7/12-\epsilon},
\]
which contains the physical prime scale `P=c^beta` on compact M2 strips. But the exact G754 coordinate does not have only one such short Fourier block; it has all `c/P` blocks across the complete `a`-range. Even under the optimistic fiction that every block were a legal balanced theorem input, summing blocks by Cauchy costs
\[
(c/P)^{1/2}=c^{(1-\beta)/2}.
\tag{6.5}
\]
The balanced theorem's saving exponent throughout the M2 interval is only of order at most a few hundredths and tends to zero at its upper endpoint, whereas
\[
\frac{1-\beta}{2}\ge\frac5{24}>0.2.
\]
Therefore blockwise restoration overwhelms the fixed-modulus gain by a large fixed power.

This is a source-facing no-attachment result, not a theorem that the transformed physical sum is large.

---

## 7. What the transform does and does not achieve

The transform achieves three real structural improvements:

- it exposes an exact complete Kloosterman kernel without squaring the entire M2 tensor by Cauchy;
- it transfers the physical `mu(r)` to the shell modulus `mu(d)` rather than erasing it;
- it keeps the fixed adversarial target and the exact lift mask before positivity.

But the price is exact and unavoidable:

- one physical prime is replaced by a **complete** additive Fourier vector modulo the primitive conductor;
- the top shell therefore contains a full-width Kloosterman variable;
- lower shells still inherit the complete parent-frequency array and the complementary divisor restoration `t=r/d`;
- current fixed-modulus bilinear theorems gain only when their variable lengths are genuinely shorter than the modulus in the required ranges.

Hence a legal successor theorem would have to exploit the complete Fourier vector coherently across all frequency blocks and divisor shells, instead of applying a positive bound to each block separately.

A suitable new target is a matrix/vector-valued fixed-conductor inequality for (4.2) that keeps the exact Fourier coefficients `widehat P_1(a)`, the `mu(d)/phi(t)` shell interference, the `h` and reciprocal-prime variables, and the small-lift masks jointly, and gains at least one fixed negative logarithm beyond the M2 critical normalization. No current audited theorem read here states such an estimate.

---

## 8. Finite diagnostics

`outputs/G754/CHECKER.py` checks two exact ingredients on odd squarefree moduli `5,7,15,21,35`:

1. the one-prime dualization identity and `tau(chi)/tau(bar chi)=chi(-1)epsilon_chi^2`;
2. the normalized primitive epsilon-squared projector (3.4).

It checks 1322 finite cases. Maximum numerical errors are below `2e-14`, and the final output is `FINITE_DIAGNOSTICS_PASS`.

These finite computations are diagnostic only. The identities above are proved algebraically.

---

## 9. Provisional claim ledger

| Claim | Strict-blind G754 status |
|---|---|
| exact corrected lift packet retained | hostile-certified input |
| dualizing one physical prime produces `chi(-1) epsilon_chi^2` | proved exact identity |
| primitive epsilon-squared projector is a complete Kloosterman divisor shell | proved exact lemma |
| shell coefficient before physical sign is `mu(t)/phi(t)` | proved exact lemma |
| physical `mu(r)` becomes shell `mu(d)` | proved exact sign ledger |
| `(h,s)=1` survives | exact inherited mask |
| old lift `mu(s)` reappears | NO |
| top shell is complete Kloosterman modulo `r` | proved exact consequence |
| dual prime Fourier vector may be truncated to short width for free | NO |
| prime-conductor unit-frequency Parseval energy is full width | proved exact identity |
| Blomer–Pascadi 2026 general theorem saves at `M=c,N=c^beta` | NO |
| Blomer–Pascadi Pólya–Vinogradov complement saves at `M=c` | NO |
| blockwise application survives restoration of all Fourier blocks | NO by exponent ledger |
| a coherent all-frequency/all-shell theorem is known | not found / OPEN |
| whole M2 deletion | NO |
| binary Goldbach | OPEN |

## Blind bottom line

Before any comparison with G742/Route376, the independent replay gives

\[
\boxed{
\text{one-prime dualization}\;\Longrightarrow\;\varepsilon_\chi^2
\;\Longrightarrow\;
\sum_{dt=r}\frac{\mu(d)}{r\phi(t)\phi(s)}S(1,\cdots;d),
}
\]
with the exact full additive Fourier vector over units modulo `r` and the hostile-certified lift mask still present.

The Kloosterman shell is real and exact. The apparent route to current fixed-modulus Kloosterman technology fails when the complete Fourier width is restored. The next theorem would have to be coherent in the entire Fourier vector and divisor shell, not a short-block theorem applied after positivity.

**M2 remains OPEN. Binary Goldbach remains OPEN.**
