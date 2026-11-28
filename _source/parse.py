import re,sys
F=sys.argv[1]; secfilter=sys.argv[2] if len(sys.argv)>2 else ''
lines=open(F).read().split('\n')
node=re.compile(r'^(\s*)<([a-z-]+) id="([^"]+)" name="([^"]*)" x="([^"]*)" y="([^"]*)" width="([^"]*)" height="([^"]*)"')
stack=[]; nodes=[]
for l in lines:
    m=node.match(l)
    if not m: continue
    ind=len(m.group(1)); 
    while stack and stack[-1][0]>=ind: stack.pop()
    n=dict(ind=ind,type=m.group(2),id=m.group(3),name=m.group(4),w=m.group(7),h=m.group(8),texts=[],parents=[s[1] for s in stack])
    nodes.append(n)
    for s in stack: s[1]['texts'] if False else None
    stack.append((ind,n))
    if m.group(2)=='text':
        for s in stack[:-1]: s[1]['texts'].append(m.group(4))
cur=None
for n in nodes:
    if n['type'] in('section',): cur=n['name']; print('\n##',n['id'],n['name']); continue
    if secfilter and secfilter not in (cur or ''): continue
    if n['ind']<=4 and n['type'] in('frame','symbol','instance','component') and not n['name'].startswith('.'):
        t=' / '.join(x for x in n['texts'] if len(x)>0)[:230]
        print(n['id'],n['type'],n['name'],n['w']+'x'+n['h'],'|',t)
