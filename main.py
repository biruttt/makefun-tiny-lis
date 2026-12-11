from os import*
from bisect import*
del open
chdir(getenv('MAKEFUN_INPUT_DIR','/input'))
f,=listdir()
o=open(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
i=map(int,open(f).read().split())
for _ in[0]*next(i):
 t=[]
 for x in map(next,[i]*next(i)):
  j=bisect(t,x-1);t[j:j+1]=x,
 print(len(t),file=o)
