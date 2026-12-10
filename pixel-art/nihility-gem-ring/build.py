"""Rebuild the user-referenced silhouette with the nihility-school palette."""
from pathlib import Path
import json,sys
sys.path.insert(0,'C:/Users/WANYIWIGE/.codex/skills/pixel-art-studio/scripts')
from pixelstudio import Sprite
from PIL import Image
OUT=Path(__file__).parent
P={'A':'#68718c','B':'#272b40','C':'#a7b6e3','D':'#9ca8c0','E':'#080b16',
   'F':'#edf6ff','G':'#34344f','H':'#42465e','I':'#111320','J':'#d9e7f2','K':'#555578','orbit_light':'#d7deed','orbit_mid':'#9a9eb3','orbit_shadow':'#4a4e65'}
rows=json.loads((OUT/'reference_shape.json').read_text(encoding='utf-8'))['rows']
s=Sprite(16,16,palette=list(P.values()))
# Rear half of the scroll-inspired orbit is occluded by the gem setting.
for x,y in [(1,3),(2,2),(3,2),(4,2),(5,2),(6,2),(7,2),(8,3),(9,3)]:
 s.px(x,y,P['orbit_mid'])
for y,row in enumerate(rows):
 for x,key in enumerate(row):
  if key!='.':s.px(x,y,P[key])
# Black core framed by a narrow blue-violet cut rim; metal highlights stay cold.
for x,y in [(5,3),(4,4),(5,4),(6,4),(5,5)]:s.px(x,y,P['E'])
s.px(6,3,P['I']);s.px(4,5,P['G']);s.px(6,5,P['I'])
# Front arc crosses the lower setting, leaving the void center fully visible.
for x,y in [(1,4),(1,5),(2,6),(3,7),(4,7),(5,7),(6,7),(7,7),(8,6),(9,5),(9,4)]:
 s.px(x,y,P['orbit_light'])
for x,y in [(1,4),(2,6),(8,6),(9,3)]:
 s.px(x,y,P['orbit_mid'])
s.save_png(str(OUT/'nihility_gem_ring_16.png'))
raw=Image.open(OUT/'nihility_gem_ring_16.png').convert('RGBA')
raw.save(OUT/'nihility_gem_ring_v4_16.png')
raw.resize((128,128),Image.Resampling.NEAREST).save(OUT/'nihility_gem_ring_8x.png')
preview=Image.new('RGBA',(16,16),'#30343b');preview.alpha_composite(raw)
preview=preview.resize((320,320),Image.Resampling.NEAREST).convert('RGB')
preview.save(OUT/'nihility_gem_ring_preview.png');preview.save(OUT/'nihility_gem_ring_v4_preview.png')
assert raw.size==(16,16)
assert set(raw.getchannel('A').getdata())=={0,255}
assert raw.getpixel((5,4))[:3]==(8,11,22)
assert raw.getpixel((8,9))[3]==0
print('Scroll-style orbit added; 16x16; visible colors',len(set(p for p in raw.getdata() if p[3])))
