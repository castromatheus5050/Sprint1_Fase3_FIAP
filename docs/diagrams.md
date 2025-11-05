# Diagramas YOUVISA – Sprint 1

## 1. Componentes
```mermaid
flowchart LR
  subgraph Channels
    W[Web Chat] --> GW
    T[Telegram Bot] --> GW
    WA[WhatsApp API] --> GW
  end

  GW[Gateway Webhook/API] --> RT[Router/Policy Engine]
  RT --> NLU[NLP/LLM + RAG]
  RT --> RPA[Workers RPA/Integrations]
  RT --> HUM[Handoff Humano/Agent Desk]

  NLU <---> KV[(Redis Cache)]
  NLU --> VDB[(Vector DB)]
  RT --> DB[(PostgreSQL)]
  RPA --> SYS[External Systems (simulados)]
  HUM --> ADM[Admin Dashboard]

  subgraph Observability
    RT --> LOG[Logs/Tracing]
    RPA --> MET[Metrics]
  end

  DB --> REP[Reporting/BI]
```
## 2. Sequência – atendimento padrão
```mermaid
sequenceDiagram
  participant U as User (Telegram/Web/WA)
  participant G as Gateway
  participant P as Router/Policy
  participant N as NLU/LLM+RAG
  participant W as RPA Worker
  participant D as DB
  participant H as Agente Humano

  U->>G: mensagem
  G->>P: normaliza evento
  P->>N: intenção + entidades
  N-->>P: intent/conf/slots
  P->>D: grava sessão/mensagem
  P->>W: job (ex.: gerar 2ª via)
  W-->>P: resultado (link, protocolo)
  alt baixa confiança/erro/policy
    P->>H: abrir handoff com contexto
    H-->>U: atendimento humano
  else sucesso
    P-->>U: resposta + próximo passo
  end
```
## 3. Use Cases
```mermaid
flowchart LR
  U[Cliente] -- Consulta/2ª via --> Bot
  U -- Falar com humano --> Bot
  Bot -- Escalonar --> Agente
  Gestor -- Ver KPIs --> Dashboard
```
## 4. Estados do Chatbot (simplificado)
```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Understanding : nova mensagem
  Understanding --> Automating : intenção suportada
  Understanding --> Handoff : conf < limiar
  Automating --> Responding
  Responding --> Idle
  Handoff --> Responding
```
