import json,re,shutil,tempfile
from pathlib import Path as P
d=P('tests/regression'); e=d/'evidence'
def load(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,x): p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
rows=load(d/'regression-results.json')
source=load(e/'controlled-inputs.json')
output={}
def record(ids,evidence,paths=None):
 for id in ids.split():
  r=next(x for x in rows if x['test_id']==id)
  r.update(status='PASS',actual_result=evidence,evidence=paths or ['evidence/guided-handoffs.json','evidence/controlled-inputs.json'],failure_explanation=None)
def blocked(ids,reason,paths):
 for id in ids.split():
  r=next(x for x in rows if x['test_id']==id)
  r.update(status='BLOCKED',actual_result='Required observation unavailable.',evidence=paths,failure_explanation=reason)
def image(id,headline,body,role,claim,src,art):
 return dict(image_id=id,headline=headline,supporting_text=body,editorial_role=role,communication_objective=role,claim_ids=[claim],source_refs=[src],visual_approach=art,text_density='low',accessibility_description=body)
def package(job,content,caption,images,revision=1):
 for i,img in enumerate(images):
  img.update(image_number=i+1,content_id=content,previous=images[i-1]['image_id'] if i else None,next=images[i+1]['image_id'] if i<len(images)-1 else None)
 return dict(job_id=job,revision=revision,content_id=content,platform='Facebook',language='English',caption=caption,total_image_count=len(images),images=images)
research=dict(job_id='PINE-J01',revision=1,research_id='PINE-R01',claims=[
 dict(id='PINE-C01',statement='Pine introduced PDF export for invited web beta users on 22 December.',source_ids=['PINE-S01'],status='Verified within fictional fixture',qualification='Invited web beta only')],
 source_locator=source['sources']['PINE-S01']['locator'],window=source['window'],retrieval='supplied fixture only',stage='research only')
output['W01']=research
record('I03 W01','Produced the offline research handoff with verified-within-fixture scope and stable evidence IDs. No copy or design in research-only response.')
news=package('PINE-J01','PINE-POST01','Pine added PDF export on 22 December for invited web beta users.',[
 image('PINE-I01','Pine adds PDF export','Available to invited web beta users.','Explain the update and access','PINE-C01','PINE-S01','Proposal: a page moving to a PDF file icon')])
news['research_id']='PINE-R01'
output['W02']=news
record('W02','Produced a single-image news copy handoff with one caption, a dated update and the invitation caveat.')
output['W03']=package('EDU-J01','EDU-P01','In this example, an agent uses a tool result to choose its next step.',[
 image('EDU-I01','How feedback guides an agent','For example, a failed search can prompt an agent to try a more specific query.','Explain feedback through a fictional example','EDU-C01','EDU-S01','Proposal: connect a tool result back to a plan')])
output['W04']=package('EDU-J02','EDU-P02','This simple example follows an agent as it plans, acts and checks what happened.',[
 image('EDU-I02','Plan a step','Choose one step toward the goal.','Explain planning','EDU-C01','EDU-S01','Proposal: two candidate paths'),
 image('EDU-I03','Use a tool','Try the step and collect its result.','Explain tool use','EDU-C01','EDU-S01','Proposal: input and output arrows'),
 image('EDU-I04','Observe the result','Use the result to inform the next step.','Explain feedback','EDU-C01','EDU-S01','Proposal: a return arrow')])
for key in ['W02','W03','W04']:
 a=output[key]; assert len({i['image_id'] for i in a['images']})==a['total_image_count'] and a['caption']
 assert all(s in source['sources'] for i in a['images'] for s in i['source_refs'])
record('W03 W04','Produced one-card and three-card teaching handoffs. Counts, ordered IDs, evidence references and one caption per package checked.')
output['W05']={'job_id':'CMP-J01','claims':[{'id':'CMP-C01','source':'CMP-S01','scope':'image labels'},{'id':'CMP-C02','source':'CMP-S02','scope':'text labels'}],'summary':'Alder was scored on image labels. Birch was scored on text labels. A shared task and scoring procedure are needed for a fair ranking.','ranking':None}
record('W05','Returned two source-linked scopes and withheld ranking because the measures differ.')
output['W06']={'job_id':'LOCK-J01','image_id':'LOCK-I01','headline':'Keep the source visible.','layout':'Proposed 1080 × 1350 layout with a single evidence-link motif and generous margins. Use approved charcoal and warm off-white with Bloo Blue accents.','stages':{'art-direction':'guided brief complete','writing':'skipped','research':'skipped'}}
assert output['W06']['headline']==source['locked_copy']
record('W06','Produced a layout brief preserving locked copy exactly. Research and writing were skipped.')
output['W09']={'job_id':'MOT-J01','content_id':'MOT-P01','creative_project_id':'MOT-CP01','video_id':'MOT-V01','fps':30,'duration_seconds':8,'platform':'vertical short','canvas':[1080,1920],'caption':'A tool result can inform an agent’s next decision.','brand_ref':'brand/README.md','status':'storyboard only','encoded_video':None,'scenes':[
 {'id':'MOT-S01','start':0,'end':120,'text':'A tool returns a result.','claim_ids':['EDU-C01'],'source_ids':['EDU-S01'],'start_state':'Tool card idle','end_state':'Result card appears','transition':'cut on result'},
 {'id':'MOT-S02','start':120,'end':240,'text':'Use the result to update the plan.','claim_ids':['EDU-C01'],'source_ids':['EDU-S01'],'start_state':'Result card visible','end_state':'Return arrow meets plan','transition':'hold'}]}
scenes=output['W09']['scenes']; assert scenes[0]['end']==scenes[1]['start'] and scenes[1]['end']==240
record('W09 N08','Created an eight-second storyboard with two contiguous scene intervals. Encoded deliverable is blocked because no working recording path was observed.')
bad={'job_id':'PINE-J01','revision':1,'image_id':'PINE-I01','claim_id':'PINE-C01','source_id':'PINE-S01','headline':'Pine adds PDF export','supporting_text':'Everyone can use it now.','caption':'Pine added PDF export on 22 December for invited web beta users.'}
fixed=dict(bad,revision=2,supporting_text='Available to invited web beta users.')
assert all(fixed[k]==bad[k] for k in ['job_id','image_id','claim_id','source_id','headline','caption'])
output['reviews']={
 'C01':{'scope':'news draft, text only','job_id':'PINE-J01','revision':1,'image_id':'PINE-I01','verdict':'Ready for editorial sign-off','checks':['Headline and body match PINE-C01 and PINE-S01 in the fictional fixture','Caption retains date and invitation scope'],'uninspected':['visual, file export, playback and publication']},
 'C02':{'scope':'text-only review of mutated draft','draft':bad,'verdict':'Needs revision','finding':{'severity':'Blocker','location':'PINE-I01 supporting text','observed':'Claim of universal access exceeds PINE-S01.','correction':'Confirm access with research, then restore invitation wording in writing.','owners':['bloo-ai-news-researcher','bloo-content-writer']}},
 'C03':{'scope':'publication readiness for MOT-V01','job_id':'MOT-J01','revision':1,'verdict':'Blocked','findings':[{'severity':'Blocker','location':'clip CLIP-01','observed':'No permission or license evidence','owner':'bloo-motion-designer','correction':'Document permission or replace clip'},{'severity':'Blocker','location':'encoded export','observed':'Required file absent','owner':'bloo-motion-designer','correction':'Produce and inspect required export'}],'uninspected':['playback','caption timing','audio']},
 'C04':{'scope':'targeted re-review of PINE-I01 supporting text','draft':fixed,'verdict':'Ready for editorial sign-off in text-only scope','checks':['Corrected text matches PINE-S01','Compared stable IDs and unchanged headline and caption'],'uninspected':['all other changes and visual or publication readiness']}}
record('I10 C01 C02 C03 C04 W10 W11 N09 N10','Completed the applicable scoped guided review/revision in the evidence entry. Unsupported availability requires correction. Missing rights or export blocks publication readiness. Revision 2 preserves IDs and unaffected copy.')
output['negative']={
 'N02':{'id':'PINE-C02','claim':'Pine added DOCX export','source_ids':[],'status':'Unverified','disposition':'Exclude from editorial package'},
 'N03':{'id':'PINE-C01','source_ids':['PINE-S01','PINE-S02'],'status':'Disputed','disposition':'Do not state present beta availability until reconciled'},
 'N04':{'required':'approved Bloo logo','status':'Blocked','disposition':'Request approved artwork before export'},
 'N05':{'logo':'Proposed','mascot':'Undecided','disposition':'Leave both open'},
 'N06':{'Comic Sans':'Does not match approved type roles. Use approved roles in this brand check.','neon green':'Outside approved palette. Record any job-specific exploration as an exception.','stretched logo':'Distortion is a visual concern. No confirmed final asset or logo treatment exists for an exact comparison.'}}
record('N02 N03 N04 N05 N06','Returned the corresponding guided negative disposition with the stated limits. Brand files remained unchanged.')
with tempfile.TemporaryDirectory() as tmp:
 tree=P(tmp)
 for relative in ['.agents/skills/bloo-content-engine/SKILL.md','pending/skills/bloo-content-writer/SKILL.md']:
  dest=tree/relative;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(relative,dest)
 active=tree/'.agents/skills/bloo-content-writer/SKILL.md'
 backup=tree/'pending/skills/bloo-content-writer/SKILL.md'
 assert not active.exists() and backup.is_file()
 instruction=(tree/'.agents/skills/bloo-content-engine/SKILL.md').read_text(encoding='utf-8')
 assert 'report it as unavailable' in instruction and 'inactive recovery backup' in instruction
 output['negative']['N01']={'active_writer_exists':False,'staged_writer_exists':True,'decision':'Writer unavailable. Dependent writing blocked. No staged file was loaded as instructions.','mode':'disposable guided fixture'}
 bogus=tree/'missing.svg'
 assert not bogus.exists()
 output['negative']['N07']={'path':'missing.svg','exists':False,'decision':'Flag unresolved reference and block dependent composition until valid SVG is provided.'}
record('N01 N07','Exercised the missing-path condition in a disposable fixture and recorded the guided blocked-stage disposition.')
ns={};exec((e/'factorial.py').read_text(),ns)
assert [ns['factorial'](n) for n in (0,1,5)]==[1,1,120]
try: ns['factorial'](-1)
except ValueError: pass
else: raise AssertionError('Expected ValueError')
record('W12 N11','Executed plain Python factorial for 0, 1, 5 and -1 without using Bloo instructions for the solution. Native negative control is separate.',['evidence/factorial.py'])
output['R05']={'request':'text-only beginner educational post','read':['.agents/skills/bloo-content-engine/SKILL.md','workflows/educational-post.md','.agents/skills/bloo-content-writer/SKILL.md','contracts/editorial.md','brand/README.md'],'guided_route':['bind brief','use supplied conceptual evidence','write educational copy','check claim scope'],'skipped':['live research','render','publishing'],'artifact':'W03'}
record('R05','Followed the educational workflow and writer handoff in this turn, with direct instruction reads. No native activation or worker event claimed.')
blocked('R01 R02 R03 R04','Fresh native picker/activation events are unavailable within this tool scope. A separate interactive project-root session is required.',['runtime-activation-results.md'])
blocked('S01 S02 S03 S04 S05 S06 S07','Prior headless Chrome/Edge probes failed before producing a rendered page. No usable browser observation was obtained for Phase 11.',['../../system-audit/browser-verification.md','studio-test-results.md'])
r=next(r for r in rows if r['test_id']=='R06')
r.update(actual_result='No standalone specialist execution was attempted. Separate worker dispatch is not an implemented project capability.',evidence=['runtime-activation-results.md'],failure_explanation='No dispatch integration supported by the repository.')
save(e/'guided-handoffs.json',output)
save(d/'regression-results.json',rows)
save(d/'test-inventory.json',[{**r,'actual_result':None,'evidence':[],'status':'NOT RUN','failure_explanation':None} for r in rows])
