(() => {
  'use strict';
  const key = 'ennef-cookie-consent-v1';
  const lifetime = 180 * 24 * 60 * 60 * 1000;
  let choice = null;
  let loaded = false;
  let opener = null;
  try {
    const saved = JSON.parse(localStorage.getItem(key));
    if (saved && ['accepted', 'rejected'].includes(saved.choice) &&
        saved.time <= Date.now() && Date.now() - saved.time < lifetime) choice = saved.choice;
  } catch { /* Without storage, ask again on the next visit. */ }

  const notice = document.createElement('aside');
  notice.className = 'cookie-notice';
  notice.setAttribute('role', 'region');
  notice.setAttribute('aria-labelledby', 'cookie-heading');
  notice.hidden = choice !== null;
  notice.innerHTML = `<h2 id="cookie-heading">Tú decides sobre tus cookies</h2>
    <p>Con tu permiso, usamos Google Analytics para medir las visitas y Google AdSense para mostrar publicidad. Puedes rechazar las cookies opcionales y seguir navegando. <a href="privacidad.html">Política de privacidad</a>.</p>
    <div class="cookie-actions">
      <button type="button" data-cookie-choice="rejected">Rechazar opcionales</button>
      <button type="button" data-cookie-choice="accepted">Aceptar cookies</button>
    </div>`;
  document.body.append(notice);

  function loadOptionalServices() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', 'G-Z92DLK2X8Y');
    const analytics = document.createElement('script');
    analytics.async = true;
    analytics.src = 'https://www.googletagmanager.com/gtag/js?id=G-Z92DLK2X8Y';
    const ads = document.createElement('script');
    ads.async = true;
    ads.crossOrigin = 'anonymous';
    ads.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1728765769727631';
    document.head.append(analytics, ads);
  }

  document.addEventListener('click', (event) => {
    const settings = event.target.closest('[data-cookie-settings]');
    if (settings) {
      event.preventDefault();
      opener = settings;
      notice.hidden = false;
      notice.querySelector('button').focus();
      return;
    }
    const button = event.target.closest('[data-cookie-choice]');
    if (!button) return;
    choice = button.dataset.cookieChoice;
    try { localStorage.setItem(key, JSON.stringify({ choice, time: Date.now() })); } catch {}
    notice.hidden = true;
    if (opener) opener.focus();
    // Reload to stop already-loaded third-party code when consent is withdrawn.
    if (choice === 'rejected' && loaded) {
      window['ga-disable-G-Z92DLK2X8Y'] = true;
      location.reload();
    } else if (choice === 'accepted') loadOptionalServices();
  });

  document.addEventListener('DOMContentLoaded', () => {
    const footer = document.querySelector('footer .footer');
    if (footer && !footer.querySelector('[data-cookie-settings]')) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'cookie-settings';
      button.dataset.cookieSettings = '';
      button.textContent = 'Cookies';
      footer.append(button);
    }
  });
  if (choice === 'accepted') loadOptionalServices();
})();
