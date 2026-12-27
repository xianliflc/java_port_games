// The bar over a browser game. The game runs in a frame, so that its files stay as they were built.
(function () {
  var frame = document.querySelector(".play-frame");
  var keys = document.querySelector(".play-keys");
  var full = document.querySelector(".play-full");

  // Keys go to the frame only while it has the focus.
  function focusGame() { frame.focus(); }
  frame.addEventListener("load", focusGame);
  if (keys) {
    keys.addEventListener("toggle", function () { if (!keys.open) focusGame(); });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") keys.open = false;
    });
  }

  // Safari on iPhone cannot show an element in full screen, so the button stays hidden there.
  if (document.fullscreenEnabled && frame.requestFullscreen) {
    full.hidden = false;
    full.addEventListener("click", function () {
      frame.requestFullscreen().then(focusGame);
    });
  }

  var note = document.querySelector(".play-keyboard");
  if (note && window.matchMedia("(hover: none) and (pointer: coarse)").matches) note.hidden = false;

  // The browser shows its own text, and only after the reader pressed a key or clicked.
  window.addEventListener("beforeunload", function (event) {
    event.preventDefault();
    event.returnValue = "";
  });

  // Persistent storage is asked for once a save exists: Firefox shows a question to the reader.
  var game = document.body.getAttribute("data-save");
  if (navigator.storage && navigator.storage.persist) {
    var timer = setInterval(askToKeep, 15000);
    askToKeep();
  }
  function askToKeep() {
    window.hasSave(game).then(function (found) {
      if (!found) return;
      clearInterval(timer);
      return navigator.storage.persisted().then(function (kept) {
        if (!kept) return navigator.storage.persist();
      });
    });
  }

  // Safari deletes the data of a site that the reader did not use for some days.
  var tip = document.querySelector(".play-safari");
  var dismissed = false;
  try { dismissed = localStorage.getItem("ported-games-safari-tip") === "off"; } catch (error) { /* storage is off */ }
  if (/^Apple/.test(navigator.vendor) && !dismissed) tip.hidden = false;
  tip.querySelector("button").addEventListener("click", function () {
    tip.hidden = true;
    try { localStorage.setItem("ported-games-safari-tip", "off"); } catch (error) { /* storage is off */ }
    focusGame();
  });
})();
