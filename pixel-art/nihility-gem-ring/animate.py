"""40-frame native pixel orbit; stable ring and opaque void core."""
from pathlib import Path
import json, math, sys
sys.path.insert(0,'C:/Users/WANYIWIGE/.codex/skills/pixel-art-studio/scripts')
from pixelstudio import Sprite
from PIL import Image, ImageDraw

OUT=Path(__file__).parent
P={'A':'#68718c','B':'#272b40','C':'#a7b6e3','D':'#9ca8c0','E':'#080b16',
   'F':'#edf6ff','G':'#34344f','H':'#42465e','I':'#111320','J':'#d9e7f2','K':'#555578'}
rows=json.loads((OUT/'reference_shape.json').read_text(encoding='utf-8'))['rows']
base=Sprite(16,16,palette=list(P.values()))
for y,row in enumerate(rows):
 for x,k in enumerate(row):
  if k!='.':base.px(x,y,P[k])
for x,y in [(5,3),(4,4),(5,4),(6,4),(5,5)]:base.px(x,y,P['E'])
base.px(6,3,P['I']);base.px(4,5,P['G']);base.px(6,5,P['I'])
base.save_png(str(OUT/'animation_base_16.png'))
body=Image.open(OUT/'animation_base_16.png').convert('RGBA')
core={(x,y) for y in range(2,7) for x in range(3,8) if body.getpixel((x,y))[:3] in [(8,11,22),(17,19,32)]}
frames=[]
for frame in range(40):
 phase=2*math.pi*frame/40+math.pi/3
 back=Image.new('RGBA',(16,16));front=Image.new('RGBA',(16,16))
 bd,fd=ImageDraw.Draw(back),ImageDraw.Draw(front)
 # Tilt the orbit in depth. Rear pixels disappear behind the gem; front pixels cross its rim.
 for step in range(128):
  a=step*2*math.pi/128;b=(step+1)*2*math.pi/128
  def point(t):return (round(5+4.4*math.cos(t)),round(4.5+2.4*math.sin(t)*math.cos(phase)+.6*math.cos(t)*math.sin(phase)))
  depth=math.sin((a+b)/2)*math.sin(phase)
  if depth>0:
   color=(215,222,237,255) if math.cos((a+b)/2)<.4 else (154,158,179,255)
   fd.line([point(a),point(b)],fill=color,width=1)
  else:bd.line([point(a),point(b)],fill=(98,105,141,255),width=1)
 out=Image.alpha_composite(back,body);out=Image.alpha_composite(out,front)
 # The dense void core stays black even when the orbit passes in front of it.
 for xy in core:out.putpixel(xy,body.getpixel(xy))
 frames.append(out)

sheet=Image.new('RGBA',(16,16*len(frames)))
for i,im in enumerate(frames):sheet.paste(im,(0,i*16))
sheet.save(OUT/'nihility_gem_ring_animated.png')
(OUT/'nihility_gem_ring_animated.png.mcmeta').write_text(json.dumps({'animation':{'frametime':2,'interpolate':False}},indent=2),encoding='utf-8')
previews=[]
for im in frames:
 bg=Image.new('RGBA',(16,16),'#30343b');bg.alpha_composite(im)
 previews.append(bg.resize((320,320),Image.Resampling.NEAREST).convert('RGB'))
previews[0].save(OUT/'nihility_gem_ring_animated_preview.gif',save_all=True,append_images=previews[1:],duration=100,loop=0,disposal=2,optimize=False)
frames[0].save(OUT/'nihility_gem_ring_animated_first_16.png')
contact=Image.new('RGB',(8*128,5*128),'#30343b')
for i,im in enumerate(frames):
 p=im.resize((128,128),Image.Resampling.NEAREST);contact.paste(p,(i%8*128,i//8*128),p)
contact.save(OUT/'animation_contact.png')
assert sheet.size==(16,640)
assert all(im.getpixel((8,9))[3]==0 for im in frames)
assert all(im.getpixel((5,4))==body.getpixel((5,4)) for im in frames)
assert all(all(im.getpixel((x,y))==body.getpixel((x,y)) for y in range(9,16) for x in range(16)) for im in frames)
print('40 frames, 2 ticks/frame, 4s loop; stable body, open hole and dark core verified')
