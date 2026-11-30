// Sree Provision Stores — site script
{
  const WA = '918925306684';

  // mobile menu
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
    });
  }

  // footer year
  const yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();

  // quote form -> ready-to-send WhatsApp message
  const esc = s => s.replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  for (const form of document.querySelectorAll('form.quote')) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const v = n => (form.elements[n]?.value || '').trim();
      const out = form.querySelector('.out');
      if (!v('name') || !v('business') || !v('phone')) {
        out.className = 'out on';
        out.textContent = 'Please fill in your name, business name and phone number.';
        return;
      }
      const msg = `Hello Sree Provision, I'd like a quote.\nName: ${v('name')}\nBusiness: ${v('business')} (${v('type')})\nPhone: ${v('phone')}\nCity: ${v('city') || '-'}\nProducts needed: ${v('need') || '-'}`;
      const url = `https://wa.me/${WA}?text=${encodeURIComponent(msg)}`;
      out.className = 'out on';
      out.innerHTML = `<b>Your enquiry is ready.</b> Tap below to send it to us on WhatsApp.<br><a class="btn dark" style="margin-top:10px" href="${url}" target="_blank" rel="noopener">Send on WhatsApp</a><pre>${esc(msg)}</pre>`;
      window.open(url, '_blank', 'noopener');
    });
  }
}
