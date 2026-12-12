(() => {
  const systemTheme = matchMedia('(prefers-color-scheme: dark)');
  const root = document.documentElement;
  const themeColor = document.querySelector('meta[name="theme-color"]');
  let preference;

  try {
    preference = localStorage.getItem('baroni-theme');
  } catch {}

  function applyTheme(theme) {
    root.dataset.theme = theme;
    themeColor.content = theme === 'dark' ? '#18181b' : '#fafaf8';
  }

  applyTheme(['light', 'dark'].includes(preference)
    ? preference
    : systemTheme.matches ? 'dark' : 'light');

  document.addEventListener('DOMContentLoaded', () => {
    const toggle = document.getElementById('theme-toggle');
    toggle.setAttribute('aria-pressed', root.dataset.theme === 'dark');
    toggle.addEventListener('click', () => {
      preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try {
        localStorage.setItem('baroni-theme', preference);
      } catch {}
      applyTheme(preference);
      toggle.setAttribute('aria-pressed', preference === 'dark');
    });

    systemTheme.addEventListener('change', event => {
      if (['light', 'dark'].includes(preference)) return;
      applyTheme(event.matches ? 'dark' : 'light');
      toggle.setAttribute('aria-pressed', event.matches);
    });
  });
})();
