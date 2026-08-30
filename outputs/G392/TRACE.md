# G392 TRACE — blind hostile duplicate of the direct-FS squarepart extension

Date: 2026-08-30
Durable child: `goldbach-g392-260830`
Logical session: `s_fe8c27466de32b9a8cb11b96`

## 0. Blind isolation fence

Task G392 requires an independent audit of the cube-free squarepart extension of the direct Fouvry–Shparlinski Lemma-2.4 signed-residual component.

Before the provisional derivation/verdict below was written, I read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G392.md`;
- Route125, Route139, Route149, Route151, Route153;
- the primary Fouvry–Shparlinski 2011 PDF, independently inspecting printed pp.294–296 (Lemmas 2.3–2.4 and Corollary 2.6).

I **did not read** `outputs/G384/RESULT.md` or `outputs/G384/TRACE.md` before this blind record.

Primary source:
Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.
Primary PDF SHA-256:
`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

Child-owned primary extraction/renderings are `fs_section2_primary.txt`, `fs_p10.png`, `fs_p11.png`, `fs_p12.png`.

## 1. Exact cube-free arithmetic

For `kappa=mu*mu`, multiplicativity and the prime-power values

\[
\kappa(1)=1,\qquad \kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^j)=0\ (j\ge3)
\]

show that `kappa(m)!=0` implies `m` is cube-free and has a unique factorization

\[
 m=u v^2,
 \qquad u,v\ \text{squarefree},\qquad (u,v)=1.
\]

Then exactly

\[
\boxed{\kappa(m)=\kappa(u).}
\tag{392.1}
\]

For `u>1`, peel a prime divisor by writing `u=pr`, with `p` prime, `r` squarefree and

\[
(p,r)=1,\qquad (pr,v)=1.
\]

At the root scale write

\[
Q=A=N^{1/2},\qquad V=N^\nu,
\qquad P=N^\tau,
\qquad R=N^\rho,
\]

with

\[
\boxed{\rho=\beta-2\nu-\tau,\qquad PRV^2=N^\beta.}
\tag{392.2}
\]

Put

\[
x:=\beta-2\nu=\tau+\rho,
\]

the squarefree-core exponent.

## 2. Primary FS theorem interface

Printed p.294, Lemma 2.3 states

\[
\sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^\varepsilon.
\tag{392.3}
\]

Printed pp.294–295 define

\[
\mathfrak S(a,q,\boldsymbol\gamma,L,M,(M_\ell))
=
\sum_{\substack{\ell\le L\\(\ell,q)=1}}
\left|
\sum_{\substack{m\le M_\ell\\(m,q)=1}}
\gamma_m e_q(a\overline{\ell m})
\right|,
\]

with `(a,q)=1`, arbitrary complex inner coefficients `gamma_m`, `1<=M_ell<=M`, and Lemma 2.4 requires `L,M<=q`. It gives

\[
\mathfrak S\ll \|\gamma\|_\infty q^\varepsilon
\min\{q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}\}.
\tag{392.4}
\]

The third branch plus Lemma 2.3 gives the printed Corollary 2.6 bound

\[
\boxed{Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}.}
\tag{392.5}
\]

The second branch plus the same Hölder/Lemma-2.3 step gives

\[
\boxed{Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.}
\tag{392.6}
\]

The authors explicitly note after Corollary 2.6 that the full Lemma 2.4 yields further estimates.

## 3. Legal fixed-v map

Work first in the primitive Route153 layer `(q,m)=1` and primitive phase numerator. For fixed squarefree `v`,

\[
e_q(K\overline{prv^2})
=e_q(K\overline{v^2}\,\overline p\,\overline r).
\]

Since `(v,q)=1`, multiplication by `\overline{v^2}` preserves numerator primitivity.

The legal FS variables are

\[
L=P,\qquad M=R,
\]

and the inner arithmetic coefficient may be taken as

\[
\boxed{
\gamma_r=\mu^2(r)\kappa(r)1_{r\sim R}1_{(r,v)=1}
\times(\text{Route153 bounded-variation smooth mode}).
}
\tag{392.7}
\]

For fixed `v`, this coefficient is independent of the outer peeled prime and of the modulus. The condition `(r,v)=1` is therefore legal inside the fixed inner coefficient sequence.

The original outer restriction `(p,v)=1` causes no correction: after the inner signed absolute value is formed, the nonnegative outer prime sum may simply be enlarged to all legal FS outer integers. The source already imposes `(p,q)=1` on the theorem variable.

Route153's bounded-variation/Abel reduction remains uniform for fixed `v`: the exact Route125 amplitude depends on `m=prv^2`, and on a dyadic cell

\[
R\partial_r \sim (prv^2)\partial_m
\]

at normalized scale, so fixed-v insertion does not create a positive power of `V` inside the variation norm. All v-dependence can stay outside the q-average; one applies the full q-average theorem for each fixed v and restores the v-family afterward.

## 4. Full v-family restoration and the four exponents

For each fixed `v`, (392.5)–(392.6) give

\[
Q^{5/4}P^{1/2}R^{3/4}+QPR^{3/4}
\tag{392.8}
\]

and

\[
Q^{5/4}P^{3/4}R^{1/2}+QP^{3/4}R.
\tag{392.9}
\]

The full squarefree v-family has cardinality `V=N^{nu+o(1)}`. Restoring it absolutely is legitimate and costs exactly that power. Substituting

\[
Q=N^{1/2},\quad P=N^\tau,\quad R=N^{\beta-2\nu-\tau},\quad V=N^\nu
\]

gives the four physical exponents

\[
\boxed{E_{3,1}=\frac58+\frac34\beta-\frac12\nu-\frac14\tau,}
\tag{392.10}
\]

\[
\boxed{E_{3,2}=\frac12+\frac34\beta-\frac12\nu+\frac14\tau,}
\tag{392.11}
\]

\[
\boxed{E_{2,1}=\frac58+\frac12\beta+\frac14\tau,}
\tag{392.12}
\]

\[
\boxed{E_{2,2}=\frac12+\beta-\nu-\frac14\tau.}
\tag{392.13}
\]

Relative to the squarefree root `nu=0` at the same `(beta,tau)`:

- `E_{3,1}` improves by `nu/2`;
- `E_{3,2}` improves by `nu/2`;
- `E_{2,1}` is exactly neutral;
- `E_{2,2}` improves by `nu`.

Thus, after paying the **entire v-family**, squareparts never worsen any direct-FS root exponent. Three terms improve and one is neutral.

## 5. Exact FS windows and source-length conditions

The third-branch pair is power-saving exactly when

\[
\boxed{
3\beta-2\nu-\frac32<\tau<2-3\beta+2\nu.
}
\tag{392.14}
\]

The second-branch pair is power-saving exactly when

\[
\boxed{
4\beta-4\nu-2<\tau<\frac32-2\beta.
}
\tag{392.15}
\]

The literal Lemma-2.4 length conditions are

\[
P<Q,\qquad R<Q,
\]

i.e.

\[
\boxed{
\tau<\frac12,\qquad
\tau>\beta-2\nu-\frac12.
}
\tag{392.16}
\]

The two-variable prime-residual cell also requires

\[
\boxed{0<\tau<\beta-2\nu.}
\tag{392.17}
\]

Hence the exact blind direct-FS squarepart region is the union (392.14)–(392.15), intersected with

\[
\boxed{
\max\{0,\beta-2\nu-1/2\}<\tau<\min\{\beta-2\nu,1/2\}.
}
\tag{392.18}
\]

Every displayed boundary requires a fixed positive margin for a fixed-power conclusion.

## 6. p|r correction

The exact squarefree core requires `(p,r)=1`, which cannot be built into a single p-independent inner coefficient. Remove it, apply FS, and bound the artificial diagonal separately.

For fixed v,

\[
\sum_{p\sim P}\#\{r\sim R:p\mid r\}\ll R N^{o(1)}.
\]

After restoring q~Q and the full v-family, and after the Route125 Poisson frequency/prefactor cancellation, the diagonal is

\[
\boxed{N^{1/2+\beta-\nu-\tau+o(1)}.}
\tag{392.19}
\]

It is automatically power-saving on either legal FS branch. Indeed set

\[
D=\beta-\nu-1/2.
\]

If `D<=0`, physical `tau>0` suffices. If `D>0`, then the third-branch lower endpoint exceeds D because

\[
(3\beta-2\nu-3/2)-D=2\beta-\nu-1>\beta-1/2>0,
\]

while the second-branch lower endpoint is exactly `4D>D`. Thus no extra projected restriction comes from `p|r`.

## 7. Poisson frequency normalization

At the primitive Route125 root, Poisson contributes

\[
N/(AM)=N^{1/2-\beta}
\]

and the material nonzero-frequency length is

\[
H\asymp AM/N=N^{\beta-1/2}.
\]

They cancel at power scale before the direct-FS estimate. Crucially, `M=N^beta` is the **total** `prv^2` scale, so this normalization is independent of how much of M sits in the squarepart. Therefore restoring `v` contributes exactly the single factor `V=N^nu`; there is no hidden second V from the Poisson frequency family.

## 8. Exact projection to (beta,nu)

Let

\[
x=\beta-2\nu>0.
\]

Then the physical/source interval is

\[
\max(0,x-1/2)<\tau<\min(x,1/2).
\tag{392.20}
\]

The two raw FS windows become

\[
2\beta+x-3/2<\tau<2-2\beta-x
\tag{392.21}
\]

and

\[
2\beta+2x-2<\tau<3/2-2\beta.
\tag{392.22}
\]

A two-variable FS cell can exist only if `beta<3/4`: in (392.21) the lower endpoint must be `<x`, giving `2beta<3/2`; equivalently in (392.22) the upper endpoint must be positive.

Both raw FS windows are nonempty precisely when

\[
x<\frac74-2\beta.
\tag{392.23}
\]

For `1/2<beta<3/4`, `0<x<7/4-2beta` is also sufficient: the third window intersects (392.20) with fixed margin. Translating back to nu gives the exact projection

\[
\boxed{
\frac12<\beta<\frac34,
\qquad 0\le\nu<\frac\beta2,
\qquad \nu>\frac32\beta-\frac78.
}
\tag{392.24}
\]

Consequences:

- if `1/2<beta<7/12`, `nu=0` is allowed and recovers the Route153 squarefree root;
- at `beta=7/12`, the root intervals collapse, but **every fixed positive nu satisfying (392.24)** reopens a squarepart FS cell;
- for `7/12<beta<3/4`, sufficiently large squarepart exponent extends direct FS beyond the squarefree `7/12` ceiling;
- at `beta=3/4`, no positive-length prime×residual FS cell remains.

## 9. Large-squarepart trivial collar and u=1

When the squarefree core is small, direct FS is unnecessary. After the same Poisson normalization, a trivial family count over

\[
q\sim Q,\qquad v\sim V,\qquad u\sim N^{\beta-2\nu}
\]

costs

\[
\boxed{N^{1/2+\beta-\nu+o(1)}.}
\tag{392.25}
\]

Therefore the whole peeled-core family is trivially power-saving whenever

\[
\boxed{\nu>\beta-\frac12.}
\tag{392.26}
\]

For `beta<1`, this is a nonempty large-squarepart collar below `nu<=beta/2`.

At the exact endpoint `u=1`,

\[
\nu=\beta/2,\qquad m=v^2,\qquad \kappa(m)=1.
\]

There is no prime peel and no need for FS. The q×v family is

\[
\boxed{N^{1/2+\beta/2+o(1)},}
\tag{392.27}
\]

which is power-saving for every fixed `beta<1`.

## 10. Interaction with Route153

Route153 is the certified primitive squarefree theorem. The squarepart extension does not contradict or weaken it. Rather, for each fixed v it reuses exactly the same theorem-facing signed-residual mechanism with

\[
\beta_r^{(v)}=\mu^2(r)\kappa(r)1_{(r,v)=1}1_{r\sim R},
\]

and then restores v outside the q-average. The resulting ledger is termwise neutral-or-better than Route153.

Thus the proper parent-level interpretation is:

> Route153 is the `nu=0` face of a larger primitive cube-free squarepart component, not the worst squarepart layer.

This remains a tagged peeled-prime component statement, not whole-anatomy deletion.

## 11. Interaction with nonprimitive numerator descent

Inside the primitive modulus layer `(q,m)=1`, let

\[
D=(K,q)=N^\lambda,
\qquad q'=q/D\asymp N^{1/2-\lambda}.
\]

Because `D|q` and `(v,q)=1`, `v` remains a unit modulo `q'`; the factor `\overline{v^2}` may still be absorbed into the descended primitive numerator. No extra positive power of D or V is created by this algebraic descent.

Replacing Q by Q' in the four bounds gives

\[
E_{3,1}(\lambda)=\frac58-\frac54\lambda+\frac34\beta-\frac12\nu-\frac14\tau,
\]

\[
E_{3,2}(\lambda)=\frac12-\lambda+\frac34\beta-\frac12\nu+\frac14\tau,
\]

\[
E_{2,1}(\lambda)=\frac58-\frac54\lambda+\frac12\beta+\frac14\tau,
\]

\[
E_{2,2}(\lambda)=\frac12-\lambda+\beta-\nu-\frac14\tau.
\]

Hence the descended candidate windows are

\[
3\beta-2\nu-3/2-5\lambda<\tau<2+4\lambda-3\beta+2\nu,
\]

or

\[
4\beta-4\nu-2-4\lambda<\tau<3/2+5\lambda-2\beta,
\]

subject to the literal descended source lengths

\[
\boxed{
\tau<1/2-\lambda,
\qquad
\beta-2\nu-\tau<1/2-\lambda.
}
\tag{392.28}
\]

This shows that squarepart restoration itself commutes cleanly with **numerator** descent on the `(q,m)=1` layer. It does **not** certify the separate anatomy in which the original modulus shares factors with `m` or `v`; Route139's general gcd/squarepart bookkeeping is then required.

## 12. Reproducible exact checker

`outputs/G392/checker.py` uses exact rational arithmetic to verify:

1. all four exponents and their equivalence to the two squarepart windows;
2. the projection criterion (392.24) on a dense rational grid;
3. failure of a two-variable FS cell at and above `beta=3/4`;
4. automatic power saving of the `p|r` correction on every sampled legal cell;
5. the large-squarepart trivial collar and `u=1` endpoint.

Checker SHA-256 after the blind derivation:
`0477dd5cf2668ada8c02e469ec1ac161a0906e44b46f4b4b195bcb94f3f172ba`.

The checker passes.

## 13. BLIND PROVISIONAL VERDICT

**PROVISIONAL POSITIVE SQUAREPART EXTENSION.**

The direct Fouvry–Shparlinski Lemma-2.4 signed-residual component survives the exact cube-free decomposition `m=u v^2` after restoring the entire v-family. Squareparts do not worsen the root ledger: the four direct-FS exponents shift by `(-nu/2,-nu/2,0,-nu)` relative to the squarefree root.

The exact primitive two-variable region is (392.14)–(392.18), projecting to (392.24). In particular direct FS extends from the squarefree `beta<7/12` face into squarepart cells all the way to `beta<3/4`. Very large squareparts are easier still by the trivial collar `nu>beta-1/2`, and the exact `u=1` endpoint is power-saving for `beta<1`.

The `p|r` diagonal is automatically harmless, the v-coprimality restrictions are legal in the theorem map, and Poisson frequency normalization introduces no hidden V factor. Numerator descent commutes with the fixed-v extension as long as the descended source lengths are respected.

This is still only a primitive/cube-free tagged component extension. Whole gcd anatomy, selector/recombination, and Goldbach remain OPEN.

## 14. POST-BLIND comparison with G384

Only after Sections 0–13 were durably written did I read frozen `outputs/G384/RESULT.md` and `TRACE.md`.

Frozen G384 RESULT SHA-256:
`e780165e144816487b3c1d0fe9e62a16823f74ae57de2093f0a533b368026e3a`.

The independent calculations agree exactly on every G392 core target:

- unique cube-free `m=u v^2`, `(u,v)=1`, and `kappa(m)=kappa(u)`;
- `rho=beta-2nu-tau`;
- the four v-restored exponents (392.10)–(392.13);
- squarepart effect `(-nu/2,-nu/2,0,-nu)`;
- the two max/min FS windows including `P,R<=Q`;
- projected region `1/2<beta<3/4`, `0<=nu<beta/2`, `nu>3beta/2-7/8`;
- trivial collar `nu>beta-1/2`;
- `u=1` exponent `1/2+beta/2`.

G384 additionally audits the Route148/Vaughan squarepart gap and a general fixed gcd layer. Those were not needed to obtain the blind G392 direct-FS verdict.

The comparison did not change any blind formula.

## 15. Stronger post-blind nonprimitive-descent interaction using G383

After the blind derivation I also read frozen G383, which proves a numerator-descent transfer lemma for the direct FS root class. Its mechanism extends cleanly to the fixed-v squarepart class.

For fixed `v`, put

\[
U:=PR=N^{\beta-2\nu}.
\]

For good descent divisors `d` where `P,R<=Q/d`, the G383 bounds are the same `B_A(Q/d),B_B(Q/d)` used at the root. The inner coefficient becomes

\[
\kappa(r)1_{(r,v)=1}1_{(r,d)=1},
\]

which is legal for each fixed `(v,d)`, while outer restrictions `(p,v d)=1` may again be enlarged only after the inner absolute value. The divisor sums retain the `d^{-5/4}` or `d^{-1}` gains. Restoring the complete v-family simply multiplies the already-derived squarepart bounds by V; there is no polynomial `d`×`V` family loss.

For bad descent divisors, G383's direct bound becomes, for fixed v,

\[
U\max(P,R)N^{o(1)}.
\]

Restoring V gives

\[
\boxed{
T_{\rm bad,sq}
\ll VU\max(P,R)N^{o(1)}
=N^{\beta-\nu+\max(\tau,\rho)+o(1)}.
}
\tag{392.29}
\]

This is power-saving exactly when

\[
\boxed{
2\beta-3\nu-1<\tau<1-\beta+\nu.
}
\tag{392.30}
\]

Every legal squarepart direct-FS cell automatically lies inside (392.30):

- branch 3 lower endpoint exceeds the bad lower bound by `beta+nu-1/2>0`;
- for branch 3 upper control, if `nu<=2beta-1` then the FS upper endpoint is below `1-beta+nu`, while if `nu>2beta-1` the physical upper `tau<x=beta-2nu` is already below it;
- branch 2 upper endpoint lies below the bad upper bound by the same positive margin `beta+nu-1/2`;
- for branch 2 lower control, if `nu<=2beta-1` the FS lower endpoint dominates `2beta-3nu-1`, while if `nu>2beta-1` that bad lower bound is negative and physical `tau>0` suffices.

Therefore **arbitrary nonprimitive numerator descent does not shrink the squarepart direct-FS region (392.18)/(392.24)** once the Route153/G392 fixed-v theorem-facing reduction is in place. The simple lambda-shifted formulas in Section 11 describe the good-descent theorem branch, but G383's good/bad split removes the apparent large-lambda source-length gap altogether.

This still does not cover original modulus overlap `(q,m)>1`; that is a different Route139 gcd anatomy.

The expanded exact checker now also verifies finite cube-free kappa arithmetic, primitivity invariance under multiplication by `overline(v^2)`, and the squarepart bad-descent bound on a rational grid. Final pre-result checker SHA-256:
`ab5fe2ca025837c8047411d7fe25cc67fe426c8b79b1c3d2fde9c36756dbb31c`.

## 16. Freeze / scope completion record

- RESULT.md frozen read-only after final content write.
- Frozen RESULT SHA-256: $h.
- Sidecar RESULT.sha256 written.
- Exact checker rerun at freeze and passed.
- Secret scan clean; scoped Git status/diff validation restricted to outputs/G392.
- No Lean/lake and no push were run.
