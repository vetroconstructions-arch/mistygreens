// Cloudflare Pages Serverless Edge Function: Read-Only Lead Export API
// Route: GET /api/leads (?limit=100&format=json|csv&status=sent|failed|pending)
// Auth: Authorization: Bearer <LEADS_ADMIN_TOKEN> (timing-safe comparison)

import { apiSecurityHeaders } from "../_lib/security.js";

function timingSafeEqual(a, b) {
  const enc = new TextEncoder();
  const ab = enc.encode(String(a || ""));
  const bb = enc.encode(String(b || ""));
  const maxLen = Math.max(ab.length, bb.length);
  let diff = ab.length ^ bb.length;
  for (let i = 0; i < maxLen; i++) {
    diff |= (ab[i] || 0) ^ (bb[i] || 0);
  }
  return diff === 0;
}

function csvCell(val) {
  const s = String(val ?? "");
  const safe = /^[=+\-@\t\r]/.test(s) ? "'" + s : s;
  return `"${safe.replace(/"/g, '""')}"`;
}

export async function onRequestGet(context) {
  const { request, env } = context;
  const jsonHeaders = apiSecurityHeaders({
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "no-store, no-cache, must-revalidate",
  });

  if (!env?.LEADS_ADMIN_TOKEN) {
    return new Response(
      JSON.stringify({ success: false, error: "LEADS_ADMIN_TOKEN is not configured." }),
      { status: 503, headers: jsonHeaders }
    );
  }

  const auth = request.headers.get("Authorization") || "";
  const token = auth.startsWith("Bearer ") ? auth.slice(7).trim() : "";
  if (!token || !timingSafeEqual(token, env.LEADS_ADMIN_TOKEN)) {
    return new Response(
      JSON.stringify({ success: false, error: "Unauthorized." }),
      { status: 401, headers: jsonHeaders }
    );
  }

  if (!env?.DB) {
    return new Response(
      JSON.stringify({ success: false, error: "D1 binding env.DB is not configured." }),
      { status: 503, headers: jsonHeaders }
    );
  }

  try {
    const url = new URL(request.url);
    const limitParam = Number(url.searchParams.get("limit") || "100");
    const limit = Number.isFinite(limitParam) ? Math.min(Math.max(Math.trunc(limitParam), 1), 1000) : 100;
    const format = (url.searchParams.get("format") || "json").toLowerCase();
    const statusFilter = url.searchParams.get("status");

    let stmt;
    if (statusFilter && ["sent", "failed", "pending"].includes(statusFilter)) {
      stmt = env.DB.prepare(
        `SELECT id, name, phone, email, project, whatsapp_optin, source_url,
                endpoint, ip_country, email_status, email_message_id, email_error, created_at
         FROM leads WHERE email_status = ? ORDER BY created_at DESC LIMIT ?`
      ).bind(statusFilter, limit);
    } else {
      stmt = env.DB.prepare(
        `SELECT id, name, phone, email, project, whatsapp_optin, source_url,
                endpoint, ip_country, email_status, email_message_id, email_error, created_at
         FROM leads ORDER BY created_at DESC LIMIT ?`
      ).bind(limit);
    }

    const { results = [] } = await stmt.all();

    if (format === "csv") {
      const cols = [
        "id",
        "created_at",
        "name",
        "phone",
        "email",
        "project",
        "whatsapp_optin",
        "source_url",
        "endpoint",
        "ip_country",
        "email_status",
        "email_message_id",
        "email_error",
      ];
      const rows = [
        cols.join(","),
        ...results.map((r) => cols.map((c) => csvCell(r[c])).join(",")),
      ];
      return new Response(rows.join("\n"), {
        status: 200,
        headers: apiSecurityHeaders({
          "Content-Type": "text/csv; charset=utf-8",
          "Content-Disposition": `attachment; filename="paranjape-leads-${new Date().toISOString().slice(0, 10)}.csv"`,
          "Cache-Control": "no-store, no-cache, must-revalidate",
        }),
      });
    }

    return new Response(
      JSON.stringify({ success: true, count: results.length, leads: results }),
      { status: 200, headers: jsonHeaders }
    );
  } catch (err) {
    console.error("Leads export error:", err?.message || err);
    return new Response(
      JSON.stringify({ success: false, error: "Unable to query leads." }),
      { status: 500, headers: jsonHeaders }
    );
  }
}
