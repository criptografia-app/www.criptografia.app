#!/usr/bin/env python3
"""Consensus piloto one-pager PDF — CRT identity, A4, PIL only."""
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
import textwrap, os

W, H = 1240, 1754  # A4 @150dpi
BG = (14, 9, 2); GREEN = (255, 176, 0); DIM = (240, 205, 140)
AMBER = (255, 240, 196); WHITE = (250, 244, 230); MUTED = (190, 165, 125)
F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)
mono_b = lambda s: font("DejaVuSansMono-Bold.ttf", s)
mono = lambda s: font("DejaVuSansMono.ttf", s)
sans = lambda s: font("DejaVuSans.ttf", s)
sans_b = lambda s: font("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
# scanlines
for y in range(0, H, 4):
    d.line([(0, y), (W, y)], fill=(26, 17, 4))
# border
d.rectangle([28, 28, W-28, H-28], outline=GREEN, width=2)

x = 80; y = 56
# Turing top-right, big, no black square: tight crop + screen blend + radial feather
try:
    t = Image.open(os.path.expanduser("~/workspace/criptografia-marketing/turing-crt/turing-crt-ambar.png")).convert("RGB")
    t = t.crop((520, 30, 1490, 910))          # head/shoulders only
    t = t.resize((345, 313), Image.LANCZOS)   # much bigger than before
    px, py = W - 70 - t.width, 36
    region = img.crop((px, py, px + t.width, py + t.height))
    blended = ImageChops.screen(region, t)    # black bg vanishes into page
    mask = Image.new("L", t.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([-40, -30, t.width + 40, t.height + 50], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(28))
    img.paste(Image.composite(blended, region, mask), (px, py))
    d = ImageDraw.Draw(img)  # refresh draw after paste
except Exception as e:
    print("turing skip", e)

d.text((x, y), "CRIPTOGRAFIA", font=mono_b(54), fill=GREEN); y += 70
d.text((x, y), "AI FIRST · Sec/AI", font=mono(28), fill=AMBER); y += 64
d.text((x, y), "CONSENSUS", font=mono_b(76), fill=WHITE); y += 96
d.text((x, y), "Piloto para escritórios de advocacia", font=sans_b(36), fill=DIM); y += 58
d.text((x, y), "Humanos decidem. Gates de IA julgam o contexto.", font=sans(32), fill=AMBER); y += 44

def para(text, size=27, color=WHITE, gap=10, bold=False, width=68):
    global y
    f = sans_b(size) if bold else sans(size)
    for line in textwrap.wrap(text, width=width):
        d.text((x, y), line, font=f, fill=color); y += size + 7
    y += gap

def heading(text):
    global y
    d.text((x, y), "> " + text, font=mono_b(34), fill=GREEN); y += 58

heading("O PROBLEMA")
para("Caso complexo não falha por falta de inteligência. Falha porque cada área vê uma parte: civil vê uma coisa, tributário outra, compliance veta tarde. O consenso interno é informal, sem trilha — ninguém sabe quem aprovou o quê, em qual versão do dossiê.")

heading("COMO FUNCIONA")
# flow diagram boxes
steps = ["Dossiê\núnico", "Gates por área\nparecer assinado", "Quórum\nveto bloqueia", "Humano decide\ne assina", "Trilha\nauditável"]
bw, bh, gap = 202, 92, 17
fx = x
for i, s in enumerate(steps):
    d.rounded_rectangle([fx, y, fx+bw, y+bh], radius=14, outline=GREEN, width=2, fill=(34, 22, 4))
    lines = s.split("\n")
    ty = y + bh//2 - len(lines)*17
    for ln in lines:
        tw = d.textlength(ln, font=mono_b(20))
        d.text((fx + (bw-tw)/2, ty), ln, font=mono_b(20), fill=WHITE); ty += 33
    if i < len(steps)-1:
        ax = fx + bw + 2
        d.line([(ax, y+bh//2), (ax+gap-4, y+bh//2)], fill=AMBER, width=4)
        d.polygon([(ax+gap-4, y+bh//2-8), (ax+gap-4, y+bh//2+8), (ax+gap+4, y+bh//2)], fill=AMBER)
    fx += bw + gap
y += bh + 36
para("Áreas: civil, societário, tributário, trabalhista, compliance, contratos. Cada gate: aprovou / aprovou com ressalva / vetou — com fundamento e risco.", size=28, color=DIM)

heading("PILOTO — ESCOLHA UMA PORTA")
para("A. Caso fechado, teste cego. Vocês submetem um caso encerrado e anonimizado, sem revelar o desfecho. Rodamos os gates e comparamos com o que realmente aconteceu. Prova sem risco.", bold=False)
para("B. Caso difícil aberto. Um caso travado buscando nova saída: pareceres por área, divergências mapeadas e recomendação de quórum em até 10 dias úteis.")

heading("CONDIÇÕES")
for item in ["1 caso, escopo fechado, NDA antes de qualquer documento",
             "Anonimização orientada por nós · LGPD · sem treino no dossiê",
             "Sem promessa de resultado jurídico — IA recomenda, advogado decide",
             "Entrega: relatório de consenso + sessão com o sócio responsável"]:
    d.text((x, y), "▸ " + item, font=sans(28), fill=WHITE); y += 38
y += 24

heading("DEPLOYMENT — VOCÊ ESCOLHE ONDE A IA RODA")
rows = [("BYO Keys", "suas chaves/agentes MCP, nós orquestramos"),
        ("Appliance on-prem", "hardware + modelos locais, dado nunca sai"),
        ("Hosted inference", "AWS alugado, custo dividido, paga por uso")]
for name, desc in rows:
    d.text((x, y), name, font=mono_b(30), fill=AMBER)
    d.text((x+400, y), desc, font=sans(28), fill=WHITE); y += 42
y += 30

d.line([(x, y), (W-80, y)], fill=GREEN, width=2); y += 36
d.text((x, y), "Marco Matos · CRIPTOGRAFIA · marco@criptografia.app", font=mono_b(30), fill=GREEN); y += 42
d.text((x, y), "criptografia.app/consensus · Curitiba/PR", font=mono(26), fill=DIM)

out = os.path.expanduser("~/workspace/criptografia-consensus-piloto/email/consensus-piloto-one-pager-ambar.pdf")
img.save(out, "PDF", resolution=150.0)
img.save(out.replace(".pdf", ".png"))
print(out, os.path.getsize(out), "bytes, final y", y)
