/* Fair Cape Finance — shared interactions
   Everything here is progressive: the site reads and works without JavaScript. */
(function () {
  'use strict';

  var $ = function (id) { return document.getElementById(id); };
  var root = document.documentElement;
  var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  function store(key, value) {
    try {
      if (value === undefined) return localStorage.getItem(key);
      localStorage.setItem(key, value);
    } catch (e) { return null; }
  }

  /* ---------- Reading preferences: larger text & high contrast ---------- */
  var statusEl = $('reading-status');
  var labels = {
    'large-text': ['Larger text', 'Standard text'],
    'high-contrast': ['High contrast', 'Standard contrast']
  };

  function syncPreference(key) {
    var on = root.classList.contains(key);
    document.querySelectorAll('[data-pref="' + key + '"]').forEach(function (button) {
      button.setAttribute('aria-pressed', String(on));
      var state = button.querySelector('.state');
      if (state) state.textContent = on ? 'On' : 'Off';
    });
  }

  function setPreference(key, on) {
    root.classList.toggle(key, on);
    store('faircape-' + key, String(on));
    syncPreference(key);
  }

  Object.keys(labels).forEach(function (key) {
    syncPreference(key);
  });

  document.querySelectorAll('[data-pref]').forEach(function (button) {
    button.addEventListener('click', function () {
      var key = button.dataset.pref;
      var on = !root.classList.contains(key);
      setPreference(key, on);
      if (statusEl) statusEl.textContent = labels[key][0] + (on ? ' switched on' : ' switched off');
    });
  });

  /* ---------- Read aloud (browser speech) ---------- */
  var readButtons = document.querySelectorAll('[data-read-aloud]');
  if ('speechSynthesis' in window && readButtons.length) {
    var reading = false;

    var updateRead = function () {
      readButtons.forEach(function (button) {
        button.hidden = false;
        button.setAttribute('aria-pressed', String(reading));
        var label = button.querySelector('.label') || button;
        label.textContent = reading ? 'Stop reading' : 'Read this page aloud';
        var state = button.querySelector('.state');
        if (state) state.textContent = reading ? 'On' : 'Off';
      });
    };

    var stopReading = function () {
      window.speechSynthesis.cancel();
      reading = false;
      updateRead();
    };

    var startReading = function () {
      var main = document.querySelector('main');
      var chunks = (main.innerText || '').match(/[^.!?\n]+[.!?]*/g) || [];
      var index = 0;
      reading = true;
      updateRead();
      var speakNext = function () {
        if (!reading || index >= chunks.length) { stopReading(); return; }
        var text = chunks[index++].trim();
        if (!text) { speakNext(); return; }
        var utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = 'en-ZA';
        utterance.rate = 0.9;
        utterance.onend = speakNext;
        utterance.onerror = function () {
          stopReading();
          if (statusEl) statusEl.textContent = 'Read aloud is unavailable in this browser.';
        };
        window.speechSynthesis.speak(utterance);
      };
      speakNext();
    };

    readButtons.forEach(function (button) {
      button.addEventListener('click', function () { reading ? stopReading() : startReading(); });
    });
    window.addEventListener('pagehide', stopReading);
    updateRead();
  }

  /* ---------- Opening intro (home page, once per visit) ---------- */
  var intro = $('intro');
  function revealHero() { root.classList.add('hero-ready'); }

  if (intro && !root.classList.contains('no-intro')) {
    var finished = false;
    var finishIntro = function (fast) {
      if (finished) return;
      finished = true;
      try { sessionStorage.setItem('fcf-intro', '1'); } catch (e) {}
      if (fast) intro.classList.add('is-leaving');
      root.classList.add('intro-done');
      setTimeout(revealHero, fast ? 350 : 250);
      setTimeout(function () { intro.remove(); }, 1100);
      document.removeEventListener('keydown', onKey);
    };
    var onKey = function () { finishIntro(true); };
    intro.addEventListener('click', function () { finishIntro(true); });
    document.addEventListener('keydown', onKey);
    intro.addEventListener('animationend', function (event) {
      if (event.target === intro) finishIntro(false);
    });
    setTimeout(function () { finishIntro(false); }, 4800); // safety net
  } else {
    if (intro) intro.remove();
    requestAnimationFrame(revealHero);
  }

  /* ---------- Header shadow once the page scrolls ---------- */
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 10); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Scroll reveals ---------- */
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reducedMotion.matches) {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { revealObserver.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- Statement: words light up as you scroll ---------- */
  document.querySelectorAll('[data-light-words]').forEach(function (block) {
    if (reducedMotion.matches) return;
    var words = [];
    var wrap = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            var span = document.createElement('span');
            span.className = 'w';
            span.textContent = part;
            words.push(span);
            frag.appendChild(span);
          });
          node.replaceChild(frag, child);
        } else if (child.nodeType === 1) {
          wrap(child);
        }
      });
    };
    wrap(block);
    block.classList.add('lighting');
    var update = function () {
      var rect = block.getBoundingClientRect();
      var vh = window.innerHeight;
      var progress = (vh * 0.85 - rect.top) / (rect.height + vh * 0.35);
      progress = Math.max(0, Math.min(1, progress));
      var count = Math.round(progress * words.length);
      words.forEach(function (w, i) { w.classList.toggle('lit', i < count); });
    };
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  });

  /* ---------- Voyage chart: the yacht sails the course as you scroll ---------- */
  var course = $('course-progress');
  var chartBoat = $('chart-boat');
  if (course && chartBoat && course.getTotalLength) {
    var chartEl = course.ownerSVGElement;
    var total = course.getTotalLength();
    var placeBoat = function (progress) {
      var len = Math.max(0.001, progress) * total;
      var pt = course.getPointAtLength(len);
      var ahead = course.getPointAtLength(Math.min(total, len + 4));
      var angle = Math.atan2(ahead.y - pt.y, ahead.x - pt.x) * 180 / Math.PI;
      chartBoat.setAttribute('transform', 'translate(' + pt.x.toFixed(1) + ' ' + pt.y.toFixed(1) + ') rotate(' + (angle * 0.25).toFixed(1) + ')');
      course.style.strokeDashoffset = String(1 - progress);
    };
    if (reducedMotion.matches) {
      placeBoat(1);
    } else {
      var sailChart = function () {
        var rect = chartEl.getBoundingClientRect();
        var vh = window.innerHeight;
        var progress = (vh * 0.9 - rect.top) / (vh * 0.55 + rect.height * 0.5);
        placeBoat(Math.max(0, Math.min(1, progress)));
      };
      window.addEventListener('scroll', sailChart, { passive: true });
      window.addEventListener('resize', sailChart);
      sailChart();
    }
  }

  /* ---------- Sailing films: muted, pausable, play only while on screen ---------- */
  document.querySelectorAll('[data-film]').forEach(function (film) {
    var section = film.closest('section');
    var toggle = section && section.querySelector('[data-film-toggle]');
    var status = section && section.querySelector('[data-film-status]');
    if (!toggle) return;
    toggle.hidden = false;
    var manuallyPaused = false;
    var visible = false;
    var update = function () {
      toggle.textContent = film.paused ? 'Play sailing film' : 'Pause sailing film';
      film.classList.toggle('is-playing', !film.paused);
    };
    var play = function () {
      if (!film.src) film.src = film.dataset.src;
      film.muted = true;
      var attempt = film.play();
      if (attempt && attempt.then) {
        attempt.then(update).catch(function () {
          update();
          if (status) status.textContent = 'The film could not play. The sailing photograph remains visible.';
        });
      }
    };
    toggle.addEventListener('click', function () {
      if (film.paused) { manuallyPaused = false; play(); } else { manuallyPaused = true; film.pause(); }
    });
    film.addEventListener('pause', update);
    film.addEventListener('playing', update);
    film.addEventListener('error', function () {
      film.classList.remove('is-playing');
      toggle.textContent = 'Retry sailing film';
      if (status) status.textContent = 'Film unavailable. Showing the sailing photograph.';
    });
    var saveData = navigator.connection && navigator.connection.saveData;
    var autoplay = !reducedMotion.matches && !saveData && window.innerWidth > 760;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
        if (!visible) film.pause();
        else if (autoplay && !manuallyPaused) play();
      }, { threshold: 0.15 }).observe(section);
    } else if (autoplay) {
      play();
    }
    document.addEventListener('visibilitychange', function () { if (document.hidden) film.pause(); });
    if (reducedMotion.addEventListener) reducedMotion.addEventListener('change', function (e) { if (e.matches) film.pause(); });
    update();
  });

  /* ---------- Headline rotator: investments, tax, will, retirement ---------- */
  document.querySelectorAll('[data-rotator]').forEach(function (rot) {
    var words = rot.querySelectorAll('.rot-word');
    if (words.length < 2 || reducedMotion.matches) return;
    var i = 0;
    setInterval(function () {
      if (document.hidden) return;
      var current = words[i];
      i = (i + 1) % words.length;
      var next = words[i];
      current.classList.remove('is-on');
      current.classList.add('is-off');
      next.classList.remove('is-off');
      next.classList.add('is-on');
      setTimeout(function () { current.classList.remove('is-off'); }, 750);
    }, 2600);
  });

  /* ---------- Floating "Book a conversation" button ---------- */
  var floatCta = document.querySelector('.float-cta');
  if (floatCta) {
    var onContactPage = /contact\.html$/.test(location.pathname);
    if (onContactPage) {
      floatCta.remove();
    } else {
      var footerEl = document.querySelector('.site-footer');
      var footerVisible = false;
      if ('IntersectionObserver' in window && footerEl) {
        new IntersectionObserver(function (entries) { footerVisible = entries[0].isIntersecting; toggleFloat(); }).observe(footerEl);
      }
      var toggleFloat = function () {
        var show = window.scrollY > window.innerHeight * 0.9 && !footerVisible;
        floatCta.classList.toggle('show', show);
        floatCta.tabIndex = show ? 0 : -1;
      };
      window.addEventListener('scroll', toggleFloat, { passive: true });
      toggleFloat();
    }
  }

  /* ---------- Compound growth calculator ---------- */
  var money = function (n) {
    return new Intl.NumberFormat('en-ZA', { style: 'currency', currency: 'ZAR', maximumFractionDigits: 0 }).format(n);
  };
  function calculate() {
    var monthly = +$('monthly').value;
    var years = +$('years').value;
    var rate = +$('rate').value / 1200;
    var total = 0;
    var points = [0];
    for (var i = 1; i <= years * 12; i++) {
      total = total * (1 + rate) + monthly;
      if (i % 12 === 0) points.push(total);
    }
    var principal = monthly * years * 12;
    $('monthly-out').textContent = money(monthly);
    $('years-out').textContent = years + (years === 1 ? ' year' : ' years');
    $('rate-out').textContent = $('rate').value + '%';
    $('total').textContent = money(total);
    $('contributions').textContent = money(principal);
    $('earned').textContent = money(total - principal);
    var coords = points.map(function (v, idx) { return (idx / years * 500) + ',' + (105 - v / total * 100); });
    $('growth-line').setAttribute('d', 'M' + coords.join(' L'));
    $('area').setAttribute('d', 'M0,105 L' + coords.join(' L') + ' L500,105 Z');
    $('principal-line').setAttribute('d', 'M0,105 L500,' + (105 - principal / total * 100));
    $('chart').setAttribute('aria-label', 'Over ' + years + ' years, contributions total ' + money(principal) +
      ', with an illustrative accumulated value of ' + money(total) + '.');
  }
  if ($('monthly')) {
    ['monthly', 'years', 'rate'].forEach(function (id) { $(id).addEventListener('input', calculate); });
    calculate();
  }

  /* ---------- Print buttons & footer year ---------- */
  document.querySelectorAll('.print-button').forEach(function (button) {
    button.addEventListener('click', function () { window.print(); });
  });
  if ($('year')) $('year').textContent = new Date().getFullYear();
})();
