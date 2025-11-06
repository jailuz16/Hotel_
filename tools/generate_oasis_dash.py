from pathlib import Path
imgs = sorted(Path('outputs').glob('oasis_dash_*.png'))
for i,img in enumerate(imgs, start=1):
    html = f"""<html><head><meta charset='utf-8'><title>Oasis Dashboard {i}</title></head><body>
    <h1>Oasis Dashboard {i}</h1>
    <img src='{img.as_posix()}' style='max-width:100%'/>
    </body></html>"""
    Path('outputs').joinpath(f'oasis_dash_{i}.html').write_text(html, encoding='utf8')
    print('wrote', i)
