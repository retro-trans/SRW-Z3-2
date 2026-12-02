"""Execute native chart traversal, headings and body draw against rebuilt tables."""
import struct
from tools import scenario_chart_source as S,scenario_chart as T,cfw_voice_diagnostic_check as C,ui_hook as H,library_build as L

def headings(elf):
 h=C.Harness(elf,{});result=[]
 def done(m,value=0):m.r[3],m.pc=value,m.lr
 def clear(m):h.mem.write(m.r[3],bytes([m.r[4]&255])*m.r[5]);done(m,m.r[3])
 def cat(m):
  dest=m.r[3];a=h.string(dest);b=h.string(m.r[4])[:m.r[5]];h.mem.write(dest+len(a),b+b'\0');done(m,dest)
 for r in S.source_records():
  for binding in r['stage_bindings']:
   index=binding['stage_table_index'];record=S.STAGE_TABLE+index*52;pointer=h.word(record+4)
   m=h.machine(0x1dd4f0);m.r[3:7]=[pointer,C.BUFFER,256,0]
   def lookup(m):
    if h.string(m.r[3])!=binding['stage'].encode('ascii'):raise ValueError('Native stage name binding differs')
    done(m,record)
   m.hooks={0x69327c:clear,0x1dcd78:lookup,0x1db344:lambda m:done(m,1),0x68f978:cat,0x68a2ac:lambda m:done(m,len(h.string(m.r[3])))}
   m.run({C.STOP},limit=5000)
   result.append(dict(stage=binding['stage'],index=index,prefix=h.string(C.BUFFER).decode('utf8'),steps=m.steps))
 return result

def verify(elf,members,audit,build):
 h=C.Harness(elf,{});bases={4:0x24000000,5:0x25000000};byid={r['id']:r for r in audit};cases=[]
 for mid,data in members.items():h.mem.map(bases[mid],data)
 context=h.toc(-0x48d0);h.put(context+4,C.CTX+0x3000);h.put(context+0x98,C.CTX+0x4000)
 for index,mid in enumerate((4,5)):h.put(C.CTX+0x4000+index*0x9c+0x98,bases[mid])
 def done(m,value=0):m.r[3],m.pc=value,m.lr
 def compare(m):
  a=h.mem.read(m.r[3],m.r[5]);b=h.mem.read(m.r[4],m.r[5]);done(m,(a>b)-(a<b))
 for source in S.source_records():
  row=byid[source['id']];mid=source['member_id'];h.put(C.CTX+0x3024,mid-4)
  for binding in source['stage_bindings']:
   m=h.machine(0x1b97f0);m.r[3:5]=[C.CTX,binding['stage_table_index']]
   m.hooks={0x1db344:lambda m:done(m,1),0x68fadc:compare}
   m.run({C.STOP},limit=10000)
   if m.r[3]!=1 or h.word(C.CTX+0x24)!=bases[mid]+row['record_offset']:raise ValueError('Native synopsis traversal returned wrong record: '+binding['stage'])
   cases.append(dict(stage=binding['stage'],id=source['id'],steps=m.steps))
  draw=[]
  def font(m):draw.append(('font',m.r[3],m.r[4]));done(m)
  def pitch(m):draw.append(('pitch',m.r[3]));done(m)
  def body(m):
   raw=h.string(m.r[3]);text=L.decode(raw,build['mapping'])
   if m.r[7]!=1 or m.r[8]!=0 or text!=row['text'] or (m.f[1],m.f[2])!=(192.,224.):raise ValueError('Native synopsis body draw differs')
   draw.append(('body',len(raw)));done(m)
  m=h.machine(0x1b9d78);m.r[28]=C.CTX;m.f[30]=1.
  m.hooks={0x1bdc54:font,0x1bd18c:pitch,0x14ae4:body}
  m.run({0x1b9dc4},limit=200)
  if draw!=[('font',30,34),('pitch',36),('body',row['encoded_bytes'])]:raise ValueError('Native summary font setup differs')
 return dict(native_stage_variants=len(cases),native_body_draws=len(audit),cases=cases,headers=headings(elf),
  full_body_direct_pointer_verified=True,record_order_and_branch_bindings_preserved=True)
