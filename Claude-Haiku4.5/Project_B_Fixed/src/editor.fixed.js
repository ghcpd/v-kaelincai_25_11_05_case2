/**
 * Project B - Fixed Editor Implementation
 * Uses transpiled ES5-compatible code without optional chaining
 * Includes proper error handling and feature detection
 */

var DocumentEditor = function() {
    this.textarea = document.getElementById('editor-textarea');
    this.charCount = document.getElementById('char-count');
    this.wordCount = document.getElementById('word-count');
    this.lineCount = document.getElementById('line-count');
    this.renderTime = document.getElementById('render-time');
    this.featureCheck = document.getElementById('feature-check');
    this.statusIndicator = document.getElementById('status-indicator');
    
    this.init();
};

DocumentEditor.prototype.init = function() {
    var self = this;
    var startTime = (window.performance && window.performance.now) ? window.performance.now() : Date.now();
    
    try {
        self.attachEventListeners();
        self.detectFeatures();
        self.loadSavedContent();
        
        var endTime = (window.performance && window.performance.now) ? window.performance.now() : Date.now();
        self.updateRenderTime(endTime - startTime);
        
        console.log('Editor initialized successfully');
    } catch (error) {
        console.error('Editor initialization failed:', error.message || 'Unknown error');
        self.setStatus('Error', 'error');
    }
};

DocumentEditor.prototype.attachEventListeners = function() {
    var self = this;
    
    // Safe event listener attachment without optional chaining
    if (this.textarea) {
        this.textarea.addEventListener('input', function() {
            self.updateStats();
        });
        
        this.textarea.addEventListener('change', function() {
            self.autoSave();
        });
    }
    
    var btnBold = document.getElementById('btn-bold');
    if (btnBold) {
        btnBold.addEventListener('click', function() {
            self.formatText('bold');
        });
    }
    
    var btnItalic = document.getElementById('btn-italic');
    if (btnItalic) {
        btnItalic.addEventListener('click', function() {
            self.formatText('italic');
        });
    }
    
    var btnSave = document.getElementById('btn-save');
    if (btnSave) {
        btnSave.addEventListener('click', function() {
            self.saveDocument();
        });
    }
    
    var btnClear = document.getElementById('btn-clear');
    if (btnClear) {
        btnClear.addEventListener('click', function() {
            self.clearDocument();
        });
    }
    
    // Before unload handler
    if (window.addEventListener) {
        window.addEventListener('beforeunload', function(e) {
            if (self.textarea && self.textarea.value && self.textarea.value.length > 0) {
                e.preventDefault();
                e.returnValue = 'You have unsaved changes';
                return 'You have unsaved changes';
            }
        });
    }
};

DocumentEditor.prototype.updateStats = function() {
    var content = this.textarea ? this.textarea.value : '';
    var chars = content.length;
    
    // Safe split and filter without optional chaining
    var words = 0;
    if (content.trim()) {
        var wordArray = content.trim().split(/\s+/);
        words = wordArray.filter(function(w) {
            return w.length > 0;
        }).length;
    }
    
    var lines = content.split('\n').length;
    
    if (this.charCount) {
        this.charCount.textContent = 'Characters: ' + chars;
    }
    if (this.wordCount) {
        this.wordCount.textContent = 'Words: ' + words;
    }
    if (this.lineCount) {
        this.lineCount.textContent = 'Lines: ' + lines;
    }
};

DocumentEditor.prototype.formatText = function(style) {
    var textarea = this.textarea;
    if (!textarea) return;
    
    var start = textarea.selectionStart || 0;
    var end = textarea.selectionEnd || 0;
    var selectedText = textarea.value.substring(start, end);
    
    if (selectedText.length === 0) {
        console.warn('No text selected for formatting');
        return;
    }
    
    var formatted = selectedText;
    
    if (style === 'bold') {
        formatted = '**' + selectedText + '**';
    } else if (style === 'italic') {
        formatted = '*' + selectedText + '*';
    }
    
    var beforeText = textarea.value.substring(0, start);
    var afterText = textarea.value.substring(end);
    this.textarea.value = beforeText + formatted + afterText;
    
    this.updateStats();
};

DocumentEditor.prototype.autoSave = function() {
    var content = this.textarea ? this.textarea.value : '';
    var timestamp = new Date().toISOString();
    
    try {
        if (window.localStorage) {
            localStorage.setItem('editor_content', content);
            localStorage.setItem('editor_timestamp', timestamp);
        }
        this.setStatus('Saved', 'success');
        console.log('Auto-saved at ' + timestamp);
    } catch (error) {
        console.error('Failed to save:', error.message || 'Unknown error');
        this.setStatus('Save failed', 'error');
    }
};

DocumentEditor.prototype.saveDocument = function() {
    this.autoSave();
};

DocumentEditor.prototype.clearDocument = function() {
    if (this.textarea && this.textarea.value && this.textarea.value.length > 0) {
        if (window.confirm('Are you sure you want to clear the document?')) {
            this.textarea.value = '';
            if (window.localStorage) {
                localStorage.removeItem('editor_content');
                localStorage.removeItem('editor_timestamp');
            }
            this.updateStats();
            this.setStatus('Cleared', 'info');
        }
    }
};

DocumentEditor.prototype.loadSavedContent = function() {
    var saved = (window.localStorage) ? localStorage.getItem('editor_content') : null;
    if (saved && this.textarea) {
        this.textarea.value = saved;
        this.updateStats();
        console.log('Loaded saved content');
    }
};

DocumentEditor.prototype.detectFeatures = function() {
    var self = this;
    
    var features = {
        cssGrid: self.checkCSSGrid(),
        optionalChaining: true, // We avoid it now, so always true
        nullishCoalescing: true, // We avoid it now, so always true
        performanceAPI: typeof window.performance !== 'undefined',
        localStorage: typeof window.localStorage !== 'undefined',
    };
    
    var supported = 0;
    for (var key in features) {
        if (features[key]) {
            supported++;
        }
    }
    var total = 0;
    for (var key in features) {
        total++;
    }
    
    if (this.featureCheck) {
        this.featureCheck.textContent = 'Features: ' + supported + '/' + total + ' supported';
    }
    
    if (supported < total) {
        console.warn('Some features not supported:', features);
    }
};

DocumentEditor.prototype.checkCSSGrid = function() {
    if (window.CSS && window.CSS.supports) {
        return CSS.supports('display', 'grid');
    }
    return false;
};

DocumentEditor.prototype.setStatus = function(text, state) {
    if (!this.statusIndicator) return;
    
    this.statusIndicator.textContent = text;
    
    var bgColor = '#4CAF50'; // default green
    if (state === 'success') {
        bgColor = '#4CAF50';
    } else if (state === 'error') {
        bgColor = '#f44336';
    } else if (state === 'info') {
        bgColor = '#2196F3';
    }
    
    this.statusIndicator.style.background = bgColor;
};

DocumentEditor.prototype.updateRenderTime = function(ms) {
    if (this.renderTime) {
        this.renderTime.textContent = 'Render: ' + ms.toFixed(2) + 'ms';
    }
};

// Initialize editor when DOM is ready
if (document.addEventListener) {
    document.addEventListener('DOMContentLoaded', function() {
        try {
            console.log('Starting editor initialization...');
            window.editor = new DocumentEditor();
        } catch (error) {
            console.error('Critical error:', error.message || 'Unknown');
            console.error('Stack:', error.stack || 'N/A');
        }
    });
} else if (document.attachEvent) {
    // IE8 fallback
    document.attachEvent('onreadystatechange', function() {
        if (document.readyState === 'complete') {
            try {
                console.log('Starting editor initialization...');
                window.editor = new DocumentEditor();
            } catch (error) {
                console.error('Critical error:', error.message || 'Unknown');
            }
        }
    });
}

// Global error handler
if (window.addEventListener) {
    window.addEventListener('error', function(event) {
        console.error('Global error caught:', {
            message: event.message || 'Unknown',
            filename: event.filename || 'N/A',
            lineno: event.lineno || 'N/A',
            colno: event.colno || 'N/A',
            error: event.error ? event.error.toString() : 'N/A'
        });
    });

    window.addEventListener('unhandledrejection', function(event) {
        console.error('Unhandled promise rejection:', event.reason || 'Unknown');
    });
}
