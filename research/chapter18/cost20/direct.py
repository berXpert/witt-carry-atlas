from runpy import run_path
import sys
load=run_path('../prefix/ties.py')['load']
words=[''.join(str(1+int(i)) for i in f'{index:013b}')+'2212' for index in (3116,3180)]
for w,(a,b) in load(sys.argv[1],dict.fromkeys(words,37186)):
    def first(r,base):
        return next((i-base,(i*r[i])%3)for i in range(base,len(r))if i%3 and r[i])
    print(w,first(a,13122),first(b,26244))
for w,(a,b) in load(sys.argv[1],dict.fromkeys([w+'1' for w in words],34506)):
    print(w,[(i-32805,a[i])for i in range(32805,34507) if a[i]])
