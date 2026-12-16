import json, pathlib
from playwright.sync_api import sync_playwright

EXE = "/workspace/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell"
HTML = pathlib.Path("/workspace/work/web-dashboard/index.html").as_uri()

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=EXE, args=["--no-sandbox", "--font-render-hinting=none"])
    for name, w, h, full in [("desk", 1280, 900, True), ("mob", 390, 844, True)]:
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        errs = []
        pg.on("console", lambda m: errs.append(m.type + ":" + m.text) if m.type in ("error",) else None)
        pg.on("pageerror", lambda e: errs.append("pageerror:" + str(e)))
        pg.goto(HTML, wait_until="load")
        pg.wait_for_timeout(900)
        info = pg.evaluate("""() => {
          const de = document.documentElement;
          const out = {sw: de.scrollWidth, cw: de.clientWidth, sh: de.scrollHeight, chips: document.querySelectorAll('.top-right .chip').length};
          out.overflow = [];
          document.querySelectorAll('.wrap *').forEach(el=>{
            const r = el.getBoundingClientRect();
            if (r.right > de.clientWidth + 2 && el.offsetParent) {
              out.overflow.push({cls: (el.className||el.tagName).toString().slice(0,50), right: Math.round(r.right)});
            }
          });
          out.overflow = out.overflow.slice(0, 8);
          out.chg = Array.from(document.querySelectorAll('.chgrow')).map(r=>r.innerText.replace(/\\s+/g,' ').slice(0,120));
          out.del = document.querySelectorAll('del').length;
          out.ins = document.querySelectorAll('ins').length;
          out.sections = Array.from(document.querySelectorAll('section h2')).map(h=>h.innerText);
          return out;
        }""")
        print(name, json.dumps(info, ensure_ascii=False)[:2000])
        print(name, "errors:", errs[:6])
        pg.screenshot(path=f"/workspace/work/web-dashboard/shot_{name}.png", full_page=full)
        pg.close()
    b.close()
