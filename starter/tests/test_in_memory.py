"""Run real DOM interactions with inlined local assets; no URL navigation or storage claims."""
from pathlib import Path
import os, re, shutil
from playwright.sync_api import sync_playwright, expect
site=Path(__file__).resolve().parents[1]/'site'
def inline(path):
 h=path.read_text()
 def css_text(css_path, seen=None):
  seen=set() if seen is None else seen
  css_path=css_path.resolve()
  if css_path in seen:return ''
  seen.add(css_path)
  css=css_path.read_text()
  css=re.sub(r'@import\s+url\([\"\']?([^\"\')]+)[\"\']?\);?',lambda m:css_text(css_path.parent/m[1],seen),css)
  return css
 h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+css_text(path.parent/m[1])+'</style>',h)
 h=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+ (path.parent/m[1]).read_text()+'</script>',h)
 return h
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium') or None,args=['--no-sandbox']);page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 def load(path):
  global page
  page.close();page=b.new_page();page.set_default_timeout(4000);page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(inline(site/path))
 def el(id):return page.locator('#'+id)
 def submit(v='100'):el('amount').fill(v);el('submit').click();expect(el('status')).to_have_text('Pending')
 def checker():el('role').select_option('Checker')
 for theme in ['light','mono','dark']:
  load('workflow/index.html');el('theme').select_option(theme);expect(el('approve')).to_be_disabled();el('amount').fill('0');el('submit').click();expect(el('status')).to_have_text('Draft');submit();expect(el('approve')).to_be_disabled();checker();expect(el('submit')).to_be_disabled();el('reject').click();expect(el('message')).to_have_text('Enter a rejection reason');expect(el('status')).to_have_text('Pending');el('reason').fill('Correct amount');el('reject').click();expect(el('status')).to_have_text('Rejected');el('role').select_option('Maker');submit('125');expect(el('history')).to_contain_text('125.00');checker();el('approve').click();expect(el('status')).to_have_text('Approved');el('reset').click();expect(el('status')).to_have_text('Draft');expect(el('history').locator('li')).to_have_count(0)
  for w in [360,768,1440]:page.set_viewport_size({'width':w,'height':900});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),('workflow',theme,w)
  print('PASS TC-001–006 and TC-008 responsive workflow: '+theme)
  load('design/index.html');el('theme').select_option(theme);el('reset').click();page.click('button[type=submit]');assert el('desc-error').inner_text();el('description').fill('Theme test');el('amount').fill('100.25');page.click('button[type=submit]');expect(el('total')).to_have_text('4');el('search').fill('Theme test');expect(el('rows').locator('tr')).to_have_count(1);page.get_by_role('button',name='Review REQ-1045').click();el('cancel').click();expect(el('review')).not_to_be_visible();page.get_by_role('button',name='Review REQ-1045').click();el('approve').click();expect(el('rows')).to_contain_text('Approved');el('search').fill('1042');page.get_by_role('button',name='Review REQ-1042').click();el('reject').click();expect(el('rows')).to_contain_text('Rejected');el('search').fill('no match');expect(el('empty')).to_be_visible();el('search').fill('');el('filter').select_option('Rejected');expect(el('rows').locator('tr')).to_have_count(1);el('theme').select_option('mono' if theme!='mono' else 'dark');expect(el('total')).to_have_text('4');el('theme').select_option(theme)
  for w in [360,768,1440]:page.set_viewport_size({'width':w,'height':900});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),('design',theme,w)
  print('PASS TC-007 and TC-008 responsive design/state: '+theme)
 load('index.html')
 for mode,title in [('client','Business walkthrough'),('developer','Implementation walkthrough'),('tester','Test walkthrough'),('training','Guided practice'),('manager','Scope and release review')]:el('mode').select_option(mode);expect(el('mode-title')).to_have_text(title);expect(el('steps').locator('li')).to_have_count(3)
 for theme in ['light','mono','dark']:
  el('theme').select_option(theme);expect(page.locator('html')).to_have_attribute('data-theme',theme)
  for w in [360,768,1440]:page.set_viewport_size({'width':w,'height':900});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),('hub',theme,w)
 assert (site/page.get_by_role('link',name='Open workflow').get_attribute('href')).is_file();assert (site/page.get_by_role('link',name='Open design lab').get_attribute('href')).is_file();assert (site/page.get_by_role('link',name='Open design system preview').get_attribute('href')).is_file()
 load('design-system-preview.html')
 for theme in ['light','mono','dark']:
  el('theme').select_option(theme)
  assert page.evaluate('getComputedStyle(document.documentElement).getPropertyValue("--canvas").trim()')
  assert page.evaluate('getComputedStyle(document.documentElement).getPropertyValue("--accent").trim()')
  for w in [360,768,1440]:page.set_viewport_size({'width':w,'height':900});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),('design-system-preview',theme,w)
 print('PASS design system preview: semantic tokens resolve in all three themes and three widths')
 assert not errors,errors;print('PASS TC-009 five audience modes; local href targets exist; no page errors. Real navigation and localStorage persistence NOT RUN.');b.close()
