import bisect,os
f=os.listdir(os.getenv('MAKEFUN_INPUT_DIR','/input'))[0]
a=map(int,open(os.getenv('MAKEFUN_INPUT_DIR','/input')+'/'+f).read().split())
o=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):j=bisect.bisect_left(d,v:=next(a));d[j:j+1]=v,
 print(len(d),file=o)