/**
 * Shared Edge Security & Validation Utilities for Cloudflare Pages Functions
 */

const ALLOWED_EXACT_ORIGINS = new Set([
  "https://www.paranjapetownship.com",
  "https://paranjapetownship.com",
]);

const ALLOWED_ORIGIN_PATTERNS = [
  /^https:\/\/[a-z0-9-]+\.mistygreens\.pages\.dev$/i,
  /^https:\/\/[a-z0-9-]+\.paranjapeplots\.pages\.dev$/i,
  /^http:\/\/localhost(:\d+)?$/i,
  /^http:\/\/127\.0\.0\.1(:\d+)?$/i,
];

export function resolveAllowedOrigin(request) {
  const origin = request.headers.get("Origin");
  if (!origin) return "https://www.paranjapetownship.com";
  if (ALLOWED_EXACT_ORIGINS.has(origin)) return origin;
  if (ALLOWED_ORIGIN_PATTERNS.some((re) => re.test(origin))) return origin;
  return null;
}

export function isTrustedOrigin(request) {
  const origin = request.headers.get("Origin");
  if (origin) {
    return resolveAllowedOrigin(request) !== null;
  }
  const referer = request.headers.get("Referer");
  if (referer) {
    try {
      const refOrigin = new URL(referer).origin;
      if (ALLOWED_EXACT_ORIGINS.has(refOrigin)) return true;
      if (ALLOWED_ORIGIN_PATTERNS.some((re) => re.test(refOrigin))) return true;
      return false;
    } catch {
      return false;
    }
  }
  return true;
}

export function apiSecurityHeaders(extra = {}) {
  return {
    "X-Content-Type-Options": "nosniff",
    "Strict-Transport-Security": "max-age=31536000; includeSubDomains; preload",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "X-Permitted-Cross-Domain-Policies": "none",
    ...extra,
  };
}

export function cleanSingleLine(value, maxLen = 120) {
  return String(value ?? "")
    .replace(/[\r\n\t\x00-\x1F\x7F]+/g, " ")
    .trim()
    .slice(0, maxLen);
}

export function validateLeadPayload({ name, phone, email, project, source, honeypot }) {
  if (honeypot && String(honeypot).trim().length > 0) {
    return { ok: false, isSpam: true, error: "Invalid submission." };
  }

  const cleanName = cleanSingleLine(name, 120);
  const rawPhone = cleanSingleLine(phone, 32);
  const digitsOnly = rawPhone.replace(/\D/g, "");
  const cleanEmail = cleanSingleLine(email || "N/A", 160) || "N/A";
  const cleanProject = cleanSingleLine(project || "Paranjape Forest Trails", 160) || "Paranjape Forest Trails";
  const cleanSource = cleanSingleLine(source || "https://www.paranjapetownship.com/", 250) || "https://www.paranjapetownship.com/";

  if (cleanName.length < 2) {
    return { ok: false, isSpam: false, error: "Please enter a valid full name." };
  }
  if (digitsOnly.length < 10 || digitsOnly.length > 15) {
    return { ok: false, isSpam: false, error: "Please enter a valid 10-digit mobile number." };
  }
  if (cleanEmail !== "N/A" && cleanEmail !== "" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(cleanEmail)) {
    return { ok: false, isSpam: false, error: "Please enter a valid email address." };
  }

  return {
    ok: true,
    isSpam: false,
    data: {
      name: cleanName,
      phone: rawPhone,
      email: cleanEmail,
      project: cleanProject,
      source: cleanSource,
    },
  };
}

export async function fetchWithTimeout(url, options = {}, timeoutMs = 8000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    return await fetch(url, { ...options, signal: controller.signal });
  } finally {
    clearTimeout(timer);
  }
}

export async function handleHeadFromGet(getHandler, context) {
  const res = await getHandler(context);
  return new Response(null, { status: res.status, headers: res.headers });
}

export function isPayloadTooLarge(request, maxBytes = 16384) {
  const len = Number(request.headers.get("content-length") || "0");
  return Number.isFinite(len) && len > maxBytes;
}

export async function checkIpBurstLimit(request, maxPerMinute = 12) {
  try {
    if (typeof caches === "undefined" || !caches.default) return false;
    const ip = request.headers.get("CF-Connecting-IP") || request.headers.get("X-Forwarded-For") || "unknown";
    const bucket = Math.floor(Date.now() / 60000);
    const key = new Request(`https://internal-ratelimit.local/ip/${encodeURIComponent(ip)}/${bucket}`);
    const existing = await caches.default.match(key);
    let count = 1;
    if (existing) {
      const data = await existing.json().catch(() => ({ count: 1 }));
      count = (Number(data.count) || 1) + 1;
      if (count > maxPerMinute) return true;
    }
    await caches.default.put(
      key,
      new Response(JSON.stringify({ count }), {
        headers: { "Content-Type": "application/json", "Cache-Control": "public, max-age=60" },
      })
    );
  } catch {
    return false;
  }
  return false;
}

export async function isLeadDuplicate(phone, project) {
  try {
    if (typeof caches === "undefined" || !caches.default) return false;
    const digits = String(phone || "").replace(/\D/g, "");
    const projSlug = String(project || "default").toLowerCase().replace(/[^a-z0-9]+/g, "-").slice(0, 60);
    const key = new Request(`https://internal-dedup.local/lead/${digits}/${projSlug}`);
    return Boolean(await caches.default.match(key));
  } catch {
    return false;
  }
}

export async function markLeadSubmitted(phone, project) {
  try {
    if (typeof caches === "undefined" || !caches.default) return;
    const digits = String(phone || "").replace(/\D/g, "");
    const projSlug = String(project || "default").toLowerCase().replace(/[^a-z0-9]+/g, "-").slice(0, 60);
    const key = new Request(`https://internal-dedup.local/lead/${digits}/${projSlug}`);
    await caches.default.put(
      key,
      new Response("1", { headers: { "Cache-Control": "public, max-age=15" } })
    );
  } catch {
    // Ignore cache write errors
  }
}

export async function checkDuplicateLead(phone, project) {
  const dup = await isLeadDuplicate(phone, project);
  if (dup) return true;
  await markLeadSubmitted(phone, project);
  return false;
}
