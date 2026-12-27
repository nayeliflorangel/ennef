/* Ennef — consentimiento de cookies (Google Consent Mode v2).
   Analytics y AdSense arrancan con todo denegado; solo se conceden si la persona acepta. */
(function () {
  var KEY = 'ennef-consent';
  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;
  var DENIED = { ad_storage: 'denied', analytics_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' };
  var GRANTED = { ad_storage: 'granted', analytics_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted' };
  function read() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function write(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  gtag('consent', 'default', Object.assign({ wait_for_update: 500 }, DENIED));
  if (read() === 'granted') gtag('consent', 'update', GRANTED);

  var en = (document.documentElement.lang || 'es').toLowerCase().indexOf('en') === 0;
  var T = en
    ? { text: 'We use cookies for analytics and ads. You can accept or reject them at any time.', more: 'Learn more', yes: 'Accept', no: 'Reject', label: 'Cookie preferences', href: '/en/legal/privacy-policy/' }
    : { text: 'Usamos cookies para analítica y publicidad. Puedes aceptarlas o rechazarlas en cualquier momento.', more: 'Más información', yes: 'Aceptar', no: 'Rechazar', label: 'Preferencias de cookies', href: '/legal/politica-de-privacidad/' };

  var box;
  function close(choice) {
    write(choice);
    gtag('consent', 'update', choice === 'granted' ? GRANTED : DENIED);
    if (box) { box.remove(); box = null; }
  }
  function show() {
    if (box) return;
    box = document.createElement('div');
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-label', T.label);
    box.className = 'ennef-cookie';
    box.innerHTML = '<p>' + T.text + ' <a href="' + T.href + '">' + T.more + '</a></p>' +
      '<div><button type="button" data-c="denied">' + T.no + '</button><button type="button" data-c="granted" class="yes">' + T.yes + '</button></div>';
    box.addEventListener('click', function (e) { var c = e.target.getAttribute && e.target.getAttribute('data-c'); if (c) close(c); });
    document.body.appendChild(box);
  }
  function init() {
    var css = document.createElement('style');
    css.textContent = '.ennef-cookie{position:fixed;left:14px;right:14px;bottom:14px;z-index:2147483000;max-width:760px;margin:0 auto;display:flex;gap:14px 20px;align-items:center;justify-content:space-between;flex-wrap:wrap;padding:16px 18px;background:#16072b;color:#fff;border-radius:18px;box-shadow:0 18px 60px rgba(8,8,23,.35);font:400 14px/1.5 "DM Sans",system-ui,sans-serif}' +
      '.ennef-cookie p{margin:0;flex:1 1 280px;color:#fff!important}.ennef-cookie a{color:#cdb4ff;text-decoration:underline}.ennef-cookie div{display:flex;gap:10px}' +
      '.ennef-cookie button{min-height:42px;padding:0 20px;border-radius:999px;border:1.5px solid #a970ff;background:transparent;color:#fff!important;font:700 14px/1 inherit;font-family:inherit;cursor:pointer}' +
      '.ennef-cookie button.yes{background:#a970ff;color:#16072b!important}.ennef-cookie button:focus-visible{outline:3px solid #fff;outline-offset:2px}';
    document.head.appendChild(css);
    if (!read()) show();
    document.addEventListener('click', function (e) {
      var t = e.target.closest && e.target.closest('[data-cookie-settings]');
      if (t) { e.preventDefault(); show(); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
