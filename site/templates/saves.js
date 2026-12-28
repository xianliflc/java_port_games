// The browser games keep their saves in IndexedDB. All pages of the site share one origin, so a page can read them.
(function () {
  // Resolves to the time of the newest save slot of the game, or to null when this browser holds none.
  function lastSave(game) {
    if (!window.indexedDB || !indexedDB.databases) return Promise.resolve(null);
    // Opening a missing database would create it without the store that the engine expects.
    return indexedDB.databases().then(function (list) {
      if (!list.some(function (entry) { return entry.name === "/userfs"; })) return null;
      return new Promise(function (resolve) {
        var request = indexedDB.open("/userfs");
        request.onerror = function () { resolve(null); };
        request.onsuccess = function () {
          var db = request.result;
          var newest = null;
          function done() {
            db.close();
            resolve(newest);
          }
          if (!db.objectStoreNames.contains("FILE_DATA")) { done(); return; }
          var slots = "/userfs/godot/app_userdata/" + game + "/saves/slot";
          var rows = db.transaction("FILE_DATA").objectStore("FILE_DATA")
            .openCursor(IDBKeyRange.bound(slots, slots + "\uffff"));
          rows.onerror = done;
          rows.onsuccess = function () {
            var row = rows.result;
            if (!row) { done(); return; }
            var time = row.value && row.value.timestamp;
            if (/slot\d+\.json$/.test(row.key) && time && (!newest || time > newest)) newest = time;
            row.continue();
          };
        };
      });
    }).catch(function () { return null; });
  }
  window.lastSave = lastSave;

  window.saveTime = function (time) {
    return time.toLocaleString(document.documentElement.lang, { dateStyle: "short", timeStyle: "short" });
  };

  // "pageshow" also runs when the browser restores this page from its back-forward cache.
  window.addEventListener("pageshow", function () {
    Array.prototype.forEach.call(document.querySelectorAll("a[data-save]"), function (button) {
      var label = button.getAttribute("data-label") || button.textContent;
      button.setAttribute("data-label", label);
      lastSave(button.getAttribute("data-save")).then(function (time) {
        button.textContent = time ? "\u25B6 " + button.getAttribute("data-continue") : label;
        if (time) button.title = window.saveTime(time);
      });
    });
  });
})();
