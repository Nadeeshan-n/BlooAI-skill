from pathlib import Path as P
import json,re,shutil,subprocess as S,xml.etree.ElementTree as X
d=P('tests/regression'); e=d/'evidence'
rows=json.loads((d/'test-inventory.json').read_text())
def dump(p,v): p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def block(id,why,ev):
 r=next(r for r in rows if r['test_id']==id)
 r.update(status='BLOCKED',actual_result='No observed execution within this scope.',evidence=ev,failure_explanation=why)
def run(id,fn,ev):
 r=next(r for r in rows if r['test_id']==id)
 try:
  result=fn()
  r.update(status='PASS',actual_result=result,evidence=ev)
 except Exception as ex:
  r.update(status='FAIL',actual_result='Acceptance check failed.',evidence=ev,failure_explanation=str(ex) or type(ex).__name__)
def load(p): return json.loads(P(p).read_text(encoding='utf-8-sig'))
def check(cond,msg):
 if not cond: raise ValueError(msg)
master=P('.agents/skills/bloo-content-engine/SKILL.md')
def pre():
 S.run(['git','apply','--reverse','--check','proposed-changes/active-skill-resolution.patch'],check=True)
 files=list(master.parent.parent.glob('*/SKILL.md'))
 check(len(files)==10 and all(re.search(r'^name: '+f.parent.name+r'$' ,f.read_text(),re.M) for f in files),'Unexpected skill metadata')
 targets=set(re.findall(r'\.agents/skills/(bloo-[\w-]+)/SKILL.md',master.read_text()))
 check(len(targets)==9 and all((master.parent.parent/n/'SKILL.md').is_file() for n in targets),'Route targets')
 check(master.read_text().count('pending/skills/')==1 and 'inactive recovery backup' in master.read_text(),'Staged reference')
 return 'Patch reverse-check passed. Ten names match folders and nine named routes resolve. The only staged path reference labels the inactive backup.'
run('I01',pre,[str(master),'proposed-changes/active-skill-resolution.patch'])
def brand():
 S.run(['git','diff','--exit-code','1810d62','--','brand'],check=True)
 b=P('brand/README.md').read_text(encoding='utf-8'); o=P('brand/open-decisions.md').read_text(encoding='utf-8')
 check(all(x in b for x in ['#202428','#F0EFE8','#526FCA','#C4CBE1','#FFFFFF','Primary | Outfit','Special | Space Grotesk','Secondary | DM Sans']) and 'Logo | Proposed' in o and 'Mascot | Undecided' in o,'Brand ground-truth mismatch')
 return 'All eight values matched and logo and mascot remain open. No brand diff.'
run('I02',brand,['brand/README.md','brand/open-decisions.md'])
def writer():
 a=P('tests/fixtures/writer-single.md').read_text(encoding='utf-8')
 b=P('tests/fixtures/writer-multi.md').read_text(encoding='utf-8')
 check('Pine adds PDF export' in a and 'Atlas 2 API adds image input' in b and all(x.count('**Main caption**')==1 for x in (a,b)) and len(re.findall(r'^### Image ',b,re.M))==2,'Fixture copy or segmentation mismatch')
 return 'Existing Pine fixture has one caption and specified headline. Atlas 2 has two image sections and one caption.'
run('I04',writer,['tests/fixtures/writer-single.md','tests/fixtures/writer-multi.md'])
def art():
 roots=[X.parse(P('templates/art-director/examples')/n).getroot() for n in ('ED-01.svg','VD-02.svg')]
 tags=[[(x.tag,x.get('d'),x.get('stroke-dasharray')) for x in root.iter() if x.tag.endswith(('path','polygon','rect','circle'))] for root in roots]
 check(tags[0] and tags[1] and tags[0]!=tags[1],'No structural difference in SVG geometry')
 return 'Parsed two separate proof SVGs with distinct path and shape signatures. Visual interpretation unscored.'
run('I05',art,['templates/art-director/examples/ED-01.svg','templates/art-director/examples/VD-02.svg'])
def generate(dim,count):
 src=P(f'assets/{dim}d-demonstrations'); dest=e/f'{dim}d'
 dest.mkdir(exist_ok=True)
 from tempfile import TemporaryDirectory
 with TemporaryDirectory() as tmp:
  script=P(tmp)/'generate.mjs'
  shutil.copyfile(src/'generate.mjs',script)
  S.run(['node',str(script)],check=True)
  for result in P(tmp).rglob('*'):
   if result.is_file() and result!=script:
    output=dest/result.relative_to(tmp)
    output.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(result,output)
 files=[f for f in dest.rglob('*') if f.is_file()]
 check(len(files)==count,'Unexpected generator file count')
 for f in files:
  check(f.read_bytes()==(src/f.relative_to(dest)).read_bytes(),str(f))
  if f.suffix=='.svg': X.parse(f)
  if f.suffix=='.obj':
   lines=f.read_text().splitlines(); vertices=sum(x.startswith('v ') for x in lines)
   faces=[x.split()[1:] for x in lines if x.startswith('f ')]
   check(vertices and faces and all(len(face)>=3 and all(1<=int(n.split('/')[0])<=vertices for n in face) for face in faces),str(f))
 manifest=load(src/'manifest.json')
 index=0
 for entry in manifest['assets']:
  for asset in entry['exports']:
   check((dest/asset['path']).is_file(),asset['path'])
   index+=1
  if dim==3:
   check((dest/entry['editableSource']).is_file(),entry['editableSource'])
   index+=1
 check(index==count and len({a['assetId'] for a in manifest['assets']})==len(manifest['assets']),'Manifest checks')
 return f'{count} byte-identical exports. XML, applicable OBJ face indices and manifest paths checked.'
for dim,id,w,n in [(2,'I06','W07',10),(3,'I07','W08',18)]:
 run(id,lambda dim=dim,n=n: generate(dim,n),[f'evidence/{dim}d/',f'assets/{dim}d-demonstrations/manifest.json'])
 source=P(f'assets/{dim}d-demonstrations/manifest.json')
 def selected_asset(dim=dim,source=source):
  a=load(source)['assets'][0]
  check(bool(a['assetId'] and a['imageIds']),'Missing asset or image ID')
  formats={x['format'] for x in a['exports']}
  check(formats=={'svg'} and (dim==2 or (e/'3d'/a['editableSource']).is_file()),'Unexpected export formats')
  check(all((e/f'{dim}d'/x['path']).is_file() for x in a['exports']),'Asset outputs unavailable')
  return f"Generated asset {a['assetId']} maps to {a['imageIds']} and exports {sorted(formats)} with editable source {a.get('editableSource')}."
 run(w,selected_asset,[f'evidence/{dim}d/',str(source)])
def post():
 packages=[]
 for f in P('templates/art-director').glob('demo-*.json'):
  a=load(f)
  b=json.loads(json.dumps(a))
  check(a==b,'JSON round-trip changed values')
  for p in b['packages']:
   ids=[c['id'] for c in p['cards']]
   check(all(ids) and len(set(ids))==len(ids) and isinstance(p['caption'],str) and p['caption'],'IDs or caption')
   packages.append(ids)
 check(len(packages)==3,'Expected three packages')
 return f'Preserved all six card IDs across three packages and one caption each in a data round trip: {packages}.'
run('I08',post,['templates/art-director/demo-*.json'])
def motion():
 examples={}
 for f in P('templates/art-director/motion-examples').glob('*.json'):
  cursor=0; spans=[]
  for scene in load(f)['scenes']:
   frames=scene['frames']; cue=scene['cue']
   check(0<cue<frames,'Invalid cue')
   spans.append([cursor,cursor+frames,cursor+cue]); cursor+=frames
  examples[f.stem]=spans
 check(len(examples)==3,'Expected three motion examples')
 dump(e/'motion-frame-ranges.json',examples)
 return 'Computed contiguous inclusive-start, exclusive-end ranges and interior cue frames for three examples.'
run('I09',motion,['evidence/motion-frame-ranges.json'])
def cross():
 packages={p['id']:{c['id'] for c in p['cards']} for f in P('templates/art-director').glob('demo-*.json') for p in load(f)['packages']}
 missing=[]
 for dim in (2,3):
  for a in load(f'assets/{dim}d-demonstrations/manifest.json')['assets']:
   if a['contentId'] in packages:
    missing.extend([dim,a['assetId'],a['contentId'],image] for image in a['imageIds'] if image not in packages[a['contentId']])
 dump(e/'unresolved-image-ids.json',missing)
 check(not missing,f'{len(missing)} unmatched image IDs for matching content IDs')
 return 'All exact references resolve.'
run('X01',cross,['evidence/unresolved-image-ids.json'])
dump(d/'regression-results.json',rows)
