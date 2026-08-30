from fractions import Fraction as F
from pathlib import Path
root=Path(r'D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture\outputs\G58')
root.mkdir(parents=True,exist_ok=True)
th=F(7,32)
# MainProp source margins: A u1 < nu-e; B <1-8e; C,D <2-15e.
maps={
'Q1,Q2':(F(1,4),F(1,4),F(0)),
'Q1,Q3':(F(1,4),F(0),F(1,4)),
'Q2,Q3':(F(0),F(1,4),F(1,4)),
'Q1 bundled':(F(1,2),F(0),F(0)),
'Q2 bundled':(F(0),F(1,2),F(0)),
'Q3 bundled':(F(0),F(0),F(1,2)),
}
lines=[]
lines.append('Exact balanced p,r exponent 1/4 MainProp epsilon audit')
lines.append('Source: A u1 < nu-e; B 2nu+u2+2u3 < 1-8e; C theta+nu+u1+5u2+2u3 < 2-15e; D 2theta(nu+u3-u2)+nu+u1+5u2+2u3 <2-15e; theta=7/32.')
for name,(u1,u2,u3) in maps.items():
    # lower from A: nu > u1+e (strict; if Q1 scale actually 1, still N>x^e so same u1=0 lower e)
    lower=(u1, F(1)) # constant + coeff e
    # upper B: 2nu < 1-u2-2u3-8e
    UB=( (F(1)-u2-2*u3)/2, F(-4))
    # upper C
    UC=( F(2)-th-u1-5*u2-2*u3, F(-15))
    # D: (1+2theta)nu + [u1+(5-2theta)u2+(2+2theta)u3] <2-15e
    denom=F(1)+2*th
    const=u1+(F(5)-2*th)*u2+(F(2)+2*th)*u3
    UD=((F(2)-const)/denom, F(-15)/denom)
    lines.append(f'\n{name}: u={u1},{u2},{u3}')
    lines.append(f'  lower A: nu > {lower[0]} + ({lower[1]})e')
    lines.append(f'  upper B: nu < {UB[0]} + ({UB[1]})e')
    lines.append(f'  upper C: nu < {UC[0]} + ({UC[1]})e')
    lines.append(f'  upper D: nu < {UD[0]} + ({UD[1]})e')
# check limiting inequalities for small e = 1/10000
for e in [F(1,10000),F(1,1000)]:
    lines.append(f'\nAt e={e}:')
    for name,(u1,u2,u3) in maps.items():
        lo=u1+e
        ups=[('B',(F(1)-u2-2*u3-8*e)/2),('C',F(2)-th-u1-5*u2-2*u3-15*e),('D',(F(2)-15*e-(u1+(F(5)-2*th)*u2+(F(2)+2*th)*u3))/(F(1)+2*th))]
        lim=min(ups,key=lambda x:x[1])
        lines.append(f'  {name}: ({lo}, {lim[1]}) limiting={lim[0]} feasible={lo<lim[1]}')
text='\n'.join(lines)+'\n'
(root/'balanced_nu_epsilon_audit.txt').write_text(text,encoding='utf-8')
(root/'balanced_nu_epsilon_audit.py').write_text(Path(__file__).read_text(encoding='utf-8') if '__file__' in globals() else '# generated in LSM\n',encoding='utf-8')
print(text)