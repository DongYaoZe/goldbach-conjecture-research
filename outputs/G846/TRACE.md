# G846 TRACE — hostile source/interface audit of G805

Date: 2026-09-01
Durable child: `goldbach-g846-260901`
Logical session: `s_ec4a96fae60a6eb931eae856`

## 0. Binding / protocol

Started a durable Local Shell session and Goal plan before substantive work. Bound the registered child successfully:

```text
goldbach-g846-260901 session=s_ec4a96fae60a6eb931eae856
```

Read `tasks/G846.md`, `00_RESEARCH_PROTOCOL.md`, `CURRENT_FRONTIER.md`, then G805 task/result/trace. Constraints retained: fixed adversarial even `N`; no target averaging; no sign reuse after positivity; primary-source audit for positive external theorems; no Lean/lake; no push; only `outputs/G846` writable.

At dependency gate, G824 and G830 were still active according to the maintained frontier. They were not read and are not used anywhere in G846.

## 1. G805 object reconstructed

G805 claims for fixed `1<a<2`

```text
B_a(N) <= [8(2-a-log(a-1))+o(1)] C(N) N/log^2 N.
```

The proof architecture is:

1. `b=a-1`, `beta=b/(1+b)`, `R0=N^beta`;
2. split actual bad condition at `R0`;
3. for fixed prime `r`, keep `q` prime and sieve only `p=N-rq`;
4. use classical Bombieri--Vinogradov at level `1/2` for moduli in the one-dimensional upper sieve;
5. prove the `r<R0` branch lower-order;
6. integrate the main branch and get `2-a-log(a-1)`.

## 2. Primary/current source reads

Direct local primary/current source read:

- `outputs/G763/sources/1+1.9v2.tex`, SHA-256 `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.
- Inspected its displayed Bombieri--Vinogradov formula, linear-sieve functions `F,f`, and standard linear-sieve statement.

Current web/source status checks:

- E. Bombieri, *On the large sieve*, Mathematika 12 (1965), 201--225, DOI `10.1112/S0025579300005313`; current Wiley/Cambridge publisher record located.
- H. Iwaniec, *A new form of the error term in the linear sieve*, Acta Arith. 37 (1980), 307--320, DOI `10.4064/aa-37-1-307-320`; current IMPAN record located.
- Search extraction of Iwaniec's primary PDF shows the original theorem assumes the dimension product hypothesis `Omega_1`, not the stronger convenient prime-density equality printed in Li--Liu's streamlined lemma.
- Li--Liu arXiv `2606.05224v2` current record checked. No targeted correction/withdrawal affecting these interfaces was found.

For the published comparison lower bound, directly read cached primary publication text:

- `outputs/G806/sources/li_2026_published.txt`, SHA-256 `0fade8073277a75622d8cbd0de86fe027e3c2c20d0b464b194c2eace2738776c`.
- It states Runbo Li's Theorem 1.1 with coefficient `1.9728` and the same `C(N)` normalization.

G806's frozen hostile audit is used only to preserve the project's `literature` classification and numerical-certification caveat for `1.9728`.

## 3. Main source/interface defect found

G805's sieve-prime set is

```text
P_{N,r} = {ell>2 : ell does not divide N r}.
```

For these primes the local density is `1/(ell-1)`.

Li--Liu's displayed convenient standard-sieve lemma assumes an equality of the form

```text
sum_{z1<=ell<z2, ell in P} omega(ell)/ell
 = log(log z2/log z1) + O(1/log z1).
```

Deleting all prime divisors of the adversarial fixed `N` makes this equality an unnecessarily awkward uniform source interface: the omitted reciprocal-prime mass depends on the factorization of `N`.

The repair is immediate from Iwaniec's original theorem. It only requires the upper product condition

```text
V(z1)/V(z2) <= (log z2/log z1)(1+K/log z1).
```

The reciprocal ratio for G805 is a product of factors `(ell-1)/(ell-2)>1` over the kept primes. Deleting primes dividing `Nr` removes factors greater than one and therefore only decreases the ratio. The full odd-prime product satisfies the usual dimension-one Mertens bound with absolute `K`. Thus the original Iwaniec theorem applies uniformly.

Classification: real source/interface repair; coefficient unaffected.

## 4. Exact BV normalization repair

For fixed `r not dividing N` and squarefree `d` supported on `P_{N,r}`:

```text
|A_{r,d}(X)| = pi(X; d, N*r^{-1}).
```

The exact clean sieve mass is

```text
mathfrak X = pi(X),
omega(d)/d = 1/phi(d),
E_r(X;d)=pi(X;d,N*r^{-1})-pi(X)/phi(d).
```

This matches the displayed BV theorem exactly. G805's use of `Li(X)` in the prose is asymptotically harmless but unnecessary.

Because BV takes the maximum over all reduced residue classes, the moving residue `N*r^{-1}` costs nothing and its implied constant is independent of `r`.

## 5. Coefficient 8 re-derived

Take

```text
D = X^(1/2) log(X)^(-B),
z = D^(1/2),
s=2.
```

Then `F(2)=e^gamma` and

```text
V_{N,r}(z)
 <= (2 e^{-gamma}+o(1)) C(N) ((r-1)/(r-2))/log z.
```

Since `pi(X)~X/log X` and `log z=(1/4+o(1))log X`, the fixed-r main term is

```text
(8+o(1)) C(N) ((r-1)/(r-2)) X/log^2 X.
```

No hidden factor two was found.

## 6. Remainder sum over r

Main branch `R0<r<=sqrt N`, `X_r=N/r`:

```text
sum_r X_r/log^A X_r
 <<_a N/log^A N * sum_{N^beta<r<=N^1/2, r prime} 1/r
 <<_a N/log^A N.
```

Thus separately invoking uniform BV for each `r` does not introduce a `pi(sqrt N)` loss.

Lower power-sized branch `N^(beta/2)<r<=R0`, `X_r=r^(1/b)`:

```text
sum_r X_r/log^A X_r <<_a N/log^(A+1) N.
```

Both are negligible for sufficiently large fixed `A`.

## 7. Lower bad region and endpoint repairs

Verified exact branch identity

```text
beta=(a-1)/a,
R0^(1+1/(a-1))=N.
```

For `r<=N^(beta/2)`, even discarding primality of `p` gives `N^(1/2+o(1))`.

For the remaining lower branch, the fixed-r sieve main terms sum to `O_a(N/log^3 N)`. Therefore the true bad representations below the nominal `N^beta` cutoff are coefficient-negligible.

Minor wording repairs:

- define `q<N/r` (or remove the exact `q=N/r` endpoint) so `p=0` never enters the sequence; cost `O(1)`;
- G805's statement that every prime `p<z` is automatically removed by the sieve is too broad when `p` lies among deliberately omitted local primes; instead globally strip all target `p<z_max` before the sieve and restore them by canonical uniqueness;
- `r|N` contributes at most `O(omega(N))`, including `r=2`.

All are coefficient-neutral.

## 8. One-count/sign audit

- Physical orientation `r<=q` gives one canonical factorization.
- Dropping `q>=r` is a positive enlargement only.
- `r=q` remains one count.
- No negative sieve/Buchstab/Mobius sign is recycled after positivity.
- BV absolute errors are used once.

No chronology defect found.

## 9. Uniformity repair

The theorem should write `o_a(1)`, not an unqualified global `o(1)` if one wants hostile precision.

For each fixed `a in (1,2)`, all nontrivial sieve applications have `X_r>=N^c(a)`; therefore PNT, Mertens, sieve and BV errors are uniform in `r`. Uniformity also holds simultaneously on compact subintervals of `(1,2)`. No uniform limit as `a->1+` is claimed.

## 10. Exact coefficient checker

Wrote dependency-free `checker.py` using `fractions.Fraction` and the exact atanh expansion

```text
-log x = 2 sum_{n>=0} y^(2n+1)/(2n+1), y=(1-x)/(1+x),
```

with an explicit positive geometric tail bound.

Final output:

```text
K(1.9) interval:
1.642884125262610409820007846714502386448962983866192580511513869540672
1.642884125262610409820007846714502386448962983866192580511513869540672
K(a_lo)-1.9728 interval:
1.262733195436704760355987527296697352316884744834833521413249413248577E-10
1.262733195436704760355987527296697352316884744834833521413265606254562E-10
K(a_hi)-1.9728 interval:
-4.457615928697010836307181756001853736094231045029813948465122295685556E-11
-4.457615928697010836307181756001853736094231045029813948464960365626531E-11
Omega_1 omission monotonicity cases= 8192
G846 CHECKER PASS
```

Thus independently:

```text
1.88057742355 < a_BV < 1.88057742356.
```

Finite omission tests are only diagnostic; the Omega_1 repair is proved factorwise.

## 11. Final audit disposition before sealing

- Main coefficient: PASS.
- Fixed-r prime-preserving sieve: PASS after source-interface repair.
- Exact BV theorem/residue uniformity: PASS.
- Summation over r: PASS.
- Dimension/local factors: PASS using Iwaniec Omega_1 formulation.
- Small-p/r|N/zero endpoint: minor repairs only.
- True sub-threshold bad region: PASS.
- One-count/sign chronology: PASS.
- Uniformity: write `o_a(1)`.

Overall:

```text
G805 = REPAIR AND ACCEPT.
K_BV(a)=8(2-a-log(a-1)) survives unchanged.
Goldbach remains OPEN.
```

## 12. Sealing / completion

- `checker.py` passed from `outputs/G846` after one harmless earlier invocation from the workspace root used the wrong relative path; that failed invocation did not modify files.
- `git status --short -- outputs/G846` showed only the owned untracked output directory; `git diff --check -- outputs/G846` was clean.
- `secret_scan` over `outputs/G846/**` returned zero findings.
- `RESULT.md` was frozen read-only.
- Frozen RESULT SHA-256: `674fa1557e8942e4e9e336c21c20c10034ca37a4f609790750faeaca910868dd`.
- `RESULT.sha256` records that hash.
- LWS `child-complete` succeeded for `goldbach-g846-260901`, returning `durable_task_status=completed` and `legacy_task_state=COMPLETED`.
- No Lean/lake command was run. No push was performed. Goldbach remains OPEN.
