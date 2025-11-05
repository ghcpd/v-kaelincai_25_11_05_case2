// feature detection + dynamic polyfill loader
(function () {
  // basic test: try to evaluate an optional chaining expression in eval; if it throws SyntaxError, don't use it
  var optionalChainingSupported = true;
  try {
    // eslint-disable-next-line no-eval
    eval('var o = {}; var x = o?.a;');
  } catch (e) {
    optionalChainingSupported = false;
  }

  if (!optionalChainingSupported) {
    // load a small polyfill (simulate by loading core-js from local fallback if available)
    var s = document.createElement('script');
    s.src = 'https://unpkg.com/core-js-bundle@3.30.0/minified.js';
    s.crossOrigin = 'anonymous';
    s.onload = function () { console.log('Polyfill loaded'); };
    s.onerror = function () { console.warn('Polyfill failed to load'); };
    document.head.appendChild(s);
  }
})();
