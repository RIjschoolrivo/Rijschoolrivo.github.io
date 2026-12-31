// Teksten in het Nederlands of, op de pagina's in en/, in het Engels
const EN = document.documentElement.lang === 'en', T = (nl, en) => EN ? en : nl;
// Mobiel menu
{
  const b = document.querySelector('.burger'), m = document.querySelector('.menu');
  const zet = o => { b.setAttribute('aria-expanded', o); b.setAttribute('aria-label', o ? T('Menu sluiten', 'Close menu') : T('Menu openen', 'Open menu')); m.classList.toggle('open', o); };
  b.addEventListener('click', () => zet(b.getAttribute('aria-expanded') !== 'true'));
  addEventListener('keydown', e => { if (e.key === 'Escape' && m.classList.contains('open')) { zet(false); b.focus(); } });
}
// Pakketkiezer: alleen de kaart van het gekozen pakket tonen
document.querySelectorAll('.kies').forEach(k => {
  const kaarten = k.querySelectorAll('.keus');
  const toon = () => { const v = k.querySelector('input:checked').value; kaarten.forEach(c => { c.hidden = c.dataset.uren !== v; }); };
  k.addEventListener('change', () => { toon(); kaarten.forEach(c => c.classList.toggle('nieuw', !c.hidden)); });
  addEventListener('pageshow', toon); toon(); // na 'terug' zet de browser de vorige keuze zelf weer neer
});
// Homepage: de vaste telefoonbalk komt pas als de knop bovenaan uit beeld is
{
  const balk = document.querySelector('.balk'), knop = document.querySelector('.hero .kn .k');
  if (balk && knop && 'IntersectionObserver' in window) new IntersectionObserver(([x]) => balk.classList.toggle('weg', x.isIntersecting)).observe(knop);
}
// Formulieren: controleren, dan versturen per e-mail (eigen Google-script) of WhatsApp
{
  const MAIL = 'https://script.google.com/macros/s/AKfycbwEzMCjqXBWStXRgg9agN919gIR9RGS_AV39vjG03k0ulEedgnnr3K-30N3n3RWwl81/exec', WA = 'https://wa.me/31618683560?text=';
  document.querySelectorAll('form[data-soort]').forEach(f => {
    const meld = f.querySelector('.meld'), knop = f.querySelector('[type=submit]'), tekst = knop.textContent;
    const TEKST = {
      proefles: { groet: T('Hallo RIVO, ik wil graag een proefles aanvragen.', 'Hello RIVO, I would like to request a trial lesson.'), onderwerp: 'Proeflesaanvraag van ', klaar: T('Je aanvraag is verstuurd.', 'Your request has been sent.') },
      begeleiding: { groet: T('Hallo RIVO, ik wil graag mijn situatie bespreken.', 'Hello RIVO, I would like to discuss my situation.'), onderwerp: 'Aanvraag begeleiding van ', klaar: T('Je aanvraag is verstuurd.', 'Your request has been sent.') },
      contact: { groet: T('Hallo RIVO, ik heb een vraag.', 'Hello RIVO, I have a question.'), onderwerp: 'Vraag van ', klaar: T('Je bericht is verstuurd.', 'Your message has been sent.') },
    }[f.dataset.soort];
    let bezig = false;
    f.noValidate = true;
    // wie via 'Pakket aanvragen' komt (proefles.html?pakket=30) ziet zijn keuze staan en stuurt die mee
    const q = new URLSearchParams(location.search);
    const keus = f.pakket?.dataset.pakketten.split('|').map(x => x.split('=')).find(x => x[0] === q.get('pakket'));
    if (keus) { f.pakket.value = keus[1]; const g = f.querySelector('.gekozen'); g.textContent = T('Je vraagt dit pakket aan: ', 'You are requesting this package: ') + keus[1] + '.'; g.hidden = false; }
    if (q.get('les')) f.querySelectorAll('[name=rijopleiding]').forEach(r => r.checked = r.value.toLowerCase() === q.get('les'));
    if (q.get('begeleiding')) f.querySelectorAll('[name=begeleiding]').forEach(r => r.checked = r.value.toLowerCase() === q.get('begeleiding').toLowerCase());
    const fouttekst = e => {
      if (e.validity.valueMissing) return e.dataset.leeg || T('Vul dit veld in.', 'Fill in this field.');
      if (e.type === 'email' && !/^\S+@\S+\.\S{2,}$/.test(e.value)) return T('Vul een geldig e-mailadres in, zoals naam@voorbeeld.nl.', 'Enter a valid email address, such as name@example.com.');
      if (e.type === 'tel' && e.value.trim() && !/^(\+|00)?\d{10,14}$/.test(e.value.replace(/[\s\-().]/g, ''))) return T('Vul een geldig telefoonnummer in, zoals 06 12345678.', 'Enter a valid phone number, such as 06 12345678.');
      if (e.required && !e.value.trim()) return e.dataset.leeg || T('Vul dit veld in.', 'Fill in this field.');
      return '';
    };
    const controleer = e => {
      const vak = document.getElementById('f-' + e.name), t = fouttekst(e);
      if (vak) vak.textContent = t;
      e.setAttribute('aria-invalid', !!t);
      if (stappen.length && e.matches('input:not([type=radio],[type=checkbox])')) e.parentElement.classList.toggle('goed', !t && !!e.value.trim());
      return !t;
    };
    // proefles: twee stappen
    const stappen = [...f.querySelectorAll('.fstap')];
    const toonStap = n => {
      stappen.forEach((s, i) => { s.hidden = i !== n; });
      f.querySelectorAll('.voortgang li').forEach((l, i) => { l.className = i === n ? 'nu' : i < n ? 'af' : ''; i === n ? l.setAttribute('aria-current', 'step') : l.removeAttribute('aria-current'); });
    };
    const velden = () => [...f.elements].filter(e => e.name && !e.name.startsWith('_') && e.type !== 'radio').concat([...f.querySelectorAll('[type=radio]')].filter((r, i, a) => a.findIndex(x => x.name === r.name) === i));
    const naarFout = s => { if (!s[0]) return; const e = s.sort((a, b) => a.compareDocumentPosition(b) & 4 ? -1 : 1)[0], i = stappen.findIndex(x => x.contains(e)); if (i > -1) toonStap(i); e.focus(); };
    const alles = () => { const slecht = velden().filter(e => !controleer(e)); naarFout(slecht); return !slecht.length; };
    const verder = () => { const slecht = velden().filter(e => stappen[0].contains(e) && !controleer(e)); naarFout(slecht); if (slecht.length) return; toonStap(1); f.scrollIntoView(); stappen[1].querySelector('input').focus({ preventScroll: true }); };
    f.querySelector('[data-verder]')?.addEventListener('click', verder);
    f.querySelector('[data-terug]')?.addEventListener('click', () => { toonStap(0); f.scrollIntoView(); });
    // tijdens een muisklik of tik de foutmeldingen pas na de klik bijwerken: anders verspringt de pagina en mist de klik zijn doel
    let ingedrukt = false; const wacht = new Set();
    const bijwerken = () => { ingedrukt = false; wacht.forEach(controleer); wacht.clear(); };
    addEventListener('mousedown', () => { ingedrukt = true; }, true);
    for (const s of ['mouseup', 'dragend', 'blur']) addEventListener(s, e => { if (s !== 'blur' || e.target === window) setTimeout(bijwerken); }, true);
    f.addEventListener('change', e => {
      if (!e.target.name || e.target.name.startsWith('_')) return;
      const v = e.target.type === 'radio' ? f.querySelector(`[name=${e.target.name}]`) : e.target;
      if (ingedrukt) wacht.add(v); else controleer(v);
    });
    const gegevens = () => { const d = {}; for (const [k, v] of new FormData(f)) if (!k.startsWith('_') && k !== 'akkoord' && String(v).trim()) d[k[0].toUpperCase() + k.slice(1)] = String(v).trim(); return d; };
    // WhatsApp-bericht van een Engelse klant: ook de vaste woorden in het Engels
    const WOORD = { Pakket: 'Package', Rijopleiding: 'Course', Rijervaring: 'Experience', Opmerking: 'Comments', Voornaam: 'First name', Achternaam: 'Last name', Naam: 'Name', Telefoon: 'Phone', Contact: 'Contact by', Gevonden: 'Found via', Begeleiding: 'Help with', Bericht: 'Message', Automaat: 'Automatic', Schakel: 'Manual', 'Adviseer mij': 'Advise me', Ervaring: 'Experienced', Rijangst: 'Driving anxiety', Faalangst: 'Fear of failure', Allebei: 'Both', 'Via iemand die ik ken': 'Someone I know', 'Poster of flyer': 'Poster or flyer', Anders: 'Other' };
    const engels = t => EN && Object.hasOwn(WOORD, t) ? WOORD[t] : t;
    const fout = t => { meld.textContent = t; meld.hidden = false; meld.focus(); };

    f.querySelector('[data-wa]')?.addEventListener('click', e => {
      e.preventDefault(); meld.hidden = true;
      if (!alles()) return;
      const t = TEKST.groet + '\n\n' + Object.entries(gegevens()).map(([k, v]) => engels(k) + ': ' + engels(v)).join('\n');
      location.href = WA + encodeURIComponent(t);
    });

    f.addEventListener('submit', async e => {
      e.preventDefault(); meld.hidden = true;
      if (stappen[0] && !stappen[0].hidden) return verder(); // Enter in stap 1
      if (bezig || !alles()) return;
      if (f._honey.value) return;
      bezig = true; knop.disabled = true; knop.textContent = T('Bezig met versturen…', 'Sending…');
      const stop = new AbortController(), klok = setTimeout(() => stop.abort(), 20000);
      try {
        const d = gegevens();
        const r = await fetch(MAIL, { method: 'POST', signal: stop.signal, // zonder eigen headers: Google Apps Script staat die niet toe
          body: JSON.stringify({ ...d, ...(EN && { Taal: 'Engelse website' }), _subject: TEKST.onderwerp + (d.Voornaam || d.Naam) + (EN ? ' (Engelse website)' : '') }) });
        const a = await r.json();
        if (!r.ok || String(a.success) !== 'true') throw new Error(a.message || r.status);
        const ok = document.createElement('div');
        ok.className = 'ok'; ok.tabIndex = -1; ok.setAttribute('role', 'status');
        const h = document.createElement('h2'), p = document.createElement('p');
        h.textContent = T('Bedankt, ', 'Thank you, ') + (d.Voornaam || d.Naam) + '!';
        p.textContent = TEKST.klaar + T(' We nemen contact met je op. Heb je haast? Bel of app dan 06 18 68 35 60.', ' We will contact you. In a hurry? Call or WhatsApp 06 18 68 35 60.');
        p.style.marginTop = '12px'; ok.append(h, p);
        if (stappen.length) {
          const rond = document.createElement('i'), k = document.createElement('h3'), l = document.createElement('ol');
          rond.className = 'rond'; ok.classList.add('af'); ok.prepend(rond); k.textContent = T('Zo gaat het verder', 'What happens next');
          for (const x of [T('We nemen contact met je op via ', 'We will contact you by ') + ({ Telefoon: T('telefoon', 'phone'), 'E-mail': T('e-mail', 'email') }[d.Contact] || d.Contact) + '.', T('We bespreken je ervaring en je wensen.', 'We discuss your experience and your wishes.'), T('We plannen samen je proefles.', 'We plan your trial lesson together.')]) l.append(Object.assign(document.createElement('li'), { textContent: x }));
          ok.append(k, l);
        }
        f.replaceWith(ok); ok.focus({ preventScroll: true }); ok.scrollIntoView();
      } catch (x) {
        fout(T('Versturen is niet gelukt. Je gegevens staan er nog. Probeer het opnieuw, kies "Verstuur via WhatsApp" of bel 06 18 68 35 60.', 'Sending failed. Your details are still here. Try again, choose "Send via WhatsApp" or call 06 18 68 35 60.'));
        bezig = false; knop.disabled = false; knop.textContent = tekst;
      } finally { clearTimeout(klok); }
    });
  });
}
// Knop NL | EN: het gekozen pakket en de plek op de pagina blijven bewaard
document.querySelectorAll('.taal a').forEach(a => a.addEventListener('click', () => { if (!a.hasAttribute('aria-current') && !/en\/$/.test(a.getAttribute('href'))) a.href = a.href.split(/[?#]/)[0] + location.search + location.hash; }));
// Lesplan: voorbeeldkaart van een verzonnen leerling
document.querySelectorAll('.kaartje').forEach(k => {
  const WOORD = { O: T('Onvoldoende', 'Insufficient'), M: T('Matig', 'Moderate'), V: T('Voldoende', 'Sufficient'), G: T('Goed', 'Good'), N: T('Nog niet gestart', 'Not started yet') };
  const zet = (li, x) => { const b = li.querySelector('.b'); b.className = 'b ' + x; b.textContent = x === 'N' ? '' : x; li.querySelector('.sr').textContent = WOORD[x] + ' '; };
  const letter = t => t < 0 ? 'N' : t < 3 ? 'O' : t < 8 ? 'M' : t < 15 ? 'V' : 'G', goed = o => o.x === 'V' || o.x === 'G';
  const teken = () => {
    const les = +k.querySelector('[name=les]:checked').value, automaat = k.querySelector('[name=auto]:checked').value === 'a', alles = [];
    k.querySelectorAll('.fase').forEach(f => {
      const deel = [];
      f.querySelectorAll('li').forEach(li => {
        li.hidden = automaat && 'schakel' in li.dataset; // koppelen en schakelen horen niet bij automaat
        if (li.hidden) return;
        const x = letter(les - li.dataset.start); zet(li, x); li.classList.toggle('niet', x === 'N'); deel.push({ n: li.firstElementChild.textContent, x });
      });
      const g = deel.filter(goed).length;
      f.querySelector('.meter i').style.width = g / deel.length * 100 + '%';
      f.querySelector('.tel').textContent = T(`${g} van ${deel.length} voldoende of goed`, `${g} of ${deel.length} sufficient or good`);
      alles.push(...deel);
    });
    const g = alles.filter(goed).length, n = alles.filter(o => o.x !== 'N').length, st = document.createElement('strong');
    st.textContent = T(`${g || n} van de ${alles.length}`, `${g || n} of ${alles.length}`);
    k.querySelector('.stand').replaceChildren(st, ' ' + (!g ? T('onderdelen gestart. We beginnen rustig bij de basis.', 'skills started. We start calmly with the basics.') : T('onderdelen voldoende of goed. ', 'skills sufficient or good. ') + (g === alles.length ? T('We bespreken samen of Sara klaar is voor het praktijkexamen.', 'Together we discuss whether Sara is ready for the practical exam.') : T('De rest oefenen we verder.', 'We keep practising the rest.'))));
    const zwak = ['O', 'M'].flatMap(x => alles.filter(o => o.x === x)).slice(0, 3).map(o => o.n);
    k.querySelector('.volg ul').replaceChildren(...(zwak.length ? zwak : [T('Een examenroute rijden', 'Driving an exam route'), T('Laatste vragen bespreken', 'Discussing final questions')]).map(t => Object.assign(document.createElement('li'), { textContent: t })));
    k.querySelectorAll('.oe li').forEach(li => zet(li, les >= +li.dataset.les ? li.dataset.letter : 'N'));
  };
  k.addEventListener('change', teken); addEventListener('pageshow', teken); teken();
  const fasen = k.querySelectorAll('.fase'), knoppen = k.querySelectorAll('.fasekeus button');
  knoppen.forEach((b, i) => b.addEventListener('click', () => { knoppen.forEach((x, j) => x.setAttribute('aria-pressed', i === j)); fasen.forEach((x, j) => x.classList.toggle('aan', i === j)); }));
});
