/**
 * Project A - Incompatible Editor Implementation
 * Uses modern ES2022 features like optional chaining without transpilation
 * Will cause SyntaxError in Safari 14 and older browsers
 */

class DocumentEditor {
    constructor() {
        this.textarea = document.getElementById('editor-textarea');
        this.charCount = document.getElementById('char-count');
        this.wordCount = document.getElementById('word-count');
        this.lineCount = document.getElementById('line-count');
        this.renderTime = document.getElementById('render-time');
        this.featureCheck = document.getElementById('feature-check');
        this.statusIndicator = document.getElementById('status-indicator');
        
        this.init();
    }

    init() {
        // Start performance measurement
        const startTime = performance?.now?.() ?? Date.now();
        
        try {
            this.attachEventListeners();
            this.detectFeatures();
            this.loadSavedContent();
            
            // End performance measurement
            const endTime = performance?.now?.() ?? Date.now();
            this.updateRenderTime(endTime - startTime);
            
            console.log('Editor initialized successfully');
        } catch (error) {
            console.error('Editor initialization failed:', error);
            this.setStatus('Error', 'error');
        }
    }

    attachEventListeners() {
        // ES2022 optional chaining - WILL FAIL in Safari 14
        this.textarea?.addEventListener?.('input', () => this.updateStats());
        this.textarea?.addEventListener?.('change', () => this.autoSave());
        
        document.getElementById('btn-bold')?.addEventListener?.('click', () => this.formatText('bold'));
        document.getElementById('btn-italic')?.addEventListener?.('click', () => this.formatText('italic'));
        document.getElementById('btn-save')?.addEventListener?.('click', () => this.saveDocument());
        document.getElementById('btn-clear')?.addEventListener?.('click', () => this.clearDocument());
        
        window?.addEventListener?.('beforeunload', (e) => {
            if (this.textarea?.value?.length > 0) {
                e.preventDefault();
                e.returnValue = 'You have unsaved changes';
            }
        });
    }

    updateStats() {
        const content = this.textarea?.value ?? '';
        const chars = content.length;
        const words = content.trim()?.split?.(/\s+/)?.filter?.(w => w.length > 0)?.length ?? 0;
        const lines = content.split('\n').length;
        
        this.charCount.textContent = `Characters: ${chars}`;
        this.wordCount.textContent = `Words: ${words}`;
        this.lineCount.textContent = `Lines: ${lines}`;
    }

    formatText(style) {
        const textarea = this.textarea;
        const start = textarea?.selectionStart ?? 0;
        const end = textarea?.selectionEnd ?? 0;
        const selectedText = textarea?.value?.substring?.(start, end) ?? '';
        
        if (selectedText.length === 0) {
            console.warn('No text selected for formatting');
            return;
        }
        
        let formatted = selectedText;
        
        if (style === 'bold') {
            formatted = `**${selectedText}**`;
        } else if (style === 'italic') {
            formatted = `*${selectedText}*`;
        }
        
        const newValue = `${textarea?.value?.substring?.(0, start) ?? ''}${formatted}${textarea?.value?.substring?.(end) ?? ''}`;
        this.textarea.value = newValue;
        this.updateStats();
    }

    autoSave() {
        // ES2022 nullish coalescing operator - will cause issues in Safari 14
        const content = this.textarea?.value ?? '';
        const timestamp = new Date().toISOString();
        
        try {
            localStorage.setItem('editor_content', content);
            localStorage.setItem('editor_timestamp', timestamp);
            this.setStatus('Saved', 'success');
            console.log(`Auto-saved at ${timestamp}`);
        } catch (error) {
            console.error('Failed to save:', error?.message ?? 'Unknown error');
            this.setStatus('Save failed', 'error');
        }
    }

    saveDocument() {
        this.autoSave();
    }

    clearDocument() {
        if (this.textarea?.value?.length > 0) {
            const confirmed = confirm('Are you sure you want to clear the document?');
            if (confirmed) {
                this.textarea.value = '';
                localStorage.removeItem('editor_content');
                localStorage.removeItem('editor_timestamp');
                this.updateStats();
                this.setStatus('Cleared', 'info');
            }
        }
    }

    loadSavedContent() {
        const saved = localStorage?.getItem?.('editor_content') ?? '';
        if (saved) {
            this.textarea.value = saved;
            this.updateStats();
            console.log('Loaded saved content');
        }
    }

    detectFeatures() {
        const features = {
            cssGrid: this.checkCSSGrid(),
            optionalChaining: this.checkOptionalChaining(),
            nullishCoalescing: this.checkNullishCoalescing(),
            performanceAPI: typeof performance !== 'undefined',
            localStorage: typeof localStorage !== 'undefined',
        };
        
        const supported = Object.values(features).filter(v => v).length;
        const total = Object.keys(features).length;
        
        this.featureCheck.textContent = `Features: ${supported}/${total} supported`;
        
        if (supported < total) {
            console.warn('Some features not supported:', features);
        }
    }

    checkCSSGrid() {
        return CSS?.supports?.('display', 'grid') ?? false;
    }

    checkOptionalChaining() {
        try {
            // If this line executes without error, optional chaining is supported
            eval('const x = {}; x?.prop');
            return true;
        } catch {
            return false;
        }
    }

    checkNullishCoalescing() {
        try {
            eval('const x = 0 ?? 1; x === 0');
            return true;
        } catch {
            return false;
        }
    }

    setStatus(text, state) {
        this.statusIndicator.textContent = text;
        this.statusIndicator.style.background = state === 'success' ? '#4CAF50' : 
                                                  state === 'error' ? '#f44336' : 
                                                  state === 'info' ? '#2196F3' : '#4CAF50';
    }

    updateRenderTime(ms) {
        this.renderTime.textContent = `Render: ${ms.toFixed(2)}ms`;
    }
}

// Initialize editor when DOM is ready
// ES2022 features: optional chaining, nullish coalescing
document?.addEventListener?.('DOMContentLoaded', () => {
    try {
        console.log('Starting editor initialization...');
        window.editor = new DocumentEditor();
    } catch (error) {
        console.error('Critical error:', error?.message ?? 'Unknown');
        console.error('Stack:', error?.stack ?? 'N/A');
    }
});

// Global error handler to catch SyntaxErrors and runtime errors
window?.addEventListener?.('error', (event) => {
    console.error('Global error caught:', {
        message: event?.message ?? 'Unknown',
        filename: event?.filename ?? 'N/A',
        lineno: event?.lineno ?? 'N/A',
        colno: event?.colno ?? 'N/A',
        error: event?.error ?? 'N/A'
    });
});

window?.addEventListener?.('unhandledrejection', (event) => {
    console.error('Unhandled promise rejection:', event?.reason ?? 'Unknown');
});
