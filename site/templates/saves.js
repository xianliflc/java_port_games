// The browser games keep their saves in IndexedDB. All pages of the site share one origin, so a page can read them.
(function () {
  // Resolves to true when this browser holds a save slot of the game.
  function hasSave(game) {
    if (!window.indexedDB || !indexedDB.databases) return Promise.resolve(false);
    // Opening a missing database would create it without the store that the engine expects.
    return indexedDB.databases().then(function (list) {
      if (!list.some(function (entry) { return entry.name === "/userfs"; })) return false;
      return new Promise(function (resolve) {
        var request = indexedDB.open("/userfs");
        request.onerror = function () { resolve(false); };
        request.onsuccess = function () {
          var db = request.result;
          function done(found) {
            db.close();
            resolve(found);
          }
          if (!db.objectStoreNames.contains("FILE_DATA")) { done(false); return; }
          var slots = "/userfs/godot/app_userdata/" + game + "/saves/slot";
          var keys = db.transaction("FILE_DATA").objectStore("FILE_DATA")
            .getAllKeys(IDBKeyRange.bound(slots, slots + "\uffff"));
          keys.onerror = function () { done(false); };
          keys.onsuccess = function () {
            done(keys.result.some(function (key) { return /slot\d+\.json$/.test(key); }));
          };
        };
      });
    }).catch(function () { return false; });
  }
  window.hasSave = hasSave;

  // "pageshow" also runs when the browser restores this page from its back-forward cache.
  window.addEventListener("pageshow", function () {
    Array.prototype.forEach.call(document.querySelectorAll("a[data-save]"), function (button) {
      var label = button.getAttribute("data-label") || button.textContent;
      button.setAttribute("data-label", label);
      hasSave(button.getAttribute("data-save")).then(function (found) {
        // A grey button for a game that needs a keyboard keeps its own text.
        if (button.getAttribute("aria-disabled") === "true") return;
        button.textContent = found ? "\u25B6 " + button.getAttribute("data-continue") : label;
      });
    });
  });
})();
