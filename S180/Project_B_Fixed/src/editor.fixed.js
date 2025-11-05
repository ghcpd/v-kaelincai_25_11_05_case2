// Transpiled code: no optional chaining, uses explicit checks
(function(){
  var editorRoot = document.querySelector('#editor');

  // Emulate a transpiled read of nested config safely
  var userConfig = typeof window.__USER_CONFIG__ !== 'undefined' && window.__USER_CONFIG__ !== null ? window.__USER_CONFIG__ : {theme: 'light', panes: {sidebar: true}};
  var sidebarEnabled = true;
  if (userConfig && userConfig.panes && typeof userConfig.panes.sidebar !== 'undefined') {
    sidebarEnabled = userConfig.panes.sidebar;
  }

  function render(){
    // Check polyfill flag, if missing assume safe fallback behavior
    var hasOptional = typeof window.OPTIONAL_CHAIN_SUPPORT !== 'undefined' && window.OPTIONAL_CHAIN_SUPPORT;
    editorRoot.innerHTML = '';

    var main = document.createElement('div');
    main.className = 'panel';
    main.innerHTML = '<h2>Document</h2><div class="editor-area" contenteditable="true">Start editing…</div>';

    editorRoot.appendChild(main);

    if(sidebarEnabled){
      var side = document.createElement('aside');
      side.className = 'panel';
      side.innerHTML = '<h3>Properties</h3><p>Some properties here</p>';
      editorRoot.appendChild(side);
    }
  }

  window.addEventListener('DOMContentLoaded', render);
})();
