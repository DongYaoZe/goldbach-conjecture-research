exec(open(r'.\outputs\G02\convolution_scale_experiment.py', encoding='utf-8-sig').read().split("print('X P")[0])
X=300_000
print('P  AA/X  BB/X  2BF/X  FF/X  f2/(XlogX)')
for P in (7,11,17,29,47,79,127,199):
    AA,BB,BF,FF,f2,C=run(X,P)
    print(P, *(f'{v:.6f}' for v in (AA/X,BB/X,2*BF/X,FF/X,f2/(X*math.log(X)))))
