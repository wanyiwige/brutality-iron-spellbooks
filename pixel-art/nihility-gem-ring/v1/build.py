"""Native 16px nihility gemstone ring study; not installed as a game item."""
from pathlib import Path
import sys
sys.path.insert(0, 'C:/Users/WANYIWIGE/.codex/skills/pixel-art-studio/scripts')
from pixelstudio import Sprite
from PIL import Image

OUT=Path(__file__).parent
P={'outline':'#11131f','shadow':'#272b40','deep':'#42465e','steel':'#68718c',
   'silver':'#9ca8c0','light':'#d9e7f2','white':'#f2fbff',
   'violet':'#767ba6','gem':'#a7b6e3','ice':'#c9e2fa','void':'#080b16'}
s=Sprite(16,16,palette=list(P.values()))

# Far and near parts of a tilted band, leaving a real transparent finger hole.
s.polygon([(7,5),(10,5),(13,7),(14,9),(14,12),(11,15),(8,15),(5,13),(4,10),(5,7)],P['outline'])
s.polygon([(8,6),(10,6),(12,7),(13,9),(13,12),(11,14),(8,14),(6,12),(5,10),(6,8)],P['deep'])
s.polygon([(9,7),(11,8),(12,10),(11,12),(9,13),(7,11),(7,9)],None)
s.polygon([(6,10),(7,12),(9,13),(11,13),(13,11),(13,12),(11,14),(8,14),(6,12)],P['steel'])
s.polygon([(6,10),(7,11),(7,12),(9,13),(11,13),(11,14),(8,14),(6,12)],P['silver'])
s.polygon([(10,6),(12,7),(13,9),(13,10),(12,10),(11,8),(9,7)],P['steel'])
s.px(11,7,P['silver']);s.px(12,8,P['light']);s.px(7,12,P['light']);s.px(8,13,P['light'])

# Pronged silver setting and an asymmetric faceted, cold gemstone.
s.polygon([(4,1),(7,1),(10,4),(10,7),(7,10),(4,9),(1,6),(1,4)],P['outline'])
s.polygon([(4,2),(7,2),(9,4),(9,7),(7,9),(4,8),(2,6),(2,4)],P['steel'])
s.polygon([(4,2),(7,2),(8,3),(4,3),(3,5),(2,5),(2,4)],P['light'])
s.polygon([(4,3),(7,3),(8,4),(8,7),(6,8),(4,7),(3,5)],P['gem'])
s.polygon([(4,3),(6,3),(5,5),(3,5)],P['ice'])
s.polygon([(6,3),(8,4),(7,5),(5,5)],P['silver'])
s.polygon([(7,5),(8,4),(8,7),(6,8)],P['violet'])
s.polygon([(3,5),(5,5),(6,8),(4,7)],P['steel'])
# Slender void fault: leaves the bright gemstone facets visible.
s.polygon([(6,4),(7,5),(6,7),(5,6)],P['void'])
s.px(4,3,P['white']);s.px(3,4,P['light']);s.px(8,7,P['light'])
s.px(2,3,P['silver']);s.px(8,2,P['silver']);s.px(3,8,P['silver']);s.px(9,7,P['silver'])

# Explicitly erase the finger hole: transparent polygon stamping does not erase.
for y,xs in {8:[10],9:[9,10,11],10:[8,9,10,11],11:[9,10,11],12:[10]}.items():
    for x in xs:s.px(x,y,None)
for x in range(16):s.px(x,15,None)
s.px(4,6,P['silver'])
for x in range(8,12):s.px(x,14,P['shadow'])

s.save_png(str(OUT/'nihility_gem_ring_16.png'))
raw=Image.open(OUT/'nihility_gem_ring_16.png').convert('RGBA')
raw.resize((128,128),Image.Resampling.NEAREST).save(OUT/'nihility_gem_ring_8x.png')
bg=Image.new('RGBA',(16,16),'#30343b');bg.alpha_composite(raw)
bg.resize((320,320),Image.Resampling.NEAREST).convert('RGB').save(OUT/'nihility_gem_ring_preview.png')
assert raw.size==(16,16)
assert set(raw.getchannel('A').getdata())=={0,255}
print('16x16 RGBA; colors',len({p for p in raw.getdata() if p[3]}),'bbox',raw.getbbox())
