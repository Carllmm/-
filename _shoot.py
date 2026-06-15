from playwright.sync_api import sync_playwright
import os, time

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    os.makedirs('_shots', exist_ok=True)
    for path, name in [('/', 'home'), ('/#/products', 'products'), ('/#/contact', 'contact')]:
        page.goto('http://127.0.0.1:8000' + path, wait_until='networkidle', timeout=15000)
        time.sleep(0.6)
        page.screenshot(path=f'_shots/{name}.png', full_page=True)
        print('shot', name)
    browser.close()
