// Sree Provision Stores — site script
{
  const WA = '918925306684';
  const DRAFT_KEY = 'sp-quote-draft';
  const REQUIRED = ['name', 'business', 'phone'];
  const store = {
    get() { try { return JSON.parse(localStorage.getItem(DRAFT_KEY) || '{}'); } catch { return {}; } },
    set(v) { try { localStorage.setItem(DRAFT_KEY, JSON.stringify(v)); } catch {} },
    clear() { try { localStorage.removeItem(DRAFT_KEY); } catch {} },
  };

  // mobile menu
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    document.addEventListener('keydown', ev => {
      if (ev.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); }
    });
  }

  // footer year
  const yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();

  // quote form -> ready-to-send WhatsApp message, with saved draft
  const esc = s => s.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  for (const form of document.querySelectorAll('form.quote')) {
    const fields = [...form.elements].filter(el => el.name);
    const draft = store.get();
    for (const el of fields) if (draft[el.name] != null) el.value = draft[el.name];

    form.addEventListener('input', ev => {
      const d = {};
      for (const el of fields) d[el.name] = el.value;
      store.set(d);
      if (ev.target.value.trim()) ev.target.removeAttribute('aria-invalid');
    });

    form.addEventListener('submit', ev => {
      ev.preventDefault();
      const v = n => (form.elements[n]?.value || '').trim();
      const out = form.querySelector('.out');
      const missing = REQUIRED.filter(n => !v(n));
      for (const n of REQUIRED) form.elements[n].toggleAttribute('aria-invalid', missing.includes(n));
      if (missing.length) {
        out.className = 'out on err';
        out.textContent = 'Please fill in your name, business name and phone number.';
        form.elements[missing[0]].focus();
        return;
      }
      const msg = `Hello Sree Provision, I'd like a quote.\nName: ${v('name')}\nBusiness: ${v('business')} (${v('type')})\nPhone: ${v('phone')}\nCity: ${v('city') || '-'}\nProducts needed: ${v('need') || '-'}`;
      const url = `https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;
      out.className = 'out on';
      out.innerHTML = `<b>Your enquiry is ready.</b> Tap below to send it to us on WhatsApp.<br><a class="btn dark send-wa" style="margin-top:10px" href="${url}" target="_blank" rel="noopener">Send on WhatsApp</a><pre>${esc(msg)}</pre>`;
      store.clear();
      out.querySelector('.send-wa').focus();
    });
  }
}
