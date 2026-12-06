# Erzeugt Teilnahmebedingungen (DE + EN) aus der Datenschutz-Vorlage
import re, sys
sys.path.insert(0,'/home/claude/edit')
L="/home/claude/live21/"
H='style="margin:32px 0 0;font-size:24px;line-height:1.3;font-weight:600;letter-spacing:-0.01em;color:#1B1B1E"'
P='style="margin:0;font-size:17px;line-height:1.7;color:rgba(27,27,30,0.72)"'
src=open(L+"DatenschutzNeu.dc.html").read()
mH=re.search(r'<h2 (style="[^"]*")>1\. ',src); H=mH.group(1) if mH else H
mP=re.search(r'<p (style="margin:0;font-size:17px[^"]*")>',src); P=mP.group(1) if mP else P
def render(items):
    out=[]
    for k,v in items:
        if k=="h": out.append(f'<h2 {H}>{v}</h2>')
        elif k=="p": out.append(f'<p {P}>{v}</p>')
        elif k=="ul": out.append('<ul style="margin:0;padding-left:22px;display:flex;flex-direction:column;gap:8px;font-size:17px;line-height:1.7;color:rgba(27,27,30,0.72)">'+"".join(f"<li>{x}</li>" for x in v)+"</ul>")
    return "".join(out)
A="Pitch Experts Kft., Király utca 26, I. em., 1061 Budapest, Ungarn"
DE=[
("p","Diese Bedingungen gelten für unsere offenen Online-Kurse. Sie stehen hier vollständig. Die wichtigsten Punkte findest du auch in den FAQ auf jeder Kursseite."),
("h","1. Anbieter und Geltungsbereich"),
("p",f"Anbieter ist die {A}, vertreten durch den Geschäftsführer Benjamin Ehrhardt. Die Bedingungen gelten für alle Buchungen offener Online-Kurse über unsere Website. Inhouse-Trainings, Coachings und Agenturleistungen vereinbaren wir gesondert."),
("p","Buchen können Privatpersonen und Unternehmen. Wenn du als Privatperson buchst, bist du Verbraucher und hast ein Widerrufsrecht (Abschnitt 10). Buchst du für ein Unternehmen, gib den Firmennamen bei der Buchung an."),
("h","2. Buchung und Vertragsschluss"),
("p","Du wählst auf der Kursseite einen Termin und bezahlst über unseren Zahlungsdienstleister Stripe. Mit dem Abschluss der Zahlung kommt der Vertrag zustande. Danach bekommst du eine Bestätigung per E-Mail mit den Terminen, den Teams-Links und einer Kalenderdatei. Die Rechnung bekommst du ebenfalls per E-Mail."),
("p","In einer Buchung kannst du mehrere Plätze buchen. Gib bei der Buchung die Namen der Teilnehmenden an oder schick sie uns bis spätestens zwei Tage vor dem Kurs an training@pitch-experts.com."),
("h","3. Preise und Zahlung"),
("p","Es gelten die Preise auf der Kursseite zum Zeitpunkt der Buchung, pro Person. Der Endpreis inklusive einer gegebenenfalls anfallenden Umsatzsteuer wird dir im Checkout vor der Zahlung angezeigt. Der Preis ist bei der Buchung sofort fällig. Bezahlt wird über die Zahlarten, die Stripe im Checkout anbietet."),
("h","4. Ablauf und Leistungen"),
("ul",["Die Kurse finden live online über Microsoft Teams statt, auf Deutsch.",
       "Pro Termin nehmen höchstens 20 Personen teil.",
       "Du bekommst eine Übungsvorlage, die du nach dem Kurs behältst, und eine Teilnahmebestätigung.",
       "Für die Teilnahme brauchst du eine stabile Internetverbindung, einen aktuellen Browser oder die Teams-App und für die Übungen PowerPoint. Kamera und Mikrofon empfehlen wir."]),
("h","5. Mindestteilnehmerzahl"),
("p","Ein Kurs findet ab 5 Teilnehmenden statt. Ist diese Zahl 14 Tage vor dem Termin nicht erreicht, sagen wir den Termin ab und informieren dich per E-Mail. Du bekommst dann den vollen Preis zurück oder buchst kostenlos auf einen anderen Termin um."),
("h","6. Stornierung, Ersatzperson und Umbuchung"),
("ul",["Bis 14 Tage vor dem ersten Kurstermin kannst du kostenlos stornieren. Du bekommst den vollen Preis zurück.",
       "Danach ist der volle Preis fällig, auch wenn du nicht teilnimmst.",
       "Du kannst jederzeit kostenlos eine Ersatzperson schicken. Sag uns vorher Bescheid.",
       "Du kannst einmal kostenlos auf einen späteren Termin desselben Kurses umbuchen.",
       "Stornierungen und Umbuchungen schickst du per E-Mail an training@pitch-experts.com."]),
("h","7. Absage oder Änderung durch uns"),
("p","Müssen wir einen Termin aus wichtigem Grund absagen, zum Beispiel weil der Trainer krank ist, bieten wir dir einen Ersatztermin an oder erstatten den vollen Preis. Weitere Ansprüche, etwa auf Ersatz von Reise- oder Ausfallkosten, bestehen nicht, außer bei Vorsatz oder grober Fahrlässigkeit. Kleinere Änderungen am Ablauf oder an den Inhalten, die den Kurs nicht wesentlich verändern, behalten wir uns vor."),
("h","8. Unterlagen und Aufzeichnungen"),
("p","Kursunterlagen und Übungsvorlage sind urheberrechtlich geschützt. Du darfst sie in deinem Unternehmen nutzen. Weitergeben, veröffentlichen oder verkaufen darfst du sie nicht. Ton- und Bildaufnahmen des Kurses sind nicht erlaubt."),
("h","9. Haftung"),
("p","Wir haften unbeschränkt bei Vorsatz und grober Fahrlässigkeit sowie bei Verletzung von Leben, Körper oder Gesundheit. Bei leichter Fahrlässigkeit haften wir nur, wenn wir eine wesentliche Vertragspflicht verletzen. Die Haftung ist dann auf den vorhersehbaren, vertragstypischen Schaden begrenzt, höchstens auf den Preis der Buchung."),
("h","10. Widerrufsrecht für Verbraucher"),
("p","Wenn du als Verbraucher buchst, hast du das Recht, binnen vierzehn Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen. Die Widerrufsfrist beträgt vierzehn Tage ab dem Tag des Vertragsschlusses."),
("p","Um dein Widerrufsrecht auszuüben, musst du uns (Pitch Experts Kft., Király utca 26, I. em., 1061 Budapest, Ungarn, E-Mail: training@pitch-experts.com, Telefon: +49 176 438 58 216) mittels einer eindeutigen Erklärung (zum Beispiel per E-Mail) über deinen Entschluss, diesen Vertrag zu widerrufen, informieren. Du kannst dafür das Muster-Widerrufsformular unten verwenden, das ist aber nicht vorgeschrieben. Zur Wahrung der Widerrufsfrist reicht es aus, dass du die Mitteilung vor Ablauf der Widerrufsfrist absendest."),
("p","<strong>Folgen des Widerrufs:</strong> Wenn du diesen Vertrag widerrufst, zahlen wir dir alle Zahlungen, die wir von dir erhalten haben, unverzüglich und spätestens binnen vierzehn Tagen ab dem Tag zurück, an dem die Mitteilung über deinen Widerruf bei uns eingegangen ist. Für die Rückzahlung verwenden wir dasselbe Zahlungsmittel, das du bei der Buchung eingesetzt hast, es sei denn, mit dir wurde ausdrücklich etwas anderes vereinbart. In keinem Fall werden dir wegen dieser Rückzahlung Entgelte berechnet."),
("p","Hast du verlangt, dass der Kurs während der Widerrufsfrist beginnt, so hast du uns einen angemessenen Betrag zu zahlen, der dem Anteil der bis zu deinem Widerruf bereits erbrachten Leistungen im Vergleich zum Gesamtumfang der vertraglich vorgesehenen Leistungen entspricht."),
("p","<strong>Muster-Widerrufsformular</strong> (Wenn du den Vertrag widerrufen willst, fülle dieses Formular aus und sende es an uns zurück.)<br>An Pitch Experts Kft., Király utca 26, I. em., 1061 Budapest, Ungarn, training@pitch-experts.com:<br>Hiermit widerrufe(n) ich/wir (*) den von mir/uns (*) abgeschlossenen Vertrag über die Erbringung der folgenden Dienstleistung (*): …<br>Bestellt am (*) / erhalten am (*): …<br>Name des/der Verbraucher(s): …<br>Anschrift des/der Verbraucher(s): …<br>Unterschrift des/der Verbraucher(s) (nur bei Mitteilung auf Papier): …<br>Datum: …<br>(*) Unzutreffendes streichen."),
("p","Unabhängig vom Widerrufsrecht gelten für alle Buchungen die Stornoregeln aus Abschnitt 6."),
("h","11. Datenschutz"),
("p",'Wie wir deine Daten bei der Buchung verarbeiten, steht in unserer <a href="DatenschutzNeu.dc.html" style="color:#1B1B1E">Datenschutzerklärung</a>.'),
("h","12. Schlussbestimmungen"),
("p","Es gilt ungarisches Recht unter Ausschluss des UN-Kaufrechts. Buchst du als Verbraucher, behältst du den Schutz der zwingenden Verbraucherschutzvorschriften des Landes, in dem du lebst. Für Unternehmen ist der Gerichtsstand Budapest. Ist eine Bestimmung unwirksam, bleiben die übrigen wirksam."),
("p","Die EU-Kommission stellt eine Plattform zur Online-Streitbeilegung bereit. Wir sind nicht verpflichtet und nicht bereit, an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen."),
("p","Stand: 6. Dezember 2026."),
]
AE="Pitch Experts Kft., Király utca 26, I. em., 1061 Budapest, Hungary"
EN=[
("p","These terms apply to our open online courses. You will find them here in full. The key points are also in the FAQ on every course page."),
("h","1. Provider and scope"),
("p",f"The provider is {AE}, represented by its managing director Benjamin Ehrhardt. These terms apply to all bookings of open online courses through our website. In-house training, coaching and agency services are agreed separately."),
("p","Both private individuals and companies can book. If you book as a private individual, you are a consumer and have a right of withdrawal (section 10). If you book for a company, please enter the company name when booking."),
("h","2. Booking and contract"),
("p","You choose a date on the course page and pay via our payment provider Stripe. The contract is concluded once payment is complete. You then receive a confirmation email with the dates, the Teams links and a calendar file. You will also receive the invoice by email."),
("p","You can book several places in one booking. Please give the participants’ names when booking or send them to training@pitch-experts.com no later than two days before the course."),
("h","3. Prices and payment"),
("p","The prices shown on the course page at the time of booking apply, per person. The final price, including any VAT that applies, is shown to you at checkout before payment. Payment is due immediately on booking, using the payment methods Stripe offers at checkout."),
("h","4. Format and what is included"),
("ul",["Courses take place live online via Microsoft Teams, in German.",
       "A maximum of 20 people take part per date.",
       "You receive a practice template, which you keep after the course, and a certificate of attendance.",
       "You need a stable internet connection, an up-to-date browser or the Teams app, and PowerPoint for the exercises. We recommend a camera and microphone."]),
("h","5. Minimum number of participants"),
("p","A course runs with at least 5 participants. If this number has not been reached 14 days before the date, we cancel the date and let you know by email. You then get the full price back or rebook to another date free of charge."),
("h","6. Cancellation, substitutes and rebooking"),
("ul",["You can cancel free of charge up to 14 days before the first course date. You get the full price back.",
       "After that, the full price is payable, even if you do not attend.",
       "You can send a substitute at any time free of charge. Just let us know beforehand.",
       "You can rebook once, free of charge, to a later date of the same course.",
       "Please send cancellations and rebooking requests to training@pitch-experts.com."]),
("h","7. Cancellation or changes by us"),
("p","If we have to cancel a date for good reason, for example because the trainer is ill, we offer you a replacement date or refund the full price. There are no further claims, for example for travel or lost-time costs, except in cases of intent or gross negligence. We reserve the right to make minor changes to the schedule or content that do not change the course significantly."),
("h","8. Materials and recordings"),
("p","Course materials and the practice template are protected by copyright. You may use them within your company. You may not pass them on, publish or sell them. Audio and video recordings of the course are not permitted."),
("h","9. Liability"),
("p","We are liable without limitation for intent and gross negligence and for injury to life, body or health. In cases of slight negligence, we are only liable if we breach an essential contractual obligation. Liability is then limited to the foreseeable damage typical for this type of contract, and at most to the price of the booking."),
("h","10. Right of withdrawal for consumers"),
("p","If you book as a consumer, you have the right to withdraw from this contract within fourteen days without giving any reason. The withdrawal period is fourteen days from the day the contract is concluded."),
("p","To exercise your right of withdrawal, you must inform us (Pitch Experts Kft., Király utca 26, I. em., 1061 Budapest, Hungary, email: training@pitch-experts.com, phone: +49 176 438 58 216) of your decision to withdraw by an unequivocal statement (for example by email). You may use the model withdrawal form below, but it is not obligatory. To meet the withdrawal deadline, it is sufficient to send your notice before the withdrawal period has expired."),
("p","<strong>Effects of withdrawal:</strong> If you withdraw from this contract, we will reimburse all payments received from you without undue delay and at the latest within fourteen days from the day we receive your notice of withdrawal. We will use the same means of payment you used for the booking, unless expressly agreed otherwise. You will not incur any fees as a result of the reimbursement."),
("p","If you requested that the course begin during the withdrawal period, you shall pay us an amount proportionate to what has been provided until you informed us of your withdrawal, compared with the full scope of the contract."),
("p","<strong>Model withdrawal form</strong> (complete and return this form only if you wish to withdraw from the contract)<br>To Pitch Experts Kft., Király utca 26, I. em., 1061 Budapest, Hungary, training@pitch-experts.com:<br>I/We (*) hereby give notice that I/we (*) withdraw from my/our (*) contract for the provision of the following service (*): …<br>Ordered on (*) / received on (*): …<br>Name of consumer(s): …<br>Address of consumer(s): …<br>Signature of consumer(s) (only if this form is notified on paper): …<br>Date: …<br>(*) Delete as appropriate."),
("p","Regardless of the right of withdrawal, the cancellation rules in section 6 apply to all bookings."),
("h","11. Data protection"),
("p",'How we process your data when you book is set out in our <a href="DatenschutzEN.dc.html" style="color:#1B1B1E">privacy policy</a>.'),
("h","12. Final provisions"),
("p","Hungarian law applies, excluding the UN Convention on Contracts for the International Sale of Goods. If you book as a consumer, you keep the protection of the mandatory consumer protection rules of the country where you live. For companies, the place of jurisdiction is Budapest. If any provision is invalid, the remaining provisions remain in effect."),
("p","The EU Commission provides a platform for online dispute resolution. We are neither obliged nor willing to take part in dispute resolution proceedings before a consumer arbitration board."),
("p","Last updated: 6 December 2026."),
]
start=src.find('<div style="max-width:860px;margin:0 auto;width:100%;display:flex;flex-direction:column;gap:16px">')
end=src.find('</div></div></section>',start)
io='<div style="max-width:860px;margin:0 auto;width:100%;display:flex;flex-direction:column;gap:16px">'
de=src[:start]+io+render(DE)+src[end:]
de=de.replace("<title>Datenschutzerklärung | Pitch Experts</title>","<title>Teilnahmebedingungen | Pitch Experts</title>").replace(">Datenschutzerklärung</h1>",">Teilnahmebedingungen</h1>")
de=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Teilnahmebedingungen für die offenen Online-Kurse der Pitch Experts Kft.: Buchung, Preise, Mindestteilnehmerzahl, Stornierung, Umbuchung und Widerrufsrecht.">',de,1)
en=src[:start]+io+render(EN)+src[end:]
en=en.replace('<html lang="de">','<html lang="en">').replace("<title>Datenschutzerklärung | Pitch Experts</title>","<title>Terms of participation | Pitch Experts</title>").replace(">Datenschutzerklärung</h1>",">Terms of participation</h1>").replace('name="NavNeu"','name="NavEN"').replace('name="FooterNeu"','name="FooterEN"')
en=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Terms of participation for the open online courses of Pitch Experts Kft.: booking, prices, minimum numbers, cancellation and rebooking.">',en,1)
open(L+"TeilnahmeNeu.dc.html","w").write(de); open(L+"TeilnahmeEN.dc.html","w").write(en)
# Datenschutz EN meta fix
d=open(L+"DatenschutzEN.dc.html").read()
d=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Privacy policy of Pitch Experts Kft.: which data we process on the website, for enquiries, downloads and course bookings, and what rights you have.">',d,1)
open(L+"DatenschutzEN.dc.html","w").write(d)
print("ok",H[:40])
