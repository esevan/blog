#!/usr/bin/env python3
"""Recreate the tracked current design reference (not a browser screenshot).
Run from the repository root. This captures the current concept composition for the author’s review; it is not a browser screenshot.
"""
from pathlib import Path
from html import escape
import re, json
ROOT=Path(".")
PAPER="#f9f7f1";CARD="#fffdf8";INK="#18362f";MUTED="#53635b";JADE="#176f60";MINT="#dcebe0";GOLD="#e6b75a";LINE="#d5d4c9";WHITE="#ffffff";BLACK="#111111"
W,H=1600,2075
out=[]
def rect(x,y,w,h,fill=CARD,stroke=None,rx=12,sw=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+'/>'
def line(x,y,xx,yy,color=LINE,sw=1.4):
    return f'<path d="M{x} {y}L{xx} {yy}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'
def text(x,y,s,size=24,fill=INK,weight=500,font="Apple SD Gothic Neo, AppleGothic, sans-serif",anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>'
def multi(x,y,lines,size=24,fill=INK,weight=500,step=None,font="Apple SD Gothic Neo, AppleGothic, sans-serif"):
    return "".join(text(x,y+i*(step or size*1.33),s,size,fill,weight,font) for i,s in enumerate(lines))
def mono(x,y,s,size=15,fill=JADE):
    return text(x,y,s,size,fill,650,"SFMono-Regular, Menlo, monospace")
def arrow(x,y,xx,yy,color=JADE):
    return line(x,y,xx,yy,color,2.5)+f'<path d="M{xx-9} {yy-5}L{xx} {yy}L{xx-9} {yy+5}" stroke="{color}" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def asset(name,x,y,w,h,view=None):
    s=Path("assets/art",name).read_text(encoding="utf-8")
    vb=view or re.search(r'viewBox="([^"]+)"',s).group(1)
    inner=s[s.index(">")+1:s.rindex("</svg>")]
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="xMidYMid meet">{inner}</svg>'
def section(x,y,w,h,number,label):
    return rect(x,y,w,h,CARD,LINE,12)+mono(x+25,y+36,number,15)+text(x+80,y+37,label,23,INK,700)+line(x+25,y+53,x+w-25,y+53)
def badge(x,y,label,w=104):
    return rect(x,y,w,29,CARD,LINE,5)+mono(x+10,y+20,label,12,MUTED)
# Header and palette. Clear that this is a visual mockup, not a browser screenshot.
out+=[rect(0,0,W,H,PAPER,rx=0),text(66,67,"Evan’s blog",59,INK,750),mono(68,99,"DESIGN CONCEPT / 03",16),text(68,126,"실제 코드·문구·삽화 기반 시안 · 브라우저 캡처 아님",19,MUTED)]
for i,(label,color) in enumerate([("PAPER",PAPER),("INK",INK),("JADE",JADE),("MINT",MINT),("GOLD",GOLD)]):
    x=1096+i*86;out.append(rect(x,41,74,38,color,LINE,6));out.append(mono(x,101,label,12,MUTED))
# Full-width home snapshot-style composition built from the actual design assets.
out.append(section(65,153,1470,570,"01","홈 / 글 목록"))
out.append(rect(91,222,1418,468,CARD,LINE,8))
out.append(rect(116,239,30,30,INK,rx=6));out.append(text(122,263,"E.",23,WHITE,700,"Georgia, serif"))
out.append(text(157,260,"Evan’s blog",23,INK,750));out.append(mono(1253,260,"글 목록",15,MUTED));out.append(badge(1367,239,"KO  EN",110));out.append(line(115,283,1482,283))
out.append(mono(132,319,"DEV / TEAM / SIDE PROJECTS",17))
out.append(multi(132,374,["코드 짜고, 팀 꾸리고,","삽질한 기록."],53,INK,750,64))
out.append(multi(134,471,["현업에서 배운 것, 사이드 프로젝트에서 직접 만들어 본 것.","잘된 일도, 잘 안 풀린 일도 기록합니다."],22,MUTED,500,30))
out.append(rect(1010,314,451,226,MINT,LINE,10));out.append(asset("hero.svg",1011,315,449,224))
out.append(line(132,550,1461,550));out.append(text(132,582,"최근 글",25,INK,750));out.append(mono(1385,580,str(len(json.loads(Path("content/articles.json").read_text())))+" POSTS",13,MUTED))
cards=[("rule-and-case-law.svg",["관행은 규칙이고,","경험은 판례다"],"에세이"),("sdd.svg",["SDD가 병목이 되지","않으려면"],"에세이"),("risk-outside-authority.svg",["내가 본 위험을 내 권한","밖에서 다루는 법"],"에세이")]
for i,(art,labels,kind) in enumerate(cards):
    x=132+i*443
    out.append(rect(x,596,421,78,CARD,LINE,6));out.append(asset(art,x+1,597,142,76));out.append(mono(x+155,615,kind,12));out.append(multi(x+155,636,labels,19,INK,700,23))
# Explainer and essay format specimens.
out.append(section(65,752,720,498,"02","설명문 / 인포그래픽 + Mermaid"))
out.append(text(95,849,"MCP 에이전트를 손보며 배운 두 가지",29,INK,750))
out.append(mono(97,878,"두 병목에 서로 다른 처방",15))
headers=["막힌 지점","바꾼 접근","관찰한 결과"]
for i,h in enumerate(headers):
    out.append(text(108+i*219,905,h,16,MUTED,700))
rows=[
    [["카탈로그·쿼리","반복 왕복 조회"],["관련 맥락을 모아","조회, 범위 제한"],["약 20분 → 2~3분"]],
    [["모델이 수치를 직접","조합·요약"],["계산 도구에 위임","실행 결과로 설명"],["정확해지는 느낌","향상률 미측정"]]
]
for rix,row in enumerate(rows):
    y=918+rix*76
    for i,cell in enumerate(row):
        x=96+i*219;bg=["#edf0e8",MINT,"#f5e7c9"][i]
        out.append(rect(x,y,201,64,bg,LINE,6))
        out.append(multi(x+12,y+24,cell,18,INK,700 if i==2 else 550,23))
        if i<2:out.append(arrow(x+202,y+32,x+217,y+32))
out.append(text(97,1090,"개별 관찰치. 통제 실험이나 정확도 측정 결과는 아님.",16,MUTED,500))
out.append(mono(97,1118,"MERMAID 핵심 흐름 · 개념도 일부",14))
nodes=["관련 카탈로그","필요한 조회","계산 실행","근거 있는 답"]
for i,n in enumerate(nodes):
    x=97+i*166
    out.append(rect(x,1132,139,47,MINT,JADE,6,1.6));out.append(text(x+69.5,1162,n,18,INK,600,anchor="middle"))
    if i!=3:out.append(arrow(x+141,1155,x+165,1155))
out.append(text(97,1215,"의미가 모호하면 사용자 판단을 받아 진행한다.",19,MUTED))
out.append(section(809,752,726,498,"03","에세이 / 일러스트 + 네 컷"))
out.append(text(840,849,"SDD가 병목이 되지 않으려면",31,INK,750))
out.append(multi(840,888,["코드는 금방 나오는데 스펙 검토는 밀린다.","이게 정말 빨라진 걸까?"],22,MUTED,500,28))
out.append(rect(840,942,664,218,"#f5e7c9",LINE,9));out.append(asset("sdd.svg",840,943,664,216))
out.append(line(843,1181,843,1211,GOLD,5));out.append(text(859,1206,"우리 스스로가 병목이 되지는 말자.",23,INK,650))
# Original hand-drawn reading direction and actual Korean comic crops.
out.append(section(65,1279,1470,740,"04","거북이와 네 컷 일기"))
out.append(text(94,1379,"거북이",32,INK,760));out.append(multi(95,1410,["작은 흑백 펜화.","여백은 넉넉하게, 이야기는 명확하게."],22,MUTED,500,30))
out.append(rect(91,1464,474,176,WHITE,LINE,8))
out.append(asset("characters.svg",96,1470,464,165))
out.append(mono(96,1670,"SAME CHARACTER / DIFFERENT MOODS",13,MUTED))
out.append(rect(91,1687,474,170,WHITE,LINE,8))
# Actual single character view enlarged, visibly original.
out.append(asset("characters.svg",102,1688,165,165,"0 0 250 280"))
out.append(multi(270,1730,["선을 조금 삐뚤게","만화만 읽어도 알 수 있게","나레이션과 말풍선."],19,BLACK,500,28))
out.append(mono(590,1368,"SDD / 4-PANEL DIARY · 나레이션 + 대사",14,MUTED))
for i in range(4):
    x=590+(i%2)*458;y=1380+(i//2)*290
    out.append(asset(f"sdd-{i+1}-ko.svg",x,y,451,285))
out.append(text(591,1982,"실제 SVG 만화 · 본문 없이도 완결된 이야기 · 한글/영문 각각",17,MUTED))
out.append(mono(66,2054,"DESIGN REFERENCE / NOT A BROWSER SCREENSHOT",14,MUTED))
Path(".preview").mkdir(exist_ok=True)
Path(".preview/evans-blog-concept-board.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><title>Evan’s blog concept board</title>{"".join(out)}</svg>',encoding="utf-8")
