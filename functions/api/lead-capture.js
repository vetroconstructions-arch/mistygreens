// Cloudflare Pages Serverless Edge Function: Lead Capture Engine v3.2
// Route: /api/lead-capture
// Primary Lead Target: propsmartrealty@gmail.com

import {
  apiSecurityHeaders,
  checkDuplicateLead,
  checkIpBurstLimit,
  fetchWithTimeout,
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

export async function onRequestPost(context) {
  const { request } = context;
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

    // 1. Validation & Bot Filtering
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
        JSON.stringify({ success: true, message: "Lead captured & dispatched successfully" }),
        { status: 200, headers: responseHeaders }
      );
    }

    // 2. Dispatch to FormSubmit AJAX Gateway -> propsmartrealty@gmail.com
    const payload = {
      name,
      phone,
      email: email || "N/A",
      project_interest: project || "Paranjape Forest Trails",
      whatsapp_optin: whatsappOptin ? "YES" : "NO",
      source_url: source || "https://www.paranjapetownship.com/",
      timestamp,
      _subject: `🌟 New Website Lead: ${project} - ${name} (${phone})`,
      _captcha: "false",
    };

    const formSubmitRes = await fetchWithTimeout(
      "https://formsubmit.co/ajax/propsmartrealty@gmail.com",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Accept": "application/json",
          "Origin": "https://www.paranjapetownship.com",
          "Referer": "https://www.paranjapetownship.com/",
        },
        body: JSON.stringify(payload),
      },
      8000
    );

    if (!formSubmitRes.ok) {
      console.error("Lead gateway non-OK status:", formSubmitRes.status);
      if (isHtmlForm) {
        return new Response("Unable to process enquiry right now. Please try again or message us on WhatsApp.", {
          status: 502,
          headers: apiSecurityHeaders({ "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" }),
        });
      }
      return new Response(
        JSON.stringify({ success: false, error: "Unable to process enquiry right now. Please try again or message us on WhatsApp." }),
        { status: 502, headers: responseHeaders }
      );
    }

    await markLeadSubmitted(phone, project);

    // If HTML form submission without AJAX, redirect to thank-you page
    if (isHtmlForm) {
      return Response.redirect("https://www.paranjapetownship.com/thank-you.html", 303);
    }

    return new Response(
      JSON.stringify({ success: true, message: "Lead captured & dispatched successfully" }),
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
