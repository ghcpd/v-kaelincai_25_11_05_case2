// transpiled ES5 compatible editor code (no optional chaining, no private fields)
(function () {
  document.addEventListener('DOMContentLoaded', function () {
    var doc = { content: { body: 'Hello from Post-Fix Editor' } };
    var text = (doc && doc.content && doc.content.body) || 'Empty document';
    var editorEl = document.querySelector('.editor');
    if (editorEl) editorEl.textContent = text;
    // simple state without private fields to avoid unsupported syntax
    var Editor = function (root) { this.root = root; this.loaded = true; };
    Editor.prototype.summary = function () { return this.loaded ? 'ready' : 'not-ready'; };
    var e = new Editor(editorEl);
    console.log('Editor state:', e.summary());
  });
})();
