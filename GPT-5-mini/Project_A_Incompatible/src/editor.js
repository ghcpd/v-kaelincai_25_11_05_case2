// editor.js - uses ES2022 optional chaining and modern APIs on purpose
window.addEventListener('DOMContentLoaded', () => {
  // simulate fetching user doc with nested optional fields
  const doc = { content: { body: 'Hello from Pre-Fix Editor' } };

  // intentional use of optional chaining which breaks in older engines
  const text = doc?.content?.body ?? 'Empty document';

  const editorEl = document.querySelector('.editor');
  editorEl.textContent = text;

  // modern API: CSS Typed OM optional (may be okay) and modern class fields
  class Editor {
    #privateState = { loaded: true };
    constructor(root) { this.root = root; }
    get summary() { return this.#privateState.loaded ? 'ready' : 'not-ready'; }
  }

  // instantiate to exercise private fields
  const e = new Editor(editorEl);
  console.log('Editor state:', e.summary);
});
