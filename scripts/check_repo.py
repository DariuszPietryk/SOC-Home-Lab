#!/usr/bin/env python3
"""Check portfolio files; --update-bundle declares missing earlier-portfolio dependencies.
No live infrastructure is tested. Pattern checks are not a complete secret scanner.
"""
from pathlib import Path
from urllib.parse import unquote
import argparse,hashlib,ipaddress,json,re,struct,sys,xml.etree.ElementTree as ET
parser=argparse.ArgumentParser()
parser.add_argument('--update-bundle',action='store_true',help='Allow explicitly listed old-portfolio files absent from the additive update only')
args=parser.parse_args()
ROOT=Path(__file__).resolve().parents[1]
errors=[];dependencies=set();files=[]
for p in ROOT.rglob('*'):
 if p.is_file() and '.git' not in p.relative_to(ROOT).parts and '__pycache__' not in p.parts:files.append(p)
expected=set()
if args.update_bundle:
 expected=set(json.loads((ROOT/'docs/update-baseline-2026-11-29.json').read_text())['existing_files'])
blocked_ext={'.pdf','.docx','.zip','.tar','.tgz','.vmdk','.vdi','.qcow2','.vhd','.vhdx','.ova','.ovf','.iso','.log','.pcap','.pcapng','.pem','.key','.p12','.pfx','.kdbx','.crt','.cer','.csr','.srl','.pub','.msi','.deb','.rpm','.exe','.sqlite3','.gguf','.safetensors','.onnx','.pt','.pth','.7z','.gz','.xz','.vmsn','.vmem','.vmss','.nvram','.vmx','.dmp','.evtx','.ovpn','.jsonl','.ndjson','.har'}
blocked_names={'.env','client.keys','local.yml','ossec.conf','filebeat.yml','archives.json','alerts.json','wazuh-passwords.txt','wazuh-install-files.tar','.DS_Store','server.config.yaml','client.config.yaml','known_hosts','authorized_keys','credentials','credentials.json','secrets.json','secrets.yaml','secrets.yml','token'}
patterns={
 'private home path':r'/(?:Users|home)/[A-Za-z0-9._-]+/',
 'MAC identifier':r'(?i)(?<![a-f0-9])(?:[a-f0-9]{2}:){5}[a-f0-9]{2}(?![a-f0-9])',
 'MAC-derived interface':r'\benx[a-fA-F0-9]{12}\b',
 'domain SID':r'\bS-1-5-21-\d+-\d+-\d+(?:-\d+)?\b',
 'opaque UUID':r'\b[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}\b',
 'GitHub token':r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b',
 'cloud key':r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
 'JWT-like value':r'\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b',
 'key material':r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
 'personal email/UPN':r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
 'live hook':r'/api/v1/hooks/(?!REPLACE_WITH_PRIVATE_ID|YOUR_|<|\[|\{)[A-Za-z0-9_-]{12,}',
 'credential-like assignment':r"""(?i)\b(?:password|passwd|api[_-]?key|access[_-]?token|secret)\s*[:=]\s*["']?(?!REPLACE|YOUR_|PRIVATE|EXAMPLE|PLACEHOLDER)[A-Za-z0-9+/=_-]{16,}""",
}
patterns.update({
 'credential in URL':r'https?://[^/\s:@]+:[^/\s@]+@',
 'literal authorization value':r'(?i)authorization[\"\']?\s*[:=]\s*[\"\']?(?:bearer|basic)\s+(?!YOUR_|REPLACE_|PRIVATE_|EXAMPLE_|PLACEHOLDER)[A-Za-z0-9._+/=-]{20,}',
})
text_ext={'.md','.txt','.xml','.json','.svg','.py','.ps1','.sh','.example','.yaml','.yml'}
for p in files:
 rel=p.relative_to(ROOT).as_posix()
 if any(part in {'private','raw-evidence','reports','collections','state','models','.ssh','.aws'} for part in p.relative_to(ROOT).parts):errors.append(f'{rel}: private/runtime directory')
 if p.suffix.lower() in blocked_ext or p.name in blocked_names or p.name.endswith(('.token','.password','.credentials','.db-wal','.db-shm','.sqlite-wal','.sqlite-shm')) or (p.name.startswith('.env.') and p.name!='.env.example'):errors.append(f'{rel}: excluded file type/name')
 if p.suffix in text_ext or p.name=='.gitignore':
  s=p.read_text()
  if rel!='scripts/check_repo.py':
   for label,pattern in patterns.items():
    for m in re.finditer(pattern,s):errors.append(f'{rel}:{s[:m.start()].count(chr(10))+1}: possible {label}; value withheld')
   for m in re.finditer(r'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])',s):
    try:addr=ipaddress.ip_address(m.group())
    except ValueError:continue
    if str(addr) not in {'127.0.0.1','0.0.0.0'}:errors.append(f'{rel}: concrete address; value withheld')
 if p.suffix=='.md':
  s=re.sub(r'```[^\n]*\n.*?```','',p.read_text(),flags=re.S)
  for target in re.findall(r'!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)',s):
   if target.startswith(('https:','http:','mailto:','#')):continue
   link=unquote(target.split('#')[0].strip('<>'))
   if not link:continue
   dest=(p.parent/link).resolve()
   if not dest.is_relative_to(ROOT):errors.append(f'{rel}: link outside repo')
   elif not dest.exists():
    target_rel=dest.relative_to(ROOT).as_posix()
    if target_rel in expected:dependencies.add(target_rel)
    else:errors.append(f'{rel}: missing link {target_rel}')
 if p.suffix=='.json':
  try:json.loads(p.read_text())
  except ValueError:errors.append(f'{rel}: invalid JSON')
 if p.suffix in {'.xml','.svg'}:
  try:ET.parse(p)
  except ET.ParseError:errors.append(f'{rel}: invalid XML/SVG')
reviewed={}
for p in ROOT.glob('docs/reviewed-images*.json'):
 for item in json.loads(p.read_text()).get('images',[]):
  old=reviewed.get(item['path'])
  if old and old!=item['sha256']:errors.append(f"{item['path']}: conflicting image review records")
  reviewed[item['path']]=item['sha256']
image_count=0
for p in files:
 if p.suffix.lower() not in {'.png','.jpg','.jpeg','.gif','.webp'}:continue
 image_count+=1;rel=p.relative_to(ROOT).as_posix();data=p.read_bytes()
 if hashlib.sha256(data).hexdigest()!=reviewed.get(rel):errors.append(f'{rel}: image not registered or changed')
 if p.suffix.lower()=='.png':
  off=8
  while off+12<=len(data):
   length=struct.unpack('>I',data[off:off+4])[0];kind=data[off+4:off+8]
   if kind in {b'tEXt',b'zTXt',b'iTXt',b'eXIf'}:errors.append(f'{rel}: embedded metadata requires review')
   off+=12+length
 elif p.suffix.lower() in {'.jpg','.jpeg'}:
  if b'Exif\x00\x00' in data or b'http://ns.adobe.com/xap' in data:errors.append(f'{rel}: embedded JPEG metadata requires review')
for rel in reviewed:
 if not (ROOT/rel).is_file():errors.append(f'{rel}: reviewed image missing')
if errors:
 print('CHECK FAILED\n'+'\n'.join(errors));sys.exit(1)
print(f'PASS: {len(files)} files checked; {image_count} registered images unchanged; no configured sensitive-text patterns found.')
if args.update_bundle:
 print(f'Additive-update mode: {len(dependencies)} declared existing-portfolio dependencies are not in this bundle; validate them in the full repo before publishing.')
else:print('Full local repo links checked. Existing remote Git history and live service state are outside this check.')
