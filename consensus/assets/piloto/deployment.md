# Consensus — modelos de deployment (Marco, 2026-12-31)

1. **BYO keys** — cliente adiciona chaves próprias dos provedores de IA
   (seus MCP/agentes); CRIPTOGRAFIA orquestra gates/quórum/auditoria.
   Privacidade: contrato cliente↔provedor. Custo: inferência do cliente.
   Qualidade: fronteira, escolha do cliente. Atrito: cliente gerencia chaves/limites.
2. **Appliance** — pacote hardware + modelos locais on-prem, soberano,
   dado nunca sai. Para escritórios/condomínios com dado sensível.
   Custo: capex + suporte, marginal ~zero. Qualidade: modelo local menor,
   trade-off honesto vs fronteira em raciocínio longo. Status: empacotamento roadmap.
3. **Hosted inference** — alugamos AWS, dividimos custo, cliente paga inferência.
   Sem capex/chaves. Privacidade: nossa nuvem sob NDA/LGPD, retenção mínima.

Sugestão site/docs: seção "Deployment" em /consensus/ + página docs/deployment.html
com tabela comparativa, diagrama de fluxo de dado por modelo, recomendação por
sensibilidade (público→hosted, cliente→BYO, sigiloso→appliance).
Não publicar sem aprovação do Marco.
