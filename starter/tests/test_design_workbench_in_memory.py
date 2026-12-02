from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
site=ROOT/'site'
html=(site/'design-workbench.html').read_text()
tokens=(site/'design/assets/tokens.css').read_text()
design=(site/'design/assets/design.css').read_text().replace('@import url("./tokens.css");',tokens)
html=html.replace('<link rel="stylesheet" href="design/assets/design.css">',f'<style>{design}</style>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('chromium') or None,args=['--no-sandbox'])
    page=b.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(html)
    for theme,label in [('light','Light'),('mono','Black & White'),('dark','Dark')]:
        page.get_by_role('button',name=label).click()
        assert page.locator('html').get_attribute('data-theme')==theme
        for width in [360,768,1440]:
            page.set_viewport_size({'width':width,'height':900})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(theme,width)
        page.locator('#surface').select_option(label='Investor portal'); assert 'Investor portal' in page.locator('#surfaceNote').inner_text()
        page.locator('#craft').fill('9'); page.locator('#density').fill('8'); page.locator('#motion').fill('3')
        assert 'Craft 9/10' in page.locator('#knobNote').inner_text()
        page.get_by_role('button',name='Reset controls').click()
        assert page.locator('#craft').input_value()=='7'
        page.get_by_role('button',name='Show my items').click(); assert page.locator('#rows tr:visible').count()==1
        page.get_by_role('button',name='Show all items').click(); assert page.locator('#rows tr:visible').count()==3
        page.locator('[data-review="OBS-1042"]').click()
        assert 'OBS-1042 selected' in page.locator('#selection').inner_text()
    assert not errors,errors
    print('Design workbench in-memory: 3 themes × 3 widths, knobs, reset, interactions and no JS errors PASS')
    b.close()
