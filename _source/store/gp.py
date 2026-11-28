from playwright.sync_api import sync_playwright
import json
out={}
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=True)
    for tag,id in [('parent','jp.smartbooks.kodomamo.parentapp'),('kids','jp.smartbooks.kodomamo')]:
        pg=b.new_page(viewport={'width':1400,'height':1000})
        pg.goto(f"https://play.google.com/store/apps/details?hl=ja&id={id}",wait_until="networkidle")
        pg.wait_for_timeout(2500)
        r=pg.evaluate("""()=>[...document.querySelectorAll('img')].map(i=>[i.src||i.dataset.src,i.alt,i.naturalWidth,i.naturalHeight]).filter(x=>x[0]&&/スクリーン|screenshot/i.test(x[1]))""")
        out[tag]=r; print(tag,len(r),pg.title())
        for x in r: print(x)
        pg.close()
    b.close()
json.dump(out,open('gp.json','w'),ensure_ascii=False)
