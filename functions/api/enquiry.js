// Sovereign Cloudflare Edge Function: Serverless Lead Validation & Routing Engine v2.1
// Target Destination: propsmartrealty@gmail.com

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
  const request = context.request;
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
    let body = {};
    if (contentType.includes("application/json")) {
      try {
        body = await request.json();
      } catch {
        return new Response(
          JSON.stringify({ success: false, error: "Invalid JSON payload." }),
          { status: 400, headers: responseHeaders }
        );
      }
      if (!body || typeof body !== "object" || Array.isArray(body)) {
        return new Response(
          JSON.stringify({ success: false, error: "Invalid JSON payload." }),
          { status: 400, headers: responseHeaders }
        );
      }
    } else if (
      contentType.includes("application/x-www-form-urlencoded") ||
      contentType.includes("multipart/form-data")
    ) {
      const formData = await request.formData();
      for (const [key, value] of formData.entries()) {
        if (typeof value === "string") {
          body[key] = value;
        }
      }
    } else {
      return new Response(
        JSON.stringify({ success: false, error: "Unsupported content type." }),
        { status: 415, headers: responseHeaders }
      );
    }

    const validation = validateLeadPayload({
      name: body.name || body.full_name,
      phone: body.phone || body.mobile,
      email: body.email,
      project: body.project_context || body.project || body.interest,
      source: body.source || request.headers.get("referer"),
      honeypot: body._gotcha || body.website || body.company_url,
    });

    if (validation.isSpam) {
      return new Response(
        JSON.stringify({ success: true, message: "Enquiry received." }),
        { status: 200, headers: responseHeaders }
      );
    }

    if (!validation.ok) {
      return new Response(
        JSON.stringify({ success: false, error: validation.error }),
        { status: 400, headers: responseHeaders }
      );
    }

    const { name, phone, email, project, source } = validation.data;
    const timestamp = new Date().toISOString();

    if (await isLeadDuplicate(phone, project)) {
      return new Response(
        JSON.stringify({ success: true, timestamp, message: "Lead processed & dispatched successfully." }),
        { status: 200, headers: responseHeaders }
      );
    }

    // Direct Dispatch to propsmartrealty@gmail.com
    const dispatchFormData = new FormData();
    dispatchFormData.append("name", name);
    dispatchFormData.append("phone", phone);
    dispatchFormData.append("email", email);
    dispatchFormData.append("project_interest", project);
    dispatchFormData.append("source_url", source);
    dispatchFormData.append("timestamp", timestamp);
    dispatchFormData.append("_subject", `🌟 New Website Lead: ${project} - ${name} (${phone})`);
    dispatchFormData.append("_captcha", "false");

    const upstreamRes = await fetchWithTimeout(
      "https://formsubmit.co/propsmartrealty@gmail.com",
      { method: "POST", body: dispatchFormData },
      8000
    );

    if (!upstreamRes.ok) {
      return new Response(
        JSON.stringify({ success: false, error: "Unable to process enquiry right now. Please try again or message us on WhatsApp." }),
        { status: 502, headers: responseHeaders }
      );
    }

    await markLeadSubmitted(phone, project);

    return new Response(
      JSON.stringify({
        success: true,
        timestamp,
        message: "Lead processed & dispatched successfully.",
      }),
      { status: 200, headers: responseHeaders }
    );
  } catch (err) {
    console.error("Enquiry Edge Error:", err?.message || err);
    return new Response(
      JSON.stringify({ success: false, error: "Unable to process enquiry. Please try again." }),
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
