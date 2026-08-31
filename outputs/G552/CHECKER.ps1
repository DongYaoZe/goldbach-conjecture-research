Set-StrictMode -Version Latest
$ErrorActionPreference='Stop'

function Get-PrimesOf([int]$n){
  $x=$n; $p=2; $out=@()
  while($p*$p -le $x){
    if($x % $p -eq 0){
      $out += $p
      while($x % $p -eq 0){$x=[int]($x/$p)}
    }
    $p++
  }
  if($x -gt 1){$out += $x}
  return ,$out
}
function Get-Mu([int]$n){
  if($n -eq 1){return 1}
  $x=$n; $p=2; $cnt=0
  while($p*$p -le $x){
    if($x % $p -eq 0){
      $x=[int]($x/$p); $cnt++
      if($x % $p -eq 0){return 0}
      while($x % $p -eq 0){$x=[int]($x/$p)}
    }
    $p++
  }
  if($x -gt 1){$cnt++}
  if($cnt % 2 -eq 0){return 1}else{return -1}
}
function Get-Divisors([int]$n){
  $out=@(); for($d=1;$d -le $n;$d++){if($n % $d -eq 0){$out += $d}}; return ,$out
}
function Get-Gcd([int]$a,[int]$b){
  $a=[math]::Abs($a); $b=[math]::Abs($b)
  while($b -ne 0){$t=$a % $b; $a=$b; $b=$t}; return $a
}
function Get-Lambda([int]$n){
  if($n -lt 2){return 0.0}
  $ps=Get-PrimesOf $n
  if($ps.Count -ne 1){return 0.0}
  $p=$ps[0]; $x=$n
  while($x % $p -eq 0){$x=[int]($x/$p)}
  if($x -ne 1){return 0.0}
  return [math]::Log($p)
}

$tol=1e-10
$count=0
for($q=1;$q -le 80;$q++){
  for($m=1;$m -le 180;$m++){
    $lhs=0.0
    foreach($k in (Get-Divisors $m)){
      if((Get-Gcd $k $q) -ne 1){continue}
      $E=[int]($m/$k)
      $lhs += (Get-Mu $E)*[math]::Log($k)
    }
    $rhs=0.0
    foreach($r in (Get-Divisors (Get-Gcd $q $m))){
      $rhs += (Get-Mu $r)*(Get-Lambda ([int]($m/$r)))
    }
    if($q % $m -eq 0){$rhs += (Get-Mu $m)*[math]::Log($m)}
    if([math]::Abs($lhs-$rhs) -gt $tol){throw "projector mismatch q=$q m=$m lhs=$lhs rhs=$rhs"}
    $count++
  }
}
Write-Output "PASS completed coprime projector identity cases=$count"

$gcount=0
for($B=1;$B -le 10;$B++){
 for($u=1;$u -le 10;$u++){
  for($C=1;$C -le 20;$C++){
   for($n=1;$n -le 10;$n++){
    $a=$B*$u; $m=$C-$a*$n
    if((Get-Gcd $a $m) -ne (Get-Gcd $a $C)){throw "gcd reflection mismatch"}
    $gcount++
   }
  }
 }
}
Write-Output "PASS reflected gcd identity cases=$gcount"

# Local-cell counterexample p1=5,p2=7,q=1,m=35.
$m=35; $q=1
$full=0.0
foreach($k in (Get-Divisors $m)){$E=[int]($m/$k); $full += (Get-Mu $E)*[math]::Log($k)}
if([math]::Abs($full) -gt $tol){throw "full composite projector should vanish"}
$cell=(Get-Mu 7)*[math]::Log(5)
if([math]::Abs($cell) -lt 1.0){throw "localized cell unexpectedly tiny"}
Write-Output "PASS localization counterexample full=0 single_cell=$cell"

# Exact d=1 consequence: gcd(Bu,E)=gcd(Bu,C) on kE+Bun=C and gcd(Bu,k)=1.
$sol=0
for($a=1;$a -le 18;$a++){
  for($k=1;$k -le 18;$k++){
    if((Get-Gcd $a $k) -ne 1){continue}
    for($E=1;$E -le 18;$E++){
      for($n=1;$n -le 8;$n++){
        $C=$k*$E+$a*$n
        if((Get-Gcd $a $E) -ne (Get-Gcd $a $C)){throw "d=1 gcd extraction mismatch"}
        $sol++
      }
    }
  }
}
Write-Output "PASS d=1 gcd(Bu,E)=gcd(Bu,C) cases=$sol"

# A non-zero ratio Mellin twist destroys the prime support already at m=35.
$tau=1.0; $tw=0.0
foreach($k in (Get-Divisors 35)){
  $E=[int](35/$k)
  if($k -eq 1){$lk=0.0}else{$lk=[math]::Log($k)}
  $phase=[System.Numerics.Complex]::Exp([System.Numerics.Complex]::ImaginaryOne*$tau*[math]::Log($k/$E))
  $tw += (Get-Mu $E)*$lk*$phase
}
if($tw.Magnitude -lt 1e-6){throw "nonzero ratio twist unexpectedly retained prime support"}
Write-Output "PASS nonzero Mellin twist composite witness magnitude=$($tw.Magnitude)"

Write-Output 'ALL G552 CORE ALGEBRA CHECKS PASSED'