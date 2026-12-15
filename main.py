import os,bisect
f,=os.listdir(d:=os.getenv('MAKEFUN_INPUT_DIR','/input'))
a=map(int,open(d+'/'+f).read().split())
o=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):i=bisect.bisect_left(t,x:=next(a));t[i:i+1]=x,
 print(len(t),file=o)