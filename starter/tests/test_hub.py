from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import os,shutil
root=Path(__file__).resolve().parents[1]
# Serve beneath a repository path to test relative URLs.
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium') or None,args=['--no-sandbox']);page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(f'http://127.0.0.1:{server.server_port}/site/index.html')
 for mode,title in [('client','Business walkthrough'),('developer','Implementation walkthrough'),('tester','Test walkthrough'),('training','Guided practice'),('manager','Scope and release review')]:
  page.select_option('#mode',mode);expect(page.locator('#mode-title')).to_have_text(title);expect(page.locator('#steps li')).to_have_count(3)
 for theme in ['light','mono','dark']:
  page.select_option('#theme',theme);expect(page.locator('html')).to_have_attribute('data-theme',theme)
  for w in [360,768,1440]:
   page.set_viewport_size({'width':w,'height':900});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.get_by_role('link',name='Open workflow').click();expect(page.locator('#role')).to_be_visible();expect(page.locator('html')).to_have_attribute('data-theme','dark');page.get_by_role('link',name='Product walkthrough').click();page.get_by_role('link',name='Open design lab').click();expect(page.locator('#queue')).to_be_visible();expect(page.locator('html')).to_have_attribute('data-theme','dark');page.get_by_role('link',name='Product walkthrough').click();page.get_by_role('link',name='Open design system preview').click();expect(page.get_by_role('heading',name='Enterprise design system')).to_be_visible();assert page.evaluate('getComputedStyle(document.documentElement).getPropertyValue("--canvas").trim()');page.get_by_role('link',name='Product walkthrough').click();page.get_by_role('link',name='Open design workbench').click();expect(page.get_by_role('heading',name='Design workbench')).to_be_visible();assert not errors,errors
 print('PASS five walkthrough modes, three themes at three widths, nested navigation, design-system preview and shared theme preference');b.close()
