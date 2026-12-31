# Consensus — CRIPTOGRAFIA

**Humanos decidem. Gates de IA julgam o contexto.**

Consensus é a ferramenta da CRIPTOGRAFIA para humanos chegarem a um consenso — com gates de IA no meio, julgando toda a informação e comparando o contexto completo antes de qualquer decisão.

A CRIPTOGRAFIA é uma empresa **AI First**. Sem IA, a gente não faz nada — e é exatamente por isso que construímos gates: IA em todo o caminho, humano no comando no final.

Site e documentação: https://www.criptografia.app/consensus/ · https://www.criptografia.app/consensus/docs/

> Estado honesto: protótipo em desenvolvimento, empresa pré-receita, nenhum cliente pagante ainda. Pilotos sob conversa: marco@criptografia.app

## Fluxo 1 — Assembleia de condomínio

Pauta longa, caixa limitado, cartão Genesis customizado retirado na portaria.

```mermaid
flowchart TD
    A["📦 Caixa de cartões Genesis<br/>série customizada do condomínio"] --> B["🚪 Portaria<br/>'seu cartão de votação é esse'"]
    B --> C["🔑 Cadastro da chave pública<br/>vinculada à unidade, na hora"]
    C --> D["🤖 Gates de IA julgam a pauta<br/>16 itens × caixa disponível"]
    D --> E["🗳️ Moradores votam<br/>cartão = credencial do voto"]
    E --> F{"⚖️ Quórum da convenção<br/>fechou?"}
    F -- "não" --> D
    F -- "sim" --> G["📜 Ata auditável<br/>trilha selada com hash"]
```

## Fluxo 2 — Reunião de empresa

Agente organiza a ata, agente de cada participante vota sugestões, humanos decidem.

```mermaid
flowchart TD
    A["🎙️ Reunião acontece<br/>agente ouve e lê o autorizado"] --> B["📝 Ata em tempo real<br/>itens, responsáveis, prazos"]
    B --> C["🤖 Agente de cada participante vota<br/>sugestão pronta por item"]
    C --> D["🧭 Consensus dos agentes<br/>convergências e divergências"]
    D --> E{"👥 Humanos decidem"}
    E -- "ajustar" --> C
    E -- "seguir" --> F["✅ Ata + tarefas<br/>trilha completa publicada"]
```

## Fluxo 3 — Contrato via MCP

Gates de áreas diferentes — civil, trabalhista, tributário, compliance, contratos — leem, votam parecer assinado, quórum libera, humano assina.

```mermaid
flowchart TD
    A["📄 Contrato entra<br/>versão + hash registrados"] --> B["🔌 Gates via MCP leem<br/>civil · trabalhista · tributário<br/>compliance · contratos"]
    B --> C["✍️ Pareceres assinados<br/>aprovou / ressalva / vetou"]
    C --> D{"⚖️ Quórum sem<br/>veto crítico?"}
    D -- "veto / incompleto" --> E["⛔ Bloqueado — fail-closed<br/>volta para ajuste com motivo"]
    E --> A
    D -- "sim" --> F["👤 Humano assina<br/>assinatura válida é humana"]
    F --> G["📜 Trilha completa<br/>quem leu o quê, qual versão"]
```

## Princípios

- **Humano decide:** IA recomenda, humano vota e assina. Nenhuma IA assina "em nome" de alguém.
- **Fail-closed:** quórum incompleto ou veto crítico bloqueia. Nunca libera por omissão.
- **Parecer assinado:** hash da versão julgada + timestamp + identidade do agente.
- **Trilha auditável:** item, pareceres, quórum, votos, decisão e ata selados.

Documentação completa: https://www.criptografia.app/consensus/docs/
