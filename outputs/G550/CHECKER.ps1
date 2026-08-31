$ErrorActionPreference = 'Stop'

function Assert-Close([decimal]$a, [decimal]$b, [decimal]$tol, [string]$label) {
    if ([math]::Abs([double]($a-$b)) -gt [double]$tol) {
        throw "$label failed: $a vs $b"
    }
}

$cases = @(
    @{name='9/16'; n=9; d=16},
    @{name='23/40'; n=23; d=40},
    @{name='7/12'; n=7; d=12}
)

foreach ($c in $cases) {
    [decimal]$beta = [decimal]$c.n / [decimal]$c.d
    [decimal]$lambda = 2*$beta - 1
    [decimal]$nu = [decimal]1.5 - 2*$beta
    [decimal]$Hexp = $beta - [decimal]0.5

    # Exact power identities used in G550.
    Assert-Close $lambda (2*$Hexp) 0.000000000001 "R=H^2 power identity $($c.name)"
    Assert-Close ($lambda+$nu) ([decimal]0.5) 0.000000000001 "lambda+nu $($c.name)"

    [decimal]$critical = $beta/2 + ([decimal]5/4)*$lambda + ([decimal]3/2)*$nu
    Assert-Close $critical 1 0.000000000001 "Irving equality critical exponent $($c.name)"

    [decimal]$globalCauchy = $beta/2 + [decimal]3/4
    Assert-Close $globalCauchy (1+$lambda/4) 0.000000000001 "global Cauchy excess lambda/4 $($c.name)"

    # Fixed-r Irving completion modulus c ~ R G^2 and dual length c/P.
    [decimal]$cexp = 2 - 2*$beta
    [decimal]$dualexp = 2 - 3*$beta
    [decimal]$dualratio = $dualexp/$cexp
    if ($dualratio -ge ([decimal]5/12)) {
        throw "dual length unexpectedly reaches c^(5/12) at $($c.name): $dualratio"
    }

    # Separate character large-sieve architecture has fixed-power excess.
    [decimal]$charExp = ([decimal]3/2)*$beta + [decimal]1/4
    if ($charExp -le 1) {
        throw "character separate-moment exponent is not supercritical at $($c.name)"
    }

    Write-Output ("beta={0} lambda={1:N9} nu={2:N9} critical={3:N9} globalCauchy={4:N9}=1+lambda/4 dual/c={5:N9} char={6:N9}" -f $c.name,$lambda,$nu,$critical,$globalCauchy,$dualratio,$charExp)
}

# Endpoint exact integer cross-checks.
# beta > 7/13 is equivalent to (2-3 beta)/(2-2 beta) < 5/12.
foreach ($c in $cases) {
    if (13*$c.n -le 7*$c.d) { throw "5/12 dual-threshold cross-check failed at $($c.name)" }
}

Write-Output 'PASS: equality exponents, global-positive-Cauchy excess, modern-completion scale mismatch, and separate-character supercriticality verified.'
Write-Output 'Log ledger: restricting residual r to J fixed macroscopic prime factors gives a linear Irving-triangle density factor (log N)^(-J); after the inherited full-restoration bound N Z^(-1/4) L^C0 this becomes N Z^(-1/4) L^(C0-J).'
