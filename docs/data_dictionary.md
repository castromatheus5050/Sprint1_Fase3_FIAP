# Dicionário de Dados (PostgreSQL)

## Tabelas principais
### users
- id (uuid, pk)
- channel_user_id (text, idx)
- channel (text: telegram|web|whatsapp)
- consent_at (timestamptz, null)
- pii_masking_level (int)
- created_at (timestamptz, default now())

### sessions
- id (uuid, pk)
- user_id (uuid, fk users.id)
- started_at (timestamptz, default now())
- last_intent (text, null)
- status (text: active|in_handoff|closed)

### messages
- id (uuid, pk)
- session_id (uuid, fk sessions.id, idx)
- sender (text: user|bot|agent)
- text (text)
- nlu_intent (text, null)
- nlu_conf (numeric, null)
- created_at (timestamptz, default now())

### intents
- name (text, pk)
- description (text)
- policy (jsonb)
- min_confidence (numeric)

### tickets
- id (uuid, pk)
- user_id (uuid, fk users.id)
- session_id (uuid, fk sessions.id)
- status (text: open|in_progress|closed)
- priority (text: low|normal|high)
- external_ref (text, null)
- created_at (timestamptz)

### rpa_jobs
- id (uuid, pk)
- type (text)
- payload_json (jsonb)
- dedupe_key (text, unique, idx)  -- idempotência
- status (text: queued|running|done|failed|deadletter)
- attempts (int)
- created_at (timestamptz)
- finished_at (timestamptz, null)

### kb_docs
- id (uuid, pk)
- title (text)
- source (text)
- chunk (text)
- embedding_vector (vector)  -- pgvector
- created_at (timestamptz)

### audit_logs
- id (uuid, pk)
- actor (text)  -- system|user:{id}|agent:{id}
- action (text)
- target (text)
- ts (timestamptz)
- metadata_json (jsonb)

## Índices recomendados
- messages(session_id, created_at)
- rpa_jobs(dedupe_key), rpa_jobs(status)
- kb_docs(embedding_vector vector_l2_ops)
- users(channel_user_id, channel)

## Retenção & LGPD
- Jobs periódicos para purge (ex.: 180–360 dias)
- Exportação de dados do titular por `scripts/export_user_data.py`
- Mascaramento de PII em logs e visualizações administrativas
