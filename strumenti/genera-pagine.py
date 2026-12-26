# Genera le pagine dei trattamenti (una cartella per trattamento) e aggiorna sitemap.xml.
# Uso: python3 strumenti/genera-pagine.py   (dalla cartella principale del sito)
# Per cambiare studi, prezzi o testi: modifica STUDI e PAGINE qui sotto e rilancia.
import json, html, datetime, urllib.parse, pathlib

SITO = "https://ireneargenio.it"
WA = "393928938682"
OGGI = datetime.date.today().isoformat()

STUDI = {
    "eagles": {"nome": "Eagles Studio · Healing Space", "via": "Via Cortina d'Ampezzo, 345", "zona": "Roma nord, zona Cortina d'Ampezzo",
               "cal": "https://cal.com/ireneargenio-eaglestudio"},
    "osteo": {"nome": "Osteonatura", "via": "Via Augusto Tebaldi, 61", "zona": "Roma", "cal": "https://cal.com/ireneargenio-osteonatura"},
}

RECENSIONI = {
    "arianna": ("Arianna", "Riflessologia plantare", "Fin dalla prima seduta mi sono sentita più leggera e carica. Oltre a essere super preparata e professionale, trasmette tutta la passione che ha per il suo lavoro."),
    "claudia": ("Claudia M.", "Riflessologia plantare", "Sono uscita leggera, con piedi e mente rigenerati e con una piacevole sensazione di benessere che è durata giorni."),
    "teresa": ("Teresa M.", "", "Ringrazio Irene per la profonda attenzione e l'ascolto che pone al benessere della mia persona: corpo, mente e spirito. Il suo sorriso accoglie e crea armonia."),
    "mihaela": ("Mihaela V.", "", "Ormai Irene è diventata un appuntamento fisso per me e mia figlia. Ti spiega sempre tutto ed è una persona gentile e disponibile. Super raccomandata a chi vuole concedersi una coccola!"),
    "monica": ("Monica D.", "", "Ho trovato in lei accoglienza, cordialità, professionalità. Giovane ma molto preparata. Un piacere ogni seduta."),
}

PAGINE = [
 {"slug": "riflessologia-plantare-roma", "t": "rifl", "breve": "Riflessologia plantare",
  "title": "Riflessologia plantare a Roma | Irene Argenio Naturopata",
  "desc": "Riflessologia plantare a Roma con Irene Argenio, naturopata: pressioni delicate sui piedi per sciogliere stress e tensioni. Studi a Roma nord e Osteonatura. Prenota online.",
  "h1": "Riflessologia plantare a Roma",
  "lead": "Pressioni delicate su punti precisi del piede, per sciogliere le tensioni e lasciarti andare a un rilassamento profondo.",
  "img": ("studio1.webp", 700, 933, "Irene durante un trattamento di riflessologia plantare"),
  "cose": ["La riflessologia plantare è il trattamento a cui mi dedico di più: insieme alla naturopatia, è il cuore del mio lavoro.",
           "Secondo la riflessologia, ogni zona del piede è collegata a un'area del corpo. Lavorando con pressioni mirate si favoriscono le naturali capacità di riequilibrio dell'organismo.",
           "È un trattamento dolce, adatto anche a chi non ama essere massaggiato su tutto il corpo: si lavora solo su piedi e caviglie, e tu resti vestita o vestito."],
  "seduta": ["Iniziamo con qualche minuto per parlare di come stai, così adatto il trattamento a quel giorno.",
             "Ti sdrai comoda sul lettino e lavoro sui piedi con pressioni lente e precise.",
             "Alla fine c'è una piccola consulenza di naturopatia, con qualche consiglio pratico per i giorni successivi."],
  "per": ["chi vive un periodo di stress o fatica a staccare la testa", "chi ha bisogno di rilassarsi in profondità", "chi vuole iniziare a prendersi cura di sé con un trattamento dolce"],
  "nota": "La riflessologia è un trattamento di benessere e non sostituisce il parere del medico. Se hai disturbi in corso, sei in gravidanza o hai dubbi, scrivimi prima di prenotare.",
  "dove": [("eagles", "Rituale Balinese: riflessologia plantare e gambe", 65), ("osteo", "Riflessologia plantare", 55)],
  "rec": ["arianna", "claudia"],
  "faq": [("Fa male?", "No. La pressione è decisa ma piacevole, e la regolo su di te. Se un punto è più sensibile me lo dici e alleggerisco."),
          ("Devo spogliarmi?", "No, resti vestita o vestito. Si lavora solo su piedi e caviglie."),
          ("Ogni quanto si fa?", "Dipende da te e da come ti senti: ne parliamo insieme alla prima seduta."),
          ("Si può fare in gravidanza?", "Sì, dal 4° mese, se la gravidanza procede senza complicazioni. C'è una pagina dedicata alla riflessologia in gravidanza.")]},

 {"slug": "consulenza-naturopatica-roma", "t": "nat", "breve": "Consulenza naturopatica",
  "title": "Consulenza naturopatica a Roma | Irene Argenio Naturopata",
  "desc": "Consulenza naturopatica a Roma con Irene Argenio, naturopata specializzata in erboristeria: alimentazione, sonno, stress e stile di vita, con una scheda personalizzata di rimedi naturali.",
  "h1": "Consulenza naturopatica a Roma",
  "lead": "Parliamo con calma di te: alimentazione, sonno, stile di vita e gestione dello stress. Alla fine ricevi una scheda personalizzata con i miei consigli.",
  "img": ("oli.webp", 700, 663, "Una goccia di olio essenziale cade da una pipetta"),
  "cose": ["Sono naturopata, specializzata in erboristeria e riflessologia plantare. La naturopatia guarda alla persona nel suo insieme. Insieme proviamo a capire cosa ti fa stare bene e cosa invece ti affatica.",
           "Nella scheda trovi il percorso pensato per te: rimedi naturali ed erboristici (piante, gemme, oli essenziali) e indicazioni pratiche per la vita di tutti i giorni, da tenere e rileggere quando vuoi."],
  "seduta": ["Mi racconti come stai, cosa ti porta da me e come sono le tue giornate.",
             "Ti faccio qualche domanda su alimentazione, sonno, energia e stress.",
             "Dopo l'incontro ricevi la tua scheda personalizzata."],
  "per": ["chi si sente stanca o sotto stress", "chi vuole migliorare sonno e abitudini in modo naturale", "chi vuole capire quali rimedi naturali sono adatti a sé"],
  "nota": "La consulenza naturopatica non sostituisce il parere del tuo medico e non è una visita medica. Porta con te gli integratori o i prodotti che usi già.",
  "dove": [("osteo", "Consulenza naturopatica con scheda personalizzata", 60)],
  "rec": ["teresa", "mihaela"],
  "faq": [("Quanto dura la consulenza?", "Circa un'ora."),
          ("Cosa devo portare?", "La lista dei farmaci o degli integratori che prendi, e gli eventuali esami recenti se vuoi."),
          ("La naturopatia sostituisce il medico?", "No. È un approccio di benessere che si affianca, non sostituisce, il parere del medico."),
          ("Cosa ricevo dopo?", "Una scheda personalizzata con i consigli pensati per te: rimedi naturali, alimentazione e stile di vita.")]},

 {"slug": "riflessologia-plantare-gravidanza-roma", "t": "grav", "breve": "Riflessologia in gravidanza",
  "title": "Riflessologia plantare e massaggio in gravidanza a Roma | Irene Argenio",
  "desc": "Riflessologia plantare o massaggio dolce in gravidanza a Roma, dal 4° mese: un momento di rilassamento per te e per il tuo corpo che cambia. Prenota online.",
  "h1": "Riflessologia plantare e massaggio in gravidanza a Roma",
  "lead": "Un percorso dolce per accompagnarti nei mesi dell'attesa: un momento di rilassamento e di ascolto, per te e per il tuo corpo che cambia.",
  "img": ("gravidanza.svg", 600, 600, "Disegno a linea di una donna in gravidanza"),
  "cose": ["Puoi scegliere la riflessologia plantare oppure un massaggio dolce, in posizione comoda sul fianco, per alleviare le tensioni di schiena, gambe e piedi.",
           "Lo costruiamo insieme, seduta dopo seduta, in base a come ti senti: vieni quando ne senti il bisogno, senza un numero fisso di sedute."],
  "seduta": ["Prima di iniziare ne parliamo con calma: come stai, come procede la gravidanza, cosa ti serve in questo momento.",
             "Ti sistemi in una posizione comoda e adatta alla gravidanza.",
             "Il tocco è delicato e adatto alla gravidanza, per 60 minuti dedicati solo a te."],
  "per": ["future mamme dal 4° mese", "chi sente gambe pesanti, piedi gonfi o tensione alla schiena", "chi desidera un momento di calma durante l'attesa"],
  "nota": "Non lo propongo in caso di gravidanza a rischio o di complicazioni, per esempio perdite di sangue, minaccia di parto prematuro, placenta previa, pressione alta o preeclampsia, trombosi o problemi di coagulazione. Prima di iniziare ti chiedo di confrontarti con il tuo ginecologo o la tua ostetrica.",
  "dove": [("eagles", "Riflessologia o massaggio in gravidanza", 65), ("osteo", "Riflessologia o massaggio in gravidanza", 55)],
  "rec": ["teresa", "mihaela"],
  "faq": [("Da quale mese si può fare?", "Dal 4° mese, se la gravidanza procede senza complicazioni."),
          ("Meglio riflessologia o massaggio?", "Dipende da come ti senti. Ne parliamo all'inizio della seduta e scegliamo insieme; il prezzo è lo stesso."),
          ("Serve il permesso del ginecologo?", "Ti chiedo di parlarne con il tuo ginecologo o la tua ostetrica prima di iniziare, soprattutto se hai dubbi."),
          ("Si può regalare?", "Sì, è un regalo molto apprezzato: si può regalare con un buono, anche online.")]},

 {"slug": "linfodrenaggio-manuale-roma", "t": "linfo", "breve": "Linfodrenaggio manuale",
  "title": "Linfodrenaggio manuale a Roma | Irene Argenio Naturopata",
  "desc": "Linfodrenaggio manuale a Roma: movimenti dolci e ritmici per alleviare gonfiore e pesantezza alle gambe. Studi a Roma nord e Osteonatura. Prenota online.",
  "h1": "Linfodrenaggio manuale a Roma",
  "lead": "Movimenti dolci e ritmici che seguono il percorso naturale della linfa, per alleviare la sensazione di gonfiore e pesantezza.",
  "img": ("studio2.webp", 700, 933, "Irene al lavoro sul lettino"),
  "cose": ["Lo propongo come trattamento di accompagnamento, accanto alla riflessologia plantare e ai consigli naturopatici: un modo per prenderti cura di te anche attraverso il corpo.",
           "Il linfodrenaggio manuale accompagna il fluire naturale della linfa con movimenti lenti, leggeri e ritmici.",
           "Aiuta ad alleviare la sensazione di gonfiore e pesantezza, soprattutto alle gambe, e lascia una piacevole leggerezza in tutto il corpo. Bello anche come percorso, o prima di un evento importante."],
  "seduta": ["Iniziamo parlando di come ti senti e di dove avverti più pesantezza.",
             "Il trattamento è lento e delicato: niente pressioni forti.",
             "Alla fine ti do qualche consiglio pratico per i giorni successivi."],
  "per": ["chi ha gambe pesanti o gonfie", "chi passa molte ore in piedi o seduta", "chi vuole sentirsi più leggera prima di un evento"],
  "nota": "Se hai problemi circolatori o cardiaci, sei in gravidanza o hai patologie in corso, scrivimi prima di prenotare. Il linfodrenaggio di benessere non sostituisce le cure mediche.",
  "dove": [("eagles", "Rituale Leggerezza: linfodrenaggio manuale", 70), ("osteo", "Linfodrenaggio manuale", 60)],
  "rec": ["monica", "teresa"],
  "faq": [("Il linfodrenaggio fa male?", "No, è un trattamento molto delicato, con movimenti leggeri e lenti."),
          ("Quante sedute servono?", "Si può fare anche una seduta sola. Se vuoi un piccolo percorso, ne parliamo insieme in base a come ti senti."),
          ("Si può fare in gravidanza?", "Scrivimi prima: in gravidanza propongo la riflessologia o il massaggio dedicato, dal 4° mese."),
          ("Cosa devo portare?", "Niente di particolare. Vieni con abiti comodi.")]},

 {"slug": "massaggio-viso-riflessologia-facciale-roma", "t": "viso", "breve": "Rituale viso",
  "title": "Massaggio viso e riflessologia facciale a Roma | Irene Argenio",
  "desc": "Massaggio viso con riflessologia facciale a Roma nord: scioglie le tensioni di fronte, mandibola e collo, per un viso più disteso e riposato. Prenota online.",
  "h1": "Massaggio viso e riflessologia facciale a Roma",
  "lead": "Massaggio distensivo e riflessologia facciale, per un viso più disteso e riposato.",
  "img": ("viso.webp", 700, 687, "Massaggio al viso"),
  "cose": ["Lo propongo come trattamento di accompagnamento, accanto alla riflessologia plantare e ai consigli naturopatici: un modo per prenderti cura di te anche attraverso il corpo.",
           "Il massaggio scioglie le tensioni di fronte, mandibola e collo, dove spesso si accumula lo stress senza che ce ne accorgiamo.",
           "La riflessologia facciale lavora sui punti riflessi del volto. Ne esci con una sensazione di calma che dura a lungo."],
  "seduta": ["Ti sdrai comoda sul lettino e ti lasci andare.",
             "Lavoro con manovre lente su fronte, mandibola e collo, poi con la riflessologia facciale.",
             "Il trattamento dura circa 50 minuti."],
  "per": ["chi stringe i denti o ha la mandibola contratta", "chi lavora molte ore al computer", "chi vuole un momento di bellezza e di calma"],
  "nota": "Ti consiglio di arrivare struccata. Se hai problemi alla pelle o trattamenti estetici recenti, dimmelo prima.",
  "dove": [("eagles", "Rituale Viso: riflessologia e distensione (50 min)", 60)],
  "rec": ["teresa", "monica"],
  "faq": [("Devo arrivare struccata?", "Sì, è meglio. Se non riesci, dimmelo e ci organizziamo."),
          ("Quanto dura?", "Circa 50 minuti."),
          ("Che cos'è la riflessologia facciale?", "È una tecnica che lavora con pressioni leggere su punti precisi del viso, collegati secondo la riflessologia alle diverse zone del corpo."),
          ("Si può regalare?", "Sì, con un buono regalo, anche online.")]},

 {"slug": "massaggio-rilassante-roma", "t": "mass", "breve": "Massaggio rilassante",
  "title": "Massaggio rilassante a Roma | Irene Argenio Naturopata",
  "desc": "Massaggio rilassante svedese a Roma, come trattamento di accompagnamento al percorso naturopatico: manovre avvolgenti per sciogliere le tensioni di stress e postura.",
  "h1": "Massaggio rilassante a Roma",
  "lead": "Manovre fluide e avvolgenti che distendono i muscoli e aiutano a lasciare andare le tensioni di stress e postura.",
  "img": ("svedese.webp", 760, 928, "Irene durante un massaggio rilassante"),
  "cose": ["Lo propongo come trattamento di accompagnamento, accanto alla riflessologia plantare e ai consigli naturopatici: un modo per prenderti cura di te anche attraverso il corpo.",
           "Il massaggio svedese è un massaggio completo che favorisce la circolazione e ti restituisce una bella sensazione di benessere, fisico e mentale.",
           "Il Chakra Balance Massage è pensato su di te, con oli essenziali scelti al momento e tecniche energetiche, per ritrovare armonia tra corpo e mente."],
  "seduta": ["Parliamo un attimo di come stai e di dove senti più tensione.",
             "Scegliamo insieme la pressione giusta, poi ti lasci andare sul lettino.",
             "Alla fine ti alzi con calma, senza fretta."],
  "per": ["chi ha spalle, collo o schiena contratti", "chi vive un periodo di stress", "chi vuole regalarsi (o regalare) un'ora tutta per sé"],
  "nota": "Il massaggio è un trattamento di benessere e non sostituisce le cure mediche. Se hai problemi di salute, sei in gravidanza o hai dubbi, scrivimi prima di prenotare.",
  "dove": [("eagles", "Chakra Balance Massage", 70), ("osteo", "Massaggio rilassante svedese (60 min; 90 min a 85 €)", 60)],
  "rec": ["mihaela", "monica"],
  "faq": [("Che differenza c'è tra svedese e Chakra Balance?", "Lo svedese è un massaggio classico, fluido e avvolgente. Il Chakra Balance usa oli essenziali scelti al momento e tecniche energetiche, ed è più lento e meditativo."),
          ("Quanto dura?", "Circa un'ora. A Osteonatura c'è anche il massaggio svedese da 90 minuti."),
          ("Usi oli essenziali?", "Nel Chakra Balance Massage sì, scelti al momento. Se hai allergie o non ami i profumi intensi, dimmelo prima."),
          ("Si può regalare?", "Sì, con un buono regalo, anche online.")]}

]

e = html.escape

CSS = """@font-face{font-family:"Figtree";src:url("/fonts/figtree-latin-400-normal.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Figtree";src:url("/fonts/figtree-latin-600-normal.woff2") format("woff2");font-weight:600;font-display:swap}
@font-face{font-family:"Young Serif";src:url("/fonts/young-serif-latin-400-normal.woff2") format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Caveat";src:url("/fonts/caveat-latin-700-normal.woff2") format("woff2");font-weight:700;font-display:swap}
:root{--paper:#FFFCF8;--card:#fff;--ink:#2E3B33;--leaf:#5E8063;--sage:#E3EDDD;--cal:#A9C5A0;--edge:#D9D2C6;--muted:#5F6B62;
--display:"Young Serif",Georgia,serif;--body:"Figtree",system-ui,sans-serif;--hand:"Caveat",cursive}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.6 var(--body);padding-bottom:90px}
img{max-width:100%;height:auto}a{color:var(--leaf)}
h1,h2,h3{font-family:var(--display);font-weight:400;line-height:1.15;margin:0;text-wrap:balance}
h1{font-size:clamp(32px,6vw,54px)}h2{font-size:clamp(26px,4vw,34px);margin-bottom:14px}p{margin:0 0 12px}
.wrap{max-width:1000px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;z-index:5;background:#FFFCF8ee;backdrop-filter:blur(8px);border-bottom:1px solid #EFE6DA}
.nav{display:flex;align-items:center;justify-content:space-between;height:64px;gap:12px}
.brand{font-family:var(--display);font-size:21px;color:var(--ink);text-decoration:none}.brand small{font-family:var(--hand);font-size:21px;color:var(--leaf);margin-left:4px}
.nav .btn{min-height:44px;padding:0 18px;font-size:16px}
.crumbs{font-size:14px;color:var(--muted);margin:22px 0 10px}.crumbs a{color:var(--muted)}
.top{display:grid;grid-template-columns:1.2fr .8fr;gap:36px;align-items:center;padding:6px 0 40px}
@media(max-width:780px){.top{grid-template-columns:minmax(0,1fr)}.top .ph{order:-1;max-height:300px;overflow:hidden;border-radius:18px}}
.eyebrow{font-family:var(--hand);font-size:26px;color:var(--leaf);line-height:1;margin-bottom:8px}
.lead{font-size:20px;color:var(--muted);margin:16px 0 22px}
.ph img{display:block;width:100%;border-radius:160px 160px 18px 18px;border:1.5px solid var(--edge);object-fit:cover}
@media(max-width:780px){.ph img{border-radius:18px;aspect-ratio:16/10}}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:54px;padding:0 24px;border-radius:999px;font:600 17px var(--body);text-decoration:none;border:1.5px solid #8FAE87}
.btn-main{background:var(--cal);color:var(--ink)}.btn-ghost{background:#fff;color:var(--ink);border-color:var(--edge)}.btn-wa{background:#25A366;color:#fff;border-color:#25A366}
.ctas{display:flex;flex-wrap:wrap;gap:12px}
@media(max-width:780px){.ctas .btn{flex:1 1 100%}}
section{padding:34px 0;border-top:1px solid #EFE6DA}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:28px}@media(max-width:780px){.cols{grid-template-columns:1fr}}
ol.steps{padding-left:22px;margin:0}ol.steps li{margin-bottom:8px}
ul.per{padding-left:0;list-style:none;margin:0}ul.per li{padding-left:28px;position:relative;margin-bottom:8px}
ul.per li::before{content:"";position:absolute;left:4px;top:9px;width:12px;height:7px;border-left:2.5px solid #4E8A52;border-bottom:2.5px solid #4E8A52;transform:rotate(-45deg)}
.nota{background:#F6F1E8;border-radius:14px;padding:14px 18px;font-size:16px;color:var(--muted);margin-top:18px}
.studi{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
.studio{background:#fff;border:1.5px solid var(--edge);border-radius:18px;padding:20px}
.studio h3{font-size:22px}.studio .z{font-size:15px;color:var(--muted);margin:4px 0 10px}.studio .pr{font-weight:600;font-size:17px}
.studio a.mini{display:inline-block;margin-top:10px;font-weight:600}
.recs{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:780px){.recs{grid-template-columns:1fr}}
figure{margin:0;background:#fff;border:1.5px solid var(--edge);border-radius:18px;padding:20px}
figure blockquote{margin:6px 0 10px;font-size:17px}.stars{color:#D7A84A;letter-spacing:2px}figcaption{font-size:15px;color:var(--muted)}
details{border-bottom:1px solid #EFE6DA;padding:14px 0}summary{cursor:pointer;font-weight:600;font-size:18px}details p{margin:10px 0 0;color:var(--muted)}
.altri{display:flex;flex-wrap:wrap;gap:8px}.altri a{border:1.5px solid #C2D6BA;border-radius:999px;padding:7px 14px;font-size:15px;color:var(--ink);background:#F4F8F1;text-decoration:none}
footer{padding:34px 0;border-top:1px solid #EFE6DA;font-size:15px;color:var(--muted)}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:6;background:#FFFCF8f2;border-top:1px solid #EFE6DA;padding:10px 16px calc(10px + env(safe-area-inset-bottom));display:flex;gap:10px;justify-content:center}
.bar .btn{flex:1;max-width:320px;min-height:50px;font-size:16px;white-space:nowrap}
@media(min-width:781px){.bar{display:none}body{padding-bottom:0}}
@media(max-width:780px){.ph img{object-position:center 30%}}"""

def wa(msg):
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg)

def pagina(p):
    url = f"{SITO}/{p['slug']}/"
    book = f"/prenota/?t={p['t']}"
    wa_link = wa(f"Ciao Irene, vorrei informazioni su: {p['breve']}")
    img, iw, ih, ialt = p["img"]
    dove_html = "".join(
        f'<div class="studio"><h3>{e(STUDI[s]["nome"])}</h3><p class="z">{e(STUDI[s]["via"])} · {e(STUDI[s]["zona"])}</p>'
        f'<p>{e(nome)}</p><p class="pr">{prezzo} €</p></div>' for s, nome, prezzo in p["dove"])
    rec_html = "".join(
        f'<figure><div class="stars" aria-label="5 stelle su 5">★★★★★</div><blockquote>“{e(RECENSIONI[r][2])}”</blockquote>'
        f'<figcaption><b>{e(RECENSIONI[r][0])}</b>{(" · " + e(RECENSIONI[r][1])) if RECENSIONI[r][1] else ""} · recensione Google</figcaption></figure>'
        for r in p["rec"])
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    altri = "".join(f'<a href="/{o["slug"]}/">{e(o["breve"])}</a>' for o in PAGINE if o is not p)
    prezzi = [x[2] for x in p["dove"]]
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": p["h1"].replace(" a Roma", ""), "serviceType": p["breve"],
         "description": p["desc"], "url": url, "areaServed": {"@type": "City", "name": "Roma"},
         "provider": {"@type": "HealthAndBeautyBusiness", "name": "Irene Argenio Naturopata", "url": SITO + "/", "telephone": "+" + WA,
                      "address": [{"@type": "PostalAddress", "streetAddress": STUDI[s]["via"], "addressLocality": "Roma", "addressCountry": "IT"} for s, _, _ in p["dove"]]},
         "offers": {"@type": "AggregateOffer", "priceCurrency": "EUR", "lowPrice": min(prezzi), "highPrice": max(prezzi)}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITO + "/"},
            {"@type": "ListItem", "position": 2, "name": p["breve"], "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="it_IT">
<meta property="og:title" content="{e(p['title'])}"><meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITO}/img/anteprima.jpg">
<meta name="theme-color" content="#E3EDDD"><link rel="icon" href="/img/icona-192.png">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap nav"><a class="brand" href="/">Irene Argenio <small>Naturopata</small></a><a class="btn btn-main" href="{book}">Prenota</a></div></header>
<main class="wrap">
<nav class="crumbs" aria-label="Percorso"><a href="/">Home</a> › <a href="/#trattamenti">Trattamenti</a> › {e(p['breve'])}</nav>
<div class="top">
 <div>
  <p class="eyebrow">Irene Argenio · Naturopata a Roma</p>
  <h1>{e(p['h1'])}</h1>
  <p class="lead">{e(p['lead'])}</p>
  <div class="ctas"><a class="btn btn-main" href="{book}">Vedi gli orari liberi</a><a class="btn btn-ghost" href="{wa_link}">Scrivimi su WhatsApp</a></div>
 </div>
 <div class="ph"><img src="/img/{img}" width="{iw}" height="{ih}" alt="{e(ialt)}"></div>
</div>
<section><h2>Cos'è</h2>{''.join(f'<p>{e(x)}</p>' for x in p['cose'])}</section>
<section class="cols">
 <div><h2>Come si svolge</h2><ol class="steps">{''.join(f'<li>{e(x)}</li>' for x in p['seduta'])}</ol></div>
 <div><h2>Per chi è</h2><ul class="per">{''.join(f'<li>{e(x)}</li>' for x in p['per'])}</ul></div>
</section>
<p class="nota">{e(p['nota'])}</p>
<section><h2>Dove e quanto costa</h2><div class="studi">{dove_html}</div>
<p style="margin-top:16px">Vedi i giorni e gli orari liberi nel <a href="{book}">calendario online</a>, oppure <a href="{wa_link}">scrivimi su WhatsApp</a>. Si può anche <a href="/#buoni">regalare con un buono</a>.</p></section>
<section><h2>Cosa dice chi è già venuto</h2><p class="z" style="margin:-4px 0 16px;color:var(--muted)"><span class="stars">★★★★★</span> <b style="color:var(--ink)">5,0 su Google</b> · 38 recensioni</p><div class="recs">{rec_html}</div></section>
<section><h2>Domande frequenti</h2>{faq_html}</section>
<section><h2>Altri trattamenti</h2><div class="altri">{altri}</div></section>
</main>
<footer><div class="wrap"><p><b>Irene Argenio · Naturopata</b> · Roma · WhatsApp <a href="{wa('Ciao Irene')}">392 893 8682</a> · <a href="mailto:argenioirene@gmail.com">argenioirene@gmail.com</a> · <a href="https://www.instagram.com/irenaturopata/">Instagram</a></p>
<p>I trattamenti di naturopatia, riflessologia e massaggio sono trattamenti di benessere e non sostituiscono il parere del medico.</p></div></footer>
<div class="bar"><a class="btn btn-main" href="{book}">Orari liberi</a><a class="btn btn-wa" href="{wa_link}">WhatsApp</a></div>
</body>
</html>
"""

root = pathlib.Path(__file__).resolve().parent.parent
for p in PAGINE:
    d = root / p["slug"]; d.mkdir(exist_ok=True)
    (d / "index.html").write_text(pagina(p), encoding="utf-8")

urls = [("", "1.0"), ("prenota/", "0.8")] + [(p["slug"] + "/", "0.9") for p in PAGINE]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url>\n    <loc>{SITO}/{u}</loc>\n    <lastmod>{OGGI}</lastmod>\n  </url>\n" for u, _ in urls) + "</urlset>\n"
(root / "sitemap.xml").write_text(sm, encoding="utf-8")
print("Pagine create:", len(PAGINE))
