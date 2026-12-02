import json,sys
eng,cfg,out=sys.argv[1:4]
c=json.load(open(cfg,encoding='utf-8'))
s=json.dumps(c,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
h=open(eng,encoding='utf-8').read().replace('/*CONFIG*/',s)
open(out,'w',encoding='utf-8').write(h)
print(out,len(h.encode()))
