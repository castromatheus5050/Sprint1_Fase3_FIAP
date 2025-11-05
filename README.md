
# FIAP - Faculdade de Informática e Administração Paulista

<p align="center">
<a href= "https://www.fiap.com.br/"><img src="assets/logo-fiap.png" alt="FIAP - Faculdade de Informática e Admnistração Paulista" border="0" width=40% height=40%></a>
</p>



# Sprint 1 Fase 3

## 👨‍🎓 Integrantes: 
- <a href="https://www.linkedin.com/in/bruno-castro-dias/">Bruno Castro - RM558359</a>
- <a href="https://www.linkedin.com/in/hugomariano191628150/">Hugo Mariano - rm560688</a>
- <a href="https://www.linkedin.com/in/matheus-castro-63644b224/">Matheus Castro - RM559293</a> 


## 👩‍🏫 Professores:
### Tutor(a) 
- <a href="https://www.linkedin.com/in/lucas-gomes-moreira-15a8452a/">Lucas Gomesr</a>
### Coordenador(a)
- <a href="https://www.linkedin.com/in/profandregodoi/">Andre Godoi</a>


# YOUVISA – Plataforma Inteligente de Atendimento (Sprint 1)

## 1. Justificativa do Problema e Descrição da Solução
Empresas precisam atender clientes em múltiplos canais com consistência e baixo custo, automatizando tarefas repetitivas sem perder qualidade. A YOUVISA propõe um **chatbot multicanal** (Telegram/WhatsApp/Web) com **NLP/LLM**, **RPA** para integrações e um **handoff humano** quando necessário. A solução coleta dados de interação (minimizados e protegidos), gera **insights preditivos** e garante **LGPD**.

## 2. Escopo do MVP
- Intenções: status de pedido, 2ª via, falar com humano, FAQs.
- Canais: Telegram (MVP), Web chat; WhatsApp (opcional).
- RPA: abrir/consultar protocolo (simulado).
- Handoff: fila Suporte N1 com contexto (histórico, intenção, confiança).
- Métricas: volume por canal, % automação, SLA de handoff, satisfação.

## 3. Arquitetura (alto nível)
Ver `docs/architecture.drawio` e `docs/diagrams.md` (Mermaid). Componentes:
- Gateway de canais (webhooks)
- Router/Policy (score/limiares, guardrails)
- NLU/LLM + RAG (embeddings + base vetorial)
- RPA workers (tarefas assíncronas, idempotência, DLQ)
- Handoff humano (fila e painel)
- Observabilidade (logs, métricas, tracing)
- Persistência (PostgreSQL, Redis, S3/GCS para anexos)

## 4. Tecnologias
- Backend: **FastAPI** (Python) ou **NestJS** (Node.js)
- NLP/LLM: **Rasa NLU** ou provedor LLM + **RAG** (pgvector/Postgres ou Qdrant)
- DB: **PostgreSQL**; Cache/Filas: **Redis**; Files: **S3/GCS**
- Admin: **Next.js** (futuro)
- Observabilidade: **Prometheus/Grafana** ou **OpenTelemetry**
- Infra (dev): **docker-compose**; (cloud): Cloud Run/ECS + Cloud SQL/RDS + Secret Manager

## 5. Dados (coleta, armazenamento e análise)
- Esquemas em `docs/data_dictionary.md`
- Minimização de dados, PII mascarada nos logs
- Retenção configurável (`DATA_RETENTION_DAYS`)
- RAG com ingestão de FAQs simuladas (script `scripts/seed_kb.py`)

## 6. Segurança & Privacidade (LGPD)
- Base legal: consentimento explícito in-app (Telegram/Web)
- Criptografia em trânsito (TLS) e repouso (pgcrypto/TDE)
- RBAC (Agente, Gestor, Admin); Auditoria em `audit_logs`
- Direitos do titular: export/retificação/exclusão (script `export_user_data.py` no MVP)
- DLP básica (regex CPF/telefone/email) antes de persistir mensagens

## 7. Handoff Humano
- Critérios: confiança NLU < limiar, intenção proibida, sentimento negativo, falhas de RPA
- Contexto entregue ao agente: últimas mensagens, intenção+confiança, entidades, protocolo, PII mascarada

## 8. Plano Inicial de Desenvolvimento
**Sprint 1 (esta entrega)**: repositório + diagramas, Telegram ping-pong, persistência mínima, RAG básico, handoff stub.  
**Sprint 2**: intents reais, RPA robusto (idempotência + DLQ), conector WhatsApp, observabilidade.  
**Sprint 3**: LGPD completa, RBAC, dashboard com KPIs, testes de carga/custos.

## 9. Como rodar (dev)
```bash
cp .env.example .env
docker-compose -f infra/docker-compose.yml up -d --build
# (Opcional) popular base de conhecimento simulada
python scripts/seed_kb.py
```

## 10. Estrutura do Repositório
```
youvisa-platform/
├─ README.md
├─ docs/
│  ├─ architecture.drawio
│  ├─ diagrams.md
│  └─ data_dictionary.md
├─ services/
│  └─ gateway/
│     └─ main.py
├─ infra/
│  └─ docker-compose.yml
├─ scripts/
│  ├─ seed_kb.py
│  └─ export_user_data.py
└─ .env.example
```

## 11. Critérios de Aceitação (Sprint 1)
- Diagramas publicados em `docs/`
- Bot Telegram responde `/start` e ecoa mensagens
- Persistência de sessões/mensagens em Postgres (esquema proposto)
- RAG simples responde a 3+ FAQs simuladas
- Handoff stub cria `ticket` e marca sessão `in_handoff`
