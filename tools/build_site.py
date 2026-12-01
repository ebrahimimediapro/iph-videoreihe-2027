import re, os, html, json, markdown
HERE=os.path.dirname(os.path.abspath(__file__))
R=os.path.dirname(HERE)
md=lambda t: markdown.markdown(t, extensions=["tables","fenced_code","sane_lists"])
esc=html.escape
def load(p):
    t=open(os.path.join(R,p),encoding="utf-8").read()
    return re.sub(r"^# .*\n","",t,count=1)
# page registry: id, group, de label, en label, de path, en path
P=[]
def add(i,g,de,en,pde,pen): P.append(dict(id=i,g=g,de=de,en=en,pde=pde,pen=pen))
add("idee","ov","Die Idee","The idea","README.md","en/README.md")
for i,de,en,a,b in [("ziel","Ziel und Botschaft","Goal and message","ziel-und-botschaft","goal-and-message"),("format","Formatvorlage","Format template","format-vorlage","format-template"),("zeitplan","Zeitplan 2027","Schedule 2027","zeitplan-2027","schedule-2027"),("prozess","Produktionsprozess","Production process","produktionsprozess","production-process")]:
    add(i,"st",de,en,f"01-strategie/{a}.md",f"en/01-strategy/{b}.md")
for i,de,en,a,b in [("staerken","Stärken des IPH","IPH strengths","iph-staerken","iph-strengths"),("personen","Personen","People","personen","people"),("vergleich","Vergleichsinstitute","Comparable institutes","vergleichsinstitute-social-media","comparable-institutes"),("referenz","Referenzvideos","Reference videos","referenzvideos","reference-videos")]:
    add(i,"re",de,en,f"02-recherche/{a}.md",f"en/02-research/{b}.md")
EPD=sorted(os.listdir(f"{R}/03-episoden")); EPE=sorted(os.listdir(f"{R}/en/03-episodes"))
SUB=[("konzept","concept","Konzept","Concept"),("interviews","interviews","Interviews","Interviews"),("shotlist","shotlist","Shotlist","Shot list"),("status","status","Status","Status")]
EPS=[]
for k,(d,e) in enumerate(zip(EPD,EPE)):
    n=f"e0{k+1}"
    tde=re.match(r"# E\d\d – (.*)",open(f"{R}/03-episoden/{d}/konzept.md",encoding="utf-8").readline()).group(1)
    ten=re.match(r"# E\d\d – (.*)",open(f"{R}/en/03-episodes/{e}/concept.md",encoding="utf-8").readline()).group(1)
    EPS.append(dict(n=n,N=n.upper(),de=tde,en=ten))
    for a,b,lde,len_ in SUB:
        add(f"{n}-{a}","ep:"+n,lde,len_,f"03-episoden/{d}/{a}.md",f"en/03-episodes/{e}/{b}.md")
for i,de,en,a,b in [("fragen","Basisfragen","Core questions","interviewfragen-basis","core-interview-questions"),("anfrage-abteilung","Anfrage an Abteilung","Request to department","anfrage-an-abteilung","request-to-department"),("anfrage-interview","Anfrage an Interviewte","Request to interviewee","anfrage-an-interviewpartner","request-to-interviewee"),("anfrage-partner","Anfrage an Industriepartner","Request to industry partner","anfrage-an-industriepartner","request-to-industry-partner"),("freigabe","Freigabe-Mail","Approval email","freigabe-mail","approval-email"),("einverstaendnis","Einverständniserklärung","Consent form","einverstaendniserklaerung","consent-form"),("checkliste","Checkliste Drehtag","Shoot day checklist","checkliste-drehtag","shoot-day-checklist")]:
    add(i,"vo",de,en,f"04-vorlagen/{a}.md",f"en/04-templates/{b}.md")
add("quellen","qu","Quellen","Sources","02-recherche/quellen.md","en/02-research/sources.md")
add("aenderungen","qu","Änderungen","Changes","CHANGELOG.md","en/CHANGELOG.md")
# basename -> page id (for internal links; episode links need context)
def resolver(cur):
    def rep(m):
        href=m.group(1)
        if href.startswith("http"): return f'href="{href}" target="_blank" rel="noopener"'
        base=os.path.basename(href.split("#")[0])
        if cur["g"].startswith("ep:"):
            n=cur["g"][3:]
            for a,b,_,_ in SUB:
                if base in (a+".md",b+".md"): return f'href="#{n}-{a}"'
        for p in P:
            if not p["g"].startswith("ep:") and base in (os.path.basename(p["pde"]),os.path.basename(p["pen"])): return f'href="#{p["id"]}"'
        if base in ("zeitplan-2027.md","schedule-2027.md"): return 'href="#zeitplan"'
        return 'href="#home"'
    return rep
def render(p,lang):
    h=md(load(p["pde"] if lang=="de" else p["pen"]))
    if p["id"]=="idee":
        h=re.sub(r"^\s*<p><strong>(Verantwortlich|Owner).*?</p>\s*<blockquote>.*?</blockquote>\s*<hr />","",h,flags=re.S)
        h=re.split(r"<h2>(Aufbau dieses|Repository structure)",h)[0]
    h=re.sub(r'href="([^"]+)"',resolver(p),h)
    h=h.replace("<table>",'<div class="scroll"><table>').replace("</table>","</table></div>")
    return h
GN={"ov":("Überblick","Overview"),"st":("Strategie","Strategy"),"re":("Recherche","Research"),"ep":("Folgen","Episodes"),"vo":("Vorlagen","Templates"),"qu":("Quellen","Sources")}
L=lambda de,en: f'<span class="de">{esc(de)}</span><span class="en">{esc(en)}</span>'
# sidebar
side='<a class="sl home" href="#home">'+L("Startseite","Home")+'</a>'
for g in ["ov","st","re","ep","vo","qu"]:
    side+=f'<h3>{L(*GN[g])}</h3>'
    if g=="ep":
        for e in EPS:
            side+=f'<details class="et" data-ep="{e["n"]}"><summary><b>{e["N"]}</b>{L(e["de"].split(" – ")[0],e["en"].split(" – ")[0])}</summary>'
            side+="".join(f'<a class="sl sub" href="#{e["n"]}-{a}">{L(lde,len_)}</a>' for a,_,lde,len_ in SUB)+'</details>'
    else:
        side+="".join(f'<a class="sl" href="#{p["id"]}">{L(p["de"],p["en"])}</a>' for p in P if p["g"]==g)
# pages
pages=""
for i,p in enumerate(P):
    crumbs=""
    if p["g"].startswith("ep:"):
        e=next(x for x in EPS if x["n"]==p["g"][3:])
        tabs="".join(f'<a href="#{e["n"]}-{a}" class="{"on" if p["id"]==e["n"]+"-"+a else ""}">{L(lde,len_)}</a>' for a,_,lde,len_ in SUB)
        head=f'<p class="kick">{L("Folge","Episode")} {e["N"]}</p><h1>{L(e["de"],e["en"])}</h1><div class="tabs">{tabs}</div>'
    else:
        head=f'<p class="kick">{L(*GN[p["g"]])}</p><h1>{L(p["de"],p["en"])}</h1>'
    pv=P[i-1] if i>0 else None; nx=P[i+1] if i<len(P)-1 else None
    pn='<div class="pn">'+(f'<a href="#{pv["id"]}">← {L(pv["de"],pv["en"])}</a>' if pv else '<span></span>')+(f'<a href="#{nx["id"]}">{L(nx["de"],nx["en"])} →</a>' if nx else '')+'</div>'
    pages+=f'<section class="page" id="{p["id"]}" hidden>{head}<div class="de">{render(p,"de")}</div><div class="en">{render(p,"en")}</div>{pn}</section>'
# timeline
MDE=["Jan","Feb","Mär","Apr","Mai","Jun","Jul","Aug","Sep","Okt","Nov","Dez"];MEN=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
C=["#ff2e7e","#0b5d7a","#127a99","#0b5d7a","#127a99","#06222e"]
tl='<div class="tl"><div class="mon">'+"".join(f"<span>{L(a,b)}</span>" for a,b in zip(MDE,MEN))+'</div><div class="bars">'
for i,e in enumerate(EPS):
    tl+=f'<a class="ep{" now" if i==0 else ""}" href="#{e["n"]}-konzept" style="grid-column:{2*i+1}/span 2"><b>{e["N"]}</b><span>{L(e["de"].split(" – ")[0],e["en"].split(" – ")[0])}</span><em>{L(MDE[2*i]+"–"+MDE[2*i+1],MEN[2*i]+"–"+MEN[2*i+1])}</em></a>'
tl+='</div></div>'
tpl=open(os.path.join(HERE,"template.html"),encoding="utf-8").read()
out=tpl.replace("{{SIDE}}",side).replace("{{TL}}",tl).replace("{{PAGES}}",pages).replace("{{IDS}}",json.dumps([p["id"] for p in P]))
os.makedirs(os.path.join(R,"docs"),exist_ok=True)
open(os.path.join(R,"docs","index.html"),"w",encoding="utf-8").write(out)
print(len(P),"pages",len(out),"bytes")
