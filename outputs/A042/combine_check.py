from fractions import Fraction as F

# Exact parameters from Route442/443.
eps = F(1, 10**10)
lam = 20*eps
delta = F(1, 10**6)
peak = F(25,128)

sr0 = F(1,9) + delta
sr1 = F(147,1280) - 3*delta
sp0 = F(11251,100000)
sx = F(147,1280) + lam/5
sp1 = F(7,50)

# Region separation: on the whole s-overlap postpeak is still on lower1.
assert sr1 < sx
assert sr0 < sp0 < sr1
# rising: v <= peak-s-delta; postpeak: v >= peak-s+delta.
assert 2*delta > 0

# Equivalent t=s+v branch separation.
tr_min = (10*sr0 + 1)/11 + delta
tr_max = peak - delta
tp_min = peak + delta
tp_max = F(25,96) - sp0/3 - delta
assert tr_max < peak < tp_min

# Old source slot capacity over the union s-strip.
# theta(s)=(1+s)/2 here, so d/2-v >= (theta(s)-lambda-3s)/2.
old_capacity_min = (1-5*sp1)/4 - lam/2
assert old_capacity_min == F(74999999,10**9) > 0

# Improved Q3 capacity after maximizing nu at 1/3-4eps.
# rising theta(t)=(1+t)/2; postpeak theta(t)=57/64-3t/2.
q3_rise_min = (1-3*tr_max)/6 - 14*eps
q3_post_min = F(57,64) - F(5,2)*tp_max - F(1,3) - 14*eps
assert q3_rise_min == F(1035163729,15000000000) > 0
assert q3_post_min == F(162479,15000000000) > 0

# Strict gain lower bounds. Postpeak is A024's independent exact lower sum.
post_gain = F(330397760568319220442877401,
              500000000000000000000000000000)
rise_gain = F(11927107,10**12)
combined_gain = post_gain + rise_gain

# One fixed-shrink loss over the union s-projection.
union_loss = lam*(1/sr0**2 - 1/sp1**2)

# Reuse Route442's exact lower margin at a1=1.750984, then add rising gain
# and only the extra shrink interval [sr0,sp0].
post_margin_a1 = F(126034890773,31291000000000000)
extra_shrink = lam*(1/sr0**2 - 1/sp0**2)
combined_margin_a1 = post_margin_a1 + rise_gain - extra_shrink
assert combined_margin_a1 > 0

# Monotone transfer to a2 using K(a2)-K(a1) <= K0(a2)-K0(a1)
# and log(1+t)<=t.
a1 = F(218873,125000)
a2 = F(273591,156250)  # 1.7509824
transfer_cost = 4*a2*(a1-a2)/(a2-1)
candidate_margin = combined_margin_a1 - transfer_cost
assert candidate_margin > F(1,10**6)

# Outer truncation for the whole union strip: theta(s)-lambda <= .57-lambda.
outer_gap = 1/a2 - (F(57,100)-lam)
assert outer_gap > 0

for k,v in [
    ('rising_t_min',tr_min),('rising_t_max',tr_max),
    ('post_t_min',tp_min),('post_t_max',tp_max),
    ('old_capacity_min',old_capacity_min),
    ('q3_rise_min',q3_rise_min),('q3_post_min',q3_post_min),
    ('combined_gain_lower',combined_gain),('union_shrink_loss_upper',union_loss),
    ('combined_margin_at_a1_lower',combined_margin_a1),
    ('a2',a2),('transfer_cost_upper',transfer_cost),
    ('candidate_margin_lower',candidate_margin),('outer_gap',outer_gap)]:
    print(k, '=', v, '~', float(v))
print('A042_EXACT_CHECK_PASS')
