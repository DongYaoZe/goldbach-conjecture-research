# G593 TRACE — hostile duplicate of repaired M1 factor-size/nonunit-overlap cleanup

Date: 2026-08-31
Durable child: `goldbach-g593-260831`
Logical session: `s_2e6927438b18a34c5be88ebe`

## 1. Protocol and scope

G593 independently replayed the repaired Route254/G576 cleanup rather than trusting the original G563 wording. The fixed adversarial even target `N` was preserved throughout. No target average was introduced. No cancellation from the physical Möbius or kappa signs is used in this cleanup after a positive mean square is formed.

Writes are confined to `outputs/G593`. No Lean/lake command and no push were used.

The positive argument below uses no external analytic theorem. It is exact exponent geometry, determinant algebra, modular incidence, target divisibility, and the hostile-certified Route244/G560 gcd-fibre geometry. Hence there is no external literature theorem requiring a fresh positive-source import in this child.

## 2. Project inputs and independence order

Primary project inputs read before comparing with G563 wording:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G593.md`, SHA-256 `F514A936558235DDD0E4BED3AAE11DEFE8737FB8E67AF5A30BD8D0C2A9FE51B1`;
- Route254, SHA-256 `44161D08DB262093E39BDC27FBDD59910ABF0903A92FA84E224977EB3447E6C4`;
- G576 RESULT, SHA-256 `AB2546013A3B4FA0A6A23F3A67309AA2AD9BF42E67F0877B5590ED47F5CB4764`;
- Route244, SHA-256 `02BCCFC0D6D082E06C55A4E7AD0DEBE6159D787E2C27CC91BC4F44001C4FE6D1`;
- G560 RESULT, SHA-256 `0328C4CE3030C1B6D6717D94553CA39A7745D7C96142E6FEF66DA15BB93194E9`;
- G549 RESULT, SHA-256 `4F2038A59BC0C364CAC8F5D8AC2AF47FF9CC9D3B3F44A5E0B0D83FF6092A4DB3`;
- G513 RESULT, SHA-256 `C7EE4DB874A8F0065CB7AFB6451ED00255FAF8E5DA09D8602E2ECF405BB41065`;
- G454 RESULT, SHA-256 `DFC47ACDCA3DAAE5BBBE9760BB78BB7E5AFA709BF8A53DC8B013450C573B594C`.

Only after the full-polytope optimization and affine/gcd incidence were independently reconstructed did G593 read G563 RESULT, SHA-256 `584A9B3E454E69F7D3DEFA759B10C93EE956BCBA56C5F4DC1D016CA558A6BD36`, to compare the repaired wording.

## 3. Exact M1 exponent polytope

Use

\[
u=p t_1t_2,
\qquad Q=N^{1/2},
\qquad P=N^\tau,
\qquad T_i=N^{\sigma_i}.
\]

The closed hostile M1 exponent constraints are

\[
\frac47\le \beta\le\frac7{12},
\]

\[
2-3\beta\le\tau\le4\beta-2,
\]

\[
0\le\sigma_2\le\sigma_1\le 3\beta-\frac32,
\qquad
\tau+\sigma_1+\sigma_2=\beta.
\]

The high-R affine problem additionally has

\[
K=\frac{PT_1}{Q}=N^\kappa,
\qquad
\kappa=\tau+\sigma_1-\frac12\ge0,
\]
with a fixed positive margin on a hard compact cell.

An exact rational vertex enumeration performed independently in G593 gives four vertices after `kappa>=0` is imposed. If the non-high-R `kappa<0` closure is also included there are six vertices, but the two factor-size minima below are unchanged. Thus G576's diagnostic count “4” is specifically the high-R closure count, not the vertex count of the larger unconstrained M1 closure.

## 4. Full-polytope factor-size optimization

Since

\[
\kappa=\tau+\sigma_1-\frac12,
\]
we have exactly

\[
\log_N(P/K^2)=1-\tau-2\sigma_1,
\]

\[
\log_N(T_1/K^2)=1-2\tau-\sigma_1.
\]

Put

\[
m_+=4\beta-2,
\qquad a_*=3\beta-\frac32.
\]

The following identities hold identically:

\[
\boxed{
1-\tau-2\sigma_1
=\frac16
+10\left(\frac7{12}-\beta\right)
+(m_+-\tau)+2(a_*-\sigma_1),
}
\]

\[
\boxed{
1-2\tau-\sigma_1
=\frac1{12}
+11\left(\frac7{12}-\beta\right)
+2(m_+-\tau)+(a_*-\sigma_1).
}
\]

All correction terms are nonnegative on the closed polytope. The simultaneous closure point

\[
\beta=\frac7{12},\quad
\tau=\frac13,\quad
\sigma_1=\frac14,\quad
\sigma_2=0,\quad
\kappa=\frac1{12}
\]
attains both bounds. Therefore

\[
\boxed{
\inf\log_N(P/K^2)=\frac16,
\qquad
\inf\log_N(T_1/K^2)=\frac1{12}.
}
\]

On every compact strict high-R cell there are fixed positive margins `eta_P,eta_T` such that

\[
\boxed{
P/K^2\ge N^{1/6+\eta_P},
\qquad
T_1/K^2\ge N^{1/12+\eta_T}.
}
\]

This independently confirms the repaired Route254/G576 statement and replaces G563's special-face derivation.

## 5. Useful determinant-scale identities

The determinant coordinate has

\[
A:=Q/K,
\qquad a\asymp A,
\qquad b\asymp QK,
\qquad q\asymp Q,
\qquad |r|\asymp R\le Q,
\]
with

\[
ab-qr=N.
\]

Because `K=PT_1/Q`, exactly

\[
\boxed{
A/P=T_1/K^2,
\qquad
A/T_1=P/K^2.
}
\]

Hence both physical prime factors of the semiprime coefficient `b=p t_1` are not only larger than the short box scale `K^2`; they are also smaller than `A` by fixed powers on compact strict cells. Also

\[
A/K=Q/K^2=N^{1/2-2\kappa},
\]
and the high-R closure has `kappa<=1/12`, so `A/K>=N^{1/3}` on closure and has a strict margin on compact interior cells.

These identities make the endpoint `+1` in divisor counts harmless in the small-gcd argument.

## 6. Primitive affine grid and row incidence

On `(a,r)=1`, choose `q_0` by

\[
q_0r\equiv-N\pmod a,
\]
then resolve

\[
q_j=q_0+aj,
\qquad
r_k=c+ak,
\qquad(c,a)=1.
\]

The determinant entry is exactly

\[
\boxed{
b_{j,k}=B_0+q_0k+cj+ajk
=B_j+q_jk
=C_k+r_kj.
}
\]

At the hostile top `R\asymp Q`, both `j` and `k` have length `K`; throughout `R<=Q`, the `k`-length is

\[
K_R=RK/Q\le K.
\]

Let `ell` be either physical prime factor `p` or `t_1` of `b_{j,k}`.

Fix a row `j`. On the unit face `(q_j,b_{j,k})=1`, `ell|b_{j,k}` implies `ell\nmid q_j`. Thus

\[
B_j+q_jk\equiv0\pmod\ell
\]
selects one residue class of `k mod ell`. Since `ell>K^2N^d>K_R` for some fixed `d>0` on a compact cell,

\[
\boxed{\text{each unit row has at most one physical }k\text{ hit for fixed }\ell.}
\]

No prime-distribution theorem is used.

## 7. Column incidence and the target-forced exception

For fixed `k`,

\[
b_{j,k}=C_k+r_kj.
\]

If `ell\nmid r_k`, then `ell|b_{j,k}` selects one `j mod ell`, hence at most one physical `j` when the `j`-length is shorter than `ell`.

But if

\[
ell\mid r_k,
\qquad
\ell\mid b_{j,k},
\]
then the determinant gives

\[
\boxed{\ell\mid N.}
\]

An entire column may then carry `ell`. Thus the literal G563 phrase “at most one j” is false without an exception split.

G593 produced an independent finite algebraic witness:

\[
a=3,\quad c=2,\quad N=10,\quad q_0=1,\quad k=1,\quad \ell=5.
\]

Then `B_0=4`, `r_k=5`, and

\[
b_{j,1}=5+5j,
\qquad q_j=1+3j.
\]

With a `K=2` box, `ell=5>K^2=4`, yet both `j=0,1` have `5|b_{j,1}` while `5\nmid q_j`. The exception is exactly target-forced because `5|N`.

On the primitive face the exceptional columns remain sparse. For fixed target prime `ell`:

- if `ell|a`, `(c,a)=1` implies `ell\nmid r_k` for every `k`;
- if `ell\nmid a`, `ell|r_k=c+ak` selects one `k mod ell`, hence at most one physical `k` because `ell>K_R`.

Therefore the repaired statement is:

\[
\boxed{
\text{ordinary rows/columns are one-incidence fibres; a multi-j column is target-forced and there is at most one such }k\text{ per target prime.}
}
\]

## 8. Nonunit semiprime overlap is target-forced

Now consider the actual nonunit component

\[
(q_j,b_{j,k})>1.
\]

Because the physical coefficient is retained as

\[
b_{j,k}=p t_1,
\]
any common prime `ell` is one of the two physical prime factors. The determinant implies pointwise

\[
\boxed{
ell\mid q_j,\ \ell\mid b_{j,k}\Longrightarrow \ell\mid N.}
\]

The target remains fixed. There is no average over `N`.

On a compact fixed-power high-R cell, `ell>=K^2N^d` and `K` is itself a fixed positive power, so every possible overlap prime is a fixed-positive-power divisor of `N`. Hence there are only `O(1)` possible target primes.

This target-forced nonunit component is distinct from the target-forced full-column exception in Section 7: a column with `ell|r_k,b_{j,k}` may have `ell\nmid q_j` and therefore need not be nonunit.

## 9. Primitive nonunit mean square

At `e=(a,r)=1`, the number of outer `(a,c,k)` states is `asymp AR`, the inner `j`-length is `K`, and the natural affine square diagonal is

\[
\boxed{D_1\asymp ARK.}
\]

Fix one target prime `ell`.

If `ell\nmid a`, the progression `q_0+aj` meets `0 mod ell` at most once since `ell>K`. Thus the overlap contribution is

\[
\mathcal M_{1,\mathrm{nu}}^{(\ell\nmid a)}\ll AR N^{o(1)}.
\]

If `ell|a`, there are `O(A/ell+1)` possible `a`. The exact scale identities give `A/ell` a fixed positive power, so the `+1` is absorbed. Paying the full inner square gives

\[
\mathcal M_{1,\mathrm{nu}}^{(\ell\mid a)}
\ll \frac{A}{\ell}R K^2N^{o(1)}.
\]

Since `ell>=K^2N^d`, this is `<<AR N^{-d+o(1)}`. Summing the `O(1)` target primes,

\[
\boxed{
\mathcal M_{1,\mathrm{nu}}\ll AR N^{o(1)}.
}
\]

Therefore

\[
\frac{\mathcal M_{1,\mathrm{nu}}}{D_1}\ll K^{-1}N^{o(1)}.
\]

On a fixed-power high-R cell this is fixed-power negligible. If `K=N^{o(1)}`, the algebra still puts it below the diagonal by `1/K`, but this alone is not an `N^{-eta}` statement. G593 retains that scope distinction.

## 10. Every determinant-gcd fibre and the reduced step

Let

\[
e=(a,r),
\qquad a=ea_0,
\qquad r=er_0,
\qquad N=eN_0,
\qquad(a_0,r_0)=1.
\]

Solvability forces `e|N`, and the reduced determinant is

\[
\boxed{a_0b-qr_0=N_0.}
\]

The exact Route244/G560 rectangle has

\[
q=q_0+a_0j,
\qquad r_0=c_0+a_0k,
\]

\[
\boxed{J_e\asymp Ke,\qquad K_{R,e}\asymp RK/Q,}
\]

\[
\boxed{\#\text{outer states}\asymp AR/e^2.}
\]

Hence

\[
\boxed{D_e\asymp ARK/e}
\]
is the correct layer diagonal, while the completely trivial layer second moment remains

\[
\boxed{T_e\asymp ARK^2}
\]
independent of `e`.

The modular step after descent is `a_0`, not the physical `a`. Therefore the correct degeneracy split is

\[
\boxed{\ell\mid a_0\quad\text{versus}\quad\ell\nmid a_0.}
\]

A simple diagnostic illustrates why splitting by physical `a` is not invariant: take `e=5,a_0=2`, so `a=10` is divisible by `5`, but `q=q_0+2j` still moves invertibly modulo `5`.

## 11. Small hard gcd fibres: nonunit is below the layer diagonal

Choose fixed `d,g>0` on the compact strict cell such that

\[
\min(P,T_1)\ge K^2N^d,
\qquad
A/K\ge N^g.
\]

Choose

\[
0<\theta<\min(d/4,g/4).
\]

For `e<=N^theta`, every physical overlap prime has `ell>Ke` with fixed margin.

### 11.1 `ell\nmid a_0`

The reduced q-progression meets `0 mod ell` at most once in its length `Ke`. Therefore

\[
\mathcal M_{e,\mathrm{nu}}^{(\ell\nmid a_0)}
\ll \frac{AR}{e^2}N^{o(1)}.
\]

Relative to the correct diagonal,

\[
\boxed{
\frac{\mathcal M_{e,\mathrm{nu}}^{(\ell\nmid a_0)}}{D_e}
\ll \frac1{Ke}N^{o(1)}.
}
\]

### 11.2 `ell\mid a_0`

The number of reduced `a_0~A/e` divisible by `ell` is

\[
\ll A/(e\ell)+1.
\]

For each such `a_0`, the `(c_0,k)` family has size `asymp R/e`. Paying the entire `Ke` inner sum gives

\[
\boxed{
\mathcal M_{e,\mathrm{nu}}^{(\ell\mid a_0)}
\ll
\left(\frac{ARK^2}{\ell}+RK^2e\right)N^{o(1)}.
}
\]

Dividing by `D_e=ARK/e`, the two ratios are

\[
\boxed{eK/\ell}
\]
and

\[
\boxed{Ke^2/A=e^2/(A/K)}.
\]

The choices of `d,g,theta` give

\[
eK/\ell\ll N^{\theta-d+o(1)},
\]

\[
Ke^2/A\ll N^{2\theta-g+o(1)},
\]
so both are fixed-power small.

Thus the nonunit overlap is below the appropriate `D_e`, with a fixed positive margin, on every hard small-gcd fibre.

## 12. Large gcd fibres

For

\[
e>N^\theta,
\]
Route244/G560 already gives the complete physical layer the factor

\[
1/e\le N^{-\theta}.
\]

The entire layer is therefore fixed-power subcritical before a nonunit mean-square theorem is needed.

G593 does **not** promote a fictitious uniform statement that the nonunit square is fixed-power below `D_e` for all arbitrarily large `e`. The repaired whole-family logic is instead:

1. prove the nonunit square below its own diagonal on every small hard `e` layer;
2. delete large `e` as complete physical layers by `1/e`.

This is exactly the scope needed for Route254.

## 13. Target-forced columns on gcd fibres

In reduced coordinates

\[
r_0=c_0+a_0k,
\qquad(c_0,a_0)=1.
\]

For small hard `e`:

- if `ell\nmid r_0`, a fixed column has at most one `j` since `ell>Ke`;
- if `ell|r_0` and `ell|b`, the reduced determinant forces target divisibility (and globally `ell|N`);
- if `ell|a_0`, coprimality gives `ell\nmid r_0`;
- if `ell\nmid a_0`, `ell|r_0` selects one `k mod ell`, hence at most one physical `k` because `K_R<=K<ell`.

So the repaired sparse-column statement survives every hard gcd fibre.

## 14. Sign, semiprime, and neighboring-layer guardrails

- The physical coefficient `b=p t_1` is retained as a two-prime convolution. The cleanup does not replace it by an arbitrary dense sequence.
- The Möbius sign on `q` and the inherited kappa sign are preserved in the packet. No cancellation from those signs is claimed after the positive norm/mean square.
- Proper nonsquarefree `q` is absent on Möbius support because `mu(q)=0`.
- The internal collision `p=t_1` is not deleted by this argument unless its common prime also divides `q`; it remains part of the unit coefficient packet.
- The ordinary `j_1=j_2` square diagonal is retained. This cleanup only removes the target-forced nonunit component.
- The target-forced `ell|r_k,b` full-column exception is not conflated with `(q,b)>1`.
- Fixed adversarial `N` is preserved throughout.

## 15. Comparison with G563 after the independent replay

Only after the above derivations were complete did G593 compare with G563.

G563's main structural intuition survives, but its literal wording needed exactly the repairs already recorded by G576/Route254:

1. its factor-size derivation fixed a special hostile face `sigma_1=3beta-3/2-epsilon`; the correct proof is the full-polytope identities of Section 4;
2. its unqualified “at most one j” column statement fails when the opened prime divides `r_k`; the correct exception is target-forced `ell|N` and sparse;
3. after `e=(a,r)` descent, the progression step is `a_0`, so the modular split must use `ell|a_0`, not physical `ell|a`;
4. the nonunit fixed-power mean-square statement belongs to fixed-power hard `K` cells and small critical gcd fibres; large gcd fibres are deleted whole by `1/e`.

No additional failure of the repaired Route254/G576 statement was found.

## 16. Exact diagnostics

G593 independently checked:

- exact rational high-R closure vertices: 4;
- larger M1 closure without `kappa>=0`: 6 vertices;
- both closures have minima `1/6` and `1/12` for the two factor-size linear forms;
- the two compact-cell margin identities exactly;
- the independent target-column witness `a=3,c=2,N=10,q0=1,k=1,ell=5`;
- row one-hit incidence;
- the reduced-step example showing `a_0`, not `a`, controls the q progression;
- the exact layer scales `outer=AR/e^2`, `D_e=ARK/e`, `T_e=ARK^2`.

These are algebra/bookkeeping diagnostics only, not finite evidence for Goldbach.

## 17. G593 verdict

**PASS / independent hostile confirmation of Route254/G576, with scope clarification only.**

The repaired M1 cleanup is sound on its stated fixed-power high-R component:

- factor-size infima `1/6` and `1/12` are correct over the full high-R M1 polytope;
- opening either physical prime gives one-incidence rows and ordinary columns;
- multi-j columns are precisely target-forced exceptions and remain sparse;
- `(q,b)>1` is target-forced;
- the primitive and all small hard gcd fibres have nonunit mean square below their correct affine diagonals;
- all large gcd fibres are already deleted as complete physical components by `1/e`.

No fixed `K`-power estimate for the remaining genuine unit centered affine mean square is proved. M1 remains OPEN. Goldbach remains OPEN.
