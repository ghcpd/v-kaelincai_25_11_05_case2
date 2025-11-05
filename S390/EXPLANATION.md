# Experiment Explanation

This experiment emulates a compatibility bug where modern JS (optional chaining) and advanced CSS Grid cause a web editor to fail in older WebKit/Safari-like environments. The project is split into two implementations:

- Project_A_Incompatible: Uses optional chaining and grid, which can cause SyntaxError and layout failure in older engines.
- Project_B_Fixed: Replaces optional chaining with safe access function, uses runtime detection for CSS Grid, and applies flexbox fallback.

The tests use Playwright to launch Chromium, Firefox, and WebKit with specific user-agent strings. Playwright's WebKit approximates Safari. The tests start a local static server, load pages, capture console logs, detect JS exceptions, and measure DOM layout to assert that the editor is present and functional.

Test cases are defined in `test_data.json` and include normal, boundary, malformed, polyfill blocked, and regression scenarios.

Limitations:
- WebKit build used by Playwright is not identical to Safari 14; use a real device or specific WebKit build if exact parity is needed.
- UA spoofing does not change parsing features; the runtime may behave differently than a real older browser. We simulate failures by using syntax unreachable in older engines.

Mitigation strategies:
- Transpile modern JS syntax to ES5 via Babel in a build step.
- Use polyfills with conditional loading and feature-detection.
- Use graceful CSS fallbacks or flagged CSS for older engines.
- Integrate cross-browser tests in CI.
