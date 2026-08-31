$ErrorActionPreference = 'Stop'
function Assert-True([bool]$cond,[string]$msg){ if(-not $cond){ throw "ASSERT: $msg" } }
function Eq-Frac([long]$a,[long]$b,[long]$c,[long]$d){ return ($a*$d -eq $c*$b) }
function Lt-Frac([long]$a,[long]$b,[long]$c,[long]$d){ return ($a*$d -lt $c*$b) }

# MPSSh S exponents with E(Z)=Z^(2+o(1)).
# 3/4 + 21/26 + (1/2+1/4) = 30/13.
Assert-True (Eq-Frac (39+42+39) 52 30 13) 'T exponent must be 30/13'
# Two residue-family concavity costs: 1-21/26=5/26 and 1-3/4=1/4.
Assert-True (Eq-Frac (10+13) 52 23 52) 'two-split r restoration must be 23/52'

# Relative theorem factor: p^(1/4) T^(-9/13) r^(23/52).
# p=N^(1/2-rho), T=N^(beta/3).
Assert-True (Eq-Frac -9 39 -3 13) 'beta coefficient before Route200 must be -3/13'
Assert-True (Eq-Frac (-13+23) 52 5 26) 'rho coefficient before Route200 must be 5/26'

# Add Route200 deficit (16 beta - 9)/24.
Assert-True (Eq-Frac (-3*24 + 16*13) (13*24) 17 39) 'net beta coefficient must be 17/39'
Assert-True (Eq-Frac (1*24 - 9*8) (8*24) -1 4) 'net constant must be -1/4'
Assert-True (Eq-Frac 5 26 30 156) 'net rho coefficient must be 30/156'
Assert-True (Eq-Frac 17 39 68 156) 'net beta coefficient must be 68/156'
Assert-True (Eq-Frac -1 4 -39 156) 'net constant must be -39/156'

# Therefore deletion is 68 beta + 30 rho < 39.
# Three-split comparison: restoration 3-30/13=9/13.
Assert-True (Eq-Frac (39-30) 13 9 13) 'three-split r restoration must be 9/13'
Assert-True (Eq-Frac (-13+36) 52 23 52) 'three-split rho coefficient before Route200 must be 23/52'
Assert-True (Eq-Frac 23 52 69 156) 'three-split line rho coefficient must be 69'
Assert-True ((69-30) -eq 39) 'rho-line improvement must be exactly 39'

# Old wall beta=9/16.
# 39-68*(9/16)=3/4, so two split rho ceiling = (3/4)/30=1/40,
# three split = (3/4)/69=1/92.
Assert-True (Eq-Frac (39*16 - 68*9) (16*30) 1 40) 'two-split wall ceiling must be 1/40'
Assert-True (Eq-Frac (39*16 - 68*9) (16*69) 1 92) 'three-split wall ceiling must be 1/92'

# The polygon line intersects the physical ceiling rho=2 beta-1 at beta=69/128,
# which is below 9/16, hence the polygon line is active throughout the post-wall region.
Assert-True (Lt-Frac 69 128 9 16) 'physical ceiling intersection must lie below 9/16'

# Source-size/energy margins on the actual polygon beta<39/68, rho>=0.
# L exponent = beta/3-rho.  MPSSh requires L <= p^(1/2), i.e.
# beta/3-rho <= 1/4-rho/2. Worst case is rho=0,beta=39/68:
# gap = 1/4 - (39/68)/3 = 1/17.
Assert-True (Eq-Frac (17-13) 68 1 17) 'MPSSh Y<=sqrt(p) margin at beta intercept must be 1/17'
# ACZ clean energy requires L^2<p; worst gap pexp-2Lexp is 2/17.
Assert-True (Eq-Frac (17-13) 34 2 17) 'ACZ L^2<p margin at beta intercept must be 2/17'
# r<T margin is minimized at beta=9/16, rho=1/40 and equals 13/80.
Assert-True (Eq-Frac (3*5-2) 80 13 80) 'r<T wall margin must be 13/80'

# Exceptional p|N giant primes can be restored absolutely with exponent beta+rho.
# Along the active line this is maximal at beta=9/16,rho=1/40: 47/80<1.
Assert-True (Eq-Frac (9*5+2) 80 47 80) 'wall beta+rho must be 47/80'
Assert-True (Lt-Frac 47 80 1 1) 'exceptional giant-prime sector must remain power-negligible'

# Witness from G526.
# (beta,rho)=(113/200,1/200): line margin is 43/100 and net N-exponent surplus 43/15600.
$marginNum = 39*200 - 68*113 - 30
Assert-True ($marginNum -eq 86) 'witness line numerator should be 86/200=43/100'
Assert-True (Eq-Frac $marginNum (200*156) 43 15600) 'witness net surplus must be 43/15600'

Write-Output 'G543 POWERSHELL CHECK PASS'
Write-Output 'two-split: 68 beta + 30 rho < 39'
Write-Output 'three-split: 68 beta + 69 rho < 39'
Write-Output 'wall ceilings: 1/40 versus 1/92'
