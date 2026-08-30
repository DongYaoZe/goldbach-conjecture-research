# Parent Route 020 — `nu=1/5` direct semiprime mismatch for Goldbach-size residues

Date: 2026-08-29

Status: **[proved theorem-hypothesis mismatch after G50 hostile audit]**. The original draft used the word “universal” too broadly. G50 found and repaired the missing residue-size dependence. The result needed by the Goldbach route survives: for a Goldbach-sized residue `|a|=x^{1+o(1)}`, Lichtman's underlying `MainProp` cannot directly accept any squarefree semiprime modulus box of total exponent `T>1/2` at convolution length `nu=1/5`, no matter how the two prime factors are assigned or bundled among the three modulus slots. This is only a black-box/direct-transfer mismatch, not an impossibility theorem for other dispersion decompositions.

G50 audit: `outputs/G50/RESULT.md`, SHA-256 `8910ca52c7bb457cb28a69ef92f24961ba5e20d867aa663d5ec2f098b2829f22`.

Primary source: Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522, Proposition `MainProp`.

## 1. Exponent form with residue size retained

Write

\[
N=x^\nu,\qquad Q_1=x^{u_1},\qquad Q_2=x^{u_2},\qquad Q_3=x^{u_3},
\]

and write the residue size as

\[
|a|=x^{\rho+o(1)},\qquad 0\le \rho\le1.
\]

With the Kim--Sarnak exponent

\[
\theta=\frac7{32},
\]

and ignoring only the fixed positive epsilon slack, `MainProp` requires

\[
u_1<\nu,
\tag{A}
\]

\[
2\nu+u_2+2u_3<1,
\tag{B}
\]

\[
\rho\theta+\nu+u_1+5u_2+2u_3<2,
\tag{C}
\]

and

\[
2\theta(\nu+u_3-u_2)+\nu+u_1+5u_2+2u_3<2.
\tag{D}
\]

The well-factorable convolution architecture must cover the interior length

\[
\boxed{\nu=\frac15}.
\]

For Goldbach, the reflected residue is target-sized, so the relevant value is

\[
\boxed{\rho=1}.
\]

## 2. Exhaustive direct semiprime slot audit at `rho=1`

Let

\[
q=pr\asymp x^T,
\qquad T>\frac12,
\]

with `p,r` prime. A direct insertion into `Delta(q_1q_2q_3)` can use either two nontrivial slots (one prime in each) or one nontrivial slot (the whole product `pr` in one slot). For squarefree `pr` these are exhaustive: each `q_i` is one of `1,p,r,pr`.

G50 solved the exact zero-slack linear programs for all six possible nontrivial supports. At `rho=1` the supremal total modulus exponents are

| nontrivial slots | supremum of `T=u_1+u_2+u_3` |
|---|---:|
| `Q1` | `1/5` |
| `Q2` | `253/800` |
| `Q3` | `3/10` |
| `Q1,Q2` | `381/800` |
| `Q1,Q3` | `1/2` |
| `Q2,Q3` | `541/1280` |

Every value is at most `1/2`; the strict source inequalities exclude the boundary as well. Therefore

\[
\boxed{
\rho=1,\ \nu=1/5
\quad\Longrightarrow\quad
\text{no direct semiprime slot configuration with }T>1/2.
}
\tag{GSP}
\]

The original parent proof explicitly derived the three two-slot cases. G50 added the three bundled one-slot cases and independently checked all constraints with exact rational arithmetic.

## 3. Simple derivations for the three separated-prime cases

At `rho=1`, condition (C) becomes

\[
u_1+5u_2+2u_3<2-\frac15-\frac7{32}=\frac{253}{160}.
\]

### `Q2` trivial

Here `T=u_1+u_3`. From (A), `u_1<1/5`; from (B), `u_3<3/10`. Hence

\[
T<\frac12.
\]

### `Q3` trivial

Here `T=u_1+u_2`. Using (A) and (C),

\[
T<\frac{253}{800}+\frac45u_1
<\frac{381}{800}<\frac12.
\]

### `Q1` trivial

Here `T=u_2+u_3`. If `T\ge1/2`, (B) implies `u_3<1/10` and hence `u_2>2/5`, so

\[
5u_2+2u_3>2,
\]

contradicting (C), whose right side is only `253/160<2`.

The fourth spectral condition (D) only shrinks these regions further.

## 4. G50 correction: the mismatch is not residue-universal

The original Route020 wording suppressed `rho`. This was too broad.

For the `Q1,Q2` support with `u_3=0`, the zero-slack maximum is

\[
T_{12}^{\max}(\rho)
=
\frac{13}{25}-\frac{7\rho}{160}.
\tag{1}
\]

It equals `1/2` at

\[
\boxed{\rho=\frac{16}{35}}.
\tag{2}
\]

Thus the same exponent geometry excludes every beyond-square-root direct semiprime support whenever

\[
\rho\ge\frac{16}{35},
\]

in particular at the Goldbach value `rho=1`, but not for all smaller residues.

G50 gave an exact strict counterexample to the unqualified statement at `rho=0`:

\[
\epsilon=\frac1{1000},\quad
u=\frac15,\quad
(u_1,u_2,u_3)=\left(\frac{19}{100},\frac{63}{200},0\right),
\]

so

\[
T=\frac{101}{200}=0.505>\frac12,
\]

while all four source inequalities hold strictly. Therefore the phrase “universal semiprime mismatch” must always be read with the large-residue hypothesis; it is false as an unrestricted theorem about all residue sizes.

## 5. Why artificial factor splitting does not evade the direct mismatch

For squarefree `q=pr`, a literal `MainProp` insertion requires positive integers

\[
q_1q_2q_3=pr.
\]

Unique factorization leaves only `1,p,r,pr` in the slots. One cannot split a prime into two nontrivial integer factors. Choosing dyadic slot bounds much larger than the actual factors also does not help: after dyadic localization the invoked `Q_i` are the actual factor scales, and every displayed left side is monotone increasing in each positive slot exponent.

A *different proof decomposition* can of course introduce extra variables. Route020 does not exclude that; it excludes only direct use of the existing convolution proposition on the semiprime modulus itself.

## 6. Why `nu=1/5` matters, and what it does not prove

Lichtman's stated WellFactorable Type-II architecture covers

\[
x^\epsilon\le N\le x^{1/3+\epsilon},
\]

so `N=x^{1/5}` is an interior component that a direct replacement modulus class must handle.

This does **not** mean every conceivable Goldbach proof must expose a `nu=1/5` component. A different Heath-Brown/Vaughan decomposition, moving one modulus prime into another summation variable, a two-factor dispersion theorem, or cancellation across parity layers may avoid this exact geometry.

Thus `(GSP)` is a theorem-hypothesis mismatch certificate, not a parity impossibility theorem.

## 7. Relation to Route019

Route019's dangerous semiprime layer arises from

\[
(\Lambda*\mu)(d)=-\mu(d)\log d.
\]

For `d=pr`, `mu(d)=+1`, so the negative semiprime coefficient is genuine. Its reflected AP residue is of Goldbach size, hence `rho=1`. The repaired Route020 therefore still rules out the naive step

> “expand the dangerous layer into explicit two-prime moduli and directly feed those boxes into Lichtman's existing `MainProp` / WellFactorable black box.”

What remains open is a different two-factor large-residue theorem, a proof exploiting the support `d=pr` before the MainProp factorization stage, or genuine cancellation involving neighboring Möbius-parity layers.

## 8. Classification

- MainProp exponent inequalities (A)--(D): **primary-literature hypotheses**;
- `nu=1/5` belongs to the architecture's required convolution range: **verified**;
- exhaustive one-/two-slot semiprime maxima at `rho=1`: **proved_lemma / G50 hostile-audited**;
- direct beyond-square-root semiprime insertion fails for Goldbach-sized residue: **proved theorem-hypothesis mismatch**;
- the same statement for every residue size: **refuted**;
- exact residue threshold from the Q1-Q2 geometry: **`rho=16/35`**;
- a different semiprime-support or dispersion decomposition can never work: **not claimed**;
- Goldbach conjecture: **open**.
