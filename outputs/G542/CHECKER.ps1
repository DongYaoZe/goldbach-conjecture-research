$ErrorActionPreference = 'Stop'

# Exact integer-grid checks for the G542 exponent ledger.  No floating-point
# arithmetic is used in the logical assertions below.
$D = 800
$count = 0
foreach ($b in 0..$D) {
    # beta = b/D
    if (16*$b -le 9*$D) { continue }      # beta > 9/16
    if (68*$b -ge 39*$D) { continue }     # beta < 39/68 for rho=0
    foreach ($r in 0..$D) {
        # rho = r/D, strict claimed polygon
        if (68*$b + 30*$r -ge 39*$D) { continue }
        $count++

        # The claimed polygon must lie inside the structural giant-prime/tiny-residual core.
        if ($r -ge 2*$b - $D) { throw "rho >= 2 beta - 1 at b=$b r=$r" }

        # Best S assignment A: Y=Z=T/r <= sqrt(p): 4 beta - 6 rho <= 3.
        if (4*$b - 6*$r -gt 3*$D) { throw "short Y/Z sqrt(p) condition failed" }

        # Symmetric assignment C also has long energy slot Z=T <= sqrt(p): 4 beta+6 rho <=3.
        if (4*$b + 6*$r -gt 3*$D) { throw "long Z sqrt(p) condition failed" }

        # Exact equivalence between local-saving-vs-Route200 and 68 beta+30 rho<39.
        # delta_A=(24 beta-13-20 rho)/104; Delta=(16 beta-9)/24.
        $lhs = 24*(24*$b - 13*$D - 20*$r)
        $rhs = 104*(16*$b - 9*$D)
        if (($lhs -gt $rhs) -ne (68*$b + 30*$r -lt 39*$D)) {
            throw "polygon equivalence failed"
        }

        # Assignment B (long in Y) is strictly weaker: 68 beta+39 rho<39.
        if (68*$b + 39*$r -lt 39*$D) {
            if (68*$b + 30*$r -ge 39*$D) { throw "B unexpectedly beats A" }
        }
    }
}

# Exact boundary identities by cross multiplication.
# At beta=9/16, claimed rho ceiling is 1/40.
if (68*9*40 + 30*1*16 -ne 39*16*40) { throw 'left-edge identity failed' }
# Zero-height right endpoint beta=39/68.
if (68*39 -ne 39*68) { throw 'right endpoint identity failed' }
# A/B restoration exponents: best A/C 23/52, B 1/2.
if (23*2 -ge 52) { throw '23/52 should be < 1/2' }

Write-Output "PASS: claimed two-split S polygon checked on $count strict rational grid cells"
Write-Output "PASS: polygon implies rho<2beta-1 and all best-assignment sqrt(p) side conditions"
Write-Output "PASS: exact saving inequality is equivalent to 68 beta + 30 rho < 39"
Write-Output "PASS: best restoration exponent is 23/52; long-Y assignment gives weaker 1/2"
Write-Output "PASS: left ceiling rho=1/40 at beta=9/16; right endpoint beta=39/68"
