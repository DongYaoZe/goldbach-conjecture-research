# G703 PROVISIONAL — strict-blind U1 Stage-A constant material-residue projection

Date: 2026-08-31
Durable child: `goldbach-g703-260831`
Logical session: `s_46ad6dfda53914c0da62e514`

**STRICT BLIND:** written before reading `outputs/G688`, Route347, Route352, or any derivative thereof.

## Verdict

Starting only from hostile-certified Route342 and its pre-fence ancestry, the finite low-prime affine singular product has a nontrivial **constant projection** on the exact primitive material residue space. Therefore deleting every nonconstant local/Ramanujan mode does **not** delete the Stage-A arithmetic main: a same-order signed volume survives.

Fix bounded nonzero `c=k/e`. The large character prime `n` is already conditioned and is omitted from the low-prime set. For a finite set `P` of unconditioned low primes, define the exact primitive material residue space by CRT from the local spaces below.

For odd `p`:

- if `p|c`, `(AB,C)=1` forces `A,B` both units modulo `p`, so
  `Omega_p(c)=(F_p^*)^2`;
- if `p∤c`, `(A,B)=1` gives
  `Omega_p(c)=F_p^2\{(0,0)}`.

At parity, because the giant primes and `n` are odd and `Ap1-Bp2=cn`:

- if `2|c`, `(AB,C)=1` forces `(A,B)=(1,1) mod 2`;
- if `2∤c`, exact parity of the affine equation forces `(A,B)=(0,1)` or `(1,0) mod 2`.

Thus `sigma_2=2` is deterministic on every populated primitive material residue.

For odd `p`, the Route342/316 local factor is

`p/(p-1)` when `p|ABC`, and `p(p-2)/(p-1)^2` otherwise.

## Exact one-prime constant projection

If odd `p|c`, the factor is constant:

`mu_p(c)=p/(p-1)`, `Var_p=0`.

If odd `p∤c`, under the uniform primitive material measure:

- `p|AB` occurs on exactly `2(p-1)` of the `p^2-1` primitive pairs, hence probability `2/(p+1)`;
- both `A,B` are units with probability `(p-1)/(p+1)`.

Therefore

`mu_p(c)=E sigma_p = p^2/(p^2-1)`.

Writing `I_p=1_{p|AB}` on the primitive material space gives the exact centered form

`sigma_p-mu_p = [p/(p-1)^2] * [ I_p - 2/(p+1) ]`.

Hence

`Var_p = 2 p^2 / ((p-1)^3 (p+1)^2)`

and the relative centered variance is

`Var_p/mu_p^2 = 2/(p^2(p-1))`.

At `p=2`,

`mu_2=2`, `Var_2=0`.

## Finite-product projection and variance

CRT makes the exact primitive material residue measure a product measure. Therefore for the finite low-prime product

`S_P(A,B;c)=prod_{p in P} sigma_p(A,B,cn)`

its constant projection is

`K_P(c)= 2^{1_{2 in P}} * prod_{p in P,p>2,p|c} p/(p-1) * prod_{p in P,p>2,p∤c} p^2/(p^2-1)`.

Every factor is `>1`; in particular, if parity is retained then `K_P(c)>=2`.

For variable odd primes `V={p in P:p>2,p∤c}`, normalize

`X_p=(sigma_p-mu_p)/mu_p`, so `E X_p=0` and `E X_p^2=2/(p^2(p-1))`.

Then exactly

`S_P = K_P(c) * prod_{p in V}(1+X_p)`.

The subset products `prod_{p in J} X_p` are mutually orthogonal under the CRT product measure. Thus

`Var(S_P)=K_P(c)^2 * ( prod_{p in V}(1+2/(p^2(p-1))) - 1 )`.

This is the exact centered local variance of the finite product.

## Parity contribution

Parity is not a fluctuating mode here. It contributes the deterministic factor `2`, hence an exact `+1` to `S_P-1`, with zero local variance. This is the first constant material-residue projection.

Even if parity were separately conditioned away, every retained odd low prime still has mean strictly bigger than one. Therefore the constant-projection obstruction is not purely a parity artifact.

## Consequence for Stage A

Expanding the product in its orthogonal centered local modes,

`S_P = K_P(c) + K_P(c) * sum_{empty != J subset V} prod_{p in J} X_p`.

If a hypothetical theorem deletes **all nonconstant** local/Ramanujan modes, the arithmetic correction does not vanish. Since the uniform model subtracts `1`, the surviving constant material-residue contribution is

`(K_P(c)-1) * sum_{omega:k/e=c} W_omega V_{E,omega}`.

For fixed `P,c`, `K_P(c)-1` is a positive fixed constant (at least `1` when parity is retained). Hence this survivor is of the same analytic order as the signed physical volume itself. It cannot be removed by positive local-mode estimates.

## Exact remaining Stage-A theorem

After all nonconstant low-prime/Ramanujan modes are controlled, the remaining theorem is a **signed constant-material-residue projection estimate**. A sufficient form is: for some fixed `delta>0`, uniformly for fixed adversarial even `N`, every fixed bounded nonzero `c=k/e`, and every fixed normalized U1 prime-residual cell,

`| sum_{omega:k/e=c} W_omega V_{E,omega} | << Q0 P (log N)^(-4-delta)`.

Equivalently one may keep the exact constant multiplier and require

`| (K_P(c)-1) sum_{omega:k/e=c} W_omega V_{E,omega} | << Q0 P (log N)^(-4-delta)`.

The theorem must retain the physical one-count/root-number/material coefficient `W_omega` before positivity. Route335 supplies no free algebraic logarithm, so this zero-mode signed cancellation is a genuine Stage-A obligation.

## Classification

- local primitive residue spaces: **proved_lemma** from exact gcd/parity conditions;
- local means and variances: **proved_lemma** by exact counting;
- finite product constant projection and variance: **proved_lemma** by CRT/product measure;
- parity factor `2`, variance `0`: **proved_lemma**;
- all nonconstant modes removed still leaves `(K_P(c)-1)` signed volume: **proved_lemma**;
- signed zero-mode fixed-log saving: **open**;
- whole U1 / Goldbach: **open**.

No Lean/lake. No push. Goldbach remains OPEN.
