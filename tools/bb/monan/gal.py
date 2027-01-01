import base64, io, json, os, sys
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__))
dec = lambda u: base64.b64decode(u.split(',')[1])
def start(p):
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1300, 'height': 900})
    pg.goto('http://127.0.0.1:8765/index.html')
    pg.wait_for_function("window.Blockbench && window.Formats && window.Formats.java_block && window.Preview && Preview.selected", timeout=60000)
    pg.add_script_tag(path=f'{H}/mc.js')
    return b, pg
def run(pg, name, **o):
    r = pg.evaluate('a => DOT1.build(a[0], a[1])', [name, o])
    pg.evaluate('() => Project.close(true)')
    return r
if __name__ == '__main__':
    with sync_playwright() as p:
        b, pg = start(p)
        names = sys.argv[1:] or pg.evaluate('DOT1.names')
        cols = 6
        sheet = Image.new('RGBA', (cols * 300, ((len(names) + cols - 1) // cols) * 290), (105, 108, 116, 255))
        dr = ImageDraw.Draw(sheet)
        for i, n in enumerate(names):
            r = run(pg, n, drip=False)
            s = Image.open(io.BytesIO(dec(r['shot']))).convert('RGBA'); c = s.crop(s.getbbox()); c.thumbnail((285, 265), Image.LANCZOS)
            x, y = i % cols * 300, i // cols * 290
            sheet.alpha_composite(c, (x + (300 - c.width) // 2, y + (270 - c.height) // 2)); dr.text((x + 6, y + 274), n, fill='white')
        b.close()
    sheet.convert('RGB').save(f'{H}/tat_ca.png')
    print('ok', len(names))
