Set-StrictMode -Version Latest
$ErrorActionPreference='Stop'

function Gcd([int]$a,[int]$b){ while($b -ne 0){ $t=$a%$b; $a=$b; $b=$t }; return [math]::Abs($a) }
function IsSquareFree([int]$n){ for($p=2;$p*$p -le $n;$p++){ if(($n%($p*$p)) -eq 0){ return $false } }; return $true }
function Mobius([int]$n){ if($n -eq 1){return 1}; if(-not (IsSquareFree $n)){return 0}; $m=$n; $w=0; for($p=2;$p*$p -le $m;$p++){ if(($m%$p)-eq 0){$w++; while(($m%$p)-eq 0){$m=[int]($m/$p)}}}; if($m -gt 1){$w++}; if(($w%2)-eq 0){return 1}else{return -1} }
function Phi([int]$n){ $r=$n; $m=$n; for($p=2;$p*$p -le $m;$p++){ if(($m%$p)-eq 0){$r=[int]($r/$p*($p-1)); while(($m%$p)-eq 0){$m=[int]($m/$p)}}}; if($m -gt 1){$r=[int]($r/$m*($m-1))}; return $r }
function Legendre([int]$a,[int]$p){ $a=(($a%$p)+$p)%$p; if($a -eq 0){return 0}; $x=1; for($k=0;$k -lt [int](($p-1)/2);$k++){$x=($x*$a)%$p}; if($x -eq 1){return 1}; if($x -eq ($p-1)){return -1}; throw 'bad Legendre' }
function E([double]$theta){ return [System.Numerics.Complex]::FromPolarCoordinates(1.0,2.0*[math]::PI*$theta) }
function Ramanujan([int]$s,[int]$A){ $g=Gcd $s $A; return (Mobius ([int]($s/$g))) * [int]((Phi $s)/(Phi ([int]($s/$g)))) }

$cases=0; $maxerr=0.0
foreach($d in @(3,5,7)){
  $tau=[System.Numerics.Complex]::Zero
  for($x=0;$x -lt $d;$x++){
    $tau += (Legendre $x $d) * (E ([double]$x/$d))
  }
  foreach($s in 1..12){
    if((Gcd $d $s)-ne 1 -or -not (IsSquareFree $s)){continue}
    $q=$d*$s
    foreach($A in 1..12){
      $lhs=[System.Numerics.Complex]::Zero
      for($x=0;$x -lt $q;$x++){
        if((Gcd $x $q)-ne 1){continue}
        $lhs += (Legendre $x $d) * (E ([double]($A*$x)/$q))
      }
      if((Gcd $A $d)-eq 1){
        $rhs=(Ramanujan $s $A) * (Legendre $s $d) * (Legendre $A $d) * $tau
      } else { $rhs=[System.Numerics.Complex]::Zero }
      $err=($lhs-$rhs).Magnitude
      if($err -gt $maxerr){$maxerr=$err}
      if($err -gt 1e-9){ throw "Gauss identity failed d=$d s=$s A=$A err=$err" }
      $cases++
      if(IsSquareFree $s){
        $g=Gcd $A $s
        $lhsRatio=[math]::Abs((Ramanujan $s $A))/(Phi $s)
        $rhsRatio=1.0/(Phi ([int]($s/$g)))
        if([math]::Abs($lhsRatio-$rhsRatio)-gt 1e-12){ throw "local factor cancellation failed" }
      }
    }
  }
}

# Hostile-top power ledger: H,K <= N^(1/12), Q=N^(1/2).
# low/critical ratio exponent = 1/12 + (3/2)(1/12) - 1/2 = -7/24.
$margin = [double](1.0/12.0 + 3.0/24.0 - 1.0/2.0)
if([math]::Abs($margin + 7.0/24.0) -gt 1e-12){throw 'margin arithmetic failed'}

Write-Output "PASS induced Gauss/Ramanujan identity cases=$cases maxerr=$maxerr"
Write-Output "PASS local gcd-factor cancellation |c_s(A)|/phi(s)=1/phi(s/g) on tested squarefree lifts"
Write-Output "PASS hostile-top low-conductor margin exponent = -7/24"
