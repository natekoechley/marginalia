from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w,h in [(1440,900),(390,844)]:
  page=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce')
  errors=[]
  page.on('pageerror',lambda e: errors.append(str(e)))
  page.goto('http://127.0.0.1:3011/',wait_until='networkidle')
  page.screenshot(path=f'/tmp/marginalia-{w}.png',full_page=True)
  page.locator('.creature-choice').first.click()
  assert page.locator('.agent').count()==1
  page.locator('.word').filter(has_text='beginning').first.click()
  assert 'beginning' in page.locator('#trail').inner_text()
  page.click('#share')
  assert '#trail=' in page.locator('#link').input_value()
  page.click('#close')
  page.click('#paste')
  page.fill('#user-text','A quiet bird watches the river. A friend listens to the water.')
  page.click('#load')
  assert 'Your words' in page.locator('#title').inner_text()
  page.locator('.creature-choice').nth(1).click()
  page.locator('.word').filter(has_text='bird').first.click()
  assert 'bird' in page.locator('#trail').inner_text()
  page.click('#next')
  assert 'paying attention' in page.locator('#title').inner_text()
  assert not errors,errors
  print(w,'passed',page.evaluate('document.documentElement.scrollWidth'))
  page.close()
 b.close()
