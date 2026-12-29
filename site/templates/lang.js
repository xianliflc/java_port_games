// Runs before the page is drawn: the colour theme, then the reader's language.
(function () {
  var root = document.documentElement;
  var dark = window.matchMedia("(prefers-color-scheme: dark)");
  var chosen = {};

  function read() {
    try {
      chosen = { mode: localStorage.getItem("ported-games-mode"), color: localStorage.getItem("ported-games-color") };
    } catch (error) { /* storage is off */ }
  }

  // Without a choice, light or dark follows the system.
  function apply() {
    var mode = chosen.mode === "light" || chosen.mode === "dark" ? chosen.mode : "auto";
    root.setAttribute("data-bs-theme", mode === "auto" ? (dark.matches ? "dark" : "light") : mode);
    root.setAttribute("data-accent", chosen.color || "red");
  }

  window.siteTheme = {
    get: function () { return { mode: chosen.mode || "auto", color: chosen.color || "red" }; },
    set: function (key, value) {
      chosen[key] = value;
      try { localStorage.setItem("ported-games-" + key, value); } catch (error) { /* storage is off */ }
      apply();
    }
  };

  root.classList.add("js");
  read();
  apply();
  dark.addEventListener("change", apply);
  // A page from the back/forward cache can have an old theme.
  window.addEventListener("pageshow", function (event) {
    if (event.persisted) { read(); apply(); }
  });

  function match(tag) {
    var parts = tag.toLowerCase().split("-");
    if (parts[0] === "zh") {
      var traditional = parts.indexOf("hant") > 0 ||
        (parts.indexOf("hans") < 0 && /^(tw|hk|mo)$/.test(parts[1]));
      return traditional ? "zh-Hant" : "zh-Hans";
    }
    return ["en", "ja", "fr", "es", "ru"].indexOf(parts[0]) >= 0 ? parts[0] : "";
  }

  // A language chosen in the menu wins over the browser setting.
  var want = "";
  try { want = localStorage.getItem("ported-games-lang") || ""; } catch (error) { /* storage is off */ }
  var preferred = navigator.languages || [navigator.language || ""];
  for (var i = 0; !want && i < preferred.length; i++) want = match(preferred[i]);
  want = want || "en";
  window.siteLanguage = want;

  // Only the entry pages move. A search engine must be able to read a page that has a language in its
  // address, so that page stays.
  if (root.getAttribute("data-auto") !== "true" || want === root.lang) return;
  var other = document.querySelector('link[rel="alternate"][hreflang="' + want + '"]');
  // The file name, not the full address: a local copy must not jump to the published site.
  if (other) location.replace(other.getAttribute("data-file") + location.search + location.hash);
})();
