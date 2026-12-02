"""Append exact drawer lookups while preserving loaded VAs and ELF tail data."""
import struct
from tools import ui_hook as H

def append(elf,table,entries,reserve=0x10000):
 phoff,shoff,phs,shs=H._headers(elf);p=phs[1];end=p[2]+p[5];rd=H._reader(elf,phs);before=H.slot_map(rd)
 mask,slots=struct.unpack('>II',rd(H.EXT_VA+8,8));rows={};occupied=set();locations={}
 for row in entries:
  key,en=bytes(row['key']),bytes(row['english'])
  if H.extent(key+b'\0')!=len(key)or H.check_english(key,en):raise ValueError('Invalid relocated drawer string: '+row['id'])
  if key in rows and rows[key]['english']!=en:raise ValueError('Ambiguous relocated text key')
  rows[key]=row
 for i in range(mask+1):
  _,kp,_,n,_=struct.unpack('>IIIHH',rd(slots+i*16,16))
  if kp:occupied.add(i);locations[rd(kp,n)]=slots+i*16
 added=len(set(rows)-set(before))
 if (len(before)+added)/(mask+1)>.5:raise ValueError('Drawer lookup load exceeds certified limit')
 cursor=(table['used_bytes']+15)&~15
 needed=cursor+sum(len(k)+1 if k not in before else 0 for k in rows)+sum(len(r['english'])+1 for r in rows.values())+reserve
 grow=max(0,(needed-table['ext_size']+0xffff)//0x10000*0x10000);maximum=table['ext_size']+grow
 next_va=min((s[3]for s in phs if s[0]==1 and s[5]and s[3]>=p[3]+p[6]),default=0x100000000)
 if p[3]+p[6]+grow>next_va:raise ValueError('Drawer extension overlaps another LOAD')
 out=bytearray(elf[:end])+bytearray(grow)+bytearray(elf[end:]);spans=[]
 struct.pack_into('>Q',out,40,shoff+grow)
 for i,s in enumerate(phs):
  row=list(s)
  if i==1:row[5]+=grow;row[6]+=grow
  elif row[2]>=end:row[2]+=grow
  H.PH.pack_into(out,phoff+i*H.PH.size,*row)
 for i,s in enumerate(shs):
  row=list(s)
  if row[1]!=8 and row[5]and row[4]>=end:row[4]+=grow
  H.SH.pack_into(out,shoff+grow+i*H.SH.size,*row)
 def put(va,raw):
  at=p[2]+va-p[3]
  if not p[3]<=va or at+len(raw)>end+grow:raise ValueError('Relocated edit outside data LOAD')
  out[at:at+len(raw)]=raw;spans.append((at,at+len(raw)))
 def allocate(raw):
  nonlocal cursor
  if cursor+len(raw)>maximum:raise ValueError('Relocated drawer allocation exhausted')
  va=H.EXT_VA+cursor;at=p[2]+va-p[3]
  if any(out[at:at+len(raw)]):raise ValueError('Relocated text overwrites occupied storage')
  put(va,raw);cursor+=len(raw);return va
 cases=[]
 for key,row in rows.items():
  en=row['english']
  if key in before:location=locations[key]
  else:
   h=H.fnv1a(key);i=h&mask
   while i in occupied:i=(i+1)&mask
   occupied.add(i);location=slots+i*16;put(location,struct.pack('>IIIHH',h,allocate(key+b'\0'),0,len(key),0))
  ptr=allocate(en+b'\0');put(location+8,struct.pack('>I',ptr));cases.append(dict(id=row['id'],pointer=ptr,encoded_bytes=len(en)))
 restored=bytearray(out[:end]+out[end+grow:])
 for a,z in spans:
  if a<end:restored[a:z]=elf[a:z]
 restored[40:48]=elf[40:48];restored[phoff:phoff+len(phs)*H.PH.size]=elf[phoff:phoff+len(phs)*H.PH.size]
 restored[shoff:shoff+len(shs)*H.SH.size]=elf[shoff:shoff+len(shs)*H.SH.size]
 if restored!=elf:raise ValueError('ELF edits escape drawer allocations/header relocation')
 final=bytes(out);after_headers=H._headers(final)[2];read=H._reader(final,after_headers);after=H.slot_map(read)
 for index,(s,n)in enumerate(zip(phs,after_headers)):
  if s[0]==1 and s[5]and s!=p:
   old_load=elf[s[2]:s[2]+s[5]];new_load=bytearray(final[n[2]:n[2]+n[5]])
   if index==0 and s[2]==0:
    new_load[:phoff+len(phs)*H.PH.size]=old_load[:phoff+len(phs)*H.PH.size]
   if s[3:]!=n[3:]or old_load!=new_load:raise ValueError('Existing executable LOAD changed')
 for key,ptr in before.items():
  if key not in rows and after[key]!=ptr:raise ValueError('Unrelated drawer binding changed')
  length=H.extent(rd(ptr,min(H.MAX_ENGLISH_EXTENT+2,p[3]+p[5]-ptr)),cap=H.MAX_ENGLISH_EXTENT)+1
  if read(ptr,length)!=rd(ptr,length):raise ValueError('Existing drawer payload changed')
 return final,dict(cases=cases,entries=len(after),added_keys=added,used_bytes=cursor,ext_size=maximum,headroom_bytes=maximum-cursor,
  data_growth=grow,original_payloads_preserved=True,existing_load_vas_and_contents_preserved=True,elf_tail_relocated=True,modified_data_ranges=spans)
