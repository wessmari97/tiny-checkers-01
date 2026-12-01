import os,json,urllib.request as u
U=[[] for _ in range(32)];D=[[] for _ in range(32)];J=[[] for _ in range(32)];K=[[] for _ in range(32)];N=['']*32;M=[0]*32;W=[0]*32
C=[0,1,2,3,3,2,1,0]
def q(f,r):
 return -1 if f<0 or f>7 or r<1 or r>8 or (f+r)%2==0 else (r-1)*4+(f-(0 if r%2 else 1))//2
for s in range(32):
 r=s//4+1;f=2*(s%4)+(0 if r%2 else 1);N[s]=chr(97+f)+str(r)
 for d,e in ((-1,1),(1,1),(-1,-1),(1,-1)):
  g=e>0;t=q(f+d,r+e)
  if t>=0:(U if g else D)[s].append(t)
  l=q(f+2*d,r+2*e)
  if t>=0 and l>=0:(J if g else K)[s].append((l,t))
 M[s]=(r-1)*6+C[f];W[s]=C[f]+C[r-1]
A=[U[s]+D[s] for s in range(32)];B=[J[s]+K[s] for s in range(32)]
I=10**9;T=100000;G=12000;O=0;Y={}
class E(Exception):pass
def P(p):
 a=p.split();b=a[0];r=[0,0,0,0]
 for i,ch in enumerate(b):
  j='bBwW'.find(ch)
  if j>=0:r[j]|=1<<i
 return r[0],r[1],r[2],r[3],0 if a[1]=='b' else 1
def V(m,k,w,v):
 s=100*(m.bit_count()-w.bit_count())+300*(k.bit_count()-v.bit_count())
 for b,t,d in ((m,M,1),(k,W,1),(w,M,-1),(v,W,-1)):
  while b:
   l=b&-b;s+=d*t[(l.bit_length()-1) if d>0 else 31-(l.bit_length()-1)];b^=l
 return s
def X(m,k,w,v,d,p):
 a,c=p;s,e=a[0],a[-1];t=1<<s;g=1<<e
 if d==0:
  n=k&t>0
  if n:_k=(k^t)|g;_m=m
  else:
   _m=m^t
   if e//4+1==8:_k=k|g
   else:_m|=g;_k=k
  _w,_v=w,v
  for n in c:
   h=1<<n
   if _w&h:_w^=h
   else:_v^=h
  return _m,_k,_w,_v
 n=v&t>0
 if n:_v=(v^t)|g;_w=w
 else:
  _w=w^t
  if e//4+1==1:_v=v|g
  else:_w|=g;_v=v
 _m,_k=m,k
 for n in c:
  h=1<<n
  if _m&h:_m^=h
  else:_k^=h
 return _m,_k,_w,_v
def H(s,g,d,m,k,w,v,p,c,o):
 e=w|v if d==0 else m|k;z=B[s] if g else (J[s] if d==0 else K[s]);f=m|k|w|v;a=False
 for l,n in z:
  if (e>>n)&1 and not (f>>l)&1:
   a=True
   if not g and l//4+1==(8 if d==0 else 1):
    o.append((p+(l,),c+(n,)));continue
   n2=X(m,k,w,v,d,((s,l),(n,)))
   H(l,g,d,n2[0],n2[1],n2[2],n2[3],p+(l,),c+(n,),o)
 if not a and c:o.append((p,c))
def F(m,k,w,v,d):
 o=[]
 if d==0:x,y=m,k
 else:x,y=w,v
 for z in (0,1):
  b=x if z==0 else y
  while b:
   l=b&-b;s=l.bit_length()-1;b^=l;H(s,z==1,d,m,k,w,v,(s,),(),o)
 return o
def S(m,k,w,v,d):
 o=[];f=m|k|w|v
 if d==0:x,y,z=m,k,U
 else:x,y,z=w,v,D
 for a,g in ((x,0),(y,1)):
  b=a
  while b:
   l=b&-b;s=l.bit_length()-1;b^=l
   for t in (A[s] if g else z[s]):
    if not (f>>t)&1:o.append(((s,t),()))
 return o
def L(m,k,w,v,d):
 c=F(m,k,w,v,d)
 return c if c else S(m,k,w,v,d)
def Q(m,k,w,v,d,a,b,p):
 global O
 O+=1
 if O>G:raise E
 c=F(m,k,w,v,d)
 if not c:
  s=V(m,k,w,v)
  return s if d==0 else -s
 z=-I
 for q in c:
  n=X(m,k,w,v,d,q);s=-Q(*n,1-d,-b,-a,p+1)
  if s>z:z=s
  if s>a:a=s
  if a>=b:break
 return z
def R(m,k,w,v,d,e,a,b,p):
 global O
 O+=1
 if O>G:raise E
 y=(m,k,w,v,d);t=Y.get(y);j=None
 if t and t[0]>=e:
  _,s,f,j=t
  if f==0:return s
  if f==1 and s>a:a=s
  elif f==2 and s<b:b=s
  if a>=b:return s
 if e<=0:return Q(m,k,w,v,d,a,b,p)
 z=L(m,k,w,v,d)
 if not z:return -T+p
 if j is not None and j in z:z.remove(j);z.insert(0,j)
 o=a;h=-I;n=None
 for i,q in enumerate(z):
  n2=X(m,k,w,v,d,q)
  if i==0:s=-R(*n2,1-d,e-1,-b,-a,p+1)
  else:
   s=-R(*n2,1-d,e-1,-a-1,-a,p+1)
   if a<s<b:s=-R(*n2,1-d,e-1,-b,-a,p+1)
  if s>h:h=s;n=q
  if s>a:a=s
  if a>=b:break
 Y[y]=(e,h,1 if h>=b else (2 if h<=o else 0),n)
 return h
def Z(m,k,w,v,d,l):
 global O
 z=L(m,k,w,v,d)
 if not z:return None
 if len(z)==1:return ''.join(N[s] for s in z[0][0])
 O=0;h=z[0]
 for e in range(1,40):
  try:
   a=-I;b=I;n=h;s=-I
   for q in z:
    n2=X(m,k,w,v,d,q);c=-R(*n2,1-d,e-1,-b,-a,1)
    if c>s:s=c;n=q
    if c>a:a=c
   h=n;z.remove(h);z.insert(0,h)
  except E:break
 ms=''.join(N[s] for s in h[0])
 if l and ms not in l:return l[0]
 return ms
def o(r,j):
 q=u.Request(os.environ['MAKEFUN_ENV_URL']+r,json.dumps(j).encode(),{'Content-Type':'application/json'})
 return json.loads(u.urlopen(q).read())
while 1:
 g=o('/game',{})
 if g.get('status')=='done':break
 m,k,w,v,d=P(g['position']);l=g.get('legal_moves') or []
 s=Z(m,k,w,v,d,l)
 if s is None:o('/resign',{'game':g['game']});continue
 o('/move',{'game':g['game'],'move':s})
