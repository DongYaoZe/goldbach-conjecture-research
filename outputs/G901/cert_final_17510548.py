from fractions import Fraction
import contextlib, io, importlib.util

def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
    return m
old=load(r'.\outputs\G856\verify_full.py','old')
new=load(r'.\outputs\G901\cert_u5_rect.py','new')
a=Fraction(4377637,2500000)
old_out=old.full_eval(a,panels=128)
old_excess=old_out[-1]
saving,area=new.certify(8,8)
margin=saving-old_excess
print('a = 1.7510548 = 4377637/2500000')
print('old K(a)-1.9728 =',old_excess)
print('certified two-Buchstab saving lower/upper =',saving)
print('certified margin saving-(old excess) =',margin)
print('used rectangle area =',area,'=',float(area))
assert float(old_excess.b)>0
assert float(saving.a)>0
assert float(margin.a)>0
print('CERTIFIED: K_new(1.7510548) < 1.9728')

