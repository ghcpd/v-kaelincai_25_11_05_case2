import asyncio
import json
import time
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = ROOT / 'logs'
REPORT_DIR.mkdir(exist_ok=True)

async def run_test(test_case):
    async with async_playwright() as p:
        browser_choice = test_case.get('browser', 'chromium')
        browser_type = getattr(p, browser_choice)
        # emulate environment via user agent
        browser = await browser_type.launch()
        context = await browser.new_context(user_agent=test_case.get('user_agent'))
        page = await context.new_page()
        console = []
        page.on('console', lambda msg: console.append(f"{msg.type}: {msg.text}"))
        page.on('pageerror', lambda err: console.append(f"pageerror: {err}"))
        start = time.time()
        try:
            await page.goto('http://localhost:8001/index.html', wait_until='load', timeout=10000)
            # capture DOM snapshot
            editor_present = await page.query_selector('.editor')
            text = await page.locator('.editor').inner_text() if editor_present else ''
            duration = time.time() - start
            result = {
                'id': test_case['id'],
                'user_agent': test_case['user_agent'],
                'editor_present': bool(editor_present),
                'editor_text': text,
                'console': console,
                'duration': duration,
            }
        except Exception as e:
            result = {'id': test_case['id'], 'error': str(e), 'console': console}
        await browser.close()
        return result

async def main():
    data = json.loads((ROOT / '..' / 'test_data.json').read_text())
    results = []
    for tc in data:
        res = await run_test(tc)
        fn = REPORT_DIR / f"log_pre_{tc['id']}.json"
        fn.write_text(json.dumps(res, indent=2))
        results.append(res)
    (ROOT / '..' / 'results' ).mkdir(exist_ok=True)
    (ROOT / '..' / 'results' / 'results_pre.json').write_text(json.dumps(results, indent=2))

if __name__ == '__main__':
    asyncio.run(main())
