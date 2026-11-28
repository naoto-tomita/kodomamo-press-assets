import re,sys
F,pat=sys.argv[1],sys.argv[2]
node=re.compile(r'^(\s*)<([a-z-]+) id="([^"]+)" name="([^"]*)" x="([^"]*)" y="([^"]*)" width="([^"]*)" height="([^"]*)"')
stack=[]
for l in open(F):
    m=node.match(l)
    if not m: continue
    ind=len(m.group(1))
    while stack and stack[-1][0]>=ind: stack.pop()
    stack.append((ind,m.group(3),m.group(4),m.group(2),m.group(7),m.group(8)))
    if m.group(2)=='text' and re.search(pat,m.group(4)):
        anc=[s for s in stack[:-1] if s[3] in('frame','symbol','instance','section','component')]
        print(m.group(3),m.group(4)[:40],'<=',' > '.join(f"{a[2][:30]}[{a[1]}]" for a in anc[-4:]))
