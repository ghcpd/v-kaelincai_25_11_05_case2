import os
import sys
import time
import json
import subprocess
import signal
import pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / 'src'
SERVER_SCRIPT = ROOT / 'server' / 'server.py'
LOG_DIR = ROOT / 'logs'
LOG_DIR.mkdir(parents=True, exist_ok=True)

# Load test cases from test_data.json
import pathlib
ROOT_REPO = pathlib.Path(__file__).resolve().parents[2]
TEST_DATA = ROOT_REPO / 'test_data.json'
with open(TEST_DATA, 'r', encoding='utf-8') as f:
    TEST_CASES = json.load(f)

# Test mapping - we'll run cases that reference this project (payload paths exist under src)
BROWSERS = [
    {'name': 'chromium', 'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chromium'},
    {'name': 'firefox', 'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:100.0) Gecko/20100101 Firefox/100.0'},
    {'name': 'webkit', 'user_agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Safari/605.1.15'}
]

PORT = 8000
BASE_URL = f'http://localhost:{PORT}'

# Helper to start the server

def start_server():
    proc = subprocess.Popen([sys.executable, str(SERVER_SCRIPT)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    # Wait to ensure server started
    time.sleep(1)
    return proc


def stop_server(proc):
    proc.send_signal(signal.SIGINT)
    proc.wait(timeout=5)


# Run tests
if __name__ == '__main__':
    server_proc = start_server()
    results = []
    try:
        with sync_playwright() as p:
            # For Project A, run cases that are relevant
            for case in TEST_CASES:
                bcfg = next((b for b in BROWSERS if b['name'] == case['env']), None)
                if not bcfg:
                    continue
                payload = case.get('payload', 'index.html')
                # Map payload to URL
                if payload == 'index.html':
                    path = '/index.html'
                elif payload == 'editor_malformed.js':
                    path = '/malformed.html'
                elif payload == 'polyfill.js' or payload == 'polyfill_blocked':
                    path = '/polyfill_blocked.html'
                else:
                    path = '/index.html'

                full_url = BASE_URL + path

                browser_name = bcfg['name']
                print(f"Testing case {case['id']} in {browser_name} -> {full_url}")
                browser = getattr(p, browser_name).launch(headless=True)
                context = browser.new_context(user_agent=bcfg['user_agent'])
                page = context.new_page()
                console_logs = []
                errors = []

                def on_console(msg):
                    console_logs.append({'type': msg.type, 'text': msg.text})

                def on_page_error(err):
                    errors.append({'message': str(err)})

                page.on('console', on_console)
                page.on('pageerror', on_page_error)

                start = time.time()
                try:
                    page.goto(full_url, timeout=15000)
                    # wait some time to let editor init
                    page.wait_for_timeout(1000)
                    # check DOM: editor-root should be present
                    editor_exists = page.query_selector('#editor-root .editor') is not None

                    # measure layout: content width > 200px indicates layout rendered
                    content_el = page.query_selector('.content')
                    layout_ok = False
                    if content_el:
                        bbox = content_el.bounding_box() or {}
                        layout_ok = (bbox.get('width', 0) > 200)

                    passed = editor_exists and (len(errors) == 0) and layout_ok
                except Exception as e:
                    errors.append({'exception': str(e)})
                    passed = False

                end = time.time()
                elapsed = end - start

                res = {
                    'test_id': case['id'],
                    'browser': browser_name,
                    'user_agent': bcfg['user_agent'],
                    'payload': payload,
                    'pass': passed,
                    'errors': errors,
                    'console': console_logs,
                    'time': elapsed
                }
                results.append(res)

                # Save logs
                logfile = LOG_DIR / f'log_pre_{case["id"]}_{browser_name}.json'
                with open(logfile, 'w', encoding='utf-8') as f:
                    json.dump(res, f, indent=2)

                browser.close()

    finally:
        stop_server(server_proc)

    # Save aggregated results
    out = LOG_DIR / 'results_pre.json'
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
    print('Saved results to', out)
