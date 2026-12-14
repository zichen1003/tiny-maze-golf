from glob import*
p=glob('/input/*')[0];o=open('/output'+p[6:-2]+'out','w');t=open(p).read().split()[1:]
while t:
 r,w=int(t.pop(0)),int(t.pop(0))+1;g='#'.join(map(t.pop,[0]*r))+'#'*w;f=v={g.find('S')};e=g.find('E');d=0
 while f and{e}-f:f={y for x in f for y in(x-1,x+1,x-w,x+w)if g[y]>'#'}-v;v|=f;d+=1
 print([d,-1][not f],file=o)