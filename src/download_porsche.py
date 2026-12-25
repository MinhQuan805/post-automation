import urllib.request
from playwright.sync_api import sync_playwright

url = 'https://cdn.simpleicons.org/porsche/1C1917'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
svg = urllib.request.urlopen(req).read().decode('utf-8')

html = f"""<!DOCTYPE html>
<html>
<body style="margin:0;background:transparent;display:flex;justify-content:center;align-items:center;height:100vh;">
  <div style="width:800px;height:400px;display:flex;justify-content:center;align-items:center;">
    {svg}
  </div>
</body>
</html>"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 800, 'height': 400})
    page.set_content(html)
    page.screenshot(path='D:/Work/Marketing/Icon/porsche.png', omit_background=True)
    browser.close()

print('Rendered official Porsche logo via Playwright to D:/Work/Marketing/Icon/porsche.png!')
