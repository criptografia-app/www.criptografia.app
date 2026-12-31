# Consensus piloto — e-mail via Resend

**Nada foi enviado. Nenhuma conta criada.** Pacote pronto para o Marco aprovar.

## Resend — pesquisa (dez/2026)

| | Free | Pro |
|---|---|---|
| Transacional (API `/emails`) | **3.000/mês, teto 100/dia**, sem cartão | US$20/mês, 50.000 |
| Marketing/Broadcasts (por contatos) | **1.000 contatos, envios ilimitados** | US$40/mês, 5.000 contatos |
| Domínios | 3 | 10 |
| Anexos | até 40 MB total por e-mail | idem |
| Tracking open/click | incluído | incluído |

**Veredito para o piloto:** free tier cobre com folga — 37 escritórios, lotes de 5
personalizados = ~8 dias de envio no teto de 100/dia sem encostar no limite.
Custo zero até provar o canal.

**Transacional vs Broadcast:** outreach personalizado 1-a-1 (nosso caso) vai pela
API transacional com variáveis por escritório. Broadcast/Audiences fica para
newsletter futura (meetup, livros) — contatos com opt-in, unsubscribe automático.

**Alternativas breves:** SendGrid (free menor, UX pesada), Mailgun (bom, mais caro
em baixo volume), Amazon SES (baratíssimo, mas montagem/DNS/reputação na mão).
Resend ganha em DX, React Email e free tier — e é a stack que já usamos (TS).

## Templates (`templates/`)

- `outreach.html` + `outreach.txt` — piloto jurídico, variáveis `{{escritorio}}`,
  `{{angulo}}`, `{{unsubscribe_url}}`, identidade CRT verde/âmbar, responsivo,
  rodapé LGPD + opt-out. PDF one-pager anexado.
- `followup1.html/.txt` (7 dias), `followup2.txt` (encerramento).
- `consensus-piloto-one-pager.pdf` (369 KB) — gerado por `build_pdf.py`,
  Turing CRT, fluxograma Dossiê → Gates → Quórum → Humano → Trilha.

React Email: os HTML são table-based inline (compatível Gmail/Outlook). Se o
volume crescer, portar para componentes React Email (`@react-email/components`)
mantendo o mesmo visual — o sender já é TypeScript.

## Código (`src/send.ts`)

- Lê `../prospects.csv`, ordena por tier, **lote de 5** (flag `--batch`).
- **Dry-run é o padrão**; só envia com `--send` explícito.
- Dedupe via `sent-log.json` (e-mail+template nunca repete).
- Anexo PDF só no outreach; headers `List-Unsubscribe` one-click; tags de campanha.
- Chave só via `RESEND_API_KEY` (env/cofre seguro) — **nunca no chat, nunca no repo**.

```bash
npm i && npm run dry-run                          # mostra o lote, não envia
RESEND_API_KEY=... node dist/send.js --send --batch 5
node dist/send.js --template followup1 --send --batch 5
```

**Tracking:** deixar open/click **ligado** no piloto (precisamos saber se abriu),
mas não otimizar assunto por open rate com n=37 — sinal fraco. Click no link
da página é o sinal real.
**Bounce/complaint:** webhook do Resend (1 endpoint no free) → remover da lista
na hora; bounce rate acima de ~2% pausa a campanha e revisa a lista.

## Checklist do Marco (setup, ~15 min)

1. Criar conta em resend.com (e-mail da empresa).
2. **Domains → Add Domain**: `criptografia.app`, região **sa-east-1 (São Paulo)**.
   Recomendação Resend: subdomínio de envio protege reputação do domínio principal;
   para outreach 1-a-1 de baixo volume, domínio raiz com From `marco@` é aceitável —
   se preferir separar, usar `mail.criptografia.app` como domínio e From
   `marco@mail.criptografia.app` com reply-to `marco@criptografia.app`.
3. Criar no **Cloudflare** os registros que o Resend mostrar (copiar exatos da tela):
   - TXT `resend._domainkey` → chave DKIM gerada (DNS only, sem proxy)
   - MX `send` → `feedback-smtp.sa-east-1.amazonses.com` prioridade 10
   - TXT `send` → `v=spf1 include:amazonses.com ~all`
   - TXT `_dmarc` → `v=DMARC1; p=none; rua=mailto:marco@criptografia.app`
     (começar `p=none`, apertar para `quarantine`/`reject` depois de validar)
4. **Verify DNS Records** no Resend até status `verified`.
5. **API Keys → Create**, permissão **Sending access** (não Full), restrita ao domínio.
6. Entregar a chave pelo **cofre seguro** (nunca colar no chat) → injetamos como
   `RESEND_API_KEY` no ambiente do sender.
7. Teste: dry-run, depois 1 envio para o próprio e-mail, conferir SPF/DKIM/DMARC
   pass no cabeçalho, só então lote de 5 Tier 1 Curitiba.

## Regras da campanha

- Lotes de 5 personalizados, semana 1 Curitiba, semana 2 SP. Sem mass-blast.
- Só e-mails institucionais públicos já levantados (11 de 37 têm e-mail;
  resto é LinkedIn/formulário).
- Opt-out respeitado na hora; quem pedir remoção sai de `prospects.csv`.
- Meta: 3 conversas, 1 caso cego.
