import os
f=os.listdir('/input')[0]
t=open('/input/'+f)
r=[]
for _ in range(int(next(t))):
 h,w=map(int,next(t).split());w+=1;a=''.join(next(t)for _ in range(h));g={i for i in range(len(a))if a[i]>'#'};s={a.find('S')};e=a.find('E');d=0
 while s and e not in s:g-=s;d+=1;s={p+u for p in s for u in(1,-1,w,-w)}&g
 r.append(str(d if s else-1))
open('/output/'+f[:-2]+'out','w').write('\n'.join(r))