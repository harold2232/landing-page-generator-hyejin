"""5개 디자인 스킬 시안 빌드: 사진 자리(__HERO__ 등)를 spec 이미지로 채워 dist/ 에 저장.
usage: python3 experiments/v5-design-skills-5way/build.py   (레포 루트에서)"""
import json,base64,pathlib
D=pathlib.Path(__file__).resolve().parent; L=D.parent.parent
s=json.load(open(L/'specs/menopause-apply.json')); img=s.get('img') or s['images']
m={'__HERO__':'data:image/jpeg;base64,'+base64.b64encode((L/'templates/menopause'/img['hero']['url']).read_bytes()).decode(),
   '__DOCTOR__':img['doctor']['url'],
   '__TOKENS__':(D/'hallmark_tokens.css').read_text(),'__BASE__':(D/'hallmark_base.css').read_text()}
for i,p in enumerate(img['ba'][:3],1): m[f'__BA{i}B__']=p['before']; m[f'__BA{i}A__']=p['after']
out=D/'dist'; out.mkdir(exist_ok=True)
for f in sorted(D.glob('s*_*.html')):
    t=f.read_text()
    for k,v in m.items(): t=t.replace(k,v)
    (out/f.name).write_text(t); print(f.name,len(t))
