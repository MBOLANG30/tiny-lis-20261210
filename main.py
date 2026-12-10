from bisect import*
import os
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in range(next(d)):
 b=[]
 for _ in range(next(d)):
  j=bisect_left(b,x:=next(d));b[j:j+1]=[x]
 print(len(b),file=w)
