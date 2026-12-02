"""Relocate oversized battle captions behind safe native-buffer display keys.

The native constructor copies literal \\n-separated SRVC text into a 134-byte
caption field. Long mapped English can overwrite adjacent state. Keep a short
CP932 key in that field and let the existing draw hook supply the complete,
permanently allocated caption with real LF separators.
"""
import hashlib
from tools import voice_build as V

CAPACITY=134
PREFIX='訳声'

def display_bytes(text,mapping):
 return V.encode(text,mapping).replace(b'\\n',b'\n')

def key(text):
 suffix=hashlib.sha256(text.encode('utf8')).hexdigest()[:16]
 return (PREFIX+''.join(chr(ord(c)+0xfee0)for c in suffix)).encode('cp932')

def encode(text,mapping):
 raw=V.encode(text,mapping)
 return key(text)if len(display_bytes(text,mapping))+1>CAPACITY else raw

def entries(texts,mapping):
 result={};identities={}
 for sid,text in texts.items():
  display=display_bytes(text,mapping)
  if len(display)+1<=CAPACITY:continue
  marker=key(text)
  if len(marker)+1>CAPACITY:raise ValueError('Battle-caption key exceeds native field')
  if marker in identities and identities[marker]!=text:raise ValueError('Battle-caption key collision')
  identities[marker]=text
  row=result.setdefault(marker,dict(id='battle-caption:'+hashlib.sha256(text.encode('utf8')).hexdigest()[:16],key=marker,english=display,string_ids=[],text=text))
  row['string_ids'].append(sid)
 return list(result.values())

def hook_entries(original,mapping):
 from tools import eboot_text as E
 texts=V.expanded(V.translations(),E.resolver())
 return [dict(id=r['id'],key=r['key'],english=r['english'])for r in entries(texts,mapping)]
