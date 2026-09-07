import math

# U45 exponent ledger for the optimistic (residual phase deleted) KSWX benchmark.
def check(beta, rho):
    eta=beta-0.5
    gamma=1.5-2*beta
    assert eta>0 and gamma>0
    assert eta <= gamma/2 + 1e-12 # H <= p^(1/2)
    # K=p satisfies K>=p^(1/rho); H>=p^(1/rho) is the stronger local support condition.
    assert eta + 1e-12 >= gamma/rho
    delta=min(2*rho*eta, gamma, gamma*(1-1/rho)+(10/13)*eta)/(4*rho)
    assert delta>0
    return delta

for beta in (9/16+1e-6, 0.57, 7/12-1e-6):
    print(beta, check(beta, 7))
print('PASS')

for beta in (9/16+1e-6, 0.57, 7/12-1e-6):
    global_exp=7/8+3*beta/8
    assert global_exp>1
    print("global", beta, global_exp)
