// The page can start in another language or change after browser translation.
function updateDirection() {
  const html = document.documentElement;
  let rtl = false;
  try {
    const locale = new Intl.Locale(html.lang).maximize();
    rtl = ['Arab', 'Hebr', 'Thaa', 'Syrc', 'Nkoo', 'Adlm'].includes(locale.script);
  } catch {
    // A translator may temporarily clear the language tag. Use the English layout.
  }
  html.dir = rtl ? 'rtl' : 'ltr';
}

document.addEventListener('DOMContentLoaded', () => {
  // Enable swiping on the first slide without starting automatic rotation.
  window.bootstrap?.Carousel.getOrCreateInstance(document.getElementById("impactCarousel"));

  const toggle = document.getElementById('darkModeToggle');
  const icon = toggle.querySelector('i');

  toggle.addEventListener('click', () => {
    const dark = document.body.classList.toggle('dark-mode');
    toggle.setAttribute('aria-pressed', String(dark));
    icon.classList.toggle('bi-moon-fill', !dark);
    icon.classList.toggle('bi-sun-fill', dark);
  });

  updateDirection();
  new MutationObserver(updateDirection).observe(document.documentElement, {
    attributeFilter: ['lang']
  });

  const form = document.querySelector('.newsletter-form');
  form.addEventListener('submit', event => {
    event.preventDefault();
    form.reset();
    document.getElementById('newsletterStatus').textContent =
      'Valid email format. This demo didn’t send your address or subscribe you.';
  });
});
