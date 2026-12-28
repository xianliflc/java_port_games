// The page around a browser game. The game runs in a frame, so that its files stay as they were built.
(function () {
  var frame = document.querySelector(".play-frame");
  var area = document.querySelector(".play-area");
  var side = document.querySelector(".play-side");
  var help = document.querySelector(".play-help");
  var padButton = document.querySelector(".play-pad-toggle");
  var full = document.querySelector(".play-full");
  var touch = window.matchMedia("(hover: none) and (pointer: coarse)").matches;

  function read(key) {
    try { return localStorage.getItem(key); } catch (error) { return null; }
  }
  function store(key, value) {
    try { localStorage.setItem(key, value); } catch (error) { /* storage is off */ }
  }

  // Keys go to the frame only while it has the focus.
  function focusGame() { frame.focus(); }
  frame.addEventListener("load", focusGame);

  // The engine listens for keys on its canvas and reads "code" and "key" of each event.
  function send(type, button) {
    var doc = frame.contentDocument;
    var canvas = doc && doc.querySelector("canvas");
    if (!canvas) return;
    var Event = doc.defaultView.KeyboardEvent;
    canvas.dispatchEvent(new Event(type, {
      code: button.getAttribute("data-code"), key: button.getAttribute("data-key"), bubbles: true, cancelable: true
    }));
  }

  // A press of a button must not take the focus from the game: the game pauses without it. Only buttons:
  // the same on the whole panel would stop a drag of its scroll bar.
  Array.prototype.forEach.call(document.querySelectorAll(".play-bar, .play-side, .pad"), function (part) {
    part.addEventListener("mousedown", function (event) {
      if (event.target.closest("button, summary")) event.preventDefault();
    });
  });

  Array.prototype.forEach.call(document.querySelectorAll(".play-tools button"), function (button) {
    button.addEventListener("click", function () {
      send("keydown", button);
      // The game reads keys once per frame, so the key stays down for some frames.
      setTimeout(function () { send("keyup", button); }, 100);
      focusGame();
    });
  });

  var held = [];
  function press(button) {
    if (held.indexOf(button) >= 0) return;
    held.push(button);
    button.classList.add("held");
    send("keydown", button);
  }
  function release(button) {
    var at = held.indexOf(button);
    if (at < 0) return;
    held.splice(at, 1);
    button.classList.remove("held");
    send("keyup", button);
  }
  Array.prototype.forEach.call(document.querySelectorAll(".pad button"), function (button) {
    button.addEventListener("pointerdown", function (event) {
      event.preventDefault();
      button.setPointerCapture(event.pointerId);
      if (navigator.vibrate) navigator.vibrate(12);
      press(button);
    });
    ["pointerup", "pointercancel", "lostpointercapture"].forEach(function (type) {
      button.addEventListener(type, function () { release(button); });
    });
    button.addEventListener("contextmenu", function (event) { event.preventDefault(); });
  });
  document.addEventListener("visibilitychange", function () {
    if (document.visibilityState === "hidden") held.slice().forEach(release);
  });

  function showSide(on) {
    document.body.classList.toggle("with-side", on);
    help.setAttribute("aria-expanded", on ? "true" : "false");
    help.classList.toggle("active", on);
  }
  // A wide screen has room for the panel beside the game.
  showSide(window.matchMedia("(min-width: 1100px)").matches && read("ported-games-play-help") !== "off");
  help.addEventListener("click", function () {
    var on = !document.body.classList.contains("with-side");
    showSide(on);
    store("ported-games-play-help", on ? "on" : "off");
    focusGame();
  });
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape" || !side.contains(document.activeElement)) return;
    showSide(false);
    focusGame();
  });

  function showPad(on) {
    document.body.classList.toggle("with-pad", on);
    padButton.setAttribute("aria-pressed", on ? "true" : "false");
    padButton.classList.toggle("active", on);
    if (!on) held.slice().forEach(release);
  }
  if (padButton) {
    var stored = read("ported-games-play-pad");
    showPad(stored ? stored === "on" : touch);
    padButton.addEventListener("click", function () {
      var on = !document.body.classList.contains("with-pad");
      showPad(on);
      store("ported-games-play-pad", on ? "on" : "off");
      focusGame();
    });
  }

  // Safari on iPhone cannot show an element in full screen, so the button stays hidden there.
  if (document.fullscreenEnabled && area.requestFullscreen) {
    full.hidden = false;
    full.addEventListener("click", function () {
      area.requestFullscreen().then(focusGame);
    });
  }

  var reload = document.querySelector(".play-reload");
  reload.addEventListener("click", function () {
    if (window.confirm(reload.getAttribute("data-confirm"))) frame.contentWindow.location.reload();
    focusGame();
  });

  // One play for each load of this page. A reload of the game alone does not count again.
  // "load" comes after the script of the counter; a content blocker leaves it out.
  var play = document.body.getAttribute("data-count-play");
  window.addEventListener("load", function () {
    if (play && window.goatcounter && window.goatcounter.count) {
      window.goatcounter.count({path: play, title: play, event: true});
    }
  });

  // The screen of a phone stays on while the game is in front.
  function keepAwake() {
    if (navigator.wakeLock && document.visibilityState === "visible") {
      navigator.wakeLock.request("screen").catch(function () { /* the battery saver refuses it */ });
    }
  }
  keepAwake();
  document.addEventListener("visibilitychange", keepAwake);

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
    window.lastSave(game).then(function (time) {
      if (!time) return;
      clearInterval(timer);
      return navigator.storage.persisted().then(function (kept) {
        if (!kept) return navigator.storage.persist();
      });
    });
  }

  // What this browser already holds: a save, and the version that was played last.
  var note = document.querySelector(".play-note");
  var version = note.getAttribute("data-version");
  var seenKey = "ported-games-version-" + game;
  var seen = read(seenKey);
  store(seenKey, version);
  window.lastSave(game).then(function (time) {
    var lines = [];
    if (seen && seen !== version) {
      lines.push(note.getAttribute("data-updated").replace("{old}", seen).replace("{new}", version));
    }
    if (time) lines.push(note.getAttribute("data-found").replace("{time}", window.saveTime(time)));
    if (!lines.length) return;
    note.querySelector("span").textContent = lines.join(" ");
    note.hidden = false;
  });
  note.querySelector("button").addEventListener("click", function () {
    note.hidden = true;
    focusGame();
  });

  // Some versions of a game installed a worker that serves its old files first. Remove it and its cache.
  if (navigator.serviceWorker && navigator.serviceWorker.getRegistrations) {
    var folder = new URL("game/", location.href).href;
    navigator.serviceWorker.getRegistrations().then(function (list) {
      list.forEach(function (entry) {
        if (entry.scope === folder) entry.unregister();
      });
    }).catch(function () {});
  }
  if (window.caches) {
    caches.keys().then(function (names) {
      names.forEach(function (name) {
        if (name.indexOf("-sw-cache-") >= 0) caches.delete(name);
      });
    }).catch(function () {});
  }

  // Safari deletes the data of a site that the reader did not use for some days.
  var tip = document.querySelector(".play-safari");
  if (/^Apple/.test(navigator.vendor) && read("ported-games-safari-tip") !== "off") tip.hidden = false;
  tip.querySelector("button").addEventListener("click", function () {
    tip.hidden = true;
    store("ported-games-safari-tip", "off");
    focusGame();
  });
})();
