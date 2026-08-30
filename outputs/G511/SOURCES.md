# G511 source ledger

Date: 2026-08-31

## Project inputs

- `outputs/G496/RESULT.md` — hostile repair defining the exact low-conductor obstruction `E_<K`.
- `outputs/G496/TRACE.md` — conductor decomposition and induced-character multiplicity audit.
- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md` — repaired parent statement.
- `synthesis/PARENT_ROUTE_197_hostile_certified_M1_short_frequency_resonance.md`.
- `outputs/G460/RESULT.md` and `outputs/G454/RESULT.md` — hostile M1 geometry and tensorized coefficient form.

## Literature checked

1. WeiLi Yao, *A Barban-Davenport-Halberstam theorem for integers with fixed number of prime divisors*, Science China Mathematics 57 (2014), 2103–2110, DOI 10.1007/s11425-013-4748-0.
   - Publisher PDF endpoint inspected: `https://cdn.sciengine.com/doi/pdf/623c3bb11a8a424c8be8b1e67866bf49`.
   - Theorem 1.1: for the characteristic function `f_k(n)=1_{Omega(n)=k}`, and any `A>0`, there is `B=B(A)` such that for `Q <= x (log x)^(-B)` the total progression variance `S(x;Q,k)` is `<< pi_k(x)^2 (log x)^(-A)`.
   - The proof explicitly decomposes imprimitive characters into primitive conductors and retains the local `(n,q)=1` condition.
   - This is an arbitrary-log saving theorem, not a random-scale `xQ` theorem in the small-modulus range relevant to G511.

2. Alessandro Zaccagnini, lecture/survey notes *Additive problems with prime variables* (cached as `sources/zaccagnini_circle_gallagher.pdf`). Section 6.1, Lemma 6.3 records Gallagher's prime-number theorem in the Montgomery–Vaughan form, including an explicitly modified exceptional-character term and the range `exp(sqrt(log N)) <= P <= N^{c_3}` for some absolute `c_3>0`.

3. Olivier Ramaré, *Chennai Lectures 2010* (cached as `sources/ramare_chennai_gallagher.pdf`). Chapter 11:
   - Theorem 11.1: Landau–Page zero-free region, with at most one exceptional real primitive character in the stated region.
   - Theorem 11.2: Gallagher prime-number theorem, summing primitive-character prime errors; hypothesis `Q^{a_0} <= x/Q <= h <= x`, with effective but unspecified absolute `a_0`, and an exceptional zero term treated separately.

The literature statements above are used only at their stated interfaces. No claim is made that their unspecified constants fit the limiting G511 balance unless the hypotheses can be verified from the M1 exponent ledger.
