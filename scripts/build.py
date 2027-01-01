#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a portable, offline-capable bilingual static site under docs/."""
from pathlib import Path
from html import escape
import json, shutil, posixpath, re

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"docs"
A=sorted(json.loads((ROOT/"content/articles.json").read_text(encoding="utf-8")),key=lambda a:(a["date"],a["slug"]),reverse=True)
LANGS=("ko","en")

TRANSLATIONS={
"ko":{"brand":"Evan’s blog","tag":"EVAN PARK · DEV NOTES","siteTitle":"코드 짜고, 팀 꾸리고, 삽질한 기록.","lead":"현업에서 배운 것, 사이드 프로젝트에서 직접 만들어 본 것. 잘된 일도, 잘 안 풀린 일도 기록합니다.","eyebrow":"DEV / TEAM / SIDE PROJECTS","home":"글 목록","design":"디자인 시스템","explainer":"설명문","essay":"에세이","heading":"최근 글","selected":"POSTS","read":"글 읽기","notes":"요즘 하는 것: LLM Wiki","notesBody":"Agent와 Workflow를 다시 손보고 있습니다. 어느 쪽이 실제로 나아졌는지 숫자가 나오면 정리해 볼 생각입니다.","coming":"WORK IN PROGRESS","toc":"목차","back":"글 목록으로","diagram":"Mermaid · 흐름","infographic":"한눈에 보기","diagramCode":"Mermaid 원본 보기","comic":"거북이 · 네 컷","related":"함께 읽으면 좋은 글","by":"박은수 (Evan Park)","footer":"개발하고 일하면서 배운 것들.","skip":"본문으로 이동","categories":{"experiments":"실험","architecture":"아키텍처","leadership":"리더십","career":"커리어"},"designTitle":"디자인 시스템","designIntro":"글에 따라 도식이나 만화를 붙입니다. 읽기 편하게, 그림은 최대한 간단하게.","palette":"색감","typography":"타이포그래피","typographyText":"제목은 눈에 잘 들어오게, 본문은 오래 읽어도 편하게. 한글과 영문은 같은 크기 기준을 씁니다.","characters":"반복 등장하는 캐릭터","charNames":"거북이 — 큰 둥근 머리, 작게 의인화한 몸과 등껍질, 흑백 외곽선","charText":"작은 흑백 거북이. 선과 여백은 편하게, 장면은 구체적으로. 만화만 읽어도 알 수 있게 나레이션과 말풍선을 씁니다.","visuals":"설명문의 시각 언어","visualText":"흐름은 Mermaid로, 관찰과 변화는 비교하거나 연결합니다. 본문을 읽은 뒤 그림이 이해를 돕지 않으면 빼는 편이 낫습니다.","comics":"에세이의 시각 언어","comicsText":"블로그 일러스트와 달리 만화는 흑백 펜화로 그립니다. 작고 일상적인 장면 네 개에 짧은 손글씨나 말풍선만 더합니다.","designBadge":"LOCAL DESIGN REVIEW"},
"en":{"brand":"Evan’s blog","tag":"EVAN PARK · DEV NOTES","siteTitle":"Writing code, building teams, learning the hard way.","lead":"Notes from work and side projects. Some things worked; some took a few tries.","eyebrow":"DEV / TEAM / SIDE PROJECTS","home":"Writing","design":"Design system","explainer":"Explainer","essay":"Essay","heading":"Recent posts","selected":"POSTS","read":"Read article","notes":"Currently tinkering with LLM Wiki","notesBody":"I’m reworking the agents and workflows. I’ll write up what actually improved once I have the numbers.","coming":"WORK IN PROGRESS","toc":"On this page","back":"All writing","diagram":"Mermaid · flow","infographic":"At a glance","diagramCode":"View Mermaid source","comic":"Turtle · four panels","related":"Related reading","by":"Evan Park","footer":"Things I’ve learned from writing code and doing the work.","skip":"Skip to content","categories":{"experiments":"Experiments","architecture":"Architecture","leadership":"Leadership","career":"Career"},"designTitle":"Design system","designIntro":"Some posts need diagrams. Others read better with a little comic. Keep it simple and easy to read.","palette":"Color palette","typography":"Typography","typographyText":"Headlines should be easy to spot, and body text easy to read. Use the same hierarchy in Korean and English.","characters":"One recurring character","charNames":"Turtle — original upright storybook silhouette, big round head, visible shell and monochrome ink","charText":"A small black-and-white turtle, irregular pen lines and room to breathe. Narration and speech bubbles tell an understandable standalone story.","visuals":"Visual language for explainers","visualText":"Use Mermaid for the flow, and connect or compare actual observations and changes. If a visual doesn't improve understanding after reading, leave it out.","comics":"Visual language for essays","comicsText":"Editorial covers keep the blog palette. The four-panel comics use black pen, little everyday scenes, handwritten captions, and the occasional thought bubble.","designBadge":"LOCAL DESIGN REVIEW"}
}
def e(obj):return escape(str(obj),quote=True)
def route(lang, page="home", slug=None):
    prefix="" if lang=="ko" else "en/"
    return prefix+("" if page=="home" else "design/" if page=="design" else f"posts/{slug}/")+"index.html"
def relative(current, target):
    return posixpath.relpath(target,start=posixpath.dirname(current) or ".")
def url(current, lang, page="home", slug=None):
    return relative(current,route(lang,page,slug))
def asset(current,name):
    return relative(current,"assets/"+name)
def write(current, html):
    p=OUT/current;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(html,encoding="utf-8")
def langbar(current,lang,page,slug):
    return '<div class="lang" aria-label="Language">'+''.join(f'<a href="{e(url(current,l,page,slug))}" lang="{l}" hreflang="{l}"'+(' aria-current="true"' if l==lang else '')+'>'+('KO' if l=='ko' else 'EN')+'</a>' for l in LANGS)+'</div>'
def layout(current,lang,page,body,title,summary="",slug=None,mermaid=False):
    t=TRANSLATIONS[lang]
    alternate=''.join(f'<link rel="alternate" hreflang="{l}" href="{e(url(current,l,page,slug))}">\n' for l in LANGS)
    scripts=(f'<script defer src="{asset(current,"vendor/mermaid.min.js")}"></script>\n<script defer src="{asset(current,"diagram.js")}"></script>' if mermaid else '')
    if page=="home":scripts+=f'<script defer src="{asset(current,"index.js")}"></script>'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | {e(t["brand"])}</title>
<meta name="description" content="{e(summary)}"><meta name="theme-color" content="#f9f7f1">
<link rel="icon" href="{asset(current,"favicon.svg")}" type="image/svg+xml">
<link rel="stylesheet" href="{asset(current,"style.css")}">
{alternate}{scripts}
</head>
<body>
<a class="skip-link" href="#main">{e(t["skip"])}</a>
<header class="site-head">
<nav class="site-nav wrap" aria-label="Main">
<a class="brand" href="{url(current,lang)}"><span class="brand-mark" aria-hidden="true">E.</span><span>{e(t["brand"])}<small>{e(t["tag"])}</small></span></a>
<ul><li><a href="{url(current,lang)}">{e(t["home"])}</a></li><li><a href="{url(current,lang,"design")}">{e(t["design"])}</a></li></ul>
{langbar(current,lang,page,slug)}
</nav>
</header>
{body}
<footer><div class="wrap footer-row"><div>{e(t["by"])}</div><div>{e(t["footer"])}</div></div></footer>
</body></html>
'''
def image(current,name,alt,loading="lazy"):
    return f'<img src="{e(asset(current,"art/"+name))}" alt="{e(alt)}" loading="{loading}">'
def kind(article, lang):
    return TRANSLATIONS[lang][article["kind"]]
def date_label(article,lang):
    if article.get("dateKind")=="historical":
        return "설계 시기" if lang=="ko" else "Design period"
    if article.get("dateKind")=="conversation":
        return "대화 기록" if lang=="ko" else "Conversation"
    return "작성일" if lang=="ko" else "Written"
def meta(article,lang):
    historical=article.get("dateKind")=="historical"
    shown_date=article["date"][:4] if historical else article["date"]
    c=TRANSLATIONS[lang]["categories"][article["category"]]
    return f'<div class="meta"><span class="kind {article["kind"]}">{e(kind(article,lang))}</span><span>·</span><span>{e(c)}</span><span>·</span><span class="record-date">{date_label(article,lang)} <time datetime="{e(shown_date)}">{e(shown_date)}</time></span></div>'
def card(current,article,lang):
    t=TRANSLATIONS[lang]; d=article[lang]; href=url(current,lang,"article",article["slug"])
    search=" ".join([d["title"],d["summary"],t["categories"][article["category"]],kind(article,lang),article["date"]])
    return f'<article class="post-card" data-category="{article["category"]}" data-kind="{article["kind"]}" data-archive="{str(article.get("dateKind")=="historical").lower()}" data-search="{e(search)}"><a class="cover-link" href="{href}" aria-hidden="true" tabindex="-1">{image(current,article["cover"],"")}</a><div class="card-body">{meta(article,lang)}<h3><a href="{href}">{e(d["title"])}</a></h3><p>{e(d["summary"])}</p><a class="card-more" href="{href}" aria-label="{e(t["read"]+": "+d["title"])}">{e(t["read"])} ↗</a></div></article>'
def info(current,lang,d):
    t=TRANSLATIONS[lang]
    heads="".join(f'<th scope="col">{e(h)}</th>' for h in d["columns"])
    rows="".join("<tr>"+"".join(f'<td data-label="{e(h)}">{e(cell)}</td>' for h,cell in zip(d["columns"],row))+"</tr>" for row in d["rows"])
    return f'<figure class="visual"><div class="visual-head"><h3>{e(d["heading"])}</h3><span class="badge">{e(t["infographic"])}</span></div><div class="info-compare"><table aria-label="{e(d["heading"])}"><thead><tr>{heads}</tr></thead><tbody>{rows}</tbody></table></div><figcaption>{e(d["caption"])}</figcaption></figure>'
def declaration_architecture(current,lang,d):
    return f'<figure class="visual declaration-architecture"><div class="visual-head"><h3>{e(d["heading"])}</h3></div><div class="module-diagrams"><div><a href="{asset(current,"art/"+d["before_asset"])}">{image(current,d["before_asset"],d["before_label"])}</a></div><div><a href="{asset(current,"art/"+d["after_asset"])}">{image(current,d["after_asset"],d["after_label"])}</a></div></div><figcaption>{e(d["caption"])}</figcaption></figure>'
def benchmark_table(current,lang,d):
    heads="".join(f'<th scope="col">{e(h)}</th>' for h in d["columns"])
    rows="".join("<tr>"+f'<th scope="row">{e(row[0])}</th>'+"".join(f'<td>{e(cell)}</td>' for cell in row[1:])+"</tr>" for row in d["rows"])
    return f'<figure class="visual benchmark"><div class="visual-head"><h3>{e(d["heading"])}</h3></div><table aria-label="{e(d["heading"])}"><thead><tr>{heads}</tr></thead><tbody>{rows}</tbody></table><figcaption>{e(d["caption"])}</figcaption></figure>'
def benchmark_matrix(lang,table,version):
    # Derived from the same canonical product-score / native elapsed data as the detailed table.
    ko=lang=="ko"
    labels={"title":f"V{version} · 한눈에 비교" if ko else f"V{version} · comparison at a glance",
            "quality":"품질 / 100점" if ko else "Quality / 100",
            "time":"응답 시간 / 초" if ko else "Response time / s",
            "failed":"실패" if ko else "Failed",
            "caption":"시간 막대는 40초에서 끊고 실제 시간을 표시했다. 점선은 10초 목표. 입력 거부·필수 조건 실패는 응답 성공으로 계산하지 않는다." if ko else "Time bars stop at 40 s; labels show actual time. Dashed line: 10 s target. Input rejection and critical failure are not successful responses.",
            "mean":"평균" if ko else "Mean"}
    def parse(cell):
        match=re.match(r"([0-9.]+)(?:점)? · ([0-9.]+)",cell)
        if not match:raise ValueError(f"Invalid benchmark cell: {cell}")
        return float(match.group(1)),float(match.group(2)),"(" in cell
    def series(cell,kind,profile):
        score,seconds,failed=parse(cell)
        value=score if kind=="quality" else seconds
        width=min(100,value if kind=="quality" else value/40*100)
        over=kind=="time" and value>40
        success=kind=="time" and seconds<=10 and not failed
        style=profile+(" failed" if failed else "")+(" target-met" if success else "")+(" over" if over else "")
        display=(str(int(score)) if score.is_integer() else f"{score:.2f}") if kind=="quality" else f"{seconds:.2f}"
        if failed and kind=="time":display=labels["failed"]
        return f'<div class="matrix-series {style}" title="{e(cell)}"><span class="matrix-track"><i style="width:{width if not(failed and kind=="time") else 0:.2f}%"></i></span><span class="matrix-value">{e(display)}{" ↑" if over else ""}</span></div>'
    rows=[]
    for name,default,optimized in table["rows"]:
        is_mean=name==labels["mean"]
        rows.append(f'<div class="matrix-row{" matrix-mean" if is_mean else ""}"><span class="matrix-feature">{e(name)}</span><div class="matrix-metric quality">{series(default,"quality","default")}{series(optimized,"quality","optimized")}</div><div class="matrix-metric elapsed">{series(default,"time","default")}{series(optimized,"time","optimized")}</div></div>')
    return f'<figure class="visual benchmark-matrix"><div class="visual-head"><h3>{e(labels["title"])}</h3></div><div class="matrix-legend"><span><i class="default"></i>Default</span><span><i class="optimized"></i>Optimized</span><span>✓ ≤10s</span><span>↑ &gt;40s</span></div><div class="matrix-chart"><div class="matrix-head"><span></span><span>{e(labels["quality"])}</span><span>{e(labels["time"])}</span></div>{"".join(rows)}</div><figcaption>{e(labels["caption"])}</figcaption></figure>'
def diagram(current,lang,d):
    t=TRANSLATIONS[lang]
    return f'<figure class="visual"><div class="visual-head"><h3>{e(d["heading"])}</h3><span class="badge">{e(t["diagram"])}</span></div><div class="mermaid-wrap"><pre class="mermaid">{e(d["code"])}</pre></div><details class="diagram-code"><summary>{e(t["diagramCode"])}</summary><pre>{e(d["code"])}</pre></details><figcaption>{e(d["caption"])}</figcaption></figure>'
def comic(current,article,lang):
    t=TRANSLATIONS[lang]; d=article[lang]
    panels=''.join(f'<figure class="panel">{image(current,article["comic"]+"-"+str(i+1)+"-"+lang+".svg",d["comicNarration"][i]+" “"+d["comicDialogue"][i]+"”")}<figcaption><span class="panel-number">0{i+1}</span><span>{e(caption)}</span></figcaption></figure>' for i,caption in enumerate(d["comicCaptions"]))
    return f'<aside class="comic" aria-label="{e(t["comic"])}"><p class="eyebrow">COMIC STRIP</p><h3>{e(t["comic"])}</h3><p class="comic-intro">{e(d["comicIntro"])}</p><div class="comic-grid">{panels}</div></aside>'
def render_home(lang):
    current=route(lang); t=TRANSLATIONS[lang]
    cards="".join(card(current,a,lang) for a in A)
    qlabel="글 검색" if lang=="ko" else "Search posts"
    allcat="모든 주제" if lang=="ko" else "All topics"
    allkind="모든 형식" if lang=="ko" else "All formats"
    no_results="검색 결과가 없습니다. 조건을 바꿔 보세요." if lang=="ko" else "No matching posts. Try changing your filters."
    categories="".join(f'<option value="{e(k)}">{e(v)}</option>' for k,v in t["categories"].items())
    archive_count=sum(a.get("dateKind")=="historical" for a in A)
    archive_label=("기술 아카이브" if lang=="ko" else "Engineering archive")+f" ({archive_count})"
    categories+=f'<option value="archive">{e(archive_label)}</option>'
    filters=f'<form class="post-filters" role="search" aria-label="{qlabel}" hidden><label class="search-wrap">{qlabel}<input id="post-search" type="search" placeholder="{qlabel}" autocomplete="off"></label><label><span>{allcat}</span><select id="post-category"><option value="">{allcat}</option>{categories}</select></label><label><span>{allkind}</span><select id="post-kind"><option value="">{allkind}</option><option value="essay">{t["essay"]}</option><option value="explainer">{t["explainer"]}</option></select></label></form><p class="no-results" hidden>{no_results}</p>'
    body=f'''<main id="main" class="wrap">
<section class="hero"><div><p class="eyebrow">{e(t["eyebrow"])}</p><h1>{e(t["siteTitle"])}</h1><p class="lead">{e(t["lead"])}</p><p class="byline">{e(t["tag"])}</p></div>
<div class="hero-art"><span class="label">A FEW NOTES</span>{image(current,"hero.svg","Connected decision notebook","eager")}</div></section>
<div class="leadin"><h2>{e(t["heading"])}</h2><span id="post-count" aria-live="polite" data-total="{len(A)}">{len(A)} {e(t["selected"])}</span></div>{filters}
<section class="grid" aria-label="{e(t["heading"])}">{cards}</section>
<aside class="section-note"><div><h3>{e(t["notes"])}</h3><p>{e(t["notesBody"])}</p></div><span class="badge">{e(t["coming"])}</span></aside>
</main>'''
    write(current,layout(current,lang,"home",body,t["siteTitle"],t["lead"]))
def render_article(article,lang):
    current=route(lang,"article",article["slug"]); t=TRANSLATIONS[lang]; d=article[lang]
    toc=''.join(f'<a href="#s{i+1}">0{i+1} · {e(section["title"])}</a>' for i,section in enumerate(d["sections"]))
    sections=[]
    for i,section in enumerate(d["sections"]):
        s=f'<section id="s{i+1}"><h2>{e(section["title"])}</h2>'+''.join(f'<p>{e(p)}</p>' for p in section["paragraphs"])
        if section.get("entries"):
            s+=''.join(f'<p><strong>{e(entry["title"])}</strong><br>{e(entry["text"])}</p>' for entry in section["entries"])
        if section.get("bullets"):s+='<ul>'+''.join('<li>'+e(b)+'</li>' for b in section["bullets"])+'</ul>'
        if section.get("contractExample") and d.get("architecture"):s+=declaration_architecture(current,lang,d["architecture"])
        for example in (section.get("contractExample"),section.get("codeExample"),section.get("profileExample")):
            if not example:continue
            s+=f'<figure class="visual code-example"><div class="visual-head"><h3>{e(example["heading"])}</h3><span class="badge">{e(example["language"].upper())}</span></div><pre><code class="language-{e(example["language"])}">{e(example["code"])}</code></pre><figcaption>{e(example["caption"])}</figcaption></figure>'
        if section.get("diagram"):
            s+=diagram(current,lang,section["diagram"])
        if section.get("illustration"):
            v=section["illustration"]
            s+=f'<figure class="visual"><div class="visual-head"><h3>{e(v["heading"])}</h3></div>{image(current,v["asset"],v["heading"])}<figcaption>{e(v["caption"])}</figcaption></figure>'
        s+='</section>'
        sections.append(s)
        if article["kind"]=="explainer":
            if d.get("benchmarkTables"):
                if (d.get("architecture") and section.get("codeExample")) or (not d.get("architecture") and i==len(d["sections"])-3):sections.extend(([declaration_architecture(current,lang,d["architecture"])] if d.get("architecture") and not section.get("contractExample") else [] if d.get("architecture") else [info(current,lang,d["info"])])+[diagram(current,lang,d["diagram"])])
                if i==len(d["sections"])-2:
                    for version,table in enumerate(d["benchmarkTables"],1):sections.extend([benchmark_matrix(lang,table,version),benchmark_table(current,lang,table)])
            elif i==len(d["sections"])-2:sections.extend([info(current,lang,d["info"]),diagram(current,lang,d["diagram"])])
        if i==0 and "comic" in article: sections.append(comic(current,article,lang))
    related=[a for a in A if a["slug"]!=article["slug"]]
    selected=article.get("relatedSlugs",[])
    related=sorted(related,key=lambda a:(a["slug"] not in selected,selected.index(a["slug"]) if a["slug"] in selected else len(selected),a["category"]!=article["category"],a["kind"]!=article["kind"]))[:2]
    links=''.join(f'<li><a href="{url(current,lang,"article",a["slug"])}">{e(a[lang]["title"])}</a></li>' for a in related)
    source=(f'<p class="article-source"><a href="{e(d["sourceLink"])}" rel="noopener noreferrer">CNCF Korea ADR Guide ↗</a></p>' if d.get("sourceLink") else "")
    if d.get("sourceLinks"):
        source += '<ul class="article-source">'+''.join(f'<li><a href="{e(ref["url"])}" rel="noopener noreferrer">{e(ref["label"])} ↗</a></li>' for ref in d["sourceLinks"])+'</ul>'
    cover=(f'<figure class="cover">{image(current,article["cover"],d["alt"],"eager")}<figcaption>{e(d["caption"])}</figcaption></figure>' if article["kind"]=="essay" else "")
    body=f'''<main id="main" class="wrap article">
<a class="breadcrumb" href="{url(current,lang)}">← {e(t["back"])}</a>
<article>
<header class="article-head">{meta(article,lang)}<h1>{e(d["title"])}</h1><p class="dek">{e(d["summary"])}</p><p class="article-byline">{e(t["by"])}</p></header>
{cover}
<nav class="toc" aria-label="{e(t["toc"])}"><span class="toc-title">{e(t["toc"])}</span>{toc}</nav>
<div class="prose">{''.join(sections)}<blockquote>{e(d["quote"])}</blockquote>
{source}</div>
</article>
<aside class="related"><h3>{e(t["related"])}</h3><ul>{links}</ul></aside>
</main>'''
    write(current,layout(current,lang,"article",body,d["title"],d["summary"],article["slug"],mermaid=article["kind"]=="explainer"))
def render_design(lang):
    current=route(lang,"design");t=TRANSLATIONS[lang]
    colors=[("Paper","#f9f7f1"),("Ink","#18362f"),("Jade","#176f60"),("Mint","#dcebe0"),("Gold","#e6b75a")]
    swatches=''.join(f'<div class="swatch"><i style="background:{color}"></i><span>{label}<br>{color.upper()}</span></div>' for label,color in colors)
    wiki=next(a for a in A if a["slug"]=="llm-wiki-experiments"); sdd=next(a for a in A if a["slug"]=="sdd-without-bottlenecks"); mcp=next(a for a in A if a["slug"]=="mcp-agent-design")
    body=f'''<main id="main" class="wrap design">
<p class="eyebrow">{t["designBadge"]}</p><h1>{e(t["designTitle"])}</h1><p class="lead">{e(t["designIntro"])}</p>
<section><h2>01 / {e(t["palette"])}</h2><div class="swatches">{swatches}</div></section>
<section><h2>02 / {e(t["typography"])}</h2><p>{e(t["typographyText"])}</p>
<div class="section-note"><div><p class="eyebrow">H1 · Editorial headline</p><p class="type-sample">{e(t["siteTitle"])}</p><p>{e(t["lead"])}</p></div></div></section>
<section><h2>03 / {e(t["characters"])}</h2><img class="char-sheet" src="{asset(current,"art/characters.svg")}" alt="{e(t["charNames"])}">
<p><strong>{e(t["charNames"])}</strong></p><p>{e(t["charText"])}</p></section>
<section><h2>04 / {e(t["visuals"])}</h2><p>{e(t["visualText"])}</p>{info(current,lang,mcp[lang]["info"])}{diagram(current,lang,mcp[lang]["diagram"])}</section>
<section><h2>05 / {e(t["comics"])}</h2><p>{e(t["comicsText"])}</p><figure class="cover">{image(current,sdd["cover"],sdd[lang]["alt"])}<figcaption>{e(sdd[lang]["caption"])}</figcaption></figure>{comic(current,sdd,lang)}</section>
<section><h2>06 / Article cards</h2><div class="grid">{card(current,wiki,lang)}{card(current,sdd,lang)}</div></section>
</main>'''
    write(current,layout(current,lang,"design",body,t["designTitle"],t["designIntro"],mermaid=True))
def main():
    OUT.mkdir(exist_ok=True)
    shutil.copytree(ROOT/"assets",OUT/"assets",dirs_exist_ok=True)
    (OUT/".nojekyll").touch()
    for lang in LANGS:
        render_home(lang);render_design(lang)
        for article in A:render_article(article,lang)
    print(f"Built {len(A)*2+4} bilingual pages with {len(A)*2} articles in {OUT}")
if __name__=="__main__":main()
