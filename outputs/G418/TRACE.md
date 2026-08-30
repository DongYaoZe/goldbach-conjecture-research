# G418 TRACE — constructive attack on the Route162 M2 balanced-semiprime reciprocal core

Date: 2026-08-30
Durable child: `goldbach-g418-260830`
Logical session: `s_d3dc8f3e1f27f5326a6eff12`
Status: **proved structural reduction to a critical hybrid Gauss-character moment; no M2 deletion theorem. Goldbach OPEN.**

## 0. Scope and protocol

Task packet: `tasks/G418.md`.

G418 works only on the robust residual-free M2 core already isolated by Route162/G406:

\[
\frac47<\beta<\frac7{12},\qquad
u=p_1p_2,\qquad
p_1,p_2\asymp N^{\beta/2},\quad p_1\ne p_2,
\]

at the primitive squarefree Route125 root, with the complete modulus and Poisson-frequency families retained. No improvement that depends only on a nontrivial residual `r` can solve this subcell, because here `r=1` exactly.

Hard constraints respected:

- fixed adversarial even target `N` throughout;
- no target averaging;
- exact primitive/nonprimitive phase descent retained;
- prime restrictions and smooth Route125 weights restored;
- writes only under `outputs/G418`;
- no Lean/lake;
- no push.

G418 is not marked as an independent duplicate. It therefore read the cited G406 negative map, but rebuilt the new character mechanism directly from the Route125 phase rather than treating any sibling conclusion as a theorem.

## 1. Inputs actually read

Project inputs:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G418.md`;
- Route162 certified M2 anatomy;
- G406 `RESULT.md` + `TRACE.md`;
- Route125 logarithmic lift / fixed-target Poisson reciprocal phase;
- Route139 prime-peel normalization;
- Route153 direct FS signed-residual theorem;
- Route156 certified nonprimitive numerator-gcd descent;
- G381 exact transformed-weight bounded-variation/Abel audit;
- G273 exact Route125 frequency and prefactor normalization;
- current parent Route177 and Route184 obstruction maps.

Primary/current literature checked independently:

1. Roger C. Baker, **Kloosterman sums with prime variable**, Acta Arith. 156.4 (2012), 351–372, DOI `10.4064/aa156-4-4`. In particular printed Lemma 9 gives
   \[
   S_{II}(q,a)\ll q^{1/8+\varepsilon}(MN)^{1/2}J_M(q)^{1/8}J_N(q)^{1/8},
   \]
   and Lemma 10 gives the averaged reciprocal energy used by the FS/Baker route.

2. J. Bourgain and M. Z. Garaev, **Sumsets of reciprocals in prime fields and multilinear Kloosterman sums**, arXiv:`1211.4184` / Izv. Math. 78 (2014). G418 cached the arXiv source under `outputs/G418/sources/`. Relevant exact statements include:
   - prime reciprocal energy
     \[
     J_{2k}^{\rm prime}
     <(2k)^k\left(\frac{P^{2k-1}}q+1\right)P^k;
     \]
   - explicit two-variable bound (their general bilinear theorem)
     \[
     |S_q|\ll
     q^{1/(2k_1k_2)}
     P_1^{-1/[k_2(k_1+1)]}
     P_2^{-1/[k_1(k_2+1)]}
     P_1P_2\,q^{o(1)};
     \]
   - qualitative multilinear power-saving statements, whose `delta` is not explicit enough for the M2 family-restoration threshold.

3. J. B. Friedlander, P. Kurlberg and I. E. Shparlinski, **Products in Residue Classes**, Math. Res. Lett. 15 (2008), arXiv:`0708.1562`. Its character/large-sieve treatment of products of two primes is a useful independent benchmark for the semiprime fourth-moment scale; the diagonal term is of the same fixed-power size as the standard multiplicative-large-sieve bound below.

4. K. Matomäki and J. Teräväinen, **Products of primes in arithmetic progressions**, arXiv:`2301.07679`, J. Reine Angew. Math. (2024). This gives strong residue-class representation results using a multiplicative dense-model theorem, but it does not provide the signed `q × h × Gauss-phase` hybrid moment required below.

5. A. Pascadi, **Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums**, GAFA, published 21 Aug 2026. It supplies genuine complete-Kloosterman bilinear savings, including `c^{-1/12}` in a balanced semiprime-modulus example, but no literal completion map from the present Möbius-weighted reciprocal fraction to its theorem-facing form is available.

6. V. Blomer and A. Pascadi, **Bilinear forms with Kloosterman sums via quadratic characters**, arXiv:`2607.24311` (27 Jul 2026), gives `c^{-1/32}` in the critical square-root-length complete-Kloosterman regime for all moduli. Again, G418 does not manufacture the required complete Kloosterman coefficient array, so this is not attached.

A January 2026 claimed Kloosterman-fraction improvement (arXiv:`2601.00292`) is not used: its current abstract explicitly notes a missed factor that invalidates the advertised improved bound.

## 2. Exact balanced M2 normalization

Put

\[
Q=N^{1/2},\qquad P=N^{\beta/2},\qquad U=P^2=N^\beta,
\]

and let

\[
H=\frac UQ=N^{\beta-1/2}.
\]

Thus

\[
\boxed{U=QH},\qquad
N^{1/14+o(1)}<H<N^{1/12+o(1)}.
\]

The G406 exact ordered-pair selector removes any multiplicity loss: on the residual-free M2 fiber the coefficient is a bounded constant and the two prime variables are both exposed.

After Route125 Poisson, one fixed dyadic off-zero block has the schematic exact shape

\[
\mathcal B
=H^{-1}\sum_{q\sim Q}\mu(q)
\sum_{h\sim H}
\sum_{p_1,p_2\sim P}
W_{q,h}(p_1,p_2)
 e_q\!\left(Nh\overline{p_1p_2}\right),
\tag{418.1}
\]

with the usual coprimality restrictions. The displayed `H^{-1}` is the original Route125 Poisson prefactor at fixed-power scale; the material frequency family has length `H`. The target remains `o(N/log N)` after restoring the original logarithmic amplitudes.

The exact transformed weight is not constant. G381 proves normalized bounded-variation/derivative control for the same Route125 transform. On a fixed dyadic `(q,h,p_1,p_2)` box, the resulting smooth weight has normalized mixed derivatives bounded by `log^C N`. Use a standard tensor Fourier/Mellin expansion on the compact normalized box: rapid coefficient decay lets one truncate at polylogarithmic frequencies with `N^{-A}` tail for arbitrary fixed `A`, producing a `log^C N`-controlled superposition of products of one-variable weights in `q`, `h`, `p_1`, `p_2`. Abel summation then handles sharp prime/frequency endpoints inside each separated tensor. Hence the multiplicative large sieve below always sees one fixed coefficient sequence per variable; no arbitrary `q`-dependent cutoff is introduced. At fixed-power scale it is enough to work with separated rectangular localizers

\[
h\le Z,\qquad p_1\le X,\qquad p_2\le Y,
\]

with `X,Y\asymp P`, `Z\asymp H`.

## 3. Exact multiplicative-character completion

First take the primitive numerator layer

\[
(Nh,q)=1.
\]

For every unit `u mod q`, define

\[
\tau_q(\chi;A)
:=\sum_{x\in(\mathbb Z/q\mathbb Z)^\times}
\chi(x)e_q(Ax).
\]

Character orthogonality gives the **exact identity**

\[
\boxed{
 e_q(A\bar u)
 =\frac1{\varphi(q)}
 \sum_{\chi\bmod q}\tau_q(\chi;A)\chi(u).
}
\tag{418.2}
\]

For `(A,q)=1`,

\[
\tau_q(\chi;A)=\overline{\chi(A)}\tau_q(\chi;1).
\]

Since `q` carries `mu(q)`, the relevant moduli are squarefree. The usual Gauss-sum conductor formula gives

\[
|\tau_q(\chi;1)|\le q^{1/2+o(1)}
\]

uniformly over all characters (principal/imprimitive characters are no worse).

Define rectangular Dirichlet polynomials

\[
H_\chi(Z)=\sum_{h\le Z}\overline{\chi(h)},
\qquad
P_\chi(X)=\sum_{p\sim P,\ p\le X}\chi(p).
\]

Then (418.1), after Abel reduction, becomes

\[
\boxed{
\mathfrak G
=\sum_{q\sim Q}^{\rm sf}
\frac{\mu(q)}{\varphi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\,
\overline{\chi(N)}
H_\chi(Z)P_\chi(X)P_\chi(Y).
}
\tag{418.3}
\]

This is the central constructive output of G418. It simultaneously retains:

- both prime variables;
- the full varying-`q` family;
- the genuine Poisson-frequency family `h`;
- fixed adversarial `N` as a character phase;
- the Möbius modulus sign `mu(q)`;
- exact prime support.

No additive target average has appeared.

The finite checker verifies (418.2) for all units for `q=5,7,11,13` with maximum numerical error below `1e-14`.

## 4. Standard hybrid large sieve reaches the exact critical wall

Apply Cauchy only **after** the exact compression (418.3). Since

\[
\frac{|\tau_q(\chi)|}{\varphi(q)}\ll Q^{-1/2+o(1)},
\]

one gets

\[
|\mathfrak G|
\ll Q^{-1/2+o(1)}
\left(\sum_{q\sim Q}\sum_\chi|H_\chi|^2\right)^{1/2}
\left(\sum_{q\sim Q}\sum_\chi|P_\chi(X)P_\chi(Y)|^2\right)^{1/2}.
\tag{418.4}
\]

### Frequency moment

The multiplicative large sieve gives, because `H<Q`,

\[
\sum_{q\sim Q}\sum_\chi|H_\chi|^2
\ll Q^{2+o(1)}H.
\tag{418.5}
\]

### Semiprime moment

Write

\[
P_\chi(X)P_\chi(Y)=\sum_{n\ll P^2}c_n\chi(n),
\]

where `c_n` counts the admissible ordered prime factorizations in the two dyadic boxes. Unique factorization gives bounded representation multiplicity; hence, ignoring only logarithmic density,

\[
\sum_n|c_n|^2\ll U N^{o(1)}.
\]

The multiplicative large sieve at sequence length `U=QH<Q^2` gives

\[
\sum_{q\sim Q}\sum_\chi|P_\chi(X)P_\chi(Y)|^2
\ll Q^{2+o(1)}U.
\tag{418.6}
\]

Insert (418.5)–(418.6) into (418.4):

\[
|\mathfrak G|
\ll Q^{-1/2}(QH^{1/2})(QU^{1/2})N^{o(1)}.
\]

Since `U=QH`, this is

\[
\boxed{
|\mathfrak G|\ll Q^2H\,N^{o(1)}.
}
\tag{418.7}
\]

Restoring the original `H^{-1}` Poisson prefactor gives

\[
\boxed{
\mathcal B\ll Q^2N^{o(1)}=N^{1+o(1)}.
}
\tag{418.8}
\]

This is an exact fixed-power **critical wall**.

Compare G406 direct FS on the same balanced semiprime cell:

\[
\mathcal B_{FS}\ll
N^{1+\Delta_{FS}(\beta)+o(1)},
\qquad
\Delta_{FS}(\beta)=\frac{7\beta-4}{8}.
\]

Thus the character compression rigorously recovers the entire direct-FS fixed-power deficit

\[
\boxed{\Delta_{FS}(\beta)}
\]

throughout the open M2 strip, including the limiting `1/96` deficit as `beta -> 7/12`, but gives no strict fixed-power saving beyond exponent `1`.

### Logarithmic warning

The prime restriction makes

\[
\sum|c_n|^2\asymp U/(\log P)^2
\]

on a sharp positive box, which would contribute one `1/log P` after the square root. This does **not** close the Goldbach-scale estimate: the original Route125 amplitude

\[
\frac{\log b\,\log f}{\log(mf)}
\]

is of order `log N` on the central macroscopic support. Hence the prime-density logarithm is consumed by the original logarithmic weight. The safe conclusion remains (418.8), not `o(N/log N)`.

## 5. Why ordinary Cauchy/large-sieve refinements stop here

The two factors in (418.4) are already diagonally saturated at fixed-power scale.

For the `h` polynomial, because `H<Q`, character orthogonality gives a diagonal contribution of order

\[
Q^2H.
\]

For a positive semiprime box, character orthogonality gives

\[
\sum_\chi\left|\sum_n c_n\chi(n)\right|^2
=\varphi(q)\sum_{a\bmod q}^{*}
\left|\sum_{n\equiv a(q)}c_n\right|^2,
\]

whose diagonal contribution is at least the semiprime coefficient mass. After summing `q`, this has the same fixed-power scale as (418.6). Friedlander–Kurlberg–Shparlinski's products-of-two-primes variance is consistent with precisely this scale.

Therefore any architecture that first replaces the joint Gauss phase by absolute values and then improves only the separate `H_χ` or `P_χ^2` energies cannot be expected to gain a fixed power uniformly. The missing cancellation must retain the joint factor

\[
\boxed{
\mu(q)\,\tau_q(\chi)\,
\overline{\chi(N)}\,H_\chi P_\chi^2.
}
\]

This is the analogue, in character coordinates, of the G406 instruction not to destroy both prime weights before the final theorem.

## 6. Exact numerator-gcd descent

For arbitrary material frequency, put

\[
d=(Nh,q),\qquad q=dq',\qquad Nh=dA',\qquad(A',q')=1.
\]

Then exactly

\[
\boxed{
 e_q(Nh\overline{p_1p_2})
 =e_{q'}(A'\overline{p_1p_2}).
}
\tag{418.9}
\]

The finite checker verifies this identity on 322,538 small cases.

For each fixed `h`, exact `d` values divide `Nh`, hence cost only `N^{o(1)}`. Enlarge each descended `q'` layer to a full dyadic family.

If

\[
d=N^{\lambda+o(1)},\qquad 0\le\lambda\le\beta-1/2,
\]

then `Q'=Q/d` still satisfies `(Q')^2 \gg U,H`. Repeating the character-large-sieve calculation gives, after the original unchanged `H^{-1}` prefactor,

\[
\boxed{
N^{1-3\lambda/2+o(1)}.
}
\tag{418.10}
\]

So every nontrivial small descent layer is strictly better than the primitive critical wall.

If

\[
\lambda>\beta-1/2,
\]

Route156's certified crude descended-family bound

\[
Q'P_1P_2=N^{1/2-\lambda+\beta+o(1)}
\]

is already power-saving. Thus nonprimitive numerator descent introduces no new M2 obstruction: the primitive `d=1` layer is the unique fixed-power worst case for the character route.

## 7. Baker Lemma 9 before collapsing the prime families

Baker Lemma 9 is exactly the right place to ask whether a better reciprocal energy can help before the two prime variables are collapsed.

However:

1. inserting the ordinary `J_P(q)` and then using the standard averaged energy reproduces the already-audited direct FS/Baker fixed-power wall;
2. Bourgain–Garaev's prime reciprocal-energy theorem for `k=2`,
   \[
   J_4^{prime}(q)\ll(P^3/q+1)P^2,
   \]
   is a useful pointwise prime restriction, but summing it modulus-by-modulus loses the strong divisor aggregation in the standard `sum_q J_P(q)` estimate and does not beat the complete M2 family;
3. prime sparsity changes logarithms, not the binding fixed power, unless the q/frequency/Gauss phases are kept jointly.

Thus Baker-Lemma-9 energy does not itself yield a nonempty deletion polygon.

## 8. Bourgain–Garaev explicit bilinear inverse bounds

For a fixed modulus `q\asymp Q`, the prime lengths are

\[
P=q^{\beta+o(1)}.
\]

A fixed-q theorem with saving `q^{-delta}` must survive the complete `q` family. Since the trivial post-Poisson family is `QP^2`, the required saving is

\[
\boxed{\delta>2\beta-1.}
\tag{418.11}
\]

### Explicit general two-variable bound

Optimizing the explicit Bourgain–Garaev parameters over all legal fixed integers `k_1,k_2` gives throughout the open M2 strip

\[
(k_1,k_2)=(1,2)\quad\text{or symmetrically }(2,1),
\]

with

\[
\boxed{\delta_{BG}=\frac{7\beta-3}{12}.}
\tag{418.12}
\]

This is strictly below (418.11). After restoring the full modulus family the final `N`-exponent excess is

\[
\boxed{
\frac{2\beta-1-\delta_{BG}}2
=\frac{17\beta-9}{24}>0.
}
\tag{418.13}
\]

The other explicit Bourgain–Garaev bilinear bound saves only `q^{-\beta/8}` on the balanced box, also strictly below `q^{-(2\beta-1)}`.

Their qualitative theorem gives a power `q^{-delta(epsilon)}` because `P` is comfortably above its length threshold, but the theorem statement does not give a lower bound strong enough to verify `delta(epsilon)>2beta-1`. It therefore cannot be promoted as a literal M2 deletion.

The persistent checker verifies (418.12)–(418.13) by exact rational arithmetic over a dense rational sample of the open strip.

## 9. Heath-Brown/Vaughan and higher multilinear variants

On a dyadic prime interval one may replace the prime indicator by `Lambda/log` and apply a finite Vaughan/Heath-Brown identity. This creates more reciprocal factors and makes Bourgain–Garaev qualitative multilinear theorems formally relevant.

But the material product is still `P^2`; the complete varying-q restoration still requires a q-saving exceeding (418.11). The available explicit Baker/Bourgain exponents after such decompositions are much smaller, while the qualitative sum-product theorems leave the power `delta` unspecified. Consequently no rigorous nonempty M2 polygon follows from a two-dimensional HB/Vaughan refinement.

## 10. Additive reciprocity / complete Kloosterman theorems

Additive reciprocity gives

\[
e_q(Nh\bar u)
=e_u(-Nh\bar q)e\!\left(\frac{Nh}{qu}\right),
\qquad u=p_1p_2.
\]

This transfers the inverse to `q`, but the `q`-coefficient remains the arithmetic `mu(q)` coefficient and the exact smooth transform depends on the original modulus/frequency cell. Completing the `q` interval therefore produces a modulus-dependent Fourier array; it does not literally produce the coefficient geometry in Pascadi 2026 or Blomer–Pascadi 2026 complete-Kloosterman bilinear theorems.

Hence their impressive `c^{-1/12}` / `c^{-1/32}` savings cannot simply be imported. A proof must first exhibit an exact completion map that preserves the Möbius coefficient, both prime weights, the fixed target and the material frequency family. G418 found no such map.

## 11. The weakest new theorem interface exposed by G418

Define the normalized primitive hybrid moment, for dyadic/rectangular localizers,

\[
\boxed{
\mathfrak G(Q,H;P_1,P_2;N)
:=\sum_{q\sim Q}^{sf}
\frac{\mu(q)}{\varphi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
}
\tag{418.14}
\]

In the balanced M2 geometry

\[
Q=N^{1/2},\quad
P_1,P_2=N^{\beta/2+o(1)},\quad
H=N^{\beta-1/2+o(1)},\quad
P_1P_2=QH.
\]

Standard Cauchy + multiplicative large sieve proves exactly

\[
\boxed{\mathfrak G\ll Q^2H\,N^{o(1)}.}
\tag{418.15}
\]

A sufficient genuinely new theorem is therefore:

> **G418-JG (`joint Gauss-character gain`).** On every compact M2 beta-strip, for some `eta>0`, uniformly in fixed adversarial `N` and the separated smooth localizers produced by the Route125 tensor expansion,
> \[
> \boxed{
> \mathfrak G(Q,H;P_1,P_2;N)
> \ll Q^2H\,N^{-\eta}.
> }
> \tag{418.16}
> \]

After the original `H^{-1}` Poisson prefactor and polylogarithmic smooth-weight restoration, (418.16) gives

\[
\mathcal B\ll N^{1-\eta+o(1)},
\]

hence deletes the balanced residual-free M2 core with fixed power.

Equivalently, a gain `Q^{-theta}` beyond (418.15) yields `N^{-theta/2}` after `Q=N^{1/2}`. The important strategic improvement is that **any positive joint power gain now suffices**; one no longer needs to beat the direct-FS `N^{-1/96}` deficit inside the old FS architecture, because the character compression itself has already recovered that deficit to the critical line.

A sufficiently strong explicit logarithmic gain beyond (418.15) would also suffice after paying the exact Route125 logarithmic amplitudes, but no audited current theorem gives such a joint Gauss/prime/frequency cancellation either.

## 12. What is proved and what is not

### Proved lemmas / reductions

1. Exact character Fourier identity (418.2), finite-checked independently of the symbolic proof.
2. Exact simultaneous retention of q, h and both prime variables in (418.3).
3. Standard multiplicative large sieve gives the exact fixed-power critical wall (418.8).
4. This recovers the entire direct-FS balanced-semiprime deficit `(7beta-4)/8` but no more.
5. Exact numerator-gcd descent: small nontrivial `d` improves by `d^{-3/2}` at fixed-power scale; larger `d` is already trivial by Route156.
6. Explicit Bourgain–Garaev optimization gives no deletion; best residual excess is `(17beta-9)/24`.
7. Separate positive-energy/Cauchy architectures are diagonally saturated at the critical scale.

### Literature-dependent negative audit

No audited Baker/FS/Bourgain–Garaev/Matomäki–Teräväinen/current-complete-Kloosterman theorem literally implies (418.16) with the full fixed-target family restored.

### Open

The joint Gauss-character moment (418.16), or another theorem that yields equivalent simultaneous `q × h × p_1 × p_2` cancellation, remains open.

Therefore G418 does **not** delete M2 or H5 and does not prove Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

## 13. Source hashes / reproducibility before RESULT freeze

Local/project files inspected in the first run included:

- protocol SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- task G418 `b399015863b4ccf9ee7485b4074b2ce9ecd1213f6f06d441dfeb6353bc395a48`;
- Route162 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`;
- G406 RESULT `fc4b0a0966bc0104923121548bf13712eb06f45ea225c5c7a8115783620f4ccd`;
- G406 TRACE `6272c22d6f2b14c8b34e82762db93fcf4533b44596ceb13c85f5574f729cbaf1`;
- Route153 `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`;
- Route125 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`;
- Route139 `096eeb94449089adec2ffc89ea3d6bb668ac3173b875e4a4b8cfd05fef0d9284`;
- G381 RESULT `c763b78f0b62417a76e487c764120defce6be0f4d2174adeb76d75fb55ed0af9`;
- G273 RESULT `6e47c34a14127c43a3f0d023108880eb133b7a29092229742ca9f9821a011e61`;
- cached Bourgain–Garaev gzip `dabdf86e005b532bab1dece7663d577ad61545c824952c42c75d69ee0bfaa4d9`;
- decompressed Bourgain–Garaev TeX `47e6937d6b75d7ed5a0652929af65a87d37d9f667b67939a097c58cc95d76b82`.

Current-parent recheck before final writing:

- Route177 SHA-256 `a95383668118bc5c7cdbaf3b0a01306e63d9433b664ce72dcc2ecd90a1d36377`;
- Route184 SHA-256 `3c196e01c6b47ff450ec1a5f8ab05d3b54118789d338fe2a6688e6aed7a8003e`;
- Route156 SHA-256 `6063f27aadf8689e874076f247881931bfc2f5903516e69e480faec722eda0bb`.

Persistent checker after the final pre-result edit: `outputs/G418/checker.py`. It verifies the exact character identity, 322,538 gcd-descent cases, the critical exponent identity, descent exponents and the Bourgain–Garaev optimization.

## 14. Freeze / terminal validation

- `RESULT.md` was frozen read-only after the final tensor-separation correction.
- Frozen RESULT SHA-256: `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`.
- Sidecar: `outputs/G418/RESULT.sha256`.
- Post-freeze hash recomputation matched exactly; RESULT remained read-only.
- Final checker run: PASS. It includes the exact character Fourier identity, 322,538 numerator-gcd descent cases, the `N^1` critical-wall ledger, descent powers, and exact Bourgain–Garaev optimization.
- `secret_scan` over `outputs/G418/**`: no findings.
- Owned output tree contains exactly six ordinary files: `checker.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`, and the two child-owned Bourgain–Garaev source-cache files under `sources/`.
- Path/reparse violations: `0`.
- Scoped `git status` shows only `?? outputs/G418/`; `git ls-files --others --exclude-standard -- outputs/G418` lists exactly the six owned files.
- Scoped `git diff --check -- outputs/G418`: no diagnostics.
- Current parent Route184 was rechecked immediately before freeze at SHA-256 `3c196e01c6b47ff450ec1a5f8ab05d3b54118789d338fe2a6688e6aed7a8003e` and still classified M2 as open. Concurrent later parent synthesis may appear after freeze; G418 does not edit shared synthesis and the parent is responsible for integration.
- No Lean/lake command was run. No push was run.
- The only intentional mutation outside `outputs/G418` is the required LWS durable-session bind/completion metadata in the LWS repository.
- `RESULT.md` is immutable after the recorded hash and must not be modified further.
