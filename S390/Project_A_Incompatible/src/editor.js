// Project A - uses ES2022 optional chaining at top-level
console.log('Editor (Project A) loading...');

// This top-level optional chaining will cause a SyntaxError in engines that do not support it.
const editorOptions = null;
const theme = editorOptions?.theme || 'light'; // optional chaining here

// Create a simple editor UI that relies on CSS Grid features
const root = document.getElementById('editor-root');
root.innerHTML = `
  <div class="editor grid-editor">
    <div class="toolbar">Toolbar</div>
    <textarea class="content" placeholder="Type here..."></textarea>
    <div class="sidebar">Sidebar</div>
  </div>
`;

// Basic logic to set theme
if (theme === 'dark') {
  document.body.classList.add('dark');
}

console.log('Editor (Project A) initialized. Theme:', theme);
