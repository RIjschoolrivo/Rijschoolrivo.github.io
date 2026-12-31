// Mobiel menu
{
  const b = document.querySelector('.burger'), m = document.querySelector('.menu');
  const zet = o => { b.setAttribute('aria-expanded', o); b.setAttribute('aria-label', o ? 'Menu sluiten' : 'Menu openen'); m.classList.toggle('open', o); };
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
      proefles: { groet: 'Hallo RIVO, ik wil graag een proefles aanvragen.', onderwerp: 'Proeflesaanvraag van ', klaar: 'Je aanvraag is verstuurd.' },
      begeleiding: { groet: 'Hallo RIVO, ik wil graag mijn situatie bespreken.', onderwerp: 'Aanvraag begeleiding van ', klaar: 'Je aanvraag is verstuurd.' },
      contact: { groet: 'Hallo RIVO, ik heb een vraag.', onderwerp: 'Vraag van ', klaar: 'Je bericht is verstuurd.' },
    }[f.dataset.soort];
    let bezig = false;
    f.noValidate = true;
    // wie via 'Pakket aanvragen' komt (proefles.html?pakket=30) ziet zijn keuze staan en stuurt die mee
    const q = new URLSearchParams(location.search);
    const keus = f.pakket?.dataset.pakketten.split('|').map(x => x.split('=')).find(x => x[0] === q.get('pakket'));
    if (keus) { f.pakket.value = keus[1]; const g = f.querySelector('.gekozen'); g.textContent = 'Je vraagt dit pakket aan: ' + keus[1] + '.'; g.hidden = false; }
    if (q.get('les')) f.querySelectorAll('[name=rijopleiding]').forEach(r => r.checked = r.value.toLowerCase() === q.get('les'));
    if (q.get('begeleiding')) f.querySelectorAll('[name=begeleiding]').forEach(r => r.checked = r.value.toLowerCase() === q.get('begeleiding').toLowerCase());
    const fouttekst = e => {
      if (e.validity.valueMissing) return e.dataset.leeg || 'Vul dit veld in.';
      if (e.type === 'email' && !/^\S+@\S+\.\S{2,}$/.test(e.value)) return 'Vul een geldig e-mailadres in, zoals naam@voorbeeld.nl.';
      if (e.type === 'tel' && e.value.trim() && !/^(\+|00)?\d{10,14}$/.test(e.value.replace(/[\s\-().]/g, ''))) return 'Vul een geldig telefoonnummer in, zoals 06 12345678.';
      if (e.required && !e.value.trim()) return e.dataset.leeg || 'Vul dit veld in.';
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
    const fout = t => { meld.textContent = t; meld.hidden = false; meld.focus(); };

    f.querySelector('[data-wa]')?.addEventListener('click', e => {
      e.preventDefault(); meld.hidden = true;
      if (!alles()) return;
      const t = TEKST.groet + '\n\n' + Object.entries(gegevens()).map(([k, v]) => k + ': ' + v).join('\n');
      location.href = WA + encodeURIComponent(t);
    });

    f.addEventListener('submit', async e => {
      e.preventDefault(); meld.hidden = true;
      if (stappen[0] && !stappen[0].hidden) return verder(); // Enter in stap 1
      if (bezig || !alles()) return;
      if (f._honey.value) return;
      bezig = true; knop.disabled = true; knop.textContent = 'Bezig met versturen…';
      const stop = new AbortController(), klok = setTimeout(() => stop.abort(), 20000);
      try {
        const d = gegevens();
        const r = await fetch(MAIL, { method: 'POST', signal: stop.signal, // zonder eigen headers: Google Apps Script staat die niet toe
          body: JSON.stringify({ ...d, _subject: TEKST.onderwerp + (d.Voornaam || d.Naam) }) });
        const a = await r.json();
        if (!r.ok || String(a.success) !== 'true') throw new Error(a.message || r.status);
        const ok = document.createElement('div');
        ok.className = 'ok'; ok.tabIndex = -1; ok.setAttribute('role', 'status');
        const h = document.createElement('h2'), p = document.createElement('p');
        h.textContent = 'Bedankt, ' + (d.Voornaam || d.Naam) + '!';
        p.textContent = TEKST.klaar + ' We nemen contact met je op. Heb je haast? Bel of app dan 06 18 68 35 60.';
        p.style.marginTop = '12px'; ok.append(h, p);
        if (stappen.length) {
          const rond = document.createElement('i'), k = document.createElement('h3'), l = document.createElement('ol');
          rond.className = 'rond'; ok.classList.add('af'); ok.prepend(rond); k.textContent = 'Zo gaat het verder';
          for (const x of ['We nemen contact met je op via ' + ({ Telefoon: 'telefoon', 'E-mail': 'e-mail' }[d.Contact] || d.Contact) + '.', 'We bespreken je ervaring en je wensen.', 'We plannen samen je proefles.']) l.append(Object.assign(document.createElement('li'), { textContent: x }));
          ok.append(k, l);
        }
        f.replaceWith(ok); ok.focus({ preventScroll: true }); ok.scrollIntoView();
      } catch (x) {
        fout('Versturen is niet gelukt. Je gegevens staan er nog. Probeer het opnieuw, kies "Verstuur via WhatsApp" of bel 06 18 68 35 60.');
        bezig = false; knop.disabled = false; knop.textContent = tekst;
      } finally { clearTimeout(klok); }
    });
  });
}
