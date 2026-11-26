/* SOMOSTRAX, consultoria de IA e operações: interações
   Sem bibliotecas. Respeita prefers-reduced-motion. Configuração (WhatsApp, e-mail, formulário, redes) em assets/js/config.js */
(function () {
  'use strict';
  var D = document, W = window, root = D.documentElement;
  var CFG = W.STX || {};
  var reduce = W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = W.matchMedia('(hover:hover) and (pointer:fine)').matches;

  function $(s, c) { return (c || D).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || D).querySelectorAll(s)); }
  function clamp(v, a, b) { return Math.min(b, Math.max(a, v)); }
  function lerp(a, b, t) { return a + (b - a) * t; }
  function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  function store(k, v) { try { if (v === undefined) return W.sessionStorage.getItem(k); W.sessionStorage.setItem(k, v); } catch (e) { return null; } }
  function pad(n, l) { n = String(n); while (n.length < (l || 2)) n = '0' + n; return n; }
  /** Gancho de analytics: ouça window.addEventListener('stx:evento', e => ...) para ligar GA/Meta/CRM. */
  function track(name, data) { try { W.dispatchEvent(new CustomEvent('stx:evento', { detail: Object.assign({ evento: name }, data || {}) })); } catch (e) {} }

  /* ---------- scroll loop central ---------- */
  var loops = [], ticking = false;
  function onFrame(fn) { loops.push(fn); }
  function req() { if (!ticking) { ticking = true; W.requestAnimationFrame(function () { ticking = false; for (var i = 0; i < loops.length; i++) loops[i](); }); } }
  W.addEventListener('scroll', req, { passive: true });
  W.addEventListener('resize', req);


  /* ---------- toast ---------- */
  var toastEl, toastT;
  function toast(msg) {
    if (!toastEl) { toastEl = D.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); D.body.appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.classList.add('on');
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.classList.remove('on'); }, 4200);
  }
  /* ---------- transição entre páginas ---------- */
  function transitions() {
    if (root.classList.contains('tr-in')) {
      W.requestAnimationFrame(function () { W.requestAnimationFrame(function () {
        root.classList.add('tr-go');
        setTimeout(function () { root.classList.remove('tr-in', 'tr-go'); }, 900);
      }); });
    }
    if (reduce) return;
    D.addEventListener('click', function (e) {
      if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a || a.target === '_blank' || a.hasAttribute('download')) return;
      var h = a.getAttribute('href');
      if (!h || h.charAt(0) === '#' || /^(mailto:|tel:|javascript:|sms:)/i.test(h)) return;
      var u; try { u = new URL(a.href, W.location.href); } catch (er) { return; }
      if (u.origin !== W.location.origin) return;
      if (u.pathname === W.location.pathname && (u.hash || !u.search)) { if (u.hash) return; }
      e.preventDefault();
      store('stx_t', '1');
      root.classList.add('tr-out');
      closeMenu(true);
      setTimeout(function () { W.location.href = a.href; }, 540);
      setTimeout(function () { root.classList.remove('tr-out'); }, 4000); // segurança: nunca prender o visitante
    });
    W.addEventListener('pageshow', function (e) { if (e.persisted) root.classList.remove('tr-out'); });
  }

  /* ---------- barra de progresso de leitura ---------- */
  function chrome() {
    var sp = $('.sp');
    function upd() {
      var y = W.pageYOffset || 0, max = Math.max(1, D.documentElement.scrollHeight - W.innerHeight);
      if (sp) sp.style.setProperty('--p', clamp(y / max, 0, 1).toFixed(4));
    }
    onFrame(upd); upd();
  }

  /* ---------- marcas do relatório: o traço aparece quando o bloco entra na tela ---------- */
  function reveals() {
    var els = $$('[data-rv]');
    if (!('IntersectionObserver' in W) || reduce) { els.forEach(function (e) { e.classList.add('in'); }); return; }
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0 });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- menu fullscreen ---------- */
  var menu, burger;
  function closeMenu(silent) {
    if (!menu || !menu.classList.contains('open')) return;
    menu.classList.remove('open'); root.classList.remove('menu-open');
    burger.setAttribute('aria-expanded', 'false'); burger.setAttribute('aria-label', 'Abrir menu');
    D.body.style.overflow = '';
    menu.setAttribute('aria-hidden', 'true'); menu.inert = true;
    if (!silent) burger.focus();
  }
  function menuInit() {
    menu = $('#menu'); burger = $('#burger'); if (!menu || !burger) return;
    menu.inert = true;
    burger.addEventListener('click', function () {
      var open = !menu.classList.contains('open');
      if (!open) return closeMenu();
      menu.classList.add('open'); root.classList.add('menu-open');
      burger.setAttribute('aria-expanded', 'true'); burger.setAttribute('aria-label', 'Fechar menu');
      D.body.style.overflow = 'hidden'; menu.setAttribute('aria-hidden', 'false'); menu.inert = false;
      setTimeout(function () { var a = $('.mi', menu); if (a) a.focus(); }, 80);
      track('menu_aberto');
    });
    D.addEventListener('keydown', function (e) {
      if (!menu.classList.contains('open')) return;
      if (e.key === 'Escape') return closeMenu();
      if (e.key === 'Tab') { // prende o foco entre menu e botão
        var f = $$('a,button', menu).concat([burger]).filter(function (n) { return n.offsetParent !== null || n === burger; });
        var i = f.indexOf(D.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
      }
    });
    W.addEventListener('resize', function () { if (W.innerWidth > 1100) closeMenu(true); });
  }

  /* ---------- WhatsApp, redes, e-mail, ano ---------- */
  function siteBits() {
    var num = String(CFG.WHATSAPP_NUMBER || '').replace(/\D/g, ''), ok = /^\d{10,15}$/.test(num);
    var wa = $('#wa');
    if (wa) {
      if (ok) { wa.href = 'https://wa.me/' + num + '?text=' + encodeURIComponent(CFG.WHATSAPP_MESSAGE || ''); wa.target = '_blank'; wa.rel = 'noopener'; }
      wa.addEventListener('click', function (e) {
        if (!ok) { e.preventDefault(); toast('O WhatsApp da SOMOSTRAX ainda não está disponível. Use o formulário do diagnóstico.'); if (W.console) console.warn('[SOMOSTRAX] Defina WHATSAPP_NUMBER em assets/js/config.js'); }
        else track('whatsapp_click');
      });
      var showWa = function () { wa.classList.toggle('show', (W.pageYOffset || 0) > W.innerHeight * .45); }; onFrame(showWa); showWa();
    }
    $$('[data-wa-link]').forEach(function (a) {
      if (ok) { a.href = 'https://wa.me/' + num + '?text=' + encodeURIComponent(CFG.WHATSAPP_MESSAGE || ''); a.target = '_blank'; a.rel = 'noopener'; a.hidden = false; } else { a.hidden = true; }
    });
    var S = CFG.SOCIAL || {}, names = { instagram: 'Instagram', linkedin: 'LinkedIn', youtube: 'YouTube', behance: 'Behance', tiktok: 'TikTok', vimeo: 'Vimeo' };
    $$('[data-social]').forEach(function (ul) {
      var any = false;
      Object.keys(names).forEach(function (k) {
        if (/^https?:\/\//i.test(S[k] || '')) { var li = D.createElement('li'), a = D.createElement('a'); a.href = S[k]; a.target = '_blank'; a.rel = 'noopener'; a.textContent = names[k]; li.appendChild(a); ul.appendChild(li); any = true; }
      });
      if (!any) { var li2 = D.createElement('li'); li2.className = 'em'; li2.textContent = 'Em breve'; ul.appendChild(li2); }
    });
    var mail = String(CFG.CONTACT_EMAIL || '');
    $$('[data-email]').forEach(function (n) {
      if (/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(mail)) { n.textContent = mail; if (n.tagName === 'A') n.href = 'mailto:' + mail; n.hidden = false; if (n.parentElement && n.parentElement.hasAttribute('data-email-wrap')) n.parentElement.hidden = false; }
    });
    $$('[data-year]').forEach(function (n) { n.textContent = new Date().getFullYear(); });
  }

  /* ---------- formulário de briefing ---------- */
  function contactForm() {
    var f = $('#briefing'); if (!f) return;
    var steps = $$('.fm-step', f), bars = $$('.stepper li', f), idx = 0, t0 = Date.now(), lastPayload = null;
    var el = function (id) { return D.getElementById(id); };
    var L = $('#fmLabel'), next = $('#fmNext'), prev = $('#fmPrev'), send = $('#fmSend'), live = $('.fm-live', f);

    function err(fieldId, msg) {
      var wrap = el(fieldId).closest('.fld') || el(fieldId).closest('.fm-grp'), t = wrap && wrap.querySelector('.et');
      if (wrap) wrap.classList.toggle('err', !!msg);
      if (t) t.textContent = msg || '';
      var inp = el(fieldId); if (inp && inp.setAttribute) { if (msg) inp.setAttribute('aria-invalid', 'true'); else inp.removeAttribute('aria-invalid'); }
      return msg;
    }
    var rules = {
      nome: function () { var v = el('f-nome').value.trim(); return v.length < 2 ? 'Diga seu nome.' : ''; },
      email: function () { var v = el('f-email').value.trim(); return /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v) ? '' : 'Informe um e-mail válido, como nome@empresa.com.br.'; },
      whats: function () { var d = el('f-whats').value.replace(/\D/g, ''); return (d.length === 10 || d.length === 11 || ((d.length === 12 || d.length === 13) && d.indexOf('55') === 0)) ? '' : 'Informe o WhatsApp com DDD, por exemplo (51) 99999-9999.'; },
      empresa: function () { return el('f-empresa').value.trim().length < 2 ? 'Informe o nome da empresa.' : ''; },
      servicos: function () { return $$('input[name="frente"]:checked', f).length ? '' : 'Marque ao menos uma opção, ou "Não sei, quero ajuda para descobrir".'; },
      desc: function () { var v = el('f-desc').value.trim(); return v.length < 20 ? 'Conte um pouco mais: escreva pelo menos 20 caracteres.' : ''; },
      consent: function () { return el('f-consent').checked ? '' : 'Para enviar, é preciso concordar com o uso dos dados.'; }
    };
    var fieldOf = { nome: 'f-nome', email: 'f-email', whats: 'f-whats', empresa: 'f-empresa', servicos: 'f-svc', desc: 'f-desc', consent: 'f-consent' };
    var stepRules = [['nome', 'email', 'whats'], ['empresa', 'servicos', 'desc'], ['consent']];
    function validate(i) {
      var first = null;
      stepRules[i].forEach(function (k) { var m = err(fieldOf[k], rules[k]()); if (m && !first) first = fieldOf[k]; });
      return first;
    }
    function show(i) {
      idx = i;
      steps.forEach(function (s, n) { s.classList.toggle('on', n === i); });
      bars.forEach(function (b, n) { b.classList.toggle('on', n <= i); });
      if (L) L.textContent = 'Etapa ' + (i + 1) + ' de ' + steps.length;
      prev.hidden = i === 0; next.hidden = i === steps.length - 1; send.hidden = i !== steps.length - 1;
    }
    function focusFirst(id) { var n = el(id); if (!n) return; var t = n.matches && n.matches('input,select,textarea,button') ? n : n.querySelector('input,select,textarea'); if (t) t.focus(); }
    next.addEventListener('click', function () { var bad = validate(idx); if (bad) { focusFirst(bad); return; } show(idx + 1); var h = $('h2', steps[idx]); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); } f.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); });
    prev.addEventListener('click', function () { show(idx - 1); });
    $$('input,textarea,select', f).forEach(function (n) {
      n.addEventListener('input', function () { var w = n.closest('.fld,.fm-grp'); if (w && w.classList.contains('err')) { var k = Object.keys(fieldOf).filter(function (x) { return fieldOf[x] === n.id || (n.name === 'frente' && x === 'servicos'); })[0]; if (k && !rules[k]()) err(fieldOf[k], ''); } });
    });
    el('f-whats').addEventListener('input', function () {
      var d = this.value.replace(/\D/g, '');
      if (d.length > 11) { this.value = '+' + d.slice(0, 13); return; }
      var cut = d.length > 10 ? 7 : 6;
      this.value = d.length <= 2 ? d : d.length <= 6 ? '(' + d.slice(0, 2) + ') ' + d.slice(2) : '(' + d.slice(0, 2) + ') ' + d.slice(2, cut) + '-' + d.slice(cut);
    });

    function state(s, announce) { f.setAttribute('data-state', s); if (announce && live) live.textContent = announce; }
    function briefing(p) {
      return ['Pedido de diagnóstico SOMOSTRAX', 'Nome: ' + p.nome, 'Empresa: ' + p.empresa, 'Segmento: ' + (p.segmento || '-'), 'Equipe: ' + (p.porte || '-'),
        'E-mail: ' + p.email, 'WhatsApp: ' + p.whatsapp, 'O que mais pesa: ' + p.frentes.join(', '), 'Quando começar: ' + (p.inicio || '-'), '', p.descricao].join('\n');
    }
    function collect() {
      var q = {}; try { new URLSearchParams(W.location.search).forEach(function (v, k) { if (/^utm_/.test(k)) q[k] = v; }); } catch (e) {}
      return {
        origem: 'site-somostrax', formulario: 'diagnostico', pagina: W.location.pathname, enviadoEm: new Date().toISOString(), referrer: D.referrer || '',
        nome: el('f-nome').value.trim(), email: el('f-email').value.trim(), whatsapp: el('f-whats').value.trim(),
        empresa: el('f-empresa').value.trim(), segmento: el('f-segmento').value, porte: el('f-porte').value,
        frentes: $$('input[name="frente"]:checked', f).map(function (i) { return i.nextElementSibling.textContent.trim(); }),
        descricao: el('f-desc').value.trim(), inicio: el('f-prazo').value,
        consentimento: { aceito: true, texto: $('label[for="f-consent"]', f) ? $('label[for="f-consent"]', f).textContent.trim() : 'Concordo com o tratamento dos meus dados.', em: new Date().toISOString() },
        utm: q
      };
    }
    function rateOk() {
      var n = parseInt(store('stx_try') || '0', 10), t = parseInt(store('stx_try_t') || '0', 10), now = Date.now();
      if (now - t > 600000) { n = 0; }
      if (n >= 4) return false;
      store('stx_try', String(n + 1)); store('stx_try_t', String(t && now - t <= 600000 ? t : now)); return true;
    }
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      for (var i = 0; i < steps.length; i++) { var bad = validate(i); if (bad) { show(i); focusFirst(bad); return; } }
      // proteção básica contra spam: honeypot + tempo mínimo + limite de tentativas
      if (el('f-site').value || Date.now() - t0 < 3000) { state('error', 'Não foi possível enviar.'); setErrText('Não conseguimos validar o envio. Recarregue a página e tente de novo.'); return; }
      if (!rateOk()) { state('error', 'Muitas tentativas.'); setErrText('Muitas tentativas seguidas. Aguarde alguns minutos ou fale com a gente pelo WhatsApp.'); return; }
      var p = collect(); lastPayload = p; wireOut(p);
      var url = String(CFG.FORM_ENDPOINT || '').trim();
      if (!url) { state('unconfigured', 'O envio ainda não está conectado. Nada foi enviado.'); track('diagnostico_sem_destino'); f.scrollIntoView({ block: 'start' }); return; }
      state('sending', 'Enviando…'); send.disabled = true; send.querySelector('span').textContent = 'Enviando…';
      var ctl = ('AbortController' in W) ? new AbortController() : null, to = setTimeout(function () { if (ctl) ctl.abort(); }, 15000);
      fetch(url, { method: CFG.FORM_METHOD || 'POST', headers: Object.assign({ 'Content-Type': 'application/json' }, CFG.FORM_HEADERS || {}), body: JSON.stringify(p), signal: ctl ? ctl.signal : undefined })
        .then(function (r) { clearTimeout(to); if (!r.ok) throw new Error('HTTP ' + r.status); state('success', 'Pedido enviado.'); track('diagnostico_enviado'); f.scrollIntoView({ block: 'start' }); })
        .catch(function (er) { clearTimeout(to); state('error', 'Falha no envio.'); setErrText(er && er.name === 'AbortError' ? 'O servidor demorou demais para responder. Seus dados continuam aqui.' : 'Não foi possível enviar agora. Seus dados continuam aqui.'); track('diagnostico_erro'); })
        .then(function () { send.disabled = false; send.querySelector('span').textContent = 'Enviar pedido'; });
    });
    function setErrText(t) { var n = $('[data-err-text]', f); if (n) n.textContent = t; }
    function wireOut(p) {
      var txt = briefing(p), num = String(CFG.WHATSAPP_NUMBER || '').replace(/\D/g, ''), mail = String(CFG.CONTACT_EMAIL || '');
      $$('[data-wa-out]', f).forEach(function (a) { var ok = /^\d{10,15}$/.test(num); a.hidden = !ok; if (ok) { a.href = 'https://wa.me/' + num + '?text=' + encodeURIComponent(txt); a.target = '_blank'; a.rel = 'noopener'; } });
      $$('[data-mail-out]', f).forEach(function (a) { var ok = /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(mail); a.hidden = !ok; if (ok) a.href = 'mailto:' + mail + '?subject=' + encodeURIComponent('Pedido de diagnóstico SOMOSTRAX') + '&body=' + encodeURIComponent(txt); });
    }
    $$('[data-copy]', f).forEach(function (b) { b.addEventListener('click', function () {
      var txt = lastPayload ? briefing(lastPayload) : '';
      function fb() { var ta = D.createElement('textarea'); ta.value = txt; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;left:-9999px;top:0'; D.body.appendChild(ta); ta.select(); var ok = false; try { ok = D.execCommand('copy'); } catch (e) {} D.body.removeChild(ta); toast(ok ? 'Pedido copiado.' : 'Não foi possível copiar. Selecione o texto manualmente.'); }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(function () { toast('Pedido copiado.'); }, fb); else fb();
    }); });
    $$('[data-back]', f).forEach(function (b) { b.addEventListener('click', function () { state('idle'); show(steps.length - 1); }); });
    $$('[data-new]', f).forEach(function (b) { b.addEventListener('click', function () { f.reset(); $$('.fld.err', f).forEach(function (w) { w.classList.remove('err'); }); t0 = Date.now(); state('idle'); show(0); }); });

    // pré-preenchimento por ?frente= e ?cenario=
    try {
      var qs = new URLSearchParams(W.location.search), sv = (qs.get('frente') || '').split(',').filter(Boolean), cen = qs.get('cenario');
      var map = W.STX_SCN || {};
      if (cen && map[cen]) { sv = sv.concat(map[cen].fronts); if (!el('f-desc').value) el('f-desc').value = map[cen].seed; }
      sv.forEach(function (s) { var c = $('input[name="frente"][value="' + s + '"]', f); if (c) c.checked = true; });
    } catch (e) {}
    show(0); state('idle');
  }

  function init() {
    root.classList.add('js');
    transitions(); chrome(); menuInit(); reveals(); siteBits(); contactForm();
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', init); else init();
})();
