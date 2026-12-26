/* ==========================================================================
   Arknights UI Style · 可复用动效套件脚本（配合 assets/motion.css）
   暴露 window.AKMotion：
     scramble(el, final, { ms, delay, cls })   乱码后落定（600ms 线性，逐位锁定）
     scrambleAll(root, { selector, ms, gap })  多个读数错开 ≤40ms 依次落定
     reveal(els, { x, y }, { duration })       点击处圆形扩散揭开（默认 500ms mech）
     toast(el, { hold })                       提示条：擦入 → 停 2s → 擦出
     openDialog(scrim) / closeDialog(scrim, done)  对话框：通电 280ms / 关上 180ms
     markReading(root, selector)               给 .ak-mk 加 .is-reading 触发马克笔阅读高亮
   全部遵循 prefers-reduced-motion：直接到位，不播动画。
   ========================================================================== */
(function (global) {
  'use strict';
  var reduce = global.matchMedia ? global.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };

  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function randGlyph(ch) {
    if (/\d/.test(ch)) return String(Math.floor(Math.random() * 10));
    if (/[A-Za-z]/.test(ch)) return String.fromCharCode((ch < 'a' ? 65 : 97) + Math.floor(Math.random() * 26));
    return ch;
  }

  /* ---------- 乱码后落定 ---------- */
  function scramble(el, final, opts) {
    opts = opts || {};
    var ms = opts.ms == null ? 600 : opts.ms;
    var delay = opts.delay || 0;
    var cls = opts.cls === undefined ? 'is-scramble' : opts.cls;
    var token = (el._akScr = (el._akScr || 0) + 1);
    if (cls) el.classList.remove(cls);
    if (reduce.matches) { el.textContent = final; return; }
    var len = final.length, startAt = null;
    el.setAttribute('aria-label', final);
    if (cls) el.classList.add(cls);
    function finish() {
      el.textContent = final;
      el.removeAttribute('aria-label');
      if (cls) el.classList.remove(cls);
      el._akScr = token + 1;
    }
    function frame(ts) {
      if (el._akScr !== token) return;
      if (startAt === null) startAt = ts + delay;
      var t = ts < startAt ? 0 : Math.min(1, (ts - startAt) / ms);
      var locked = Math.floor(t * len);
      var out = final.slice(0, locked);
      for (var i = locked; i < len; i++) out += randGlyph(final.charAt(i));
      if (out !== el.textContent) el.textContent = out;
      if (t < 1) { requestAnimationFrame(frame); return; }
      finish();
    }
    requestAnimationFrame(frame);
    setTimeout(function () { if (el._akScr === token) finish(); }, delay + ms + 120);
  }

  function scrambleAll(root, opts) {
    opts = opts || {};
    root = root || document;
    var els = Array.prototype.slice.call(root.querySelectorAll(opts.selector || '[data-final]'));
    var gap = els.length > 1 ? Math.min(40, 180 / (els.length - 1)) : 0;
    els.forEach(function (el, i) {
      var f = el.getAttribute('data-final');
      if (f == null) f = el.textContent.trim();
      el.style.setProperty('--sc-ch', f.length + 'ch');
      if (!reduce.matches) el.textContent = f.split('').map(randGlyph).join('');
      scramble(el, f, { ms: opts.ms == null ? 600 : opts.ms, delay: i * gap, cls: opts.cls });
    });
  }

  /* ---------- 点击处圆形扩散揭开 ---------- */
  function reveal(els, origin, opts) {
    opts = opts || {};
    if (!els) return;
    if (!els.length) els = [els];
    if (reduce.matches) return;
    var dur = opts.duration || 500;
    Array.prototype.forEach.call(els, function (el) {
      if (!el) return;
      var rect = el.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      var ox = origin && origin.x != null ? origin.x : rect.left;
      var oy = origin && origin.y != null ? origin.y : rect.top;
      var cx = clamp(ox, rect.left, rect.right) - rect.left;
      var cy = clamp(oy, rect.top, rect.bottom) - rect.top;
      var rad = Math.max(
        Math.hypot(cx, cy), Math.hypot(rect.width - cx, cy),
        Math.hypot(cx, rect.height - cy), Math.hypot(rect.width - cx, rect.height - cy)
      );
      el.style.setProperty('--rv-x', cx.toFixed(1) + 'px');
      el.style.setProperty('--rv-y', cy.toFixed(1) + 'px');
      el.style.setProperty('--rv-r', Math.ceil(rad + 6) + 'px');
      el.style.setProperty('--rv-d', dur + 'ms');
      el.classList.remove('ak-reveal-in');
      void el.offsetWidth;
      el.classList.add('ak-reveal-in');
      var clean = function () { el.classList.remove('ak-reveal-in'); el.removeEventListener('animationend', clean); };
      el.addEventListener('animationend', clean);
      setTimeout(clean, dur + 80);
    });
  }

  /* ---------- 提示条：左擦入 280 → 停 2s → 右擦出 160 ---------- */
  function toast(el, opts) {
    if (!el) return;
    opts = opts || {};
    var hold = opts.hold == null ? 2000 : opts.hold;
    clearTimeout(el._akToastIn); clearTimeout(el._akToastOut);
    el.classList.remove('is-show', 'is-closing');
    void el.offsetWidth;
    el.classList.add('is-show');
    el._akToastIn = setTimeout(function () {
      el.classList.add('is-closing');
      el._akToastOut = setTimeout(function () { el.classList.remove('is-show', 'is-closing'); }, 160);
    }, hold);
  }

  /* ---------- 对话框：通电 280ms 打开，关上 180ms 关闭 ---------- */
  function openDialog(scrim) {
    if (!scrim) return;
    clearTimeout(scrim._akDialogTimer);
    scrim.classList.remove('is-closing');
    scrim.hidden = false;
    if (reduce.matches) return;
    scrim.classList.remove('is-opening');
    void scrim.offsetWidth;
    scrim.classList.add('is-opening');
    scrim._akDialogTimer = setTimeout(function () { scrim.classList.remove('is-opening'); }, 300);
  }
  function closeDialog(scrim, done) {
    if (!scrim || scrim.hidden || scrim.classList.contains('is-closing')) return;
    clearTimeout(scrim._akDialogTimer);
    scrim.classList.remove('is-opening');
    var restore = function () {
      scrim.hidden = true;
      scrim.classList.remove('is-closing');
      if (typeof done === 'function') done();
    };
    if (reduce.matches) { restore(); return; }
    scrim.classList.add('is-closing');
    scrim._akDialogTimer = setTimeout(restore, 190);
  }

  /* ---------- 马克笔阅读高亮：给目标词加 .is-reading，延迟 420ms 后 420ms 扫过 ---------- */
  function markReading(root, selector) {
    root = root || document;
    var els = root.querySelectorAll(selector || '.ak-mk');
    Array.prototype.forEach.call(els, function (el) {
      el.classList.remove('is-reading');
      void el.offsetWidth;
      el.classList.add('is-reading');
    });
  }

  global.AKMotion = {
    reduce: reduce,
    scramble: scramble,
    scrambleAll: scrambleAll,
    reveal: reveal,
    toast: toast,
    openDialog: openDialog,
    closeDialog: closeDialog,
    markReading: markReading
  };
})(window);
