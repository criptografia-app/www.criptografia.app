# Consensus — piloto jurídico (materiais)

One-pagers do piloto Consensus em 4 versões: verde/âmbar × PT/EN.

Os PDFs estão salvos como `.pdf.b64` (base64) porque o push via conector
GitHub só aceita texto UTF-8. Para recuperar:

```sh
base64 -d consensus-piloto-one-pager.pdf.b64 > consensus-piloto-one-pager.pdf
```

Arquivos:
- `consensus-piloto-one-pager.pdf.b64` — verde PT
- `consensus-piloto-one-pager-ambar.pdf.b64` — âmbar PT
- `consensus-pilot-one-pager-en.pdf.b64` — verde EN
- `consensus-pilot-one-pager-en-ambar.pdf.b64` — âmbar EN
- `piloto-one-pager.md`, `deployment.md` — conteúdo e tiers de deployment
- `templates/` — e-mails PT-BR (outreach, follow-ups)
- `src/send.ts` — sender Resend (dry-run por padrão, chave só via env)
- `build_pdf*.py` — geração dos PDFs

Lista de prospects NÃO fica neste repo público.
