from pathlib import Path
import re,itertools
for folder in ('05','06-07'):
 conf=[(Path(folder)/f'R{i}.txt').read_text() for i in range(6)]
 def net(a):return a.rsplit('.',1)[0]
 direct=[re.findall(r'ip address (\S+) 255.255.255.0\n',s) for s in conf]
 assert len(set(sum(direct,[])))==18
 table=[{net(a):None for a in addresses} for addresses in direct]
 owner={a:i for i,A in enumerate(direct) for a in A}
 for i,s in enumerate(conf):
  for target,via in re.findall(r'ip route (\S+) \S+ (\S+)',s):
   if via in owner:
    assert net(via) in table[i]
    table[i][net(target)]=owner[via]
 links=set()
 for proto in ('rip','ospf 1'):
  ann={}
  for i,s in enumerate(conf):
   if 'router '+proto in s:
    block=s.split('router '+proto)[1].split(' exit')[0]
    ann[i]={net(a) for a in re.findall('network (\\S+)',block)}
    assert ann[i]<=table[i].keys()
  if proto=='rip':assert 'redistribute ospf 1 metric 2' in conf[0] and 'redistribute static metric 2' in conf[0]
  else:assert 'redistribute rip subnets' in conf[0] and 'redistribute static subnets' in conf[0]
  for a,b in itertools.permutations(ann,2):
   if ann[a]&ann[b]:links.add((a,b))
 # Re-announce routes learned by R0 after the other domain converges.
 for _ in range(6):
  for a,b in sorted(links):
   for n in list(table[b]):table[a].setdefault(n,b)
 pcs=[direct[i][k] for i,k in [(1,0),(2,0),(2,1),(3,0),(3,1),(5,0),(5,1),(4,0)]]
 rows=['source,destination,routers']
 for a,b in itertools.permutations(range(8),2):
  i=owner[pcs[a]];path=[]
  while True:
   assert i not in path and i!=None
   path.append(i)
   if i==owner[pcs[b]]:break
   i=table[i].get(net(pcs[b]),table[i].get('0.0.0'))
  rows.append(f'PC{a},PC{b},'+' > '.join('R'+str(j) for j in path))
 if folder=='06-07':
  assert conf[0].count('ip nat inside\n')==3 and 'ip nat outside' in conf[0] and conf[0].count('default-information originate')==2
  assert all('permit '+net(a)+'.0 0.0.0.255' in conf[0] for a in pcs)
 print(folder,len(rows)-1,'paths')
 (Path(folder)/'paths.csv').write_text('\n'.join(rows)+'\n')
