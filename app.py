
import streamlit as st
import random

st.set_page_config(page_title="STUDY PRO", page_icon="🎓", layout="wide")

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:#0b1220;color:#e8eef9;}
[data-testid="stSidebar"] {background:#111c30;border-right:1px solid #263653;}
.block-container {max-width:1180px;padding-top:2rem;padding-bottom:3rem;}
.hero {padding:30px 34px;border-radius:24px;background:linear-gradient(120deg,#14233e 0%,#203e68 55%,#28527b 100%);border:1px solid #345477;margin-bottom:22px;}
.hero h1 {font-size:2.5rem;color:#fff;margin:0;font-weight:800;letter-spacing:-1px;}
.hero p {color:#c6d6eb;margin:8px 0 0 0;font-size:1.02rem;}
.eyebrow {color:#8fb9e8;text-transform:uppercase;letter-spacing:2px;font-size:.72rem;font-weight:700;}
.panel {background:#121e32;border:1px solid #263a59;border-radius:18px;padding:20px 22px;margin-bottom:14px;}
.module {background:#121e32;border:1px solid #263a59;border-radius:18px;padding:18px;height:100%;}
.module h3 {color:#f3f7ff;margin:8px 0 6px 0;}
.muted {color:#9aabc4;font-size:.9rem;}
.question {background:#121e32;border:1px solid #2a4163;border-radius:18px;padding:24px;margin:12px 0;}
div[data-testid="stMetric"] {background:#121e32;border:1px solid #263a59;padding:16px;border-radius:16px;}
div[data-testid="stMetricLabel"] {color:#a9bad2;}
div[data-testid="stMetricValue"] {color:#f5f8ff;}
.stButton>button {border-radius:11px;border:1px solid #38577f;background:#1d3556;color:#f5f8ff;font-weight:600;min-height:42px;}
.stButton>button:hover {border-color:#77a9e3;color:white;background:#27476f;}
.stTextArea textarea {background:#0d1728;color:#f1f5fb;border:1px solid #304766;border-radius:12px;}
.stSelectbox div[data-baseweb="select"]>div {background:#0d1728;border-color:#304766;color:#f1f5fb;}
hr {border-color:#263a59;}
</style>
""", unsafe_allow_html=True)

# ---------- Question bank ----------
# Each question: module, topic, question, answer, explanation, options, correct option index
BANK = [
{"module":"Avtalsrätt","topic":"Anbud och accept","q":"När blir ett avtal normalt bindande enligt anbud-acceptmodellen?","a":"När ett anbud accepteras i rätt tid och utan ändringar.","e":"En ren accept i rätt tid leder normalt till ett bindande avtal.","opts":["När någon muntligt säger att avtalet verkar bra","När ett anbud accepteras i rätt tid och utan ändringar","Först när avtalet registreras hos Bolagsverket","Alltid när parterna börjar förhandla"],"c":1},
{"module":"Avtalsrätt","topic":"Anbud och accept","q":"Vad är en oren accept?","a":"En accept som ändrar eller lägger till villkor.","e":"En oren accept räknas normalt som avslag i förening med ett nytt anbud.","opts":["En accept som kommer före anbudet","En accept som ändrar villkoren","Ett muntligt avtal","Ett avtal utan underskrift"],"c":1},
{"module":"Avtalsrätt","topic":"Anbud och accept","q":"Vad händer normalt om en accept kommer för sent?","a":"Den räknas som ett nytt anbud.","e":"Det finns undantag om anbudsgivaren inser att accepten skickats i tron att den kommit fram i tid och inte meddelar avsändaren.","opts":["Avtalet blir automatiskt bindande","Accepten räknas normalt som ett nytt anbud","Anbudet blir ogiltigt för alltid","Ingenting – tidsfristen saknar betydelse"],"c":1},
{"module":"Avtalsrätt","topic":"Fullmakt","q":"Vad är skillnaden mellan behörighet och befogenhet?","a":"Behörighet är den yttre ramen; befogenhet är interna instruktioner.","e":"Om fullmäktigen överskrider behörigheten blir huvudmannen normalt inte bunden. Överskrids bara befogenheten kan huvudmannen ändå bli bunden om tredje man är i god tro.","opts":["Det är två ord för samma sak","Behörighet är interna instruktioner, befogenhet den yttre ramen","Behörighet är den yttre ramen, befogenhet är interna instruktioner","Befogenhet gäller bara muntliga avtal"],"c":2},
{"module":"Avtalsrätt","topic":"Fullmakt","q":"Vad är en fullmakt?","a":"En rätt att företräda någon annan och ingå avtal för den personens räkning.","e":"Fullmaktsgivaren kan bli bunden av rättshandlingar inom fullmaktens gränser.","opts":["Ett kvitto på betalning","En rätt att företräda någon annan","Ett löfte om att betala en skuld","Ett avtal som alltid måste vara skriftligt"],"c":1},
{"module":"Avtalsrätt","topic":"Ogiltighet och jämkning","q":"Vad innebär svek enligt avtalslagen?","a":"Att någon vilseleder en annan för att få personen att ingå avtal.","e":"Svek kan medföra att avtalet blir ogiltigt.","opts":["Att någon ångrar ett köp","Att någon vilseleder en annan för att få till ett avtal","Att ett avtal blir dyrare än väntat","Att en part glömmer att betala"],"c":1},
{"module":"Avtalsrätt","topic":"Ogiltighet och jämkning","q":"Vad innebär jämkning av ett avtal?","a":"Att ett oskäligt villkor ändras eller lämnas utan avseende.","e":"Avtalsvillkor kan jämkas enligt 36 § avtalslagen.","opts":["Att avtalet automatiskt förlängs","Att ett oskäligt villkor ändras eller lämnas utan avseende","Att avtalet alltid sägs upp","Att en part får bestämma alla villkor"],"c":1},
{"module":"Avtalsrätt","topic":"Avtal i praktiken","q":"Kan ett muntligt avtal vara bindande?","a":"Ja, normalt. Vissa avtal har särskilda formkrav.","e":"Huvudregeln är att avtal kan ingås muntligt, men vissa avtal kräver särskild form.","opts":["Nej, aldrig","Ja, normalt","Bara mellan företag","Bara om två vittnen är närvarande"],"c":1},
{"module":"Avtalsrätt","topic":"Avtal i praktiken","q":"Vad innebär avtalsbrott?","a":"Att en part inte uppfyller det som avtalats.","e":"Exempel är att inte betala, leverera eller utföra en avtalad tjänst.","opts":["Att ett avtal skrivs under","Att en part inte uppfyller avtalet","Att ett avtal är muntligt","Att båda parter följer avtalet"],"c":1},

{"module":"Associationsrätt","topic":"Företagsformer","q":"Vad är en juridisk person?","a":"En organisation som kan ha rättigheter och skyldigheter i eget namn.","e":"Exempel är aktiebolag och handelsbolag.","opts":["En person som arbetar som jurist","En organisation som kan ha rättigheter och skyldigheter i eget namn","En privatperson med F-skatt","En person som äger aktier"],"c":1},
{"module":"Associationsrätt","topic":"Företagsformer","q":"Vilken beskrivning av ett aktiebolag stämmer bäst?","a":"Det är en egen juridisk person och ägarna har normalt begränsat ansvar.","e":"Det är bolaget som ansvarar för sina skulder, med vissa lagstadgade undantag.","opts":["Ägarna ansvarar alltid personligen för alla skulder","Det är en egen juridisk person med normalt begränsat ägaransvar","Det kan inte ingå avtal","Det måste alltid ha minst tio ägare"],"c":1},
{"module":"Associationsrätt","topic":"Företagsformer","q":"Hur ansvarar bolagsmän i ett handelsbolag normalt för bolagets skulder?","a":"Personligt och solidariskt.","e":"En borgenär kan i regel kräva hela skulden av en av bolagsmännen.","opts":["Endast med sin insats","Personligt och solidariskt","Aldrig personligen","Endast om de är styrelseledamöter"],"c":1},
{"module":"Associationsrätt","topic":"Aktiebolagets organisation","q":"Vilket organ är aktiebolagets högsta beslutande organ?","a":"Bolagsstämman.","e":"På bolagsstämman utövar aktieägarna sin beslutanderätt.","opts":["VD","Styrelsen","Bolagsstämman","Revisorn"],"c":2},
{"module":"Associationsrätt","topic":"Aktiebolagets organisation","q":"Vad ansvarar styrelsen huvudsakligen för?","a":"Bolagets organisation och förvaltning.","e":"Styrelsen ansvarar bland annat för bolagets organisation och kontrollen av ekonomin.","opts":["Att sköta alla kundfakturor personligen","Bolagets organisation och förvaltning","Att fatta alla beslut på bolagsstämman","Att ensam äga aktierna"],"c":1},
{"module":"Associationsrätt","topic":"Aktiebolagets organisation","q":"Vad är en firmatecknare?","a":"En person som får skriva under i företagets namn.","e":"Firmateckningsrätten visar vem som får företräda bolaget i avtal.","opts":["En person som granskar bokföringen","En person som får skriva under i företagets namn","En person som äger företagets varumärke","En person som alltid är VD"],"c":1},
{"module":"Associationsrätt","topic":"Kapital och ansvar","q":"Vad är aktiekapital?","a":"Det kapital som aktieägarna satsat i aktiebolaget.","e":"Aktiekapitalet är bundet eget kapital och har ett lagstadgat minimikrav.","opts":["Företagets årliga vinst","Det kapital aktieägarna satsat i bolaget","Alla företagets banklån","Pengar som bara får användas till löner"],"c":1},
{"module":"Associationsrätt","topic":"Kapital och ansvar","q":"När kan en kontrollbalansräkning behöva upprättas?","a":"När det finns skäl att anta att eget kapital understiger hälften av registrerat aktiekapital.","e":"Reglerna ska fånga upp situationer där aktiebolagets kapital kan vara förbrukat till mer än hälften.","opts":["Varje månad i alla aktiebolag","När det finns skäl att anta att eget kapital understiger hälften av registrerat aktiekapital","Bara när bolaget gör vinst","När bolaget byter revisor"],"c":1},

{"module":"Handelsrätt","topic":"Köprätt","q":"Vilken lag gäller normalt när en privatperson köper en vara av ett företag?","a":"Konsumentköplagen.","e":"Konsumentköplagen gäller köp av varor mellan näringsidkare och konsument.","opts":["Köplagen","Konsumentköplagen","Avtalslagen","Räntelagen"],"c":1},
{"module":"Handelsrätt","topic":"Köprätt","q":"Vad innebär säljarens dröjsmål?","a":"Att varan inte levereras i rätt tid.","e":"Dröjsmål kan ge köparen rätt att kräva leverans, häva köpet eller kräva skadestånd beroende på situationen.","opts":["Att varan har ett fel","Att varan inte levereras i rätt tid","Att köparen betalar för tidigt","Att säljaren lämnar garanti"],"c":1},
{"module":"Handelsrätt","topic":"Köprätt","q":"Vad innebär reklamation?","a":"Att köparen meddelar säljaren att det finns ett fel.","e":"Reklamation ska ske inom den tid som gäller enligt tillämplig lag.","opts":["Att köparen betalar fakturan","Att köparen meddelar säljaren om ett fel","Att säljaren lämnar rabatt","Att avtalet automatiskt upphör"],"c":1},
{"module":"Handelsrätt","topic":"Köprätt","q":"Vad innebär att köplagen är dispositiv?","a":"Parterna kan avtala om andra villkor än lagens regler.","e":"Avtalet går före köplagens dispositiva regler.","opts":["Att lagen aldrig gäller","Att parterna kan avtala om andra villkor än lagens regler","Att köparen alltid har rätt att ångra köpet","Att domstolen bestämmer priset"],"c":1},
{"module":"Handelsrätt","topic":"Konsumenträtt","q":"Är en fysisk butik skyldig att erbjuda öppet köp?","a":"Nej, öppet köp är normalt frivilligt om det inte avtalats.","e":"Det finns ingen generell lagstadgad ångerrätt vid köp i fysisk butik.","opts":["Ja, alltid i 30 dagar","Nej, öppet köp är normalt frivilligt","Ja, men bara på kläder","Nej, öppet köp är förbjudet"],"c":1},
{"module":"Handelsrätt","topic":"Konsumenträtt","q":"Vad är skillnaden mellan garanti och reklamationsrätt?","a":"Garanti är ett frivilligt löfte; reklamationsrätt följer av lag.","e":"En garanti får inte försämra konsumentens lagstadgade rättigheter.","opts":["Ingen skillnad","Garanti är frivillig; reklamationsrätt följer av lag","Reklamationsrätt är alltid kortare än garanti","Garanti gäller bara begagnade varor"],"c":1},
{"module":"Handelsrätt","topic":"Konsumenträtt","q":"Vad innebär ångerrätt vid distansköp?","a":"Konsumenten har normalt 14 dagar på sig att ångra köpet.","e":"Ångerrätten gäller som huvudregel vid distansavtal och avtal utanför affärslokaler, med undantag.","opts":["Konsumenten kan ångra alla köp när som helst","Konsumenten har normalt 14 dagar att ångra distansköp","Ångerrätt gäller bara vid köp i butik","Säljaren bestämmer alltid ångerfristen"],"c":1},
{"module":"Handelsrätt","topic":"Skadeståndsrätt","q":"Vad betyder culpa?","a":"Vårdslöshet eller oaktsamhet.","e":"Culpa är en vanlig grund för skadeståndsansvar.","opts":["Avsikt att tjäna pengar","Vårdslöshet eller oaktsamhet","Ett avtalsvillkor","En typ av försäkring"],"c":1},
{"module":"Handelsrätt","topic":"Skadeståndsrätt","q":"Vad innebär principalansvar?","a":"Arbetsgivarens ansvar för skador som anställda orsakar i tjänsten.","e":"Arbetsgivaren kan enligt skadeståndslagen ansvara för skador som arbetstagare vållar genom fel eller försummelse i tjänsten.","opts":["Att kunden ansvarar för företagets skulder","Arbetsgivarens ansvar för skador som anställda orsakar i tjänsten","Att styrelsen alltid betalar privata skulder","Att en anställd aldrig kan bli ansvarig"],"c":1},
{"module":"Handelsrätt","topic":"Skadeståndsrätt","q":"Vad menas med strikt ansvar?","a":"Ansvar som kan uppstå utan att någon behöver ha varit vårdslös, när lag eller avtal föreskriver det.","e":"Strikt ansvar kräver inte att skadevållaren varit vårdslös, men måste ha stöd i rättsregler eller avtal.","opts":["Ansvar bara vid uppsåt","Ansvar som kan uppstå utan vårdslöshet när det finns rättsligt stöd","Ansvar som alltid delas lika","Ansvar som bara gäller företag"],"c":1},
{"module":"Handelsrätt","topic":"Kredit- och panträtt","q":"Vad är pant?","a":"Egendom som lämnas som säkerhet för en skuld.","e":"Om låntagaren inte betalar kan panthavaren under vissa förutsättningar få betalt ur panten.","opts":["En avgift för ett lån","Egendom som lämnas som säkerhet för en skuld","En typ av ränta","Ett muntligt löfte"],"c":1},
{"module":"Handelsrätt","topic":"Kredit- och panträtt","q":"Vad är borgen?","a":"Ett åtagande att betala om låntagaren inte betalar.","e":"En borgensman går i borgen för någon annans skuld.","opts":["Ett lån utan ränta","Ett åtagande att betala om låntagaren inte betalar","En pant i fast egendom","En betalningspåminnelse"],"c":1},
{"module":"Handelsrätt","topic":"Kredit- och panträtt","q":"Vad innebär regressrätt?","a":"Rätt att kräva tillbaka pengar som man betalat för någon annan.","e":"En borgensman som betalat skulden kan normalt ha regressrätt mot låntagaren.","opts":["Rätt att höja räntan","Rätt att kräva tillbaka pengar man betalat för någon annan","Rätt att säga upp alla avtal","Rätt att behålla pant utan grund"],"c":1},
{"module":"Handelsrätt","topic":"Skadeståndsrätt","q":"Vad är adekvat kausalitet?","a":"Att det finns ett tillräckligt nära och förutsebart samband mellan handlingen och skadan.","e":"Skadan ska vara en tillräckligt typisk och förutsebar följd av handlingen.","opts":["Att skadan alltid är avsiktlig","Ett tillräckligt nära och förutsebart samband mellan handling och skada","Att den skadelidande alltid får ersättning","Att två personer delar på skadan"],"c":1},
]

# Add short-answer questions that invite explanation, not just memorisation.
OPEN = [
("Handelsrätt","Köprätt","En kund köper en ny mobil som inte startar. Vad bör kunden göra först?","Reklamera felet till säljaren och beskriva felet. Spara gärna kvitto och dokumentation.","Kunden ska vända sig till säljaren och reklamera inom skälig tid."),
("Handelsrätt","Köprätt","Ett företag levererar varor två veckor för sent. Vilket slags problem kan det vara enligt köprätten?","Dröjsmål.","Köparen kan beroende på omständigheterna ha rätt att kräva leverans, häva eller begära skadestånd."),
("Handelsrätt","Konsumenträtt","En kund köper en vara i fysisk butik och ångrar sig dagen efter. Måste butiken ta tillbaka den?","Nej, inte om butiken inte har lovat öppet köp eller bytesrätt.","Öppet köp i fysisk butik är normalt frivilligt."),
("Handelsrätt","Skadeståndsrätt","En anställd råkar välta en kunds dator under arbetet. Vem kan bli ansvarig?","Arbetsgivaren kan bli ansvarig genom principalansvar.","Det kan krävas att skadan orsakats genom fel eller försummelse i tjänsten."),
("Handelsrätt","Kredit- och panträtt","Vad är den viktigaste skillnaden mellan pant och borgen?","Pant är säkerhet i egendom; borgen är ett personligt betalningsåtagande.","Pant knyts till egendom, medan borgen innebär att någon åtar sig ansvar för skulden."),
("Associationsrätt","Företagsformer","Två personer driver ett handelsbolag. Kan en leverantör kräva hela skulden av bara en av dem?","Ja, bolagsmännen har normalt solidariskt ansvar.","Den som betalat kan sedan ha regressrätt mot den andra bolagsmannen."),
("Associationsrätt","Aktiebolagets organisation","Vem väljer styrelsen i ett aktiebolag?","Bolagsstämman väljer normalt styrelsen.","Aktieägarna utövar sin beslutanderätt på bolagsstämman."),
("Associationsrätt","Kapital och ansvar","Varför är det viktigt att styrelsen agerar vid misstanke om kapitalbrist?","För att följa reglerna om kontrollbalansräkning och undvika personligt betalningsansvar.","Styrelsen kan få ansvar om den inte följer aktiebolagslagens regler."),
("Avtalsrätt","Anbud och accept","Ett företag erbjuder en tjänst för 10 000 kr. Kunden svarar ja men kräver att priset ska vara 8 000 kr. Vad blir svaret juridiskt?","En oren accept, som normalt räknas som ett nytt anbud.","Kunden har inte accepterat erbjudandet oförändrat."),
("Avtalsrätt","Fullmakt","En anställd får köpa kontorsmaterial men beställer en dyr privat dator i företagets namn. Vad behöver bedömas?","Om beställningen ligger inom fullmaktens behörighet och befogenhet.","Man måste skilja mellan den yttre behörigheten och interna instruktioner."),
]

# ---------- Session state ----------
if "page" not in st.session_state: st.session_state.page = "Översikt"
if "done" not in st.session_state: st.session_state.done = set()
if "seen" not in st.session_state: st.session_state.seen = set()
if "mcq_answers" not in st.session_state: st.session_state.mcq_answers = {}
if "open_answers" not in st.session_state: st.session_state.open_answers = {}
if "exam" not in st.session_state: st.session_state.exam = None
if "exam_results" not in st.session_state: st.session_state.exam_results = None

COURSE_MAP = {
    "Handelsrätt": ["Köprätt","Konsumenträtt","Skadeståndsrätt","Kredit- och panträtt"],
    "Associationsrätt": ["Företagsformer","Aktiebolagets organisation","Kapital och ansvar"],
    "Avtalsrätt": ["Anbud och accept","Fullmakt","Ogiltighet och jämkning","Avtal i praktiken"]
}
UPCOMING = [
("Arbetsrätt, löner och administration","2026-12-14 – 2027-01-31 · 30 YH-poäng","💼"),
("Redovisning och revision – fördjupning","2027-02-01 – 2027-03-28 · 40 YH-poäng","📊"),
("Beskattning och mervärdesskatt","2027-03-29 – 2027-06-06 · 50 YH-poäng","⚖️"),
("Affärsengelska","2027-08-16 – 2027-08-29 · 10 YH-poäng","🌍"),
("LIA 1","2027-08-30 – 2027-11-14 · 55 YH-poäng","🏢"),
("Ekonomistyrning och framtidens hållbara nyckeltal","2027-11-15 – 2027-12-26 · 30 YH-poäng","📈"),
("Konsultativt arbetssätt","2028-01-03 – 2028-01-16 · 10 YH-poäng","🤝"),
("LIA 2","2028-01-17 – 2028-04-23 · 70 YH-poäng","🏢"),
("Examensarbete","2028-04-24 – 2028-05-28 · 25 YH-poäng","🎓"),
]

COURSE_PLAN = [
("Baskurs","2026-08-24 – 2026-08-30",5,"Genomförd"),
("IT för ekonomer","2026-08-31 – 2026-09-20",15,"Genomförd"),
("Redovisning och revision – grund","2026-09-21 – 2026-11-15",40,"Genomförd"),
("Handels-, associations- och avtalsrätt","2026-11-15 – 2026-12-13",20,"Pågående"),
("Arbetsrätt, löner och administration","2026-12-14 – 2027-01-31",30,"Kommande"),
("Redovisning och revision – fördjupning","2027-02-01 – 2027-03-28",40,"Kommande"),
("Beskattning och mervärdesskatt","2027-03-29 – 2027-06-06",50,"Kommande"),
("Affärsengelska","2027-08-16 – 2027-08-29",10,"Kommande"),
("LIA 1","2027-08-30 – 2027-11-14",55,"Kommande"),
("Ekonomistyrning och framtidens hållbara nyckeltal","2027-11-15 – 2027-12-26",30,"Kommande"),
("Konsultativt arbetssätt","2028-01-03 – 2028-01-16",10,"Kommande"),
("LIA 2","2028-01-17 – 2028-04-23",70,"Kommande"),
("Examensarbete","2028-04-24 – 2028-05-28",25,"Kommande"),
]

def go(page):
    st.session_state.page = page
    st.rerun()

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 🎓 STUDY PRO")
    st.caption("Din personliga studieportal")
    st.markdown("---")
    pages = ["Översikt","Studera","Prov","Framsteg","Kursöversikt"]
    for p in pages:
        if st.button(("▣  " if st.session_state.page == p else "   ") + p, key="nav_"+p, use_container_width=True):
            go(p)
    st.markdown("---")
    st.markdown("**Nuvarande kurs**")
    st.markdown("Handelsrätt · Associationsrätt · Avtalsrätt")
    st.caption("Kursordningen följer hennes officiella utbildningsplan.")

# ---------- Header ----------
st.markdown("""
<div class="hero">
 <div class="eyebrow">PERSONLIG STUDIEPLATTFORM</div>
 <h1>STUDY PRO <span style="font-size:1.6rem">🎓</span></h1>
 <p>Plugga smartare. Träna ett avsnitt i taget. Följ dina framsteg.</p>
</div>
""", unsafe_allow_html=True)

total_questions = len(BANK) + len(OPEN)
done_count = len(st.session_state.done)

if st.session_state.page == "Översikt":
    st.markdown("### Välkommen tillbaka!")
    st.write("Välj ett avsnitt och börja träna. Just nu är första kursen uppdelad i tydliga delområden.")
    a,b,c = st.columns(3)
    a.metric("Frågor i banken", total_questions)
    b.metric("Markerade klara", done_count)
    c.metric("Kursområden", len(COURSE_MAP))
    st.progress(done_count / max(total_questions,1))
    st.markdown("### Pågående kurs")
    cols = st.columns(3)
    icons = {"Handelsrätt":"⚖️","Associationsrätt":"🏢","Avtalsrätt":"🤝"}
    descriptions = {
        "Handelsrätt":"Köprätt, konsumenträtt, skadestånd samt kredit- och panträtt.",
        "Associationsrätt":"Företagsformer, aktiebolag, styrelse och ansvar.",
        "Avtalsrätt":"Anbud, accept, fullmakt och ogiltiga avtal."
    }
    for col, module in zip(cols, COURSE_MAP):
        with col:
            st.markdown(f'<div class="module"><div style="font-size:1.8rem">{icons[module]}</div><h3>{module}</h3><div class="muted">{descriptions[module]}</div></div>', unsafe_allow_html=True)
            if st.button("Öppna avsnitt →", key="open_"+module, use_container_width=True):
                st.session_state.selected_module = module
                go("Studera")
    st.markdown("### Nästa kurs")
    st.caption("Enligt hennes utbildningsplan börjar nästa kurs den 14 december 2026.")
    cols = st.columns(3)
    for i,(name,desc,ico) in enumerate(UPCOMING):
        with cols[i%3]:
            st.markdown(f'<div class="module"><div style="font-size:1.6rem">{ico}</div><h3>{name}</h3><div class="muted">{desc}</div><p style="color:#80a8d7;font-size:.8rem;margin-top:12px">KOMMANDE · EJ AKTIVERAD</p></div>', unsafe_allow_html=True)

elif st.session_state.page == "Studera":
    st.markdown("### Studera ett avsnitt")
    module_names = list(COURSE_MAP.keys())
    default = st.session_state.get("selected_module", module_names[0])
    selected = st.selectbox("Välj ämne", module_names, index=module_names.index(default) if default in module_names else 0)
    st.session_state.selected_module = selected
    topics = COURSE_MAP[selected]
    topic = st.selectbox("Välj avsnitt", ["Alla avsnitt"] + topics)
    mcq = [q for q in BANK if q["module"] == selected and (topic == "Alla avsnitt" or q["topic"] == topic)]
    opened = [q for q in OPEN if q[0] == selected and (topic == "Alla avsnitt" or q[1] == topic)]
    if not mcq and not opened:
        st.info("Det finns inga frågor i det här avsnittet ännu.")
    else:
        st.caption(f"{len(mcq)} flervalsfrågor · {len(opened)} resonemangsfrågor")
        tab1,tab2 = st.tabs(["Flervalsfrågor","Svara med egna ord"])
        with tab1:
            if mcq:
                for i,q in enumerate(mcq):
                    key = f'{q["module"]}_{q["topic"]}_{q["q"]}'
                    st.markdown('<div class="question">', unsafe_allow_html=True)
                    st.markdown(f"**{i+1}. {q['q']}**")
                    choice = st.radio("Välj ett svar", q["opts"], key="choice_"+key, index=None, label_visibility="collapsed")
                    if st.button("Rätta svar", key="check_"+key):
                        st.session_state.seen.add(key)
                        st.session_state.mcq_answers[key] = choice
                        if choice == q["opts"][q["c"]]:
                            st.session_state.done.add(key)
                    if key in st.session_state.seen:
                        if st.session_state.mcq_answers.get(key) == q["opts"][q["c"]]:
                            st.success("Rätt svar!")
                        else:
                            st.error("Inte riktigt. Rätt svar: " + q["opts"][q["c"]])
                        st.info(q["e"])
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.info("Inga flervalsfrågor i just detta avsnitt ännu.")
        with tab2:
            if opened:
                for i,(mod,top,q,a,e) in enumerate(opened):
                    key = f"open_{mod}_{top}_{i}"
                    st.markdown('<div class="question">', unsafe_allow_html=True)
                    st.markdown(f"**{i+1}. {q}**")
                    val = st.text_area("Ditt svar", key="txt_"+key, height=90)
                    st.session_state.open_answers[key] = val
                    x,y = st.columns([1,3])
                    with x:
                        if st.button("Visa facit", key="reveal_"+key):
                            st.session_state.seen.add(key)
                    with y:
                        if st.button("Jag kan detta ✓", key="done_"+key):
                            st.session_state.done.add(key)
                    if key in st.session_state.seen:
                        st.success("Förslag på svar: " + a)
                        st.info(e)
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.info("Inga resonemangsfrågor i just detta avsnitt ännu.")

elif st.session_state.page == "Prov":
    st.markdown("### Provläge")
    st.write("Ett kort övningsprov med slumpade flervalsfrågor från den nuvarande kursen.")
    if st.session_state.exam is None:
        count = st.select_slider("Antal frågor", options=[5,10,15,20], value=10)
        exam_module = st.selectbox("Ämne", ["Alla tre ämnen"] + list(COURSE_MAP.keys()))
        if st.button("Starta prov", type="primary"):
            pool = BANK if exam_module == "Alla tre ämnen" else [q for q in BANK if q["module"] == exam_module]
            st.session_state.exam = random.sample(pool, min(count,len(pool)))
            st.session_state.exam_results = {}
            st.rerun()
    else:
        exam = st.session_state.exam
        results = st.session_state.exam_results or {}
        for i,q in enumerate(exam):
            st.markdown(f"**{i+1}. {q['q']}**")
            results[str(i)] = st.radio("Välj svar",q["opts"],key=f"exam_{i}",index=None,label_visibility="collapsed")
            st.markdown("---")
        st.session_state.exam_results = results
        if st.button("Rätta hela provet", type="primary"):
            score = sum(1 for i,q in enumerate(exam) if results.get(str(i)) == q["opts"][q["c"]])
            st.session_state.exam_score = (score,len(exam))
            st.session_state.exam = None
            st.rerun()
    if "exam_score" in st.session_state and st.session_state.exam is None:
        score,total = st.session_state.exam_score
        st.success(f"Du fick {score} av {total} rätt ({round(score/total*100)} %).")
        if score/total >= .8: st.balloons()
        if st.button("Gör ett nytt prov"):
            del st.session_state.exam_score
            st.session_state.exam_results = None
            st.rerun()

elif st.session_state.page == "Framsteg":
    st.markdown("### Dina framsteg")
    st.metric("Markerade frågor", done_count, f"av {total_questions}")
    st.progress(done_count/max(total_questions,1))
    st.write("Framstegen sparas under den aktuella sessionen. De nollställs om appens session startas om.")
    for module in COURSE_MAP:
        total = sum(1 for q in BANK if q["module"] == module) + sum(1 for q in OPEN if q[0] == module)
        done = sum(1 for key in st.session_state.done if key.startswith(module) or key.startswith("open_"+module))
        st.write(f"**{module}** · {min(done,total)} av {total}")
        st.progress(min(done/max(total,1),1.0))

elif st.session_state.page == "Kursöversikt":
    st.markdown("### Hela utbildningsplanen")
    st.caption("Kursnamn, datum och YH-poäng avlästa från kursplanen.")
    st.metric("Totalt", "400 YH-poäng", "13 kurser")
    for name, dates, points, status in COURSE_PLAN:
        with st.expander(f"{name} · {points} p · {status}"):
            st.write(f"**Kursperiod:** {dates}")
            st.write(f"**Omfattning:** {points} YH-poäng")
            if status == "Pågående":
                st.success("Aktuell kurs – frågebanken finns under Studera.")
            elif status == "Kommande":
                st.info("Kursen finns med i utbildningsplanen. Frågebank och avsnitt byggs när kursmaterialet finns.")
            else:
                st.caption("Tidigare kurs enligt utbildningsplanen.")
    st.markdown("### Avsnitt i pågående kurs")
    for module,topics in COURSE_MAP.items():
        with st.expander(module, expanded=True):
            for topic in topics:
                count = sum(1 for q in BANK if q["module"] == module and q["topic"] == topic) + sum(1 for q in OPEN if q[0] == module and q[1] == topic)
                st.write(f"• **{topic}** — {count} frågor")

st.markdown("---")
st.caption("STUDY PRO · Byggd för att träna steg för steg. Kursöversikten följer uppladdad utbildningsplan. Frågor byggs utifrån kursmaterial och ska jämföras med lärarens material.")
