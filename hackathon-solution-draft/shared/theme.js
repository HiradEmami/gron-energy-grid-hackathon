/* Keep the theme the reader chose on the research pages, so walking from Prep into Solutions does not flip
   light/dark. Loaded in <head> before the body renders: ?theme= first, then the stored enexis_studio_theme.
   A dark theme adds html.sitenav-dark, a light one html.sitenav-light (base.css and site-nav.css honour both);
   with no choice, the drafts keep following the operating system. */
(function () {
  var SCHEMES = {
    'academic-light': 'light', 'solar-paper': 'light',
    'control-dark': 'dark', 'nordic-slate': 'dark', 'midnight-oled': 'dark'
  };
  var id = null;
  try { id = new URLSearchParams(location.search).get('theme'); } catch (e) {}
  if (SCHEMES[id]) {
    // Remember it, as the research pages do, so a deck's live-demo frame and the next page keep it too.
    try { localStorage.setItem('enexis_studio_theme', id); } catch (e) {}
  } else {
    try { id = localStorage.getItem('enexis_studio_theme'); } catch (e) { id = null; }
  }
  if (SCHEMES[id]) document.documentElement.classList.add('sitenav-' + SCHEMES[id]);
})();
