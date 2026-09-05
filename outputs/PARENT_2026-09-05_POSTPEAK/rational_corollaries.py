"""Exact rational corollaries; no third-party dependencies."""
from fractions import Fraction as Q
from pathlib import Path
import json

root=Path(__file__).resolve().parent
degree=16
w=Q(1,2)
odd_harmonic=Q(0)
integral_lower=Q(0)
for j in range(2,degree+1):
    if (j-1)%2:
        odd_harmonic+=Q(1,j-1)
    integral_lower+=(2*odd_harmonic/j)*w**j
terms=16
log3_upper=2*sum((w**(2*k+1)/Q(2*k+1) for k in range(terms)),Q(0))
log3_upper+=2*w**(2*terms+1)/((2*terms+1)*(1-w*w))
h5_lower=1+integral_lower-Q(5,4)*log3_upper
assert h5_lower>Q(1,32)
assert log3_upper<Q(4,3)

c=json.loads((root/"certificate.json").read_text(encoding="utf-8"))
a0=Q(175099,100000)
a1=Q(218873,125000)
assert Q(50,29)<a1<a0 and 1/a1<Q(29,50)
margin0=Q(c["simple_margin_lower"])
cost=4*a1*(a0-a1)/(a1-1)
margin1=margin0-cost
assert margin1>Q(4,10**6)
result={
 "H5_lower_exact":str(h5_lower),
 "H5_lower_diagnostic":float(h5_lower),
 "global_derivative_lower":"1/800",
 "original_a":str(a0),
 "stronger_a":str(a1),
 "factor_ratio_exponent":str(a1-1),
 "original_margin_lower":str(margin0),
 "baseline_increase_upper":str(cost),
 "stronger_margin_lower":str(margin1),
 "stronger_margin_decimal_diagnostic":float(margin1),
 "proof":"Delta>=0 gives K(a1)-K(a0)<=K0(a1)-K0(a0)<=4*a1*(a0-a1)/(a1-1). The gain's L support is unchanged since a1<a0.",
 "status":"proved coefficient inequality; full restricted theorem remains a candidate dependent on analytic interfaces"
}
(root/"stronger_point.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
print(json.dumps(result,indent=2))
print("EXACT_RATIONAL_COROLLARIES_PASS")
