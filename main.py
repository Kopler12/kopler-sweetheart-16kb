import glob,json,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda t:re.findall(r'[^\W_]+',t)
N=lambda w:w!='I' and w[0].isupper()
f=sorted(glob.glob('/input/*.in'))[0]
d=json.load(open(f,encoding='utf-8'))
m=W(d['message']);s={w.lower() for w in m if len(w)>=3}
R=[]
for h in d['history']:
 if h.startswith('user: '):
  t=h[6:];a=W(t)
  if s&{w.lower() for w in a if len(w)>=3}:
   for w in a:
    if N(w) and w not in R:R.append(w)
G=[]
for w in m:
 if N(w) and w not in G:G.append(w)
r=f"{d['name']}, {M[d['mood']]}! "+(f"I am keeping {', '.join(R)} in mind." if R else 'I am here with you.')
for h in reversed(d['history']):
 if h.startswith('companion: '):
  if [w.lower() for w in W(r)]==[w.lower() for w in W(h[11:])]:r+=' again'
  break
E=[];c=''
for w in G:
 x=(c+', ' if c else 'met ')+w
 if len(x)>100 and c:E.append(c);c='met '+w
 else:c=x
if c:E.append(c)
open('/output/'+f.split('/')[-1][:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':E},ensure_ascii=False)+'\n')
