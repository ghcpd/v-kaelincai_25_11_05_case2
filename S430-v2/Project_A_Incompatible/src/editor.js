// Project A - uses ES2022 optional chaining at top-level
console.log('Editor (Project A) loading...');

// This top-level optional chaining can cause a SyntaxError in engines that do not support it.
const editorOptions = null;
const theme = editorOptions?.theme || 'light'; // optional chaining here

const root = document.getElementById('editor-root');
root.innerHTML = `
  <div class="editor grid-editor">
    <div class="toolbar">Toolbar</div>
    <textarea class="content" placeholder="Type here..."></textarea>
    <div class="sidebar">Sidebar</div>
  </div>
`;

if (theme === 'dark') {
  document.body.classList.add('dark');
}

console.log('Editor (Project A) initialized. Theme:', theme);
