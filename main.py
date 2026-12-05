import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s) if w!='I' and w[0].isupper()]
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
m=d['message']
w={x.lower() for x in W(m) if len(x)>2}
r=[]
for h in d['history']:
 t=h[6:]
 if h[:6]=='user: ' and any(len(x)>2 and x.lower() in w for x in W(t)):
  for x in N(t):
   if x not in r:r.append(x)
s='Oh %s, %s! I am here for you.'%(d['name'],M[d['mood']])
if r:s+=' I remember '+', '.join(r)+'.'
c=[h[11:] for h in d['history'] if h[:11]=='companion: ']
if c and [x.lower() for x in W(s)]==[x.lower() for x in W(c[-1])]:s=s.replace('!',' again!',1)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':N(m)})+'\n')
