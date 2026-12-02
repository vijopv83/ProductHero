from pathlib import Path
import shutil
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
site=Path(__file__).resolve().parents[1]/'site'/'design'
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(site)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/' 
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('chromium') or None,args=['--no-sandbox'])
    page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(url)
    for theme in ['light','mono','dark']:
        page.select_option('#theme',theme)
        assert page.locator('html').get_attribute('data-theme')==theme
        for width in [360,768,1440]:
            page.set_viewport_size({'width':width,'height':900})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(theme,width)
        page.click('#reset');page.click('button[type=submit]');assert page.locator('#desc-error').inner_text()
        page.fill('#description','Theme test');page.fill('#amount','100.25');page.click('button[type=submit]');assert page.locator('#total').inner_text()=='4'
        page.fill('#search','Theme test');assert page.locator('#rows tr').count()==1
        page.get_by_role('button',name='Review REQ-1045').click();page.click('#cancel');assert not page.locator('#review').is_visible()
        page.get_by_role('button',name='Review REQ-1045').click();page.click('#approve');assert 'Approved' in page.locator('#rows').inner_text()
        page.fill('#search','1042');page.get_by_role('button',name='Review REQ-1042').click();page.click('#reject');assert 'Rejected' in page.locator('#rows').inner_text()
        page.fill('#search','no match');assert page.locator('#empty').is_visible()
        page.fill('#search','');page.select_option('#theme','mono' if theme!='mono' else 'dark');assert page.locator('#total').inner_text()=='4'
        print(theme+': 3 viewport checks + form, search, dialog, approval, rejection, empty state, theme state preservation PASS')
    page.select_option('#theme','dark');page.reload();assert page.locator('html').get_attribute('data-theme')=='dark';assert not errors,errors
    print('Theme persistence and no uncaught JavaScript errors PASS');b.close()
