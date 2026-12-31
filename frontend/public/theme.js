// Loaded before the app: sets the saved theme before the first paint.
{
  const mode = localStorage.getItem('mui-mode') ?? 'system'
  const night = matchMedia('(prefers-color-scheme: dark)').matches
  const dark = mode === 'dark' || (mode === 'system' && night)
  document.documentElement.dataset.theme = dark ? 'dark' : 'light'
}
