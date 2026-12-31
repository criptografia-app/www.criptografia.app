#!/usr/bin/env python3
"""Consensus pilot one-pager: 4 versions green/amber x PT/EN."""
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
import textwrap, os

W,H=1240,1754
F="/usr/share/fonts/truetype/dejavu/"
def font(n,s): return ImageFont.truetype(F+n,s)
mono_b=lambda s:font("DejaVuSansMono-Bold.ttf",s)
mono=lambda s:font("DejaVuSansMono.ttf",s)
sans=lambda s:font("DejaVuSans.ttf",s)
sans_b=lambda s:font("DejaVuSans-Bold.ttf",s)

PAL={
 "green":dict(bg=(4,12,6),primary=(57,255,140),dim=(140,220,175),accent=(255,176,0),white=(235,245,238),scan=(8,22,12),box=(8,28,16),turing="turing-crt-verde.png"),
 "amber":dict(bg=(14,9,2),primary=(255,176,0),dim=(240,205,140),accent=(255,240,196),white=(250,244,230),scan=(26,17,4),box=(34,22,4),turing="turing-crt-ambar.png"),
}
COPY={
"pt":dict(sub="Piloto para escritórios de advocacia",tag="Humanos decidem. Gates de IA julgam o contexto.",
 h1="O PROBLEMA",p1="Caso complexo não falha por falta de inteligência. Falha porque cada área vê uma parte: civil vê uma coisa, tributário outra, compliance veta tarde. O consenso interno é informal, sem trilha — ninguém sabe quem aprovou o quê, em qual versão do dossiê.",
 h2="COMO FUNCIONA",steps=["Dossiê\núnico","Gates por área\nparecer assinado","Quórum\nveto bloqueia","Humano decide\ne assina","Trilha\nauditável"],
 areas="Áreas: civil, societário, tributário, trabalhista, compliance, contratos. Cada gate: aprovou / aprovou com ressalva / vetou — com fundamento e risco.",
 h3="PILOTO — ESCOLHA UMA PORTA",
 a="A. Caso fechado, teste cego. Vocês submetem um caso encerrado e anonimizado, sem revelar o desfecho. Rodamos os gates e comparamos com o que realmente aconteceu. Prova sem risco.",
 b="B. Caso difícil aberto. Um caso travado buscando nova saída: pareceres por área, divergências mapeadas e recomendação de quórum em até 10 dias úteis.",
 h4="CONDIÇÕES",items=["1 caso, escopo fechado, NDA antes de qualquer documento","Anonimização orientada por nós · LGPD · sem treino no dossiê","Sem promessa de resultado jurídico — IA recomenda, advogado decide","Entrega: relatório de consenso + sessão com o sócio responsável"],
 h5="DEPLOYMENT — VOCÊ ESCOLHE ONDE A IA RODA",
 rows=[("BYO Keys","suas chaves/agentes MCP, nós orquestramos"),("Appliance on-prem","hardware + modelos locais, dado nunca sai"),("Hosted inference","AWS alugado, custo dividido, paga por uso")],
 foot2="criptografia.app/consensus · Curitiba/PR"),
"en":dict(sub="Pilot for law firms",tag="Humans decide. AI gates judge the context.",
 h1="THE PROBLEM",p1="Complex cases do not fail for lack of intelligence. They fail because each practice sees only part of the picture: civil sees one thing, tax another, compliance vetoes too late. Internal consensus is informal, with no trail — nobody knows who approved what, in which version of the dossier.",
 h2="HOW IT WORKS",steps=["Single\ndossier","Practice gates\nsigned opinion","Quorum\nveto blocks","Human decides\nand signs","Audit\ntrail"],
 areas="Practices: civil, corporate, tax, labor, compliance, contracts. Each gate: approved / approved with reservations / vetoed — with grounds and risk.",
 h3="PILOT — CHOOSE ONE DOOR",
 a="A. Closed case, blind test. You submit a closed, anonymized case without revealing the outcome. We run the gates and compare against what actually happened. Proof without risk.",
 b="B. Hard open case. A stuck case looking for a new path: opinions by practice, divergences mapped, and a quorum recommendation within 10 business days.",
 h4="TERMS",items=["1 case, fixed scope, NDA before any document","Anonymization guided by us · LGPD · no training on the dossier","No promised legal outcome — AI recommends, the lawyer decides","Delivery: consensus report + session with the responsible partner"],
 h5="DEPLOYMENT — YOU CHOOSE WHERE AI RUNS",
 rows=[("BYO Keys","your keys/MCP agents, we orchestrate"),("On-prem appliance","hardware + local models, data never leaves"),("Hosted inference","rented AWS, shared cost, pay per use")],
 foot2="criptografia.app/consensus · Curitiba, Brazil"),
}

def build(lang,color,outname):
    p=PAL[color]; c=COPY[lang]
    img=Image.new("RGB",(W,H),p["bg"]); d=ImageDraw.Draw(img)
    for yy in range(0,H,4): d.line([(0,yy),(W,yy)],fill=p["scan"])
    d.rectangle([28,28,W-28,H-28],outline=p["primary"],width=2)
    x=80; y=52
    t=Image.open(os.path.expanduser(f"~/workspace/criptografia-marketing/turing-crt/{p['turing']}")).convert("RGB")
    t=t.crop((520,30,1490,910)).resize((345,313),Image.LANCZOS)
    px,py=W-70-t.width,36
    region=img.crop((px,py,px+t.width,py+t.height))
    blended=ImageChops.screen(region,t)
    mask=Image.new("L",t.size,0); md=ImageDraw.Draw(mask)
    md.ellipse([-40,-30,t.width+40,t.height+50],fill=255)
    mask=mask.filter(ImageFilter.GaussianBlur(28))
    img.paste(Image.composite(blended,region,mask),(px,py)); d=ImageDraw.Draw(img)
    d.text((x,y),"CRIPTOGRAFIA",font=mono_b(54),fill=p["primary"]); y+=68
    d.text((x,y),"AI FIRST · Sec/AI",font=mono(28),fill=p["accent"]); y+=60
    d.text((x,y),"CONSENSUS",font=mono_b(76),fill=p["white"]); y+=92
    d.text((x,y),c["sub"],font=sans_b(36),fill=p["dim"]); y+=54
    d.text((x,y),c["tag"],font=sans(32),fill=p["accent"]); y+=42
    def para(text,size=27,color=None,gap=10,width=68):
        nonlocal y
        for line in textwrap.wrap(text,width=width):
            d.text((x,y),line,font=sans(size),fill=color or p["white"]); y+=size+6
        y+=gap
    def heading(text):
        nonlocal y
        d.text((x,y),"> "+text,font=mono_b(34),fill=p["primary"]); y+=54
    heading(c["h1"]); para(c["p1"])
    heading(c["h2"])
    bw,bh,gap=202,92,17; fx=x
    for i,s in enumerate(c["steps"]):
        d.rounded_rectangle([fx,y,fx+bw,y+bh],radius=14,outline=p["primary"],width=2,fill=p["box"])
        lines=s.split("\n"); ty=y+bh//2-len(lines)*17
        for ln in lines:
            tw=d.textlength(ln,font=mono_b(20))
            d.text((fx+(bw-tw)/2,ty),ln,font=mono_b(20),fill=p["white"]); ty+=33
        if i<len(c["steps"])-1:
            ax=fx+bw+2
            d.line([(ax,y+bh//2),(ax+gap-4,y+bh//2)],fill=p["accent"],width=4)
            d.polygon([(ax+gap-4,y+bh//2-8),(ax+gap-4,y+bh//2+8),(ax+gap+4,y+bh//2)],fill=p["accent"])
        fx+=bw+gap
    y+=bh+32
    para(c["areas"],size=28,color=p["dim"])
    heading(c["h3"]); para(c["a"]); para(c["b"])
    heading(c["h4"])
    for item in c["items"]:
        d.text((x,y),"▸ "+item,font=sans(27),fill=p["white"]); y+=37
    y+=20
    heading(c["h5"])
    for name,desc in c["rows"]:
        d.text((x,y),name,font=mono_b(30),fill=p["accent"])
        d.text((x+420,y),desc,font=sans(28),fill=p["white"]); y+=41
    y+=24
    d.line([(x,y),(W-80,y)],fill=p["primary"],width=2); y+=32
    d.text((x,y),"Marco Matos · CRIPTOGRAFIA · marco@criptografia.app",font=mono_b(30),fill=p["primary"]); y+=40
    d.text((x,y),c["foot2"],font=mono(26),fill=p["dim"]); y+=34
    out=os.path.expanduser(f"~/workspace/criptografia-consensus-piloto/email/{outname}")
    img.save(out,"PDF",resolution=150.0); img.save(out.replace(".pdf",".png"))
    print(outname,os.path.getsize(out),"final y",y)

build("pt","amber","consensus-piloto-one-pager-ambar.pdf")
build("en","green","consensus-pilot-one-pager-en.pdf")
build("en","amber","consensus-pilot-one-pager-en-ambar.pdf")
