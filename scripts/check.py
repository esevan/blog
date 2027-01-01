#!/usr/bin/env python3
"""Validate route parity, local resources, SVG assets, and visual conventions."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import json, re
from datetime import date
import xml.etree.ElementTree as ET

root=Path(__file__).resolve().parents[1]
docs=root/"docs"
articles=json.loads((root/"content/articles.json").read_text(encoding="utf-8"))
errors=[]
class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.refs=[];self.ids=set();self.lang=None;self.h1=0;self.alts={};self.images=[];self.dates=[]
    def handle_starttag(self,tag,attributes):
        a=dict(attributes)
        if tag=="html":self.lang=a.get("lang")
        if tag=="h1":self.h1+=1
        if tag=="time":self.dates.append(a.get("datetime"))
        if "id" in a:
            if a["id"] in self.ids:errors.append(f"duplicate id: {a['id']}")
            self.ids.add(a["id"])
        if tag=="img":
            self.images.append(a.get("src"))
            if "alt" not in a:errors.append("image missing alt")
        for key in ("href","src"):
            if key in a:
                self.refs.append(a[key])
        if tag=="link" and a.get("rel")=="alternate":
            self.alts[a.get("hreflang")]=a.get("href")

pages={}
for p in docs.rglob("index.html"):
    parsed=Page()
    html=p.read_text(encoding="utf-8")
    parsed.feed(html)
    if re.search(r"기록의 범위|Scope of the record|실제 자료의 내용과 전달 대상은 이 글에서 생략|추가 예시는 가상이며|Draft adaptation|초안 정리|통제 실험이나 정확도 측정 결과는 아님",html):errors.append(f"{p}: editorial meta-commentary found")
    pages[p.resolve()]=parsed
    if parsed.lang not in ("ko","en"):errors.append(f"{p}: missing lang")
    if parsed.h1!=1 and "/design/" not in str(p):errors.append(f"{p}: h1 count {parsed.h1}")
    if set(parsed.alts)!={"ko","en"}:errors.append(f"{p}: alternate locales incomplete")
    if re.search(r"/Users/[^/\s]+/|[\w.+-]+@[\w.-]+\.[a-z]{2,}|BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{16,}", html, re.I):
        errors.append(f"{p}: possible private metadata")
for p, parsed in pages.items():
    for ref in parsed.refs:
        u=urlparse(ref)
        if u.scheme or u.netloc:
            if ref not in {
                "https://www.cncf.co.kr/blog/adr-guide/",
                "https://www.alibabacloud.com/help/en/dns/icp-and-dns",
                "https://www.alibabacloud.com/help/en/icp-filing/basic-icp-service/user-guide/icp-filing-application-overview",
                "https://airflow.apache.org/docs/apache-airflow/2.10.5/best-practices.html",
                "https://airflow.apache.org/docs/apache-airflow/2.10.5/howto/dynamic-dag-generation.html",
                "https://airflow.apache.org/docs/apache-airflow/3.0.6/administration-and-deployment/dag-bundles.html",
                "https://airflow.apache.org/docs/apache-airflow/3.0.6/release_notes.html",
                "https://aws.amazon.com/athena/pricing/",
                "https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/",
                "https://bitol-io.github.io/open-data-contract-standard/v3.0.2/",
                "https://cloud.google.com/kubernetes-engine/docs/concepts/workload-identity",
                "https://cloud.google.com/kubernetes-engine/docs/how-to/service-accounts",
                "https://cloud.google.com/kubernetes-engine/docs/how-to/workload-identity",
                "https://csrc.nist.gov/pubs/sp/800/122/final",
                "https://dev.mysql.com/doc/refman/8.0/en/innodb-deadlocks-handling.html",
                "https://dev.mysql.com/doc/refman/8.0/en/innodb-locks-set.html",
                "https://dev.mysql.com/doc/refman/8.0/en/update.html",
                "https://discourse.jupyter.org/t/welcoming-our-new-jupyter-enterprise-gateway-team-member/1470",
                "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html",
                "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/globaltables_HowItWorks.html",
                "https://docs.aws.amazon.com/athena/latest/ug/performance-tuning-data-optimization-techniques.html",
                "https://docs.aws.amazon.com/kms/latest/developerguide/requests-per-second.html",
                "https://docs.aws.amazon.com/kms/latest/developerguide/throttling.html",
                "https://github.com/jupyter-server/enterprise_gateway/commit/993fc6b",
                "https://github.com/jupyter-server/enterprise_gateway/issues/640",
                "https://github.com/jupyter-server/enterprise_gateway/pull/583",
                "https://github.com/jupyter-server/enterprise_gateway/pull/629",
                "https://github.com/jupyter-server/enterprise_gateway/pull/639",
                "https://github.com/twitter-archive/snowflake/tree/snowflake-2010",
                "https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/zscore.htm",
                "https://jupyter-enterprise-gateway.readthedocs.io/en/v1.2.0/getting-started-advanced-features.html",
                "https://kubernetes.io/docs/reference/access-authn-authz/rbac/",
                "https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/",
                "https://opengitops.dev/",
                "https://openlineage.io/blog/dataquality_expectations_facet/",
                "https://openlineage.io/docs/spec/object-model/",
                "https://opentelemetry.io/docs/concepts/signals/traces/",
                "https://patents.google.com/patent/US11095531B2/en",
                "https://patents.google.com/patent/US20200145300A1/en",
                "https://stckorea.com/",
                "https://www.rfc-editor.org/rfc/rfc4122.html",
                "https://2020.middleware-conference.org/conference-program.html",
                "https://cloud.google.com/docs/authentication/token-types#service_account_id_tokens",
                "https://cloud.google.com/iam/docs/workload-identity-federation-with-other-clouds",
                "https://developers.google.com/identity/openid-connect/openid-connect",
                "https://discourse.jupyter.org/t/scalable-enterprise-gateway/2014",
                "https://discourse.jupyter.org/t/why-does-nb2kg-connect-to-the-kernel-via-eg-rather-than-directly/1619",
                "https://docs.aws.amazon.com/STS/latest/APIReference/API_GetCallerIdentity.html",
                "https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys-manually.html",
                "https://docs.cloud.google.com/kms/docs/key-states",
                "https://doi.org/10.1145/3429357.3430523",
                "https://github.com/jupyter-server/enterprise_gateway/issues/732",
                "https://github.com/jupyter/nb2kg/pull/42",
                "https://github.com/jupyter/notebook/pull/4777",
                "https://ssdc2022.sdc-korea.com/sessions?lang=ENG",
                "https://www.ssdc.kr/sessions?lang=KOR",
                "https://www.ssdc.kr/stream",
                "https://www.ssdc.kr/stream?lang=KOR",
                "https://www.youtube.com/watch?v=lHx8-XStvWM",
                "https://ricomariani.medium.com/the-pit-of-success-cfefc6cb64c8",
                "https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders",
                "https://api.pageplace.de/preview/DT0400.9780135896501_A41640626/preview-9780135896501_A41640626.pdf#page=60",
            }:errors.append(f"{p}: unexpected external resource {ref}")
            continue
        target=(p.parent / unquote(u.path)).resolve() if u.path else p
        if not target.is_file():
            errors.append(f"{p}: broken {ref}")
        elif u.fragment:
            if target not in pages or u.fragment not in pages[target].ids:errors.append(f"{p}: broken fragment {ref}")
    for lang,href in parsed.alts.items():
        target=(p.parent/href).resolve()
        if target not in pages or pages[target].lang!=lang:
            errors.append(f"{p}: alternate {lang} mismatch")
        else:
            self_link=pages[target].alts.get(parsed.lang)
            if not self_link or (target.parent/self_link).resolve()!=p:
                errors.append(f"{p}: alternate {lang} is not reciprocal")
def displayed_date(a):
    return a["date"][:4] if a.get("dateKind")=="historical" else a["date"]
expected_dates=[displayed_date(a) for a in sorted(articles,key=lambda a:(a["date"],a["slug"]),reverse=True)]
for loc in ("", "en/"):
    if pages[(docs/loc/"index.html").resolve()].dates!=expected_dates:errors.append(f"{loc}index: dates/order differ from original dates")
for a in articles:
    try:
        if date.fromisoformat(a["date"]).isoformat()!=a["date"] or a.get("dateKind") not in ("note","conversation","historical") or (a.get("dateKind")=="historical" and not a["date"].endswith("-01-01")):
            errors.append(f"{a['slug']}: original date metadata incomplete")
    except (ValueError, TypeError, KeyError):errors.append(f"{a.get('slug')}: malformed original date")
    forbidden={"adapted","adaptationDate","publishedDate","publishedAt","updatedAt","revisionDate","evidence"}
    if any(forbidden.intersection(d) for d in (a,a["ko"],a["en"])):
        errors.append(f"{a['slug']}: unexpected edit-date or disclaimer field")
    for loc in ("", "en/"):
        page=pages[(docs/loc/"posts"/a["slug"]/"index.html").resolve()]
        if page.dates!=[displayed_date(a)]:errors.append(f"{a['slug']} {loc}: expected exactly the original date")
    ko,en=a["ko"],a["en"]
    if set(ko)!=set(en):errors.append(f"{a['slug']}: locale fields differ")
    if len(ko["sections"])!=len(en["sections"]):errors.append(f"{a['slug']}: section count differs")
    for ks,es in zip(ko["sections"],en["sections"]):
        if ks.get("diagram") or es.get("diagram"):
            for section in (ks,es):
                diag=section.get("diagram",{})
                if not diag.get("heading") or not diag.get("caption") or not diag.get("code","").startswith("flowchart TD"):
                    errors.append(f"{a['slug']}: section diagram incomplete or not localized")
        if len(ks["paragraphs"])!=len(es["paragraphs"]) or len(ks.get("bullets",[]))!=len(es.get("bullets",[])):
            errors.append(f"{a['slug']}: paragraph or bullet parity")
        if len(ks.get("entries",[]))!=len(es.get("entries",[])) or any(not all(entry.get(k,"").strip() for k in ("title","text")) for section in (ks,es) for entry in section.get("entries",[])):
            errors.append(f"{a['slug']}: reflection entries incomplete or differ across languages")
        for example_key in ("codeExample","contractExample","profileExample"):
            if not (ks.get(example_key) or es.get(example_key)):continue
            kex,eex=ks.get(example_key,{}),es.get(example_key,{})
            if not all(kex.get(field) and eex.get(field) for field in ("heading","language","code","caption")) or kex.get("code")!=eex.get("code") or kex.get("language")!=eex.get("language"):
                errors.append(f"{a['slug']}: localized code example mismatch")
    if a["kind"]=="explainer":
        if ko.get("benchmarkTables") or en.get("benchmarkTables"):
            for d in (ko,en):
                tables=d.get("benchmarkTables",[])
                if len(tables)!=2 or any(len(t.get("columns",[]))!=3 or len(t.get("rows",[]))!=14 or any(len(row)!=3 or not all(str(v).strip() for v in row) for row in t.get("rows",[])) for t in tables):
                    errors.append(f"{a['slug']}: incomplete two-suite benchmark tables")
        for d in (ko,en):
            info=d.get("info",{})
            arch=d.get("architecture")
            if arch:
                if not all(arch.get(k) for k in ("heading","before_label","after_label","before_asset","after_asset","caption")) or any(not (docs/"assets/art"/arch[k]).is_file() for k in ("before_asset","after_asset")):
                    errors.append(f"{a['slug']}: declaration architecture visual incomplete")
            elif len(info.get("columns",[]))!=3 or not (2<=len(info.get("rows",[]))<=5) or any(len(row)!=3 or not all(str(v).strip() for v in row) for row in info.get("rows",[])) or not info.get("caption","").strip():
                errors.append(f"{a['slug']}: explainer comparison incomplete")
            if not d.get("diagram",{}).get("code","").startswith("flowchart TD"):
                errors.append(f"{a['slug']}: explainer diagram incomplete")
    if a["kind"]=="essay" or "comic" in a:
        if any(len(d.get("comicCaptions",[]))!=4 for d in (ko,en)):
            errors.append(f"{a['slug']}: comic incomplete")
        if any(len(d.get(key,[]))!=4 or not all(str(v).strip() for v in d.get(key,[])) for d in (ko,en) for key in ("comicNarration","comicDialogue")):
            errors.append(f"{a['slug']}: four localized narration and dialogue lines required")
        for lang in ("ko","en"):
            for i in range(1,5):
                panel_svg=docs/"assets"/"art"/f"{a['comic']}-{i}-{lang}.svg"
                if not panel_svg.is_file():
                    errors.append(f"{a['slug']}: missing {lang} panel {i}")
                else:
                    colors=set(re.findall(r"#[a-fA-F0-9]{6}",panel_svg.read_text(encoding="utf-8")))
                    if not colors <= {"#111111","#ffffff"}:
                        errors.append(f"{a['slug']}: panel {i} uses non-monochrome colors")
                    if lang=="ko":
                        groups=ET.parse(panel_svg).getroot().findall(".//{http://www.w3.org/2000/svg}g[@role='text']")
                        labels=[g.get("aria-label","") for g in groups]
                        expected=a["ko"]["comicNarration"][i-1]+" "+a["ko"]["comicDialogue"][i-1]
                        if " ".join(" ".join(labels).split())!=" ".join(expected.split()):
                            errors.append(f"{a['slug']}: panel {i} Korean text differs from captions")
                        for g,label in zip(groups,labels):
                            glyphs=g.findall("{http://www.w3.org/2000/svg}path")
                            if len(glyphs)!=sum(not c.isspace() for c in label) or not all(v.get("d") for v in glyphs):
                                errors.append(f"{a['slug']}: panel {i} Korean glyph outline missing")
for svg in (docs/"assets").rglob("*.svg"):
    try:ET.parse(svg)
    except ET.ParseError as ex:errors.append(f"{svg}: {ex}")
if len(pages)!=len(articles)*2+4:errors.append(f"Unexpected page count {len(pages)}")
if not (docs/".nojekyll").exists():errors.append("Missing .nojekyll")
if errors:
    for error in errors:print(error)
    raise SystemExit(1)
print(f"PASS: {len(pages)} pages, original dates/index order, editorial labels, local links and anchors, reciprocal language links, bilingual section parity, {len(articles)} editorial visual sets and Korean SVG glyph outlines.")
