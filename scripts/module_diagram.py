"""Original bilingual vector diagram of the LLM Wiki feature/module boundary."""
from pathlib import Path
from html import escape
OUT=Path(__file__).resolve().parents[1]/"assets/art"
INK="#18362f"; JADE="#176f60"; PAPER="#f9f7f1"; MINT="#dcebe0"; GOLD="#e6b75a"; WHITE="#fffefa"; LINE="#8caaa1"
W,H=560,640
def rect(x,y,w,h,fill=WHITE,stroke=INK,rx=6,dash=False):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"'+(' stroke-dasharray="6 5"' if dash else '')+'/>'
def text(x,y,s,size=17,bold=False,anchor="middle",color=INK):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{color}">{escape(s)}</text>'
def box(x,y,w,h,title,lines=(),fill=WHITE,stroke=INK,divider=False):
    a=rect(x,y,w,h,fill,stroke)
    a+=text(x+w/2,y+28,title,18,True)
    if divider:a+=f'<path d="M{x} {y+38}H{x+w}" stroke="{stroke}" stroke-width="1.2"/>'
    for i,line in enumerate(lines):a+=text(x+w/2,y+(58 if divider else 51)+i*22,line,15)
    return a
def arrow(d,dash=False):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" marker-end="url(#arrow)"'+(' stroke-dasharray="5 4"' if dash else '')+'/>'
def make(name,body,title):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" lang="{name[-2:]}"><title>{escape(title)}</title><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{INK}"/></marker></defs><style>text{{font-family:system-ui,-apple-system,"Noto Sans KR","Apple SD Gothic Neo",sans-serif}}</style><rect width="{W}" height="{H}" rx="12" fill="{PAPER}"/>{body}</svg>'
    (OUT/(name+".svg")).write_text(svg+"\n")
for lang in ("ko","en"):
    k=lang=="ko"; T=lambda a,b:a if k else b
    old=T("이전: 수정할 때마다 빌드","BEFORE: build for every change")
    body=text(20,35,old,24,True,"start")
    body+=text(20,59,T("작은 개선 범위, 긴 테스트 루프","Narrow changes, long test loop"),16,False,"start")
    body+=box(115,82,330,62,T("앱을 통한 기능 실행·테스트","App execution and testing"),fill=MINT)
    body+=arrow("M280 144V200H154V210")+arrow("M280 200H406V210")
    body+=rect(22,170,516,257,"none",LINE,9,True)+text(36,194,T("네이티브 구현","Native implementation"),14,True,"start",JADE)
    body+=box(38,210,232,153,T("보고서 서비스","Report service"),[T("프롬프트 내장","Embedded prompt"),T("호출 순서·분기","Call order & branches"),T("응답 처리","Response handling")],divider=True)
    body+=box(290,210,232,153,T("다듬기 서비스","Refinement service"),[T("프롬프트 내장","Embedded prompt"),T("호출 순서·분기","Call order & branches"),T("응답 처리","Response handling")],divider=True)
    body+=arrow("M155 363V390H254V455")+arrow("M405 363V390H306V455")
    body+=box(124,455,312,69,"LLM",fill=MINT)
    body+=rect(23,548,514,66,"#f5e7c9",GOLD,7)+text(280,576,T("코드 수정 → 빌드 → 앱에서 확인","Edit code → build → check in app"),18,True)
    body+=text(280,599,T("기능 하나씩 반복","Repeat one feature at a time"),15)
    make("agent-module-before-"+lang,body,old)
    new=T("이후: 모듈별 독립 평가","AFTER: test modules independently")
    body=text(20,35,new,24,True,"start")
    body+=text(20,59,T("넓은 개선 범위, 짧은 테스트 루프","Wider changes, shorter test loop"),16,False,"start")
    body+=box(30,82,230,62,T("앱","App"),fill=MINT)
    body+=box(300,82,230,62,T("평가기 · 고정 입력","Evaluator · fixture"),fill="#f5e7c9",stroke=GOLD)
    body+=arrow("M145 144V159H217V192")+arrow("M415 144V159H343V192")
    body+=rect(20,166,520,344,"none",LINE,9,True)+text(30,185,T("기능 경계","Feature boundary"),13,True,"start",JADE)
    body+=box(120,192,320,80,T("기능 모듈","Feature module"),["operation-contracts.yaml"],fill=MINT,divider=True)
    body+=arrow("M190 272V301H172V320")+arrow("M370 272V320")
    body+=box(34,320,276,92,"AgentController",[T("공통 런타임 · 프로파일 선택","Shared runtime · route selection")],fill=WHITE,divider=True)
    body+=box(334,320,192,92,T("네이티브 처리","Native handling"),[T("검증·조립·저장","Validate & assemble"),T("","Save")],fill=WHITE,divider=True)
    body+=arrow("M310 365H334")
    body+=rect(34,434,125,60,"#f5e7c9",GOLD)+text(96,459,"Import .conf",15,True)+text(96,480,T("설정","Settings"),14)
    body+=rect(177,434,133,60,"#f5e7c9",GOLD)+text(243,459,T("프로파일 목록","Profile registry"),14,True)+text(243,480,T("기능 → Agent","Feature → Agent"),14)
    body+=arrow("M159 464H177")+arrow("M243 434V412",True)
    body+=rect(334,434,192,60,MINT,JADE)+text(430,459,T("계약에 맞는 결과","Typed result"),16,True)+text(430,480,T("평가기에서 검사","Evaluator checks"),15)
    body+=arrow("M430 412V434")+arrow("M526 465H550V113H530",True)
    body+=arrow("M34 365H8V526H88V544")
    body+=box(40,544,320,79,"AgentDefinition / Workflow",["AGENT.md · agent.yaml · depends_on"],fill=MINT,divider=True)
    body+=box(390,544,140,79,"LLM",fill=WHITE)
    body+=arrow("M360 583H390")
    make("agent-module-after-"+lang,body,new)
