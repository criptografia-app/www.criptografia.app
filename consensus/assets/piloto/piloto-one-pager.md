# Consensus — Piloto para escritórios de advocacia
### Humanos decidem. Gates de IA julgam o contexto.

**CRIPTOGRAFIA · AI First** — criptografia.app/consensus

## O problema
Caso complexo não falha por falta de inteligência. Falha porque cada área vê
uma parte: civil vê uma coisa, tributário outra, compliance veta tarde,
contratos descobre o risco no fechamento. O consenso interno é informal,
sem trilha, e ninguém sabe quem aprovou o quê, em qual versão do dossiê.

## O que é o Consensus
Ferramenta para humanos chegarem a consenso, com gates de IA no meio:
1. **Dossiê único** — documentos, fatos, perguntas da decisão.
2. **Gates por área** — agentes (civil, societário, tributário, trabalhista,
   compliance, contratos) leem pela sua lente e assinam parecer:
   aprovou / aprovou com ressalva / vetou, com fundamento e risco.
3. **Quórum** — regra definida pelo escritório (ex.: maioria sem veto de compliance).
4. **Humano decide e assina** — IA recomenda, advogado responde.
5. **Trilha auditável** — quem leu, o que apontou, qual versão, quando.

## Piloto — escolha uma porta
**A. Caso fechado, teste cego.** Vocês submetem um caso encerrado e anonimizado,
sem revelar o desfecho. Rodamos os gates e comparamos: o consenso da IA apontou
para onde o caso realmente foi? Onde divergiu, por quê? Prova sem risco.

**B. Caso difícil aberto.** Um caso travado, buscando nova saída. Entregamos
pareceres por área, divergências mapeadas e recomendação de quórum em até
10 dias úteis. Vocês decidem se seguem a linha.

## Condições do piloto
- 1 caso, escopo fechado, NDA antes de qualquer documento.
- Anonimização orientada por nós; dados sob LGPD, sem treino em cima do dossiê.
- Sem promessa de resultado jurídico. Parecer de IA não substitui advogado.
- Entrega: relatório de consenso + sessão de leitura com o sócio responsável.
- Investimento piloto: sob conversa (desenhado para caber como PoC, não como projeto).

## Deployment — três modelos, você escolhe onde a IA roda
| Modelo | Como funciona | Privacidade | Custo | Qualidade |
|---|---|---|---|---|
| **1. BYO Keys** | Você conecta suas chaves dos provedores de IA e seus agentes/MCP; nós orquestramos gates, quórum e auditoria | Dossiê vai ao provedor que você já contratou, sob seu contrato | Você paga sua inferência direto; nosso fee é orquestração | Modelos de fronteira, sua escolha |
| **2. Appliance on-prem** | Pacote com hardware + modelos locais rodando dentro do escritório/condomínio | **Soberano: dado nunca sai** | Capex do appliance + suporte; inferência marginal ~zero | Modelos locais menores; ótimo p/ triagem, fronteira pode ser melhor em raciocínio longo |
| **3. Hosted inference** | Alugamos máquinas AWS, dividimos custo, você paga inferência consumida | Dado processado na nossa nuvem sob NDA/LGPD | Sem capex; paga por uso | Modelos fortes sem gerenciar chave/hardware |

Piloto pode rodar em qualquer um; caso sensível de verdade pede appliance.
Honesto: appliance é roadmap de empacotamento, piloto inicial via BYO/hosted.

## Por que agora
IA generativa virou commodity; o diferencial é governança da decisão:
parecer assinado, veto que bloqueia, quórum explícito, trilha que aguenta auditoria.
É Sec/AI first aplicado ao coração do escritório: decidir bem, juntos.

**Contato:** Marco Matos, CRIPTOGRAFIA — marco@criptografia.app · Curitiba/PR
