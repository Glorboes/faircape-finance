/* Fair Cape Finance — shared interactions
   Everything here is progressive: the site reads and works without JavaScript. */
(function () {
  'use strict';

  var $ = function (id) { return document.getElementById(id); };
  var root = document.documentElement;
  var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------- Listen to this article (browser speech) ---------- */
  var statusEl = $('reading-status');
  var readButtons = document.querySelectorAll('[data-read-aloud]');
  if ('speechSynthesis' in window && readButtons.length) {
    var reading = false;

    var updateRead = function () {
      readButtons.forEach(function (button) {
        button.hidden = false;
        button.setAttribute('aria-pressed', String(reading));
        var label = button.querySelector('.label') || button;
        label.textContent = reading ? 'Stop listening' : (button.dataset.label || 'Listen to this page');
      });
    };

    var stopReading = function () {
      window.speechSynthesis.cancel();
      reading = false;
      updateRead();
    };

    var startReading = function (button) {
      var target = document.querySelector(button.dataset.readTarget || 'main') || document.querySelector('main');
      var heading = document.querySelector('h1');
      var text = (heading ? heading.innerText + '. ' : '') + (target.innerText || '');
      var chunks = text.match(/[^.!?\n]+[.!?]*/g) || [];
      var index = 0;
      reading = true;
      updateRead();
      if (statusEl) statusEl.textContent = 'Reading aloud. Press the button again to stop.';
      var speakNext = function () {
        if (!reading || index >= chunks.length) { stopReading(); return; }
        var part = chunks[index++].trim();
        if (!part) { speakNext(); return; }
        var utterance = new SpeechSynthesisUtterance(part);
        utterance.lang = 'en-ZA';
        utterance.rate = 0.9;
        utterance.onend = speakNext;
        utterance.onerror = function () {
          stopReading();
          if (statusEl) statusEl.textContent = 'Listening is unavailable in this browser.';
        };
        window.speechSynthesis.speak(utterance);
      };
      speakNext();
    };

    readButtons.forEach(function (button) {
      button.addEventListener('click', function () { reading ? stopReading() : startReading(button); });
    });
    window.addEventListener('pagehide', stopReading);
    updateRead();
  }

  /* ---------- Article reading progress & contents highlight ---------- */
  var progress = document.querySelector('.read-progress span');
  var articleBody = $('article-body');
  if (progress && articleBody) {
    var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
    var sections = tocLinks.map(function (link) { return document.getElementById(link.getAttribute('href').slice(1)); });
    var ticking = false;
    var onRead = function () {
      ticking = false;
      var rect = articleBody.getBoundingClientRect();
      var total = rect.height - window.innerHeight * 0.6;
      var done = Math.min(1, Math.max(0, (window.innerHeight * 0.4 - rect.top) / Math.max(total, 1)));
      progress.style.setProperty('--progress', done.toFixed(3));
      var current = -1;
      sections.forEach(function (section, i) {
        if (section && section.getBoundingClientRect().top < window.innerHeight * 0.35) current = i;
      });
      tocLinks.forEach(function (link, i) {
        link.classList.toggle('is-current', i === current);
        if (i === current) link.setAttribute('aria-current', 'location'); else link.removeAttribute('aria-current');
      });
    };
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(onRead); }
    }, { passive: true });
    onRead();
  }

  /* ---------- Articles: filter by topic ---------- */
  var chips = document.querySelectorAll('.chip[data-filter]');
  if (chips.length) {
    var cards = document.querySelectorAll('#post-grid .post-card');
    var featured = document.querySelector('[data-featured]');
    var filterStatus = $('filter-status');
    var empty = $('filter-empty');
    var applyFilter = function (cat) {
      var shown = 0;
      cards.forEach(function (card) {
        var match = cat === 'all' ? !card.classList.contains('is-featured') : card.dataset.cat === cat;
        card.hidden = !match;
        if (match) { shown++; card.classList.add('in'); }
      });
      if (featured) featured.hidden = cat !== 'all';
      if (empty) empty.hidden = shown > 0 || cat === 'all';
      chips.forEach(function (chip) { chip.setAttribute('aria-pressed', String(chip.dataset.filter === cat)); });
      return shown + (cat === 'all' && featured ? 1 : 0);
    };
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        var count = applyFilter(chip.dataset.filter);
        if (filterStatus) filterStatus.textContent = 'Showing ' + count + (count === 1 ? ' article' : ' articles') +
          (chip.dataset.filter === 'all' ? '' : ' about ' + chip.textContent.replace('✓', '').trim());
      });
    });
    applyFilter('all');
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

  /* ---------- Booking form ----------
     To switch on online booking, put a form-service URL (for example a Formspree
     form endpoint) in the form's data-endpoint attribute on contact.html. If the
     service needs an access key, add it as data-access-key. */
  var bookingForm = $('booking-form');
  if (bookingForm) {
    var endpoint = (bookingForm.dataset.endpoint || '').trim();
    var notLive = $('booking-not-live');
    var errorBox = $('booking-errors');
    var done = $('booking-done');
    var submitBtn = bookingForm.querySelector('button[type=submit]');
    var submitted = false;
    if (endpoint) {
      bookingForm.action = endpoint;
      if (notLive) notLive.hidden = true;
    }

    // Pre-tick a topic when arriving from a service page, e.g. contact.html?topic=tax#book
    var topicParam = new URLSearchParams(location.search).get('topic');
    if (topicParam) {
      var match = bookingForm.querySelector('input[data-topic="' + topicParam.replace(/[^a-z]/g, '') + '"]');
      if (match) match.checked = true;
    }
    var dateInput = $('bk-date');
    if (dateInput) {
      var today = new Date();
      dateInput.min = new Date(today.getTime() - today.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
    }

    var checks = [
      { id: 'bk-name', test: function () { return $('bk-name').value.trim().length > 1; } },
      { id: 'bk-phone', test: function () { return $('bk-phone').value.replace(/\D/g, '').length >= 9; } },
      { id: 'bk-email', test: function () { var e = $('bk-email'); return !e.value.trim() || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e.value.trim()); } },
      { id: 'bk-topics', test: function () { return !!bookingForm.querySelector('input[name=topics]:checked'); } },
      { id: 'bk-consent', test: function () { return $('bk-consent').checked; } }
    ];

    var validate = function (showSummary) {
      var problems = [];
      checks.forEach(function (c) {
        var ok = c.test();
        var el = $(c.id);
        var err = $(c.id + '-err');
        el.setAttribute('aria-invalid', String(!ok));
        if (err) err.hidden = ok;
        if (!ok) problems.push({ id: c.id, text: err ? err.textContent : 'Please check this question.' });
      });
      if (showSummary) {
        var list = errorBox.querySelector('ul');
        list.innerHTML = '';
        problems.forEach(function (p) {
          var li = document.createElement('li');
          var a = document.createElement('a');
          a.href = '#' + p.id;
          a.textContent = p.text;
          a.addEventListener('click', function (e) {
            e.preventDefault();
            var target = $(p.id);
            var focusable = target.matches('fieldset') ? target.querySelector('input') : target;
            target.scrollIntoView({ block: 'center' });
            focusable.focus();
          });
          li.appendChild(a);
          list.appendChild(li);
        });
        errorBox.hidden = problems.length === 0;
      }
      return problems.length === 0;
    };

    bookingForm.addEventListener('input', function () { if (submitted) validate(false); });
    bookingForm.addEventListener('change', function () { if (submitted) validate(false); });

    var showDone = function (title, text, sent) {
      $('booking-again').textContent = sent ? 'Make another request' : 'Back to the form';
      $('booking-done-title').textContent = title;
      $('booking-done-text').textContent = text;
      bookingForm.hidden = true;
      if (notLive) notLive.hidden = true;
      errorBox.hidden = true;
      done.hidden = false;
      done.scrollIntoView({ block: 'center' });
      done.focus();
    };

    $('booking-again').addEventListener('click', function () {
      done.hidden = true;
      bookingForm.hidden = false;
      if (notLive && !endpoint) notLive.hidden = false;
      $('bk-name').focus();
    });

    bookingForm.addEventListener('submit', function (e) {
      e.preventDefault();
      submitted = true;
      if (!validate(true)) {
        errorBox.scrollIntoView({ block: 'center' });
        errorBox.focus();
        return;
      }
      var firstName = $('bk-name').value.trim().split(/\s+/)[0];
      var contactBy = (bookingForm.querySelector('input[name=contact_by]:checked') || {}).value || 'phone';
      if ($('bk-website').value) { // spam trap filled in: quietly do nothing
        showDone('Thank you.', 'Your request has been received.');
        return;
      }
      if (!endpoint) {
        showDone('Thank you, ' + firstName + '. Your details are complete, but online booking isn\'t switched on yet.',
          'Nothing has been sent from this page. Please check back soon, or visit us at Howard Centre in Pinelands. Your answers are still in the form if you go back.');
        return;
      }
      var data = new FormData(bookingForm);
      data.set('topics', Array.prototype.map.call(bookingForm.querySelectorAll('input[name=topics]:checked'), function (i) { return i.value; }).join(', '));
      data.delete('website');
      if (bookingForm.dataset.accessKey) data.set('access_key', bookingForm.dataset.accessKey);
      data.set('_subject', 'New booking request from ' + $('bk-name').value.trim());
      submitBtn.disabled = true;
      submitBtn.textContent = 'Sending your request…';
      fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (res) {
          if (!res.ok) throw new Error('Request failed');
          bookingForm.reset();
          showDone('Thank you, ' + firstName + '. Your request is on its way.',
            'We\'ll contact you ' + ({ 'Phone call': 'by phone', 'WhatsApp': 'on WhatsApp', 'Email': 'by email' }[contactBy] || 'soon') + ' to agree a time for your first conversation.', true);
        })
        .catch(function () {
          errorBox.querySelector('h3').textContent = 'Sorry, your request couldn\'t be sent';
          errorBox.querySelector('ul').innerHTML = '<li>Please check your internet connection and try again in a moment. Your answers have been kept.</li>';
          errorBox.hidden = false;
          errorBox.focus();
        })
        .then(function () {
          submitBtn.disabled = false;
          submitBtn.textContent = 'Request my conversation';
        });
    });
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
