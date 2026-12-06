# Erzeugt die Datenschutzerklärung (DE + EN) für DatenschutzNeu / DatenschutzEN
import re, html
STAND_DE = "6. Dezember 2026"
STAND_EN = "6 December 2026"

DE = [
("h", "1. Wer ist verantwortlich?"),
("p", "Pitch Experts Kft.<br>Király utca 26, I. em.<br>1061 Budapest, Ungarn<br>Geschäftsführer: Benjamin Ehrhardt<br>E-Mail: hello@pitch-experts.com<br>Telefon: +49 176 438 58 216"),
("p", "Für alle Fragen zum Datenschutz und zu deinen Rechten erreichst du uns unter hello@pitch-experts.com."),
("h", "2. Das Wichtigste in Kürze"),
("ul", ["Die Website läuft bei Cloudflare. Dabei entstehen technische Protokolle, die für Betrieb und Sicherheit nötig sind.",
        "Für die Reichweitenmessung nutzen wir eine Statistik ohne Cookies von Cloudflare.",
        "Google Analytics, Microsoft Clarity, Google Ads und LinkedIn laden wir nur, wenn du im Cookie-Banner zustimmst. Deine Wahl kannst du jederzeit unten auf jeder Seite unter „Cookie-Einstellungen“ ändern.",
        "Wenn du uns schreibst, eine Vorlage herunterlädst oder einen Kurs buchst, verarbeiten wir die Daten, die du dafür angibst.",
        "Zahlungen laufen über Stripe, Online-Kurse über Microsoft Teams."]),
("h", "3. Rechtsgrundlagen"),
("p", "Wir verarbeiten personenbezogene Daten nach der Datenschutz-Grundverordnung (DSGVO). Je nach Zweck stützen wir uns auf deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO), auf die Erfüllung eines Vertrags oder vorvertragliche Maßnahmen (lit. b), auf gesetzliche Pflichten (lit. c) oder auf unser berechtigtes Interesse (lit. f). Für das Speichern und Auslesen von Informationen auf deinem Endgerät, etwa Cookies, holen wir deine Einwilligung ein, soweit sie nicht technisch notwendig sind (Art. 5 Abs. 3 der ePrivacy-Richtlinie sowie die nationalen Umsetzungen, in Deutschland § 25 TDDDG)."),
("h", "4. Hosting und Aufruf der Website"),
("p", "Die Website wird über Cloudflare ausgeliefert (Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, USA). Beim Aufruf verarbeitet Cloudflare technisch notwendige Daten: IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Referrer, Browser und Betriebssystem. Das dient der Auslieferung der Seite, dem Schutz vor Angriffen und der Stabilität. Rechtsgrundlage ist unser berechtigtes Interesse an einem sicheren und schnellen Betrieb (Art. 6 Abs. 1 lit. f DSGVO). Cloudflare ist nach dem EU-US Data Privacy Framework zertifiziert; zusätzlich gelten Standardvertragsklauseln. Wir haben mit Cloudflare einen Vertrag zur Auftragsverarbeitung geschlossen."),
("p", "Schriften und Bilder liegen auf unserem eigenen Server. Wir laden keine Schriften von Google."),
("h", "5. Statistik ohne Cookies (Cloudflare Web Analytics)"),
("p", "Um zu sehen, wie viele Besucher welche Seiten aufrufen, nutzen wir Cloudflare Web Analytics. Der Dienst setzt keine Cookies und erstellt keine Profile einzelner Besucher. Erfasst werden zusammengefasste Werte wie Seitenaufrufe, Herkunftsseiten, Länder, Gerätetypen und Ladezeiten. Rechtsgrundlage ist unser berechtigtes Interesse, unser Angebot zu verbessern (Art. 6 Abs. 1 lit. f DSGVO)."),
("h", "6. Cookies und Einwilligung"),
("p", "Beim ersten Besuch fragen wir dich im Cookie-Banner, ob du Statistik- und Marketing-Diensten zustimmst. Du kannst alles annehmen, alles ablehnen oder einzeln auswählen. Ohne Zustimmung laden wir diese Dienste nicht. Deine Auswahl speichern wir für sechs Monate in deinem Browser (Cookie „pe_consent“), damit wir nicht bei jedem Besuch erneut fragen. Du kannst sie jederzeit über den Link „Cookie-Einstellungen“ unten auf jeder Seite ändern oder widerrufen. Der Widerruf gilt für die Zukunft."),
("p", "Wir nutzen den Einwilligungsmodus von Google (Consent Mode). Er sorgt dafür, dass Google-Dienste deine Auswahl kennen und sich danach richten."),
("table", [["Kategorie", "Dienst", "Cookies (Beispiele)", "Speicherdauer"],
           ["Notwendig", "Pitch Experts", "pe_consent", "6 Monate"],
           ["Statistik", "Google Analytics 4", "_ga, _ga_*", "bis zu 14 Monate"],
           ["Statistik", "Microsoft Clarity", "_clck, _clsk, CLID", "bis zu 1 Jahr"],
           ["Marketing", "Google Ads", "_gcl_au, IDE", "bis zu 13 Monate"],
           ["Marketing", "LinkedIn Insight Tag", "li_sugr, bcookie, lidc, UserMatchHistory", "bis zu 1 Jahr"]]),
("h", "7. Google Analytics 4 (nur mit Einwilligung)"),
("p", "Mit deiner Einwilligung nutzen wir Google Analytics 4 von Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland. Wir sehen damit, wie Besucher auf die Seite kommen, welche Seiten sie aufrufen, wie weit sie scrollen, worauf sie klicken, ob sie Formulare absenden, Vorlagen anfordern oder Kurse buchen. Google kürzt IP-Adressen in der EU und speichert sie nicht. Die Daten werden pseudonym ausgewertet und nach 14 Monaten gelöscht. Eine Übermittlung an Google LLC in den USA ist möglich; Google ist nach dem EU-US Data Privacy Framework zertifiziert. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO), die du jederzeit widerrufen kannst."),
("h", "8. Microsoft Clarity (nur mit Einwilligung)"),
("p", "Mit deiner Einwilligung nutzen wir Microsoft Clarity von Microsoft Ireland Operations Limited, One Microsoft Place, South County Business Park, Leopardstown, Dublin 18, Irland. Clarity zeigt uns in zusammengefasster Form, wo geklickt und gescrollt wird (Heatmaps), und zeichnet Sitzungen als anonymisierte Wiedergabe auf. Eingaben in Formularfelder werden dabei ausgeblendet. So erkennen wir, wo die Seite unklar ist. Eine Übermittlung in die USA ist möglich; Microsoft ist nach dem EU-US Data Privacy Framework zertifiziert. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO)."),
("h", "9. Google Ads (nur mit Einwilligung)"),
("p", "Mit deiner Einwilligung nutzen wir das Conversion-Tracking und Remarketing von Google Ads (Google Ireland Limited). Wir erfahren dadurch, ob jemand nach einem Klick auf eine unserer Anzeigen eine Anfrage sendet, eine Vorlage anfordert oder einen Kurs bucht, und können Besuchern unserer Seite später passende Anzeigen zeigen. Wir nutzen dabei auch die „erweiterten Conversions“: Wenn du ein Formular abschickst, wird deine E-Mail-Adresse in deinem Browser verschlüsselt (gehasht) und nur in dieser Form an Google übermittelt, damit Google die Anfrage einem Anzeigenklick zuordnen kann. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO)."),
("h", "10. LinkedIn Insight Tag (nur mit Einwilligung)"),
("p", "Mit deiner Einwilligung nutzen wir das Insight Tag von LinkedIn Ireland Unlimited Company, Wilton Place, Dublin 2, Irland. Wir erhalten zusammengefasste Auswertungen über die Besucher unserer Seite, etwa Branche, Unternehmensgröße und Position, sowie Conversion-Messungen für LinkedIn-Anzeigen. Einzelne Personen können wir dabei nicht erkennen. LinkedIn kann die Daten mit deinem LinkedIn-Konto verknüpfen, wenn du eingeloggt bist. Eine Übermittlung in die USA ist möglich; LinkedIn ist nach dem EU-US Data Privacy Framework zertifiziert. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO)."),
("h", "11. Videos von YouTube"),
("p", "Auf einzelnen Seiten zeigen wir Videos von YouTube (Google Ireland Limited). Das Video lädt erst, wenn du auf „Video abspielen“ klickst. Vorher wird nichts an YouTube übertragen. Nach dem Klick wird deine IP-Adresse an YouTube übertragen. Wir nutzen den erweiterten Datenschutzmodus (youtube-nocookie.com), in dem YouTube erst Cookies setzt, wenn du mit dem Video interagierst. Rechtsgrundlage ist deine Einwilligung durch den Klick (Art. 6 Abs. 1 lit. a DSGVO)."),
("h", "12. Kontaktformular und E-Mail"),
("p", "Wenn du uns über das Formular oder per E-Mail schreibst, verarbeiten wir deine Angaben (zum Beispiel Name, E-Mail-Adresse, Unternehmen, Telefonnummer und Nachricht), um deine Anfrage zu beantworten. Zusätzlich übermittelt das Formular die Seite, von der du kommst, und die Sprache der Seite, damit wir Anfragen richtig zuordnen können. Rechtsgrundlage ist die Anbahnung oder Durchführung eines Vertrags (Art. 6 Abs. 1 lit. b DSGVO) bzw. unser berechtigtes Interesse an der Beantwortung (lit. f)."),
("p", "Die Formulardaten werden über Resend (Resend, Inc., USA) per E-Mail an unser Postfach und als Bestätigung an dich verschickt. Resend verarbeitet die Daten für uns als Auftragsverarbeiter auf Servern in der EU (Irland); Resend nutzt dafür Amazon Web Services. Unsere Postfächer liegen bei Microsoft 365 (Microsoft Ireland Operations Limited). Wir löschen Anfragen, wenn sie erledigt sind und keine gesetzlichen Aufbewahrungspflichten bestehen, spätestens nach drei Jahren."),
("h", "13. Kostenlose Vorlagen"),
("p", "Für den Download einer Vorlage brauchen wir deinen Vornamen und deine E-Mail-Adresse; Unternehmen und Position sind freiwillig. Du bekommst zuerst eine Mail mit einem Bestätigungslink (Double-Opt-in). Erst nach dem Klick schicken wir dir den Download-Link. Wir speichern, wann du die Vorlage angefordert und bestätigt hast, um das nachweisen zu können. Rechtsgrundlage ist die Bereitstellung der Vorlage auf deinen Wunsch (Art. 6 Abs. 1 lit. b DSGVO)."),
("p", "Wenn du im Formular zusätzlich das Häkchen für E-Mails setzt, schicken wir dir Folien-Tipps, Hinweise auf neue Vorlagen und Kurstermine. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Du kannst sie jederzeit widerrufen, mit dem Abmeldelink in jeder Mail oder per Mail an hello@pitch-experts.com. Ohne dieses Häkchen bekommst du von uns nur die Mails zum Download."),
("h", "14. Kursbuchung und Zahlung"),
("p", "Wenn du einen Online-Kurs buchst, leiten wir dich zur Bezahlseite von Stripe weiter (Stripe Payments Europe, Limited, 1 Grand Canal Street Lower, Grand Canal Dock, Dublin, D02 H210, Irland). Stripe verarbeitet Name, E-Mail-Adresse, Rechnungsadresse, Unternehmen, USt-ID und Zahlungsdaten, um die Zahlung abzuwickeln und die Rechnung zu erstellen. Deine Kartendaten sehen wir nicht. Stripe ist für die Zahlungsabwicklung teilweise selbst verantwortlich und kann Daten zur Betrugsvorbeugung auch in den USA verarbeiten; Stripe ist nach dem EU-US Data Privacy Framework zertifiziert. Rechtsgrundlage ist die Erfüllung des Vertrags (Art. 6 Abs. 1 lit. b DSGVO)."),
("p", "Nach der Zahlung schicken wir dir die Termine, die Teams-Links und eine Kalenderdatei per E-Mail. Rechnungsdaten bewahren wir so lange auf, wie es das Steuer- und Handelsrecht verlangt, in Ungarn in der Regel acht Jahre (Art. 6 Abs. 1 lit. c DSGVO)."),
("h", "15. Online-Kurse und Termine über Microsoft Teams"),
("p", "Unsere Online-Kurse und Online-Termine finden über Microsoft Teams statt (Microsoft Ireland Operations Limited). Dabei werden Name, E-Mail-Adresse, Bild und Ton (wenn du sie einschaltest), Chatnachrichten sowie technische Verbindungsdaten verarbeitet. Wir zeichnen Kurse nicht ohne vorherigen Hinweis auf. Rechtsgrundlage ist die Durchführung des Vertrags (Art. 6 Abs. 1 lit. b DSGVO)."),
("h", "16. Empfänger und Übermittlung in Drittländer"),
("p", "Deine Daten erhalten nur die in dieser Erklärung genannten Dienstleister, soweit das für den jeweiligen Zweck nötig ist, sowie bei Rechnungen unsere Steuerberatung. Mit Dienstleistern, die Daten in unserem Auftrag verarbeiten, haben wir Verträge zur Auftragsverarbeitung geschlossen. Übermittlungen in die USA erfolgen an Unternehmen, die nach dem EU-US Data Privacy Framework zertifiziert sind, oder auf Grundlage der Standardvertragsklauseln der EU-Kommission."),
("h", "17. Deine Rechte"),
("p", "Du hast das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21). Eine Einwilligung kannst du jederzeit mit Wirkung für die Zukunft widerrufen (Art. 7 Abs. 3). Eine kurze Mail an hello@pitch-experts.com genügt."),
("p", "Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, etwa bei der Behörde deines Wohnorts oder bei der für uns zuständigen ungarischen Behörde: Nemzeti Adatvédelmi és Információszabadság Hatóság (NAIH), Falk Miksa utca 9–11, 1055 Budapest, Ungarn."),
("h", "18. Pflicht zur Bereitstellung"),
("p", "Du bist nicht verpflichtet, uns Daten zu geben. Ohne die als Pflicht gekennzeichneten Angaben können wir dir aber nicht antworten, keine Vorlage schicken und keine Buchung abwickeln. Eine automatisierte Entscheidungsfindung findet nicht statt."),
("h", "19. Änderungen"),
("p", f"Wir passen diese Erklärung an, wenn sich unsere Website oder die Rechtslage ändert. Stand: {STAND_DE}."),
]

EN = [
("h", "1. Who is responsible?"),
("p", "Pitch Experts Kft.<br>Király utca 26, I. em.<br>1061 Budapest, Hungary<br>Managing director: Benjamin Ehrhardt<br>Email: hello@pitch-experts.com<br>Phone: +49 176 438 58 216"),
("p", "For any questions about data protection and your rights, contact us at hello@pitch-experts.com."),
("h", "2. Summary"),
("ul", ["The website runs on Cloudflare. This creates technical logs that are needed for operation and security.",
        "We measure reach with a cookieless statistics service from Cloudflare.",
        "We only load Google Analytics, Microsoft Clarity, Google Ads and LinkedIn if you agree in the cookie banner. You can change your choice at any time under “Cookie settings” at the bottom of every page.",
        "If you write to us, download a template or book a course, we process the data you provide for that purpose.",
        "Payments run through Stripe, online courses through Microsoft Teams."]),
("h", "3. Legal bases"),
("p", "We process personal data under the General Data Protection Regulation (GDPR). Depending on the purpose, we rely on your consent (Art. 6(1)(a) GDPR), on the performance of a contract or pre-contractual steps (b), on legal obligations (c) or on our legitimate interest (f). For storing and reading information on your device, such as cookies, we ask for your consent unless it is technically necessary (Art. 5(3) of the ePrivacy Directive and its national implementations)."),
("h", "4. Hosting and visiting the website"),
("p", "The website is delivered via Cloudflare (Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, USA). When you visit, Cloudflare processes technically necessary data: IP address, date and time, page requested, referrer, browser and operating system. This serves to deliver the site, protect it against attacks and keep it stable. The legal basis is our legitimate interest in secure and fast operation (Art. 6(1)(f) GDPR). Cloudflare is certified under the EU-US Data Privacy Framework; standard contractual clauses also apply. We have a data processing agreement with Cloudflare."),
("p", "Fonts and images are hosted on our own server. We do not load fonts from Google."),
("h", "5. Cookieless statistics (Cloudflare Web Analytics)"),
("p", "To see how many visitors view which pages, we use Cloudflare Web Analytics. The service does not set cookies and does not create profiles of individual visitors. It records aggregated values such as page views, referring pages, countries, device types and load times. The legal basis is our legitimate interest in improving our website (Art. 6(1)(f) GDPR)."),
("h", "6. Cookies and consent"),
("p", "On your first visit, the cookie banner asks whether you agree to statistics and marketing services. You can accept all, reject all or choose individually. Without your consent, we do not load these services. We store your choice in your browser for six months (cookie “pe_consent”) so we do not ask again on every visit. You can change or withdraw it at any time via the “Cookie settings” link at the bottom of every page. Withdrawal applies to the future."),
("p", "We use Google Consent Mode. It makes sure Google services know your choice and act accordingly."),
("table", [["Category", "Service", "Cookies (examples)", "Storage period"],
           ["Necessary", "Pitch Experts", "pe_consent", "6 months"],
           ["Statistics", "Google Analytics 4", "_ga, _ga_*", "up to 14 months"],
           ["Statistics", "Microsoft Clarity", "_clck, _clsk, CLID", "up to 1 year"],
           ["Marketing", "Google Ads", "_gcl_au, IDE", "up to 13 months"],
           ["Marketing", "LinkedIn Insight Tag", "li_sugr, bcookie, lidc, UserMatchHistory", "up to 1 year"]]),
("h", "7. Google Analytics 4 (only with consent)"),
("p", "With your consent, we use Google Analytics 4 by Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland. It shows us how visitors arrive, which pages they view, how far they scroll, what they click, and whether they submit forms, request templates or book courses. Google truncates IP addresses in the EU and does not store them. Data is analysed pseudonymously and deleted after 14 months. A transfer to Google LLC in the USA is possible; Google is certified under the EU-US Data Privacy Framework. The legal basis is your consent (Art. 6(1)(a) GDPR), which you can withdraw at any time."),
("h", "8. Microsoft Clarity (only with consent)"),
("p", "With your consent, we use Microsoft Clarity by Microsoft Ireland Operations Limited, One Microsoft Place, South County Business Park, Leopardstown, Dublin 18, Ireland. Clarity shows us in aggregated form where people click and scroll (heatmaps) and records sessions as anonymised replays. Form inputs are masked. This helps us see where the site is unclear. A transfer to the USA is possible; Microsoft is certified under the EU-US Data Privacy Framework. The legal basis is your consent (Art. 6(1)(a) GDPR)."),
("h", "9. Google Ads (only with consent)"),
("p", "With your consent, we use Google Ads conversion tracking and remarketing (Google Ireland Limited). This tells us whether someone sends an enquiry, requests a template or books a course after clicking one of our ads, and lets us show relevant ads to visitors of our site later. We also use “enhanced conversions”: when you submit a form, your email address is hashed in your browser and sent to Google only in this form, so Google can match the conversion to an ad click. The legal basis is your consent (Art. 6(1)(a) GDPR)."),
("h", "10. LinkedIn Insight Tag (only with consent)"),
("p", "With your consent, we use the Insight Tag by LinkedIn Ireland Unlimited Company, Wilton Place, Dublin 2, Ireland. We receive aggregated reports about our visitors, such as industry, company size and job function, and conversion measurement for LinkedIn ads. We cannot identify individuals. LinkedIn may link the data to your LinkedIn account if you are logged in. A transfer to the USA is possible; LinkedIn is certified under the EU-US Data Privacy Framework. The legal basis is your consent (Art. 6(1)(a) GDPR)."),
("h", "11. YouTube videos"),
("p", "Some pages show videos from YouTube (Google Ireland Limited). The video only loads when you click “Play video”. Nothing is sent to YouTube before that. After you click, your IP address is sent to YouTube. We use the privacy-enhanced mode (youtube-nocookie.com), in which YouTube only sets cookies once you interact with the video. The legal basis is your consent given by clicking (Art. 6(1)(a) GDPR)."),
("h", "12. Contact form and email"),
("p", "If you write to us via the form or by email, we process your details (for example name, email address, company, phone number and message) to answer your enquiry. The form also transmits the page you came from and the page language so we can route enquiries correctly. The legal basis is the initiation or performance of a contract (Art. 6(1)(b) GDPR) or our legitimate interest in answering (f)."),
("p", "Form data is sent by email to our mailbox and as a confirmation to you via Resend (Resend, Inc., USA). Resend processes the data on our behalf on servers in the EU (Ireland), using Amazon Web Services. Our mailboxes are hosted by Microsoft 365 (Microsoft Ireland Operations Limited). We delete enquiries once they are dealt with and no legal retention obligations apply, at the latest after three years."),
("h", "13. Free templates"),
("p", "To download a template, we need your first name and email address; company and job title are optional. You first receive an email with a confirmation link (double opt-in). Only after you click it do we send you the download link. We store when you requested and confirmed the template so we can prove it. The legal basis is providing the template at your request (Art. 6(1)(b) GDPR)."),
("p", "If you also tick the email box in the form, we send you slide tips, news about templates and course dates. The legal basis is your consent (Art. 6(1)(a) GDPR). You can withdraw it at any time via the unsubscribe link in every email or by writing to hello@pitch-experts.com. Without the tick, you only receive the emails about your download."),
("h", "14. Course booking and payment"),
("p", "When you book an online course, we redirect you to Stripe's payment page (Stripe Payments Europe, Limited, 1 Grand Canal Street Lower, Grand Canal Dock, Dublin, D02 H210, Ireland). Stripe processes your name, email address, billing address, company, VAT ID and payment details to handle the payment and create the invoice. We do not see your card details. Stripe is partly a controller in its own right for payment processing and may also process data in the USA for fraud prevention; Stripe is certified under the EU-US Data Privacy Framework. The legal basis is the performance of the contract (Art. 6(1)(b) GDPR)."),
("p", "After payment, we email you the dates, the Teams links and a calendar file. We keep invoice data for as long as tax and commercial law require, in Hungary usually eight years (Art. 6(1)(c) GDPR)."),
("h", "15. Online courses and meetings via Microsoft Teams"),
("p", "Our online courses and meetings take place on Microsoft Teams (Microsoft Ireland Operations Limited). This involves name, email address, video and audio (if you switch them on), chat messages and technical connection data. We do not record courses without prior notice. The legal basis is the performance of the contract (Art. 6(1)(b) GDPR)."),
("h", "16. Recipients and transfers to third countries"),
("p", "Your data is only shared with the service providers named in this policy, to the extent required for the respective purpose, and, for invoices, with our tax advisers. We have data processing agreements with providers who process data on our behalf. Transfers to the USA go to companies certified under the EU-US Data Privacy Framework or are based on the European Commission's standard contractual clauses."),
("h", "17. Your rights"),
("p", "You have the right of access (Art. 15 GDPR), rectification (Art. 16), erasure (Art. 17), restriction of processing (Art. 18), data portability (Art. 20) and to object to processing based on legitimate interests (Art. 21). You can withdraw consent at any time with effect for the future (Art. 7(3)). A short email to hello@pitch-experts.com is enough."),
("p", "You can also lodge a complaint with a data protection authority, for example the authority where you live or the Hungarian authority responsible for us: Nemzeti Adatvédelmi és Információszabadság Hatóság (NAIH), Falk Miksa utca 9–11, 1055 Budapest, Hungary."),
("h", "18. Obligation to provide data"),
("p", "You are not obliged to provide data. Without the fields marked as required, however, we cannot reply, send a template or process a booking. There is no automated decision-making."),
("h", "19. Changes"),
("p", f"We update this policy when our website or the legal situation changes. Last updated: {STAND_EN}."),
]

H = 'style="margin:0;font-size:24px;line-height:1.25;font-weight:500;letter-spacing:-0.01em;margin-top:24px"'
P = 'style="margin:0;font-size:17px;line-height:1.7;color:rgba(27,27,30,0.72)"'
def render(items):
    out = []
    for k, v in items:
        if k == "h": out.append(f'<h2 {H}>{v}</h2>')
        elif k == "p": out.append(f'<p {P}>{v}</p>')
        elif k == "ul": out.append('<ul style="margin:0;padding-left:22px;display:flex;flex-direction:column;gap:8px;font-size:17px;line-height:1.7;color:rgba(27,27,30,0.72)">' + "".join(f"<li>{x}</li>" for x in v) + "</ul>")
        elif k == "table":
            rows = v
            th = "".join(f'<th style="text-align:left;padding:10px 12px;border-bottom:1px solid rgba(27,27,30,0.2);font-weight:600">{c}</th>' for c in rows[0])
            tr = "".join("<tr>" + "".join(f'<td style="padding:10px 12px;border-bottom:1px solid rgba(27,27,30,0.1);vertical-align:top">{c}</td>' for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:15px;line-height:1.5;color:rgba(27,27,30,0.8)"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')
    return "".join(out)

L = "/home/claude/live21/"
s = open(L + "DatenschutzNeu.dc.html").read()
start = s.find('<div style="max-width:860px;margin:0 auto;width:100%;display:flex;flex-direction:column;gap:16px">')
end = s.find('</div></div></section>', start)
assert start > 0 and end > 0
inner_open = '<div style="max-width:860px;margin:0 auto;width:100%;display:flex;flex-direction:column;gap:16px">'
de = s[:start] + inner_open + render(DE) + s[end:]
open(L + "DatenschutzNeu.dc.html", "w").write(de)
en = de.replace('<html lang="de">', '<html lang="en">').replace("<title>Datenschutzerklärung | Pitch Experts</title>", "<title>Privacy policy | Pitch Experts</title>")
en = en.replace(">Datenschutzerklärung</h1>", ">Privacy policy</h1>")
en = en.replace(render(DE), render(EN)).replace('name="NavNeu"', 'name="NavEN"').replace('name="FooterNeu"', 'name="FooterEN"')
en = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Privacy policy of Pitch Experts Kft.: which data we process on the website, for enquiries, downloads and course bookings, and what rights you have.">', en, count=1)
open(L + "DatenschutzEN.dc.html", "w").write(en)
print("ok", len(de), len(en))
