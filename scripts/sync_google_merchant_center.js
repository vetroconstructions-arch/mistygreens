#!/usr/bin/env node
/**
 * scripts/sync_google_merchant_center.js
 * Programmatically syncs all products from google-merchant-feed.xml (Forest Trails
 * + Blue Ridge) into Google Merchant Center via Content API for Shopping v2.1.
 *
 * Prerequisites:
 *   1. shoppingcontent.googleapis.com enabled in GCP (DONE for project 657035699673)
 *   2. Add your service account email (from service-account.json) as an Admin/Standard
 *      user in Merchant Center -> Settings -> People and access.
 *
 * Usage:
 *   node scripts/sync_google_merchant_center.js
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const ROOT = path.resolve(__dirname, '..');
const SA_PATH = path.join(ROOT, 'service-account.json');
const FEED_PATH = path.join(ROOT, 'google-merchant-feed.xml');

async function getAccessToken(sa) {
  const iat = Math.floor(Date.now() / 1000);
  const header = Buffer.from(JSON.stringify({ alg: 'RS256', typ: 'JWT' })).toString('base64url');
  const payload = Buffer.from(JSON.stringify({
    iss: sa.client_email,
    scope: 'https://www.googleapis.com/auth/content',
    aud: 'https://oauth2.googleapis.com/token',
    exp: iat + 3600,
    iat
  })).toString('base64url');
  const signer = crypto.createSign('RSA-SHA256');
  signer.update(`${header}.${payload}`);
  const sig = signer.sign(sa.private_key, 'base64url');
  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer',
      assertion: `${header}.${payload}.${sig}`
    })
  });
  const data = await res.json();
  if (!data.access_token) throw new Error('OAuth failed: ' + JSON.stringify(data));
  return data.access_token;
}

function unescXml(s) {
  return (s || '')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .trim();
}

function tag(block, name) {
  const m = block.match(new RegExp(`<g:${name}>([\\s\\S]*?)</g:${name}>`));
  return m ? unescXml(m[1]) : '';
}

function parseFeed(xml) {
  const items = [];
  for (const m of xml.matchAll(/<item>([\s\S]*?)<\/item>/g)) {
    const b = m[1];
    const priceRaw = tag(b, 'price').split(/\s+/);
    const addImgs = [...b.matchAll(/<g:additional_image_link>([\s\S]*?)<\/g:additional_image_link>/g)].map(x => unescXml(x[1]));
    items.push({
      offerId: tag(b, 'id'),
      title: tag(b, 'title'),
      description: tag(b, 'description'),
      link: tag(b, 'link'),
      imageLink: tag(b, 'image_link'),
      additionalImageLinks: addImgs,
      contentLanguage: 'en',
      targetCountry: 'IN',
      channel: 'online',
      availability: tag(b, 'availability') === 'in_stock' ? 'in stock' : 'out of stock',
      condition: tag(b, 'condition') || 'new',
      price: { value: priceRaw[0], currency: priceRaw[1] || 'INR' },
      brand: tag(b, 'brand') || 'Paranjape Schemes',
      googleProductCategory: tag(b, 'google_product_category'),
      productTypes: [tag(b, 'product_type')].filter(Boolean),
      mpn: tag(b, 'mpn'),
      identifierExists: tag(b, 'identifier_exists') !== 'no',
      customLabel0: tag(b, 'custom_label_0'),
      customLabel1: tag(b, 'custom_label_1'),
      customLabel2: tag(b, 'custom_label_2'),
      customLabel3: tag(b, 'custom_label_3'),
      customLabel4: tag(b, 'custom_label_4'),
    });
  }
  return items;
}

async function main() {
  if (!fs.existsSync(SA_PATH)) throw new Error('Missing service-account.json');
  const sa = JSON.parse(fs.readFileSync(SA_PATH, 'utf8'));
  const token = await getAccessToken(sa);
  const headers = { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' };

  const authRes = await fetch('https://shoppingcontent.googleapis.com/content/v2.1/accounts/authinfo', { headers });
  const authData = await authRes.json();
  const ids = authData.accountIdentifiers || [];
  const merchantId = ids[0]?.merchantId || ids[0]?.aggregatorId;

  if (!merchantId) {
    console.log('No Merchant Center account linked yet.');
    console.log(`Add "${sa.client_email}" in Merchant Center -> Settings -> People and access, then re-run this script.`);
    process.exit(2);
  }

  const products = parseFeed(fs.readFileSync(FEED_PATH, 'utf8'));
  console.log(`Syncing ${products.length} products to Merchant Center ID: ${merchantId}...`);

  const batchRes = await fetch('https://shoppingcontent.googleapis.com/content/v2.1/products/batch', {
    method: 'POST',
    headers,
    body: JSON.stringify({
      entries: products.map((product, idx) => ({
        batchId: idx + 1,
        merchantId,
        method: 'insert',
        product
      }))
    })
  });
  const result = await batchRes.json();
  const entries = result.entries || [];
  const ok = entries.filter(e => !e.errors).length;
  const fail = entries.filter(e => e.errors);
  console.log(`Done: ${ok} succeeded, ${fail.length} failed.`);
  for (const f of fail.slice(0, 5)) {
    console.log(`  ERR batchId=${f.batchId}:`, JSON.stringify(f.errors.errors || f.errors));
  }
}

main().catch(err => {
  console.error('Merchant sync error:', err.message);
  process.exit(1);
});
