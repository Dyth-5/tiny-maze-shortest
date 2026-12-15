import os
f=os.listdir('/input')[0];s=open('/input/'+f).read().splitlines();i=1;o=[]
for _ in range(int(s[0])):
 R,C=map(int,s[i].split());i+=1;a=''.join(s[i:i+R]);i+=R
 d=[-1]*len(a);q=[a.index('S')];d[q[0]]=0
 for x in q:
  for y in(x-1,x+1,x-C,x+C):
   if 0<=y<len(a)and a[y]!='#'and d[y]<0 and abs(y%C-x%C)+abs(y//C-x//C)==1:d[y]=d[x]+1;q+=[y]
 o+=[str(d[a.index('E')])]
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
