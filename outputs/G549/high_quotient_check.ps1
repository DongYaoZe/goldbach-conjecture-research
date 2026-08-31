$ErrorActionPreference = 'Stop'

function Assert-True([bool]$Condition, [string]$Message) {
    if (-not $Condition) { throw "ASSERTION FAILED: $Message" }
}
function GCD([int64]$a, [int64]$b) {
    $a=[math]::Abs($a); $b=[math]::Abs($b)
    while($b -ne 0){ $t=$a % $b; $a=$b; $b=$t }
    return $a
}
function LeastQ0([int64]$N,[int64]$a,[int64]$r){
    for($q=0;$q -lt $a;$q++){
        if((($q*$r+$N) % $a) -eq 0){ return [int64]$q }
    }
    throw "no q0"
}

$cases=0
foreach($N in @(30,42,70,102)){
  foreach($a in 5..17){
    foreach($r in 20..45){
      if((GCD $a $r) -ne 1){ continue }
      $q0=LeastQ0 $N $a $r
      $c=$r % $a
      $k=[int64](($r-$c)/$a)
      $q0c=LeastQ0 $N $a $c
      Assert-True ($q0 -eq $q0c) "q0 must depend only on r mod a"
      $B0=[int64](($N+$q0c*$c)/$a)
      foreach($j in 1..4){
        $q=[int64]($q0+$j*$a)
        Assert-True ((($N+$q*$r) % $a) -eq 0) "affine q must preserve determinant congruence"
        $b=[int64](($N+$q*$r)/$a)
        $Bj=[int64]($B0+$j*$c)
        Assert-True ($b -eq $Bj+$q*$k) "2D lift b_jk=B_j+q_j k"
      }
      foreach($j1 in 1..3){
        foreach($j2 in ($j1+1)..4){
          $q1=[int64]($q0+$j1*$a); $q2=[int64]($q0+$j2*$a)
          $b1=[int64](($N+$q1*$r)/$a); $b2=[int64](($N+$q2*$r)/$a)
          Assert-True (($q1*$b2-$q2*$b1) -eq $N*($j1-$j2)) "opened j-square determinant shift"
          $Delta=[int64]($j2-$j1)
          Assert-True (($q2*$b1-$q1*$b2) -eq $N*$Delta) "factorized determinant orientation"
          Assert-True (($q2-$q1) -eq $Delta*$a) "q difference relation"
          Assert-True (($b2-$b1) -eq $Delta*$r) "b difference relation"
        }
      }
      $cases++
    }
  }
}
Assert-True ($cases -gt 100) "enough affine test cases"

# Mean-square normalization algebra: A=Q/K.
$Q=1200.0; $K=12.0; $A=$Q/$K; $R=$Q; $H=7.0; $delta=0.4
$trivial=$H*$A*$R*$K
Assert-True ([math]::Abs($trivial-$H*$Q*$R) -lt 1e-8) "H A R K = H Q R"
$meanSquare=$A*$R*[math]::Pow($K,2-$delta)
$cauchy=$H*[math]::Sqrt($A*$R)*[math]::Sqrt($meanSquare)
$target=$H*$Q*$R*[math]::Pow($K,-$delta/2)
Assert-True ([math]::Abs($cauchy-$target)/$target -lt 1e-12) "mean-square K saving transfers as K^{-delta/2}"
$randomMS=$A*$R*$K
$randomCauchy=$H*[math]::Sqrt($A*$R)*[math]::Sqrt($randomMS)
$randomTarget=$H*$Q*$R/[math]::Sqrt($K)
Assert-True ([math]::Abs($randomCauchy-$randomTarget)/$randomTarget -lt 1e-12) "random mean-square scale gives K^{-1/2}"

# BC deficit ledger from G533.
$uLo=1.0/7.0; $uHi=1.0/6.0
$dLo=(22*$uLo-1)/20; $dHi=(22*$uHi-1)/20
Assert-True ([math]::Abs($dLo-3.0/28.0) -lt 1e-12) "BC lower deficit is 3/28"
Assert-True ([math]::Abs($dHi-2.0/15.0) -lt 1e-12) "BC upper deficit is 2/15"
$thetaLo=$dLo/$uLo; $thetaHi=$dHi/$uHi
Assert-True ([math]::Abs($thetaLo-0.75) -lt 1e-12) "maximal-K BC repair threshold lower endpoint is 3/4"
Assert-True ([math]::Abs($thetaHi-0.8) -lt 1e-12) "maximal-K BC repair threshold upper endpoint is 4/5"

# Strict M1 factor-size consequence: if P < Q^(2/3), then T1/K=Q/P > Q^(1/3).
$Q2=1000000.0; $P=[math]::Pow($Q2,0.64); $K2=[math]::Pow($Q2,0.10)
$T1=$Q2*$K2/$P
Assert-True ($T1/$K2 -gt [math]::Pow($Q2,1.0/3.0)) "T1/K=Q/P has a >Q^(1/3) margin in strict test cell"

Write-Output 'G549 PowerShell exact algebra/exponent checks: PASS'
Write-Output ("affine cases checked: {0}" -f $cases)
Write-Output '2D high-R lift: PASS'
Write-Output 'j-square determinant/difference identities: PASS'
Write-Output 'mean-square transfer: PASS'
Write-Output ("BC deficit endpoints: {0:F12}, {1:F12}" -f $dLo,$dHi)
Write-Output ("BC maximal-K repair thresholds: {0:F2}, {1:F2}" -f $thetaLo,$thetaHi)
Write-Output 'strict M1 T1/K sparsity check: PASS'
