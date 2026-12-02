from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':360,'height':800}); errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 root=Path(__file__).resolve().parents[1]/'site'
 from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
 from functools import partial
 from threading import Thread
 server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(root)))
 Thread(target=server.serve_forever,daemon=True).start()
 url=f'http://127.0.0.1:{server.server_port}/workflow/index.html'
 def el(id):return page.get_by_test_id(id)
 def fresh():page.goto(url)
 def submit():el('amount').fill('100');el('submit').click();expect(el('status')).to_have_text('Pending')
 def checker():el('role').select_option('Checker')
 def reject():checker();el('reason').fill('Correct amount');el('reject').click();expect(el('status')).to_have_text('Rejected')
 fresh();submit();print('PASS TC-001')
 fresh();el('amount').fill('0');el('submit').click();expect(el('status')).to_have_text('Draft');assert not el('amount').evaluate('(e)=>e.validity.valid');print('PASS TC-002')
 fresh();submit();checker();el('approve').click();expect(el('status')).to_have_text('Approved');print('PASS TC-003')
 fresh();submit();checker();el('reject').click();expect(page.get_by_role('alert')).to_have_text('Enter a rejection reason');expect(el('status')).to_have_text('Pending');reject();print('PASS TC-004')
 fresh();submit();reject();el('role').select_option('Maker');el('amount').fill('125');el('submit').click();expect(el('status')).to_have_text('Pending');expect(page.locator('#history')).to_contain_text('125.00');print('PASS TC-005')
 fresh();expect(el('approve')).to_be_disabled();checker();expect(el('submit')).to_be_disabled();el('role').select_option('Maker');submit();expect(el('approve')).to_be_disabled();el('reset').click();expect(el('status')).to_have_text('Draft');expect(page.locator('#history li')).to_have_count(0);print('PASS TC-006')
 for w in [360,768,1440]:
  page.set_viewport_size({'width':w,'height':900});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'overflow {w}'
 for theme in ['light','mono','dark']:
  fresh();submit();page.select_option('#theme',theme);expect(el('status')).to_have_text('Pending');checker();el('approve').click();expect(el('status')).to_have_text('Approved')
  for w in [360,768,1440]:
   page.set_viewport_size({'width':w,'height':900});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(theme,w)
  page.reload();assert page.locator('html').get_attribute('data-theme')==theme
  print('PASS workflow theme '+theme)
 assert not errors,errors;print('PASS responsive overflow at 360/768/1440; no uncaught page errors');b.close()
