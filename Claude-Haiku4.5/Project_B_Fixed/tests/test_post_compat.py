#!/usr/bin/env python3
"""
Automated browser test harness for Project B (Post-Fix/Fixed version)
Tests compatibility fixes with polyfills and transpiled code
"""

import asyncio
import json
import os
import sys
import subprocess
import time
from datetime import datetime
from pathlib import Path

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("ERROR: playwright not installed. Run: pip install playwright")
    sys.exit(1)

# Configuration
PROJECT_ROOT = Path(__file__).parent.parent
LOGS_DIR = PROJECT_ROOT / "logs"
PERF_DIR = PROJECT_ROOT / "performance"
TEST_DATA_FILE = PROJECT_ROOT.parent / "test_data.json"
SERVER_PORT = 8001
BASE_URL = f"http://localhost:{SERVER_PORT}"

LOGS_DIR.mkdir(exist_ok=True)
PERF_DIR.mkdir(exist_ok=True)

# Test environment configurations
ENVIRONMENTS = {
    "chrome": {
        "browser_type": "chromium",
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "launch_args": []
    },
    "safari14": {
        "browser_type": "webkit",
        "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.2 Safari/605.1.15",
        "launch_args": []
    },
    "firefox": {
        "browser_type": "firefox",
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:115.0) Gecko/20100101 Firefox/115.0",
        "launch_args": []
    }
}

class EditorTestHarness:
    def __init__(self):
        self.results = {
            "project": "B_Fixed",
            "timestamp": datetime.now().isoformat(),
            "environments": {},
            "summary": {}
        }
        self.server_process = None

    async def start_server(self):
        """Start the test server"""
        try:
            server_script = PROJECT_ROOT / "server" / "server.py"
            self.server_process = subprocess.Popen(
                [sys.executable, str(server_script)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            await asyncio.sleep(2)  # Give server time to start
            print(f"✓ Server started on port {SERVER_PORT}")
        except Exception as e:
            print(f"✗ Failed to start server: {e}")
            raise

    async def stop_server(self):
        """Stop the test server"""
        if self.server_process:
            self.server_process.terminate()
            try:
                self.server_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.server_process.kill()
            print("✓ Server stopped")

    async def test_environment(self, env_name, env_config):
        """Test in a specific environment"""
        print(f"\n{'='*60}")
        print(f"Testing in {env_name.upper()}")
        print(f"{'='*60}")
        
        env_results = {
            "environment": env_name,
            "tests": [],
            "errors": [],
            "pass_count": 0,
            "fail_count": 0,
            "metrics": {}
        }
        
        start_time = time.time()
        
        try:
            async with async_playwright() as p:
                browser_type = getattr(p, env_config["browser_type"])
                browser = await browser_type.launch(
                    headless=True,
                    args=env_config["launch_args"]
                )
                context = await browser.new_context(
                    user_agent=env_config["user_agent"]
                )
                page = await context.new_page()
                
                # Collect console and error logs
                console_logs = []
                error_logs = []
                
                def on_console(msg):
                    console_logs.append({
                        "type": msg.type,
                        "text": msg.text,
                        "timestamp": datetime.now().isoformat()
                    })
                
                def on_error(error):
                    error_logs.append({
                        "error": str(error),
                        "timestamp": datetime.now().isoformat()
                    })
                
                page.on("console", on_console)
                page.on("pageerror", on_error)
                
                # Run tests
                try:
                    print(f"  → Loading {BASE_URL}")
                    response = await page.goto(BASE_URL, wait_until="load", timeout=10000)
                    
                    # Check page load status
                    status = response.status if response else 0
                    print(f"  → Response status: {status}")
                    
                    await asyncio.sleep(2)  # Wait for JS to execute
                    
                    # Capture page state
                    page_state = {
                        "title": await page.title(),
                        "url": page.url,
                        "status": status,
                        "console_logs": console_logs,
                        "error_logs": error_logs
                    }
                    
                    # Check for critical errors
                    has_syntax_error = any(
                        "SyntaxError" in str(log.get("text", ""))
                        for log in console_logs
                    )
                    
                    # Check if polyfills loaded
                    polyfills_loaded = any(
                        "Polyfills loaded" in str(log.get("text", ""))
                        for log in console_logs
                    )
                    
                    # Check if editor initialized
                    editor_initialized = any(
                        "Editor initialized" in str(log.get("text", ""))
                        for log in console_logs
                    )
                    
                    # Check if editor elements exist
                    try:
                        editor_visible = await page.is_visible("#editor-textarea")
                        dom_elements = await page.evaluate("""() => {
                            const elements = ['#app', '.editor-container', '#editor-textarea', '.editor-header'];
                            return elements.map(sel => ({ selector: sel, exists: !!document.querySelector(sel) }));
                        }""")
                    except:
                        editor_visible = False
                        dom_elements = []
                    
                    # Get render time from page
                    try:
                        render_time = await page.evaluate("""() => {
                            const elem = document.getElementById('render-time');
                            return elem ? elem.textContent : 'Render: N/A';
                        }""")
                    except:
                        render_time = "Render: N/A"
                    
                    # Test result
                    test_result = {
                        "test_id": "EDITOR_LOAD_TEST",
                        "status": "PASS" if (editor_visible and not has_syntax_error and editor_initialized) else "FAIL",
                        "page_state": page_state,
                        "editor_visible": editor_visible,
                        "dom_elements": dom_elements,
                        "render_time": render_time,
                        "has_syntax_error": has_syntax_error,
                        "polyfills_loaded": polyfills_loaded,
                        "editor_initialized": editor_initialized
                    }
                    
                    env_results["tests"].append(test_result)
                    
                    if test_result["status"] == "PASS":
                        env_results["pass_count"] += 1
                    else:
                        env_results["fail_count"] += 1
                    
                    # Print result
                    status_symbol = "✓" if test_result["status"] == "PASS" else "✗"
                    print(f"  {status_symbol} Editor load test: {test_result['status']}")
                    
                    if has_syntax_error:
                        print(f"  ✗ CRITICAL: SyntaxError detected in console")
                        for log in console_logs:
                            if "SyntaxError" in log.get("text", ""):
                                print(f"    → {log['text']}")
                    else:
                        print(f"  ✓ No SyntaxError detected")
                    
                    if editor_visible:
                        print(f"  ✓ Editor visible: Yes")
                    else:
                        print(f"  ✗ Editor visible: No")
                    
                    if polyfills_loaded:
                        print(f"  ✓ Polyfills loaded: Yes")
                    else:
                        print(f"  ! Polyfills status: Unknown")
                    
                    if editor_initialized:
                        print(f"  ✓ Editor initialized: Yes")
                    else:
                        print(f"  ! Editor initialization: Not confirmed")
                    
                except Exception as test_error:
                    error_msg = f"Test execution failed: {str(test_error)}"
                    env_results["errors"].append(error_msg)
                    env_results["fail_count"] += 1
                    print(f"  ✗ {error_msg}")
                
                await browser.close()
        
        except Exception as e:
            error_msg = f"Browser test failed: {str(e)}"
            env_results["errors"].append(error_msg)
            env_results["fail_count"] += 1
            print(f"  ✗ {error_msg}")
        
        env_results["metrics"]["duration_ms"] = (time.time() - start_time) * 1000
        
        return env_results

    async def run_all_tests(self):
        """Run tests in all environments"""
        print("\n" + "="*60)
        print("PROJECT B COMPATIBILITY TEST SUITE (Post-Fix/Fixed)")
        print("="*60)
        print(f"Base URL: {BASE_URL}")
        print(f"Timestamp: {self.results['timestamp']}")
        
        try:
            await self.start_server()
            
            for env_name, env_config in ENVIRONMENTS.items():
                env_result = await self.test_environment(env_name, env_config)
                self.results["environments"][env_name] = env_result
            
            await self.stop_server()
        except KeyboardInterrupt:
            print("\n\n✗ Tests interrupted by user")
            await self.stop_server()
            return False
        except Exception as e:
            print(f"\n✗ Test execution failed: {e}")
            await self.stop_server()
            return False
        
        self.generate_summary()
        self.save_results()
        return True

    def generate_summary(self):
        """Generate test summary"""
        total_pass = sum(
            env["pass_count"] 
            for env in self.results["environments"].values()
        )
        total_fail = sum(
            env["fail_count"] 
            for env in self.results["environments"].values()
        )
        
        self.results["summary"] = {
            "total_pass": total_pass,
            "total_fail": total_fail,
            "total_tests": total_pass + total_fail,
            "pass_rate": f"{(total_pass / (total_pass + total_fail) * 100) if (total_pass + total_fail) > 0 else 0:.1f}%",
            "status": "PASSED" if total_fail == 0 else "FAILED"
        }
        
        print(f"\n{'='*60}")
        print("TEST SUMMARY")
        print(f"{'='*60}")
        print(f"Total Tests: {self.results['summary']['total_tests']}")
        print(f"Passed: {total_pass}")
        print(f"Failed: {total_fail}")
        print(f"Pass Rate: {self.results['summary']['pass_rate']}")
        print(f"Overall Status: {self.results['summary']['status']}")
        print(f"{'='*60}\n")

    def save_results(self):
        """Save results to JSON file"""
        results_file = LOGS_DIR.parent.parent.parent / "results" / "results_post.json"
        results_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(results_file, "w") as f:
            json.dump(self.results, f, indent=2)
        
        print(f"✓ Results saved to: {results_file}")
        
        # Also save environment-specific logs
        for env_name, env_result in self.results["environments"].items():
            log_file = LOGS_DIR / f"log_post_{env_name}.txt"
            with open(log_file, "w") as f:
                f.write(f"PROJECT B TEST LOG - {env_name.upper()}\n")
                f.write(f"Timestamp: {self.results['timestamp']}\n")
                f.write("="*60 + "\n\n")
                
                for test in env_result.get("tests", []):
                    f.write(f"Test: {test.get('test_id', 'UNKNOWN')}\n")
                    f.write(f"Status: {test.get('status', 'UNKNOWN')}\n")
                    f.write(f"Editor Visible: {test.get('editor_visible', False)}\n")
                    f.write(f"Has Syntax Error: {test.get('has_syntax_error', False)}\n")
                    f.write(f"Polyfills Loaded: {test.get('polyfills_loaded', False)}\n")
                    f.write(f"Editor Initialized: {test.get('editor_initialized', False)}\n")
                    f.write("-"*40 + "\n")
                    
                    # Console logs
                    f.write("Console Logs:\n")
                    for log in test.get("page_state", {}).get("console_logs", []):
                        f.write(f"  [{log.get('type', 'log')}] {log.get('text', '')}\n")
                    
                    f.write("\n")
            
            print(f"✓ Log saved to: {log_file}")

async def main():
    """Main entry point"""
    harness = EditorTestHarness()
    success = await harness.run_all_tests()
    return 0 if success else 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
