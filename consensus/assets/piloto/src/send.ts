/**
 * Consensus piloto — sender Resend (lotes de 5, personalizado, dry-run default)
 *
 * Uso:
 *   npm i && npm run build
 *   RESEND_API_KEY=... node dist/send.js --dry-run          (padrão: não envia)
 *   RESEND_API_KEY=... node dist/send.js --send --batch 5   (envia de verdade)
 *   node dist/send.js --template followup1 --send --batch 5
 *
 * A chave NUNCA vai no chat nem no repo: variável de ambiente / cofre seguro.
 * Lê ../prospects.csv (tier,escritorio,cidade,perfil,site,email_publico,linkedin,angulo)
 * e mantém sent-log.json para nunca repetir envio (dedupe por e-mail+template).
 */
import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..", "..");           // criptografia-consensus-piloto/
const emailDir = join(here, "..");             // email/
const args = process.argv.slice(2);
const SEND = args.includes("--send");          // sem --send = dry-run
const batch = Number(args[args.indexOf("--batch") + 1] ?? 5);
const template = (args[args.indexOf("--template") + 1] ?? "outreach") as string;
const FROM = "Marco Matos · CRIPTOGRAFIA <marco@criptografia.app>";
const REPLY_TO = "marco@criptografia.app";

type Prospect = { tier: string; escritorio: string; email: string; angulo: string };

function parseCsv(path: string): Prospect[] {
  const lines = readFileSync(path, "utf8").trim().split("\n").slice(1);
  return lines.map((l) => {
    // CSV simples: campos com vírgula vêm entre aspas
    const cells = l.match(/("([^"]*)"|[^,]+)/g)?.map((c) => c.replace(/^"|"$/g, "")) ?? [];
    return { tier: cells[0], escritorio: cells[1], email: cells[5], angulo: cells[7] ?? "" };
  }).filter((p) => p.email && p.email.includes("@"));
}

function render(tpl: string, p: Prospect): string {
  return tpl
    .replaceAll("{{escritorio}}", p.escritorio)
    .replaceAll("{{angulo}}", p.angulo.toLowerCase())
    // Broadcasts do Resend injetam o próprio unsubscribe; via API transacional
    // usamos mailto de opt-out + header List-Unsubscribe (ver abaixo).
    .replaceAll("{{unsubscribe_url}}", "mailto:marco@criptografia.app?subject=remover");
}

async function main() {
  const prospects = parseCsv(join(root, "prospects.csv"))
    .sort((a, b) => Number(a.tier) - Number(b.tier));
  const logPath = join(emailDir, "sent-log.json");
  const log: Record<string, string> = existsSync(logPath)
    ? JSON.parse(readFileSync(logPath, "utf8")) : {};

  const queue = prospects.filter((p) => !log[`${template}:${p.email}`]).slice(0, batch);
  const html = readFileSync(join(emailDir, "templates", `${template}.html`), "utf8");
  const text = readFileSync(join(emailDir, "templates", `${template}.txt`), "utf8");
  const pdf = readFileSync(join(emailDir, "consensus-piloto-one-pager.pdf"));

  console.log(`${SEND ? "ENVIO REAL" : "DRY-RUN"} · template=${template} · lote=${queue.length}`);
  for (const p of queue) console.log(`  → ${p.escritorio} <${p.email}>`);

  if (!SEND) { console.log("Nada enviado. Use --send para disparar."); return; }
  const key = process.env.RESEND_API_KEY;
  if (!key) throw new Error("RESEND_API_KEY ausente (cofre seguro / env, nunca no chat)");

  const { Resend } = await import("resend");
  const resend = new Resend(key);

  for (const p of queue) {
    const { data, error } = await resend.emails.send({
      from: FROM, to: p.email, replyTo: REPLY_TO,
      subject: template === "outreach"
        ? `Piloto Consensus — teste cego com um caso fechado do ${p.escritorio}?`
        : `Re: Piloto Consensus — ${p.escritorio}`,
      html: render(html, p),
      text: render(text, p),
      attachments: template === "outreach"
        ? [{ filename: "consensus-piloto-one-pager.pdf", content: pdf }] : undefined,
      headers: {
        "List-Unsubscribe": "<mailto:marco@criptografia.app?subject=remover>",
        "List-Unsubscribe-Post": "List-Unsubscribe=One-Click",
      },
      tags: [{ name: "campaign", value: "consensus-piloto" }, { name: "template", value: template }],
    });
    if (error) { console.error(`FALHA ${p.email}:`, error); continue; }
    log[`${template}:${p.email}`] = new Date().toISOString();
    console.log(`ok ${p.email} id=${data?.id}`);
    await new Promise((r) => setTimeout(r, 600)); // respeita rate limit
  }
  writeFileSync(logPath, JSON.stringify(log, null, 2));
}
main().catch((e) => { console.error(e); process.exit(1); });
