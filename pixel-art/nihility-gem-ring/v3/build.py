"""Rebuild the user-referenced silhouette with the nihility-school palette."""
from pathlib import Path
import json,sys
sys.path.insert(0,'C:/Users/WANYIWIGE/.codex/skills/pixel-art-studio/scripts')
from pixelstudio import Sprite
from PIL import Image
OUT=Path(__file__).parent
P={'A':'#68718c','B':'#272b40','C':'#a7b6e3','D':'#9ca8c0','E':'#080b16',
   'F':'#edf6ff','G':'#34344f','H':'#42465e','I':'#111320','J':'#d9e7f2','K':'#555578'}
rows=json.loads((OUT/'reference_shape.json').read_text(encoding='utf-8'))['rows']
s=Sprite(16,16,palette=list(P.values()))
for y,row in enumerate(rows):
 for x,key in enumerate(row):
  if key!='.':s.px(x,y,P[key])
# Black core framed by a narrow blue-violet cut rim; metal highlights stay cold.
for x,y in [(5,3),(4,4),(5,4),(6,4),(5,5)]:s.px(x,y,P['E'])
s.px(6,3,P['I']);s.px(4,5,P['G']);s.px(6,5,P['I'])
s.save_png(str(OUT/'nihility_gem_ring_16.png'))
raw=Image.open(OUT/'nihility_gem_ring_16.png').convert('RGBA')
raw.save(OUT/'nihility_gem_ring_v3_16.png')
raw.resize((128,128),Image.Resampling.NEAREST).save(OUT/'nihility_gem_ring_8x.png')
preview=Image.new('RGBA',(16,16),'#30343b');preview.alpha_composite(raw)
preview=preview.resize((320,320),Image.Resampling.NEAREST).convert('RGB')
preview.save(OUT/'nihility_gem_ring_preview.png');preview.save(OUT/'nihility_gem_ring_v3_preview.png')
assert raw.size==(16,16)
assert set(raw.getchannel('A').getdata())=={0,255}
assert all(bool(raw.getpixel((x,y))[3])==(key!='.') for y,row in enumerate(rows) for x,key in enumerate(row))
print('Reference silhouette preserved; 16x16; visible colors',len(set(p for p in raw.getdata() if p[3])))
