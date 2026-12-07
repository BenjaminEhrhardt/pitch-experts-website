// Pitch Experts – Worker vor der statischen Website.
// Alles unter /api/ wird hier beantwortet, alles andere kommt aus dem Ordner site/.

const MAILBOX = { training: "training@pitch-experts.com", kurs: "training@pitch-experts.com" };
const DEFAULT_MAILBOX = "hello@pitch-experts.com";
const TOPICS = ["training", "kurs", "vorlage", "praesentation", "event", "sonstiges"];
const ORDER = ["vorname", "nachname", "email", "telefon", "unternehmen", "kurs", "umfang", "termin", "anzahl", "ustid", "adresse", "agb", "b2b",
  "teilnehmer", "format", "sprache", "zeitraum", "tool", "ci", "bis", "anlass", "deadline", "eventdatum", "nachricht"];
const FALLBACK_LABEL = { vorname: "Vorname", nachname: "Nachname", email: "E-Mail", telefon: "Telefon", unternehmen: "Unternehmen", nachricht: "Nachricht", b2b: "Bucht als Unternehmen", agb: "Teilnahmebedingungen akzeptiert" };

const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const clean = (v, max = 4000) => String(v ?? "").replace(/\r/g, "").trim().slice(0, max);
const json = (body, status = 200) => Response.json(body, { status, headers: { "Cache-Control": "no-store" } });

async function sendMail(env, mail) {
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify(mail),
  });
  if (!r.ok) throw new Error(`resend ${r.status}: ${(await r.text()).slice(0, 300)}`);
}

async function contact(request, env) {
  if (request.method !== "POST") return json({ ok: false, error: "method" }, 405);
  const origin = request.headers.get("Origin");
  if (origin && new URL(origin).host !== new URL(request.url).host) return json({ ok: false, error: "origin" }, 403);
  let d;
  try { d = await request.json(); } catch { return json({ ok: false, error: "json" }, 400); }
  if (!d || typeof d !== "object") return json({ ok: false, error: "json" }, 400);
  if (clean(d.website)) return json({ ok: true }); // Honeypot: Bots bekommen ein stilles OK

  const thema = TOPICS.includes(d.thema) ? d.thema : "sonstiges";
  const email = clean(d.email, 200);
  if (!clean(d.vorname) || !clean(d.nachname) || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || !d.datenschutz)
    return json({ ok: false, error: "fields" }, 400);
  if (thema === "kurs" && (!clean(d.adresse) || !clean(d.kurs) || !(d.agb || d.b2b)))
    return json({ ok: false, error: "fields" }, 400);
  if (!env.RESEND_API_KEY) return json({ ok: false, error: "mail_not_configured" }, 503);

  const en = d.lang === "en";
  const labels = d._labels && typeof d._labels === "object" ? d._labels : {};
  const rows = [];
  for (const k of ORDER) {
    let v = d[k];
    if (k === "b2b") v = v ? "Ja" : "";
    v = clean(v);
    if (!v) continue;
    rows.push([clean(labels[k] || FALLBACK_LABEL[k] || k, 80), v]);
  }
  const themaLabel = clean(d.thema_label, 80) || thema;
  const name = `${clean(d.vorname, 80)} ${clean(d.nachname, 80)}`;
  const mailbox = MAILBOX[thema] || DEFAULT_MAILBOX;
  const from = `Pitch Experts <${mailbox}>`;
  const meta = [["Sprache", en ? "Englisch" : "Deutsch"], ["Seite", clean(d.seite, 200)], ["Herkunft", clean(d.herkunft, 300)]].filter((r) => r[1]);

  const table = (rs) => `<table style="border-collapse:collapse;font:15px/1.5 Arial,sans-serif">${rs.map(([a, b]) =>
    `<tr><td style="padding:6px 16px 6px 0;color:#666;vertical-align:top;white-space:nowrap">${esc(a)}</td><td style="padding:6px 0;white-space:pre-wrap">${esc(b)}</td></tr>`).join("")}</table>`;
  const text = (rs) => rs.map(([a, b]) => `${a}: ${b}`).join("\n");

  // 1) Anfrage an das Postfach
  await sendMail(env, {
    from, to: [mailbox], reply_to: email,
    subject: `${thema === "kurs" ? "Kursbuchung" : "Anfrage"}: ${themaLabel} – ${name}${clean(d.unternehmen, 80) ? ", " + clean(d.unternehmen, 80) : ""}`,
    html: `<div style="font:15px/1.5 Arial,sans-serif;color:#1B1B1E"><p><strong>${esc(themaLabel)}</strong></p>${table(rows)}<p style="color:#888;font-size:13px;margin-top:20px">${esc(text(meta)).replace(/\n/g, " · ")}</p></div>`,
    text: `${themaLabel}\n\n${text(rows)}\n\n${text(meta)}`,
  });

  // 2) Bestätigung an den Absender (scheitert sie, gilt die Anfrage trotzdem als angekommen)
  try {
    const hi = en ? `Hello ${clean(d.vorname, 80)},` : `Hallo ${clean(d.vorname, 80)},`;
    const body = en
      ? (thema === "kurs"
        ? "thank you for your booking request. We will confirm the date and send you the invoice, usually within one working day."
        : "thank you for your message. We will get back to you, usually within one working day.")
      : (thema === "kurs"
        ? "danke für deine Buchungsanfrage. Wir bestätigen dir den Termin und schicken dir die Rechnung, in der Regel innerhalb eines Werktags."
        : "danke für deine Nachricht. Wir melden uns, in der Regel innerhalb eines Werktags.");
    const sum = en ? "Your details:" : "Deine Angaben:";
    const bye = en ? "Best regards\nBenjamin Ehrhardt\nPitch Experts" : "Viele Grüße\nBenjamin Ehrhardt\nPitch Experts";
    await sendMail(env, {
      from, to: [email], reply_to: mailbox,
      subject: en ? "We have received your message" : "Wir haben deine Nachricht erhalten",
      html: `<div style="font:15px/1.6 Arial,sans-serif;color:#1B1B1E"><p>${esc(hi)}</p><p>${esc(body)}</p><p style="color:#666">${esc(sum)}</p>${table(rows)}<p style="white-space:pre-line">${esc(bye)}</p></div>`,
      text: `${hi}\n\n${body}\n\n${sum}\n${text(rows)}\n\n${bye}`,
    });
  } catch (e) { console.error("confirmation failed", e); }

  return json({ ok: true });
}

// ---------- Kursbuchung mit Stripe ----------
// Öffentliche Kursdaten. Die Teams-Links stehen NICHT hier, sondern im Secret TEAMS_IDS (JSON: Termin -> Meeting-IDs je Session).
const COURSES = {
  essentials: { de: "PowerPoint Essentials", en: "PowerPoint Essentials", price: 49800, page: ["/praesentationstraining/powerpoint-schulung", "/en/presentation-training/powerpoint-essentials"] },
  slidewriting: { de: "Slidewriting", en: "Slidewriting", price: 49800, page: ["/praesentationstraining/slidewriting", "/en/presentation-training/slidewriting"] },
  daten: { de: "Daten & Diagramme", en: "Data & Charts", price: 49800, page: ["/praesentationstraining/data-storytelling", "/en/presentation-training/data-storytelling"] },
  storylining: { de: "Storylining", en: "Storylining", price: 64900, page: ["/praesentationstraining/storylining", "/en/presentation-training/storylining"] },
  storytelling: { de: "Storytelling", en: "Storytelling", price: 64900, page: ["/praesentationstraining/storytelling-workshop", "/en/presentation-training/storytelling-workshop"] },
  online: { de: "Online präsentieren", en: "Presenting online", price: 24900, page: ["/praesentationstraining/online-praesentieren", "/en/presentation-training/presenting-online"] },
};
// Termine wurden am 6.12.2026 verschoben; TEAMS_IDS (Cloudflare) nutzt noch die alten Schlüssel.
const TEAMS_ALIAS = {"essentials-2027-02-16": "essentials-2027-04-06", "slidewriting-2027-02-24": "slidewriting-2027-04-14", "daten-2027-02-19": "daten-2027-04-20", "storylining-2027-02-23": "storylining-2027-04-28", "online-2027-02-26": "online-2027-04-27", "storytelling-2027-03-03": "storytelling-2027-05-05"};
const TERMINE = {"essentials-2027-02-16":{"s":[["2027-02-16T09:00","2027-02-16T10:30","E1"],["2027-02-16T15:30","2027-02-16T17:00","E2"]]},"slidewriting-2027-02-24":{"s":[["2027-02-24T09:00","2027-02-24T10:30","S1"],["2027-02-24T15:30","2027-02-24T17:00","S2"]]},"daten-2027-02-19":{"s":[["2027-02-19T09:00","2027-02-19T10:30","D1"],["2027-02-19T15:30","2027-02-19T17:00","D2"]]},"storylining-2027-02-23":{"s":[["2027-02-23T09:00","2027-02-23T12:00","L1+L2"],["2027-02-23T15:00","2027-02-23T16:30","L3"]]},"online-2027-02-26":{"s":[["2027-02-26T15:30","2027-02-26T17:00","O1"]]},"storytelling-2027-03-03":{"s":[["2027-03-03T09:00","2027-03-03T12:00","T1+T2"],["2027-03-03T15:00","2027-03-03T16:30","T3"]]},"essentials-2027-06-08":{"s":[["2027-06-08T09:00","2027-06-08T10:30","E1"],["2027-06-08T15:30","2027-06-08T17:00","E2"]]},"slidewriting-2027-06-16":{"s":[["2027-06-16T09:00","2027-06-16T10:30","S1"],["2027-06-16T15:30","2027-06-16T17:00","S2"]]},"daten-2027-06-22":{"s":[["2027-06-22T09:00","2027-06-22T10:30","D1"],["2027-06-22T15:30","2027-06-22T17:00","D2"]]},"storylining-2027-06-23":{"s":[["2027-06-23T09:00","2027-06-23T12:00","L1+L2"],["2027-06-23T15:00","2027-06-23T16:30","L3"]]},"online-2027-06-29":{"s":[["2027-06-29T15:30","2027-06-29T17:00","O1"]]},"storytelling-2027-06-30":{"s":[["2027-06-30T09:00","2027-06-30T12:00","T1+T2"],["2027-06-30T15:00","2027-06-30T16:30","T3"]]}};
const MAX_SEATS = 20;
const MONTHS_DE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];
const MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const fmtDate = (iso, en) => { const [y, m, d] = iso.slice(0, 10).split("-").map(Number); return en ? `${d} ${MONTHS_EN[m - 1]} ${y}` : `${d}. ${MONTHS_DE[m - 1]} ${y}`; };
const fmtTime = (iso) => iso.slice(11, 16);

function courseKey(name) {
  const n = String(name || "").toLowerCase();
  for (const [k, c] of Object.entries(COURSES)) if (n === c.de.toLowerCase() || n === c.en.toLowerCase()) return k;
  return null;
}
function terminKey(course, label) {
  const l = String(label || "").trim().toLowerCase();
  for (const k of Object.keys(TERMINE)) {
    if (!k.startsWith(course + "-")) continue;
    const iso = k.slice(course.length + 1);
    if (fmtDate(iso, false).toLowerCase() === l || fmtDate(iso, true).toLowerCase() === l) return k;
  }
  return null;
}

// Berliner Ortszeit -> UTC (Sommerzeit: letzter Sonntag im März bis letzter Sonntag im Oktober)
function berlinToUtc(local) {
  const [y, mo, d, h, mi] = local.match(/\d+/g).map(Number);
  const lastSun = (m) => { const t = new Date(Date.UTC(y, m + 1, 0)); return t.getUTCDate() - t.getUTCDay(); };
  const t = Date.UTC(y, mo - 1, d, h, mi);
  const dstStart = Date.UTC(y, 2, lastSun(2), 2), dstEnd = Date.UTC(y, 9, lastSun(9), 3);
  return new Date(t - ((t >= dstStart && t < dstEnd) ? 2 : 1) * 3600000);
}
const icsTime = (dt) => dt.toISOString().replace(/[-:]/g, "").slice(0, 15) + "Z";

async function stripe(env, path, params) {
  const body = new URLSearchParams();
  const add = (pre, v) => {
    if (v === undefined || v === null) return;
    if (typeof v === "object") { for (const [k, x] of Object.entries(v)) add(pre ? `${pre}[${k}]` : k, x); }
    else body.append(pre, String(v));
  };
  add("", params);
  const r = await fetch("https://api.stripe.com/v1/" + path, {
    method: params ? "POST" : "GET",
    headers: { Authorization: `Bearer ${env.STRIPE_SECRET_KEY}`, ...(params ? { "Content-Type": "application/x-www-form-urlencoded" } : {}) },
    body: params ? body : undefined,
  });
  const j = await r.json();
  if (!r.ok) throw new Error(`stripe ${r.status}: ${JSON.stringify(j).slice(0, 300)}`);
  return j;
}

// Belegte Plätze je Termin aus Stripe (erfolgreiche Zahlungen, Menge = Betrag / Einzelpreis)
async function bookedSeats(env, tk) {
  const ck = tk.slice(0, -11); const c = COURSES[ck]; if (!c) return 0;
  const q = encodeURIComponent(`status:'succeeded' AND metadata['termin']:'${tk}'`);
  let n = 0, page = "";
  for (let i = 0; i < 5; i++) {
    const r = await stripe(env, `payment_intents/search?limit=100&expand[]=data.latest_charge&query=${q}${page ? "&page=" + page : ""}`);
    for (const pi of r.data || []) { const ch = pi.latest_charge && typeof pi.latest_charge === "object" ? pi.latest_charge : null; if (ch && ch.refunded) continue; n += Math.round((pi.amount_received || pi.amount || 0) / c.price); }
    if (!r.has_more || !r.next_page) break; page = encodeURIComponent(r.next_page);
  }
  return n;
}
async function seats(request, env) {
  if (!env.STRIPE_SECRET_KEY) return json({ ok: false }, 503);
  const cache = caches.default; const key = new Request(new URL("/api/plaetze", request.url).toString());
  const hit = await cache.match(key); if (hit) return hit;
  const out = {};
  await Promise.all(Object.keys(TERMINE).map(async (tk) => { const ck = tk.slice(0, -11); const c = COURSES[ck]; let f = null; try { f = Math.max(0, MAX_SEATS - await bookedSeats(env, tk)); } catch {} out[tk] = { frei: f, kurs: [c.de, c.en], datum: [fmtDate(tk.slice(-10), false), fmtDate(tk.slice(-10), true)] }; }));
  const res = new Response(JSON.stringify({ ok: true, frei: out }), { headers: { "Content-Type": "application/json", "Cache-Control": "public, max-age=60" } });
  await cache.put(key, res.clone()); return res;
}

const INVOICE_FOOTER_DE = "Pitch Experts Kft. · Király utca 26, 1061 Budapest, Ungarn · Geschäftsführer: Benjamin Ehrhardt\nSteuernummer: 32976764-2-42 · USt-IdNr.: HU32976764\nFragen zur Rechnung: billing@pitch-experts.com";
const INVOICE_FOOTER_EN = "Pitch Experts Kft. · Király utca 26, 1061 Budapest, Hungary · Managing Director: Benjamin Ehrhardt\nTax number: 32976764-2-42 · VAT ID: HU32976764\nQuestions about this invoice: billing@pitch-experts.com";
async function checkout(request, env) {
  if (request.method !== "POST") return json({ ok: false, error: "method" }, 405);
  if (!env.STRIPE_SECRET_KEY) return json({ ok: false, error: "not_configured" }, 503);
  let d; try { d = await request.json(); } catch { return json({ ok: false, error: "json" }, 400); }
  const en = d.lang === "en";
  const ck = courseKey(d.kurs); const tk = ck && terminKey(ck, d.termin);
  if (!ck || !tk) return json({ ok: false, error: "termin" }, 400);
  const c = COURSES[ck]; const t = TERMINE[tk];
  const origin = new URL(request.url).origin; const page = origin + c.page[en ? 1 : 0];
  const times = t.s.map((s) => `${fmtTime(s[0])}–${fmtTime(s[1])}`).join(en ? " and " : " und ");
  let free = MAX_SEATS; try { free = MAX_SEATS - await bookedSeats(env, tk); } catch (e) { console.log("seats", e.message); }
  if (free <= 0) return json({ ok: false, error: "ausgebucht" }, 409);
  const terms = origin + (en ? "/en/terms" : "/teilnahmebedingungen");
  const session = await stripe(env, "checkout/sessions", {
    mode: "payment",
    locale: en ? "en" : "de",
    line_items: { 0: {
      quantity: 1,
      adjustable_quantity: free > 1 ? { enabled: true, minimum: 1, maximum: Math.min(MAX_SEATS, free) } : { enabled: false },
      price_data: { currency: "eur", unit_amount: c.price, tax_behavior: "exclusive",
        product_data: { name: `${en ? c.en : c.de} – ${en ? "Live online course" : "Live-Online-Kurs"}`,
          description: `${fmtDate(tk.slice(-10), en)}, ${times} ${en ? "(CET/CEST), Microsoft Teams" : "Uhr, Microsoft Teams"}` } },
    } },
    billing_address_collection: "required",
    tax_id_collection: { enabled: true },
    custom_fields: { 0: { key: "teilnehmer", label: { type: "custom", custom: en ? "Participant (first and last name)" : "Teilnehmer (Vor- und Nachname)" }, type: "text" } },
    invoice_creation: { enabled: true, invoice_data: { description: `${en ? c.en : c.de}, ${fmtDate(tk.slice(-10), en)}`, footer: en ? INVOICE_FOOTER_EN : INVOICE_FOOTER_DE, metadata: { termin: tk } } },
    consent_collection: { terms_of_service: "required" },
    custom_text: { terms_of_service_acceptance: { message: en
      ? `I accept the [terms of participation](${terms}) and have read the information on the right of withdrawal. If the course starts within the withdrawal period, I request that it begins as scheduled.`
      : `Ich akzeptiere die [Teilnahmebedingungen](${terms}) und habe die Widerrufsbelehrung gelesen. Beginnt der Kurs innerhalb der Widerrufsfrist, verlange ich, dass er wie geplant stattfindet.` },
      submit: { message: en
      ? "Free cancellation up to 14 days before the course, after that the full price is due. You can always send a substitute or move once to a later date free of charge. The course runs with at least 5 participants."
      : "Kostenlose Stornierung bis 14 Tage vor dem Kurs, danach ist der volle Preis fällig. Eine Ersatzperson oder eine einmalige Umbuchung ist immer kostenlos. Der Kurs findet ab 5 Teilnehmenden statt." } },
    metadata: { termin: tk, kurs: ck, lang: en ? "en" : "de" },
    payment_intent_data: { description: `${c.de} ${tk.slice(-10)}`, metadata: { termin: tk } },
    success_url: page + "?buchung=ok",
    cancel_url: page,
  });
  return json({ ok: true, url: session.url });
}

async function verifyStripe(request, secret) {
  const sig = request.headers.get("Stripe-Signature") || "";
  const body = await request.text();
  const parts = Object.fromEntries(sig.split(",").map((p) => p.split("=")).filter((p) => p.length === 2).map(([a, b]) => [a, b]));
  const v1 = sig.split(",").filter((p) => p.startsWith("v1=")).map((p) => p.slice(3));
  if (!parts.t || !v1.length) return null;
  if (Math.abs(Date.now() / 1000 - Number(parts.t)) > 600) return null;
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(`${parts.t}.${body}`));
  const hex = [...new Uint8Array(mac)].map((b) => b.toString(16).padStart(2, "0")).join("");
  return v1.includes(hex) ? JSON.parse(body) : null;
}

function teamsUrl(id) {
  return `https://teams.microsoft.com/l/meetup-join/19%3ameeting_${id}%40thread.v2/0?context=%7b%22Tid%22%3a%223d5a9a67-ba9d-41ec-916f-3ce911e34359%22%2c%22Oid%22%3a%2285c264bb-4b11-49ba-85ee-5ad5932322d9%22%7d`;
}

async function sendBooking(env, s) {
  const tk = s.metadata && s.metadata.termin; const t = TERMINE[tk]; if (!t) throw new Error("unknown termin " + tk);
  const ck = s.metadata.kurs; const c = COURSES[ck]; const en = s.metadata.lang === "en";
  const ids = JSON.parse(env.TEAMS_IDS || "{}")[TEAMS_ALIAS[tk] || tk] || [];
  const cd = s.customer_details || {}; const email = cd.email;
  const name = ((s.custom_fields || []).find((f) => f.key === "teilnehmer") || {}).text?.value || cd.individual_name || "";
  const company = ((s.custom_fields || []).find((f) => f.key === "unternehmen") || {}).text?.value || cd.business_name || ((cd.tax_ids || []).length ? cd.name : "") || "";
  let qty = 1;
  try { const li = await stripe(env, `checkout/sessions/${s.id}/line_items`); qty = li.data?.[0]?.quantity || 1; } catch (e) { console.error(e); }
  const title = en ? c.en : c.de;
  const sessions = t.s.map((x, i) => ({ start: x[0], end: x[1], modul: x[2], url: ids[i] ? teamsUrl(ids[i]) : "" }));
  const lines = sessions.map((x) => `${fmtDate(x.start, en)}, ${fmtTime(x.start)}–${fmtTime(x.end)}${en ? " (CET/CEST)" : " Uhr"} · ${x.modul}`);

  const ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Pitch Experts//Kurs//DE", "METHOD:PUBLISH",
    ...sessions.flatMap((x, i) => ["BEGIN:VEVENT", `UID:${tk}-${i}@pitch-experts.com`, `DTSTAMP:${icsTime(new Date())}`,
      `DTSTART:${icsTime(berlinToUtc(x.start))}`, `DTEND:${icsTime(berlinToUtc(x.end))}`,
      `SUMMARY:Pitch Experts – ${title} (${x.modul})`, `LOCATION:Microsoft Teams`,
      `DESCRIPTION:${(en ? "Join on Microsoft Teams: " : "Teilnehmen über Microsoft Teams: ") + x.url}`, `URL:${x.url}`, "END:VEVENT"]),
    "END:VCALENDAR"].map((l) => { const out = []; let x = l; while (x.length > 74) { out.push(x.slice(0, 74)); x = " " + x.slice(74); } out.push(x); return out.join("\r\n"); }).join("\r\n");
  const b64 = btoa(unescape(encodeURIComponent(ics)));

  const hi = en ? `Hello${name ? " " + name.split(" ")[0] : ""},` : `Hallo${name ? " " + name.split(" ")[0] : ""},`;
  const intro = en
    ? `thank you for booking ${title}. Your payment has arrived. Here are the dates and the Teams links. The calendar file is attached.`
    : `danke für deine Buchung von ${title}. Deine Zahlung ist angekommen. Hier sind die Termine und die Teams-Links. Die Kalenderdatei hängt an.`;
  const seats = qty > 1 ? (en ? `You booked ${qty} seats. Please forward this email to the other participants.` : `Du hast ${qty} Plätze gebucht. Bitte leite diese Mail an die anderen Teilnehmenden weiter.`) : "";
  const prep = en
    ? "You need PowerPoint on your computer for the exercises. We will send you the exercise template a few days before the course. You will receive the invoice from Stripe in a separate email."
    : "Für die Übungen brauchst du PowerPoint auf deinem Rechner. Die Übungsvorlage schicken wir dir ein paar Tage vor dem Kurs. Die Rechnung bekommst du von Stripe in einer eigenen Mail.";
  const bye = en ? "Best regards\nBenjamin Ehrhardt\nPitch Experts" : "Viele Grüße\nBenjamin Ehrhardt\nPitch Experts";
  const linkHtml = sessions.map((x, i) => `<p style="margin:0 0 12px"><strong>${esc(lines[i])}</strong><br>${x.url ? `<a href="${esc(x.url)}">${en ? "Join on Microsoft Teams" : "Über Microsoft Teams teilnehmen"}</a>` : (en ? "Link follows" : "Link folgt")}</p>`).join("");
  const from = `Pitch Experts <training@pitch-experts.com>`;
  await sendMail(env, {
    from, to: [email], reply_to: "training@pitch-experts.com",
    subject: en ? `Your booking: ${title}, ${fmtDate(sessions[0].start, true)}` : `Deine Buchung: ${title}, ${fmtDate(sessions[0].start, false)}`,
    html: `<div style="font:15px/1.6 Arial,sans-serif;color:#1B1B1E"><p>${esc(hi)}</p><p>${esc(intro)}</p>${linkHtml}${seats ? `<p>${esc(seats)}</p>` : ""}<p>${esc(prep)}</p><p style="white-space:pre-line">${esc(bye)}</p></div>`,
    text: `${hi}\n\n${intro}\n\n${sessions.map((x, i) => lines[i] + "\n" + x.url).join("\n\n")}\n\n${seats ? seats + "\n\n" : ""}${prep}\n\n${bye}`,
    attachments: [{ filename: `${ck}-${tk.slice(-10)}.ics`, content: b64 }],
  });
  await sendMail(env, {
    from, to: ["training@pitch-experts.com"], reply_to: email,
    subject: `Bezahlte Buchung: ${c.de} ${fmtDate(tk.slice(-10), false)} – ${qty} Platz/Plätze – ${company || name}`,
    text: `Kurs: ${c.de}\nTermin: ${lines.join(" | ")}\nPlätze: ${qty}\nName: ${name}\nE-Mail: ${email}\nUnternehmen: ${company}\nBetrag: ${(s.amount_total / 100).toFixed(2)} ${String(s.currency).toUpperCase()}\nStripe: ${s.id}${s.livemode ? "" : "\n(Testmodus)"}`,
  });
}

async function stripeWebhook(request, env) {
  if (!env.STRIPE_WEBHOOK_SECRET) return json({ ok: false, error: "not_configured" }, 503);
  const ev = await verifyStripe(request, env.STRIPE_WEBHOOK_SECRET);
  if (!ev) return json({ ok: false, error: "signature" }, 400);
  const s = ev.data && ev.data.object;
  if ((ev.type === "checkout.session.completed" && s.payment_status === "paid") || ev.type === "checkout.session.async_payment_succeeded") {
    await sendBooking(env, s);
  }
  return json({ ok: true });
}

// ---------- Kostenlose Vorlagen: Double-Opt-in und Download ----------
const DL_DIR = "dl-29e8d2c1cb7a5c0380c9f740";
const TOOLBOXES = {
  "The Ultimate Chart Collection": { slug: "ultimate-chart-collection", parts: 2, file: "Pitch Experts - The Ultimate Chart Collection.pptx", page: ["/powerpoint-vorlagen/ultimate-chart-vorlage", "/en/presentation-templates/ultimate-chart-template-for-powerpoint"] },
  "Financial Reporting": { slug: "financial-reporting", parts: 1, file: "Pitch Experts - Financial Reporting.pptx", page: ["/powerpoint-vorlagen/financial-reporting", "/en/presentation-templates/financial-reporting"] },
  "Process Charts": { slug: "process-charts", parts: 1, file: "Pitch Experts - Process Charts.pptx", page: ["/powerpoint-vorlagen/prozessdiagramm", "/en/presentation-templates/process-flow-chart"] },
  "Gantt Charts": { slug: "gantt-charts", parts: 1, file: "Pitch Experts - Gantt Charts.pptx", page: ["/powerpoint-vorlagen/gantt-diagramm", "/en/presentation-templates/gantt-chart"] },
  "Consulting Toolbox": { slug: "consulting-toolbox", parts: 1, file: "Pitch Experts - Consulting Toolbox.pptx", page: ["/powerpoint-vorlagen/consulting-toolbox", "/en/presentation-templates/consulting-toolbox"] },
  "Change Management": { slug: "change-management", parts: 1, file: "Pitch Experts - Change Management.pptx", page: ["/powerpoint-vorlagen/change-management", "/en/presentation-templates/change-management"] },
  "OKR Toolbox": { slug: "okr-toolbox", parts: 2, file: "Pitch Experts - OKR Toolbox.pptx", page: ["/powerpoint-vorlagen/objectives-and-key-results", "/en/presentation-templates/okr"] },
  "HR Management": { slug: "hr-management", parts: 1, file: "Pitch Experts - HR Management.pptx", page: ["/powerpoint-vorlagen/hr-management", "/en/presentation-templates/hr-management"] },
};
const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const encPayload = (o) => b64u(new TextEncoder().encode(JSON.stringify(o)));
const decPayload = (s) => JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0))));
async function sign(env, data) {
  const secret = env.DOWNLOAD_SECRET || ("dl:" + (env.RESEND_API_KEY || ""));
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64u(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(data))).slice(0, 32);
}
async function signedUrl(env, origin, path, payload) {
  const p = encPayload(payload); return `${origin}${path}?p=${p}&s=${await sign(env, path + "|" + p)}`;
}
async function readSigned(env, url) {
  const p = url.searchParams.get("p") || "", s = url.searchParams.get("s") || "";
  if (!p || !s || s !== await sign(env, url.pathname + "|" + p)) return null;
  try { return decPayload(p); } catch { return null; }
}

async function downloadRequest(request, env) {
  if (request.method !== "POST") return json({ ok: false, error: "method" }, 405);
  const origin = request.headers.get("Origin");
  if (origin && new URL(origin).host !== new URL(request.url).host) return json({ ok: false, error: "origin" }, 403);
  let d; try { d = await request.json(); } catch { return json({ ok: false, error: "json" }, 400); }
  if (clean(d.website)) return json({ ok: true });
  const email = clean(d.email, 200); const tb = TOOLBOXES[clean(d.vorlage, 80)] ? clean(d.vorlage, 80) : null;
  if (!clean(d.vorname) || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || !tb) return json({ ok: false, error: "fields" }, 400);
  if (!env.RESEND_API_KEY) return json({ ok: false, error: "mail_not_configured" }, 503);
  const en = d.lang === "en";
  const lead = { v: clean(d.vorname, 80), e: email, f: clean(d.firma, 120), p: clean(d.position, 120), t: tb, n: d.newsletter ? 1 : 0, l: en ? "en" : "de", h: clean(d.herkunft, 200), ts: Date.now() };
  const link = await signedUrl(env, new URL(request.url).origin, "/api/download/confirm", lead);
  const hi = en ? `Hello ${lead.v},` : `Hallo ${lead.v},`;
  const body = en ? `please confirm your email address. Then we will send you the download link for "${tb}".` : `bitte bestätige kurz deine E-Mail-Adresse. Danach bekommst du den Download-Link für „${tb}“.`;
  const btn = en ? "Confirm email and download" : "E-Mail bestätigen und herunterladen";
  const note = en ? "If you did not request this, just ignore this email." : "Wenn du das nicht angefordert hast, ignoriere diese Mail einfach.";
  const bye = en ? "Best regards\nBenjamin Ehrhardt\nPitch Experts" : "Viele Grüße\nBenjamin Ehrhardt\nPitch Experts";
  await sendMail(env, {
    from: "Pitch Experts <hello@pitch-experts.com>", to: [email], reply_to: "hello@pitch-experts.com",
    subject: en ? `Please confirm: ${tb}` : `Bitte bestätigen: ${tb}`,
    html: `<div style="font:15px/1.6 Arial,sans-serif;color:#1B1B1E"><p>${esc(hi)}</p><p>${esc(body)}</p><p><a href="${esc(link)}" style="display:inline-block;background:#FF5A1A;color:#fff;text-decoration:none;font-weight:bold;padding:12px 20px;border-radius:999px">${esc(btn)}</a></p><p style="color:#666;font-size:13px">${esc(note)}</p><p style="white-space:pre-line">${esc(bye)}</p></div>`,
    text: `${hi}\n\n${body}\n\n${link}\n\n${note}\n\n${bye}`,
  });
  return json({ ok: true });
}

async function downloadConfirm(request, env) {
  const url = new URL(request.url);
  const lead = await readSigned(env, url);
  if (!lead || Date.now() - lead.ts > 14 * 864e5 || !TOOLBOXES[lead.t]) return Response.redirect(url.origin + "/powerpoint-vorlagen?download=abgelaufen", 303);
  const tb = TOOLBOXES[lead.t]; const en = lead.l === "en";
  const dl = await signedUrl(env, url.origin, "/api/dl", { t: lead.t, ts: Date.now() });
  const already = request.headers.get("Sec-Purpose") || request.headers.get("Purpose"); // Link-Vorschau nicht doppelt zählen
  if (!already) {
    const hi = en ? `Hello ${lead.v},` : `Hallo ${lead.v},`;
    const body = en ? `here is your download link for "${lead.t}". The link is valid for 30 days.` : `hier ist dein Download-Link für „${lead.t}“. Der Link ist 30 Tage gültig.`;
    const tip = en ? "Would you like the slides in your corporate design? Just reply to this email." : "Du willst die Folien in eurem Corporate Design? Antworte einfach auf diese Mail.";
    const bye = en ? "Best regards\nBenjamin Ehrhardt\nPitch Experts" : "Viele Grüße\nBenjamin Ehrhardt\nPitch Experts";
    try {
      await sendMail(env, {
        from: "Pitch Experts <hello@pitch-experts.com>", to: [lead.e], reply_to: "hello@pitch-experts.com",
        subject: en ? `Your download: ${lead.t}` : `Dein Download: ${lead.t}`,
        html: `<div style="font:15px/1.6 Arial,sans-serif;color:#1B1B1E"><p>${esc(hi)}</p><p>${esc(body)}</p><p><a href="${esc(dl)}" style="display:inline-block;background:#FF5A1A;color:#fff;text-decoration:none;font-weight:bold;padding:12px 20px;border-radius:999px">${en ? "Download" : "Herunterladen"} (PowerPoint)</a></p><p>${esc(tip)}</p><p style="white-space:pre-line">${esc(bye)}</p></div>`,
        text: `${hi}\n\n${body}\n\n${dl}\n\n${tip}\n\n${bye}`,
      });
      await sendMail(env, {
        from: "Pitch Experts <hello@pitch-experts.com>", to: ["hello@pitch-experts.com"], reply_to: lead.e,
        subject: `Download: ${lead.t} – ${lead.v}${lead.f ? ", " + lead.f : ""}`,
        text: `Vorlage: ${lead.t}\nVorname: ${lead.v}\nE-Mail: ${lead.e}\nFirma: ${lead.f}\nPosition: ${lead.p}\nNewsletter-Einwilligung: ${lead.n ? "ja" : "nein"}\nSprache: ${en ? "Englisch" : "Deutsch"}\nHerkunft: ${lead.h}\nAngefordert: ${new Date(lead.ts).toISOString()}\nBestätigt: ${new Date().toISOString()}`,
      });
    } catch (e) { console.error("download mails failed", e); }
  }
  return Response.redirect(`${url.origin}${tb.page[en ? 1 : 0]}?download=ok&dl=${encodeURIComponent(dl)}`, 303);
}

async function downloadFile(request, env) {
  const url = new URL(request.url);
  const d = await readSigned(env, url);
  if (!d || Date.now() - d.ts > 30 * 864e5 || !TOOLBOXES[d.t]) return new Response("Link abgelaufen oder ungültig. Bitte fordere die Vorlage auf pitch-experts.com neu an.", { status: 410, headers: { "Content-Type": "text/plain; charset=utf-8" } });
  const tb = TOOLBOXES[d.t];
  const parts = [];
  for (let i = 0; i < tb.parts; i++) {
    const r = await env.ASSETS.fetch(new Request(`${url.origin}/${DL_DIR}/${tb.slug}.part${i}`));
    if (!r.ok) return new Response("Datei nicht gefunden", { status: 404 });
    parts.push(r);
  }
  const { readable, writable } = new TransformStream();
  (async () => { for (const r of parts) await r.body.pipeTo(writable, { preventClose: true }); await writable.close(); })();
  return new Response(readable, { headers: {
    "Content-Type": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    "Content-Disposition": `attachment; filename="${tb.file.replace(/[^\x20-\x7E]/g, "")}"`,
    "Cache-Control": "private, no-store", "X-Robots-Tag": "noindex",
  } });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/health") return json({ ok: true, mail: Boolean(env.RESEND_API_KEY), stripe: Boolean(env.STRIPE_SECRET_KEY), webhook: Boolean(env.STRIPE_WEBHOOK_SECRET), teams: Boolean(env.TEAMS_IDS) });
    if (url.pathname === "/api/download") {
      try { return await downloadRequest(request, env); } catch (e) { console.error("download failed", e); return json({ ok: false, error: "send" }, 502); }
    }
    if (url.pathname === "/api/download/confirm") return await downloadConfirm(request, env);
    if (url.pathname === "/api/dl") return await downloadFile(request, env);
    if (url.pathname.startsWith("/dl-")) return new Response("Not found", { status: 404 });
    if (url.pathname === "/api/plaetze") return await seats(request, env);
    if (url.pathname === "/api/checkout") {
      try { return await checkout(request, env); } catch (e) { console.error("checkout failed", e); return json({ ok: false, error: "checkout" }, 502); }
    }
    if (url.pathname === "/api/stripe-webhook") {
      try { return await stripeWebhook(request, env); } catch (e) { console.error("webhook failed", e); return json({ ok: false, error: "webhook" }, 500); }
    }
    if (url.pathname === "/api/contact") {
      try { return await contact(request, env); } catch (e) { console.error("contact failed", e); return json({ ok: false, error: "send" }, 502); }
    }
    if (url.pathname.startsWith("/api/")) return json({ ok: false, error: "not_found" }, 404);
    return env.ASSETS.fetch(request);
  },
};
