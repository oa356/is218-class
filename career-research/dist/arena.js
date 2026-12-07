(() => {
  'use strict';
  const board = document.querySelector('.jumbotron');
  if (!board) return;
  const slides = [...board.querySelectorAll('.project-screen')];
  const selectors = [...document.querySelectorAll('[data-slide]')];
  const play = document.getElementById('reel-play');
  const next = document.getElementById('reel-next');
  const previous = document.getElementById('reel-prev');
  const currentLabel = document.getElementById('board-current');
  const announcement = document.getElementById('reel-announcement');
  const controls = document.querySelector('.reel-controls');
  const carouselArea = document.querySelector('.jumbotron-area');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let current = 0;
  let manuallyPaused = reduced.matches;
  let hovering = false;
  let focusWithin = false;
  let timer = null;
  const duration = 8000;

  function schedule() {
    window.clearTimeout(timer);
    timer = null;
    board.classList.remove('is-playing', 'is-suspended');
    document.documentElement.dataset.motion = manuallyPaused || reduced.matches ? 'paused' : 'running';
    play.textContent = manuallyPaused ? 'Play' : 'Pause';
    play.setAttribute('aria-label', manuallyPaused ? 'Play project rotation and animations' : 'Pause project rotation and animations');
    const canPlay = !manuallyPaused && !hovering && !focusWithin && !document.hidden;
    if (canPlay) {
      // Restart the progress indicator with the same duration as the next slide.
      void board.offsetWidth;
      board.classList.add('is-playing');
      timer = window.setTimeout(() => show(current + 1, false), duration);
    }
  }

  function show(index, userInitiated = true) {
    current = (index + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      const active = i === current;
      slide.hidden = !active;
      slide.inert = !active;
      slide.classList.toggle('is-current', active);
    });
    selectors.forEach((button, i) => button.setAttribute('aria-pressed', String(i === current)));
    currentLabel.textContent = String(current + 1).padStart(2, '0');
    if (userInitiated) {
      manuallyPaused = true;
      announcement.textContent = slides[current].getAttribute('aria-label');
    }
    schedule();
  }

  selectors.forEach((button, index) => button.addEventListener('click', () => show(index)));
  next.addEventListener('click', () => show(current + 1));
  previous.addEventListener('click', () => show(current - 1));
  play.addEventListener('click', () => {
    manuallyPaused = !manuallyPaused;
    // An explicit Play request can restart while this button retains focus.
    if (!manuallyPaused) focusWithin = false;
    schedule();
  });
  // Screen content holds still while somebody reads or follows a project link.
  board.addEventListener('mouseenter', () => { hovering = true; schedule(); });
  board.addEventListener('mouseleave', () => { hovering = false; schedule(); });
  carouselArea.addEventListener('focusin', () => { focusWithin = true; schedule(); });
  carouselArea.addEventListener('focusout', event => {
    focusWithin = carouselArea.contains(event.relatedTarget);
    schedule();
  });
  controls.addEventListener('keydown', event => {
    if (!event.target.matches('[data-slide]')) return;
    let target;
    if (event.key === 'ArrowRight') target = (current + 1) % slides.length;
    if (event.key === 'ArrowLeft') target = (current - 1 + slides.length) % slides.length;
    if (event.key === 'Home') target = 0;
    if (event.key === 'End') target = slides.length - 1;
    if (target !== undefined) {
      event.preventDefault();
      show(target);
      selectors[target].focus();
    }
  });
  document.addEventListener('visibilitychange', schedule);
  reduced.addEventListener('change', () => { manuallyPaused = reduced.matches; schedule(); });
  document.querySelectorAll('.case,.build-record,.contact').forEach(section => section.classList.add('reveal'));
  schedule();
})();
