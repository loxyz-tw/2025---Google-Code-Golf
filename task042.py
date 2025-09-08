def p(g):
 r=[row[:]for row in g]
 t=[(i,j)for i in range(len(g))for j in range(len(g[0]))if g[i][j]==3]
 if not t:return r
 gs=[];v=set()
 for i,j in t:
  if(i,j)not in v:
   g=[];q=[(i,j)];v.add((i,j))
   while q:
    a,b=q.pop(0);g.append((a,b))
    for x in[-1,0,1]:
     for y in[-1,0,1]:
      if x==0 and y==0:continue
      c,d=a+x,b+y
      if(0<=c<len(r)and 0<=d<len(r[0])and r[c][d]==3 and(c,d)not in v):v.add((c,d));q.append((c,d))
   if g:gs.append(g)
 for g in gs:
  if len(g)>4:l(g,r)
  else:n(g,r)
 return r

def l(g,r):
 a,b,c,d=min(x for x,y in g),max(x for x,y in g),min(y for x,y in g),max(y for x,y in g)
 v=[(a,c),(a,d),(b,c),(b,d)];s=set(g)
 cv=[x for x in v if x not in s]
 if len(cv)>=2:v1,v2=cv[0],cv[1]
 else:v1,v2=(a,d),(b,c)
 r1,c1=v1;r2,c2=v2;sl=(r2-r1)/(c2-c1)if c2!=c1 else 0
 sz=max(b-a+1,d-c+1);hs=sz//2
 if sl==1:
  for dr in range(-1,-hs-1,-1):
   for dc in range(-1,-hs-1,-1):
    nr,nc=r1+dr,c1+dc
    if 0<=nr<len(r)and 0<=nc<len(r[0]):r[nr][nc]=8
  for dr in range(1,hs+1):
   for dc in range(1,hs+1):
    nr,nc=r2+dr,c2+dc
    if 0<=nr<len(r)and 0<=nc<len(r[0]):r[nr][nc]=8
 elif sl==-1:
  for dr in range(-1,-hs-1,-1):
   for dc in range(1,hs+1):
    nr,nc=r1+dr,c1+dc
    if 0<=nr<len(r)and 0<=nc<len(r[0]):r[nr][nc]=8
  for dr in range(1,hs+1):
   for dc in range(-1,-hs-1,-1):
    nr,nc=r2+dr,c2+dc
    if 0<=nr<len(r)and 0<=nc<len(r[0]):r[nr][nc]=8

def n(g,r):
 if len(g)==1:return
 a,b,c,d=min(x for x,y in g),max(x for x,y in g),min(y for x,y in g),max(y for x,y in g)
 fs=[(i,j)for i in range(a,b+1)for j in range(c,d+1)]
 op=set(g);fp=[p for p in fs if p not in op]
 if not fp:fp=fs
 if len(fp)==2:
  r1,c1=fp[0];r2,c2=fp[1]
  if r2-r1==c2-c1:nr1,nc1=r1-1,c1-1;nr2,nc2=r2+1,c2+1
  else:nr1,nc1=r1-1,c1+1;nr2,nc2=r2+1,c2-1
  if 0<=nr1<len(r)and 0<=nc1<len(r[0]):r[nr1][nc1]=8
  if 0<=nr2<len(r)and 0<=nc2<len(r[0]):r[nr2][nc2]=8
 elif len(fp)==4:
  a,b,c,d=min(x for x,y in fp),max(x for x,y in fp),min(y for x,y in fp),max(y for x,y in fp)
  r1,c1=a,c;r2,c2=b,d
  if r2-r1==c2-c1:nr1,nc1=r1-1,c1-1;nr2,nc2=r2+1,c2+1
  else:nr1,nc1=r1-1,c1+1;nr2,nc2=r2+1,c2-1
  if 0<=nr1<len(r)and 0<=nc1<len(r[0]):r[nr1][nc1]=8
  if 0<=nr2<len(r)and 0<=nc2<len(r[0]):r[nr2][nc2]=8