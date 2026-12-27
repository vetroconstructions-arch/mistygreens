/**
 * Network Error Logging (NEL) & Reporting API Endpoint
 * Handles browser performance, CSP, and network error telemetry reports.
 */

import { apiSecurityHeaders } from "../_lib/security.js";

export async function onRequestPost(context) {
  const contentLength = Number(context.request.headers.get("content-length") || "0");
  if (contentLength > 65536) {
    return new Response(null, {
      status: 413,
      headers: apiSecurityHeaders({ "Cache-Control": "no-store" }),
    });
  }

  return new Response(null, {
    status: 204,
    headers: apiSecurityHeaders({
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Cache-Control": "no-store",
    }),
  });
}

export async function onRequestOptions() {
  return new Response(null, {
    status: 204,
    headers: apiSecurityHeaders({
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Access-Control-Max-Age": "86400",
    }),
  });
}
