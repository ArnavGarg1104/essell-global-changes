document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.menu-toggle');
  const mobile = document.querySelector('#mobile-nav');
  if (toggle && mobile) {
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      mobile.hidden = !open;
    });
    mobile.addEventListener('keydown', event => {
      if (event.key === 'Escape') {
        toggle.click();
        toggle.focus();
      }
    });
    toggle.addEventListener('keydown', event => {
      if (event.key === 'Escape' && !mobile.hidden) toggle.click();
    });
    mobile.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      mobile.hidden = true;
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open menu');
    }));
  }
  const params = new URLSearchParams(window.location.search);
  const interest = params.get('interest');
  const select = document.querySelector('select[name="interest"]');
  if (interest && select) {
    let option = [...select.options].find(item => item.value === interest);
    if (!option) {
      option = new Option(interest, interest);
      select.add(option);
    }
    select.value = interest;
  }
  const form = document.querySelector('#contact-form');
  if (form) form.addEventListener('submit', async event => {
    event.preventDefault();
    const data = new FormData(form);
    if (form.dataset.endpoint) {
      const status = document.querySelector('#form-status');
      const submit = form.querySelector('[type="submit"]');
      submit.disabled = true;
      status.textContent = 'Sending your enquiry…';
      try {
        const response = await fetch(form.dataset.endpoint, {
          method: 'POST', body: data, headers: { Accept: 'application/json' }
        });
        if (!response.ok) throw new Error('Enquiry delivery failed');
        status.textContent = 'Your enquiry was sent. Thank you.';
        form.reset();
        if (interest && select) select.value = interest;
      } catch {
        status.textContent = 'We could not send your enquiry. Try again or email info@essellglobal.com.';
      } finally {
        submit.disabled = false;
      }
      return;
    }
    const subject = `Essell Global project inquiry — ${data.get('interest') || 'General'}`;
    const body = `Name: ${data.get('name')}\nCompany: ${data.get('company')}\nEmail: ${data.get('email')}\nInterest: ${data.get('interest')}\n\nProject details:\n${data.get('message')}`;
    document.querySelector('#form-status').textContent = 'Your email app will open with a prepared message. Please send it there.';
    window.location.href = `mailto:info@essellglobal.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });
});

document.addEventListener('DOMContentLoaded', () => {
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

  const hero = document.querySelector('.v5-hero');
  if (hero) {
    const photos = [...hero.querySelectorAll('.v5-hero-image img')];
    const dots = [...hero.querySelectorAll('[data-hero-dot]')];
    const kicker = hero.querySelector('[data-hero-kicker]');
    const title = hero.querySelector('[data-hero-title]');
    const description = hero.querySelector('[data-hero-description]');
    let current = 0;
    let paused = false;
    const previous = hero.querySelector('[data-hero-prev]');
    const next = hero.querySelector('[data-hero-next]');
    function show(index) {
      current = index;
      photos.forEach((photo, i) => photo.classList.toggle('is-active', i === index));
      dots.forEach((dot, i) => dot.setAttribute('aria-pressed', String(i === index)));
      const slide = dots[index].dataset;
      kicker.textContent = slide.kicker;
      title.textContent = slide.headline;
      description.textContent = slide.description;
    }
    hero.querySelector('.hero-controls').hidden = false;
    let timer;
    function schedule() {
      clearTimeout(timer);
      if (paused || reducedMotion.matches || document.hidden) return;
      timer = setTimeout(() => {
        show((current + 1) % photos.length);
        schedule();
      }, 4000);
    }
    previous?.addEventListener('click', () => { show((current - 1 + photos.length) % photos.length); schedule(); });
    next?.addEventListener('click', () => { show((current + 1) % photos.length); schedule(); });
    hero.addEventListener('mouseenter', () => { paused = true; schedule(); });
    hero.addEventListener('mouseleave', () => { paused = false; schedule(); });
    hero.addEventListener('focusin', () => { paused = true; schedule(); });
    hero.addEventListener('focusout', event => { if (!hero.contains(event.relatedTarget)) { paused = false; schedule(); } });
    reducedMotion.addEventListener('change', schedule);
    schedule();
    document.addEventListener('visibilitychange', schedule);
  }

  const film = document.querySelector('.editorial-film video');
  if (film) {
    film.muted = true;
    const syncFilm = visible => {
      if (visible && !reducedMotion.matches && !document.hidden) film.play().catch(() => {});
      else film.pause();
    };
    if ('IntersectionObserver' in window) {
      let visible = false;
      new IntersectionObserver(entries => { visible = entries[0].isIntersecting; syncFilm(visible); }, {threshold: 0.15}).observe(film);
      reducedMotion.addEventListener('change', () => syncFilm(visible));
      document.addEventListener('visibilitychange', () => syncFilm(visible));
    } else syncFilm(true);
  }
  const rail = document.querySelector('.brand-marquee');
  if (rail) {
    const updateRail = () => rail.classList.toggle('has-started', !reducedMotion.matches);
    reducedMotion.addEventListener('change', updateRail);
    updateRail();
  }

  const dialog = document.querySelector('.gallery-dialog');
  if (dialog && typeof dialog.showModal === 'function') {
    const largeImage = dialog.querySelector('img');
    let opener;
    document.querySelectorAll('[data-gallery-image]').forEach(link => {
      link.addEventListener('click', event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        opener = link;
        largeImage.src = link.href;
        largeImage.alt = link.querySelector('img').alt;
        dialog.showModal();
      });
    });
    dialog.querySelector('[data-gallery-close]').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
    dialog.addEventListener('close', () => { largeImage.removeAttribute('src'); opener?.focus(); });
  }
});
