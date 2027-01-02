#!/usr/bin/env python3
"""Deterministic SVG editorial art; shared character geometry keeps every comic on-model."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "art"
OUT.mkdir(parents=True, exist_ok=True)
INK="#18362f"; PAPER="#fffdf8"; MINT="#dcebe0"; JADE="#176f60"; GOLD="#e6b75a"; RUST="#a34a32"; LINE="#c1cfc0"; LIGHT="#f5e7c9"

def r(x,y,w,h,fill=PAPER,stroke=None,rx=8,sw=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+'/>'
def c(x,y,rad,fill=PAPER,stroke=None,sw=3):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+'/>'
def path(d,stroke=INK,fill="none",sw=3,dash=None):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def line(x,y,xx,yy,stroke=INK,sw=3,dash=None):
    return path(f"M{x} {y}L{xx} {yy}",stroke,sw=sw,dash=dash)
def txt(x,y,t,sz=14,fill=INK,anchor="middle",weight=600):
    return f'<text x="{x}" y="{y}" font-family="ui-monospace,monospace" font-size="{sz}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(t)}</text>'
def group(children,x=0,y=0,s=1):
    return f'<g transform="translate({x} {y}) scale({s})">{children}</g>'
def arrow(x,y,xx,yy,stroke=JADE,sw=3,dash=None):
    from math import atan2, cos, sin
    a=atan2(yy-y,xx-x); b=11
    return line(x,y,xx,yy,stroke,sw,dash)+path(f'M{xx-b*cos(a-.5):.1f} {yy-b*sin(a-.5):.1f}L{xx} {yy}L{xx-b*cos(a+.5):.1f} {yy-b*sin(a+.5):.1f}',stroke,sw=sw)
def grid(w,h,sp=30):
    return ''.join(line(x,0,x,h,LINE,0.6) for x in range(sp,w,sp))+''.join(line(0,y,w,y,LINE,0.6) for y in range(sp,h,sp))
def svg(name,w,h,body,desc):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{escape(desc)}</title>{body}</svg>\n',encoding="utf-8")

# Diary-comic Turtle. Original upright storybook character, deliberately small
# on the page. Loose pen strokes, occasional hatching, no borrowed costume.
BLACK="#111111"; WHITE="#ffffff"
def ink(d,sw=1.65,fill="none"):
    return path(d,BLACK,fill,sw)
def turtle(x,y,s=1,mood="neutral",facing="right",pose="rest"):
    # Big round head, little shell-backed body. Mildly uneven contours and
    # asymmetric features keep it closer to a sketch than a polished icon.
    a=ink("M28 43 C12 37 4 53 7 71 Q10 90 29 96 L44 66 Z",2,WHITE)
    a+=ink("M27 43 Q17 62 26 93 M7 66 Q17 72 29 69",1.15)
    a+=ink("M12 73 L18 77 M14 80 L21 84 M18 86 L24 89",.85)
    if pose=="walk":
        a+=ink("M36 93 Q31 104 25 109 L19 112 Q17 117 24 118 L37 115 Q42 110 46 100 M60 93 Q66 106 71 111 L82 111 Q86 115 80 118 L67 117 Q61 112 54 101",1.85,WHITE)
    elif pose=="sit":
        a+=ink("M37 92 Q34 101 45 104 L55 110 Q59 117 50 117 L37 111 Q31 106 32 97 M60 92 Q67 100 67 108 L77 112 Q81 116 74 118 L61 114 Q57 109 56 100",1.8,WHITE)
    else:
        a+=ink("M36 94 L34 110 Q27 113 28 117 Q29 119 38 117 L46 116 Q49 114 49 107 L48 97 M59 96 L62 109 Q67 113 74 114 Q78 119 69 120 L59 116 Q54 113 54 102",1.85,WHITE)
    a+=ink("M41 43 L38 53 Q27 61 30 78 Q29 96 46 103 Q61 107 72 97 Q82 86 76 70 Q73 61 64 54 L65 44 Z",2,WHITE)
    if pose=="point" or pose=="sit":
        a+=ink("M33 66 Q24 73 28 82 Q31 87 35 82 M72 65 Q85 69 91 59 Q96 56 100 59 Q102 64 96 69 Q87 78 77 79",1.8,WHITE)
    elif pose=="think":
        a+=ink("M33 65 Q25 72 29 81 Q32 86 36 81 M73 65 Q82 66 81 57 L78 51 Q78 46 83 48 Q91 52 91 61 Q90 72 77 80",1.8,WHITE)
    elif pose=="walk":
        a+=ink("M32 64 Q24 71 19 66 Q16 65 16 71 Q24 81 35 77 M73 67 Q83 73 84 82 Q87 85 90 81 Q88 71 79 63",1.8,WHITE)
    else:
        a+=ink("M33 65 Q23 73 28 83 Q32 88 37 83 M73 65 Q81 72 82 81 Q82 87 77 85 Q74 83 75 78",1.8,WHITE)
    a+=ink("M34 24 Q34 10 47 5 Q57 .6 71 4 Q86 7 93 17 Q96 23 97 29 Q104 31 102 39 Q100 48 89 52 Q80 55 63 54 Q45 53 38 44 Q32 36 34 24 Z",2.1,WHITE)
    a+=c(61,30,1.9,BLACK)+c(83,29.5,2.1,BLACK)
    # A second tiny curved brow or pencil mark emphasizes the expression.
    if mood=="happy":
        a+=ink("M74 41 Q83 48 91 40",1.5)
    elif mood=="worried":
        a+=ink("M75 44 Q82 39 90 44 M56 23 L63 21.5 M81 21.5 L88 23",1.45)
    else:
        a+=ink("M78 42 Q84 42.7 88 42",1.45)
    if facing=="left": a=f'<g transform="translate(108 0) scale(-1 1)">{a}</g>'
    return group(a,x,y,s)

def scribble_doc(x,y,s=1):
    return group(ink("M1 1 L28 0 L33 6 L32 43 L0 42 Z",1.5,WHITE)+ink("M27 1 L27 8 L33 7 M6 16 L26 16.5 M6 23 L24 22.5 M7 30 L21 30.5",1.05),x,y,s)
def scribble_stack(x,y,s=1,n=5):
    return group(''.join(scribble_doc(2.3*i,-4.5*i) for i in range(n)),x,y,s)
def scribble_laptop(x,y,s=1):
    return group(ink("M1 0 L47 1 L45 30 L3 31 Z M3 31 L-4 40 L51 39 L45 30",1.5,WHITE)+ink("M12 9 L18 15 L12 20 M25 20 L36 20.5",1.3),x,y,s)
def scribble_check(x,y,s=1):
    return group(ink("M-6 -1 L-1 5 L8 -6",1.7),x,y,s)
def scribble_node(x,y,s=1):
    return group(ink("M-13 -12 L13 -13 L13 12 L-12 13 Z",1.5,WHITE)+c(0,0,3.6,WHITE,BLACK,1.3),x,y,s)
def scribble_arrow(x,y,xx,yy):
    mid=(x+xx)/2
    return ink(f"M{x} {y} Q{mid} {y+1.3} {xx} {yy} M{xx-5} {yy-4} L{xx} {yy} L{xx-5} {yy+4}",1.5)
def scribble_mug(x,y,s=1):
    return group(ink("M0 0 Q9 1 18 0 L16 16 Q10 19 2 16 Z M18 3 Q25 2 24 8 Q23 12 17 11",1.3,WHITE)+ink("M6 -5 Q3 -10 7 -14 M12 -5 Q9 -10 13 -14",.9),x,y,s)
def scribble_table(x,y,w=108):
    return ink(f"M{x} {y} Q{x+w/2} {y-1} {x+w} {y+1} M{x+7} {y} L{x+6} {y+27} M{x+w-7} {y+1} L{x+w-5} {y+25}",1.55)
def ground(x,y,w=80):
    return ink(f"M{x} {y} Q{x+w/2} {y-1.2} {x+w} {y+1} M{x+8} {y+4} L{x+23} {y+2} M{x+w-21} {y+4} L{x+w-6} {y+2}",.85)

# Real Korean glyph outlines from the OFL-licensed Nanum Pen Script.
# Outline paths eliminate browser font fallback and preserve syllable composition.
# The original unmodified font and its license are in fonts/nanum-pen-script/.
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
import unicodedata
_KFONT=TTFont(ROOT / "fonts" / "nanum-pen-script" / "NanumPenScript-Regular.ttf")
_KCMAP=_KFONT.getBestCmap()
_KGLYPHS=_KFONT.getGlyphSet()
_KUPM=_KFONT["head"].unitsPerEm
assert all(n in _KCMAP for n in range(0xAC00,0xD7A4)), "Korean font lacks full Hangul syllable coverage"

@lru_cache(maxsize=None)
def korean_glyph(ch):
    name=_KCMAP.get(ord(ch))
    if not name:raise ValueError(f"Missing Nanum Pen glyph {ch!r} U+{ord(ch):04X}")
    glyph=_KGLYPHS[name]; pen=SVGPathPen(_KGLYPHS); glyph.draw(pen)
    outline=pen.getCommands()
    if ch not in " \t" and not outline:raise ValueError(f"Empty glyph for {ch!r}")
    return outline, _KFONT["hmtx"].metrics[name][0]

def korean_text(label,x,y,size):
    label=unicodedata.normalize("NFC",label)
    scale=size*1.38/_KUPM; baseline=y+size*.98; xx=x
    out=[]
    for ch in label:
        d,advance=korean_glyph(ch)
        if d:out.append(f'<path d="{d}" fill="{BLACK}" transform="translate({xx:.3f} {baseline:.3f}) scale({scale:.7f} {-scale:.7f})"/>')
        xx+=advance*scale
    return f'<g role="text" aria-label="{escape(label,quote=True)}">{"".join(out)}</g>'

def handwriting(label,x,y,lang,size=15):
    if lang=="en":
        return f'<text x="{x}" y="{y+size*.80}" font-family="Bradley Hand, Chalkboard SE, Comic Sans MS, cursive" font-size="{size+1}" fill="{BLACK}" transform="rotate(-1 {x} {y})">{escape(label)}</text>'
    return korean_text(label,x,y,size)
def caption_width(label,lang,size=15):
    if lang=="en":return len(label)*size*.58
    scale=size*1.38/_KUPM
    return sum(korean_glyph(ch)[1]*scale for ch in unicodedata.normalize("NFC",label))
def wrap_caption(label,lang,max_width,size):
    # Width-aware word break, no shrinking to unreadability.
    words=label.split(); lines=[]; current=""
    for w in words:
        candidate=(current+" "+w).strip()
        if current and caption_width(candidate,lang,size)>max_width:
            lines.append(current); current=w
        else:current=candidate
    if current:lines.append(current)
    return lines
def narration(label,lang):
    size=16.5;lines=wrap_caption(label,lang,378,size)
    if len(lines)>2:raise ValueError(f"Narration too long for two readable lines: {label}")
    return "".join(handwriting(v,21,17+i*21,lang,size) for i,v in enumerate(lines))
def caption(label,lang,x,y,thought=False,max_width=205):
    size=16.5;lines=wrap_caption(label,lang,max_width,size)
    if len(lines)>2:raise ValueError(f"Dialogue too long for two readable lines: {label}")
    w=max(caption_width(v,lang,size) for v in lines)+27
    h=35+21*(len(lines)-1)
    bx=min(x,400-w)
    b=ink(f"M{bx+3} {y+h*.5} Q{bx-4} {y+5} {bx+13} {y+2} Q{bx+w*.53} {y-3} {bx+w-6} {y+5} Q{bx+w+5} {y+h*.5} {bx+w-4} {y+h-7} Q{bx+w*.6} {y+h+3} {bx+14} {y+h-2} Q{bx+1} {y+h-4} {bx+3} {y+h*.5} Z",1.35,WHITE)
    if thought:b+=c(bx+15,y+h+7,2.4,WHITE,BLACK,1.05)+c(bx+9,y+h+14,1.4,BLACK)
    else:b+=ink(f"M{bx+18} {y+h-1} Q{bx+12} {y+h+7} {bx+3} {y+h+11} Q{bx+22} {y+h+6} {bx+30} {y+h-1}",1.25,WHITE)
    return b+"".join(handwriting(v,bx+13,y+10+i*21,lang,size) for i,v in enumerate(lines))
def doc(x,y,s=1,fill=PAPER):
    a=r(0,0,43,54,fill,INK,4,2.2)+path("M29 0V13H43",sw=2)
    for yy,l in [(22,26),(30,20),(38,25)]:a+=line(8,yy,8+l,yy,JADE,2)
    return group(a,x,y,s)
def pile(x,y,s=1,n=4):
    return group(''.join(doc(3*i,-7*i,1,GOLD if i==n-1 else PAPER) for i in range(n)),x,y,s)
def gear(x,y,s=1,fill=GOLD):
    from math import cos,sin,pi
    nodes=[]
    for i in range(32):
        rad=25 if i%4 in (1,2) else 20; a=i*2*pi/32;nodes.append(f'{rad*cos(a):.2f},{rad*sin(a):.2f}')
    return group(f'<polygon points="{" ".join(nodes)}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'+c(0,0,8,PAPER,INK,2),x,y,s)
def check(x,y,s=1):
    return group(c(0,0,16,MINT,JADE,2)+path("M-7 0L-1 6L9 -7",JADE,sw=3),x,y,s)
def question(x,y,s=1):
    return group(c(0,0,19,LIGHT,INK,2)+txt(0,7,"?",24,RUST),x,y,s)
def monitor(x,y,s=1):
    return group(r(0,0,85,58,INK,None,5)+r(7,7,71,44,PAPER,None,4)+path("M18 18L30 27L18 36M38 37H62",JADE,sw=3)+path("M42 58V69M22 69H62",sw=4),x,y,s)
def table(x1,y,x2): return line(x1,y,x2,y,INK,3)+line(x1+15,y,x1+15,y+21,INK,3)+line(x2-15,y,x2-15,y+21,INK,3)

# All covers are visually distinct but built from the same ink/geometry/palette.
W,H=700,350
base = r(0,0,W,H,MINT,rx=0)+grid(W,H,35)
hero=base+r(124,54,452,242,PAPER,INK,12,2.5)+line(174,54,174,296,INK,2.2)
for i in range(5): hero+=line(139,84+i*46,187,84+i*46,INK,4)
hero+=r(201,80,136,48,LIGHT,INK,6,2)+r(375,80,165,48,MINT,INK,6,2)
hero+=r(202,174,137,91,MINT,INK,5,2)+r(375,174,165,91,LIGHT,INK,5,2)
hero+=arrow(337,104,375,104)+arrow(285,128,285,174)+arrow(458,128,458,174)
hero+=arrow(339,218,375,218)+check(458,218,1.05)
hero+=doc(230,191,.8)+doc(255,191,.8)+doc(281,191,.8)
hero+=line(223,96,309,96,JADE,4)+line(223,109,284,109,JADE,2.5)
hero+=line(394,96,517,96,JADE,4)+line(394,109,478,109,JADE,2.5)
hero+=c(587,284,21,GOLD,INK,2)+path("M576 284L584 292L599 275",INK,sw=3)
svg("hero.svg",W,H,hero,"A notebook of connected decisions and experiments")

a=base+r(50,48,600,250,PAPER,INK,12,2)
a+=doc(83,107,1.7)+doc(110,96,1.7)+arrow(193,158,265,158)
a+=gear(310,158,1.62)+arrow(353,158,425,158)+r(438,102,120,109,MINT,INK,9,2)
for yy in [121,146,171]:a+=line(455,yy,531,yy,JADE,3)
a+=check(575,209,1.1)+path("M504 224C504 276 154 280 154 228",JADE,sw=3,dash="6 7")+path("M146 237L154 225L162 237",JADE,sw=3)
svg("wiki.svg",W,H,a,"Evidence enters an AI workbench, becomes a reviewed record and informs the next cycle")
# Overnight experiment: one input contract, two selectable workflows, one evaluation.
a=base+r(48,113,106,124,PAPER,INK,8,2.2)
a+=txt(101,137,"INPUT",13,INK)+doc(80,155,.8)
a+=arrow(158,175,202,175)+r(205,126,93,98,LIGHT,INK,8,2.1)+txt(251,155,"CONTRACT",12,INK)+line(223,174,279,174,JADE,3)+line(223,188,267,188,JADE,3)
a+=path("M300 175H321V96H341 M321 175V252H341",JADE,sw=3.2)
a+=r(345,60,158,75,PAPER,INK,8,2)+txt(424,80,"WORKFLOW A",13,INK)+r(360,92,30,23,MINT,INK,4,1.2)+r(407,92,30,23,MINT,INK,4,1.2)+r(454,92,30,23,MINT,INK,4,1.2)+arrow(391,103,404,103)+arrow(438,103,451,103)
a+=r(345,216,158,75,MINT,INK,8,2)+txt(424,236,"WORKFLOW B",13,INK)+r(381,248,88,22,PAPER,INK,4,1.2)
a+=path("M503 97H531V174H555 M503 252H531V174",JADE,sw=3.2)+r(558,117,92,118,LIGHT,INK,8,2)+txt(604,142,"EVALUATE",12,INK)+check(585,179,.6)+line(604,179,632,179,INK,2)+line(604,191,624,191,INK,2)
a+=path("M604 235V305H252V229",JADE,sw=2.6,dash="5 5")
svg("agent-workflow-latency.svg",W,H,a,"A fixed feature contract can select either workflow and compare the outcome through the same evaluation loop")

a=r(0,0,W,H,LIGHT,rx=0)+grid(W,H,35)+r(57,61,586,226,PAPER,INK,11,2)
a+=monitor(93,104,1.3)+arrow(223,152,300,152)
a+=pile(312,125,1.65,5)+line(399,81,399,241,RUST,5)
a+=line(420,81,420,241,RUST,5)+arrow(439,152,525,152,RUST)
a+=doc(546,114,1.4)+c(410,261,10,GOLD,INK,2)
svg("sdd.svg",W,H,a,"Code generation speeds up but the specification review gate becomes a bottleneck")

a=base+r(50,52,285,246,PAPER,INK,10,2)+r(365,52,285,246,PAPER,INK,10,2)
a+=c(122,174,24,GOLD,INK,2)+c(255,104,20,MINT,INK,2)+c(275,180,20,MINT,INK,2)+c(240,250,20,MINT,INK,2)
a+=path("M145 168C210 80 192 230 254 180",RUST,sw=4)+path("M143 183C230 261 131 82 253 104",RUST,sw=3)+path("M145 178C250 120 171 254 220 250",RUST,sw=3)
a+=c(429,174,24,GOLD,INK,2)+r(500,109,110,130,MINT,INK,8,2)+arrow(457,174,500,174)
for yy in [136,158,180,202]:a+=line(515,yy,594,yy,JADE,3)
a+=check(609,243,.9)+txt(70,80,"01",13,JADE,"start")+txt(385,80,"02",13,JADE,"start")
svg("mcp.svg",W,H,a,"Multi-hop data retrieval is consolidated into a small number of intentional calls")

a=base+r(60,56,580,238,PAPER,INK,10,2)
a+=doc(117,111,1.75,GOLD)+arrow(204,157,280,157)
a+=r(285,111,126,92,MINT,INK,8,2)+line(307,133,389,133,JADE,3)+line(307,155,383,155,JADE,3)+line(307,177,373,177,JADE,3)
a+=path("M411 157H467V106H519M467 157V218H519",JADE,sw=3)+doc(527,81,1.3)+doc(527,193,1.3)+check(597,133,.8)
a+=path("M347 203V256H560",RUST,sw=2.8,dash="5 7")+question(569,256,.75)
svg("adr.svg",W,H,a,"A record of context connects today's decision to future alternatives")

a=r(0,0,W,H,LIGHT,rx=0)+grid(W,H,35)+r(55,62,590,224,PAPER,INK,10,2)
a+=path("M85 101H615M85 246H615",INK,sw=2)
a+=gear(148,164,1.5,MINT)+gear(209,200,1.05,GOLD)+gear(263,152,1.5,GOLD)+gear(373,185,1.65,MINT)+gear(468,154,1.35,GOLD)+gear(566,203,1.2,MINT)
a+=path("M302 172L399 143",INK,sw=6)+path("M343 159L333 204H361Z",INK,GOLD,2.5)+path("M299 189L312 177",RUST,sw=3)+path("M393 169L405 153",RUST,sw=3)
svg("systems.svg",W,H,a,"A temporary lever props up missing connections between system gears")

# Additional editorial covers. Reuse the palette and stroke vocabulary,
# but choose a concrete metaphor for each article instead of generic filler.
def coverbase(background=MINT):
    return r(0,0,700,350,background,rx=0)+grid(700,350,35)+r(56,51,588,248,PAPER,INK,11,2)
# Raw note -> formulated problem -> decision -> executable checklist.
a=coverbase()+pile(100,132,1.15,3)+arrow(170,160,219,160)+question(253,160,1.5)+arrow(284,160,333,160)+path("M369 117L414 160L369 203L324 160Z",INK,GOLD,2.5)+arrow(416,160,479,160)+doc(500,120,1.55)+check(580,218,1.05)
a+=path("M542 230Q369 273 130 230",JADE,sw=2.5,dash="5 5")
svg("problem-driven-engineering.svg",700,350,a,"From a raw observation through a question and deliberate choice to a checked task")
# Common user-owned workspace with streams and grant boundary.
a=coverbase()+r(83,108,126,120,MINT,INK,9,2.5)+gear(145,167,1.0,GOLD)+arrow(210,165,279,165)
a+=r(286,85,253,184,LIGHT,INK,8,2.5)
for yy in (111,163,215):
    a+=r(307,yy,161,34,PAPER,JADE,5,2)+line(324,yy+17,448,yy+17,JADE,2.4)
a+=arrow(469,179,584,179)+r(563,145,54,69,MINT,INK,6,2.1)+check(590,180,.78)
svg("personal-state-workspace.svg",700,350,a,"A workflow accesses independent user-owned streams; one stream can be shared through a controlled boundary")
# Local markdown and portable rule package independent of web access.
a=coverbase()+doc(104,105,1.75,GOLD)+arrow(197,157,266,157)+r(275,104,140,108,MINT,INK,7,2.5)+doc(295,124,.94)+doc(338,124,.94)
a+=arrow(416,156,486,156)+r(489,108,101,100,PAPER,INK,6,2)+path("M503 127H576M503 144H561M503 163H576M503 181H550",JADE,sw=2.5)+path("M344 212V245H552",JADE,sw=2.5,dash="5 6")
svg("second-brain-rules-hosting.svg",700,350,a,"Portable rules apply to local Markdown, with web hosting as a separate optional path")
# Data flow with observation and permission links.
a=coverbase()
for x,color in [(89,MINT),(268,LIGHT),(447,MINT)]:
    a+=r(x,117,142,91,color,INK,8,2)+line(x+17,142,x+124,142,JADE,3)+line(x+17,166,x+103,166,JADE,3)
a+=arrow(231,162,268,162)+arrow(410,162,447,162)+path("M158 208V246H521V208",JADE,sw=2.7,dash="5 6")+c(339,246,15,GOLD,INK,2)+check(565,223,.8)
svg("data-infrastructure-principles.svg",700,350,a,"A data flow with contracts between stages, observed end to end and governed at consumption")
# Construction wall vs changing a small screen.
a=coverbase(LIGHT)+r(82,83,242,181,MINT,INK,7,2)+r(376,83,242,181,MINT,INK,7,2)
a+=path("M107 175L205 98L299 175V240H107Z",INK,PAPER,2.5)+path("M142 240V183H184V240 M226 183H268V210H226Z",INK,GOLD,2)
a+=path("M205 98L205 240",RUST,sw=2,dash="5 6")+monitor(420,124,1.60)+path("M459 214Q510 254 561 214",JADE,sw=2.5)+path("M549 218L561 213L557 226",JADE,sw=2.5)
svg("design-and-experiment-cost.svg",700,350,a,"Changing a built wall contrasts with revising a small screen prototype")
# Short achievable stepping stones.
a=coverbase()
for x,y,co in [(98,222,LIGHT),(222,186,MINT),(346,151,LIGHT),(470,116,MINT)]:
    a+=r(x,y,105,33,co,INK,8,2.4)
a+=path("M150 214Q220 125 274 178M275 178Q342 87 398 143M399 143Q470 59 523 108",JADE,sw=2.5,dash="5 6")+check(548,91,.9)
svg("ai-career-pivot.svg",700,350,a,"A sequence of nearby stepping stones rising toward a next role")
# Comparison of alternatives with significant criteria and operating considerations.
a=coverbase(LIGHT)+r(82,91,211,174,MINT,INK,8,2.2)+r(337,91,274,174,PAPER,INK,8,2.2)
for yy in (120,153,186,219):a+=line(102,yy,266,yy,JADE,2.7)+line(357,yy,503,yy,JADE,2.7)+check(552,yy,.75)
a+=arrow(294,176,337,176)+c(579,248,10,GOLD,INK,2)
svg("architecture-ai-role.svg",700,350,a,"Candidates are collected, compared against criteria, and evaluated for a grounded choice")
# Shared team capability rather than dependence on one person.
a=coverbase()+monitor(109,102,1.4)+arrow(237,147,315,147)+r(326,90,256,174,MINT,INK,8,2.5)
for x,y in [(378,134),(527,134),(452,214)]:a+=c(x,y,22,PAPER,INK,2.5)
a+=path("M401 134H503M390 152L440 197M515 152L464 197",JADE,sw=3)+check(453,169,1.05)
svg("team-fundamentals-with-ai.svg",700,350,a,"A generated implementation becomes something the team can understand and operate together")
# Open opportunity and limits.
a=coverbase(LIGHT)+r(101,95,212,170,MINT,INK,8,2.5)
for yy in (121,159,197):a+=line(126,yy,281,yy,JADE,3)+check(138,yy,.7)
a+=arrow(315,178,420,178)+path("M440 95H562V250H440Z",INK,MINT,2.8)+path("M442 97L503 125V226L442 250Z",INK,PAPER,2.8)+c(486,177,4,GOLD,INK,1.2)+path("M519 178H589",JADE,sw=2.5,dash="5 6")
svg("do-the-needful.svg",700,350,a,"An existing task list and an opening to take on a nearby responsibility")
# Interrupts accumulating versus clear route.
a=coverbase()
for yy in (102,148,198):a+=doc(93,yy,.75)+path(f"M130 {yy+17}Q205 {yy+18} 264 173",RUST,sw=2)
a+=c(270,173,23,GOLD,INK,2.2)+arrow(294,173,359,173)+r(374,95,212,166,MINT,INK,9,2)
a+=path("M395 130H562M395 178H562M395 225H562",JADE,sw=3)+arrow(424,130,486,130)+arrow(424,178,486,178)+arrow(424,225,486,225)
svg("staff-engineer-friction.svg",700,350,a,"Repeated interruptions converge on one point, then get separated into clearer routes")
# Reframe the scope of a technical bottleneck.
a=coverbase(LIGHT)+gear(148,167,1.65,MINT)+gear(223,202,1.1,GOLD)+path("M102 237L171 168",RUST,sw=2.5,dash="5 4")+arrow(267,168,340,168)
a+=r(350,94,241,162,MINT,INK,8,2.2)
for x in (375,443,511):
    for y in (118,175):a+=r(x,y,51,35,PAPER,INK,5,1.7)
a+=path("M511 175L562 210M562 175L511 210",RUST,sw=3)+question(568,235,.7)
svg("principal-engineer-reframe.svg",700,350,a,"A slow component reframed as a missing area in the overall monitoring coverage")
# Observed fact reaches a role capable of judging it.
a=coverbase()+doc(111,117,1.5,LIGHT)+question(196,205,.9)+arrow(220,160,312,160)+r(321,103,137,110,MINT,INK,8,2.2)+line(343,130,437,130,JADE,3)+line(343,156,424,156,JADE,3)+line(343,183,427,183,JADE,3)+arrow(459,160,550,160)+check(577,160,1.1)
svg("risk-outside-authority.svg",700,350,a,"An observed fact is documented and carried to the responsible decision boundary")
# Rule and judgment record, distinct roles.
a=coverbase(LIGHT)+doc(110,106,1.64,GOLD)+check(196,218,.82)+arrow(219,163,297,163)+path("M324 118L372 164L324 211L276 164Z",INK,MINT,2.4)+path("M372 164H413V115H475M413 164V225H475",JADE,sw=3)+doc(490,86,1.15)+doc(490,186,1.15)+check(580,244,.9)
svg("rule-and-case-law.svg",700,350,a,"One repeatable rule meets conflicting circumstances and yields a reasoned decision record")

# Character sheet: small warm storybook poses with sparse hand-ink floors.
sheet=r(0,0,750,280,WHITE,rx=0)
sheet+=turtle(66,52,1.28,"neutral")+ground(63,211,140)
sheet+=turtle(299,52,1.28,"worried",pose="think")+ground(301,211,131)
sheet+=turtle(530,52,1.28,"happy",pose="walk")+ground(531,211,144)
svg("characters.svg",750,280,sheet,"Original hand-ink diary turtle: standing, thinking and walking")

# 2x2 diary comic; the border belongs to the art (not a polished CSS card).
# Localized short hand-lettered captions sit inside the panel. Long accessible
# summaries remain as HTML figcaptions. Each new scene is drawn from the essays.
articles=json.loads((ROOT/"content/articles.json").read_text(encoding="utf-8"))
comic_data={a["comic"]:a for a in articles if "comic" in a}
def panel(story,index,body,desc,position=(178,65),thought=False,dialog_width=205):
    # Slightly irregular border, fixed whitespace and one little narrative.
    frames=[
        "M5 5 Q202 3 414 6 L415 127 L413 260 Q208 262 5 260 L6 132 Z",
        "M5 6 L202 4 L414 5 Q416 129 414 261 L209 260 L5 262 Q3 134 5 6 Z",
        "M5 5 L214 6 Q322 4 415 6 L413 260 L208 262 L4 260 Z",
        "M6 5 Q214 5 414 4 L415 138 L414 260 Q208 261 5 261 L5 130 Z"
    ]
    for lang in ("ko","en"):
        entry=comic_data[story][lang]
        narrative=entry["comicNarration"][index-1]
        dialogue=entry["comicDialogue"][index-1]
        frame=r(0,0,420,266,WHITE,rx=0)+ink(frames[index-1],1.35)
        svg(f"{story}-{index}-{lang}.svg",420,266,frame+group(body,0,20)+narration(narrative,lang)+caption(dialogue,lang,*position,thought,dialog_width),f"{desc}. {narrative} {dialogue}")

# SDD: tiny office scenes, a quiet joke about the work that actually waits.
panel("sdd",1,turtle(137,104,.76,"happy",pose="sit")+scribble_table(205,179,96)+scribble_laptop(226,143,.80)+scribble_check(276,130,.75)+ground(134,199,83),
      "Turtle finishes coding at a small desk")
panel("sdd",2,turtle(114,108,.76,"worried")+scribble_table(206,182,102)+scribble_stack(234,142,.78,6)+scribble_mug(277,164,.68)+ground(112,205,88),
      "Turtle looks at a growing paperwork stack")
panel("sdd",3,turtle(133,108,.76,"neutral",pose="think")+ground(130,207,88)+scribble_node(254,163,.78)+ink("M278 143 Q276 159 278 182",1.7)+scribble_arrow(264,163,278,163)+scribble_arrow(279,163,299,163),
      "Turtle slowly notices the actual review bottleneck",(186,65),True)
panel("sdd",4,turtle(128,113,.72,"happy",pose="sit")+scribble_table(198,182,103)+scribble_doc(231,149,.77)+scribble_check(269,153,.65)+scribble_mug(276,165,.60)+ground(124,203,85),
      "Turtle settles at a desk with just the needed specification and a coffee",(183,65),False)

# Systems: the mundane weekly repeat becomes visible, then a small relief.
panel("systems",1,scribble_node(105,160,.82)+turtle(161,107,.75,"happy",pose="point")+scribble_node(312,160,.82)+ink("M116 160 L158 159 M244 159 L300 160",1.2)+ground(158,204,83)+scribble_doc(226,135,.55),
      "Turtle manually carries one document between steps")
panel("systems",2,scribble_node(105,160,.82)+turtle(161,107,.75,"worried")+scribble_node(312,160,.82)+ink("M116 160 L158 159 M244 159 L300 160",1.2)+ground(158,204,83)+scribble_stack(227,140,.57,3),
      "Turtle repeats the same small errand next week")
panel("systems",3,turtle(128,110,.76,"neutral",pose="think")+ground(125,208,91)+scribble_node(252,166,.72)+scribble_node(306,166,.72)+ink("M262 166 Q279 164 296 166",1.05)+scribble_doc(271,185,.48),
      "Turtle asks why the connection needs a person each time",(184,65),True)
panel("systems",4,turtle(120,115,.72,"happy",pose="sit")+scribble_table(190,180,90)+scribble_mug(222,161,.82)+scribble_node(279,130,.70)+scribble_node(331,130,.70)+scribble_arrow(289,130,320,130)+ground(117,205,84),
      "The connection works; Turtle takes a quiet coffee break",(181,65),False)

# Small additional hand-ink props: recognizable situations, no decorative bulk.
def sketch_house(x,y,s=1):
    return group(ink("M0 32 L38 2 L75 32 M7 27 L8 69 L69 69 L68 28 M26 69 L26 40 L45 40 L45 69",1.75,WHITE)+ink("M52 42 L62 42 L62 54 L52 54 Z",1.2),x,y,s)
def sketch_plan(x,y,s=1):
    return group(ink("M0 0 L64 1 L62 54 L0 52 Z M9 9 L53 9 L53 44 L10 44 Z M31 9 L31 30 L53 30 M11 29 L21 29",1.45,WHITE),x,y,s)
def sketch_wall(x,y,s=1):
    return group(ink("M0 0 L76 1 L75 56 L1 55 Z M1 18 L75 18 M1 37 L75 37 M24 0 L25 18 M54 0 L54 18 M14 18 L14 37 M42 18 L43 37 M63 18 L63 37 M25 37 L25 55 M54 37 L55 55",1.45,WHITE),x,y,s)
def sketch_step(x,y,s=1):
    return group(ink("M0 1 L40 1 L40 9 L0 9 Z",1.55,WHITE),x,y,s)
def sketch_list(x,y,s=1,n=3):
    a=ink("M1 1 L52 0 L51 64 L0 63 Z",1.5,WHITE)
    for i in range(n):
        yy=13+i*16
        a+=ink(f"M8 {yy} L12 {yy+4} L17 {yy-3} M23 {yy} L44 {yy-1}",1.3)
    return group(a,x,y,s)
def sketch_door(x,y,s=1):
    return group(ink("M1 0 L58 0 L58 84 L1 84 Z M2 2 L37 15 L36 73 L2 83 Z",1.6,WHITE)+c(30,46,2,BLACK),x,y,s)
def sketch_clock(x,y,s=1):
    return group(c(0,0,15,WHITE,BLACK,1.5)+ink("M0 -10 L0 0 L7 4",1.45),x,y,s)
def sketch_eye(x,y,s=1):
    return group(ink("M-15 0 Q0 -13 15 0 Q0 13 -15 0 Z",1.5,WHITE)+c(0,0,3.5,BLACK),x,y,s)
def sketch_alert(x,y,s=1):
    return group(ink("M0 -16 L17 13 L-17 13 Z",1.55,WHITE)+ink("M0 -7 L0 4",1.5)+c(0,8,1.1,BLACK),x,y,s)
def sketch_bowl(x,y,s=1):
    return group(ink("M-17 0 Q0 -2 17 0 Q13 15 0 15 Q-13 15 -17 0 Z",1.45,WHITE)+ink("M-6 -5 Q-9 -10 -5 -14 M4 -5 Q1 -10 5 -14",.95),x,y,s)
def sketch_calendar(x,y,s=1):
    return group(ink("M0 0 L45 0 L45 45 L0 45 Z M0 11 L45 11 M10 -5 L10 5 M34 -5 L34 5 M10 23 L16 23 M22 23 L29 23 M35 23 L41 23 M10 34 L16 34 M22 34 L29 34",1.45,WHITE),x,y,s)
def sketch_compare(x,y,s=1):
    return group(ink("M0 0 L67 0 L66 54 L0 53 Z M0 12 L66 12 M22 12 L22 53 M44 12 L44 53 M0 26 L66 26 M0 40 L66 40",1.4,WHITE)+ink("M27 18 L31 23 L36 16 M49 34 L53 38 L59 30",1.5),x,y,s)
def sketch_flow(x,y,s=1):
    return group(scribble_node(0,0,.58)+scribble_node(57,0,.58)+scribble_node(114,0,.58)+scribble_arrow(10,0,47,0)+scribble_arrow(67,0,104,0),x,y,s)

# Architecture vs experimentation costs.
panel("cost",1,turtle(133,104,.73,"neutral",pose="think")+sketch_plan(236,142,1.05)+ground(132,197,83),"Turtle studies a building plan")
panel("cost",2,turtle(122,104,.74,"worried")+sketch_wall(232,128,1.04)+ink("M270 128 L265 147 L274 155 L267 169",1.35)+ground(120,198,85),"Moving a wall costs real effort")
panel("cost",3,turtle(135,105,.73,"happy",pose="sit")+scribble_laptop(238,148,.95)+scribble_table(210,189,104)+scribble_arrow(251,142,287,142)+ground(134,198,85),"Turtle changes a small software prototype")
panel("cost",4,turtle(133,104,.73,"neutral",pose="think")+sketch_flow(236,163,.77)+sketch_alert(280,143,.60)+ground(132,197,85),"A real data dependency calls for caution",thought=True)

# Career: new tool, difficult leap, experience, next step.
panel("career",1,turtle(136,104,.75,"neutral",pose="think")+scribble_laptop(240,143,.9)+scribble_table(216,181,100)+ground(132,199,80),"A new tool makes Turtle wonder what to learn",thought=True)
panel("career",2,turtle(116,114,.72,"worried")+sketch_step(101,199,1.75)+sketch_step(282,142,1.7)+ink("M185 178 Q228 93 283 140",1.2)+ground(117,205,73),"The jump to a distant target looks too large",thought=True)
panel("career",3,turtle(138,105,.73,"neutral",pose="think")+scribble_doc(228,143,.78)+scribble_doc(254,134,.78)+scribble_doc(277,125,.78)+ground(135,197,85),"Turtle considers earlier experience")
panel("career",4,turtle(150,112,.72,"happy",pose="walk")+sketch_step(137,199,2.1)+sketch_step(239,181,1.5)+sketch_step(306,164,1.4),"Turtle starts with one nearby step")

# AI and architecture judgment.
panel("design-role",1,turtle(134,105,.73,"neutral",pose="sit")+sketch_compare(234,145,1.17)+scribble_table(214,187,111)+ground(130,197,85),"AI drafts several alternatives")
panel("design-role",2,turtle(148,106,.73,"worried",pose="think")+scribble_stack(250,165,.72,4)+ground(146,198,84),"Turtle wonders what his contribution was",thought=True)
panel("design-role",3,turtle(137,105,.73,"neutral",pose="point")+sketch_compare(235,140,1.15)+scribble_check(305,143,.75)+ground(134,197,87),"The comparison includes relevant criteria")
panel("design-role",4,turtle(135,106,.73,"happy",pose="sit")+sketch_list(238,143,.77,3)+scribble_check(287,159,.82)+scribble_table(216,188,105)+ground(133,200,83),"Turtle owns the final decision")

# Team fundamentals: same original character rendered as teammates in a scene.
panel("team",1,turtle(137,105,.73,"happy",pose="sit")+scribble_laptop(238,148,.96)+scribble_check(286,141,.78)+scribble_table(208,189,110)+ground(133,197,90),"Generated code runs")
panel("team",2,turtle(106,107,.72,"happy",pose="point")+turtle(218,111,.70,"worried",facing="left")+scribble_laptop(207,191,.62),"One teammate is unfamiliar with the tool")
panel("team",3,turtle(132,106,.73,"neutral",pose="think")+sketch_flow(241,162,.76)+sketch_alert(282,139,.53)+ground(129,198,92),"Operational responsibilities enter the decision",thought=True)
panel("team",4,turtle(107,106,.72,"happy",pose="point")+turtle(243,108,.72,"happy",facing="left")+sketch_list(207,147,.62,3)+ground(104,197,87)+ground(241,199,87),"Both teammates understand the decision and own it")

# Taking responsibility without treating the org boundary as optional.
panel("needful",1,turtle(136,105,.73,"neutral",pose="think")+sketch_list(244,130,.87,3)+ground(133,197,84),"Turtle considers assigned work",thought=True)
panel("needful",2,turtle(133,105,.73,"neutral",pose="point")+scribble_doc(245,151,1.0)+sketch_alert(288,142,.57)+ground(130,197,85),"An unassigned need becomes visible")
panel("needful",3,turtle(143,106,.73,"neutral",pose="think")+sketch_list(252,135,.8,2)+ink("M287 170 L304 170 M304 164 L304 176",1.4)+ground(140,198,85),"Turtle considers capability and authority",thought=True)
panel("needful",4,turtle(137,108,.73,"happy",pose="walk")+sketch_door(247,118,.91)+ground(133,198,85),"Turtle starts toward an opportunity")

# Interruptions and clearer work ownership.
panel("staff",1,turtle(142,105,.73,"happy",pose="sit")+scribble_laptop(239,147,.95)+scribble_table(216,188,100)+ground(140,197,82),"An engineer is concentrating")
panel("staff",2,turtle(141,106,.73,"worried")+scribble_stack(252,156,.86,5)+scribble_doc(101,170,.62)+ground(139,199,83),"Requests accumulate and break focus")
panel("staff",3,turtle(141,105,.73,"neutral",pose="think")+scribble_node(247,151,.7)+scribble_node(247,184,.7)+scribble_arrow(258,151,292,167)+scribble_arrow(258,184,292,167)+scribble_node(306,167,.70)+ground(138,196,85),"Turtle identifies convergence of interruptions",thought=True)
panel("staff",4,turtle(136,105,.73,"happy")+scribble_node(240,163,.7)+scribble_arrow(251,163,284,144)+scribble_arrow(251,163,284,183)+scribble_node(299,144,.65)+scribble_node(299,183,.65)+ground(132,197,86),"Separate work routes protect focus")

# Reframe collector latency as coverage.
panel("principal",1,turtle(133,105,.73,"neutral",pose="point")+scribble_node(242,163,.85)+scribble_arrow(255,163,294,163)+sketch_clock(286,143,.67)+ground(130,197,85),"A slow collection step is noticed")
panel("principal",2,turtle(133,105,.73,"happy",pose="sit")+scribble_doc(237,146,.94)+scribble_check(282,158,.73)+scribble_table(215,186,101)+ground(130,198,85),"The technical improvement is recorded")
panel("principal",3,turtle(138,105,.73,"neutral",pose="think")+sketch_eye(247,151,1)+scribble_node(291,174,.80)+sketch_alert(291,140,.62)+ground(135,197,88),"Turtle considers monitoring gaps",thought=True)
panel("principal",4,turtle(133,105,.73,"happy",pose="point")+scribble_doc(240,130,1.06)+sketch_alert(293,150,.55)+ground(130,197,85),"The risk is explained together with the technical work")

# Handle risk responsibly; no traceable organization or document.
panel("risk",1,turtle(134,105,.73,"worried")+scribble_doc(245,143,.94)+sketch_alert(281,136,.57)+ground(131,198,88),"The scope of a document raises concern")
panel("risk",2,turtle(135,105,.73,"neutral",pose="think")+scribble_doc(238,143,.85)+sketch_list(281,137,.69,2)+ground(132,198,86),"Turtle separates the facts and question of authority",thought=True)
panel("risk",3,turtle(106,107,.73,"neutral",pose="point")+scribble_doc(220,148,.80)+turtle(272,112,.68,"neutral",facing="left")+ground(103,198,85)+ground(270,196,80),"Turtle provides facts to the responsible person")
panel("risk",4,turtle(135,106,.73,"neutral",pose="think")+sketch_list(248,136,.86,3)+scribble_check(297,153,.65)+ground(132,198,87),"The same response criteria apply regardless of the sender",thought=True)

# AX / case law: explicitly fictional workshop lunch order.
panel("case-law",1,turtle(122,105,.72,"neutral",pose="point")+turtle(265,109,.69,"neutral",facing="left")+sketch_clock(240,146,.59)+ground(119,198,84)+ground(262,196,80),"A workshop lunch order has a deadline")
panel("case-law",2,turtle(138,106,.73,"worried")+scribble_table(225,189,90)+sketch_bowl(243,163,.82)+sketch_bowl(278,163,.82)+ground(136,198,81),"The kitchen has a batch-size limit")
panel("case-law",3,turtle(132,105,.73,"neutral",pose="think")+sketch_bowl(236,148,.8)+scribble_arrow(252,151,278,151)+sketch_bowl(295,148,.8)+sketch_clock(295,181,.59)+ground(129,197,84),"The request can be met with agreed staged delivery",thought=True)
panel("case-law",4,turtle(133,105,.73,"happy",pose="sit")+scribble_doc(230,140,1.0)+scribble_check(272,155,.75)+scribble_table(210,189,102)+ground(130,197,86),"They keep a record of the reason for the decision")

# Agent feedback loop: narrow edits and repeated builds become a broad, separate evaluation loop.
panel("agent-loop",1,turtle(129,106,.75,"happy",pose="think")+scribble_laptop(238,146,.95)+scribble_table(220,188,104)+ink("M187 101l9 -7 M191 114l13 0 M178 91l1 -10",1.4)+ground(126,200,86),"Turtle has a prompt idea")
def progress_monitor(fraction, build=False):
    # All AI dialogue sits on the screen of a visibly separate desktop computer.
    # The bar is a comic metaphor for continuing iterations, not a measured percentage.
    return (ink("M169 35 L403 37 L402 170 L168 168 Z",1.8,WHITE)
            +ink("M176 43 L395 44 L395 160 L177 159 Z",1.1,WHITE)
            +ink("M268 169 L268 186 M303 170 L304 186 M248 187 L324 187",1.6)
            +r(195,125,181,14,WHITE,BLACK,4,1.35)
            +r(198,128,175*fraction,8,BLACK,None,2)
            +(txt(197,151,"BUILD",8,BLACK,"start",600)+ink("M231 148 h10 m-3 -3 l3 3 -3 3",1.05) if build else ink("M198 145l3 3 6 -6 M219 145l3 3 6 -6 M240 145l3 3 6 -6 M260 143 h14 m-4 -4 l4 4 -4 4",1.05)))
panel("agent-loop",2,turtle(55,111,.76,"happy",pose="sit")+progress_monitor(.43,build=True)+ground(52,204,85),"AI makes a narrow change and repeats the build and check loop",(181,71))
def graded_exam_paper(x,y):
    # A fictional marked exam as a visual prop, not a benchmark score.
    paper=ink("M1 1 L69 0 L70 83 L0 81 Z",1.55,WHITE)
    paper+=txt(7,13,"TEST",9,BLACK,"start",600)+txt(61,33,"82/100",16,BLACK,"end",750)+ink("M25 37 Q47 38 65 36",1.15)
    for yy,length in [(48,25),(59,29),(70,21)]:paper+=ink(f"M8 {yy} L{8+length} {yy+.5}",1.1)
    paper+=ink("M45 47l4 4 8 -8 M47 55l9 9 M56 55l-9 9 M45 69l4 4 8 -8",1.6)
    return group(paper,x,y,1)
panel("agent-loop",3,turtle(129,107,.75,"happy",pose="point")+graded_exam_paper(246,125)+ground(126,200,87),"Turtle points to a graded exam sheet as a metaphor for scoring each agent",(166,65))
panel("agent-loop",4,turtle(55,111,.76,"happy",pose="sit")+progress_monitor(.73)+ground(52,204,85),"AI independently evaluates the whole set of features and iterates toward the target score",(181,71))

# Independently owned stages: a short timing window and the middle boundary that can change.
a=coverbase()+r(85,112,145,100,MINT,INK,7,2.3)+r(275,112,150,100,LIGHT,INK,7,2.3)+r(470,112,145,100,MINT,INK,7,2.3)
for x in (85,275,470):
    a+=line(x+20,138,x+120,138,JADE,2.4)+line(x+20,164,x+96,164,JADE,2.4)
a+=arrow(230,162,275,162)+arrow(425,162,470,162)+path("M253 88V243 M447 88V243",RUST,sw=2,dash="5 6")
a+=line(296,235,404,235,JADE,3)+path("M296 227V243 M404 227V243",JADE,sw=2.6)+c(350,235,9,GOLD,INK,1.8)
svg("design-for-partial-visibility.svg",700,350,a,"Three separate stages and the adjustable timing allowance in the middle")
# A diary about data handoff across ownership boundaries.
panel("partial-visibility",1,turtle(124,106,.73,"happy",pose="point")+scribble_node(241,149,.85)+scribble_arrow(252,150,288,150)+scribble_node(300,149,.85)+sketch_clock(272,180,.66)+ground(122,198,85),"Turtle limits repeated syncs")
panel("partial-visibility",2,turtle(126,106,.73,"worried",pose="think")+sketch_clock(252,149,.98)+scribble_doc(292,143,.8)+sketch_alert(311,135,.56)+ground(123,198,84),"The fixed consumer schedule can beat the data",thought=True)
panel("partial-visibility",3,turtle(118,106,.73,"neutral",pose="point")+sketch_flow(229,155,.70)+ink("M250 132V183 M292 132V183",1.4)+sketch_eye(269,184,.64)+ground(115,198,85),"Visibility stops at the ownership boundary")
panel("partial-visibility",4,turtle(130,106,.73,"neutral",pose="point")+sketch_clock(254,152,.9)+ink("M242 181H276 M242 175V187 M276 175V187",1.5)+scribble_check(302,155,.8)+ground(127,198,85),"Turtle adjusts the timing constraint he owns")

# Wiki chat: one shared conversation, two places to enter it.
a=coverbase()+r(82,99,219,150,PAPER,INK,8,2.1)+r(399,99,219,150,PAPER,INK,8,2.1)
a+=r(82,99,219,25,MINT,INK,7,1.5)+r(399,99,219,25,MINT,INK,7,1.5)
# Wiki itself: search-based dialogue and attached references.
a+=r(98,137,112,30,MINT,JADE,6,1.6)+line(111,149,179,149,JADE,2)+line(111,157,163,157,JADE,2)
a+=r(120,181,162,29,LIGHT,INK,6,1.7)+line(132,191,249,191,INK,2)+line(132,201,210,201,INK,2)
a+=r(102,225,54,12,PAPER,JADE,3,1.3)+r(162,225,57,12,PAPER,JADE,3,1.3)
# Task details: main task and narrow chat pane side by side.
a+=line(531,125,531,249,INK,1.7)+line(413,138,503,138,JADE,3)+line(413,149,516,149,JADE,2)
for yy in (165,182,199):
    a+=r(413,yy,10,10,PAPER,INK,2,1.4)+line(432,yy+5,514,yy+5,JADE,2)
a+=r(542,139,62,27,MINT,JADE,4,1.5)+line(551,149,591,149,JADE,1.5)
a+=r(548,179,56,25,LIGHT,INK,4,1.5)+line(555,189,594,189,INK,1.5)
a+=line(542,223,603,223,LINE,2)
a+=r(311,145,78,46,MINT,JADE,15,2.3)+c(333,168,4,JADE)+c(350,168,4,JADE)+c(367,168,4,JADE)
a+=arrow(311,168,301,168,JADE,2)+arrow(389,168,399,168,JADE,2)
svg("a-chat-where-work-happens.svg",700,350,a,"Shared AI conversation appears in a full Wiki and beside the active task")

# A diary about the search burden, the tool loop, useful chat, and the
# imagined reversal when the AI starts assigning work to its owner.
def sketch_chat_screen(x,y,mode):
    body=ink("M1 1 L126 0 L127 75 L0 74 Z",1.65,WHITE)+ink("M3 12 L124 12 M52 75 L52 85 M72 75 L72 85 M40 85 L84 85",1.25)
    if mode=="search":
        body+=ink("M12 18 H114 V29 H12 Z M13 40 H58 M13 48 H94 M13 58 H69 M13 65 H85",1.05,WHITE)
        body+=c(103,23,3.7,WHITE,BLACK,1.1)+ink("M106 26 L111 30",1.15)
    elif mode=="loop":
        # Generic cyclic tool-use diagram: ask, execute, return/result.
        body+=r(13,34,19,16,WHITE,BLACK,2,1.15)+r(55,17,19,16,WHITE,BLACK,2,1.15)+r(97,34,19,16,WHITE,BLACK,2,1.15)
        body+=ink("M32 42 Q40 24 55 25 M50 21 L55 25 L50 29 M74 25 Q89 24 97 42 M91 38 L97 42 L97 36 M97 52 Q64 73 32 52 M37 51 L32 52 L37 58",1.45)
        body+=ink("M18 40 H27 M18 44 H25 M60 23 H69 M60 27 H66 M102 40 H111 M102 44 H108",.8)
    elif mode=="chat":
        body+=ink("M85 13 V73 M11 20 H67 V31 H11 Z M32 36 H77 V47 H32 Z M11 52 H65 V64 H11 Z",1.05,WHITE)
        body+=ink("M18 25 H59 M39 41 H69 M18 57 H56 M94 22 H117 M94 34 H117 M94 46 H117 M94 58 H117",.85)
        body+=ink("M90 32 l2 2 3 -4 M90 44 l2 2 3 -4 M90 56 l2 2 3 -4",.9)
    return group(body,x,y,.94)
def task_manager_screen():
    # The fourth panel's speech balloon is drawn on the AI's portion
    # of the screen, rather than over the turtle's head.
    body=ink("M172 38 L404 37 L404 171 L171 170 Z",1.8,WHITE)+ink("M179 46 L396 45 L396 161 L179 162 Z M252 64 V160 M181 63 H396 M270 171 V186 M301 171 V186 M246 186 H326",1.15)
    body+=ink("M189 74 H242 M189 86 H233 M189 98 H241 M189 125 H241 M189 137 H230 M189 149 H239",1)
    body+=ink("M188 106 l3 3 5 -6 M188 116 l3 3 5 -6",1.25)
    return body
panel("wiki-chat-workflow",1,turtle(82,118,.74,"worried",pose="think")+scribble_stack(187,152,.86,6)+scribble_stack(222,166,.54,4)+sketch_chat_screen(268,116,"search")+ground(80,205,88),"Turtle tires of searching and reading a pile of task reports",(133,58),True,255)
panel("wiki-chat-workflow",2,turtle(95,116,.74,"neutral",pose="think")+sketch_chat_screen(245,108,"loop")+scribble_mug(206,182,.70)+ground(92,205,88),"Turtle designs a repeating tool-call loop for chat",(168,58),True,235)
panel("wiki-chat-workflow",3,turtle(91,124,.73,"happy",pose="point")+sketch_chat_screen(238,128,"chat")+scribble_check(365,119,.75)+ground(88,213,88),"Turtle gets work done in the finished Wiki chat",(112,59),True,265)
panel("wiki-chat-workflow",4,turtle(65,118,.76,"worried",pose="rest")+task_manager_screen()+ground(63,208,86),"The AI in the task panel gives orders to Turtle",(239,85),False,155)

# A reusable tool-call loop. Labels remain short and readable on mobile.
loop=r(0,0,760,402,PAPER,LINE,12,1)
loop+=r(32,25,696,42,LIGHT,None,10)+txt(380,51,"Workflow DSL  |  profile → agent → limits",18)
loop+=r(42,115,145,74,MINT,JADE,10)+txt(114,143,"Agent / LLM",17)+txt(114,167,"decides",13)
loop+=r(300,115,160,74,PAPER,JADE,10)+txt(380,143,"Controller",17)+txt(380,167,"validates",13)
loop+=r(570,115,148,74,MINT,JADE,10)+txt(644,143,"Tools",17)+txt(644,167,"search / read",13)
loop+=arrow(187,145,300,145)+txt(243,131,"tool call",13)
loop+=arrow(460,145,570,145)+txt(515,131,"execute",13)
loop+=arrow(570,176,460,176)+txt(515,200,"result",13)
loop+=path("M380 189 V237 H114 V189",JADE,sw=3)+arrow(114,212,114,189)+txt(241,257,"result → next round",15,JADE)
loop+=path("M380 237 V290",INK,sw=3)+arrow(380,276,380,301,INK)
loop+=r(244,301,272,67,MINT,JADE,10)+txt(380,327,"Final answer",18)+txt(380,349,"or declared limit",13)
loop+=txt(644,241,"Wiki / Task / Image",12)+txt(644,264,"allowed scopes only",12,JADE)
svg("wiki-chat-agent-loop.svg",760,402,loop,"Reusable controller tool-call loop with declared limits")

# A shared input boundary: independently composed screens converge on one
# native-field implementation, rather than multiplying UI and typing mechanics.
a=coverbase()
for y in (78,148,218):
    a+=r(74,y,140,50,PAPER,INK,7,2)+line(89,y+16,158,y+16,JADE,2.4)+r(90,y+27,108,11,MINT,LINE,3,1)
    a+=path(f"M214 {y+25} H254 V173 H289",JADE,sw=2.4)
a+=r(290,116,129,114,MINT,INK,10,2.5)+r(310,149,89,30,PAPER,JADE,5,2)+line(319,164,379,164,INK,3)+line(385,153,385,175,JADE,2)
a+=arrow(419,173,478,173)+r(480,104,139,137,PAPER,INK,10,2.4)
a+=r(498,126,103,29,MINT,JADE,5,1.6)+line(510,140,585,140,JADE,2.3)
a+=line(502,181,589,181,INK,2)+line(502,196,574,196,INK,2)+check(600,225,.76)
a+=r(457,153,7,40,GOLD,INK,2,1.4)
svg("experience-in-the-pit-of-success.svg",700,350,a,"Three distinct screens share one browser-owned input path with a validation boundary")

# Four levels of response: repair, documentation, defense, shared framework.
def typing_screen(x,y,lag=False):
    screen=ink("M0 0 L112 1 L111 63 L1 64 Z M1 11 L111 11 M12 48 L100 48 L100 57 L12 57 Z M46 64 L46 76 M66 64 L66 76 M36 76 L76 76",1.5,WHITE)
    screen+=ink("M12 19 H82 M12 26 H67 M12 33 H88",1.1)
    screen+=ink("M16 53 H42 M46 49 L46 56",1.4)
    if lag: screen+=ink("M99 42 l4 3 m-1 -9 l5 0 m-10 -3 l3 -5",1.1)
    return group(screen,x,y,.95)
panel("pit-of-success",1,turtle(89,119,.75,"worried",pose="sit")+typing_screen(231,129,True)+scribble_table(209,206,134)+ground(87,211,87),"The chat lags when Turtle types",(169,62),True,221)
panel("pit-of-success",2,turtle(84,124,.74,"neutral",pose="think")+scribble_doc(213,145,.78)+scribble_doc(264,163,.78)+scribble_doc(303,134,.78)+ground(82,212,86),"Turtle documents the recurring problem in several places",(155,57),True,231)
panel("pit-of-success",3,turtle(86,123,.73,"neutral",pose="point")+typing_screen(230,132)+scribble_check(337,139,.94)+ground(84,211,84),"Turtle places a defensive check in one screen",(164,61),False,226)
panel("pit-of-success",4,turtle(83,124,.74,"happy",pose="point")+scribble_node(221,132,.73)+scribble_node(221,189,.73)+scribble_arrow(237,132,274,162)+scribble_arrow(237,189,274,166)+scribble_node(292,164,1.05)+scribble_check(337,186,.75)+ground(82,212,86),"Several screens share one guarded input core",(131,57),True,252)

# Vertical-friendly evidence: before/after layout with explicit per-surface
# commit counts, not an aggregate or a latency measurement.
for lang in ("ko","en"):
    labels={
        "ko": ("기존 입력 처리","공통 입력 코어","작업로그","댓글","다듬기 대화","React 커밋 / 15자 추가","원문 / 브라우저","화면 갱신 / 필요할 때만","전송 / 제출 시"),
        "en": ("Previous input path","Shared input core","Work log","Comment","Refinement chat","React commits / 15 more characters","Draft / browser","UI update / when needed","Submit / read text")
    }[lang]
    b=r(0,0,680,430,PAPER,LINE,12,1.2)
    b+=r(20,18,305,239,LIGHT,LINE,10,1.2)+r(355,18,305,239,MINT,LINE,10,1.2)
    b+=txt(172,48,labels[0],22,RUST)+txt(507,48,labels[1],22,JADE)
    # Old: each keystroke sends updates into the surrounding view.
    b+=r(71,65,203,44,PAPER,INK,5,1.6)+txt(172,93,"input / textarea",20)
    b+=arrow(172,109,172,144,RUST,2.6)+r(55,149,235,80,PAPER,INK,6,1.6)
    b+=txt(172,179,"React state → view",19,RUST)+line(82,192,261,192,RUST,2.1)+line(82,206,226,206,RUST,2.1)
    # New: input remains local, necessary state only goes to UI.
    b+=r(380,65,255,44,PAPER,JADE,5,1.8)+txt(507,93,labels[6],20,JADE)
    b+=arrow(507,109,507,143,JADE,2.6)+r(380,149,255,80,PAPER,JADE,6,1.8)
    b+=txt(507,179,labels[7],18,JADE)+txt(507,208,labels[8],19,INK)
    b+=txt(340,288,labels[5],22,INK)
    for idx,label in enumerate(labels[2:5]):
        x=20+idx*220
        b+=r(x,306,200,102,PAPER,LINE,8,1.5)+txt(x+100,337,label,20,INK)
        b+=txt(x+62,385,"15",29,RUST)+arrow(x+88,374,x+121,374,JADE,2.7)+txt(x+150,385,"0",29,JADE)
    svg(f"pit-of-success-input-boundary-{lang}.svg",680,430,b,"Shared input behavior and measured before-after React commits for work log, comment and refinement fields")

# Year-end reflection: small notes converge on a plan beside a computer.
a=coverbase()
a+=r(66,53,248,242,PAPER,INK,11,2.2)+line(92,94,287,94,JADE,2)
for yy in (115,148,181,214,247):
    a+=r(91,yy,14,14,MINT,JADE,3,1.5)+line(119,yy+7,268-(yy%3)*18,yy+7,INK,2)
a+=monitor(438,89,1.85)+r(421,242,200,47,PAPER,INK,7,2)
a+=line(440,257,601,257,JADE,2)+line(440,274,564,274,INK,2)
a+=arrow(316,173,416,173,JADE,3)+c(365,173,15,GOLD,INK,1.7)
svg("what-i-valued-in-ai-era-2026.svg",700,350,a,"A year of notes turns into a plan for building with AI")
panel("year-end-ai-value",1,turtle(83,119,.74,"worried",pose="think")+scribble_stack(215,170,.85,5)+typing_screen(266,131)+ground(81,208,86),"Turtle worries about keeping up with new tools",(145,57),True,240)
panel("year-end-ai-value",2,turtle(84,123,.74,"neutral",pose="sit")+scribble_doc(226,151,1.1)+scribble_stack(294,174,.75,3)+scribble_table(205,203,140)+ground(81,211,86),"Turtle revisits his engineering notes",(149,57),True,240)
panel("year-end-ai-value",3,turtle(83,123,.74,"happy",pose="point")+sketch_chat_screen(228,125,"loop")+scribble_check(367,143,.75)+ground(81,211,86),"Turtle builds a system and its evaluation loop",(135,57),True,250)
panel("year-end-ai-value",4,turtle(85,123,.74,"happy",pose="think")+scribble_doc(234,149,1.06)+scribble_laptop(300,161,1.04)+scribble_mug(208,186,.62)+ground(83,211,86),"At the end of the year Turtle considers what to build next",(143,57),True,245)

# Decision authority: evidence through one approval gate versus shared access.
a=coverbase()
a+=r(45,50,275,250,PAPER,INK,10,2)+r(380,50,275,250,PAPER,INK,10,2)
a+=pile(67,205,.9,4)+pile(134,205,.9,4)+pile(201,205,.9,4)
for x in (87,154,221): a+=arrow(x,194,181,120,RUST,2)
a+=c(181,91,22,GOLD,INK,2)+check(181,91,.58)
a+=r(473,138,90,68,MINT,INK,6,2)+line(489,157,547,157,JADE,2)+line(489,174,540,174,JADE,2)+line(489,191,550,191,JADE,2)
for x,y in ((433,89),(603,89),(433,258),(603,258)):
    a+=arrow(518,172,x,y,JADE,2)+c(x,y,19,GOLD,INK,1.8)+check(x,y,.57)
a+=arrow(328,175,371,175)
svg("who-gets-to-decide.svg",700,350,a,"Evidence travels up to a single approver, then becomes accessible to several decision-makers")
panel("decision-authority",1,turtle(83,120,.73,"worried",pose="think")+scribble_stack(217,170,.85,5)+scribble_doc(297,158,.95)+ground(80,210,91),"Turtle compares his few selected notes with the tall pile of records",(145,57),True,240)
panel("decision-authority",2,turtle(47,122,.68,"neutral",pose="point")+turtle(268,122,.68,"worried",facing="left",pose="stand")+scribble_table(132,194,121)+scribble_doc(184,145,.80)+ground(42,206,83)+ground(265,206,85),"A manager asks the engineer about the missing evidence",(40,57),False,245)
panel("decision-authority",3,turtle(83,120,.73,"worried",pose="sit")+scribble_table(211,203,139)+scribble_stack(226,177,.78,7)+scribble_doc(300,156,.87)+ground(80,211,87),"Turtle prepares backup plans with a larger stack of paperwork",(145,57),True,240)
panel("decision-authority",4,turtle(83,122,.73,"happy",pose="point")+scribble_laptop(218,149,1.2)+scribble_check(302,163,1.05)+scribble_mug(329,186,.62)+scribble_table(211,203,144)+ground(80,211,88),"Turtle now has data on the desk and can make the decision independently",(145,57),False,240)


# Engineering archive thumbnails: compact, topic-specific topologies.
def archive_node(x,y,w,h,label,fill=MINT):
    return r(x,y,w,h,fill,INK,8,2.2)+txt(x+w/2,y+h/2+5,label,14)
# Reconnection: a replacement gateway hydrates the session from durable metadata.
a=coverbase()+archive_node(85,135,110,76,"Notebook",PAPER)+archive_node(264,79,142,68,"Gateway A",LIGHT)+archive_node(264,200,142,68,"Gateway B")+archive_node(489,136,122,76,"Kernel",GOLD)
a+=arrow(195,154,264,113,RUST,2,dash="5 4")+arrow(195,196,264,234)+arrow(406,234,489,194)+arrow(406,113,489,150,RUST,2,dash="5 4")
a+=r(284,155,102,33,PAPER,INK,5,2)+txt(335,176,"Session",12)+arrow(335,147,335,155)+arrow(335,188,335,200)
svg("archive-gateway.svg",700,350,a,"A replacement gateway reconnects to a surviving kernel using stored session metadata")
# Independent launcher scaling.
a=coverbase()+archive_node(80,139,126,68,"Gateway",PAPER)+archive_node(254,140,111,66,"Queue",GOLD)
a+=arrow(206,173,254,173)
for y in (90,211):
    a+=archive_node(421,y,108,50,"Submitter")+archive_node(558,y,70,50,"Kernel",PAPER)+arrow(365,173,421,y+25)+arrow(529,y+25,558,y+25)
svg("archive-spark.svg",700,350,a,"A queue fans launch work out to separately scalable submitters")
# Attach storage without restarting the running app.
a=coverbase()+archive_node(84,100,150,59,"Sidecar",GOLD)+archive_node(84,211,150,59,"Application",MINT)
a+=r(311,118,122,108,LIGHT,INK,9,2.2)+txt(372,179,"Volume")+archive_node(510,140,103,65,"Storage",PAPER)
a+=arrow(234,130,311,147)+arrow(234,240,311,197)+arrow(433,173,510,173)
svg("archive-volume.svg",700,350,a,"The sidecar manages attachment while the application uses the volume")
# Separate ETL execution units.
a=coverbase()+archive_node(83,133,127,75,"Definition",LIGHT)+archive_node(282,133,127,75,"Orchestrator",GOLD)
a+=arrow(210,170,282,170)
for y,label in ((75,"Extract"),(145,"Transform"),(215,"Load")):
    a+=archive_node(495,y,125,52,label,MINT)+arrow(409,170,495,y+26)
svg("archive-etl.svg",700,350,a,"A shared orchestration definition dispatches independent pipeline capabilities")
# Rotation gate: preparation before a key becomes current.
a=coverbase()+archive_node(85,139,135,70,"New version",LIGHT)+archive_node(275,139,150,70,"Readiness",GOLD)+archive_node(484,139,130,70,"Activate",MINT)+arrow(220,174,275,174)+arrow(425,174,484,174)
for x in (294,350,406):
    a+=c(x,102,14,MINT,INK,2)+check(x,102,.55)+arrow(x,116,x,139)
a+=r(285,236,130,34,PAPER,INK,5,2)+txt(350,258,"Old: decrypt",12)
svg("archive-rotation.svg",700,350,a,"A new key version activates after readiness checks; older versions still decrypt")
# Different proofs reach a shared authorization interface.
a=coverbase()+archive_node(87,92,153,61,"AWS STS",PAPER)+archive_node(87,199,153,61,"GCP OIDC",PAPER)+archive_node(300,139,133,70,"Verify",GOLD)+archive_node(488,139,126,70,"Authorize",MINT)
a+=arrow(240,122,300,157)+arrow(240,229,300,192)+arrow(433,174,488,174)
svg("archive-auth.svg",700,350,a,"Different cloud identity proofs converge at a shared authorization boundary")

# Extended engineering archive: each thumbnail abstracts the design decision,
# not the whole article. Detailed localized diagrams remain in the article.
def archive_box(x,y,w,h,labels,fill=MINT):
    if isinstance(labels,str): labels=[labels]
    return r(x,y,w,h,fill,INK,8,2.2)+''.join(txt(x+w/2,y+h/2+(i-(len(labels)-1)/2)*19+5,t,14) for i,t in enumerate(labels))
def archive_chain(name,labels,desc):
    a=coverbase()
    for i,(label,fill) in enumerate(zip(labels,(PAPER,GOLD,MINT))):
        x=84+218*i
        a+=archive_box(x,133,150,84,label,fill)
        if i<2:a+=arrow(x+150,175,x+218,175)
    svg("archive-"+name+".svg",700,350,a,desc)
def archive_fanout(name,root_label,branch_labels,desc):
    a=coverbase()+archive_box(89,139,156,72,root_label,GOLD)
    for y,label in zip((84,210),branch_labels):
        a+=archive_box(430,y,181,56,label,MINT)+arrow(245,175,430,y+28)
    svg("archive-"+name+".svg",700,350,a,desc)
def archive_merge(name,labels,out,desc):
    a=coverbase()
    for y,label in zip((85,211),labels):
        a+=archive_box(89,y,170,56,label,PAPER)+arrow(259,y+28,442,175)
    a+=archive_box(442,136,166,78,out,GOLD)
    svg("archive-"+name+".svg",700,350,a,desc)
# Jupyter kernel specification and restart.
archive_chain("k8s-kernel",[["Pod","template"],["Kernel","launcher"],["Kernel","Pod"]],"A pod template turns a kernel launch request into a managed Kubernetes pod")
# Independent GPU resource lifetime.
a=coverbase()+archive_box(84,132,143,83,["Notebook","session"],PAPER)+archive_box(281,132,137,83,["Remote","kernel"],MINT)+archive_box(474,103,141,56,"GPU in use",GOLD)+archive_box(474,217,141,56,"GPU free",PAPER)
a+=arrow(227,173,281,173)+arrow(418,173,474,131)+arrow(544,159,544,217,RUST,2,dash="5 4")
svg("archive-gpu.svg",700,350,a,"Remote kernels own allocated resources until the execution environment releases them")
# Deadline and queue.
archive_chain("serverless",[["SLA","requirements"],["Scheduling","policy"],["Execution","capacity"]],"A scheduling policy balances service requirements and execution capacity")
archive_fanout("template",["Pipeline","definition"],[["Template","parameters"],["Independent","YAML"]],"Versioned templates for common jobs, separate definitions for exceptional pipelines")
# GitOps desired state converges into actual state and checks drift.
a=coverbase()+archive_box(83,121,144,78,["Desired","Git"],PAPER)+archive_box(279,121,144,78,"Reconcile",GOLD)+archive_box(475,121,144,78,["Actual","DAGs"],MINT)
a+=arrow(227,160,279,160)+arrow(423,160,475,160)+path("M547 199V249H351V199",RUST,sw=2.5,dash="6 4")+txt(450,267,"Check drift",13)
svg("archive-gitops.svg",700,350,a,"Reconciliation continuously compares desired DAG state with actual deployed state")
archive_fanout("airflow",["DAG","definition"],[["Existing","run"],["New","run"]],"Separate the lifecycle of an existing run from new scheduling after a definition change")
# DQ contracts operate at dataset level.
a=coverbase()+archive_box(82,101,191,70,["Pipeline","execution"],PAPER)+archive_box(82,211,191,70,["Quality","checks"],GOLD)+archive_box(443,140,168,74,"Dataset",MINT)
a+=arrow(273,135,443,162)+arrow(273,246,443,196)+r(322,153,64,49,PAPER,INK,5,1.8)+txt(354,182,"ID",14)
svg("archive-dataset-quality.svg",700,350,a,"Pipeline execution and dataset quality interact through the dataset rather than each other's internals")
archive_merge("data-contract",["Producer","Consumer"],["Data","contract"],"Producers and consumers agree on a data contract")
# trace and lineage distinct paths.
a=coverbase()+r(82,80,536,88,LIGHT,INK,8,2)+r(82,187,536,88,MINT,INK,8,2)
for x in (127,281,437):a+=archive_box(x,98,125,52,"Span",PAPER)
for x in (127,281,437):a+=archive_box(x,205,125,52,"Dataset",PAPER)
for x in (252,406):a+=arrow(x,124,x+29,124)+arrow(x,231,x+29,231)
svg("archive-trace-lineage.svg",700,350,a,"Trace follows one execution; lineage follows relationships between datasets")
# Lock ordering.
a=coverbase()+archive_box(94,91,137,52,"Worker A",PAPER)+archive_box(94,207,137,52,"Worker B",PAPER)+archive_box(299,139,112,72,"PK 1",GOLD)+archive_box(479,139,112,72,"PK 2",MINT)
a+=arrow(231,117,299,166)+arrow(231,233,299,185)+arrow(411,175,479,175)
svg("archive-deadlock.svg",700,350,a,"Both workers acquire row locks using a consistent key order")
# Privacy lifecycle independent verification and response.
archive_chain("privacy-platform",[["Data","inventory"],["Detect &","classify"],["Policy &","review"]],"Privacy work starts from inventory and classification, then supports enforcement and review")
# ID generator components.
a=coverbase()
for i,(label,w,fill) in enumerate([("Time",145,PAPER),("Node",145,GOLD),("Sequence",145,MINT)]):
    x=100+i*180;a+=archive_box(x,126,w,55,label,fill)+arrow(x+w/2,181,350,225)
a+=archive_box(252,225,196,42,"Generated ID",PAPER)
svg("archive-distributed-id.svg",700,350,a,"Local time, node identity and sequence combine into a distributed identifier")
# intermediary routing abstract.
archive_chain("kms-intermediary",[["Application","SDK"],["Service","boundary"],["Cloud","KMS"]],"The service boundary centralizes provider-facing KMS calls")
archive_fanout("distributed-db",["Database","choice"],[["Consistency","requirement"],["Regional","availability"]],"Database choice balances consistency requirements and regional availability")
# logs batching.
a=coverbase()
for y in (91,144,197):
    a+=archive_box(91,y,128,42,"Log events",PAPER)+arrow(219,y+21,311,170)
a+=archive_box(311,131,128,78,"Batch",GOLD)+arrow(439,170,509,170)+archive_box(509,131,102,78,["Query","files"],MINT)
svg("archive-audit-log.svg",700,350,a,"Batching and organizing audit events affects storage and query behavior")
archive_chain("gcp-workload-identity",[["Kubernetes","identity"],["Federated","identity"],["Cloud IAM","policy"]],"A workload identity bridges Kubernetes and cloud authorization without a long-lived key")


# An engineer connects the architecture to its implementation.
a=coverbase(LIGHT)+r(82,84,230,183,MINT,INK,8,2.4)+r(386,84,230,183,PAPER,INK,8,2.4)
for x,y in [(125,118),(234,118),(178,206)]:
    a+=r(x,y,45,30,PAPER,INK,4,2)
a+=path("M170 133H234M147 148L193 206M256 148L193 206",JADE,sw=2.8)
a+=c(350,175,21,GOLD,INK,2.2)+arrow(312,175,329,175)+arrow(371,175,386,175)
a+=path("M415 118H505M415 142H574M435 166H540M435 190H568M415 214H487",JADE,sw=3.2)
svg("why-i-took-the-project.svg",700,350,a,"A whole-system design is connected to the details of its implementation")
panel("taking-the-project",1,turtle(75,121,.75,"happy",pose="think")+scribble_stack(233,175,.85,4)+scribble_doc(297,154,1.04)+ground(72,211,91),"Turtle sees an opportunity in the assignment",(140,60),True,245)
panel("taking-the-project",2,turtle(79,121,.75,"worried",pose="think")+scribble_node(228,161,.9)+scribble_node(339,161,.9)+ink("M241 161L277 161M289 161L326 161 M277 151L289 171M289 151L277 171",2)+ground(76,211,91),"Turtle notices a possible gap in the architecture",(142,60),True,245)
panel("taking-the-project",3,turtle(80,121,.75,"happy",pose="point")+scribble_doc(213,143,.95)+scribble_node(277,153,.68)+scribble_node(277,181,.68)+ink("M277 162V172",1.3)+scribble_laptop(303,166,.8)+scribble_table(200,210,155)+ground(76,211,91),"Turtle considers design and implementation together",(136,60),True,250)
panel("taking-the-project",4,turtle(80,121,.75,"neutral",pose="sit")+scribble_stack(213,179,.77,5)+scribble_laptop(280,156,1.1)+scribble_mug(340,184,.65)+scribble_table(205,211,151)+ground(76,211,91),"Turtle returns to learning with experience under his belt",(142,60),True,245)
