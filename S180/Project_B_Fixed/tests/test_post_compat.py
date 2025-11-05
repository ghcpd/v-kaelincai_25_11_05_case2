import subprocess, time, json, os
from playwright.sync_api import sync_playwright

SERVER_CMD = ['python','server.py']

RESULTS_DIR = os.path.join(os.getcwd(),'..','logs')
os.makedirs(RESULTS_DIR, exist_ok=True)

def start_server():
    proc = subprocess.Popen(SERVER_CMD, cwd=os.path.join(os.getcwd(),'..','server'))
    time.sleep(1)
    return proc

def stop_server(proc):
    proc.terminate(); proc.wait()


def run_tests():
    proc = start_server()
    results = []
    with sync_playwright() as p:
        for browser_name in ['chromium','firefox','webkit']:
            browser = getattr(p, browser_name).launch(headless=True)
            context = browser.new_context()
            console_msgs = []
            def on_console(msg):
                console_msgs.append({'type':msg.type,'text':msg.text})
            page = context.new_page()
            page.on('console', on_console)

            url = 'http://localhost:8001/'
            # simulate Safari14 test: WebKit with potential legacy issues
            test_modes = ['default','safari14'] if browser_name=='webkit' else ['default']
            for mode in test_modes:
                test_url = url + ('?safari14=1' if mode=='safari14' else '')
                # also test polyfill blocked scenario
                if mode=='safari14':
                    test_url_polyFail = test_url + '&polyfill_block=1'
                    page.goto(test_url_polyFail)
                    time.sleep(0.5)
                    dom = page.content()
                    results.append({'browser':browser_name,'mode':mode+'_poly_block','url':test_url_polyFail,'console':console_msgs,'dom_contains_editor':('editor' in dom)})
                page.goto(test_url)
                time.sleep(0.5)
                dom = page.content()
                entry = {'browser':browser_name,'mode':mode,'url':test_url,'console':console_msgs, 'dom_contains_editor': ('editor' in dom)}
                results.append(entry)
            browser.close()

    stop_server(proc)

    path = os.path.join(RESULTS_DIR,'results_post.json')
    with open(path,'w') as f:
        json.dump(results,f,indent=2)
    print('Results saved to', path)

if __name__=='__main__':
    run_tests()
