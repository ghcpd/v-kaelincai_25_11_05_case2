// Modern JS: uses optional chaining and nullish coalescing
(function(){
  const editorRoot = document.querySelector('#editor');

  const userConfig = window.__USER_CONFIG__ ?? {theme: 'light', panes: {sidebar: true}};

  // Optional chaining: will cause SyntaxError in older browsers (e.g., Safari 14)
  const sidebarEnabled = userConfig?.panes?.sidebar ?? true;

  function render(){
    editorRoot.innerHTML = '';

    const main = document.createElement('div');
    main.className = 'panel';
    main.innerHTML = '<h2>Document</h2><div class="editor-area" contenteditable="true">Start editing…</div>';

    editorRoot.appendChild(main);

    if(sidebarEnabled){
      const side = document.createElement('aside');
      side.className = 'panel';
      side.innerHTML = '<h3>Properties</h3><p>Some properties here</p>';
      editorRoot.appendChild(side);
    }
  }

  window.addEventListener('DOMContentLoaded', render);
})();
