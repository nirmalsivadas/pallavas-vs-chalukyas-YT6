import sys, subprocess, pathlib, json, math, os, cv2, numpy as np
from v4_visuals import *
O=pathlib.Path(__file__).resolve().parent
# A single exclusive editorial timeline. No return to the map between consecutive inserts.
scenes=[
 (44.22,49.50,'01','Deccan invasion'),
 (62.74,66.80,'02','Pallava troops'),
 (66.80,70.60,'03','Rival formations'),
 (70.60,74.60,'B1','Counteroffensive in motion'),
 (74.60,78.80,'07','Capture of Vatapi'),
 (97.50,101.75,'06','Chalukya army returns'),
 (101.75,106.20,'B3','Countercampaign in motion'),
 (109.76,113.95,'04','Pallava counterattack'),
 (113.95,118.00,'05','Peruvalanallur: illustrative close-up'),
 (118.00,122.24,'B4','Battle and retreat'),
 (131.90,137.50,'09','Entry into Kanchi'),
 (137.50,142.10,'10','Temple gifts'),
 (147.77,152.80,'08','Vatapi victory remembered')
]
# Fill all interstitial intervals with maps, yielding a continuous, nonoverlapping timeline.
timeline=[];last=0
for a,b,k,label in scenes:
 if a>last:timeline.append((last,a,'M','Political map'))
 timeline.append((a,b,k,label));last=b
timeline.append((last,DUR,'M','Political map'))
(O/'timeline.json').write_text(json.dumps([dict(start=a,end=b,visual=k,description=label) for a,b,k,label in timeline],indent=2))
pictures={s['file'][:2]:supplied[s['file']] for s in slots}
# Render moving illustrations with restrained optical motion, rather than warping anatomy.
def picture(t,s):
 a,b,k,label=s; im=pictures[k]; u=np.clip((t-a)/(b-a),0,1);z=1.025+.05*ease(u)
 cx=W*(.5+.025*math.sin(u*math.pi));cy=H*(.5-.013*ease(u));M=np.float32([[z,0,(1-z)*cx],[0,z,(1-z)*cy]])
 im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
 # Subtle airborne dust only for military paintings.
 if k not in ('09','10'):
  for j in range(15):
   xx=int((j*181+(t-a)*(15+j%4*4))%(W+60))-30
   yy=int(H*.64+(j*79)%int(H*.25)+6*math.sin(t+j))
   if 0<=xx<W and 0<=yy<H:
    cv2.circle(im,(xx,yy),1,(150,167,183),-1,cv2.LINE_AA)
 im[1000:1120]=(im[1000:1120].astype(np.float32)*.73).astype(np.uint8)
 cv2.rectangle(im,(0,0),(W,42),(35,43,41),-1)
 cv2.putText(im,'ILLUSTRATIVE HISTORICAL RECONSTRUCTION',(20,27),cv2.FONT_HERSHEY_SIMPLEX,.53,(188,216,229),1,cv2.LINE_AA)
 return im
# Centered dissolves: the previous shot remains visible until the next takes over.
fade=.60  # 1.2-second total dissolve
old=[(a,b) for a,b,*_ in BATTLES]+[(s['start'],s['end']) for s in slots]
def mapshot(t,base):
 # Rebuild map only if the existing footage has a baked-in battle/painting cut.
 if any(a-.05<=t<=b+.05 for a,b in old):
  return frame(t)
 return base
def visual(t,s,base):
 k=s[2]
 if k=='M':return mapshot(t,base)
 if k.startswith('B'):
  return battle(t,BATTLES[int(k[1:])])
 return picture(t,s)
def edit(t,base):
 i=next((i for i,s in enumerate(timeline) if t<s[1]),len(timeline)-1)
 s=timeline[i]
 if i>0 and t<s[0]+fade:
  prev=timeline[i-1]; f=ease((t-(s[0]-fade))/(2*fade))
  return cv2.addWeighted(visual(t,prev,base),1-f,visual(t,s,base),f,0)
 if i<len(timeline)-1 and t>s[1]-fade:
  nxt=timeline[i+1];f=ease((t-(s[1]-fade))/(2*fade))
  return cv2.addWeighted(visual(t,s,base),1-f,visual(t,nxt,base),f,0)
 return visual(t,s,base)
if __name__=='__main__':
 n=math.ceil(DUR*FPS)
 src=WR/'concat.txt'
 dec=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-f','concat','-safe','0','-i',str(src),'-an','-f','rawvideo','-pix_fmt','bgr24','-threads','1','-'],stdout=subprocess.PIPE)
 out=O/'Pallava_vs_Chalukya_Polished_720p.mp4'
 ass=R/'subtitles/Pallava_Chalukya_V4.ass'
 enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i',str(R/'audio/mix_v4.flac'),'-map','0:v:0','-map','1:a:0','-vf',f'ass={ass}','-c:v','libx264','-preset','veryfast','-crf','19','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
 size=W*H*3
 for f in range(n):
  data=dec.stdout.read(size)
  if len(data)!=size:raise RuntimeError(f'input missing frame {f}')
  t=f/FPS; base=np.frombuffer(data,np.uint8).reshape(H,W,3)
  im=edit(t,base)
  enc.stdin.write(im.tobytes())
  if f%300==0:print(f'{f}/{n}',flush=True)
 enc.stdin.close();dec.stdout.close()
 if dec.wait()!=0 or enc.wait()!=0:raise RuntimeError('encoding failed')
 print('DONE',out.stat().st_size,flush=True)
