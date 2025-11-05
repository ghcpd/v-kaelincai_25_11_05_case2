// Project B - compatibility fixed: no optional chaining, and feature detection
console.log('Editor (Project B) loading...');

// Provide a robust fallback for optional chaining using safe access function
function getSafe(obj, propPath, defaultValue) {
  if (!obj || !propPath) return defaultValue;
  const parts = propPath.split('.');
  let cur = obj;
  for (let p of parts) {
    if (cur == null) return defaultValue;
    cur = cur[p];
  }
  return cur === undefined ? defaultValue : cur;
}

const editorOptions = null;
const theme = getSafe(editorOptions, 'theme', 'light');

const root = document.getElementById('editor-root');
root.innerHTML = `
  <div class="editor grid-editor">
    <div class="toolbar">Toolbar</div>
    <textarea class="content" placeholder="Type here..."></textarea>
    <div class="sidebar">Sidebar</div>
  </div>
`;

// Feature detection: check if 'grid' is supported. If not, switch to flexbox fallback
function supportsGrid() {
  if (typeof document === 'undefined') return false;
  const el = document.createElement('div');
  el.style.display = 'grid';
  return el.style.display === 'grid';
}

if (!supportsGrid()) {
  // add a CSS class to enable flex fallback rules
  document.body.classList.add('no-css-grid');
}

// Theme application
if (theme === 'dark') {
  document.body.classList.add('dark');
}

console.log('Editor (Project B) initialized. Theme:', theme);
