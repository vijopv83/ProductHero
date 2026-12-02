from pathlib import Path
import shutil
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
site=Path(__file__).resolve().parents[1]/'site'
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(site)))
Thread(target=server.serve_forever,daemon=True).start()
try:
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=shutil.which('chromium') or None,args=['--no-sandbox'])
        page=b.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(f'http://127.0.0.1:{server.server_port}/design-workbench.html')
        for theme in ['light','mono','dark']:
            page.get_by_role('button',name=theme if theme!='mono' else 'Black & White').click()
            assert page.locator('html').get_attribute('data-theme')==theme
            for width in [360,768,1440]:
                page.set_viewport_size({'width':width,'height':900})
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(theme,width)
            page.locator('#craft').fill('9'); page.locator('#density').fill('8'); page.locator('#motion').fill('3')
            assert 'Craft 9/10' in page.locator('#knobNote').inner_text()
            page.get_by_role('button',name='Reset controls').click()
            assert page.locator('#craft').input_value()=='7'
            page.locator('#surface').select_option(label='Investor portal')
            assert 'Investor portal' in page.locator('#surfaceNote').inner_text()
            page.get_by_role('button',name='Show my items').click(); assert page.locator('#rows tr:visible').count()==1
            page.get_by_role('button',name='Show all items').click(); assert page.locator('#rows tr:visible').count()==3
            page.locator('[data-review="OBS-1042"]').click()
            assert 'OBS-1042 selected' in page.locator('#selection').inner_text()
        assert not errors,errors
        print('Design workbench: themes, responsive widths, design knobs, reset, filtering, selection and interactions PASS')
        b.close()
finally:
    server.shutdown(); server.server_close()
