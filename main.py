import os
f=os.listdir('/input')[0]
t=open('/input/'+f)
o=open('/output/'+f[:-2]+'out','w')
for _ in[0]*int(next(t)):
 h,w=map(int,next(t).split());w+=1;a=''.join(next(t)for _ in[0]*h);g={i for i in range(h*w)if a[i]>'#'};s={a.find('E')};e=a.find('S');d=0
 while s and e not in s:g-=s;d+=1;s={p+u for p in s for u in(1,-1,w,-w)}&g
 print(d if s else-1,file=o)