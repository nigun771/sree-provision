"""Browser walk-through of tests/CHECKLIST.md at 390px and 1440px.

Run:  python3 tests/e2e.py   (builds nothing; run tools/build.py first)
Writes screenshots to tests/shots/ and exits non-zero if any check fails.
"""
import pathlib, subprocess, sys, time, urllib.parse, re
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
SHOTS = ROOT / "shots"; SHOTS.mkdir(exist_ok=True)
PORT = 8790
BASE = f"http://127.0.0.1:{PORT}"
PAGES = [("/", "Home"), ("/about/", "About us"), ("/who-we-serve/", "Who we serve"),
         ("/products/", "Our products"), ("/brands/", "Brands"), ("/contact/", "Contact")]
H1 = {"/": "supply partner", "/about/": "About us", "/who-we-serve/": "Who we serve",
      "/products/": "Our products", "/brands/": "Brands we distribute", "/contact/": "Contact us"}
WIDTHS = {"phone": (390, 844), "desktop": (1440, 900)}

results = []
def check(cid, width, ok, detail=""):
    results.append((cid, width, bool(ok), detail))

AUDIT_JS = """() => {
  const out = {overflowX: document.documentElement.scrollWidth - window.innerWidth, small: [], clipped: [], overlap: []};
  const vis = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const big = '.btn, nav a, .menu-btn, .wa, input, select, textarea, summary, .tile, .logo';
  for (const el of document.querySelectorAll('a, button, input, select, textarea, summary')) {
    if (!vis(el)) continue;
    const h = el.getBoundingClientRect().height;
    const min = el.matches(big) ? 44 : 24;
    if (h < min - 0.5) out.small.push((el.textContent || el.name || el.className).trim().slice(0, 40) + ' ' + Math.round(h) + 'px');
  }
  for (const el of document.querySelectorAll('h1,h2,h3,p,li,.btn,.badge,figcaption,label,summary,.nav a,.logo span')) {
    if (!vis(el)) continue;
    if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflowX !== 'auto') out.clipped.push(el.tagName + ': ' + el.textContent.trim().slice(0, 40));
  }
  const wa = document.querySelector('.wa');
  if (wa) { const w = wa.getBoundingClientRect();
    for (const b of document.querySelectorAll('.btn, input, select, textarea')) {
      if (!vis(b)) continue; const r = b.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) continue;
      if (!(r.right < w.left || r.left > w.right || r.bottom < w.top || r.top > w.bottom)) out.overlap.push((b.textContent || b.name).trim().slice(0, 40));
    } }
  return out;
}"""

def run():
    srv = subprocess.Popen([sys.executable, str(ROOT / "serve.py"), str(PORT)])
    time.sleep(1)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
            for wname, (w, h) in WIDTHS.items():
                ctx = browser.new_context(viewport={"width": w, "height": h})
                # outside hosts (fonts, Weebly photos, Google Maps) are unreachable from this sandbox
                ctx.route(re.compile(r"^https?://(?!127\.0\.0\.1).*"), lambda r: r.abort())
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))

                # C1 first screen
                page.goto(BASE + "/")
                h1 = page.locator("h1").first
                cta = page.locator(".hero .btn.pri").first
                check("C1", wname, h1.is_visible() and "supply partner" in h1.inner_text()
                      and cta.is_visible() and cta.bounding_box()["y"] + cta.bounding_box()["height"] <= h,
                      f"cta bottom={round(cta.bounding_box()['y'] + cta.bounding_box()['height'])} viewport={h}")
                page.screenshot(path=str(SHOTS / f"{wname}-home-first-screen.png"))

                # C2 navigation by clicking, C3 tel, C4 WhatsApp, C12 audit
                for path, label in PAGES:
                    page.goto(BASE + "/")
                    if wname == "phone":
                        page.click(".menu-btn")
                        opened = page.locator("#nav").is_visible() and page.get_attribute(".menu-btn", "aria-expanded") == "true"
                        page.locator("#nav a", has_text=label).first.click()
                    else:
                        opened = True
                        page.locator("#nav a", has_text=label).first.click()
                    page.wait_for_load_state("load")
                    cur = page.locator('#nav a[aria-current="page"]')
                    ok = (page.url.rstrip("/") == (BASE + path).rstrip("/") and H1[path].lower() in page.locator("h1").first.inner_text().lower()
                          and cur.count() == 1 and cur.inner_text() == label and opened)
                    check("C2", wname, ok, f"{label}: url={page.url} menu_opened={opened}")
                    if wname == "phone":
                        check("C2", wname, not page.locator("#nav").is_visible(), f"{label}: menu closed after navigation")
                    tel = page.locator('footer a[href="tel:+918925306684"]').count()
                    check("C3", wname, tel == 1, f"{label}: footer tel links={tel}")
                    wa = page.locator('a.wa[href="https://wa.me/918925306684"]')
                    check("C4", wname, wa.is_visible(), f"{label}: floating WhatsApp visible")
                    a = page.evaluate(AUDIT_JS)
                    check("C4", wname, not a["overlap"], f"{label}: WhatsApp button overlaps {a['overlap']}")
                    check("C12", wname, a["overflowX"] <= 0, f"{label}: sideways overflow {a['overflowX']}px")
                    check("C12", wname, not a["clipped"], f"{label}: clipped {a['clipped'][:4]}")
                    check("C12", wname, not a["small"], f"{label}: small targets {a['small'][:6]}")
                    slug = path.strip('/') or 'home'
                    page.screenshot(path=str(SHOTS / f"{wname}-{slug}.png"), full_page=True)

                # phone menu closes again on second tap
                if wname == "phone":
                    page.goto(BASE + "/")
                    page.click(".menu-btn"); page.click(".menu-btn")
                    check("C2", wname, not page.locator("#nav").is_visible(), "menu closes on second tap")

                check("C3", wname, page.goto(BASE + "/") and page.locator('.hero a[href="tel:+918925306684"]').is_visible(), "home call button")
                page.goto(BASE + "/contact/")
                check("C3", wname, page.locator('main a[href="tel:+918925306684"]').first.is_visible(), "contact call link")

                # C5 missing details
                page.goto(BASE + "/contact/")
                page.evaluate("localStorage.clear()"); page.reload()
                f = page.locator("form.quote")
                f.locator('[name="name"]').fill("Ravi")
                f.locator("button[type=submit]").click()
                out = f.locator(".out")
                check("C5", wname, out.is_visible() and "Please fill in" in out.inner_text() and f.locator(".send-wa").count() == 0, "error shown, no link")
                check("C5", wname, f.locator('[name="business"]').get_attribute("aria-invalid") is not None
                      and page.evaluate("document.activeElement.name") == "business"
                      and f.locator('[name="name"]').get_attribute("aria-invalid") is None, "first missing field flagged and focused")
                page.screenshot(path=str(SHOTS / f"{wname}-form-error.png"), full_page=False)

                # C7 draft survives refresh
                f.locator('[name="business"]').fill("Hotel Aruna")
                f.locator('[name="need"]').fill("Toor dal 50 kg")
                page.reload()
                f = page.locator("form.quote")
                check("C7", wname, f.locator('[name="name"]').input_value() == "Ravi" and f.locator('[name="business"]').input_value() == "Hotel Aruna"
                      and f.locator('[name="need"]').input_value() == "Toor dal 50 kg", "draft restored after refresh")

                # C6 valid submit
                f.locator('[name="phone"]').fill("98400 12345")
                f.locator('[name="city"]').fill("Chennai")
                f.locator('[name="type"]').select_option("Caterer")
                f.locator("button[type=submit]").click()
                link = f.locator(".send-wa")
                href = link.get_attribute("href") if link.count() else ""
                text = urllib.parse.unquote(href.split("text=", 1)[-1]) if href else ""
                want = ["Ravi", "Hotel Aruna", "Caterer", "98400 12345", "Chennai", "Toor dal 50 kg"]
                check("C6", wname, href.startswith("https://wa.me/918925306684?text=") and all(x in text for x in want), f"missing={[x for x in want if x not in text]}")
                page.screenshot(path=str(SHOTS / f"{wname}-form-success.png"), full_page=False)
                page.reload()
                check("C7", wname, page.locator('form.quote [name="name"]').input_value() == "", "draft cleared after successful submit")

                # home form also works
                page.goto(BASE + "/")
                hf = page.locator("form.quote")
                hf.locator("button[type=submit]").click()
                check("C5", wname, "Please fill in" in hf.locator(".out").inner_text(), "home form validates")

                # C8 products
                html = page.request.get(BASE + "/products/").text()
                figs = re.findall(r'<figure><img src="https://sreeprovisionstores\.weebly\.com/uploads/[^"]+\.jpg" alt="([^"]+)"', html)
                page.goto(BASE + "/products/")
                cats = page.locator(".cards .card").count()
                page.locator(".premium img").scroll_into_view_if_needed()
                try:
                    page.wait_for_function("document.querySelector('.premium img').naturalWidth > 0", timeout=5000); label_ok = True
                except Exception:
                    label_ok = False
                check("C8", wname, cats == 10 and len(figs) == 44 and all(figs) and label_ok, f"categories={cats} gallery={len(figs)} label={label_ok}")
                # C9 price list
                pl = page.locator('a[href^="https://wa.me/918925306684?text="]', has_text="price list")
                check("C9", wname, pl.count() == 1 and "price list" in urllib.parse.unquote(pl.get_attribute("href")), "price list link")
                # C10 contact
                page.goto(BASE + "/contact/")
                body = page.locator("main").inner_text()
                check("C10", wname, "50, 4th Cross Street, MKB Nagar, Vyasarpadi, Chennai" in body and "600039" in body
                      and page.locator("iframe.map").count() == 1 and page.locator('a[href*="google.com/maps"]', has_text="directions").is_visible(), "address, map, directions")
                # C11 404
                r = page.goto(BASE + "/no-such-page/")
                check("C11", wname, r.status == 404 and "Page not found" in page.locator("h1").inner_text() and page.locator('main a.btn[href="/"]').is_visible(), f"status={r.status}")
                page.screenshot(path=str(SHOTS / f"{wname}-404.png"))

                check("C12", wname, not errors, f"JS errors: {errors}")
                ctx.close()
            browser.close()
    finally:
        srv.terminate()

    fails = [r for r in results if not r[2]]
    by = {}
    for cid, w, ok, d in results: by.setdefault((cid, w), []).append(ok)
    for (cid, w), oks in sorted(by.items()):
        print(f"{cid:4} {w:8} {'PASS' if all(oks) else 'FAIL'} ({sum(oks)}/{len(oks)})")
    for cid, w, ok, d in fails: print("  FAIL", cid, w, d)
    print(f"{len(results) - len(fails)}/{len(results)} checks passed")
    sys.exit(1 if fails else 0)

run()
