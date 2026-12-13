import glob;p,=glob.glob('/input/*');_,*a=open(p);p=open(f'/output{p[6:-2]}out','w')
while a:
 R,w=map(int,a.pop(0).split());g,a='#'*w+''.join(a[:R]),a[R:];s,e,d=map(g.find,'SE#');v=f={s}
 while f and e not in f:f={i+o for i in f for o in(-1,1,~w,-~w)if g[i+o:]>'#~'}-v;v|=f;d+=1
 print((-1,d)[e in f],file=p)