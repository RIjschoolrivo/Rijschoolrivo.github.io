# Bouwt de website van RIVO Rijschool. Draaien vanuit de hoofdmap: python3 _bron/build.py
import hashlib,json,shutil,urllib.parse,os,re
from datetime import date
BASIS='https://rijschoolrivo.github.io/'      # wijzigen naar https://www.rijschoolrivo.nl/ zodra het domein is gekoppeld
GOOGLE_REVIEWS=''                              # link naar het Google-bedrijfsprofiel; de sectie Ervaringen verschijnt zodra dit is ingevuld
TEL='06 18 68 35 60'; TL='tel:+31618683560'; MAIL='info@rijschoolrivo.nl'
wa=lambda t:'https://wa.me/31618683560?text='+urllib.parse.quote(t)
WA=wa('Hallo RIVO, ik heb een vraag over rijlessen.')
eur=lambda n:'€\u00a0'+f'{n:,}'.replace(',','.')
# Zet een liggende foto van minimaal 2000 pixels breed neer als _bron/hero.jpg; die vervangt dan de tekening bovenaan de homepage
FOTO=' style="--foto:linear-gradient(90deg,#142d4edd 25%,#142d4e55),url(assets/hero.jpg)"' if os.path.exists('_bron/hero.jpg') else ''
PAK=[(20,1925),(25,2249),(30,2559),(40,3179)]
STAD=['Amsterdam','Amstelveen','Zaandam','Diemen','Landsmeer']
sl=lambda s:f'rijschool-{s.lower()}.html'
MENU=[('index.html','Home'),('over-rivo.html','Over RIVO'),('rijlessen.html','Rijlessen'),('pakketten.html','Pakketten & Tarieven'),('werkgebied.html','Werkgebied'),('veelgestelde-vragen.html','Veelgestelde vragen'),('contact.html','Contact')]
# versienummer achter stijl, script en icoon, zodat browsers na een wijziging meteen de nieuwe versie laden
V=lambda f:f'assets/{f}?v='+hashlib.md5(open('_bron/'+f,'rb').read()).hexdigest()[:8]
e=lambda s:s.replace('&','&amp;')
LOGO=open('_bron/logo.svg').read().replace('viewBox','focusable="false" viewBox')
PR='<a class="k" href="proefles.html">Proefles aanvragen</a>'

ico=lambda p:f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
USP=[('Persoonlijke begeleiding','<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.4-4 3-6 6.500-6s6 2 6.500 6M16 11l2 2 4-4"/>'),('Automaat en schakel','<circle cx="5" cy="5" r="2"/><circle cx="12" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="12" cy="19" r="2"/><path d="M5 7v10M12 7v10M19 7v5H5"/>'),('Flexibel betalen in termijnen','<rect x="3" y="5" width="18" height="16" rx="1.500"/><path d="M3 10h18M8 2.500v5M16 2.500v5M8.500 15.500l2.500 2.200 4.500-4.200"/>'),('Lessen op jouw eigen tempo','<path d="M4 18a9 9 0 1 1 16 0M12 14l4-5"/><circle cx="12" cy="14" r="1.500"/>')]
# beelden bij de lessen, getekend rond het onderwerp
B={'schakel':'<svg viewBox="0 0 300 200" role="img" aria-label="Schakelpatroon van een handgeschakelde auto"><g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"><path d="M70 48V152M150 48V152M230 48V152M70 100H230"/></g><circle cx="150" cy="100" r="17" fill="#f97316"/><g fill="#fff" font-family="Poppins,sans-serif" font-weight="700" font-size="25" text-anchor="middle"><text x="70" y="32">1</text><text x="70" y="186">2</text><text x="150" y="32">3</text><text x="150" y="186">4</text><text x="230" y="32">5</text><text x="230" y="186">R</text></g></svg>',
'automaat':'<svg viewBox="0 0 300 200" role="img" aria-label="Keuzehendel van een automaat met de standen P, R, N en D"><rect x="222" y="66" width="68" height="68" rx="6" fill="#f97316"/><g fill="#fff" font-family="Poppins,sans-serif" font-weight="700" font-size="42" text-anchor="middle"><text x="42" y="115" opacity=".5">P</text><text x="113" y="115" opacity=".5">R</text><text x="184" y="115" opacity=".5">N</text><text x="256" y="115" fill="#142d4e">D</text></g></svg>',
'beginner':'<svg viewBox="0 0 300 200" role="img" aria-label="Lesbord met een L"><rect x="85" y="35" width="130" height="130" rx="6" fill="#f97316"/><path d="M127 66V134H178" fill="none" stroke="#142d4e" stroke-width="20"/></svg>',
'angst':'<svg viewBox="0 0 300 200" role="img" aria-label="Een onrustige lijn die overgaat in een rustige lijn"><path d="M6 100L22 60L36 142L52 44L68 150L84 62L98 132L112 78L126 116Q138 88 152 100T182 100T212 100Q224 96 238 100H294" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="287" cy="100" r="13" fill="#f97316"/></svg>'}
HERO='''<svg viewBox="-30 -190 552 610" role="img" aria-label="Een lesauto rijdt omhoog over het vinkje uit het logo van RIVO"><path fill="#f97316" d="M0 0H120L212 230L371.200 -168H491.200L264 400H160Z"/>
<g class="auto"><rect x="-39" y="-46" width="78" height="16" rx="6" fill="#142d4e"/><rect x="-33" y="-72" width="66" height="144" rx="20" fill="#fff"/><path d="M-25-30Q0-42 25-30L20-8H-20Z" fill="#142d4e"/><path d="M-20 38H20L24 54Q0 60-24 54Z" fill="#142d4e"/><path d="M-27-22L-23-4V32L-27 44ZM27-22L23-4V32L27 44Z" fill="#142d4e"/><rect x="-13" y="2" width="26" height="26" rx="2" fill="#f97316"/><path d="M-4.500 8V21.500H6" fill="none" stroke="#142d4e" stroke-width="4.500"/></g></svg>'''

FAQ=[('Hoe kan ik beginnen met rijlessen?','Vraag een proefles aan via het formulier of stuur een WhatsApp. We bespreken je ervaring en je wensen, en plannen daarna je eerste les.'),
('Kan ik eerst een proefles volgen?','Ja. Een proefles kost € 50. Neem je daarna een pakket, dan is de proefles gratis.'),
('Biedt RIVO automaat- en schakelrijlessen aan?','Ja, allebei. Haal je je rijbewijs in een automaat, dan mag je alleen in een automaat rijden. Met een rijbewijs voor schakel mag je in allebei rijden.'),
('Hoe lang duurt een rijles?','Een rijles duurt minimaal 90 minuten. Je hebt dan genoeg tijd om iets nieuws te leren, het te oefenen en de les rustig af te ronden.'),
('Kan ik in termijnen betalen?','Ja, betalen in termijnen is mogelijk bij alle rijlespakketten.'),
('In welke plaatsen geeft RIVO rijles?','In Amsterdam, Amstelveen, Zaandam, Diemen en Landsmeer.'),
('Kan ik rijlessen volgen als ik rijangst heb?','Ja. We beginnen rustig, op een plek waar jij je prettig voelt, en bouwen het stap voor stap op. Ook voor je praktijkexamen kun je kiezen voor een faalangstexamen.'),
('Welke rijlespakketten zijn beschikbaar?','Er zijn vier pakketten: '+', '.join(f'{n} lesuren voor {eur(p)}' for n,p in PAK[:-1])+f' en {PAK[-1][0]} lesuren voor {eur(PAK[-1][1])}. Een lesuur is 60 minuten. Bij elk pakket horen het CBR-praktijkexamen en een tussentijdse toets.'),
('Hoeveel rijlessen heb ik gemiddeld nodig?','Gemiddeld heeft een leerling ongeveer 41 tot 43 lesuren nodig om zich voor te bereiden op het praktijkexamen. Het daadwerkelijke aantal verschilt per persoon en is afhankelijk van je rijervaring, leertempo en verkeersinzicht.\nBij RIVO duren rijlessen minimaal 90 minuten. Tijdens de proefles bekijken we jouw startniveau en geven we je een persoonlijk advies over het verwachte aantal rijlessen.\nHeb je later extra rijlessen nodig? Dan kun je eenvoudig losse lessen bijboeken.'),
('Vanaf welke leeftijd mag ik lessen?','Je mag rijlessen nemen vanaf 16,5 jaar. Theorie-examen doen kan vanaf 16 jaar en praktijkexamen vanaf 17 jaar.'),
('Wat is een tussentijdse toets (TTT)?','Dat is een oefenexamen bij het CBR. Je ervaart hoe een examen verloopt en weet daarna waar je nog aan moet werken.'),
('Wat is een BNOR-examen?','Dat is een nader onderzoek naar je rijvaardigheid. Je krijgt ermee te maken als je binnen vijf jaar vier keer bent gezakt voor je praktijkexamen.'),
('Hoe kan ik contact opnemen?',f'Bel of app {TEL}, of mail naar {MAIL}.')]
det=lambda qs:''.join(f'<details><summary>{q}</summary><p>{a.replace(chr(10),"</p><p>")}</p></details>' for q,a in qs)
punten=lambda x:'<ul class="punten">'+''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in x)+'</ul>'
vink=lambda x:'<ul class="vink">'+''.join(f'<li>{a}</li>' for a in x)+'</ul>'

def paks():
    r=''
    for n,p in PAK:
        v=n*70+590-p
        r+=f'<article><h3>{n} lesuren</h3><p class="prijs">{eur(p)}</p><p class="voor">{eur(v)} voordeel</p>'+vink([f'{n} lesuren van 60 minuten','CBR-praktijkexamen','Tussentijdse toets (TTT)','Gratis proefles','Betalen in termijnen'])+f'<a class="k" href="proefles.html?pakket={n}" aria-label="Pakket van {n} lesuren aanvragen">Pakket aanvragen</a></article>'
    return f'<div class="pak">{r}</div>'
def slot(t='Klaar om de weg op te gaan?',s='Zet vandaag de eerste stap richting jouw rijbewijs. Bij RIVO helpen we je graag op weg.'):
    return f'<section class="grijs slot"><div class="w"><div><h2>{t}</h2><p class="zacht lead">{s}</p></div><div class="kn">{PR}<a class="k lijn" href="contact.html">Neem contact op</a></div></div></section>'
kop=lambda h,p,k='':f'<section class="kop"><div class="w"><h1>{h}</h1><p class="zacht lead">{p}</p>{k}</div></section>'
def kaart():
    P={'Zaandam':(150,95,'end',-18),'Landsmeer':(330,120,'start',18),'Amsterdam':(300,265,'start',18),'Diemen':(405,340,'start',18),'Amstelveen':(215,430,'end',-18)}
    g=''.join(f'<a href="{sl(s)}" aria-label="Rijschool {s}"><circle cx="{x}" cy="{y}" r="10"/><text x="{x+d}" y="{y+7}" text-anchor="{a}">{s}</text></a>' for s,(x,y,a,d) in P.items())
    return f'<div class="kaart"><svg viewBox="0 0 540 500" role="group" aria-label="Schematische kaart van het werkgebied"><ellipse cx="292" cy="272" rx="98" ry="92" fill="none" stroke="#5c7ba3" stroke-width="7"/><path d="M0 215C120 190 170 205 270 212S420 190 540 215" fill="none" stroke="#2b4a75" stroke-width="22"/>{g}<g style="opacity:.75"><text x="28" y="250" style="font-size:15px">Noordzeekanaal en IJ</text><text x="205" y="385" style="font-size:15px">Ring A10</text></g></svg></div>'
plaatsen='<ul class="plaats">'+''.join(f'<li><a href="{sl(s)}">{s}<span>Bekijk rijles in {s}</span></a></li>' for s in STAD)+'</ul>'

def veld(n,l,t='text',ac='',leeg='',req=True,h=''):
    return f'<div class="{h}"><label for="{n}">{l}{"" if req else " (niet verplicht)"}</label><input id="{n}" name="{n}" type="{t}" {"required" if req else ""} autocomplete="{ac}" aria-describedby="f-{n}" data-leeg="{leeg}"><p class="fout" id="f-{n}"></p></div>'
def radio(n,l,o,leeg):
    return f'<fieldset class="h"><legend>{l}</legend><div class="keuze">'+''.join(f'<label><input type="radio" name="{n}" id="{n}-{i}" value="{a}" required aria-describedby="f-{n}" data-leeg="{leeg}">{a}</label>' for i,a in enumerate(o))+f'</div><p class="fout" id="f-{n}"></p></fieldset>'
def eind(knop):
    return f'''<div class="h"><label class="ak"><input type="checkbox" id="akkoord" name="akkoord" value="ja" required aria-describedby="f-akkoord" data-leeg="Ga akkoord met de privacyverklaring om te versturen."><span>Ik ga akkoord met de <a class="link" href="privacyverklaring.html">privacyverklaring</a>.</span></label><p class="fout" id="f-akkoord"></p></div>
<input class="val" type="text" name="_honey" id="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="meld h" role="alert" tabindex="-1" hidden></p>
<div class="kn h" style="margin-top:4px"><button class="k" type="submit">{knop}</button><button class="k lijn" type="button" data-wa>Verstuur via WhatsApp</button></div>'''
form=lambda s,x:f'<form data-soort="{s}" action="https://formsubmit.co/{MAIL}" method="post">{x}</form>'
PF=form('proefles',veld('voornaam','Voornaam','text','given-name','Vul je voornaam in.')+veld('achternaam','Achternaam','text','family-name','Vul je achternaam in.')+veld('telefoon','Telefoonnummer','tel','tel','Vul je telefoonnummer in.')+veld('email','E-mailadres','email','email','Vul je e-mailadres in.')
 +radio('rijopleiding','Gewenste rijopleiding',['Automaat','Schakel'],'Kies automaat of schakel.')+radio('rijervaring','Rijervaring',['Beginner','Ervaring'],'Kies wat het beste bij je past.')
 +'<div class="h"><label for="pakket">Gewenst rijlespakket</label><select id="pakket" name="pakket"><option>Weet ik nog niet</option>'+''.join(f'<option data-n="{n}">{n} lesuren, {eur(p)}</option>' for n,p in PAK)+'<option>Losse lessen</option></select></div>'
 +radio('contact','Hoe mogen we contact opnemen?',['Telefoon','WhatsApp','E-mail'],'Kies hoe we contact mogen opnemen.')
 +'<div class="h"><label for="opmerking">Opmerkingen (niet verplicht)</label><textarea id="opmerking" name="opmerking"></textarea></div>'+eind('Verstuur aanvraag'))
CF=form('contact',veld('naam','Naam','text','name','Vul je naam in.','h')+veld('email','E-mailadres','email','email','Vul je e-mailadres in.')+veld('telefoon','Telefoonnummer','tel','tel','',False)+'<div class="h"><label for="bericht">Je vraag</label><textarea id="bericht" name="bericht" required aria-describedby="f-bericht" data-leeg="Schrijf je vraag op."></textarea><p class="fout" id="f-bericht"></p></div>'+eind('Verstuur bericht'))

les4=[('schakel','Schakelrijlessen','Leer koppelen, schakelen en de auto beheersen, tot het vanzelf gaat.','schakel'),('automaat','Automaatrijlessen','Niet schakelen, dus meer rust en meer aandacht voor het verkeer.','automaat'),('beginner','Rijlessen voor beginners','Nog nooit gereden? We bouwen je rijopleiding op vanaf de basis.','beginners'),('angst','Rijangst en faalangst','Rustige, geduldige begeleiding als autorijden spanning geeft.','rijangst')]
LES='<div class="les">'+''.join(f'<article><div class="beeld">{B[b]}</div><div class="in"><h3>{t}</h3><p>{p}</p><a class="link" href="rijlessen.html#{a}">Meer over {t[0].lower()+t[1:]}</a></div></article>' for b,t,p,a in les4)+'</div>'
STAP='<ol class="stap">'+''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in [('Kies je opleiding','Automaat of schakel. Twijfel je? Dan bespreken we het samen.'),('Vraag een proefles aan','Via het formulier of WhatsApp.'),('Bespreek je wensen','We kijken naar je ervaring, je doel en wat je lastig vindt.'),('Start met lessen','Met een pakket of losse lessen, op jouw tempo.'),('Haal je rijbewijs','Je werkt stap voor stap toe naar je praktijkexamen.')])+'</ol>'
REV=f'<section class="grijs"><div class="w"><h2>Ervaringen van leerlingen</h2><p class="lead zacht">Lees op Google wat leerlingen over RIVO schrijven.</p><div class="kn"><a class="k lijn" href="{GOOGLE_REVIEWS}">Bekijk de Google-reviews</a></div></div></section>' if GOOGLE_REVIEWS else ''

pg={}
pg['index.html']=('RIVO Rijschool | Rijles in Amsterdam en omgeving','Rijles in automaat of schakel met persoonlijke begeleiding. In Amsterdam, Amstelveen, Zaandam, Diemen en Landsmeer. Vraag een proefles aan.',
f'''<section class="zwart hero{" foto" if FOTO else ""}"{FOTO}><div class="w"><div class="tk"><h1>Jouw rijbewijs begint bij RIVO.</h1><p class="zacht lead">Persoonlijke rijlessen. Zelfverzekerd de weg op.</p><div class="kn"><a class="k" href="proefles.html">Gratis proefles aanvragen</a><a class="k lijn" href="pakketten.html">Bekijk onze pakketten</a></div><p class="klein">Gratis als je daarna een pakket neemt. Anders kost de proefles € 50.</p></div>{"" if FOTO else f'<div class="art">{HERO}</div>'}</div></section>
<section class="usp" aria-label="Voordelen"><div class="w"><ul>{''.join(f'<li>{ico(p)}{t}</li>' for t,p in USP)}</ul></div></section>
<section><div class="w twee"><div><h2>Waarom kiezen voor RIVO?</h2><p class="lead zacht">Rijden is vertrouwen opbouwen. Daarom kijken we eerst naar jou, en dan pas naar het examen.</p><div class="kn"><a class="k lijn" href="over-rivo.html">Lees meer over RIVO</a></div></div>{punten([('Persoonlijke aandacht','Je krijgt begeleiding die past bij wat jij nodig hebt.'),('Geduld','Een fout maken hoort bij leren. We nemen de tijd om het nog eens te doen.'),('Duidelijke communicatie','Je weet na elke les wat goed ging en waar je aan werkt.'),('Je eigen tempo','We gaan verder als jij er klaar voor bent.'),('Meer zelfvertrouwen','Je leert zelf keuzes maken in het verkeer.'),('Lessen op jouw niveau','Beginner of al ervaring, de opleiding sluit erop aan.')])}</div></section>
<section class="grijs"><div class="w"><h2>Onze rijlessen</h2>{LES}</div></section>
<section><div class="w"><h2>Rijlespakketten</h2><p class="lead zacht">Lessen, praktijkexamen en tussentijdse toets in één prijs.</p>{paks()}<p class="noot zacht">Betalen in termijnen is mogelijk bij alle rijlespakketten. <a class="link" href="pakketten.html">Bekijk alle tarieven</a></p></div></section>
<section class="zwart"><div class="w"><h2>Hoe werkt het?</h2>{STAP}</div></section>
{REV}<section><div class="w twee"><div><h2>Rijles bij jou in de buurt</h2><p class="lead zacht">RIVO geeft les in vijf plaatsen in en rond Amsterdam.</p></div>{plaatsen}</div></section>'''+slot())
pg['over-rivo.html']=('Over RIVO Rijschool | Rijden is vertrouwen opbouwen','RIVO Rijschool leidt sinds 2024 bestuurders op met geduld, duidelijke uitleg en persoonlijke begeleiding. Lees hoe we werken.',
kop('Rijden is vertrouwen opbouwen.','RIVO Rijschool is actief sinds 2024, in Amsterdam en omgeving.')+f'''<section><div class="w twee"><h2>Goed leren autorijden begint met vertrouwen</h2><div class="lead" style="margin-top:0"><p>Bij RIVO Rijschool geloven we dat goed leren autorijden begint met vertrouwen.</p><p>Iedereen leert op zijn eigen manier en in zijn eigen tempo. Daarom staat persoonlijke begeleiding centraal bij onze rijopleiding.</p><p>Met geduld, duidelijke uitleg en een persoonlijke aanpak helpen we leerlingen om stap voor stap zelfstandig en zelfverzekerd deel te nemen aan het verkeer.</p><p>Ons doel is niet alleen om je te helpen slagen voor je rijexamen, maar vooral om je op te leiden tot een veilige en zelfstandige bestuurder.</p></div></div></section>
<section class="grijs"><div class="w twee"><div><h2>Zo geven we les</h2><div class="kn"><a class="k lijn" href="rijlessen.html">Bekijk de rijlessen</a></div></div>{punten([('Eerst begrijpen, dan doen','Je hoort waarom je iets doet, niet alleen dat het moet.'),('Rust in de auto','Je krijgt de tijd om te kijken, te denken en te handelen.'),('Eerlijk over je niveau','Je hoort wat al goed gaat en wat je nog moet oefenen voor je examen.')])}</div></section>'''+slot('Maak kennis met RIVO','In een proefles merk je snel of het klikt.'))
def rij(id,b,t,ps,vs): return f'<div class="rij" id="{id}"><div class="beeld">{B[b]}</div><div><h2>{t}</h2>{"".join(f"<p>{p}</p>" for p in ps)}{vink(vs)}<div class="kn"><a class="k" href="proefles.html{"?les="+id if id in("schakel","automaat") else ""}">Proefles aanvragen</a></div></div></div>'
pg['rijlessen.html']=('Rijlessen in automaat en schakel | RIVO Rijschool','Schakelrijlessen, automaatrijlessen, rijles voor beginners en begeleiding bij rijangst en faalangst. Bekijk welke rijles bij jou past.',
kop('Rijlessen die bij jou passen','In een automaat of schakelauto, voor beginners en voor wie al ervaring heeft.')+'<section><div class="w">'
+rij('schakel','schakel','Schakelrijlessen',['Voor leerlingen die willen leren rijden in een handgeschakelde auto. Je leert stap voor stap omgaan met:'],['Koppeling','Schakelen','Voertuigbeheersing','Verkeersinzicht','Zelfstandig rijden'])
+rij('automaat','automaat','Automaatrijlessen',['Je hoeft niet te koppelen en te schakelen. Dat rijdt makkelijk, geeft rust en laat meer aandacht over voor de weg.','Let op: met een rijbewijs voor automaat mag je alleen in een automaat rijden.'],['Sneller vertrouwd met de bediening','Meer aandacht voor verkeersinzicht','Meer rust in drukke situaties'])
+rij('beginners','beginner','Rijlessen voor beginners',['Heb je nog nooit achter het stuur gezeten? Dan beginnen we bij de basis. Pas als iets goed gaat, komt de volgende stap erbij.'],['Zithouding, spiegels en bediening','Wegrijden, sturen en stoppen','Rustige wegen, daarna drukker verkeer','Zelfstandig een route rijden'])
+rij('rijangst','angst','Rijangst en faalangst',['Vind je autorijden spannend, of loop je vast op je examen? Dan nemen we de druk eraf. Je bepaalt mee wat we oefenen en hoe snel het gaat.','Voor je praktijkexamen kun je ook kiezen voor een faalangstexamen.'],['Rustige opbouw, zonder haast','Oefenen op plekken waar jij je prettig voelt','Duidelijke uitleg over wat er gaat komen'])
+f'''</div></section><section class="grijs"><div class="w twee"><div><h2>Hoe lang duurt een les?</h2></div><div class="lead" style="margin-top:0"><p>Een rijles duurt <strong>minimaal 90 minuten</strong>.</p><p>Zo heb je tijd om verkeerssituaties te oefenen, een vaardigheid echt onder de knie te krijgen en de les rustig af te ronden.</p></div></div></section>
<section><div class="w twee"><h2>Ook mogelijk</h2>{punten([('Spoedcursus','Je volgt je lessen in een korte periode. Vraag naar de mogelijkheden.'),('Opfrisles','Je hebt je rijbewijs al, maar wilt weer met vertrouwen de weg op.'),('Proefexamen bij de rijschool','Je rijdt een examen na en hoort wat nog beter kan. Het proefexamen is gratis.')])}</div></section>'''+slot())
dl=lambda t,x:f'<div><h3>{t}</h3><dl>'+''.join(f'<div><dt>{a}</dt><dd>{b if isinstance(b,str) else eur(b)}</dd></div>' for a,b in x)+'</dl></div>'
pg['pakketten.html']=('Rijlespakketten en tarieven | RIVO Rijschool','Vier rijlespakketten vanaf € 1.925, inclusief praktijkexamen en tussentijdse toets. Rijles € 70 per 60 minuten. Betalen in termijnen is mogelijk.',
kop('Pakketten en tarieven','Vier pakketten, met het CBR-praktijkexamen en een tussentijdse toets (TTT) erbij.')+f'''<section class="grijs" style="padding-top:56px"><div class="w">{paks()}
<p class="noot"><strong>Betalen in termijnen is mogelijk bij alle rijlespakketten.</strong></p><p class="noot zacht" style="margin-top:8px">Een lesuur is 60 minuten en een rijles duurt minimaal 90 minuten. Alle prijzen zijn inclusief btw.</p></div></section>
<section><div class="w"><h2>Losse tarieven</h2><div class="tarief" style="margin-top:40px">{dl('Rijlessen',[('Proefles',50),('Rijles van 60 minuten',70)])}{dl('Examens en toetsen',[('CBR-praktijkexamen',350),('Faalangstexamen',350),('BNOR-examen',350),('Tussentijdse toets (TTT)',240),('Proefexamen bij de rijschool','Gratis')])}</div><p class="noot zacht">Neem je na de proefles een pakket? Dan is de proefles gratis.</p></div></section>'''+slot('Weet je nog niet welk pakket past?','Na een proefles krijg je een eerlijk advies over het aantal lessen.'))
pg['proefles.html']=('Proefles aanvragen | RIVO Rijschool','Vraag een proefles aan bij RIVO Rijschool, in automaat of schakel. Een proefles kost € 50 en is gratis bij een rijlespakket.',
kop('Proefles aanvragen','Vul het formulier in, dan nemen we contact met je op om een moment te plannen.')+f'''<section><div class="w fg"><div>{PF}</div><aside class="zij"><h2 style="font-size:1.4rem">Goed om te weten</h2>{punten([('€ 50 voor een proefles','Gratis als je daarna een pakket neemt.'),('Automaat of schakel','Jij kiest in welke auto je begint.'),('Liever direct contact?',f'Bel of app <a class="link" href="{TL}">{TEL}</a>.')])}</aside></div></section>''')
pg['werkgebied.html']=('Werkgebied: rijles in en rond Amsterdam | RIVO Rijschool','RIVO Rijschool geeft rijles in Amsterdam, Amstelveen, Zaandam, Diemen en Landsmeer. Bekijk het werkgebied en kies jouw plaats.',
kop('Rijles in en rond Amsterdam','We geven les in vijf plaatsen. Kies jouw plaats om te zien wat je er oefent.')+f'<section><div class="w twee" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));align-items:center">{kaart()}{plaatsen}</div></section>'+slot('Woon je net buiten dit gebied?','Vraag gerust of we ook bij jou in de buurt kunnen lessen.'))
pg['veelgestelde-vragen.html']=('Veelgestelde vragen over rijles | RIVO Rijschool','Antwoord op vragen over de proefles, lesduur, automaat of schakel, betalen in termijnen, rijangst en pakketten bij RIVO Rijschool.',
kop('Veelgestelde vragen','Staat je vraag er niet bij? Stuur ons gerust een bericht.')+f'<section><div class="w" style="max-width:940px">{det(FAQ)}</div></section>'+slot())
pg['contact.html']=('Contact | RIVO Rijschool','Neem contact op met RIVO Rijschool via telefoon, WhatsApp, e-mail of het contactformulier. We helpen je graag verder.',
kop('Heb je een vraag of wil je beginnen met rijlessen?','Neem gerust contact op. We helpen je graag verder.')+f'''<section><div class="w fg"><div><h2 style="margin-bottom:28px">Stuur een bericht</h2>{CF}</div><aside class="zij groot"><h2 style="font-size:1.4rem;margin-bottom:12px">RIVO Rijschool</h2><a href="{TL}">{TEL}</a><a href="mailto:{MAIL}" style="font-size:1.12rem">{MAIL}</a><div class="kn" style="margin-top:18px"><a class="k" style="font:600 1rem Inter,sans-serif;padding:16px 28px" href="{WA}">Open WhatsApp</a></div><h3 style="margin-top:34px">Werkgebied</h3><ul class="vink" style="margin-top:8px">{''.join(f'<li>{s}</li>' for s in STAD)}</ul></aside></div></section>''')

L={'Amsterdam':('Leren rijden waar alles tegelijk gebeurt','Fietsers van alle kanten, trams op de rijbaan en smalle straten langs de gracht: wie in Amsterdam leert rijden, leert vooral goed kijken.',[('Fietsers en voetgangers','Je leert afslaan met fietsers naast je en ruimte geven op drukke kruispunten.'),('Trams en busbanen','Wanneer heeft een tram voorrang, en waar mag je wel en niet rijden?'),('De Ring A10','Invoegen, van rijstrook wisselen en op tijd de juiste afrit kiezen.')],'Begin je liever rustig? Dan starten we in een wijk met breed opgezette straten en zoeken we de drukte pas op als je eraan toe bent. Zowel automaat- als schakelrijles in Amsterdam is mogelijk. In het stop-en-go-verkeer van de stad vinden veel leerlingen een automaat prettig; wil je later elke auto kunnen rijden, dan is schakel logischer.',('Is Amsterdam niet te druk voor een beginner?','Nee, als je het opbouwt. Je eerste lessen rijd je op rustige wegen. Drukke straten komen later.')),
'Amstelveen':('Van rustige woonwijk naar snelweg','Amstelveen heeft ruime wijken, veel rotondes en de A9 dichtbij. Zo kun je de moeilijkheid van je lessen goed opbouwen.',[('Rotondes','Voorrang, richting aangeven en de juiste rijstrook kiezen.'),('Woonwijken en 30-zones','Letten op rechts, spelende kinderen en geparkeerde auto\'s.'),('De A9','Oefenen met invoegen, inhalen en afstand houden.')],'Je leert de basis in een rustige omgeving en maakt daarna de stap naar drukkere wegen en de snelweg. Richting Amsterdam oefen je met stadsverkeer, zodat je met beide vertrouwd raakt. Lessen kan in een automaat en in een schakelauto.',('Rijden we ook buiten Amstelveen?','Ja. Voor je examen is het belangrijk dat je verschillende wegen kent, dus we rijden ook in de omgeving.')),
'Zaandam':('Bruggen, doorgaande wegen en de Zaan','In Zaandam wissel je smalle straten langs de Zaan af met brede doorgaande wegen. De A7 en A8 liggen vlakbij.',[('Bruggen en wachtrijen','Rustig optrekken, afstand houden en vooruit kijken.'),('Doorgaande wegen','Voorsorteren, verkeerslichten en op tijd van rijstrook wisselen.'),('A7 en A8','Invoegen en uitvoegen als er meerdere wegen samenkomen.')],'Rijd je in een schakelauto, dan zijn bruggen en stilstaand verkeer een goede oefening voor je koppeling. In een automaat gaat je aandacht meteen naar het verkeer om je heen. We stemmen de route van elke les af op wat jij nog lastig vindt.',('Geef je ook les in de rest van de Zaanstreek?','Ons vaste lesgebied is Zaandam. Woon je er net buiten, vraag dan even wat mogelijk is.')),
'Diemen':('Klein van opzet, met grote wegen om de hoek','Diemen is overzichtelijk, en toch zit je zo op de snelweg of in Amsterdam. Handig als je veel verschillende situaties wilt oefenen.',[('Wijken en schoolzones','Lage snelheid, veel kijken en rustig handelen.'),('Snelwegen dichtbij','Leren invoegen en borden lezen waar wegen splitsen.'),('Richting de stad','De overstap van een rustige straat naar druk stadsverkeer.')],'Door de korte afstanden gaat er weinig lestijd verloren aan aanrijden. In één les van 90 minuten kun je een nieuwe vaardigheid leren, die in de wijk oefenen en daarna toepassen op een drukkere weg.',('Is Diemen handig voor studenten?','Ja. We plannen in overleg, dus geef bij je aanvraag aan op welke dagen je kunt.')),
'Landsmeer':('Smalle wegen, water en veel tegenliggers','In Landsmeer leer je rijden op smalle wegen met bebouwing en water dicht langs de kant. Dat vraagt om goed inschatten en netjes sturen.',[('Smalle wegen','Tegenliggers passeren, uitwijken en je plaats op de weg bepalen.'),('Landelijke omgeving','Fietsers, landbouwverkeer en bochten met weinig zicht.'),('Naar Amsterdam-Noord','Vanuit het dorp rijd je zo het stadsverkeer en de Ring A10 op.')],'Voor beginners en voor leerlingen met rijangst is het prettig dat er rustige momenten zijn om te oefenen. Als het sturen en kijken goed gaat, breiden we de route uit naar de stad, want ook dat hoort bij je examen.',('Kan ik in Landsmeer lessen en in de stad examen doen?','We rijden tijdens je lessen in allebei de omgevingen, zodat je voorbereid bent. Waar je examen doet, bespreken we met je.'))}
for s,(h2,intro,pt,tx,q) in L.items():
    and_=[x for x in STAD if x!=s]
    pg[sl(s)]=(f'Rijschool {s} | Automaat en schakel bij RIVO',f'Rijles in {s} bij RIVO Rijschool, in automaat of schakel. {h2}. Proefles € 50, gratis bij een pakket.',
    kop(f'Rijschool {s}',intro,f'<div class="kn">{PR}<a class="k lijn" href="pakketten.html">Bekijk pakketten</a></div>')+f'<section><div class="w twee"><div><h2>{h2}</h2><p class="lead zacht">{tx}</p></div>{punten(pt)}</div></section><section class="grijs"><div class="w twee"><div><h2>Kosten van rijles in {s}</h2><p class="lead zacht">Een rijles kost {eur(70)} per 60 minuten. Pakketten met praktijkexamen en toets beginnen bij {eur(1925)}.</p><p style="margin-top:16px"><a class="link" href="pakketten.html">Alle pakketten en tarieven</a></p></div><div>{det([q])}<p style="margin-top:28px" class="zacht">We geven ook les in {", ".join(f"""<a class="link" href="{sl(x)}">{x}</a>""" for x in and_[:-1])} en <a class="link" href="{sl(and_[-1])}">{and_[-1]}</a>.</p></div></div></section>'+slot(f'Beginnen met rijles in {s}?','Vraag een proefles aan en ontdek of het klikt.'))
J=lambda x:f'<section><div class="w"><div class="tekst">{x}</div></div></section>'
pg['algemene-voorwaarden.html']=('Algemene voorwaarden | RIVO Rijschool','De algemene voorwaarden van RIVO Rijschool.',kop('Algemene voorwaarden','')+J(f'<div class="nog"><strong>De algemene voorwaarden worden hier nog geplaatst.</strong><p style="margin-top:8px">Wil je ze nu al lezen? Vraag ze op via <a class="link" href="mailto:{MAIL}">{MAIL}</a>.</p></div>'))
pg['privacyverklaring.html']=('Privacyverklaring | RIVO Rijschool','Lees welke gegevens RIVO Rijschool via deze website verwerkt, waarom, en welke rechten je hebt.',kop('Privacyverklaring','Zo gaan we om met de gegevens die je via deze website stuurt.')+J(f'''<h2 style="margin-top:0">Wie is verantwoordelijk?</h2><p>RIVO Rijschool, KvK 93373961. Je bereikt ons via <a class="link" href="mailto:{MAIL}">{MAIL}</a> of {TEL}.</p>
<h2>Welke gegevens krijgen we?</h2><p>Alleen wat je zelf invult:</p>{vink(['Proeflesaanvraag: voor- en achternaam, telefoonnummer, e-mailadres, gewenste rijopleiding, rijervaring, gewenst pakket, voorkeur voor contact en je opmerkingen','Contactformulier: naam, e-mailadres, telefoonnummer als je dat invult, en je bericht'])}<p>Stuur via het formulier geen gevoelige gegevens mee, zoals medische informatie of je burgerservicenummer.</p>
<h2>Waarom gebruiken we ze?</h2><p>Om contact met je op te nemen, je vraag te beantwoorden en op jouw verzoek een proefles of rijopleiding voor te bereiden. We gebruiken ze niet voor reclame en verkopen ze niet.</p>
<h2>Wie verwerkt ze nog meer?</h2>{vink(['FormSubmit (formsubmit.co) stuurt een ingevuld formulier per e-mail naar ons door en bewaart inzendingen volgens de dienst 30 dagen','WhatsApp, als je ervoor kiest je aanvraag via WhatsApp te versturen','GitHub, waar deze website staat, verwerkt technische gegevens zoals je IP-adres om de pagina te tonen'])}<p>Deze diensten kunnen gegevens buiten de Europese Unie verwerken.</p>
<h2>Hoe lang bewaren we ze?</h2><p>Niet langer dan nodig is om je aanvraag af te handelen. Word je leerling, dan bewaren we je gegevens zolang dat nodig is voor je rijopleiding en onze wettelijke plichten.</p>
<h2>Welke rechten heb je?</h2><p>Je mag je gegevens inzien, laten verbeteren of laten verwijderen, en bezwaar maken tegen het gebruik. Mail ons daarvoor. Ben je het niet eens met hoe we met je gegevens omgaan, dan kun je een klacht indienen bij de Autoriteit Persoonsgegevens.</p>'''))
pg['cookiebeleid.html']=('Cookiebeleid | RIVO Rijschool','Deze website plaatst geen cookies en volgt je niet.',kop('Cookiebeleid','Deze website plaatst geen cookies.')+J('<p>We gebruiken geen statistieken, advertenties of andere diensten die je volgen. Daarom zie je hier ook geen cookiemelding: er is niets om toestemming voor te vragen.</p><h2>Links naar andere diensten</h2><p>Klik je op WhatsApp, dan verlaat je onze website en gelden de voorwaarden en cookies van WhatsApp.</p><h2>Als dit verandert</h2><p>Gaan we later cookies gebruiken die niet noodzakelijk zijn, dan vragen we eerst je toestemming en passen we deze pagina aan.</p>'))
pg['404.html']=('Pagina niet gevonden | RIVO Rijschool','Deze pagina bestaat niet.',kop('Deze pagina bestaat niet','Misschien is de link veranderd. Vanaf de homepage vind je alles terug.','<div class="kn"><a class="k" href="index.html">Naar de homepage</a><a class="k lijn" href="contact.html">Neem contact op</a></div>'))

BED={'@context':'https://schema.org','@type':'LocalBusiness','name':'RIVO Rijschool','description':'Rijschool voor automaat- en schakelrijlessen','url':BASIS,'telephone':'+31618683560','email':MAIL,'foundingDate':'2024','slogan':'Rijden is vertrouwen opbouwen.','logo':BASIS+'assets/icoon.png','image':BASIS+'assets/deel.png','areaServed':[{'@type':'City','name':s} for s in STAD],'priceRange':'€€'}
def pagina(f,t,d,b):
    url=BASIS+('' if f=='index.html' else f)
    act='werkgebied.html' if f.startswith('rijschool-') else f
    m=''.join(f'<a href="{h}"{" aria-current=page" if h==act else ""}>{e(n)}</a>' for h,n in MENU)
    ld=[BED] if f=='index.html' or f.startswith('rijschool-') or f=='contact.html' else []
    if f=='veelgestelde-vragen.html': ld=[{'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ]}]
    s=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)
    no='<meta name="robots" content="noindex">' if f in('404.html','algemene-voorwaarden.html') else ''
    li=lambda x:''.join(f'<li><a href="{h}">{e(n)}</a></li>' for h,n in x)
    b=b.replace('<p class="zacht lead"></p>','')
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{'<base href="/">' if f=='404.html' else ''}<title>{t}</title>
<meta name="description" content="{d}">{no}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="nl_NL"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASIS}assets/deel.png">
<meta name="theme-color" content="#142d4e">
<link rel="icon" href="{V('icoon.svg')}" type="image/svg+xml"><link rel="apple-touch-icon" href="assets/icoon.png">
<link rel="preload" href="assets/poppins-bold.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{V('stijl.css')}">{s}
</head>
<body>
<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="nav"><div class="w"><a class="logo" href="index.html" aria-label="RIVO Rijschool, naar home">{LOGO}</a><button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menu openen"><i></i><i></i><i></i></button><nav class="menu" id="menu" aria-label="Hoofdmenu">{m}{PR}</nav></div></header>
<main id="inhoud">
{b}
</main>
<footer><div class="w"><div class="vt"><div>{LOGO}<p style="margin-top:22px">Rijden is vertrouwen opbouwen.</p></div><div><h2>Navigatie</h2><ul>{li(MENU)}</ul></div><div><h2>Werkgebied</h2><ul>{li([(sl(s),s) for s in STAD])}</ul></div><div><h2>Contact</h2><ul>{li([(TL,TEL),('mailto:'+MAIL,MAIL),(WA,'WhatsApp')])}</ul><h2 style="margin-top:26px">Juridisch</h2><ul>{li([('algemene-voorwaarden.html','Algemene voorwaarden'),('privacyverklaring.html','Privacyverklaring'),('cookiebeleid.html','Cookiebeleid')])}</ul></div></div><div class="on"><span>RIVO Rijschool</span><span>KvK 93373961</span><span>Btw NL005018451B27</span></div></div></footer>
<a class="wa" href="{WA}">WhatsApp</a>
<div class="balk"><a href="{WA}">WhatsApp</a><a href="proefles.html">Proefles aanvragen</a></div>
<script src="{V('script.js')}"></script>
</body>
</html>
'''
os.makedirs('assets',exist_ok=True)
for x in os.listdir('_bron'):
    if x.endswith(('.woff','.css','.js','.png','.jpg')) or x=='icoon.svg': shutil.copy('_bron/'+x,'assets/'+x)
for f,(t,d,b) in pg.items(): open(f,'w').write(pagina(f,t,d,b))
vandaag=date.today().isoformat()
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASIS}{"" if f=="index.html" else f}</loc><lastmod>{vandaag}</lastmod></url>\n' for f in pg if f not in('404.html','algemene-voorwaarden.html'))+'</urlset>\n')
open('robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASIS}sitemap.xml\n')
print(len(pg),'paginas')
