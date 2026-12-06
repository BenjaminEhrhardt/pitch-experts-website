// Pitch Experts – Worker vor der statischen Website.
// Alles unter /api/ wird hier beantwortet, alles andere kommt aus dem Ordner site/.

const MAILBOX = { training: "training@pitch-experts.com", kurs: "training@pitch-experts.com" };
const DEFAULT_MAILBOX = "hello@pitch-experts.com";
const TOPICS = ["training", "kurs", "vorlage", "praesentation", "event", "sonstiges"];
const ORDER = ["vorname", "nachname", "email", "telefon", "unternehmen", "kurs", "umfang", "termin", "anzahl", "ustid", "adresse", "b2b",
  "teilnehmer", "format", "sprache", "zeitraum", "tool", "ci", "bis", "anlass", "deadline", "eventdatum", "nachricht"];
const FALLBACK_LABEL = { vorname: "Vorname", nachname: "Nachname", email: "E-Mail", telefon: "Telefon", unternehmen: "Unternehmen", nachricht: "Nachricht", b2b: "Bucht als Unternehmen" };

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
  if (thema === "kurs" && (!clean(d.unternehmen) || !clean(d.adresse) || !clean(d.kurs) || !d.b2b))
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

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/health") return json({ ok: true, mail: Boolean(env.RESEND_API_KEY) });
    if (url.pathname === "/api/contact") {
      try { return await contact(request, env); } catch (e) { console.error("contact failed", e); return json({ ok: false, error: "send" }, 502); }
    }
    if (url.pathname.startsWith("/api/")) return json({ ok: false, error: "not_found" }, 404);
    return env.ASSETS.fetch(request);
  },
};
