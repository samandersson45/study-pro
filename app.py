
import streamlit as st
import random

st.set_page_config(page_title="Study Pro", page_icon="🎓", layout="wide")

st.markdown("""
<style>
.stApp {background: #f5f7fb;}
.block-container {max-width: 1050px; padding-top: 2rem;}
.hero {background: linear-gradient(120deg,#101b35,#263d68); padding: 2rem; border-radius: 22px; color: white; margin-bottom: 1.2rem;}
.hero h1 {color:white; margin:0;}
.hero p {color:#d8e2f5; margin-bottom:0;}
div[data-testid="stMetric"] {background:white; padding:16px; border-radius:15px; border:1px solid #e8edf5;}
.question {background:white; padding:22px; border-radius:18px; border:1px solid #e6ebf3;}
.small-muted {color:#65738a;}
</style>
""", unsafe_allow_html=True)

QUESTIONS = [
("Handelsrätt","Vilken lag gäller när en privatperson köper en vara av ett företag?","Konsumentköplagen.","Konsumentköplagen gäller vid köp av varor mellan företag och konsument."),
("Handelsrätt","Vad innebär reklamationsplikt?","Att köparen måste meddela säljaren om felet inom skälig tid.","Köparen ska reklamera inom skälig tid efter att felet märkts eller borde ha märkts."),
("Handelsrätt","Vad är skillnaden mellan garanti och reklamationsrätt?","Garanti är ett frivilligt löfte. Reklamationsrätt följer av lag.","En garanti är frivillig och får inte försämra konsumentens lagstadgade rättigheter."),
("Handelsrätt","Vad kan en köpare kräva om en vara är felaktig?","Till exempel avhjälpande, omleverans, prisavdrag eller hävning.","Vilken påföljd som blir aktuell beror på felet och omständigheterna."),
("Handelsrätt","Vad innebär säljarens dröjsmål?","Att varan inte levereras i rätt tid.","Dröjsmål kan ge köparen rätt att kräva leverans, häva köpet eller kräva skadestånd."),
("Handelsrätt","Vad innebär köparens undersökningsplikt?","Att undersöka varan när omständigheterna kräver det.","Köparen kan i vissa fall inte åberopa fel som borde ha upptäckts vid en undersökning."),
("Handelsrätt","Vad är skillnaden mellan konsumentköp och köp mellan två privatpersoner?","Konsumentköplagen gäller konsumentköp; köplagen gäller normalt privatköp.","Köplagen är dispositiv, medan konsumentköplagen i huvudsak är tvingande till konsumentens fördel."),
("Handelsrätt","Vad innebär öppet köp?","Att kunden får lämna tillbaka varan enligt säljarens villkor.","Öppet köp är normalt frivilligt i fysisk butik, om det inte avtalats."),
("Handelsrätt","Vad betyder det att köplagen är dispositiv?","Att parterna kan avtala om andra villkor än lagens regler.","Avtalet går före köplagens dispositiva regler."),
("Handelsrätt","Vad innebär hävning av ett köp?","Att köpet går tillbaka.","Hävning innebär normalt att parterna ska återlämna det de fått."),
("Associationsrätt","Vad är en juridisk person?","En organisation som kan ha rättigheter och skyldigheter i eget namn.","Exempel är aktiebolag och handelsbolag."),
("Associationsrätt","Vad är skillnaden mellan enskild näringsverksamhet och aktiebolag?","Enskild näringsverksamhet är inte en egen juridisk person; aktiebolag är det.","Näringsidkaren ansvarar personligen för skulder i enskild näringsverksamhet. Aktiebolaget ansvarar normalt självt."),
("Associationsrätt","Vem fattar beslut på bolagsstämman i ett aktiebolag?","Aktieägarna.","Bolagsstämman är aktiebolagets högsta beslutande organ."),
("Associationsrätt","Vad ansvarar styrelsen för i ett aktiebolag?","Bolagets organisation och förvaltning.","Styrelsen ansvarar bland annat för att organisationen är ändamålsenlig och att ekonomin kontrolleras."),
("Associationsrätt","Vad innebär begränsat personligt ansvar?","Att ägarna normalt inte ansvarar privat för bolagets skulder.","Det är aktiebolaget som juridisk person som ansvarar för skulderna, med vissa undantag."),
("Associationsrätt","Vad är en firmatecknare?","En person som får skriva under i företagets namn.","Firmateckningsrätten visar vem som får företräda bolaget i avtal."),
("Associationsrätt","Hur ansvarar bolagsmän i ett handelsbolag för bolagets skulder?","De kan bli personligt och solidariskt ansvariga.","En borgenär kan i regel kräva hela skulden av en av bolagsmännen."),
("Associationsrätt","Vad är huvudsyftet med en ekonomisk förening?","Att främja medlemmarnas ekonomiska intressen.","Medlemmarna deltar genom föreningens verksamhet."),
("Associationsrätt","Vad är aktiekapital?","Det kapital som aktieägarna satsat i aktiebolaget.","Aktiekapitalet är bundet eget kapital och har ett lagstadgat minimikrav."),
("Associationsrätt","Vad är en kontrollbalansräkning till för?","Att undersöka om eget kapital understiger hälften av registrerat aktiekapital.","Den aktualiseras när det finns skäl att anta att kapitalet är förbrukat till mer än hälften."),
("Avtalsrätt","När blir ett avtal normalt bindande enligt anbud-acceptmodellen?","När ett anbud accepteras i rätt tid och utan ändringar.","En ren accept i rätt tid leder normalt till ett bindande avtal."),
("Avtalsrätt","Vad är ett anbud?","Ett erbjudande om att ingå avtal.","Anbudet innehåller villkor som mottagaren kan acceptera."),
("Avtalsrätt","Vad är en oren accept?","En accept som ändrar eller lägger till villkor.","Den räknas normalt som avslag i förening med ett nytt anbud."),
("Avtalsrätt","Vad händer om en accept kommer för sent?","Den räknas normalt som ett nytt anbud.","Det finns undantag om anbudsgivaren inser att accepten skickats i tron att den kommit fram i tid och inte meddelar avsändaren."),
("Avtalsrätt","Kan ett muntligt avtal vara bindande?","Ja, normalt.","Vissa avtal har särskilda formkrav, men huvudregeln är att muntliga avtal gäller."),
("Avtalsrätt","Vad är skillnaden mellan behörighet och befogenhet?","Behörighet är den yttre ramen; befogenhet är interna instruktioner.","Om fullmäktigen överskrider behörigheten blir huvudmannen normalt inte bunden. Överskrids bara befogenheten kan huvudmannen ändå bli bunden om tredje man är i god tro."),
("Avtalsrätt","Vad innebär svek enligt avtalslagen?","Att någon vilseleder en annan för att få personen att ingå avtal.","Svek kan göra avtalet ogiltigt."),
("Avtalsrätt","Vad innebär tvång enligt avtalslagen?","Att någon pressas att ingå avtal genom otillbörligt tvång.","Tvång kan medföra att avtalet blir ogiltigt."),
("Avtalsrätt","Vad innebär jämkning av ett avtal?","Att ett oskäligt villkor ändras eller lämnas utan avseende.","Avtalsvillkor kan jämkas enligt 36 § avtalslagen."),
("Avtalsrätt","Vad är en fullmakt?","En rätt att företräda någon annan och ingå avtal för den personens räkning.","Fullmaktsgivaren kan bli bunden av rättshandlingar inom fullmaktens gränser."),
]

if "order" not in st.session_state:
    st.session_state.order = list(range(len(QUESTIONS)))
if "idx" not in st.session_state:
    st.session_state.idx = 0
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "revealed" not in st.session_state:
    st.session_state.revealed = set()
if "completed" not in st.session_state:
    st.session_state.completed = set()

st.markdown("""
<div class="hero">
  <h1>🎓 STUDY PRO</h1>
  <p>Träna inför utbildningen – handelsrätt, associationsrätt och avtalsrätt.</p>
</div>
""", unsafe_allow_html=True)

topics = ["Alla ämnen", "Handelsrätt", "Associationsrätt", "Avtalsrätt"]
topic = st.sidebar.selectbox("Välj ämne", topics)
mode = st.sidebar.radio("Träningsläge", ["Öva", "Prov"])
shuffle = st.sidebar.button("🔀 Blanda frågorna")
if shuffle:
    st.session_state.order = list(range(len(QUESTIONS)))
    random.shuffle(st.session_state.order)
    st.session_state.idx = 0
    st.rerun()

filtered = [i for i in st.session_state.order if topic == "Alla ämnen" or QUESTIONS[i][0] == topic]
if not filtered:
    st.info("Inga frågor hittades.")
    st.stop()

# Keep current index within filtered list
st.session_state.idx = min(st.session_state.idx, len(filtered)-1)
answered_count = len([i for i in st.session_state.completed if i in filtered])
c1,c2,c3 = st.columns(3)
c1.metric("Frågor i ämnet", len(filtered))
c2.metric("Besvarade", answered_count)
c3.metric("Kvar", len(filtered)-answered_count)
st.progress(answered_count / len(filtered))

idx = st.session_state.idx
qid = filtered[idx]
subject, question, answer, explanation = QUESTIONS[qid]

st.caption(f"Fråga {idx+1} av {len(filtered)} · {subject}")
st.markdown(f'<div class="question"><h3>{question}</h3></div>', unsafe_allow_html=True)
user_answer = st.text_area("Skriv ditt svar här", value=st.session_state.answers.get(qid, ""), height=120, key=f"answer_{qid}", placeholder="Skriv med egna ord...")
st.session_state.answers[qid] = user_answer

col1, col2, col3 = st.columns([1,1,2])
with col1:
    if st.button("Visa facit", use_container_width=True):
        st.session_state.revealed.add(qid)
with col2:
    if st.button("Markera klar ✓", use_container_width=True):
        st.session_state.completed.add(qid)
        st.rerun()
with col3:
    if mode == "Prov":
        st.caption("Provläge: skriv först ditt svar. Facit visas när du väljer Visa facit.")

if qid in st.session_state.revealed:
    st.success("Förslag på svar")
    st.write(answer)
    st.info(explanation)

st.divider()
left, right = st.columns(2)
with left:
    if st.button("← Föregående", disabled=idx == 0, use_container_width=True):
        st.session_state.idx -= 1
        st.rerun()
with right:
    if st.button("Nästa fråga →", disabled=idx >= len(filtered)-1, use_container_width=True):
        st.session_state.idx += 1
        st.rerun()

with st.expander("Visa frågelista"):
    for n, item_id in enumerate(filtered):
        q = QUESTIONS[item_id]
        status = "✓" if item_id in st.session_state.completed else "○"
        if st.button(f"{status} {n+1}. {q[1]}", key=f"jump_{item_id}", use_container_width=True):
            st.session_state.idx = n
            st.rerun()

if answered_count == len(filtered):
    st.balloons()
    st.success("Snyggt jobbat! Du har markerat alla frågor som klara.")
    if st.button("Börja om"):
        st.session_state.idx = 0
        st.session_state.completed.clear()
        st.session_state.revealed.clear()
        st.session_state.answers.clear()
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.caption("Tips: Svara med egna ord innan du visar facit. Markera frågan som klar när du känner dig nöjd.")
st.sidebar.caption("Frågebanken innehåller 30 grundfrågor. Den kan enkelt byggas ut.")
