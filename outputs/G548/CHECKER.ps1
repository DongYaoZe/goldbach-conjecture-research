$ErrorActionPreference='Stop'
function Gcd([int64]$a,[int64]$b){$a=[math]::Abs($a);$b=[math]::Abs($b);while($b-ne0){$t=$a%$b;$a=$b;$b=$t};return $a}
$cases=0;$bad=0
foreach($N in 840,1260,2310){
  foreach($a in 8..20){
    foreach($r0 in 1..12){
      foreach($sgn in -1,1){
        $r=$sgn*$r0;$e=Gcd $a $r
        $sol=@()
        foreach($q in 20..60){
          $num=$N+$q*$r
          if($num%$a -eq 0){$b=[int64]($num/$a);$sol += [pscustomobject]@{q=$q;b=$b}}
        }
        if($sol.Count -gt 0 -and $N%$e -ne 0){Write-Host "BAD solvability N=$N a=$a r=$r e=$e";$bad++}
        $mod=[int64]($a/$e)
        if($sol.Count -gt 1){
          for($i=1;$i -lt $sol.Count;$i++){
            if((($sol[$i].q-$sol[0].q)%$mod)-ne0){Write-Host 'BAD residue';$bad++}
          }
        }
        if($e -eq 1 -and $sol.Count -gt 1){
          for($i=1;$i -lt $sol.Count;$i++){
            $dq=$sol[$i].q-$sol[0].q;$db=$sol[$i].b-$sol[0].b
            if($dq%$a -ne 0){Write-Host 'BAD affine q';$bad++}
            $j=[int64]($dq/$a)
            if($db -ne $j*$r){Write-Host 'BAD affine b';$bad++}
          }
        }
        $cases++
      }
    }
  }
}
$gapLo=-1.0/20.0+(11.0/10.0)*(2.0*(4.0/7.0)-1.0)
$gapHi=-1.0/20.0+(11.0/10.0)*(2.0*(7.0/12.0)-1.0)
if([math]::Abs($gapLo-3.0/28.0)-gt 1e-12){throw 'BC lower gap mismatch'}
if([math]::Abs($gapHi-2.0/15.0)-gt 1e-12){throw 'BC upper gap mismatch'}
if($bad-ne0){throw "checker failures=$bad"}
Write-Output "PASS finite determinant gcd/lift/affine checks: $cases cases"
Write-Output ("PASS BC best-case critical gap endpoints: 3/28={0:N12}, 2/15={1:N12}" -f $gapLo,$gapHi)
