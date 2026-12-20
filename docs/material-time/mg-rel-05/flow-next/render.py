"""Generate a four-page dispatch atlas with named agent destinations."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from dispatch import HERE, read, validate, consumers, HEADINGS

for style in ['Regular','Bold','Black']:
    fm.registerFont(TTFont(style,'/usr/share/fonts/truetype/lato/Lato-'+style+'.ttf'))

W,H=820,1130
navy='#102b43'
ink='#19384e'
low='#445e70'
grey='#e1e9ed'
line='#859daa'
cmap=dict(Q='#294d69',A='#1756ab',B='#007563',C='#7445aa')
tints=dict(Q='#eaf2f8',A='#eaf2ff',B='#e4f6f1',C='#f3edfd')
white='#ffffff'
plan=read()
tasks=validate(plan)
path=HERE/'output/pdf/atlas.pdf'
path.parent.mkdir(exist_ok=True,parents=True)
pdf=Canvas(str(path),pagesize=(W,H),invariant=True,pageCompression=1)
pdf.setTitle('MG-REL   /   Three-agent research plan')
pdf.setAuthor('MG-REL')
def text(x,y,s,size=13,font='Regular',color=ink,align='left',limit=None):
    if limit:
        assert fm.stringWidth(s,font,size)<=limit,(s,limit)
    pdf.setFont(font,size)
    pdf.setFillColor(HexColor(color))
    {'left':pdf.drawString,'center':pdf.drawCentredString,'right':pdf.drawRightString}[align](x,H-y,s)

def wrap(x,y,s,w,size=13,lines=3,leading=16,color=low):
    parts=[]
    for word in s.split():
        if parts and fm.stringWidth(parts[-1]+' '+word,'Regular',size)<=w:
            parts[-1]+=' '+word
        else:
            parts.append(word)
    assert len(parts)<=lines,(len(parts),s)
    for i,part in enumerate(parts):
        text(x,y+i*leading,part,size,color=color,limit=w)

def box(x,y,w,h,fill,r=8):
    pdf.setFillColor(HexColor(fill))
    pdf.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)

def arrow(x1,y1,x2,y2,stroke=line):
    pdf.setStrokeColor(HexColor(stroke))
    pdf.setLineWidth(1.3)
    pdf.line(x1,H-y1,x2,H-y2)
    dx,dy=(1,0) if x2>x1 else (0,1)
    for k in (-3,3):
        pdf.line(x2,H-y2,x2-5*dx+k*dy,H-y2+5*dy+k*dx)

def base(owner,i,title,sub):
    pdf.bookmarkPage(owner)
    pdf.addOutlineEntry(plan['owners'][owner],owner)
    box(0,0,W,H,'#f8fafb',0)
    box(0,0,W,7,cmap[owner],0)
    text(35,42,'MG-REL     /     NEXT-96',14,'Black',cmap[owner])
    for j,key in enumerate('QABC'):
        x=605+45*j
        box(x,22,36,29,cmap[key] if key==owner else tints[key],6)
        text(x+18,42,key,14,'Black',white if key==owner else cmap[key],'center')
        pdf.linkRect('',key,(x,H-51,x+36,H-22),relative=0,thickness=0)
    text(35,92,title,31,'Black',navy,limit=753)
    text(35,122,sub,15,'Regular',low,limit=753)
    box(35,1076,750,1,grey,0)
    text(35,1100,'20 DEC 2026     /     PLAN ONLY     /     SOURCE  6d83a3e6',11,'Bold',low)
    text(785,1100,f'{i:02}    /    04',12,'Black',cmap[owner],'right')

def coordinator():
    base('Q',1,'Three agents, one release decision','Read down each branch. Q controls shared resources, study releases and publication.')
    box(35,151,750,65,navy)
    text(52,176,'Q0    Verify the starting point',17,'Black',white)
    text(52,198,'Pin the latest audited window. Check inputs, staffing and capacity before assigning A1, B1 and C1.',13,'Regular',white)
    for i,(owner,scope,first,inputs,gate,trial,task) in enumerate([
        ('A','Geometry','Rebuild h12 and h20. Check which distance bands admit the same deleted slots and comparable cuts.','A3   B2   C2','Q1','New paired graphs','A4'),
        ('B','Memory','Check composition bounds and bridge laws. Freeze g6 and g7 expectations from the g3 cuts.','B2   C2','Q2','Fresh continuations','B3'),
        ('C','Dynamics','Verify the solvers. Benchmark g6 and g7. Design a clock that must transfer between processes.','C3','Q3','Probe calibration','C4')]):
        x=35+255*i
        color=cmap[owner]
        arrow(x+120,216,x+120,238)
        box(x,240,240,138,tints[owner])
        text(x+14,267,owner+'    /    '+scope,17,'Black',color)
        text(x+14,288,owner+'1–'+owner+('2' if owner=='B' else '3')+'    •    START HERE',11,'Black',color)
        wrap(x+14,311,first,211,13,4,16)
        arrow(x+120,378,x+120,397)
        box(x,399,240,64,color)
        text(x+13,422,gate+'    Approve '+scope.lower(),14,'Bold',white)
        text(x+13,445,'Requires    '+inputs,12,'Regular',white)
        arrow(x+120,463,x+120,483)
        box(x,485,240,49,tints[owner])
        text(x+12,515,task+'    '+trial,14,'Black',color,limit=220)
    text(35,567,'COORDINATOR CHECKPOINTS',12,'Black',low)
    text(785,567,'No release follows automatically.',12,'Bold',low,'right')
    steps=[
        ('Q4','A4   B4','Seal distance predictions','A5 tests g6. C5 also needs C4. B5 reviews both.'),
        ('Q5','B3   B5','Decide on local growth','A6 grows graphs. C6 probes them. B6 freezes predictions.'),
        ('Q6','B6','Check blind eligibility','A7 generates. C7 measures. B7 scores untouched histories.'),
        ('Q7','B7','Consider a quantum test','A8 prepares inputs. C8 runs controls. B8 challenges the result.'),
        ('Q8','B8','Publish integrated results','Archive verdicts, uncertainty, missing data and next commands.')]
    for j,(key,req,stage,notes) in enumerate(steps):
        y=585+70*j
        box(35,y,750,54,'#edf2f5')
        box(35,y,57,54,navy)
        text(63,y+33,key,16,'Black',white,'center')
        text(110,y+23,stage,15,'Black',ink)
        text(110,y+42,'Requires   '+req,11,'Bold',low)
        wrap(352,y+25,notes,421,13,2,15)
        if j<4:
            arrow(63,y+54,63,y+69)
    box(35,953,750,100,'#fff0db')
    text(52,980,'If a branch stops',16,'Black','#934610')
    wrap(52,1003,'Record the failed check, evidence hash and next safe action. Hold dependent tasks. Continue independent branches. Q publishes partial findings even if later stages never open.',705,14,3,18)
    pdf.showPage()

def agent(owner,i):
    color=cmap[owner]
    base(owner,i,'Agent '+owner+'    /    '+plan['owners'][owner],HEADINGS[owner][0])
    for x,label in [(35,'REQUIRES'),(154,'TASK   /   ACCEPTANCE CHECK'),(620,'DELIVER   /   SEND TO')]:
        text(x,159,label,11,'Black',low)
    for j in range(8):
        k=owner+str(j+1)
        n=tasks[k]
        y=174+103*j
        box(35,y,91,92,tints[owner])
        req=n['requires']
        for idx,r in enumerate(req):
            text(80.5,y+51+(idx-(len(req)-1)/2)*19,r,14,'Black',cmap[r[0]],'center')
        arrow(127,y+46,146,y+46)
        box(148,y,444,92,'#ecf1f4')
        text(161,y+22,k,14,'Black',color)
        text(198,y+22,n['title'],15,'Black',navy,limit=383)
        wrap(161,y+42,n['action'],418,12.5,4,14.4)
        arrow(593,y+46,613,y+46)
        box(615,y,170,92,tints[owner])
        text(627,y+25,n['artifact'].split('/')[-1],13,'Bold',color,limit=148)
        text(627,y+48,'HAND OFF TO',10,'Black',low)
        text(627,y+70,'   '.join(consumers(tasks,k)),13,'Black',color,limit=150)
    box(35,1008,750,47,navy)
    text(49,1037,'STOP',13,'Black','#ffcf98')
    text(103,1037,'If any input is missing, report the blocker to Q. Never substitute cases or open sealed data.',13,'Regular',white)
    pdf.showPage()

if __name__=='__main__':
    coordinator()
    for i,owner in enumerate('ABC',2):
        agent(owner,i)
    pdf.save()
