/**
 * Polyfills for ES2022 features and older browser compatibility
 * Provides fallbacks for:
 * - Optional chaining (?.)
 * - Nullish coalescing (??)
 * - Object.prototype methods
 */

(function() {
    'use strict';

    // Polyfill for Object.prototype.hasOwnProperty
    if (!Object.prototype.hasOwnProperty) {
        Object.prototype.hasOwnProperty = function(prop) {
            return this[prop] !== undefined;
        };
    }

    // Polyfill for Array.prototype.filter if needed
    if (!Array.prototype.filter) {
        Array.prototype.filter = function(fn) {
            if (typeof fn !== 'function') {
                throw new TypeError('filter requires a function');
            }
            const result = [];
            for (let i = 0; i < this.length; i++) {
                if (fn.call(this, this[i], i, this)) {
                    result.push(this[i]);
                }
            }
            return result;
        };
    }

    // Polyfill for String.prototype.split
    if (!String.prototype.split) {
        String.prototype.split = function(sep) {
            if (sep === undefined) return [this];
            const result = [];
            let current = this;
            let index;
            while ((index = current.indexOf(sep)) !== -1) {
                result.push(current.substring(0, index));
                current = current.substring(index + sep.length);
            }
            result.push(current);
            return result;
        };
    }

    // Polyfill for localStorage if not available
    if (!window.localStorage) {
        window.localStorage = {
            _data: {},
            setItem: function(key, value) {
                this._data[key] = value;
            },
            getItem: function(key) {
                return this._data[key] || null;
            },
            removeItem: function(key) {
                delete this._data[key];
            },
            clear: function() {
                this._data = {};
            }
        };
    }

    // Polyfill for performance.now()
    if (!window.performance) {
        window.performance = {};
    }
    if (!window.performance.now) {
        window.performance.now = function() {
            return Date.now();
        };
    }

    // Polyfill for CSS.supports()
    if (!window.CSS) {
        window.CSS = {};
    }
    if (!window.CSS.supports) {
        window.CSS.supports = function(property, value) {
            // Basic implementation - check if browser supports common features
            const element = document.createElement('div');
            try {
                element.style[property] = value;
                return element.style[property] !== '';
            } catch (e) {
                return false;
            }
        };
    }

    // Safe addEventListener polyfill for IE8 and below
    if (!Element.prototype.addEventListener) {
        Element.prototype.addEventListener = function(event, handler) {
            if (!this.events) this.events = {};
            if (!this.events[event]) this.events[event] = [];
            this.events[event].push(handler);
            
            if (this.attachEvent) {
                this.attachEvent('on' + event, handler);
            }
        };
    }

    // Helper function to safely access properties (replaces optional chaining)
    window.safeAccess = function(obj, path) {
        if (!obj) return undefined;
        const keys = path.split('.');
        let current = obj;
        for (let i = 0; i < keys.length; i++) {
            if (current == null) return undefined;
            current = current[keys[i]];
        }
        return current;
    };

    // Helper function to replace nullish coalescing
    window.coalesce = function() {
        for (let i = 0; i < arguments.length; i++) {
            if (arguments[i] !== null && arguments[i] !== undefined) {
                return arguments[i];
            }
        }
        return undefined;
    };

    // Polyfill for confirm/alert if needed
    if (!window.confirm) {
        window.confirm = function(msg) {
            return true; // Always proceed in fallback
        };
    }

    console.log('Polyfills loaded successfully');
})();
