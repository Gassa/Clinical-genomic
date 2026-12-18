/* SenGenoScope — bouton 👁 pour afficher / masquer tout champ mot de passe ou clé */
(function () {
  'use strict';
  function add(inp) {
    if (inp.getAttribute('data-pw-toggle')) return;
    inp.setAttribute('data-pw-toggle', '1');
    var wrap = document.createElement('span');
    wrap.style.cssText = 'position:relative;display:block;width:100%';
    inp.parentNode.insertBefore(wrap, inp);
    wrap.appendChild(inp);
    inp.style.paddingRight = '44px';
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = '👁';
    b.setAttribute('aria-label', 'Afficher le mot de passe');
    b.title = 'Afficher le mot de passe';
    b.style.cssText = 'position:absolute;right:6px;top:50%;transform:translateY(-50%);border:0;background:transparent;cursor:pointer;font-size:16px;padding:4px 6px;line-height:1;opacity:.75';
    b.addEventListener('click', function () {
      var show = inp.type === 'password';
      inp.type = show ? 'text' : 'password';
      b.textContent = show ? '🙈' : '👁';
      var label = show ? 'Masquer le mot de passe' : 'Afficher le mot de passe';
      b.setAttribute('aria-label', label); b.title = label;
      inp.focus();
    });
    wrap.appendChild(b);
  }
  var queued = false;
  function scan() {
    queued = false;
    var list = document.querySelectorAll('input[type="password"]:not([data-pw-toggle]):not([data-no-toggle])');
    for (var i = 0; i < list.length; i++) add(list[i]);
  }
  function queue() { if (!queued) { queued = true; requestAnimationFrame(scan); } }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scan); else scan();
  new MutationObserver(queue).observe(document.documentElement, { childList: true, subtree: true });
})();
