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

# A larger band with a broad finger hole; far side remains darker.
s.polygon([(5,3),(9,2),(12,4),(14,7),(14,10),(11,13),(7,14),(4,13),(1,10),(1,7),(2,5)],P['outline'])
s.polygon([(5,4),(9,3),(11,4),(13,7),(13,10),(10,12),(7,13),(4,12),(2,10),(2,7),(3,5)],P['deep'])
s.polygon([(3,7),(3,10),(5,12),(8,13),(11,12),(13,10),(12,12),(9,14),(6,13),(3,12),(2,10),(2,8)],P['steel'])
s.polygon([(2,8),(3,10),(5,11),(7,12),(10,12),(11,11),(11,12),(8,13),(5,12),(3,11),(2,10)],P['silver'])
s.polygon([(9,3),(11,4),(13,7),(13,9),(12,9),(12,7),(10,5),(8,4)],P['steel'])
s.px(10,4,P['silver']);s.px(11,5,P['light']);s.px(12,6,P['silver'])
s.px(3,10,P['light']);s.px(4,11,P['light']);s.px(6,12,P['light'])
for y,xs in {5:[8,9],6:[6,7,8,9,10],7:[5,6,7,8,9,10,11],8:[5,6,7,8,9,10,11],9:[5,6,7,8,9,10,11],10:[6,7,8,9,10],11:[7,8,9]}.items():
    for x in xs:s.px(x,y,None)

# Smaller 7x7 setting; the black void occupies most of the stone's center.
s.polygon([(4,1),(6,1),(8,3),(8,5),(6,7),(4,7),(2,5),(2,3)],P['outline'])
s.polygon([(4,2),(6,2),(7,3),(7,5),(6,6),(4,6),(3,5),(3,3)],P['violet'])
s.polygon([(4,2),(6,2),(6,3),(4,3),(3,4),(3,3)],P['light'])
s.px(4,2,P['white']);s.px(3,3,P['ice'])
s.polygon([(5,3),(6,3),(7,4),(6,5),(5,6),(4,5),(4,4)],P['void'])
s.px(7,5,P['gem']);s.px(6,6,P['steel'])
s.px(2,3,P['silver']);s.px(7,2,P['silver']);s.px(3,6,P['steel']);s.px(7,6,P['silver'])

s.save_png(str(OUT/'nihility_gem_ring_16.png'))
raw=Image.open(OUT/'nihility_gem_ring_16.png').convert('RGBA')
raw.resize((128,128),Image.Resampling.NEAREST).save(OUT/'nihility_gem_ring_8x.png')
bg=Image.new('RGBA',(16,16),'#30343b');bg.alpha_composite(raw)
bg.resize((320,320),Image.Resampling.NEAREST).convert('RGB').save(OUT/'nihility_gem_ring_preview.png')
raw.save(OUT/'nihility_gem_ring_v2_16.png')
bg.resize((320,320),Image.Resampling.NEAREST).convert('RGB').save(OUT/'nihility_gem_ring_v2_preview.png')
assert raw.size==(16,16)
assert set(raw.getchannel('A').getdata())=={0,255}
print('16x16 RGBA; colors',len({p for p in raw.getdata() if p[3]}),'bbox',raw.getbbox())
