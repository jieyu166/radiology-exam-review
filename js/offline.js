/* =====================================================
   offline.js — registers the root service worker and the
   「清除離線快取」 settings button.
   ===================================================== */

const RexOffline = (function () {
  'use strict';

  const CACHE_PREFIX = 'rex-';
  const SAME_ORIGIN_PATH = /\/(?:index\.html)?$|\/(?:js|css|indexes|records|notes|assets)\/|\/manifest\.json$/;

  function _supported() {
    return typeof navigator !== 'undefined' && 'serviceWorker' in navigator && typeof caches !== 'undefined';
  }

  /** URLs this page already fetched (before the worker controlled it) that the worker may cache. */
  function _loadedUrls() {
    if (typeof performance === 'undefined' || typeof performance.getEntriesByType !== 'function') return [];
    const urls = performance.getEntriesByType('resource')
      .map(entry => entry.name)
      .filter(url => url.startsWith(location.origin) && SAME_ORIGIN_PATH.test(url.split('?')[0]));
    urls.unshift(location.href.split('#')[0]);
    return [...new Set(urls)];
  }

  function _warm(registration) {
    const worker = registration && (registration.active || registration.waiting || registration.installing);
    if (worker) worker.postMessage({ type: 'warm', urls: _loadedUrls() });
  }

  function register() {
    if (!_supported() || !window.isSecureContext) return Promise.resolve(null);
    return navigator.serviceWorker.register('sw.js').then(() => navigator.serviceWorker.ready).then(registration => {
      // Index JSON may still be in flight when the worker activates; warm once they settle.
      const indexes = typeof ContentStore !== 'undefined' ? ContentStore.loadIndexes().catch(() => null) : Promise.resolve();
      indexes.then(() => _warm(registration));
      setTimeout(() => _warm(registration), 5000);
      return registration;
    }).catch(error => {
      console.warn('Service worker 註冊失敗：', error);
      return null;
    });
  }

  async function clearOfflineCache() {
    if (typeof caches === 'undefined') throw new Error('此瀏覽器不支援離線快取');
    const names = (await caches.keys()).filter(name => name.startsWith(CACHE_PREFIX));
    await Promise.all(names.map(name => caches.delete(name)));
    return names.length;
  }

  function _bindClearButton() {
    const button = document.getElementById('offline-cache-clear-btn');
    const status = document.getElementById('offline-cache-status');
    if (!button || button.dataset.offlineBound) return;
    button.dataset.offlineBound = '1';
    const show = text => {
      if (!status) return;
      status.textContent = text;
      status.hidden = false;
    };
    if (typeof caches === 'undefined') {
      button.disabled = true;
      show('此瀏覽器不支援離線快取（需 HTTPS 或 localhost）');
      return;
    }
    button.addEventListener('click', async () => {
      button.disabled = true;
      try {
        const count = await clearOfflineCache();
        show(`已清除 ${count} 個離線快取`);
      } catch (error) {
        show('清除失敗：' + (error && error.message ? error.message : error));
      } finally {
        button.disabled = false;
      }
    });
  }

  function init() {
    _bindClearButton();
    register();
  }

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  }
  return { register, clearOfflineCache };
})();
