# Route284 — candidate H4 punctured-tau target-gcd descent

Status: **ONE-CHILD PROVED COMPONENT REDUCTION / PARENT-CHECKED after G612.** H4 and Goldbach remain OPEN.

Start from the hostile-certified punctured primitive H4 packet of Route278. On a primitive centered row

\[
kE+an=c,\qquad (a,c)=1,
\]

define

\[
\boxed{d=(E,c),\qquad e=(k,c/d).}
\]

On nonzero squarefree Möbius support one has `d,e` squarefree and `(d,e)=1`. Writing

\[
E=dE_1,\qquad k=e k_2,\qquad n=de n_2,\qquad c=de c_2,
\]

gives the exact descended equation

\[
\boxed{k_2E_1+an_2=c_2}
\]

with

\[
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\qquad (de,E_1n_2)=1.
\]

The physical sign/ratio phase transports exactly:

\[
\mu(E)\mu(n)(k/E)^{i\tau}
=
\mu(e)\mu(E_1)\mu(n_2)
(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
\]

Parent finite verification rechecked the complete descent algebra on 154,352 squarefree solutions.

## Component deletions
For every fixed `eta>0`:

1. packets with
   \[
   \boxed{de\ge Y^\eta}
   \]
   are fixed-power negligible by absolute one-count sparsity;
2. the descended packet re-enters the source-legal Möbius Type-I range when
   \[
   \boxed{\frac d e\ge \frac{E_0^2}{Y}(\log N)^{2B}},
   \]
   and is then arbitrary-log negligible by the already audited Murty–Vatwani / Siebert–Wolke interface.

Thus the one-child candidate hard Type-II survivor may be restricted to

\[
\boxed{de<Y^\eta,
\qquad
 d/e<(E_0^2/Y)(\log N)^{2B}}
\]

plus the primitive reduced-target coprimality conditions above.

## Tau-gauge no-go
For `|\tau|\le (\log N)^D`, the pointwise phase `(k/E)^{i\tau}` can be absorbed reversibly into the legal smooth coefficient class. Therefore a theorem uniform over arbitrary legal smooth weights at fixed punctured `tau` is not intrinsically easier than the corresponding `tau=0` Type-II theorem. Any genuine use of the puncture should retain the **actual Fourier integral in tau** instead of discarding the ratio kernel and seeking pointwise tau cancellation.

This route is a sharpened theorem interface, not a full H4 deletion. It should receive an independent duplicate before hostile certification.
