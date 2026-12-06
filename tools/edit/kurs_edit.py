import re,json
L='/home/claude/live21/'
KURS=['KursNeu','KursDatenNeu','KursEssentialsNeu','KursStoryliningNeu','KursStorytellingNeu','KursOnlineNeu']
PRICE={'KursEssentialsNeu':'498 €','KursNeu':'498 €','KursDatenNeu':'498 €','KursStoryliningNeu':'649 €','KursStorytellingNeu':'649 €','KursOnlineNeu':'249 €'}
NEXT={'KursEssentialsNeu':'21. Januar 2027'}
P='style="margin: 0; font-size: 17px; line-height: 1.6; color: rgba(27,27,30,0.72)"'
H3='style="margin: 0; font-size: 20px; line-height: 1.3; font-weight: 600; color: #1B1B1E"'
def block(t,d): return f'<div style="display: flex; flex-direction: column; gap: 8px"><h3 {H3}>{t}</h3><p {P}>{d}</p></div>'
def row(t,d): return f'<div style="display: grid; grid-template-columns: 180px minmax(0, 1fr); gap: 24px; padding: 20px 0; border-top: 1px solid rgba(27,27,30,0.14)"><span style="font-size: 17px; font-weight: 600; color: #1B1B1E">{t}</span><span {P.replace("margin: 0; ","")}>{d}</span></div>'
NEW=(f'<p style="margin: 0; font-size: 20px; line-height: 1.5; color: rgba(27,27,30,0.72)">Jeder Kurs läuft live über Microsoft Teams, in Gruppen mit höchstens 20 Teilnehmenden. Eine Session dauert 90 Minuten.</p>'
 '<div class="kw3" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px; padding: 8px 0 16px">'
 +block('Theorie','Wir erklären die Regeln und Konzepte, nach denen Beratungen und Banken ihre Folien bauen. Sie basieren auf über 15 Jahren Erfahrung in der Consulting- und Finance-Industrie.')
 +block('Praxisbeispiele','Zu jedem Konzept zeigen wir echte Beispiele. So siehst du, wie es auf einer Folie aussieht und warum es funktioniert.')
 +block('Übungen','Du setzt das Gelernte direkt um, in einer Pitch-Experts-Übungsvorlage. Die Vorlage behältst du nach dem Kurs.')
 +'</div><div class="kw-ab" style="display: flex; flex-direction: column; border-bottom: 1px solid rgba(27,27,30,0.14)">'
 +row('Nach der Buchung','Du bekommst eine Bestätigung per E-Mail. Sobald die Zahlung da ist, schicken wir dir den Teams-Link und eine Kalendereinladung.')
 +row('Im Kurs','Du brauchst PowerPoint auf deinem Rechner, für die Übungen. Fragen kannst du jederzeit stellen.')
 +row('Nach dem Kurs','Du bekommst eine Teilnahmebestätigung. Die Übungsvorlage gehört dir.')
 +'</div>')
OLD_P='<p style="margin: 0; font-size: 17px; line-height: 1.6; color: rgba(27,27,30,0.72)">Theorie, Praxisbeispiele und Übungen in einer Pitch-Experts-Übungsvorlage. Die Konzepte basieren auf über 15 Jahren Erfahrung in der Consulting- und Finance-Industrie.</p>'
OLD_PRICE='<span style="font-size: 20px; font-weight: 700">ab 249 €</span><span style="font-size: 14px; color: rgba(27,27,30,0.6)">Nächster Termin: [Datum]</span>'
NEW_PRICE='<span style="font-size: 20px; font-weight: 700">{{c.price}} <span style="font-size: 14px; font-weight: 500; color: rgba(27,27,30,0.6)">pro Person, zzgl. MwSt.</span></span><span style="font-size: 14px; color: rgba(27,27,30,0.6)">Nächster Termin: {{c.next}}</span>'
for k in KURS:
    f=L+k+'.dc.html'; s=open(f).read()
    assert OLD_P in s,k; s=s.replace(OLD_P,NEW)
    s=s.replace('align-items: start">\n<h2 style="margin: 0; font-size: 48px; line-height: 1.1; font-weight: 500; letter-spacing: -0.02em">So arbeiten wir</h2>\n<div style="display: flex; flex-direction: column; gap: 24px">','align-items: start">\n<h2 style="margin: 0; font-size: 48px; line-height: 1.1; font-weight: 500; letter-spacing: -0.02em">So arbeiten wir</h2>\n<div style="display: flex; flex-direction: column; gap: 32px">')
    assert OLD_PRICE in s,k+' price'; s=s.replace(OLD_PRICE,NEW_PRICE)
    for kk,v in PRICE.items():
        a=f'"href": "{kk}.dc.html",'
        if a in s: s=s.replace(a,a+f' "price": "{v}", "next": "{NEXT.get(kk,"[Datum]")}",')
    s=s.replace('Live per Microsoft Teams oder Zoom, in Modulen à 90 Minuten. Die Zugangsdaten bekommst du nach der Buchung.','Live über Microsoft Teams, in Modulen à 90 Minuten. Den Teams-Link bekommst du, sobald die Zahlung da ist.')
    if k in NEXT:
        s=re.sub(r"const raw = \[.*?\];","const raw = [{ t: '21. Januar 2027', s: 'Deutsch · 9:00–10:30 und 15:30–17:00 Uhr' }];",s,count=1)
        s=s.replace('2 × 90 Minuten · Nächster Termin: [Datum]','2 × 90 Minuten · Nächster Termin: 21. Januar 2027')
    open(f,'w').write(s); print('ok',k)
f=L+'TrainingNeu.dc.html'; s=open(f).read()
s=s.replace('Live per Teams oder Zoom, in Modulen à 90 Minuten.','Live über Microsoft Teams, in Modulen à 90 Minuten.')
s=s.replace("Live per Microsoft Teams oder Zoom, in Modulen à 90 Minuten. Die Zugangsdaten bekommt ihr nach der Buchung.","Live über Microsoft Teams, in Modulen à 90 Minuten. Den Teams-Link bekommt ihr, sobald die Zahlung da ist.")
s=s.replace('<span style="font-size: 14px; color: rgba(27,27,30,0.6)">Nächster Termin: [Datum]</span>','<span style="font-size: 14px; color: rgba(27,27,30,0.6)">Nächster Termin: {{c.next}}</span>')
for kk in PRICE: 
    a=f"price: '{PRICE[kk]}',"; b=f"href: '{kk}.dc.html', "+a
    s=s.replace(b,b+f" next: '{NEXT.get(kk,'[Datum]')}',")
open(f,'w').write(s); print('training', s.count("next: '"))
