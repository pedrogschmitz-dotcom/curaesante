/* Curae Santé · movimento do site (GSAP + ScrollTrigger + Lenis) */
/* Carrossel infinito (fotos em sequência e textos numerados) */
(function () {
  const RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const pad = n => String(n).padStart(2, '0');
  const PATH = location.pathname;
  const JULIA = /julia|emagrec|menopausa|investigacao-metabolica|metabolismo-feminino|canetas|obesidade|sanfona|pos-parto|massa-muscular|compulsao|lipedema|insulina|pre-diabetes|gordura-no-figado|colesterol|acido-urico|hipotireoidismo|cansaco|ovario|perimenopausa|reposicao-hormonal|libido|check-up|esportiv|corredores|triatletas|musculacao|ganhar-musculo|nutricao-para-provas|atleta|energia-no-esporte|overtraining|anabolizantes/.test(PATH);
  const HOME = PATH === '/' || PATH === '/index.html';
  const I = n => '/s/img/' + n + '.webp';
  const POOL = JULIA ? [
    [/escuta|conversa|consulta|avalia|hist/i, ['dra-julia', 'consultorio']],
    [/exame|investiga|laborat/i, ['proc/metabolica', 'proc/metabolismo-feminino']],
    [/plano|aliment|tratamento|conjunto|decis|inicio|início|prote|manuten/i, ['proc/emagrecimento', 'proc/menopausa']],
    [/retorno|acompanha|cuidado|efeito/i, ['recepcao', 'consultorio']],
    [/./, ['consultorio', 'recepcao', 'dra-julia']]
  ] : HOME ? [
    [/tempo|consulta/i, ['consultorio']], [/escuta/i, ['recepcao']], [/investiga/i, ['equipamento']], [/plano/i, ['fachada']], [/./, ['pele']]
  ] : [
    [/escuta|conversa|consulta|avalia|hist/i, ['pedro-mesa', 'pedro-jaleco-mesa']],
    [/exame|investiga|diagn/i, ['pedro-wood-luz', 'pedro-estudo']],
    [/explica|plano|planej|escolha|técnica/i, ['pedro-espelho', 'pedro-toxina']],
    [/aplica|procedimento|retirada|anestesia|sess/i, ['pedro-cirurgia', 'pedro-toxina']],
    [/retorno|acompanha|cuidado|efeito|casa/i, ['pedro-sorriso', 'pedro-terno-mesa']],
    [/./, ['pedro-curae', 'pedro-mesa', 'consultorio']]
  ];
  function stepImg(title, used) {
    for (const [re, arr] of POOL) if (re.test(title)) { const pick = arr.find(a => !used.has(a)) || arr[0]; used.add(pick); return pick; }
  }
  function build(el) {
    const isSteps = el.classList.contains('steps');
    const items = [...el.children].filter(c => !c.classList.contains('fill'));
    if (items.length < 2) return;
    const kind = el.dataset.carr || (isSteps ? 'step' : 'txt');
    el.querySelectorAll(':scope > .fill').forEach(f => f.remove());
    el.removeAttribute('data-stagger');
    el.classList.remove('steps', 'g2', 'g3', 'g4'); el.classList.add('carr', 'carr-' + kind);
    el.style.gridTemplateColumns = '';
    const vp = document.createElement('div'); vp.className = 'carr-vp';
    const tr = document.createElement('div'); tr.className = 'carr-tr'; vp.appendChild(tr);
    const used = new Set();
    items.forEach((it, i) => {
      const sl = document.createElement('div'); sl.className = 'carr-sl';
      if (isSteps) {
        const h = it.querySelector('h3'); const src = it.dataset.img || stepImg(h ? h.textContent : '', used);
        const fig = document.createElement('div'); fig.className = 'carr-img';
        fig.innerHTML = '<img loading="lazy" alt="" src="' + I(src) + '">';
        const n = document.createElement('span'); n.className = 'carr-n'; n.textContent = 'Etapa ' + pad(i + 1);
        const tx = document.createElement('div'); tx.className = 'carr-tx'; tx.append(n, ...it.childNodes);
        it.append(fig, tx); it.classList.add('on', 'carr-step');
      }
      sl.appendChild(it); tr.appendChild(sl);
    });
    const nav = document.createElement('div'); nav.className = 'carr-nav';
    nav.innerHTML = '<button type="button" class="carr-b" aria-label="Anterior">←</button><span class="carr-c"></span><div class="carr-dots"></div><button type="button" class="carr-b" aria-label="Próximo">→</button>';
    el.replaceChildren(vp, nav);
    const dots = nav.querySelector('.carr-dots'), cnt = nav.querySelector('.carr-c');
    const n = items.length; let i = 0, timer = null, hover = false, vis = false;
    const per = () => { if (kind === 'step') return 1; const w = innerWidth; const k = kind === 'foto' ? (w < 700 ? 1 : w < 1000 ? 2 : 3) : (w < 700 ? 1 : w < 1100 ? 2 : 3); return Math.min(k, n); };
    const maxI = () => n - per();
    items.forEach((_, k) => { const d = document.createElement('button'); d.type = 'button'; d.setAttribute('aria-label', 'Ir para ' + (k + 1)); d.onclick = () => go(k, true); dots.appendChild(d); });
    function layout() { el.style.setProperty('--per', per()); go(Math.min(i, maxI()), false, true); }
    function go(k, user, instant) {
      const m = maxI();
      i = k > m ? 0 : k < 0 ? m : k;            // infinito: acabou, volta ao início
      const sl = tr.children[0]; const step = sl.getBoundingClientRect().width + parseFloat(getComputedStyle(tr).columnGap || 0);
      tr.style.transition = instant ? 'none' : '';
      [...tr.children].forEach((c, k2) => c.classList.toggle('cur', k2 === i));
      tr.style.transform = `translate3d(${-i * step}px,0,0)`;
      [...dots.children].forEach((d, k2) => d.classList.toggle('on', k2 >= i && k2 < i + per()));
      cnt.textContent = pad(i + 1) + ' / ' + pad(n);
      if (user) restart();
    }
    function restart() { clearInterval(timer); if (!RM) timer = setInterval(() => { if (!hover && vis && !document.hidden) go(i + 1); }, kind === 'foto' ? 4200 : 5200); }
    nav.firstChild.onclick = () => go(i - 1, true);
    nav.lastChild.onclick = () => go(i + 1, true);
    el.addEventListener('mouseenter', () => hover = true); el.addEventListener('mouseleave', () => hover = false);
    let x0 = null, y0 = null;
    vp.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; hover = true; }, { passive: true });
    vp.addEventListener('touchend', e => { hover = false; if (x0 == null) return; const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) go(i + (dx < 0 ? 1 : -1), true); x0 = null; });
    el.tabIndex = 0; el.addEventListener('keydown', e => { if (e.key === 'ArrowRight') go(i + 1, true); if (e.key === 'ArrowLeft') go(i - 1, true); });
    if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(x => vis = x.isIntersecting), { threshold: .25 }).observe(el); else vis = true;
    addEventListener('resize', layout); layout(); restart();
  }
  document.querySelectorAll('[data-carr], .steps').forEach(build);
})();

(function () {
  const doc = document.documentElement;
  doc.classList.remove('no-js');
  // sempre abrir a página no topo (exceto quando o link aponta para uma seção)
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  const toTop = () => { if (location.hash) return; window.scrollTo(0, 0); if (window.__lenis) window.__lenis.scrollTo(0, { immediate: true, force: true }); };
  toTop(); window.addEventListener('pageshow', () => { toTop(); requestAnimationFrame(toTop); setTimeout(toTop, 60); setTimeout(toTop, 300); });
  const RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (RM) doc.classList.add('rm');

  // menu do celular
  const burger = document.querySelector('.burger');
  if (burger) burger.addEventListener('click', () => {
    const open = !document.body.classList.contains('menu-open');
    document.body.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', open);
  });
  document.querySelectorAll('#mnav a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('menu-open')));

  // filtros (FAQ e blog)
  document.querySelectorAll('[data-filter-group]').forEach(group => {
    const target = document.querySelector(group.dataset.filterGroup);
    group.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
      group.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
      const f = b.dataset.f;
      target.querySelectorAll('[data-cat]').forEach(el => { el.hidden = f !== 'all' && !el.dataset.cat.split(' ').includes(f); });
      if (window.ScrollTrigger) ScrollTrigger.refresh();
    }));
    const want = new URLSearchParams(location.search).get('f');
    const pre = want && group.querySelector(`button[data-f="${want}"]`);
    if (pre) pre.click();
  });

  const pre = document.getElementById('pre');
  const header = document.getElementById('brand');
  const onScroll = () => header && header.classList.toggle('solid', window.scrollY > 80);
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  if (!window.gsap || RM) { if (pre) pre.remove(); return; }
  gsap.registerPlugin(ScrollTrigger);

  // rolagem suave
  if (window.Lenis) {
    const lenis = new Lenis({ lerp: 0.09, smoothWheel: true }); window.__lenis = lenis;
    lenis.on('scroll', ScrollTrigger.update);
    if (!location.hash) lenis.scrollTo(0, { immediate: true });
    gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0);
    document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
      const t = document.querySelector(a.getAttribute('href'));
      if (t) { e.preventDefault(); lenis.scrollTo(t, { offset: -70 }); }
    }));
  }

  function splitWords(el) {
    const walk = node => [...node.childNodes].forEach(n => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(p => {
          if (!p) return;
          if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
          const w = document.createElement('span'); w.className = 'w';
          const i = document.createElement('span'); i.textContent = p; w.appendChild(i); frag.appendChild(w);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && n.tagName !== 'BR') walk(n);
    });
    walk(el); return el.querySelectorAll('.w > span');
  }
  function splitChars(el) {
    const walk = node => [...node.childNodes].forEach(n => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(word => {
          if (!word) return;
          if (/^\s+$/.test(word)) { frag.appendChild(document.createTextNode(' ')); return; }
          const wd = document.createElement('span'); wd.className = 'wd';
          [...word].forEach(c => { const w = document.createElement('span'); w.className = 'w'; const i = document.createElement('span'); i.textContent = c; w.appendChild(i); wd.appendChild(w); });
          frag.appendChild(wd);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && n.tagName !== 'BR') walk(n);
    });
    walk(el); return el.querySelectorAll('.w > span');
  }

  // entrada: hero (início) ou cabeçalho de página
  const h1 = document.querySelector('.hero h1, .phead h1, .prof-hero h1');
  const tl = gsap.timeline({ defaults: { ease: 'power4.out' } });
  let t0 = .1;
  let seen = false; try { seen = sessionStorage.getItem('cs_pre') === '1'; sessionStorage.setItem('cs_pre', '1'); } catch (e) {}
  if (pre && !seen) {
    // abertura "lente": anel dourado se desenha, mostra o consultório e se abre na página
    const R = Math.hypot(innerWidth, innerHeight);
    tl.to('#pre .lz-ring circle', { strokeDashoffset: 0, duration: .8, ease: 'power2.inOut' }, .05)
      .to('#pre .lz-ph', { clipPath: 'circle(50% at 50% 50%)', duration: .6, ease: 'power3.out' }, .4)
      .to('#pre .lz-ph img', { scale: 1.08, duration: 1.6, ease: 'power1.out' }, .4)
      .to('#pre .lz-lg', { opacity: 1, duration: .5, ease: 'power2.out' }, .55)
      .to('#pre .lz-lg', { opacity: 0, duration: .25 }, 1.15)
      .to('#pre', { '--r': R + 'px', duration: .95, ease: 'power3.inOut' }, 1.2)
      .to('#pre .lz-ph, #pre .lz-ring', { scale: 4, opacity: 0, duration: .95, ease: 'power3.inOut' }, 1.2)
      .add(() => pre.remove());
    t0 = 1.45;
  } else if (pre) pre.remove();
  if (h1) {
    const big = h1.closest('.hero, .prof-hero');
    const chars = big ? splitChars(h1) : splitWords(h1);
    const fades = h1.parentElement.querySelectorAll('[data-in]');
    gsap.set(chars, { yPercent: 110 });
    gsap.set(fades, { opacity: 0, y: 24 });
    if (document.querySelector('.hero .bg')) tl.fromTo('.hero .bg', { scale: 1.2 }, { scale: 1, duration: 2.2, ease: 'power3.out' }, t0 - .1);
    tl.to(chars, { yPercent: 0, duration: 1.05, stagger: big ? .035 : .06 }, t0 + .15)
      .to(fades, { opacity: 1, y: 0, duration: .9, stagger: .1 }, t0 + .55);
  }

  if (document.querySelector('.prof-hero')) {
    tl.fromTo('.prof-hero .ph-big', { clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0% 0)', duration: 1.5, ease: 'power4.inOut' }, t0 - .2)
      .fromTo('.prof-hero .ph-big img', { scale: 1.25 }, { scale: 1, duration: 2.2, ease: 'power3.out' }, t0 - .2);
    gsap.to('.prof-hero .ph-big img', { yPercent: 8, ease: 'none', scrollTrigger: { trigger: '.prof-hero', start: 'top top', end: 'bottom top', scrub: true } });
  }
  // hero: parallax e luz
  if (document.querySelector('.hero')) {
    gsap.to('.hero .bg', { yPercent: 14, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });
    gsap.to('.hero .wrap', { yPercent: -24, opacity: 0, ease: 'none', scrollTrigger: { trigger: '.hero', start: '30% top', end: 'bottom top', scrub: true } });
  }
  if (document.getElementById('leak')) gsap.to('#leak', { x: '60vw', y: '30vh', duration: 9, ease: 'sine.inOut', yoyo: true, repeat: -1 });

  // faixa de palavras
  const mq = document.querySelector('.marq .t');
  if (mq) {
    let mx = 0, vel = 0;
    ScrollTrigger.create({ onUpdate: s => { vel = s.getVelocity() / 300; } });
    gsap.ticker.add(() => { const half = mq.scrollWidth / 2; mx -= 1 + Math.abs(vel); vel *= .92; if (-mx >= half) mx += half; mq.style.transform = `translate3d(${mx}px,0,0)`; });
  }

  gsap.utils.toArray('[data-fade]').forEach(el => gsap.from(el, { opacity: 0, y: 36, duration: 1, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 90%' } }));
  gsap.utils.toArray('[data-stagger]').forEach(el => gsap.from(el.children, { opacity: 0, y: 40, duration: .9, ease: 'power3.out', stagger: .09, scrollTrigger: { trigger: el, start: 'top 88%' } }));
  gsap.utils.toArray('[data-split]').forEach(el => {
    const ws = splitWords(el);
    gsap.from(ws, { yPercent: 110, rotate: 3, duration: 1.1, ease: 'power4.out', stagger: .05, scrollTrigger: { trigger: el, start: 'top 88%' } });
  });
  gsap.utils.toArray('[data-clip]').forEach(el => gsap.fromTo(el, { clipPath: 'inset(100% 0 0 0 round 24px)' }, { clipPath: 'inset(0% 0 0 0 round 24px)', duration: 1.4, ease: 'power4.inOut', scrollTrigger: { trigger: el, start: 'top 88%' } }));
  gsap.utils.toArray('[data-par]').forEach(img => gsap.fromTo(img, { yPercent: -7 }, { yPercent: 7, ease: 'none', scrollTrigger: { trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } }));

  // texto que acende
  gsap.utils.toArray('.read').forEach(r => {
    const ws = splitWords(r); ws.forEach(s => s.parentElement.classList.add('rw'));
    gsap.to(r.querySelectorAll('.rw'), { opacity: 1, stagger: .1, ease: 'none', scrollTrigger: { trigger: r, start: 'top 80%', end: 'bottom 50%', scrub: true } });
  });

  // contadores
  gsap.utils.toArray('[data-count]').forEach(el => {
    const o = { v: 0 }, to = +el.dataset.count;
    gsap.to(o, { v: to, duration: 1.8, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 88%' }, onUpdate: () => el.textContent = Math.round(o.v) });
  });

  // trilho horizontal travado (desktop) / empilhado (celular)
  const rail = document.getElementById('rail');
  if (rail && !rail.classList.contains('carr')) {
    const mm = gsap.matchMedia();
    mm.add('(min-width: 861px)', () => {
      const dist = () => rail.scrollWidth - window.innerWidth + 48;
      gsap.to(rail, { x: () => -dist(), ease: 'none', scrollTrigger: { trigger: '#pil', start: 'top top', end: () => '+=' + dist(), pin: true, scrub: 1, invalidateOnRefresh: true } });
    });
    mm.add('(max-width: 860px)', () => {
      rail.style.cssText = 'width:auto;flex-direction:column;padding:0 24px 90px';
      rail.querySelectorAll('.card').forEach(c => { c.style.width = '100%'; c.style.minHeight = '0'; });
      return () => { rail.style.cssText = ''; rail.querySelectorAll('.card').forEach(c => { c.style.width = ''; c.style.minHeight = ''; }); };
    });
  }

  // linha do processo
  document.querySelectorAll('.steps').forEach(st => {
    const fill = st.querySelector('.fill');
    if (fill) gsap.to(fill, { height: '100%', ease: 'none', scrollTrigger: { trigger: st, start: 'top 70%', end: 'bottom 60%', scrub: true } });
    st.querySelectorAll('.s').forEach(s => ScrollTrigger.create({ trigger: s, start: 'top 68%', onEnter: () => s.classList.add('on'), onLeaveBack: () => s.classList.remove('on') }));
  });

  // botões magnéticos
  if (matchMedia('(hover:hover)').matches) document.querySelectorAll('.btn').forEach(b => {
    b.addEventListener('mousemove', e => { const r = b.getBoundingClientRect(); gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * .18, y: (e.clientY - r.top - r.height / 2) * .3, duration: .4 }); });
    b.addEventListener('mouseleave', () => gsap.to(b, { x: 0, y: 0, duration: .6, ease: 'elastic.out(1,.4)' }));
  });

  window.addEventListener('load', () => { toTop(); ScrollTrigger.refresh(); toTop(); });
})();

/* Medição (só liga quando houver IDs em site/config.json) + aviso de cookies */
(function () {
  const C = window.CURAE_CFG || {};
  if (!C.ga4 && !C.metaPixel) return;
  const KEY = 'cs_consent';
  let choice = null; try { choice = localStorage.getItem(KEY); } catch (e) {}
  function load() {
    if (C.ga4 && !window.gtag) {
      const s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + C.ga4; document.head.appendChild(s);
      window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
      gtag('js', new Date()); gtag('config', C.ga4, { anonymize_ip: true });
    }
    if (C.metaPixel && !window.fbq) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments) }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s) }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      fbq('init', C.metaPixel); fbq('track', 'PageView');
    }
  }
  // clique no WhatsApp = conversão
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href*="wa.me"]'); if (!a) return;
    if (window.gtag) gtag('event', 'whatsapp_click', { page_path: location.pathname, link_text: (a.textContent || '').trim().slice(0, 60) });
    if (window.fbq) fbq('track', 'Contact');
  });
  if (choice === 'sim') return load();
  if (choice === 'nao') return;
  const bar = document.createElement('div');
  bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', 'Aviso de cookies');
  bar.className = 'ckbar'; bar.style.cssText = 'position:fixed;left:12px;right:12px;bottom:12px;z-index:95;max-width:560px;margin:0 auto;background:#2A1F14;color:#EAE4DA;border-radius:14px;padding:12px 14px;box-shadow:0 20px 50px rgba(0,0,0,.35);font:15px/1.5 "Hanken Grotesk",system-ui,sans-serif;display:flex;flex-wrap:wrap;gap:12px;align-items:center';
  const ckTxt = innerWidth < 640 ? 'Cookies só para medir visitas. Nenhum dado de saúde.' : 'Usamos cookies para medir as visitas e melhorar o site. Nenhum dado de saúde é coletado.';
  bar.innerHTML = '<span style="flex:1 1 260px">' + ckTxt + '</span><button data-c="nao" style="font:inherit;font-weight:700;background:none;border:1px solid rgba(234,228,218,.4);color:#EAE4DA;border-radius:99px;padding:9px 16px;cursor:pointer">Recusar</button><button data-c="sim" style="font:inherit;font-weight:700;background:#BCA78E;border:0;color:#2A1F14;border-radius:99px;padding:10px 18px;cursor:pointer">Aceitar</button>';
  bar.addEventListener('click', e => { const c = e.target.dataset && e.target.dataset.c; if (!c) return; try { localStorage.setItem(KEY, c); } catch (x) {} bar.remove(); if (c === 'sim') load(); });
  document.body.appendChild(bar);
})();

/* Palavras de impacto: negrito ao rolar (25/11/2026) */
(function () {
  const els = Array.from(document.querySelectorAll('.imp'));
  if (!els.length) return;
  const on = g => g.querySelectorAll('.imp').forEach((e, i) => setTimeout(() => e.classList.add('on'), 150 + i * 220));
  const groups = Array.from(new Set(els.map(e => e.parentElement)));
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) { els.forEach(e => e.classList.add('on')); return; }
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if (!en.isIntersecting) return; on(en.target); io.unobserve(en.target);
  }), { rootMargin: '0px 0px -12% 0px', threshold: 0.25 });
  groups.forEach(g => io.observe(g));
})();

/* Cetim contínuo (07/12/2026): cada seção escura recebe o deslocamento da sua posição na página, então a textura
   (espelhada, sem emenda) continua de uma seção para a outra. Só recalcula quando o layout muda, nunca na rolagem. */
(() => {
  const sel = '.dk,#pil,.ctabox,.phead';
  const ajustar = () => { document.querySelectorAll(sel).forEach(el => { const y = el.getBoundingClientRect().top + scrollY; el.style.setProperty('--cy', (-Math.round(y)) + 'px'); }); };
  let t; const agendar = () => { clearTimeout(t); t = setTimeout(ajustar, 120); };
  ajustar(); addEventListener('load', ajustar); addEventListener('resize', agendar, { passive: true });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(ajustar);
  if (window.ResizeObserver) new ResizeObserver(agendar).observe(document.body);
})();
