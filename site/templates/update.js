// A page stays in the browser cache, or open in a tab, after a release. version.json tells the newest build.
(function () {
  var meta = document.querySelector('meta[name="site-build"]');
  var bar = document.querySelector(".update-notice");
  if (!meta || !bar || !window.fetch) return;

  // True: the site has a newer build than this page. A failed request counts as "not known".
  function newer() {
    return fetch(meta.getAttribute("data-source") + "?t=" + Date.now(), { cache: "no-store" })
      .then(function (answer) { return answer.ok ? answer.json() : null; })
      .then(function (body) { return body ? body.build !== meta.content : null; })
      .catch(function () { return null; });
  }
  function look() {
    if (document.visibilityState !== "visible") return;
    newer().then(function (found) { if (found) bar.hidden = false; });
  }
  look();
  document.addEventListener("visibilitychange", look);
  bar.querySelector("button").addEventListener("click", function () { location.reload(); });

  Array.prototype.forEach.call(document.querySelectorAll("button.check-update"), function (button) {
    var label = button.textContent;
    button.hidden = false;
    button.addEventListener("click", function () {
      newer().then(function (found) {
        if (found) location.reload();
        if (found !== false) return;
        button.textContent = button.getAttribute("data-current");
        setTimeout(function () { button.textContent = label; }, 2500);
      });
    });
  });
})();
