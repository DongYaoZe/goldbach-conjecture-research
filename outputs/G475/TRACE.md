# G475 TRACE — sequential CRT attack on the primitive M2 reciprocal face

Date: 2026-08-30
Durable child: `goldbach-g475-260830`

## T00 — task, proof base, and normalization

Task G475 asks whether the primitive `m=1` face isolated by Route201/G463 can exploit the fact that the Möbius modulus variable is much longer than each one of the two balanced prime factors after additive reciprocity.

Proof base read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route194, SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`;
- Route201, SHA-256 `d7ff913e9e1e32b2463be5e775f2eacf7ef09c2a0fd093892d054579a579f404`;
- G418, SHA-256 `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`;
- G463, SHA-256 `292a9944c5be4213ee831311fe7609eaa3dfd554ccb059368cebd0ee105fb471`.

G418 explicitly gives the balanced primitive M2 geometry

\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
P=N^{\beta/2},\qquad
H=N^{\beta-1/2},\qquad
P^2=QH,
\tag{T0.1}
\]
with distinct primes `p_1,p_2~P` and Route125 prefactor `H^{-1}`.

Route201/G463 show that the exact `m=1` divisor-projector face is the original physical packet. Additive reciprocity gives, on one separated smooth dyadic localizer,

\[
e_d(Nh\overline{p_1p_2})
=e_{p_1p_2}(-Nh\bar d)
 e\!\left(\frac{Nh}{dp_1p_2}\right).
\tag{T0.2}
\]
The second factor is smooth and is absorbed into the legal coefficient. Put

\[
A:=-Nh,
\]
so the hard one-pair sum is schematically

\[
S_{p,q}(A)=
\sum_{d\asymp Q\atop(d,pq)=1}
\mu(d)w(d)e_{pq}(A\bar d),
\qquad p,q\asymp P,\ p\ne q.
\tag{T0.3}
\]
On the primitive numerator layer `(A,pq)=1`.

The unnormalized theorem target remains a fixed positive gain over

\[
\boxed{Q^2H,}
\tag{T0.4}
\]
before restoring the `H^{-1}` Poisson factor.

No Lean/lake was run and no push was performed.

---

## T01 — exact CRT factorization

For distinct primes `p,q` and `(A d,pq)=1`, CRT gives

\[
\boxed{
e_{pq}(A\bar d)
=e_p(A\bar q\,\bar d)
 e_q(A\bar p\,\bar d).
}
\tag{T1.1}
\]
Thus the product-modulus reciprocal phase really does split into two one-prime reciprocal phases.

This is the tempting opening: `d` has physical length `Q`, while each prime modulus has only length `P`, and

\[
\frac QP
=N^{(1-\beta)/2}\to\infty.
\tag{T1.2}
\]

However the length ledger changes after one modulus is resolved.

---

## T02 — the true sequential length is `L=Q/P=P/H`

Fix a residue `b mod q`. The terms `d~Q` with `d=b (mod q)` have length

\[
\boxed{
L:=\frac Qq\asymp\frac QP=\frac PH=N^{(1-\beta)/2}.
}
\tag{T2.1}
\]
Relative to the remaining prime modulus `p~P`,

\[
L=P^{\theta+o(1)},
\qquad
\boxed{
\theta=\frac{1-\beta}{\beta}\in\left(\frac57,\frac34\right).
}
\tag{T2.2}
\]
So the quotient progression is still fairly long, but it is **shorter than the second modulus**.

If the coefficient were genuinely smooth in that quotient variable, Poisson/completion modulo the second prime would have effective dual length

\[
\boxed{
\frac PL=H.
}
\tag{T2.3}
\]
This is exactly the short dual length seen heuristically in G463.

The decisive question is whether the Möbius coefficient allows this truncation. It does not under ordinary completion.

---

## T03 — one-prime completion with the Möbius coefficient kept exact

For a prime `q`, define the complete Kloosterman sum

\[
S_q(k,B)
:=\sum_{x\bmod q}^{*}e_q(kx+B\bar x).
\tag{T3.1}
\]
The exact Fourier identity is

\[
\boxed{
e_q(B\bar d)
=\frac1q\sum_{k\bmod q}S_q(k,B)e_q(-kd).
}
\tag{T3.2}
\]
Apply this only to the `q`-factor in (T1.1), with `B=A\bar p`. Then

\[
\boxed{
S_{p,q}(A)
=\frac1q\sum_{k\bmod q}
S_q(k,A\bar p)
T_{p,q,A}(k),
}
\tag{T3.3}
\]
where

\[
T_{p,q,A}(k)
:=\sum_{d\asymp Q}
\mu(d)w(d)
 e_p(A\bar q\,\bar d)e_q(-kd).
\tag{T3.4}
\]

Because `mu(d)w(d)` is not smooth, there is no Fourier-derivative argument truncating `k` to `|k|\ll H`. The exact family has all

\[
\boxed{q\asymp P}
\]
frequencies.

Equivalently, splitting `d=b+qn`, the coefficient becomes

\[
\mu(b+qn)w(b+qn),
\qquad n\text{ of length }L=P/H,
\tag{T3.5}
\]
and this arithmetic sequence has no legal smooth dual cutoff.

Uniform Davenport cancellation of `mu(d)e(alpha d)` does not repair this: detecting the residue `d=b mod q` by additive characters loses the factor `q`, and with `q=Q^{\beta}>Q^{1/2}` the resulting bound is weaker than the trivial progression length. Thus the fact `Q>q` is not by itself a usable Möbius-BV statement.

---

## T04 — completing the second prime exactly restores full product-modulus completion

Apply the same identity to the remaining `p` reciprocal phase:

\[
e_p(A\bar q\,\bar d)
=\frac1p\sum_{j\bmod p}
S_p(j,A\bar q)e_p(-jd).
\tag{T4.1}
\]
Then

\[
\boxed{
S_{p,q}(A)
=\frac1{pq}
\sum_{j\bmod p}\sum_{k\bmod q}
S_p(j,A\bar q)S_q(k,A\bar p)
F_{j,k},
}
\tag{T4.2}
\]
with

\[
F_{j,k}
:=\sum_{d\asymp Q}\mu(d)w(d)e_p(-jd)e_q(-kd).
\tag{T4.3}
\]

The pair `(j,k)` is in CRT bijection with one frequency `r mod pq`, and the Kloosterman sums factor compatibly. Therefore (T4.2) is **exactly**

\[
\boxed{
S_{p,q}(A)
=\frac1{pq}\sum_{r\bmod pq}
S_{pq}(r,A)\widehat f(r),
}
\tag{T4.4}
\]
where

\[
\widehat f(r)=\sum_{d\asymp Q}\mu(d)w(d)e_{pq}(-rd).
\]

Thus sequential completion carried through both primes is a tensor factorization of the full product-modulus completion in G463. It has exactly

\[
P\times P=P^2
\]
dual cells, not `P H` or `H^2`.

`outputs/G475/checker.py` verified the CRT identity, the one-stage formula, the two-stage formula, and equality with direct product-modulus completion in 1,544 finite cases.

---

## T05 — zero/principal frequencies are harmless

This point is favorable and should not be hidden inside the no-go statement.

Since `(B,q)=1`,

\[
S_q(0,B)=-1.
\tag{T5.1}
\]

### One-stage zero mode

From (T3.3), `k=0` contributes, for fixed `(p,q,h)`, at most

\[
\frac Qq\ll\frac QP.
\tag{T5.2}
\]
Restoring the two prime families using

\[
\sum_{p\asymp P}(\log p)\ll P
\]
and the `H` frequencies gives

\[
\boxed{
\mathcal Z_1\ll QPH\,N^{o(1)}.
}
\tag{T5.3}
\]
Compared with the target `Q^2H`, this saves

\[
\boxed{
\frac PQ=N^{-(1-\beta)/2},
}
\tag{T5.4}
\]
whose worst exponent margin on the M2 strip is `5/24`.

### Double zero after tensor completion

The `(j,k)=(0,0)` cell has size `Q/(pq)` per prime pair. Full family restoration gives

\[
\boxed{
\mathcal Z_{00}\ll QH\,N^{o(1)},
}
\tag{T5.5}
\]
a factor `Q=N^{1/2}` below the target.

### Exactly one zero after tensor completion

If, say, `j=0` and `k\ne0`, use `|S_q(k,B)|\ll q^{1/2}` and the trivial `|F_{0,k}|\ll QN^{o(1)}`. Per prime pair this is

\[
\ll \frac Q{\sqrt P}N^{o(1)}.
\]
After restoring both prime families and `h`,

\[
\boxed{
\mathcal Z_{10}+\mathcal Z_{01}
\ll QP^{3/2}H\,N^{o(1)}.
}
\tag{T5.6}
\]
Relative to `Q^2H`, the saving exponent is

\[
\boxed{
\frac12-\frac{3\beta}{4}\ge\frac1{16}.
}
\tag{T5.7}
\]

Therefore **every zero/principal-frequency sector is fixed-power negligible**. The obstruction is entirely in the nonzero/nonzero tensor.

---

## T06 — the full nonzero tensor is worse than the original trivial estimate

Because `Q<pq=P^2`, each residue modulo `pq` meets the `d` support at most `O(1)` times. Parseval gives

\[
\sum_{j,k}|F_{j,k}|^2
\ll pq\,Q\,N^{o(1)}.
\tag{T6.1}
\]
The complete Kloosterman tensor has `ell^2` mass of order `(pq)^2` at fixed powers. Hence Cauchy in (T4.2) gives

\[
\boxed{
S_{p,q}^{**}(A)
\ll P\sqrt Q\,N^{o(1)}.
}
\tag{T6.2}
\]

Restoring `p,q,h` gives

\[
\boxed{
\mathcal B^{**}_{\rm seq/full}
\ll P^3\sqrt Q\,H\,N^{o(1)}.
}
\tag{T6.3}
\]
Against `Q^2H`, the deficit is exactly

\[
\boxed{
\frac{P^3\sqrt Q}{Q^2}=H^{3/2}.
}
\tag{T6.4}
\]
Thus the standard complete-Kloosterman/Parseval route misses by

\[
N^{\frac32(\beta-1/2)},
\]
i.e. exponent `3/28` at `beta=4/7` up to `1/8` at `beta=7/12`.

This is even worse than the original uncompleted trivial family, which misses the target only by a factor `H`.

So **ordinary sequential completion does not exploit `Q>P`**. If it is completed all the way, it exactly returns G463's full Möbius Fourier obstruction.

---

## T07 — a genuine sequential opportunity before the second completion

Do not Fourier-complete the second prime. Instead group by residues modulo `q` directly in (T1.1):

\[
S_{p,q}(A)
=\sum_{b\bmod q}^{*}
 e_q(A\bar p\,\bar b)R_b,
\tag{T7.1}
\]
where

\[
\boxed{
R_b
:=\sum_{d\asymp Q\atop d\equiv b\ (q)}
\mu(d)w(d)e_p(A\bar q\,\bar d).
}
\tag{T7.2}
\]
Each `R_b` has physical length `L=Q/q=P/H`.

Cauchy gives

\[
\boxed{
|S_{p,q}(A)|^2
\le q\,\mathcal V_{p,q,A},
\qquad
\mathcal V_{p,q,A}:=\sum_{b\bmod q}|R_b|^2.
}
\tag{T7.3}
\]
The absolute/trivial energy is

\[
\mathcal V_{p,q,A}\ll QL\,N^{o(1)},
\tag{T7.4}
\]
which reproduces the trivial `|S|\ll Q`.

But the diagonal inside the exact energy is only `Q N^{o(1)}`. Thus a diagonal-sized second-moment theorem

\[
\boxed{
\mathcal V_{p,q,A}\ll QN^{o(1)}
}
\tag{T7.5}
\]
would give

\[
|S_{p,q}(A)|\ll\sqrt{PQ}\,N^{o(1)}
=\frac Q{\sqrt L}N^{o(1)}.
\tag{T7.6}
\]

After complete `p,q,h` restoration, the ratio to `Q^2H` would be

\[
\boxed{
H\sqrt{\frac PQ}
=\frac H{\sqrt L}
=N^{(5\beta-3)/4}.
}
\tag{T7.7}
\]
Since the entire M2 strip lies below `beta=3/5`, this is a fixed saving:

\[
\boxed{
\frac{3-5\beta}{4}
\in\left(\frac1{48},\frac1{28}\right).
}
\tag{T7.8}
\]

This is the substantive positive output of G475: **the sequential CRT geometry exposes a strictly sufficient second-moment theorem with an automatic fixed-power reserve on the whole M2 strip.**

It is not supplied by ordinary completion.

---

## T08 — exact off-diagonal anatomy of the required energy

Expand (T7.3). Write

\[
d_2=d_1+qr,
\qquad |r|\ll L.
\]
The `p`-phase difference simplifies exactly:

\[
A\bar q\left(\bar d-\overline{d+qr}\right)
\equiv
A r\,\overline{d(d+qr)}\pmod p.
\tag{T8.1}
\]
Therefore, apart from the legal smooth localizer/reciprocity perturbation,

\[
\boxed{
\mathcal V_{p,q,A}
=
\sum_{|r|\ll L}
\sum_{d\asymp Q}
\mu(d)\mu(d+qr)
W_{r}(d)
 e_p\!\left(A r\overline{d(d+qr)}\right).
}
\tag{T8.2}
\]

The `r=0` term is the desired diagonal `\asymp Q` scale. The needed theorem (T7.5) says that the complete `r\ne0` family cancels down to at most diagonal size.

This is **not** an ordinary one-Möbius Kloosterman sum. It is a shifted two-Möbius correlation with a rational reciprocal phase and a shift `qr` whose prime factor `q` is itself of size `P`.

The checker verified the exact progression-energy expansion and phase simplification in 1,956 finite off-diagonal terms.

---

## T09 — affine-progression form and current theorem mismatch

Writing `d=b+qn`, the one-residue coefficient is

\[
R_b
=\sum_{n\asymp L}
\mu(b+qn)\widetilde W(n)
 e_p\!\left(
A\bar q^{\,2}\overline{n+b\bar q}
\right),
\tag{T9.1}
\]
up to removal of the at-most-one nonunit point modulo `p`.

This makes the missing input especially clear:

- the trace/rational phase is a perfectly natural bounded-conductor one-prime object;
- the interval length is favorable, `L=P^{5/7+o(1)}` to `P^{3/4+o(1)}`;
- but the arithmetic coefficient is **`mu(b+qn)` with `q~p`**, not `mu(n)`.

A literature check found Korolev--Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, Pacific J. Math. 304 (2020), 505--522 (arXiv:1804.01337), which gives nontrivial bounds for consecutive-interval sums `mu(n)K(n)` for bounded-conductor prime-modulus trace functions once the length is at least `p^{1/2+epsilon}`. That theorem does not include a growing-step affine Möbius coefficient `mu(b+qn)` with `q~p`; the reported threshold-level saving is logarithmic rather than the fixed power `H` that naive facewise restoration would require.

Detecting `b+qn` by additive or character orthogonality reintroduces the second prime modulus and returns to the full product-modulus Fourier family. Thus no audited current theorem closes (T7.5).

This literature comparison is only a theorem-interface check; G475 does not import it into any proved estimate.

---

## T10 — sharp verdict

### Proved here

1. CRT splitting (T1.1): **proved_lemma**.
2. Exact one-prime completion (T3.3): **proved_lemma / finite_checked**.
3. Full sequential completion equals product-modulus completion exactly (T4.4): **proved_lemma / finite_checked**.
4. All zero/principal frequency sectors are fixed-power negligible after complete family restoration: **proved_lemma**.
5. Standard nonzero/nonzero complete-Kloosterman + Parseval loses `H^{3/2}`: **proved exponent ledger**.
6. Sequential progression energy (T7.3) and its shifted two-Möbius rational-phase expansion (T8.2): **proved_lemma / finite_checked**.
7. Diagonal-sized energy (T7.5), if available, would delete this primitive M2 face with worst fixed margin `N^{-1/48}`: **conditional proved consequence**.

### Not proved

- (T7.5), or a sufficiently strong aggregate version of it;
- a current literature theorem for the affine Möbius progression (T9.1);
- M2 deletion, H5 deletion, or Goldbach.

## Bottom line

The raw slogan “`d` is longer than each prime modulus” is **not enough**: after one residue decomposition the remaining physical length is `L=P/H<P`, and a second ordinary completion restores the full `P^2` Möbius Fourier family exactly.

But stopping before that second completion exposes a genuinely different and quantitatively favorable theorem target: diagonal-sized dispersion of the `q`-progression sums (T7.2). Because `H<sqrt(L)` throughout `4/7<beta<7/12`, such a theorem has fixed room to close the primitive M2 face. The obstruction has therefore moved from full product-modulus completion to an explicit averaged shifted two-Möbius/rational-reciprocal energy.

**Goldbach remains OPEN.**
