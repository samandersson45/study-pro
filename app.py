
import streamlit as st
import random
from datetime import date

st.set_page_config(page_title="STUDY PRO", page_icon="🎓", layout="wide")

# ---------- Design ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:#0b1220;color:#e8eef9;}
[data-testid="stSidebar"] {background:#101b2e;border-right:1px solid #263957;}
.block-container {max-width:1220px;padding-top:1.6rem;padding-bottom:3rem;}
.hero {padding:30px 34px;border-radius:24px;background:linear-gradient(120deg,#14233e,#203e68 58%,#28527b);border:1px solid #345477;margin-bottom:22px;}
.hero h1 {font-size:2.45rem;color:#fff;margin:0;font-weight:800;letter-spacing:-1px;}
.hero p {color:#c6d6eb;margin:8px 0 0 0;font-size:1rem;}
.eyebrow {color:#91bce9;text-transform:uppercase;letter-spacing:2px;font-size:.72rem;font-weight:700;}
.panel {background:#121e32;border:1px solid #263a59;border-radius:18px;padding:20px 22px;margin-bottom:14px;}
.module {background:#121e32;border:1px solid #263a59;border-radius:18px;padding:18px;min-height:145px;}
.module h3 {color:#f3f7ff;margin:8px 0 6px 0;}
.muted {color:#9aabc4;font-size:.9rem;}
.tag {color:#9fc4ed;font-size:.74rem;font-weight:700;letter-spacing:1px;text-transform:uppercase;}
div[data-testid="stMetric"] {background:#121e32;border:1px solid #263a59;padding:16px;border-radius:16px;}
div[data-testid="stMetricLabel"] {color:#a9bad2;}
div[data-testid="stMetricValue"] {color:#f5f8ff;}
.stButton>button {border-radius:11px;border:1px solid #38577f;background:#1d3556;color:#f5f8ff;font-weight:600;min-height:40px;}
.stButton>button:hover {border-color:#77a9e3;color:white;background:#27476f;}
.stTextArea textarea {background:#0d1728;color:#f1f5fb;border:1px solid #304766;border-radius:12px;}
.stSelectbox div[data-baseweb="select"]>div {background:#0d1728;border-color:#304766;color:#f1f5fb;}
hr {border-color:#263a59;}
</style>
""", unsafe_allow_html=True)

# ---------- Official study plan transcribed from the user's photo ----------
COURSES = [
    {"name":"Baskurs","points":5,"start":"2026-08-24","end":"2026-08-30","kind":"Grundkurs","icon":"🧭","desc":"Introduktion till utbildningen och studierna."},
    {"name":"IT för ekonomer","points":15,"start":"2026-08-31","end":"2026-09-20","kind":"Teorikurs","icon":"💻","desc":"Digitala verktyg och IT i ekonomiarbetet."},
    {"name":"Redovisning och revision grund","points":40,"start":"2026-09-21","end":"2026-11-15","kind":"Teorikurs","icon":"📚","desc":"Grunder i redovisning, bokföring och revision."},
    {"name":"Handels-, associations- och avtalsrätt","points":20,"start":"2026-11-15","end":"2026-12-13","kind":"Pågående kurs","icon":"⚖️","desc":"Handelsrätt, associationsrätt och avtalsrätt."},
    {"name":"Arbetsrätt, löner och administration","points":30,"start":"2026-12-14","end":"2027-01-31","kind":"Kommande kurs","icon":"👥","desc":"Arbetsrätt, lönehantering och personaladministration."},
    {"name":"Redovisning och revision fördjupning","points":40,"start":"2027-02-01","end":"2027-03-28","kind":"Kommande kurs","icon":"📊","desc":"Fördjupade redovisnings- och revisionsmoment."},
    {"name":"Beskattning och mervärdesskatt","points":50,"start":"2027-03-29","end":"2027-06-06","kind":"Kommande kurs","icon":"🧾","desc":"Skatteregler, inkomstbeskattning och moms."},
    {"name":"Affärsengelska","points":10,"start":"2027-08-16","end":"2027-08-29","kind":"Kommande kurs","icon":"🌍","desc":"Engelska begrepp och kommunikation i affärslivet."},
    {"name":"LIA 1","points":55,"start":"2027-08-30","end":"2027-11-14","kind":"Praktik","icon":"🏢","desc":"Lärande i arbete – första praktikperioden."},
    {"name":"Ekonomistyrning och framtidens hållbara nyckeltal","points":30,"start":"2027-11-15","end":"2027-12-26","kind":"Teorikurs","icon":"📈","desc":"Budgetering, kalkylering, uppföljning och nyckeltal."},
    {"name":"Konsultativt arbetssätt","points":10,"start":"2028-01-03","end":"2028-01-16","kind":"Teorikurs","icon":"🤝","desc":"Kunddialog, rådgivning och professionellt bemötande."},
    {"name":"LIA 2","points":70,"start":"2028-01-17","end":"2028-04-23","kind":"Praktik","icon":"🏢","desc":"Lärande i arbete – andra praktikperioden."},
    {"name":"Examensarbete","points":25,"start":"2028-04-24","end":"2028-05-28","kind":"Examensarbete","icon":"🎓","desc":"Självständigt arbete kopplat till yrkesrollen."},
]

# Each item: course, section, question, options, correct index, explanation
Q = []
def add(course, section, question, options, correct, explanation):
    Q.append({"course":course,"section":section,"question":question,"options":options,"correct":correct,"explanation":explanation})

# Handels-, associations- och avtalsrätt
C="Handels-, associations- och avtalsrätt"
add(C,"Avtalsrätt – anbud och accept","När blir ett avtal normalt bindande enligt anbud-acceptmodellen?",["När ett anbud accepteras i rätt tid och utan ändringar","När någon läser ett erbjudande","Först när avtalet registreras","När parterna börjar förhandla"],0,"En ren accept i rätt tid leder normalt till ett bindande avtal.")
add(C,"Avtalsrätt – anbud och accept","Vad är en oren accept?",["En accept som kommer före anbudet","En accept som ändrar eller lägger till villkor","Ett muntligt avtal","Ett avtal utan underskrift"],1,"En oren accept räknas normalt som avslag i förening med ett nytt anbud.")
add(C,"Avtalsrätt – fullmakt","Vad är skillnaden mellan behörighet och befogenhet?",["Det är samma sak","Behörighet är interna instruktioner","Behörighet är den yttre ramen; befogenhet är interna instruktioner","Befogenhet gäller bara muntliga avtal"],2,"Om behörigheten överskrids blir huvudmannen normalt inte bunden. Om bara befogenheten överskrids kan huvudmannen ändå bli bunden om tredje man är i god tro.")
add(C,"Avtalsrätt – ogiltighet","Vad innebär jämkning av ett avtal?",["Att avtalet automatiskt förlängs","Att ett oskäligt villkor ändras eller lämnas utan avseende","Att avtalet alltid sägs upp","Att en part får bestämma alla villkor"],1,"Avtalsvillkor kan jämkas enligt 36 § avtalslagen.")
add(C,"Associationsrätt – företagsformer","Vad är en juridisk person?",["En person som arbetar som jurist","En organisation som kan ha rättigheter och skyldigheter i eget namn","En privatperson med F-skatt","En person som äger aktier"],1,"Aktiebolag och handelsbolag är exempel på juridiska personer.")
add(C,"Associationsrätt – aktiebolag","Vilket organ är aktiebolagets högsta beslutande organ?",["VD","Styrelsen","Bolagsstämman","Revisorn"],2,"På bolagsstämman utövar aktieägarna sin beslutanderätt.")
add(C,"Associationsrätt – ansvar","Hur ansvarar bolagsmän i ett handelsbolag normalt för bolagets skulder?",["Endast med sin insats","Personligt och solidariskt","Aldrig personligen","Endast om de är styrelseledamöter"],1,"En borgenär kan i regel kräva hela skulden av en av bolagsmännen.")
add(C,"Handelsrätt – köprätt","Vilken lag gäller normalt när en privatperson köper en vara av ett företag?",["Köplagen","Konsumentköplagen","Avtalslagen","Räntelagen"],1,"Konsumentköplagen gäller köp av varor mellan näringsidkare och konsument.")
add(C,"Handelsrätt – köprätt","Vad innebär säljarens dröjsmål?",["Att varan har ett fel","Att varan inte levereras i rätt tid","Att köparen betalar för tidigt","Att säljaren lämnar garanti"],1,"Dröjsmål kan ge köparen olika påföljder beroende på omständigheterna.")
add(C,"Handelsrätt – konsumenträtt","Är en fysisk butik skyldig att erbjuda öppet köp?",["Ja, alltid i 30 dagar","Nej, öppet köp är normalt frivilligt","Ja, men bara på kläder","Nej, öppet köp är förbjudet"],1,"Det finns ingen generell lagstadgad ångerrätt vid köp i fysisk butik.")
add(C,"Handelsrätt – konsumenträtt","Vad är skillnaden mellan garanti och reklamationsrätt?",["Ingen skillnad","Garanti är frivillig; reklamationsrätt följer av lag","Reklamationsrätt är alltid kortare än garanti","Garanti gäller bara begagnade varor"],1,"En garanti får inte försämra konsumentens lagstadgade rättigheter.")
add(C,"Handelsrätt – skadestånd","Vad betyder culpa?",["Avsikt att tjäna pengar","Vårdslöshet eller oaktsamhet","Ett avtalsvillkor","En typ av försäkring"],1,"Culpa är en vanlig grund för skadeståndsansvar.")
add(C,"Handelsrätt – skadestånd","Vad innebär principalansvar?",["Att kunden ansvarar för företagets skulder","Arbetsgivarens ansvar för skador som anställda orsakar i tjänsten","Att styrelsen alltid betalar privata skulder","Att en anställd aldrig kan bli ansvarig"],1,"Arbetsgivaren kan enligt skadeståndslagen ansvara för skador som arbetstagare vållar genom fel eller försummelse i tjänsten.")
add(C,"Handelsrätt – kredit och pant","Vad är pant?",["En avgift för ett lån","Egendom som lämnas som säkerhet för en skuld","En typ av ränta","Ett muntligt löfte"],1,"Panten kan under vissa förutsättningar användas för att få betalt om skulden inte betalas.")
add(C,"Handelsrätt – kredit och pant","Vad är borgen?",["Ett lån utan ränta","Ett åtagande att betala om låntagaren inte betalar","En pant i fast egendom","En betalningspåminnelse"],1,"En borgensman går i borgen för någon annans skuld.")

# IT för ekonomer
C="IT för ekonomer"
add(C,"Digital arbetsmiljö","Vad är tvåfaktorsautentisering?",["Att använda två olika lösenord samtidigt","Att verifiera identiteten med två olika typer av bevis","Att dela lösenord med en kollega","Att logga in två gånger på samma sida"],1,"Tvåfaktorsautentisering lägger till ett extra skydd utöver lösenordet.")
add(C,"Informationssäkerhet","Vad är phishing?",["En metod för säkerhetskopiering","Ett försök att lura någon att lämna ut information eller klicka på skadliga länkar","Ett bokföringsprogram","En typ av kalkylblad"],1,"Var uppmärksam på avsändare, länkar och oväntade bilagor.")
add(C,"Excel","Vilken funktion används vanligtvis för att summera ett cellområde i Excel?",["MEDEL","ANTAL","SUMMA","LETARAD"],2,"SUMMA adderar värden i angivna celler.")
add(C,"Informationshantering","Varför ska ekonomiska filer ha tydlig versionshantering?",["För att göra filerna större","För att kunna se ändringar och undvika att fel version används","För att slippa säkerhetskopior","För att alla ska kunna redigera allt"],1,"Versionshantering minskar risken för förlorade ändringar och felaktiga underlag.")

# Redovisning grund
C="Redovisning och revision grund"
add(C,"Bokföring","Vad är en verifikation?",["En budget","Ett underlag som dokumenterar en affärshändelse","En årsredovisning","En skattedeklaration"],1,"En verifikation ska göra det möjligt att förstå och kontrollera bokföringsposten.")
add(C,"Bokföring","Vad visar en balansräkning?",["Intäkter och kostnader under året","Tillgångar, skulder och eget kapital vid en viss tidpunkt","Endast företagets bankkonto","Bara årets moms"],1,"Balansräkningen visar företagets ekonomiska ställning på balansdagen.")
add(C,"Bokföring","Vad visar en resultaträkning?",["Tillgångar och skulder","Intäkter och kostnader under en period","Endast in- och utbetalningar","Företagets ägare"],1,"Resultaträkningen visar periodens resultat.")
add(C,"Moms","Vad är utgående moms?",["Moms på företagets inköp","Moms som företaget lägger på sin försäljning","Företagets vinstskatt","En arbetsgivaravgift"],1,"Utgående moms tas normalt ut vid momspliktig försäljning.")
add(C,"Periodisering","Vad innebär periodisering?",["Att avsluta ett bankkonto","Att hänföra intäkter och kostnader till rätt period","Att betala alla fakturor direkt","Att räkna om valutor"],1,"Periodisering gör att resultatet belastas av rätt periods intäkter och kostnader.")
add(C,"Avskrivningar","Vad innebär en planenlig avskrivning?",["Att tillgången skrivs upp varje år","Att anskaffningsvärdet fördelas över nyttjandeperioden","Att tillgången säljs","Att hela kostnaden alltid tas direkt"],1,"Avskrivningen fördelar kostnaden för en anläggningstillgång över dess bedömda nyttjandeperiod.")
add(C,"Revision","Vad är revisionens grundläggande syfte?",["Att garantera framtida vinst","Att granska företagets redovisning och förvaltning enligt tillämpliga regler","Att sköta den löpande bokföringen","Att bestämma företagets priser"],1,"Revision är en oberoende granskning, inte en garanti för att inga fel finns.")

# Employment and payroll
C="Arbetsrätt, löner och administration"
add(C,"Arbetsrätt","Vad reglerar LAS?",["Semesterlön","Anställningsskydd","Mervärdesskatt","Bokföringsskyldighet"],1,"LAS är lagen om anställningsskydd.")
add(C,"Arbetsrätt","Vad är skillnaden mellan uppsägning och avsked?",["Ingen skillnad","Uppsägning avslutar anställningen efter uppsägningstid; avsked innebär omedelbart avslut vid grovt åsidosättande","Avsked kräver alltid tre månaders uppsägningstid","Uppsägning kan bara ske muntligt"],1,"Avsked är en mer ingripande åtgärd och kräver att arbetstagaren grovt åsidosatt sina skyldigheter.")
add(C,"Löneadministration","Vad är bruttolön?",["Lön efter skatt","Lön före skatteavdrag","Endast ob-tillägg","Arbetsgivarens totala lönekostnad"],1,"Bruttolön är lönen före preliminärskatt.")
add(C,"Löneadministration","Vad är nettolön?",["Lön före skatt","Lön efter skatteavdrag","Lön inklusive arbetsgivaravgifter","Semesterlöneskuld"],1,"Nettolön är beloppet som betalas ut efter skatteavdrag.")
add(C,"Löneadministration","Vad är arbetsgivaravgifter?",["Skatt som den anställde betalar privat","Avgifter arbetsgivaren betalar på ersättning för arbete","En avgift till facket","En typ av moms"],1,"Arbetsgivaravgifter finansierar bland annat socialförsäkringssystemet.")

# Accounting advanced
C="Redovisning och revision fördjupning"
add(C,"Bokslut","Vad är en interimsskuld?",["En tillgång som ska säljas","En skuld som avser en kostnad eller intäkt som hör till en annan period","Ett långfristigt banklån","En kundfordran"],1,"Interimsskulder används vid periodisering, exempelvis upplupna kostnader och förutbetalda intäkter.")
add(C,"Bokslut","Vad innebär försiktighetsprincipen?",["Att alltid redovisa högsta möjliga vinst","Att vara försiktig med värdering av tillgångar och intäkter och beakta risker","Att aldrig göra avskrivningar","Att alltid skjuta upp kostnader"],1,"Principen ska motverka att tillgångar och resultat övervärderas.")
add(C,"Analys","Vad betyder soliditet?",["Företagets förmåga att betala fakturor i morgon","Andelen av tillgångarna som finansieras med eget kapital","Årets omsättning","Lageromsättningshastighet"],1,"Soliditet är ett mått på långsiktig finansiell styrka.")
add(C,"Analys","Vad mäter likviditet?",["Långsiktig lönsamhet","Förmågan att betala kortfristiga skulder","Ägarnas avkastning","Omsättning per anställd"],1,"Likviditet handlar om kortsiktig betalningsförmåga.")

# Tax and VAT
C="Beskattning och mervärdesskatt"
add(C,"Moms","Vad är ingående moms?",["Moms på företagets försäljning","Moms på företagets inköp","Bolagsskatt","Arbetsgivaravgift"],1,"Ingående moms är moms som företaget betalar på inköp i verksamheten.")
add(C,"Moms","Vad händer normalt om utgående moms är större än avdragsgill ingående moms?",["Företaget får tillbaka mellanskillnaden","Företaget betalar mellanskillnaden","Momsen blir automatiskt noll","Beloppet blir en kundfordran"],1,"Skillnaden redovisas normalt som moms att betala.")
add(C,"Skatt","Vad är preliminärskatt?",["En extra momsavgift","Skatt som betalas löpande under beskattningsåret","En frivillig försäkring","En avgift för bokföringsprogram"],1,"Preliminärskatt betalas löpande och stäms av mot slutlig skatt.")
add(C,"Skatt","Vad är en periodiseringsfond i ett aktiebolag?",["En fond för pensionsutbetalningar","En möjlighet att skjuta upp beskattning av en del av vinsten","Ett bankkonto för moms","En typ av aktiekapital"],1,"Periodiseringsfond kan jämna ut beskattningsresultat mellan år enligt skattereglerna.")

# Business English
C="Affärsengelska"
add(C,"Ekonomiska begrepp","Vad betyder 'accounts payable'?",["Kundfordringar","Leverantörsskulder","Eget kapital","Omsättning"],1,"Accounts payable är skulder till leverantörer.")
add(C,"Ekonomiska begrepp","Vad betyder 'income statement'?",["Balansräkning","Resultaträkning","Kassaflödesanalys","Faktura"],1,"Income statement är resultaträkning.")
add(C,"Ekonomiska begrepp","Vad betyder 'invoice'?",["Kvitto","Faktura","Budget","Lönespecifikation"],1,"Invoice betyder faktura.")

# Management accounting
C="Ekonomistyrning och framtidens hållbara nyckeltal"
add(C,"Budget","Vad är en resultatbudget?",["En plan över tillgångar och skulder","En prognos över intäkter och kostnader under en period","En lista över anställda","En sammanställning av gamla fakturor"],1,"Resultatbudgeten uppskattar framtida intäkter och kostnader.")
add(C,"Kalkylering","Vad är täckningsbidrag?",["Försäljningspris minus rörliga kostnader","Omsättning minus alla skulder","Tillgångar minus eget kapital","Resultat före skatt"],0,"Täckningsbidrag visar hur mycket som återstår för att täcka fasta kostnader och ge vinst.")
add(C,"Nyckeltal","Varför använder företag nyckeltal?",["För att ersätta all bokföring","För att följa upp och analysera verksamhetens utveckling","För att slippa budgetera","För att automatiskt höja vinsten"],1,"Nyckeltal gör det lättare att jämföra och följa upp prestationer.")
add(C,"Hållbarhet","Vad kan ett hållbarhetsnyckeltal mäta?",["Endast årets nettovinst","Exempelvis energianvändning, utsläpp eller resursförbrukning","Enbart kundfordringar","Antalet verifikationer"],1,"Hållbarhetsmått kan komplettera finansiella nyckeltal.")

# Consultative working methods
C="Konsultativt arbetssätt"
add(C,"Kunddialog","Vad är en öppen fråga i ett kundmöte?",["En fråga som kan besvaras med ja eller nej","En fråga som uppmuntrar kunden att beskriva behov och situation","En fråga som bara gäller pris","En fråga som inte behöver besvaras"],1,"Öppna frågor hjälper rådgivaren att förstå kundens behov.")
add(C,"Professionellt bemötande","Vad bör en redovisningskonsult göra om kunden lämnar ofullständigt underlag?",["Gissa och bokföra direkt","Be om komplettering och dokumentera vad som saknas","Radera uppgifterna","Låta bli att informera kunden"],1,"Korrekt och spårbar redovisning kräver tillräckliga underlag.")

# Short-answer prompts with model answers
OPEN = [
(C,"Köprätt","En konsument köper en ny vara som inte fungerar. Vad bör kunden göra?","Reklamera felet till säljaren och beskriva felet. Spara gärna kvitto och dokumentation."),
("Handels-, associations- och avtalsrätt","Avtalsrätt","Ett företag erbjuder en tjänst för 10 000 kr. Kunden svarar ja men kräver priset 8 000 kr. Vad blir svaret juridiskt?","Det är en oren accept som normalt räknas som ett nytt anbud."),
("Handels-, associations- och avtalsrätt","Associationsrätt","Två personer driver ett handelsbolag. Kan en leverantör kräva hela skulden av bara en av dem?","Ja. Bolagsmännen har normalt personligt och solidariskt ansvar."),
("Arbetsrätt, löner och administration","Lön","Förklara skillnaden mellan brutto- och nettolön.","Bruttolön är lön före skatt. Nettolön är beloppet efter skatteavdrag."),
("Redovisning och revision grund","Bokföring","Varför måste en affärshändelse ha en verifikation?","För att bokföringen ska kunna kontrolleras och förstås i efterhand."),
("Redovisning och revision grund","Periodisering","Företaget får en elfaktura i januari som gäller december. Vilket bokslutsarbete kan behövas?","Kostnaden kan behöva periodiseras till december eftersom den hör till den perioden."),
("Beskattning och mervärdesskatt","Moms","Förklara skillnaden mellan ingående och utgående moms.","Ingående moms finns på inköp. Utgående moms finns på försäljning."),
("Ekonomistyrning och framtidens hållbara nyckeltal","Budget","Varför gör ett företag en budget?","För att planera och följa upp intäkter, kostnader och verksamhetens ekonomi."),
("Konsultativt arbetssätt","Kunddialog","En kund förstår inte varför du behöver fler underlag. Hur förklarar du det på ett professionellt sätt?","Förklara lugnt vilket underlag som saknas, varför det behövs och hur det påverkar korrekt redovisning."),
("IT för ekonomer","Informationssäkerhet","Du får ett mejl som ser ut att komma från banken och ber dig logga in via en länk. Vad gör du?","Klicka inte på länken. Kontrollera avsändaren via en betrodd kanal och rapportera misstänkt mejl."),
]

# ---------- State ----------
if "page" not in st.session_state: st.session_state.page = "Översikt"
if "done" not in st.session_state: st.session_state.done = set()
if "seen" not in st.session_state: st.session_state.seen = set()
if "exam_questions" not in st.session_state: st.session_state.exam_questions = None
if "exam_score" not in st.session_state: st.session_state.exam_score = None
if "selected_course" not in st.session_state: st.session_state.selected_course = C

course_names = [x["name"] for x in COURSES]
def course_status(course):
    today = date.today()
    s = date.fromisoformat(course["start"]); e = date.fromisoformat(course["end"])
    if today < s: return "Kommande"
    if today > e: return "Avslutad"
    return "Pågår"

# ---------- Navigation ----------
with st.sidebar:
    st.markdown("## 🎓 STUDY PRO")
    st.caption("Din studieportal · Redovisningsekonom")
    st.markdown("---")
    for p in ["Översikt","Mina kurser","Träna frågor","Prov","Framsteg","Studietips"]:
        if st.button(("● " if st.session_state.page==p else "  ")+p,key="nav_"+p,use_container_width=True):
            st.session_state.page=p
            st.rerun()
    st.markdown("---")
    st.caption("Utbildningsplan: 400 YH-poäng")
    st.caption("Kursperiod: augusti 2026 – maj 2028")

st.markdown("""
<div class="hero">
 <div class="eyebrow">PERSONLIG STUDIEPLATTFORM</div>
 <h1>STUDY PRO <span style="font-size:1.5rem">🎓</span></h1>
 <p>En kurs i taget. Träna, repetera och följ dina framsteg genom hela utbildningen.</p>
</div>
""",unsafe_allow_html=True)

total = len(Q)+len(OPEN)
done = len(st.session_state.done)

if st.session_state.page=="Översikt":
    st.markdown("### Välkommen till din studieportal")
    a,b,c = st.columns(3)
    a.metric("Kurser i utbildningen",len(COURSES))
    b.metric("Övningsfrågor",total)
    c.metric("Markerade klara",done)
    st.progress(min(done/max(total,1),1.0))
    st.markdown("### Fortsätt där du är")
    current = next((x for x in COURSES if x["name"]=="Handels-, associations- och avtalsrätt"),COURSES[0])
    st.markdown(f'<div class="panel"><div class="tag">Nuvarande kurs enligt kursplanen</div><h2 style="color:#fff;margin:8px 0">{current["icon"]} {current["name"]}</h2><p class="muted">{current["desc"]}</p><b>{current["points"]} YH-poäng</b> · {current["start"]} – {current["end"]}</div>',unsafe_allow_html=True)
    if st.button("Fortsätt träna i nuvarande kurs →",type="primary"):
        st.session_state.selected_course=current["name"]; st.session_state.page="Träna frågor"; st.rerun()
    st.markdown("### Utbildningens kurser")
    cols=st.columns(3)
    for i,course in enumerate(COURSES):
        status=course_status(course)
        with cols[i%3]:
            st.markdown(f'<div class="module"><div style="font-size:1.6rem">{course["icon"]}</div><div class="tag">{status} · {course["points"]} YH-poäng</div><h3>{course["name"]}</h3><div class="muted">{course["desc"]}</div><div class="muted" style="margin-top:10px">{course["start"]} – {course["end"]}</div></div>',unsafe_allow_html=True)
            if st.button("Öppna kurs",key=f"course_{i}",use_container_width=True):
                st.session_state.selected_course=course["name"]; st.session_state.page="Träna frågor"; st.rerun()

elif st.session_state.page=="Mina kurser":
    st.markdown("### Hela utbildningsplanen")
    st.info("Kursnamn, datum och YH-poäng är avlästa från kursplanen du skickade. Kursbeskrivningarna är korta sammanfattningar utifrån kursnamnen.")
    for course in COURSES:
        status=course_status(course)
        with st.expander(f'{course["icon"]} {course["name"]} · {course["points"]} p · {status}'):
            st.write(course["desc"])
            st.write(f'**Period:** {course["start"]} – {course["end"]}')
            st.write(f'**Omfattning:** {course["points"]} YH-poäng')
            n=sum(1 for q in Q if q["course"]==course["name"])
            no=sum(1 for x in OPEN if x[0]==course["name"])
            st.write(f"**Övningsmaterial i portalen:** {n} flervalsfrågor och {no} resonemangsfrågor.")
            if n or no:
                if st.button("Träna på kursen",key="train_"+course["name"]):
                    st.session_state.selected_course=course["name"]; st.session_state.page="Träna frågor"; st.rerun()

elif st.session_state.page=="Träna frågor":
    st.markdown("### Träna på ett kursavsnitt")
    selected=st.selectbox("Välj kurs",course_names,index=course_names.index(st.session_state.selected_course) if st.session_state.selected_course in course_names else 0)
    st.session_state.selected_course=selected
    questions=[q for q in Q if q["course"]==selected]
    opens=[o for o in OPEN if o[0]==selected]
    if not questions and not opens:
        st.warning("Det finns ännu inga färdiga övningsfrågor för den här kursen. Lägg till kursmaterial eller anteckningar så kan frågorna byggas ut efter undervisningen.")
    else:
        sections=sorted(set([q["section"] for q in questions]+[o[1] for o in opens]))
        section=st.selectbox("Välj avsnitt",["Alla avsnitt"]+sections)
        if section!="Alla avsnitt":
            questions=[q for q in questions if q["section"]==section]
            opens=[o for o in opens if o[1]==section]
        st.caption(f"{len(questions)} flervalsfrågor · {len(opens)} frågor med egna svar")
        tab1,tab2=st.tabs(["Flervalsfrågor","Skriv egna svar"])
        with tab1:
            if not questions: st.info("Inga flervalsfrågor i detta avsnitt ännu.")
            for i,q in enumerate(questions):
                key=f'{q["course"]}|{q["section"]}|{q["question"]}'
                with st.container(border=True):
                    st.markdown(f'**{i+1}. {q["question"]}**')
                    ans=st.radio("Välj ett svar",q["options"],key="radio_"+key,index=None,label_visibility="collapsed")
                    if st.button("Rätta",key="grade_"+key):
                        st.session_state.seen.add(key)
                        if ans==q["options"][q["correct"]]: st.session_state.done.add(key)
                        else: st.session_state.done.discard(key)
                    if key in st.session_state.seen:
                        if ans==q["options"][q["correct"]]: st.success("Rätt svar!")
                        else: st.error("Inte riktigt. Rätt svar: "+q["options"][q["correct"]])
                        st.info(q["explanation"])
        with tab2:
            if not opens: st.info("Inga resonemangsfrågor i detta avsnitt ännu.")
            for i,o in enumerate(opens):
                course,section,q,a=o
                key=f"open|{course}|{section}|{i}"
                with st.container(border=True):
                    st.markdown(f"**{i+1}. {q}**")
                    st.text_area("Skriv ditt svar med egna ord",key="answer_"+key,height=90)
                    x,y=st.columns([1,4])
                    with x:
                        if st.button("Visa facit",key="show_"+key): st.session_state.seen.add(key)
                    with y:
                        if st.button("Markera som klar ✓",key="mark_"+key): st.session_state.done.add(key)
                    if key in st.session_state.seen: st.success("Förslag på svar: "+a)

elif st.session_state.page=="Prov":
    st.markdown("### Provläge")
    st.write("Starta ett prov med slumpade flervalsfrågor. Du får resultat och facit efter inlämning.")
    if st.session_state.exam_questions is None:
        chosen=st.selectbox("Välj kurs",["Blandat från alla kurser"]+course_names)
        count=st.select_slider("Antal frågor",[5,10,15,20],value=10)
        if st.button("Starta prov",type="primary"):
            pool=Q if chosen=="Blandat från alla kurser" else [q for q in Q if q["course"]==chosen]
            if pool:
                st.session_state.exam_questions=random.sample(pool,min(count,len(pool)))
                st.session_state.exam_answers={}
                st.session_state.exam_score=None
                st.rerun()
            else: st.warning("Det finns ännu inga provfrågor för den kursen.")
    else:
        for i,q in enumerate(st.session_state.exam_questions):
            st.markdown(f'**{i+1}. {q["question"]}**')
            st.radio("Svar",q["options"],key=f"exam_ans_{i}",index=None,label_visibility="collapsed")
            st.markdown("---")
        if st.button("Lämna in provet",type="primary"):
            score=0
            for i,q in enumerate(st.session_state.exam_questions):
                ans=st.session_state.get(f"exam_ans_{i}")
                if ans==q["options"][q["correct"]]: score+=1
            st.session_state.exam_score=(score,len(st.session_state.exam_questions))
            st.session_state.exam_questions=None
            st.rerun()
    if st.session_state.exam_score:
        score,n=st.session_state.exam_score
        st.success(f"Resultat: {score} av {n} rätt – {round(score/n*100)} %.")
        if score/n>=.8: st.balloons()
        if st.button("Gör ett nytt prov"):
            st.session_state.exam_score=None; st.rerun()

elif st.session_state.page=="Framsteg":
    st.markdown("### Dina framsteg")
    st.metric("Markerade frågor",done,f"av {total}")
    st.progress(min(done/max(total,1),1.0))
    st.caption("Framsteg sparas i den aktiva appsessionen. För permanent sparning mellan enheter behöver vi senare lägga till databas eller inloggning.")
    for course in COURSES:
        n=sum(1 for q in Q if q["course"]==course["name"])+sum(1 for o in OPEN if o[0]==course["name"])
        if n:
            st.write(f'**{course["name"]}** · {n} övningar')

elif st.session_state.page=="Studietips":
    st.markdown("### Så får du ut mer av STUDY PRO")
    st.markdown("""
- Börja med ett avsnitt i taget.
- Försök svara utan att titta på facit.
- Säg gärna svaret högt och förklara varför.
- Använd provläget när du har repeterat flera avsnitt.
- Lägg in lärarens presentationer, anteckningar och instuderingsfrågor så kan frågebanken anpassas till exakt kursinnehåll.
    """)
    st.warning("Frågorna är övningsmaterial och inte en garanti för vad som kommer på provet. Kontrollera alltid mot kurslitteratur, lärarens material och gällande regler.")

st.markdown("---")
st.caption("STUDY PRO · Kursplanen återgiven från användarens bild. Övningsfrågor är studiestöd och kan byggas ut med kursmaterial.")
