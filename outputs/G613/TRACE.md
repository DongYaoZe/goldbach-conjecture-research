# G613 TRACE — direct H4 fully aligned exceptional-branch attack

Date: 2026-08-31
Durable child: `goldbach-g613-260831`
Logical session: `s_977fdc5b08c1f2d33f03b582`

## T00 — protocol and binding

Read `tasks/G613.md` and `tasks/G613_PROMPT.txt` first. The task requires a fixed adversarial even target, no target averaging, preservation of physical Möbius/kappa signs, direct primary-source checks for every positive theorem, writes only under `outputs/G613`, no Lean/lake, no push, and final freeze/hash/scope/secret/durable completion.

Started a fresh Local Shell MCP logical session in Goal mode and bound

`goldbach-g613-260831 -> s_977fdc5b08c1f2d33f03b582`

with the required LWS CLI. No shared synthesis file was modified.

## T01 — certified project baseline

Read:

- `00_RESEARCH_PROTOCOL.md`;
- Route219, Route226, Route232 for the H4 fixed-target/reflected and exceptional-target anatomy;
- hostile-certified Route250 ordinary ratio-Mellin principal-density deletion;
- hostile-certified Route251 completed good-branch primitive collapse;
- hostile-certified Route261 all-tau exact primitive collapse and recentering;
- Route208 for the exact fact that actual H4 `X=N^{o(1)}`.

The certified normalization used throughout is
\[
q=Bu=ga,\qquad C=gc,\qquad C-Bun=gM,\qquad (a,c)=1,
\]
and Route261 gives
\[
\mathcal P_{Bu}^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\]
Thus nonsquarefree `g=(Bu,C)` rows vanish exactly.

Route273 was read only as a **candidate target**, not as a certified input.

## T02 — primary-source checks

Directly inspected the cached current Guo v3 source (`arXiv:2608.23500`, current v3 dated 26 Aug 2026 in the source/history check), especially `sections/09_exceptional_modulus.tex`. It proves the one-conductor organization and exceptional-shift criterion
\[
q_0/(q_0,h)\le \Omega.
\]
It also gives one globally consistent possible primitive real Landau--Page conductor for the relevant calls.

Directly inspected KMT primary source files `mainthms.tex` and `multiplicative.tex`. The source states that the possible exceptional zero is real and simple and belongs to at most one real nonprincipal primitive character in the relevant window. Its Möbius corollary excludes multiples of a single exceptional conductor `q0`; this is not a principal-only centering artifact.

No withdrawn result is used positively.

## T03 — independent derivation before reading G596

Before reading `outputs/G596/*`, independently derived the fully aligned anatomy and wrote it to `PRELIM.md`. It was frozen read-only with SHA-256

`8dfe21cbb2e6b1fb5d43204c3c4a3e6a71b13b863c090365d0ea46feb5cc9735`.

The independent derivation established:

1. if `q0|c`, then `(a,q0)=1` and, for every primitive real character `chi mod q0`, including the 2-adic cases,
   \[
   \frac1{\phi(q_0)}\sum_{r\bmod q_0}^{*}
   \chi(r)\chi(c-ar)=\chi(-a);
   \]
2. for `p|q0`, with `e=v_p(q0)`, `v=v_p(C)`, `b=v_p(Bu)`, full alignment plus squarefree `g` forces
   \[
   b\in\{0,1\},\qquad b\le v-e;
   \]
3. the physical aligned outer scalar is
   \[
   \mu(u)\mu(g)g^{-i\tau}\chi(-Bu/g);
   \]
4. primes of `u` shared with `C` can be absorbed into `g`, causing the two Möbius signs to neutralize rather than oscillate;
5. actual H4 `u` length is only subpower.

No pole normalization was assumed in this blind stage.

## T04 — unblinding against G596 / Route273

Only after T03 was frozen, read `outputs/G596/RESULT.md`. Its main pole and Fourier formulas agree with the independent anatomy.

Re-derived directly from Euler products:
\[
\sum_{M\ge1}\frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
\]
If `L(beta0,chi)=0` is simple, the denominator pole is at
\[
s=\beta_0-i\tau
\]
with residue
\[
-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
\]
At `tau=0` this residue is exactly `-1`.

The outer long Möbius-character direction has
\[
\sum_{n\ge1}\frac{\mu(n)\chi(n)}{n^s}=\frac1{L(s,\chi)},
\]
so it has a pole at the same `beta0`, with nonzero residue `1/L'(beta0,chi)`.

Therefore the two raw exceptional residues at `tau=0` **multiply** to
\[
-1/L'(\beta_0,\chi),
\]
not cancel. The exceptional main cannot be declared an error by sign convention or principal centering.

## T05 — exact combined p-adic/squarefree-g classification

Let `p|q0`, and write
\[
e=v_p(q_0),\quad c_p=v_p(C),\quad b_p=v_p(B),\quad
\varepsilon_p=v_p(u)\in\{0,1\}
\]
on nonzero `mu(u)` support.

Because full alignment is
\[
q_0\mid C/(Bu,C),
\]
we need
\[
e\le c_p-v_p((Bu,C)).
\]
Since `e>=1`, this forces `b_p+epsilon_p<c_p`, hence
\[
v_p((Bu,C))=b_p+\varepsilon_p.
\]
Route261 squarefree `g` then yields the exact local criterion
\[
\boxed{
 b_p+\varepsilon_p\le1,
 \qquad
 b_p+\varepsilon_p\le c_p-e.
}
\]
Consequences:

- if `b_p>=2`, the fully aligned branch is empty;
- more generally, if `b_p>c_p-e`, it is empty;
- if `b_p=1`, only `epsilon_p=0` can survive, requiring `c_p>=e+1`;
- if `b_p=0` and `c_p=e`, then `p∤u` is forced;
- if `b_p=0` and `c_p>=e+1`, both `p∤u` and `p|u` may survive.

This is valid for odd conductor primes and the primitive real 2-adic conductor exponents `e=2,3`.

These are exact support deletions, but not a uniform arbitrary-log estimate: the hostile case `b_p=0,c_p=e` merely forces `p∤u`, which can cost nothing if the relevant prime already lies beyond the short `u` range.

## T06 — new outer h-v factorization

For squarefree `u`, split uniquely
\[
u=hv,
\]
where every prime of `h` divides `C` and `(v,C)=1`. Then
\[
g=(Bu,C)=(Bh,C)=:g_h,
\]
so `g` and the full-alignment condition depend only on the finite target-sharing variable `h`. Moreover
\[
a=Bu/g_h=(Bh/g_h)v.
\]
Since full alignment `q0|C/g_h` implies `(v,q0)=1`, multiplicativity gives
\[
\boxed{
\mu(u)\mu(g_h)g_h^{-i\tau}\chi(-Bu/g_h)
=A_\tau(h)\,\mu(v)\chi(v),
}
\]
with
\[
A_\tau(h)
=\mu(h)\mu(g_h)g_h^{-i\tau}
\chi(-Bh/g_h).
\]
This is the clearest exact anatomy of the outer sign: all genuinely moving primes away from the fixed target remain in the exceptional direction `mu(v)chi(v)`.

Target-sharing primes are not a source of random signs; they are absorbed into the finite `h,g` factor.

## T07 — new outer Euler-pole lemma

Define the **bare aligned outer coefficient**
\[
\omega_\tau(u)
=1_{\mu^2(u)=1}
 1_{\mu^2((Bu,C))=1}
 1_{q_0\mid C/(Bu,C)}
 \mu(u)\mu((Bu,C))(Bu,C)^{-i\tau}
 \chi(-Bu/(Bu,C)).
\]
This omits the later physical `(M,g)=1` and localized double-residue integral; it is deliberately only the arithmetic outer coefficient.

For `Re(s)>1`, put
\[
F_\tau(s)=\sum_{u\ge1}\omega_\tau(u)u^{-s}.
\]
Using T06,
\[
F_\tau(s)
=\left(\sum_{h\in\mathcal H_{al}}A_\tau(h)h^{-s}\right)
\prod_{p\nmid C}(1-\chi(p)p^{-s}).
\]
Since full alignment implies `q0|C`, every `p∤C` is a unit prime for `chi`, and
\[
\prod_{p\nmid C}(1-\chi(p)p^{-s})
=\frac1{L(s,\chi)}
 \prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
\]
Therefore
\[
\boxed{
F_\tau(s)=\frac{E_{B,C,\chi,\tau}(s)}{L(s,\chi)},
}
\]
where `E` is a finite Euler product / Dirichlet polynomial depending only on target-sharing primes.

### Nonvanishing at the exceptional zero

If aligned support is nonempty, the finite `h`-sum factors prime-by-prime. For each `p|C`, the local allowed exponent set is a nonempty subset of `{0,1}`. Each allowed local coefficient has modulus one. Thus the local polynomial is either:

- one nonzero monomial; or
- `A0+A1 p^{-s}` with `|A0|=|A1|=1`.

At every real `sigma>0`,
\[
|A_0+A_1p^{-\sigma}|\ge1-p^{-\sigma}>0.
\]
The removed factor `1-chi(p)p^{-sigma}` is also nonzero. Hence
\[
\boxed{E_{B,C,\chi,\tau}(\beta_0)\ne0}
\]
for every real `tau` whenever aligned support is nonempty.

Since `L'(beta0,chi) != 0`, the bare aligned outer series has a genuine simple pole
\[
\boxed{
\operatorname*{Res}_{s=\beta_0}F_\tau(s)
=\frac{E_{B,C,\chi,\tau}(\beta_0)}{L'(\beta_0,\chi)}\ne0.
}
\]

**Interpretation:** recombining `mu(u)mu(g)` and varying `a=Bu/g` cannot, by itself, cancel the exceptional channel. It reorganizes the outer arithmetic into another `1/L(s,chi)` direction up to a nonvanishing finite Euler factor.

This does **not** prove that the complete physical H4 exceptional main has a third pole: its localized integral, `(M,g)=1`, endpoints and finite residue splittings depend on `u`. A full triple-residue asymptotic is not claimed.

## T08 — hostile clean witness

Suppose `q0|C`, `(B,C)=1`, and restrict to `(u,C)=1`. Then `g=1`, and the aligned outer coefficient is simply
\[
\chi(-B)\mu(u)\chi(u).
\]
Its restricted Dirichlet series is
\[
\chi(-B)\frac1{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1},
\]
with a nonzero residue at `beta0`. Thus even the cleanest p-adically aligned component preserves the exceptional outer direction exactly.

This is a structural witness, not a lower bound for the complete H4 packet.

## T09 — finite diagnostics

Created `checker.py` and `checker.txt`. Initial execution exposed two implementation issues (missing optional `sympy`, then a negative-character recursion bug); both were repaired without changing the mathematics.

Final dependency-free checker covers positive and negative fundamental-discriminant models including odd characters and conductors with 2-parts. It reports:

- `HV_FACTORIZATION_CASES 1576`;
- `PADIC_CLASSIFICATION_CASES 2196`;
- nonzero local factors in every sampled aligned case;
- final line `ALL_G613_DIAGNOSTICS_PASSED`.

This is finite diagnostic evidence only.

## T10 — theorem attack / current source interface

The checked Guo/KMT theorems do not delete this branch: the point of their one-conductor exception is precisely that the `mu chi` direction can survive. Guo removes the exceptional main only away from the arithmetic exception set; G613 is studying the fully aligned exceptional set itself.

The subpower `u` range does not help by length alone. More importantly, the Euler-pole lemma shows that the exact outer arithmetic coefficient is not a generic Möbius sequence after alignment; its natural transform has the same exceptional pole. Any legitimate cancellation theorem must therefore be **exceptional-main aware**.

No current checked source supplies an arbitrary-log estimate for the actual H4 weighted `mu(v)chi(v)` outer sum with the G596 double-residue density and all inherited localizers. No whole aligned-H4 deletion is proved.

## T11 — exact weakest successor theorem

Let `u=hv` as in T06 and let `J_{tau,h}(v;C)` denote the exact physically localized exceptional double-residue density after the projector and the long `n` variable have been extracted, including the `q0/phi(q0)` progression density, `(M,g_h)=1`, endpoint, and inherited H4 localizer factors.

Then the surviving aligned exceptional branch has the theorem-facing shape
\[
\boxed{
\mathcal E_{al}^{(\tau)}
=\sum_{h\in\mathcal H_{al}}A_\tau(h)
 \sum_{\substack{v\asymp X/h\\(v,C)=1}}
 \mu(v)\chi(v)J_{\tau,h}(v;C).
}
\]
A sufficient closure theorem must, uniformly for the fixed adversarial target and material `tau` range, either:

1. extract the **additional `v`-exceptional residue/main** forced by `1/L(s,chi)`, prove an arbitrary-log bound for the remaining centered part, and then prove that the complete explicit aligned main cancels after the actual finite `h`/tau/parent recombination; or
2. directly prove that the entire signed physical expression above is `O_A(XY log^{-A}N)` while retaining the explicit exceptional component rather than silently centering it away.

A theorem for only the nonexceptional remainder is insufficient.

## T12 — provenance hashes before final write

- `tasks/G613.md`: `bf5e60900b3ffe2eb957873e1cfb3cc2781dc70f3e3e9c0eba1937645e0a0b3c`
- `PRELIM.md`: `8dfe21cbb2e6b1fb5d43204c3c4a3e6a71b13b863c090365d0ea46feb5cc9735`
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- Route261: `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`
- candidate Route273: `09beb913db90973fbccfe7fb585c0edec95b499a5e6c05a1b3d5962e9eb31ea2`
- G596 RESULT: `3a71e0842c8cb1e529e17d09f20fc9d003ae103b8625b6919bbf18fb883d8bf6`
- G538 RESULT: `e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`
- Guo exceptional section: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`
- Guo introduction: `cd00415c9738caa2a92c231e2670442a52648b66f686f65c6891f8f289e9dd2f`
- KMT `mainthms.tex`: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`
- KMT `multiplicative.tex`: `e40aabffe29a72de54ee4c898b803c13fd4cde0f2bee7cc973d0022fe3bd19f0`

Goldbach remains OPEN.

## Final durable completion record

- Completion time: 2026-08-31T16:02:53+08:00
- LWS child: goldbach-g613-260831
- Durable task status: completed
- Legacy task state: COMPLETED
- Completion ref: sha256:7bea6a0e6a1a9e202a3fe1cc8fe24750075afa3316d916b9001b9d3b8ecd46bd:outputs/G613/RESULT.md
- Post-completion RESULT SHA-256: $h
- RESULT remained read-only and unchanged.
