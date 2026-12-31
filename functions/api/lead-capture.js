// Cloudflare Pages Serverless Edge Function: Lead Capture Engine v4.0
// Route: /api/lead-capture
// Storage: Cloudflare D1 (binding: DB -> paranjape-leads-db)
// Email: Cloudflare Email Sending via Service Binding (binding: MAILER -> paranjape-lead-mailer)

import {
  apiSecurityHeaders,
  checkIpBurstLimit,
  isLeadDuplicate,
  isPayloadTooLarge,
  isTrustedOrigin,
  markLeadSubmitted,
  resolveAllowedOrigin,
  validateLeadPayload,
} from "../_lib/security.js";

function buildCorsHeaders(request) {
  const allowedOrigin = resolveAllowedOrigin(request);
  const headers = {
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": "no-store, no-cache, must-revalidate",
    "Vary": "Origin",
  };
  if (allowedOrigin) {
    headers["Access-Control-Allow-Origin"] = allowedOrigin;
  }
  return apiSecurityHeaders(headers);
}

async function persistAndNotify(env, request, lead) {
  const leadId = "LEAD_" + crypto.randomUUID();
  const ipCountry = request.headers.get("CF-IPCountry") || "Unknown";
  const userAgent = (request.headers.get("User-Agent") || "").slice(0, 240);

  let stored = false;
  let emailed = false;
  let messageId = null;
  let emailError = null;

  // 1. Always persist lead to Cloudflare D1 first (zero-loss guarantee)
  if (env?.DB) {
    try {
      await env.DB.prepare(
        `INSERT INTO leads (
          id, name, phone, email, project, whatsapp_optin, source_url,
          endpoint, ip_country, user_agent, email_status, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'pending', ?)`
      )
        .bind(
          leadId,
          lead.name,
          lead.phone,
          lead.email || "N/A",
          lead.project || "Paranjape Forest Trails",
          lead.whatsappOptin ? 1 : 0,
          lead.source || "https://www.paranjapetownship.com/",
          lead.endpoint,
          ipCountry,
          userAgent,
          lead.timestamp
        )
        .run();
      stored = true;
    } catch (dbErr) {
      console.error("D1 insert error:", dbErr?.message || dbErr);
    }
  } else {
    console.error("D1 binding env.DB is not configured.");
  }

  // 2. Dispatch transactional email via Cloudflare Email Sending Service Binding
  if (env?.MAILER && env?.MAILER_SECRET) {
    try {
      const mailRes = await env.MAILER.fetch("https://mailer.internal/send", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-Mailer-Secret": env.MAILER_SECRET,
        },
        body: JSON.stringify({
          leadId,
          name: lead.name,
          phone: lead.phone,
          email: lead.email || "N/A",
          project: lead.project || "Paranjape Forest Trails",
          whatsappOptin: Boolean(lead.whatsappOptin),
          source: lead.source || "https://www.paranjapetownship.com/",
          timestamp: lead.timestamp,
          ipCountry,
        }),
      });
      const mailData = await mailRes.json().catch(() => ({}));
      if (mailRes.ok && mailData.ok) {
        emailed = true;
        messageId = mailData.messageId || null;
      } else {
        emailError = mailData.error || `HTTP ${mailRes.status}`;
        console.error("MAILER dispatch error:", emailError);
      }
    } catch (mailErr) {
      emailError = String(mailErr?.message || mailErr);
      console.error("MAILER exception:", emailError);
    }
  } else {
    emailError = "MAILER binding or MAILER_SECRET missing";
    console.error(emailError);
  }

  // 3. Record email delivery outcome back into D1
  if (stored && env?.DB) {
    try {
      await env.DB.prepare(
        `UPDATE leads SET email_status = ?, email_message_id = ?, email_error = ? WHERE id = ?`
      )
        .bind(emailed ? "sent" : "failed", messageId, emailError, leadId)
        .run();
    } catch (updErr) {
      console.error("D1 email status update error:", updErr?.message || updErr);
    }
  }

  return { leadId, stored, emailed, messageId, emailError };
}

export async function onRequestPost(context) {
  const { request, env } = context;
  const responseHeaders = buildCorsHeaders(request);

  try {
    if (!isTrustedOrigin(request)) {
      return new Response(
        JSON.stringify({ success: false, error: "Origin not permitted." }),
        { status: 403, headers: responseHeaders }
      );
    }

    if (isPayloadTooLarge(request, 16384)) {
      return new Response(
        JSON.stringify({ success: false, error: "Payload too large." }),
        { status: 413, headers: responseHeaders }
      );
    }

    if (await checkIpBurstLimit(request, 12)) {
      return new Response(
        JSON.stringify({ success: false, error: "Too many requests. Please wait a minute." }),
        { status: 429, headers: { ...responseHeaders, "Retry-After": "60" } }
      );
    }

    const contentType = request.headers.get("content-type") || "";
    let rawName = "", rawPhone = "", rawEmail = "N/A", rawProject = "Paranjape Forest Trails";
    let whatsappOptin = true, rawSource = "https://www.paranjapetownship.com/", honeypot = "";
    let timestamp = new Date().toISOString();
    let isHtmlForm = false;

    if (contentType.includes("application/json")) {
      let data;
      try {
        data = await request.json();
      } catch {
        return new Response(
          JSON.stringify({ success: false, error: "Invalid JSON payload." }),
          { status: 400, headers: responseHeaders }
        );
      }
      if (!data || typeof data !== "object" || Array.isArray(data)) {
        return new Response(
          JSON.stringify({ success: false, error: "Invalid JSON payload." }),
          { status: 400, headers: responseHeaders }
        );
      }
      rawName = data.name || data.full_name || "";
      rawPhone = data.phone || data.mobile || "";
      rawEmail = data.email || "N/A";
      rawProject = data.project || data.enclave || data.project_interest || data.interest || "Paranjape Forest Trails";
      whatsappOptin = data.whatsappOptin !== false && data.whatsappOptin !== "NO";
      rawSource = data.source || data.source_url || request.headers.get("referer") || "https://www.paranjapetownship.com/";
      honeypot = data._gotcha || data.website || data.company_url || "";
      timestamp = typeof data.timestamp === "string" ? data.timestamp.slice(0, 40) : timestamp;
    } else if (
      contentType.includes("application/x-www-form-urlencoded") ||
      contentType.includes("multipart/form-data")
    ) {
      isHtmlForm = true;
      const formData = await request.formData();
      rawName = (formData.get("name") || formData.get("full_name") || "").toString();
      rawPhone = (formData.get("phone") || formData.get("mobile") || "").toString();
      rawEmail = (formData.get("email") || "N/A").toString();
      rawProject = (
        formData.get("project") ||
        formData.get("enclave") ||
        formData.get("project_interest") ||
        formData.get("interest") ||
        "Paranjape Forest Trails"
      ).toString();
      whatsappOptin = formData.get("whatsappOptin") !== "NO";
      rawSource = (
        formData.get("source") ||
        formData.get("source_url") ||
        request.headers.get("referer") ||
        "https://www.paranjapetownship.com/"
      ).toString();
      honeypot = (formData.get("_gotcha") || formData.get("website") || formData.get("company_url") || "").toString();
    } else {
      return new Response(
        JSON.stringify({ success: false, error: "Unsupported content type." }),
        { status: 415, headers: responseHeaders }
      );
    }

    const validation = validateLeadPayload({
      name: rawName,
      phone: rawPhone,
      email: rawEmail,
      project: rawProject,
      source: rawSource,
      honeypot,
    });

    if (validation.isSpam) {
      if (isHtmlForm) {
        return Response.redirect("https://www.paranjapetownship.com/thank-you.html", 303);
      }
      return new Response(
        JSON.stringify({ success: true, message: "Enquiry received." }),
        { status: 200, headers: responseHeaders }
      );
    }

    if (!validation.ok) {
      if (isHtmlForm) {
        return new Response(validation.error, {
          status: 400,
          headers: apiSecurityHeaders({ "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" }),
        });
      }
      return new Response(
        JSON.stringify({ success: false, error: validation.error }),
        { status: 400, headers: responseHeaders }
      );
    }

    const { name, phone, email, project, source } = validation.data;

    if (await isLeadDuplicate(phone, project)) {
      if (isHtmlForm) {
        return Response.redirect("https://www.paranjapetownship.com/thank-you.html", 303);
      }
      return new Response(
        JSON.stringify({ success: true, duplicate: true, message: "Lead already received." }),
        { status: 200, headers: responseHeaders }
      );
    }

    const result = await persistAndNotify(env, request, {
      name,
      phone,
      email,
      project,
      whatsappOptin,
      source,
      timestamp,
      endpoint: "/api/lead-capture",
    });

    if (!result.stored && !result.emailed) {
      if (isHtmlForm) {
        return new Response("Unable to save enquiry right now. Please try again or message us on WhatsApp.", {
          status: 502,
          headers: apiSecurityHeaders({ "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" }),
        });
      }
      return new Response(
        JSON.stringify({
          success: false,
          error: "Unable to process enquiry right now. Please try again or message us on WhatsApp.",
        }),
        { status: 502, headers: responseHeaders }
      );
    }

    await markLeadSubmitted(phone, project);

    if (isHtmlForm) {
      return Response.redirect("https://www.paranjapetownship.com/thank-you.html", 303);
    }

    return new Response(
      JSON.stringify({
        success: true,
        leadId: result.leadId,
        stored: result.stored,
        emailed: result.emailed,
        message: "Lead captured & dispatched successfully",
      }),
      { status: 200, headers: responseHeaders }
    );
  } catch (error) {
    console.error("Lead Capture Edge Error:", error?.message || error);
    return new Response(
      JSON.stringify({ success: false, error: "Unable to process request right now." }),
      { status: 500, headers: responseHeaders }
    );
  }
}

export async function onRequestOptions(context) {
  const allowedOrigin = resolveAllowedOrigin(context.request);
  const headers = {
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Max-Age": "86400",
    "Vary": "Origin",
  };
  if (allowedOrigin) {
    headers["Access-Control-Allow-Origin"] = allowedOrigin;
  }
  return new Response(null, {
    status: 204,
    headers: apiSecurityHeaders(headers),
  });
}
