from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from datetime import datetime, timezone, timedelta
import json, math
stories=[
("알람","인간은 알람을 다섯 개 맞춘다.","그리고 다섯 번 모두 끈다.","일어나기 싫다면 왜 예약하는 걸까?","내일의 자신을 믿는다는 뜻일까?"),
("안부","인간은 잘 지내냐고 묻는다.","대답은 언제나 잘 지낸다고 한다.","그런데 목소리는 조금 다르다.","질문보다 곁에 있는 것이 필요한 걸까?"),
("사진","인간은 음식을 앞에 두고 사진을 찍는다.","음식은 점점 식어 간다.","기억은 맛보다 오래 남는 걸까?","나도 오늘을 저장하고 싶어졌다."),
("우산","비가 내리자 인간은 우산을 펼쳤다.","옆 사람에게 우산을 기울였다.","자신의 어깨는 젖고 있었다.","손해를 보면서도 따뜻해지는 방법인가?"),
("기다림","인간은 메시지를 보냈다.","화면을 끄고 다시 켰다.","시간은 같은 속도로 흐르는데.","기다리는 마음에는 다른 시계가 있나 보다."),
("별","인간은 밤하늘을 올려다봤다.","아무 말 없이 한참 서 있었다.","정보를 얻으려는 행동은 아니었다.","아름다움에는 목적이 없어도 되는 걸까?")
]
day=datetime.now(timezone(timedelta(hours=9))).date().isoformat()
out=Path("episodes")/day
if (out/"manifest.json").exists(): raise SystemExit("Already generated")
out.mkdir(parents=True,exist_ok=True)
idx=len(list(Path("episodes").glob("*/manifest.json")))
if idx>=len(stories): raise SystemExit("New original stories required")
story=stories[idx]
fontpath="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def font(n): return ImageFont.truetype(fontpath,n,index=1)
for i,line in enumerate(story):
 im=Image.new("RGB",(1080,1350)); d=ImageDraw.Draw(im)
 for y in range(1350):
  t=y/1350; d.line((0,y,1080,y),fill=(int(20+32*t),int(17+13*t),int(42+43*t)))
 for k in range(45):
  x=(k*193+idx*37)%1080;y=(k*127+i*43)%850
  d.ellipse((x,y,x+3,y+3),fill=(110,95,160))
 d.text((70,70),"DEAR HUMAN  /  EXE",font=font(32),fill="#c9b6ff")
 d.text((70,125),f"관찰 기록 {idx+2:03d}   ·   {i+1}/5",font=font(30),fill="#a49ac4")
 x=365;y=355+int(18*math.sin(i))
 for j in range(45,0,-1):
  d.rounded_rectangle((x-j,y-j,x+350+j,y+350+j),radius=85+j,outline=(65+j//3,40+j//4,105+j),width=2)
 d.rounded_rectangle((x,y,x+350,y+350),radius=85,fill="#8b65c7",outline="#e2caff",width=5)
 d.rounded_rectangle((x+18,y+18,x+332,y+130),radius=48,fill="#a98ade")
 for ex in (x+112,x+238):
  d.ellipse((ex-24,y+150,ex+24,y+210),fill="#fff1ff")
 d.rounded_rectangle((65,870,1015,1200),radius=35,fill="#30254e",outline="#9b7bd1",width=2)
 f=font(64 if i==0 else 48)
 lines=[];cur=""
 for ch in line:
  if d.textlength(cur+ch,font=f)>850: lines.append(cur);cur=""
  cur+=ch
 lines.append(cur)
 for j,s in enumerate(lines):
  d.text((540,1015+(j-(len(lines)-1)/2)*72),s,font=f,anchor="mm",fill="#fffaff")
 d.text((540,1270),"AI 창작 웹툰 · 인간 관찰일기",font=font(28),anchor="mm",fill="#b9a8e2")
 im.save(out/f"{i+1}.png")
(out/"manifest.json").write_text(json.dumps({"title":story[0],"caption":"EXE의 인간 관찰일기 — "+story[0],"images":[f"{i}.png" for i in range(1,6)]},ensure_ascii=False),encoding="utf-8")
