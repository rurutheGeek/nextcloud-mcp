"""Takes the README screenshot with MCP Inspector (see screenshots.yml)."""
import os
import sys

from playwright.sync_api import sync_playwright

OUT = sys.argv[1]
TOKEN = os.environ['MCP_INSPECTOR_API_TOKEN']

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_context(viewport={'width': 1280, 'height': 960}, device_scale_factor=1.75).new_page()
    page.set_default_timeout(20000)
    try:
        page.goto(f'http://127.0.0.1:6274?MCP_INSPECTOR_API_TOKEN={TOKEN}')
        page.get_by_role('switch').first.press('Space')
        page.get_by_text('Tools', exact=True).first.click()
        page.get_by_role('button', name='Close monitoring sidebar').click()
        page.get_by_role('button', name='nextcloud_list_files', exact=True).click()
        page.get_by_role('textbox', name='path').fill('/Documents')
        page.get_by_role('button', name='Execute Tool').click()
        result = page.get_by_text('Travel plan').first
        result.wait_for()
        result.scroll_into_view_if_needed()
        page.wait_for_timeout(1000)
        page.screenshot(path=OUT + '/inspector.png')
    finally:
        page.screenshot(path=OUT + '/step-last.png')
    browser.close()
