"""Static source and transcription checks only. Does not invoke a TeX compiler."""
from pathlib import Path
from fractions import Fraction as F
import re, json, collections
BASE=Path(__file__).resolve().parent
PAPERS=['goldbach_exploration_2026','restricted_goldbach_2026','structural_goldbach_barriers_2026']
errors=[]; results=[]
def strip_comments(s):
    return '\n'.join(re.split(r'(?<!\\)%',line,maxsplit=1)[0] for line in s.splitlines())
def read_tree(p,seen):
    p=p.resolve()
    if p in seen:
        errors.append('Repeated or recursive input: '+str(p));return ''
    seen.add(p)
    if not p.is_file():errors.append('Missing input: '+str(p));return ''
    s=strip_comments(p.read_text(encoding='utf-8'))
    def load_input(m):
        q=p.parent/m.group(1)
        if not q.suffix:q=q.with_suffix('.tex')
        if not q.resolve().is_relative_to(p.parent.resolve()):
            errors.append('Input outside paper directory: '+str(q));return ''
        return read_tree(q,seen)
    return re.sub(r'\\input\{([^}]+)\}',load_input,s)
for paper in PAPERS:
    seen=set();s=read_tree(BASE/paper/'main.tex',seen)
    local=[]
    depth=0
    for m in re.finditer(r'\\.|[{}]',s):
        tok=m.group()
        if tok=='{':depth+=1
        if tok=='}':
            depth-=1
            if depth<0:local.append('unmatched closing brace')
    if depth:local.append('brace balance '+str(depth))
    stack=[]
    for m in re.finditer(r'\\(begin|end)\{([^}]+)\}',s):
        kind,env=m.groups()
        if kind=='begin':stack.append(env)
        elif not stack or stack[-1]!=env:local.append('environment mismatch '+env)
        else:stack.pop()
    if stack:local.append('unclosed environments '+str(stack))
    for token in [r'\begin{document}',r'\end{document}']:
        if s.count(token)!=1:local.append('document count '+token)
    labels=re.findall(r'\\label\{([^}]+)\}',s)
    dupl=[k for k,v in collections.Counter(labels).items() if v>1]
    if dupl:local.append('duplicate labels '+str(dupl))
    refs=[]
    for m in re.finditer(r'\\(?:[cC]ref|eqref|ref|pageref|autoref|nameref)\*?\{([^}]+)\}',s):
        refs.extend(x.strip() for x in m.group(1).split(','))
    missing=sorted(set(refs)-set(labels))
    if missing:local.append('unresolved references '+str(missing))
    bibkeys=re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',s)
    citations=[]
    for m in re.finditer(r'\\cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}',s):
        citations.extend(x.strip() for x in m.group(1).split(','))
    missing=sorted(set(citations)-set(bibkeys))
    if missing:local.append('unresolved citations '+str(missing))
    if len(bibkeys)!=len(set(bibkeys)):local.append('duplicate bibliography keys')
    mathstack=[]
    for m in re.finditer(r'\\.|[$]',s):
        tok=m.group()
        if tok=='$':
            if mathstack and mathstack[-1]=='$':mathstack.pop()
            else:mathstack.append('$')
        elif tok in [r'\[',r'\(']:mathstack.append(tok)
        elif tok in [r'\]',r'\)']:
            target=r'\[' if tok==r'\]' else r'\('
            if not mathstack or mathstack[-1]!=target:local.append('math delimiter '+tok)
            else:mathstack.pop()
    if mathstack:local.append('unclosed math delimiters '+str(mathstack))
    controls=[ord(c) for c in s if ord(c)<32 and c not in '\n\t\r']
    if controls:local.append('control characters '+str(controls))
    if re.search(r'\b(?:TODO|FIXME|TBD)\b',s):local.append('unresolved draft marker')
    errors.extend(paper+': '+x for x in local)
    results.append({'paper':paper,'tex_files':len(seen),'lines':len(s.splitlines()),
                    'labels':len(labels),'references':len(refs),
                    'bibliography_keys':len(bibkeys),'citation_uses':len(citations),
                    'static_status':'PASS' if not local else 'FAIL'})
certroot=BASE/'evidence_2026-09-07/outputs/PARENT_2026-09-06_A02PROGRESS'
cert=json.loads((certroot/'baseline_17509823_10000000.json').read_text())
rising=json.loads((certroot/'rising_exact.json').read_text())
a=F(17509823,10**7);lam=F(1,500000000);delta=F(1,10**6)
slo=F(1,9)+delta;shi=F(7,50);peak=F(25,128)
loss=lam*(1/slo**2-1/shi**2)
margin=F(1233,625)+F(cert['rising_lower'])+F(cert['post_lower'])-F(cert['baseline_upper'])-loss
assert cert['a']==str(a)
assert loss==F(cert['union_shrink_upper'])
assert F(rising['lower'])==F(cert['rising_lower'])
assert margin>=F(cert['margin_lower'])>F(15,10**7)
assert F(cert['margin_lower'])==F(313279335702721239,200000000000000000000000)
assert F(cert['baseline_width_upper'])<F(924,10**10)
assert 1/a>(1+shi)/2-lam
sx=F(147,1280)+lam/5
assert peak-sx+delta==F(19,160)-sx/3-2*lam/15+delta
def theta(t):return min((1+t)/2,(32-34*t)/39,F(57,64)-F(3,2)*t)
corners=[]
for s in [slo,F(147,1280)-3*delta]:
    corners.extend((s,v) for v in [(1-s)/11+delta,peak-s-delta])
for left,right,lower in [
    (F(11251,100000),sx,lambda s:peak-s+delta),
    (sx,shi,lambda s:F(19,160)-s/3-2*lam/15+delta)]:
    for s in [left,right]:
        corners.extend((s,v) for v in [lower(s),F(25,96)-F(4,3)*s-delta])
for s,v in corners:
    u0=(theta(s)-lam-s-v)/v;u1=(theta(s+v)-lam-s-v)/v
    assert F(1,20)<v<s and 3<u0<u1<5
for beta in [F(9,16),F(7,12)]:
    h=beta-F(1,2);G=F(3,2)-2*beta
    assert beta+G==1-h
    assert 2*G+4*h==1
    for t in [F(1,10),F(9,10),F(999,1000)]:
        assert (1-h)+(2-2*t)*h/2==1-t*h
        assert max(F(1,2)+beta/2,3*beta-1,2*beta-F(1,4))<1-t*h
diag=json.loads((BASE/'evidence_2026-09-07/outputs/PARENT_2026-09-07_EXACT_CONDUCTOR_BLOCK_PROGRESS/check.json').read_text())
assert diag['counts']['character_block_values']==14682
assert diag['counts']['block_energy_checks']==424
assert diag['counts']['crt_conductor_cases']==5000
numerical={'printed_fraction_margin':'PASS','fixed_shrink':'PASS',
           'region_corner_transcription':len(corners),'U85_restoration_exponents':'PASS',
           'prior_diagnostic_counts':'MATCH','certificates_rerun':False}
out={'status':'PASS' if not errors else 'FAIL','papers':results,
     'transcription':numerical,'errors':errors,'tex_compiled':False}
(BASE/'static_check_2026-09-07.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
lines=['# LaTeX 静态核对报告（2026-09-07）','',
       '检查对象为当前三篇稿件及其全部本地 input 文件，未检查历史备份的旧结论。','',
       '| 稿件 | TeX 文件 | 展开行数 | 标签 | 引用使用 | 静态结果 |',
       '|---|---:|---:|---:|---:|---|']
for x in results:
    lines.append(f"| {x['paper']} | {x['tex_files']} | {x['lines']} | {x['labels']} | {x['references']} | {x['static_status']} |")
lines+=['','检查内容：包含文件存在性、花括号、环境嵌套、文档边界、数学定界符、',
        '标签唯一性、跨文件引用、文献键、控制字符和未处理占位标记。','',
        '精确分数检查通过：两区域下界、baseline 上界、固定损失和公布余量的',
        '不利方向减法一致；保守余量 1.5×10⁻⁶ 有效。区域端点转写及 U85 恢复指数通过。',
        '已有 U85 诊断报告中的计数与正文一致。没有重新运行研究阶段的全部数值程序。','',
        '未调用 TeX 编译器；此报告不验证 PDF 排版、宏包安装或编译成功。',
        '静态检查与有限算术检查不构成全解析传递链或哥德巴赫证明的验收。']
if errors:lines+=['','发现的问题：']+['- '+x for x in errors]
(BASE/'STATIC_CHECK_REPORT_2026-09-07.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(out,ensure_ascii=False))
raise SystemExit(bool(errors))

