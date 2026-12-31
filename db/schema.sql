-- Cloudflare D1 Schema: paranjape-leads-db (be2421bf-473e-411c-9726-add237094e77)
-- Applied in production on 2026-12-31 (APAC / SIN)

CREATE TABLE IF NOT EXISTS leads (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  phone TEXT NOT NULL,
  email TEXT,
  project TEXT NOT NULL,
  whatsapp_optin INTEGER NOT NULL DEFAULT 1,
  source_url TEXT,
  endpoint TEXT NOT NULL,
  ip_country TEXT,
  user_agent TEXT,
  email_status TEXT NOT NULL DEFAULT 'pending',
  email_message_id TEXT,
  email_error TEXT,
  created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_leads_created_at ON leads(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_leads_phone ON leads(phone);
CREATE INDEX IF NOT EXISTS idx_leads_project ON leads(project);
CREATE INDEX IF NOT EXISTS idx_leads_email_status ON leads(email_status);
