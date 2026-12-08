from pathlib import Path
import hashlib,json,zipfile,shutil
R=Path('/mnt/data/xj01_transfer'); S=R/'source'; O=R/'recovered'; P=R/'packages';P.mkdir(exist_ok=True)
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def row(p,arc):return {'path':arc,'bytes':p.stat().st_size,'sha256':digest(p)}
expected='''fdf3a0d2fe649f21fa1387a0f8febf8094eafc9f6cd117819de0b5efe40456bc d003c5146e2b63999876860d1f646cf0d73ef923757589808ae8e4e7c72d597c
d9f97190d39a305ff05a0b45968b0ed6b7d0fc8f0ac64271172ffbbe59758033 9c8fcd6f2bb728a75d0b1db1c7809fcf640eb4e28977f5214316bc37816d3971
18ca2c9e04932bef31ed8f6cfc9bc721d48ea82516da9a73d172a7bc508c948c 2ac40da86e885887313fa87f1f1204e7429db6ad6c98152aeac6b2acf6b20597
66a639c76665d97cc189212248493c428189e7972cee25bbe43c7f9a9e0cdab8 3b346242015ab6ef4db9487f19ed77c26d582d8f52181e2f42feee57b9235d88
42048a531fc8128d2684d9309ddf5d1caf74f1dd4b255600b430005b5543c427 87f168e8969d50cdc69b683cf354cfe4704fc8218e90d409cb3e70d9436b1fc6
cb4fdc98b0ac39ad7d979315193d10dd427b8b499a8572b7ffc3a32e33239d0b 388e52396a0518f1e8a55e37fa831d989db23d7ddd98ba08635d2358b5ab5330
a7f7e1fe0ba9a26bac6251ca0c39555890820711b5f27fe88d78eed2945cbc43 ac243da9b0f93a6e3d36c0ccfb211242f9681a9b68e9a6f5cd7f0902661c2f94
fcd39225e21846e768671503c74a1f1a4ecf5cf9cc40cbb5e2b1b55dcfb51cb1 240261e847dd88bf561fc1d29651b8e5d97014681abcfcbfc1d6dfafa5b150a9
5d12306b3bdfb42e5a348fca7888335786ed9eb2e84f8df76dc412d1417cc99a b54548805c73354ea47a45a07fa1db93160f9529c32c50413ca4be7d2ae40d66
46a3a87e53dd94e638a2be9c258fd8acb92283229f28a20b2cc2015108eb2ee5 83353f8556c71b46da337402a9909be82d6ea0f74286345af8a3d9d3d88e1896
1350b4edef6f716c0577b491215b9aaa84e0ffe8891d2f26fd74df180ec52452 b77378540e228dc0af7a1441f5b12dd013f78e07ff7a95e57aff3656e3a46683
d4ee0fe7b9c5a7ac011f196ba01b043dae988bead3f9428c0459b929a497c5eb e47bf6ff42347881c84fc249772d065407e247f5b1ee1c137e1b8c541cf16ee7
0f9022b71061bd10275ef7418ac1b2a0aacb5f074c1fb2001b6b1cb752eeb8f2 c76cefec0513fb4259764cdf9fe9915beaff51da052a3ca68ab03407e9fab32f
f8d3df47902b5645d7b7519e6a46c2dfd96db1c854e95d5f59c8c6f331ce2324 1e8d2b7171570ca553fc696f76f9954c3ce2bc01778636b20a8c32465f22d51b
65f9fa9d18904e702d122e34ea71e3ef5bc0c54670d86bb2c73e2561084b1dbc 7646f341df19eacb174fe3fb63cf55f7c9808e7f15359ac73dd8d996ccb080d9
b2a4b2d9f797a57d9efdacc174d03de135021aa2812397f92c5bab7b561823e9 21478ad6db2f05a92f59d654e6bf28b8b339a254e9b97e43f9cd599bdfd64f1e
7f6b55871843d535ac9ff41747abac5f153c824cf42ae70a126aee25816b264d 364c8090fcbc78d52c1ce677c8ed1bea0ca66e0b1ca28d4d9c6f6f8a88df4456
368cec555ece018ab58209ef49e53f90bd624d6dc1ba84eb1dd3180d6b1e698c e2240ba6da4517659b94cd426de5169a68f77d3645a1c11509eff1976b1d3d15
e31679f508650786fad3d8f2d0a37f41f052755ed120629bf1b0118121d6cad9 0ebff3d35d113b9538b633f48a53610abba38ea09875fd7434118ed787ca2803
2411103e08f1af52691fe22be3b3b5aea6be962a5eb473d1916bf30f8a19a178 1437b865dc53d780432239ffbb83ff875b0d4bc52e35053616b7a40e9ee81021
6dbe8a7bf0b343907a73904270fe58ac71b25f4e96eb0179e92dad1375a97422 0ede410d920df59009b0235a417602114d4e0fee9b9759ca91d0d76cf5806eef
6d600020d813881591f162afaf289348c816c1f0e554615f3a5eae6151649835 be015fca69fae2b6bd444eb7b8c5b787125fcd02e9f4898a525feb409abb0047
77f5dbf2fbaf1c1325dfabc75b5a4564d7cea01715d69626c0051c62f6c108ed 218730eccc282ca9db32233f4898ac2538635571dbecad260736572508dab6f7
31ab8982329987d62b4a2883b329f232646ff9daba3f998a65552cd0e8c061c2 d42fcd602f44ff5f8b712e0ca52c8e28ea8bdf471ac8c7625056245092b39c90
bd3a0f265e1de3fd3d1c64d9d5c538132586fff8e05e9cb6ff8d91bacd2ba3eb d3400c7b39c3818320208bdefafb64e7f07c97e0b884a8ec8cb457c75e1ab261
87525604eaa3e2e9c488bfc7993af4e50b47357f9273767378fb829a23f5dc5f 677e4230d4db0cdfd7557819c90aedc4a89927f012382eb71fc79ff9ff5e9fdc'''.split()
imgs=sorted(O.glob('NCL-*/v*.png'),key=lambda p:(p.parent.name,p.name.split('_')[0],0 if '_start_' in p.name else 1))
assert len(imgs)==len(expected)==52
for p,h in zip(imgs,expected):assert digest(p)==h,(p,h)
# preserve the exact original ZIPs, including source members and metadata, not recompressed PDFs.
byjl=Path('/mnt/data/xj01_batch006/readback/NCL-06248-0015.pdf');priority=Path('/mnt/data/xj01_reuse/xj02_scan_priority.zip');full=Path('/mnt/data/xj01_batch006/xj02_scan_handoff.zip');archive=Path('/mnt/data/xj01_batch006/readback/归档.zip')
assert digest(byjl)=='1d4db9eb451ca25d985b046d9275397533e0c02a7e68a793d4408abeda083657'
assert digest(O/'NCL-06248-0002.pdf')=='e0cb06c5611088e404db635861dd30faeca79f3c24ce8274733e185d53703b54'
# archive all source object bytes under unique stable names; keep cross-specialist historic input separately.
groups={
'A-NCL-FRLF':[(S/'NCL-06248-0001.pdf','originals/NCL-06248-0001.pdf')],
'B-XJ03-original':[(S/'xj03-research-scans-retry-b02.zip','original_archives/xj03-research-scans-retry-b02.zip')],
'C-NCL-MYZZ-BYJL':[(S/'NCL-06248-0003.pdf','originals/NCL-06248-0003.pdf'),(byjl,'originals/NCL-06248-0015.pdf'),(S/'xj01-byjl-boundary-evidence-20261207.zip','original_archives/xj01-byjl-boundary-evidence-20261207.zip')]+[(p,'historical_boundaries/'+str(p.relative_to(O))) for p in imgs],
'D-NAJ-auxiliary':[(p,'original_archives/'+p.name) for p in sorted(S.glob('NAJ-XJ07-original-segments-part*.zip'))],
'E-XJ02-handoffs':[(full,'original_archives/xj02_scan_handoff.zip'),(priority,'original_archives/xj02_scan_priority.zip')],
'F-historical-input':[(archive,'original_archives/legacy-input.zip')],
}
index={'schema_version':1,'specialty':'XJ-01','research_frozen_commit':'4707d0b5e0d6a584a83ba365dc6bee5412ec4e44','distribution':'controlled research only; no public mirror; recipient authorization required','packages':[],'historical_boundary_restoration':{'expected':52,'matched':52,'method':'PyMuPDF 1.26.7 RGB alpha false, 2400/max page dimensions, source PDF page coordinates; SHA256 matched frozen registry exactly; no new visual review'}}
for group,files in groups.items():
 name='XJ01-transfer-'+group+'.zip';dst=P/name; entries=[row(p,arc) for p,arc in files]; m={'group':group,'entries':entries,'rights':index['distribution']};mb=(json.dumps(m,ensure_ascii=False,indent=2)+'\n').encode()
 with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_STORED,allowZip64=True) as z:
  for p,arc in files:z.write(p,arc)
  z.writestr('MANIFEST.json',mb)
 with zipfile.ZipFile(dst) as z:
  assert z.testzip() is None
  for e in entries:
   with z.open(e['path']) as f: assert hashlib.file_digest(f,'sha256').hexdigest()==e['sha256']
   assert z.getinfo(e['path']).file_size==e['bytes']
 index['packages'].append({'filename':name,'bytes':dst.stat().st_size,'sha256':digest(dst),'entries':entries});print(name,dst.stat().st_size,digest(dst),len(entries),flush=True)
(P/'TRANSFER_MANIFEST.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n')
print('TOTAL',sum(x['bytes'] for x in index['packages']), 'entries',sum(len(x['entries']) for x in index['packages']))
