import json as j,os,urllib.request as u
E=os.environ.get('MAKEFUN_ENV_URL')or exit()
A='abcdefgh'
R=[i>>2 for i in range(32)]
F=[(i&3)*2+(i>>2&1) for i in range(32)]
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for q in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=R[q]+a,F[q]+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+y//2
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+y//2
N=[ord(c)-97 for c in'`ieiaaa`bffcehhdgkkhlookpqqqaaa`']
Y=[ord(c)-103 for c in'agjdgmjdgmpjmspjjpsmjpmgdjmgdjga']
def U(a,q,f,l,k,o,t,T,p,O,s):
 Jq=J[q];Sq=S[q];y=0
 for d in range(f,l+1):
  n=Jq[d]
  if n<0 or o>>n&1:continue
  m=Sq[d]
  if not t>>m&1:continue
  y=1;w=T|1<<m;c=not k and(n>27 if s==0 else n<4)
  if c:O.append((a,n,w)if p is None else(a,n,w,p+(n,)))
  else:U(a,n,f,l,k,o&~(1<<m),t&~(1<<m),w,None if p is None else p+(n,),O,s)
 if not y and T:O.append((a,q,T)if p is None else(a,q,T,p))
def G(B,W,K,s,P=0):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;O=[];f,l=(0,1)if s==0 else(2,3)
 for m,D,k in((u&~K,(f,l),0),(u&K,(0,3),1)):
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b;U(q,q,D[0],D[1],k,o^b,t,0,(q,)if P else None,O,s)
 if O:return O
 for m,D in((u&~K,(f,l)),(u&K,(0,3))):
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b;Q=S[q]
   for d in range(D[0],D[1]+1):
    n=Q[d]
    if n>=0 and not o>>n&1:O.append((q,n,0)if not P else(q,n,0,(q,n)))
 return O
def V(B,W,K,s):
 a=b=0
 for X,T in((B,1),(W,-1)):
  m=X
  while m:
   c=m&-m;q=c.bit_length()-1;m^=c;z=31-q if T<0 else q
   if K>>q&1:a+=130*T;b+=Y[z]*T
   else:a+=100*T;b+=N[z]*T
 n=(B|W).bit_count();x=a+b+int(a*(24-n)/96)
 return x if s==0 else-x
def P(B,W,K,s,v):
 f,t,c=v
 if s==0:X=(B^1<<f)|1<<t;Y=W&~c
 else:Y=(W^1<<f)|1<<t;X=B&~c
 Z=K&~c
 if K>>f&1:Z^=1<<f|1<<t
 elif t>27 if s==0 else t<4:Z|=1<<t
 return X,Y,Z
def Q(p):
 s,a,b=p.split()
 B=sum(1<<i for i,c in enumerate(s)if c in'bB')
 W=sum(1<<i for i,c in enumerate(s)if c in'wW')
 K=sum(1<<i for i,c in enumerate(s)if c in'BW')
 return B,W,K,a=='w',int(b)
def C(B,W,K,s,q,g):
 N=5000 if g<161 else 2500 if g<261 else 1250
 T={};L=[[-1,-1]for _ in range(129)];H=[0]*2048;D=[0];A=[0]
 def X(B,W,K,s,q,g,d,a,b,p):
  D[0]+=1
  if D[0]>N:A[0]=1;return 0
  if q>39:return 0
  v=G(B,W,K,s)
  if not v:return-100000+p
  if g>399:return 0
  c=v[0][2]!=0
  if d<=0 and not c:return V(B,W,K,s)
  if d<0:d=0
  k=B|W<<32|K<<64
  if s:k^=0x9E3779B97F4A7C15
  k^=q<<97|min(400-g,128)<<104
  e=T.get(k);m=-1
  if e:
   y,w,f,z=e
   if w>=d:
    y=y-p if y>99871 else y+p if y<-99871 else y
    if f==1 or f==2 and y>=b or f==3 and y<=a:return y
   m=z
  l=L[p];h=s*1024
  def o(v):
   if v==m:return 1<<30
   c=v[2]
   if c:return 1<<28|c.bit_count()*16|(c&K).bit_count()*8
   if v==l[0]:return 1<<26
   if v==l[1]:return(1<<26)-1
   return H[h+v[0]*32+v[1]]
  v.sort(key=o,reverse=1)
  a0=a;B0=-100001;Z0=v[0]
  for v2 in v:
   nB,nW,nK=P(B,W,K,s,v2)
   y=-X(nB,nW,nK,s^1,0 if v2[2] else q+1,g+1,d-1,-b,-a,p+1)
   if A[0]:return 0
   if y>B0:B0,Z0=y,v2
   if y>a:a=y
   if a>=b:
    if not v2[2]:
     if l[0]!=v2:l[1]=l[0];l[0]=v2
     H[h+v2[0]*32+v2[1]]+=d*d+1
    break
  f=3 if B0<=a0 else 2 if B0>=b else 1
  y=B0+p if B0>99871 else B0-p if B0<-99871 else B0
  T[k]=(y,d,f,Z0)
  return B0
 v=G(B,W,K,s)
 if len(v)==1:return v[0]
 o=sorted(v,key=lambda m:-m[2]);b=o[0]
 for d in range(1,65):
  D[0]=0;A[0]=0;a=-100001;r=[]
  for mv in o:
   nB,nW,nK=P(B,W,K,s,mv)
   y=-X(nB,nW,nK,s^1,0 if mv[2] else q+1,g+1,d-1,-100001,-a,1)
   if A[0]:break
   r.append((y,mv))
   if y>a:a=y
  if A[0]:break
  r.sort(key=lambda t:t[0],reverse=1)
  o=[mv for _,mv in r];b=o[0]
  if r[0][0]>99871:break
 return b
def n(q):return A[F[q]]+str(R[q]+1)
def H(p,g):
 B,W,K,s,q=Q(p);v=C(B,W,K,s,q,g)
 for x in G(B,W,K,s,1):
  if x[:3]==v:return''.join(n(z)for z in x[3])
 return n(v[0])+n(v[1])
def O(t,b):
 q=u.Request(E+t,data=j.dumps(b).encode())
 try:
  with u.urlopen(q)as r:return j.load(r)
 except:exit()
while 1:
 g=O('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=O('/move',{'game':g['game'],'move':H(g['position'],g['plies'])})
