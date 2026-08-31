$ErrorActionPreference='Stop'

function Gcd([int]$a,[int]$b) {
  $a=[Math]::Abs($a); $b=[Math]::Abs($b)
  while($b -ne 0){ $t=$a % $b; $a=$b; $b=$t }
  return $a
}
function ModPow([int]$a,[int]$e,[int]$m){
  [long]$r=1; [long]$b=($a % $m + $m) % $m
  while($e -gt 0){ if($e -band 1){$r=($r*$b)%$m}; $b=($b*$b)%$m; $e=[int]($e/2) }
  return [int]$r
}
function QuadPsi([int]$n,[int]$p){
  $r=($n % $p + $p) % $p
  if($r -eq 0){ return 0 }
  $v=ModPow $r ([int](($p-1)/2)) $p
  if($v -eq 1){ return 1 }
  if($v -eq $p-1){ return -1 }
  throw "unexpected Euler criterion value"
}
function MobiusSquarefree([int]$n){
  $m=$n; $cnt=0
  for($p=2;$p*$p -le $m;$p++){
    if($m % $p -eq 0){
      $m=[int]($m/$p); $cnt++
      if($m % $p -eq 0){ return 0 }
      while($m % $p -eq 0){$m=[int]($m/$p)}
    }
  }
  if($m -gt 1){$cnt++}
  if($cnt % 2 -eq 0){return 1}else{return -1}
}
function Phi([int]$n){
  $m=$n; $r=$n
  for($p=2;$p*$p -le $m;$p++){
    if($m % $p -eq 0){$r=[int]($r/$p*($p-1)); while($m % $p -eq 0){$m=[int]($m/$p)}}
  }
  if($m -gt 1){$r=[int]($r/$m*($m-1))}
  return $r
}
function E([double]$theta){ return [System.Numerics.Complex]::FromPolarCoordinates(1.0,2.0*[Math]::PI*$theta) }
function TauPrimitive([int]$d){
  $z=[System.Numerics.Complex]::Zero
  for($a=0;$a -lt $d;$a++){ $z += (QuadPsi $a $d) * (E ([double]$a/$d)) }
  return $z
}
function TauInduced([int]$d,[int]$s){
  $q=$d*$s; $z=[System.Numerics.Complex]::Zero
  for($a=0;$a -lt $q;$a++){
    $chi=0
    if((Gcd $a $s) -eq 1){$chi=QuadPsi $a $d}
    $z += $chi*(E ([double]$a/$q))
  }
  return $z
}
function TauGeneral([int]$g,[int]$d,[int]$s,[int]$A0){
  $q=$g*$d*$s; $num=$g*$A0; $z=[System.Numerics.Complex]::Zero
  for($x=0;$x -lt $q;$x++){
    $chi=0
    if((Gcd $x ($g*$s)) -eq 1){$chi=QuadPsi $x $d}
    $z += $chi*(E ([double]($num*$x)/$q))
  }
  return $z
}

$tests=@(
  @{d=3;s=2;g=5;A0=1},
  @{d=3;s=5;g=7;A0=2},
  @{d=5;s=2;g=3;A0=1},
  @{d=5;s=3;g=7;A0=2}
)
$max1=0.0; $max2=0.0
foreach($t in $tests){
  $d=$t.d; $s=$t.s; $g=$t.g; $A0=$t.A0
  if((Gcd $d $s)-ne 1 -or (Gcd $g ($d*$s))-ne 1 -or (Gcd $A0 ($d*$s))-ne 1){continue}
  $tauD=TauPrimitive $d
  $lhs=TauInduced $d $s
  $rhs=(MobiusSquarefree $s)*(QuadPsi $s $d)*$tauD
  $err=($lhs-$rhs).Magnitude; if($err -gt $max1){$max1=$err}

  $lhs2=TauGeneral $g $d $s $A0
  $rhs2=(Phi $g)*(QuadPsi $A0 $d)*(MobiusSquarefree $s)*(QuadPsi $s $d)*$tauD
  # quadratic psi is real, so conjugation on psi(A0) is the same value
  $err2=($lhs2-$rhs2).Magnitude; if($err2 -gt $max2){$max2=$err2}
  "case d=$d s=$s g=$g A0=$A0 lhs2=$lhs2 rhs2=$rhs2 err2=$err2"
}

# Exact exponent ledgers at the hostile top beta=7/12 (reported as rationals in RESULT).
$beta=7.0/12.0
$hExp=$beta-0.5
$dLinExp=(2.0/3.0)*(1.0-$beta)
$kCeil=1.0/12.0
$allLowMargin=2.5*$hExp-0.5

"induced_gauss_max_error=$max1"
"generalized_nonunit_gauss_max_error=$max2"
"Dlin_N_exponent_top=$dLinExp"
"K_N_exponent_ceiling=$kCeil"
"all_d_lt_K_normalized_exponent_top=$allLowMargin"
if($max1 -gt 1e-9 -or $max2 -gt 1e-9){ throw 'Gauss identity check failed' }
if([Math]::Abs($dLinExp-5.0/18.0) -gt 1e-12){throw 'Dlin exponent check failed'}
if([Math]::Abs($allLowMargin+7.0/24.0) -gt 1e-12){throw 'all-low margin check failed'}
"ALL_G545_CHECKS_PASSED"
