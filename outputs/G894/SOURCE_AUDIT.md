# G894 SOURCE_AUDIT

Date: 2026-09-01

## Positive primary/current source interfaces

### Jared Duker Lichtman

Local primary archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`

Directly re-read from `primesAPGold2.tex`:

- Proposition 3.2, divisor function in progressions;
- Lemma 4.1, divisor-function residue-class bound;
- Lemma 4.2, separation of variables from inequalities;
- Lemma 4.3, Siegel--Walfisz maintenance after divisor truncation;
- Proposition 5.2, well-factorable estimate for convolutions;
- Proposition-5.2 proof tail-removal/normalization step;
- anatomy function defining the three branches of `vartheta(s)`;
- modified Iwaniec linear-sieve weights / well-factorability statement.

Audit conclusion: the primary theorem interfaces support the repaired Proposition 4.5^R architecture used by G851 and impose no special `L<=125/221` cap. The relevant range remains strict and is applied on compact subranges.

### James Maynard

Primary text copy:

`outputs/G38/maynard_2006.07088.txt`

SHA-256:

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`

Directly re-read Proposition 5.2 and its proof. The proof separates the two large variables into independent intervals and then smooths them separately; the stated one-log modification is therefore repeatable/two-variable-Abel compatible at a fixed logarithmic cost. No `125/221` support restriction occurs here.

### Runbo Li

Published PDF:

`outputs/G806/sources/li_2026_published.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`

Theorem 1.1 was re-extracted and states the fixed-even-target lower coefficient

`D_{1,2}(N) >= 1.9728 C(N) N/(log N)^2`.

G894 uses this as a published literature theorem, not an internally reproved sieve theorem.

## Audit target, not positive literature

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, August 2026 preprint.

The current source-status check performed for G894 found no correction/withdrawal replacement superseding the manuscript under audit. The preprint itself is not treated as established literature; G894 audits the repaired reconstruction against primary Lichtman/Maynard interfaces.

## Frozen project evidence revalidated

```text
G856 a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5
G851 3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988
G854 2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345
G855 57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a
```

All matched their sidecars and were read-only at G894's gate.

## Source-audit conclusion

No primary theorem interface forces a wall below `L<29/50`. The only theorem-level support wall presently available is the strict repaired-transfer condition `rho>21/50`, i.e. `L<29/50`. G856's coefficient extension survives after adding the omitted `sigma(L)<L/3` check and explicitly reselecting compact endpoint/source parameters.
