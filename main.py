# Tiny LIS: patience sorting with bisect tails.
import glob,bisect
p,=glob.glob('/input/*');f=open('/output'+p[6:-2]+'out','w')
for l in[*open(p)][2::2]:
 t=[]
 for x in map(int,l.split()):i=bisect.bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=f)