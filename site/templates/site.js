(function () {
  var root = document.documentElement;
  var want = window.siteLanguage;
  if (root.getAttribute("data-auto") === "true" || !want || want === root.lang) return;
  var other = document.querySelector('link[rel="alternate"][hreflang="' + want + '"]');
  if (!other) return;
  try { if (sessionStorage.getItem("ported-games-notice") === "off") return; } catch (error) { /* storage is off */ }

  var bar = document.createElement("div");
  bar.className = "language-notice d-flex justify-content-center align-items-center gap-3 small border-bottom py-2 px-3";
  bar.lang = want;
  var link = document.createElement("a");
  link.href = other.getAttribute("data-file") + location.search + location.hash;
  link.textContent = other.getAttribute("data-notice") + " \u2192";
  link.addEventListener("click", function () {
    link.href = other.getAttribute("data-file") + location.search + location.hash;
    try { localStorage.setItem("ported-games-lang", want); } catch (error) { /* storage is off */ }
  });
  var close = document.createElement("button");
  close.type = "button";
  close.className = "btn-close flex-shrink-0";
  close.setAttribute("aria-label", other.getAttribute("data-dismiss"));
  close.addEventListener("click", function () {
    bar.remove();
    try { sessionStorage.setItem("ported-games-notice", "off"); } catch (error) { /* storage is off */ }
  });
  bar.appendChild(link);
  bar.appendChild(close);
  document.querySelector("header").after(bar);
})();

// The header menus. A chosen language is remembered for the entry pages (lang.js).
(function () {
  var menus = Array.prototype.slice.call(document.querySelectorAll(".menu"));
  document.querySelector(".lang-menu").addEventListener("click", function (event) {
    var link = event.target.closest("a[data-lang]");
    if (!link) return;
    try { localStorage.setItem("ported-games-lang", link.getAttribute("data-lang")); } catch (error) { /* storage is off */ }
  });
  document.addEventListener("click", function (event) {
    menus.forEach(function (menu) {
      if (!menu.contains(event.target)) menu.open = false;
    });
  });
  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    menus.forEach(function (menu) {
      if (!menu.open) return;
      menu.open = false;
      menu.querySelector("summary").focus();
    });
  });
})();

// Light or dark, and the accent colour. lang.js keeps and applies the choice.
(function () {
  var buttons = Array.prototype.slice.call(document.querySelectorAll("button[data-theme-key]"));
  function mark() {
    var theme = window.siteTheme.get();
    buttons.forEach(function (button) {
      var on = theme[button.getAttribute("data-theme-key")] === button.getAttribute("data-value");
      button.setAttribute("aria-pressed", on ? "true" : "false");
      button.classList.toggle("active", on);
    });
  }
  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      window.siteTheme.set(button.getAttribute("data-theme-key"), button.getAttribute("data-value"));
      mark();
    });
  });
  window.addEventListener("pageshow", mark);
  mark();
})();

// A long intro on a card is cut to some lines. The button shows the rest.
(function () {
  if (!window.ResizeObserver) {
    Array.prototype.forEach.call(document.querySelectorAll(".clamp"), function (intro) {
      intro.classList.remove("clamp");
    });
    return;
  }
  // The observer also runs when a filtered card becomes visible and when the width changes.
  var observer = new ResizeObserver(function (entries) {
    entries.forEach(function (entry) {
      var intro = entry.target;
      if (!intro.classList.contains("clamp") || !intro.clientHeight) return;
      intro.nextElementSibling.hidden = intro.scrollHeight <= intro.clientHeight + 1;
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll(".clamp"), function (intro) {
    var button = intro.nextElementSibling;
    button.addEventListener("click", function () {
      var open = !intro.classList.toggle("clamp");
      button.setAttribute("aria-expanded", open ? "true" : "false");
      button.textContent = button.getAttribute(open ? "data-less" : "data-more");
    });
    observer.observe(intro);
  });
})();

// The reader chooses a platform to download. Their own system is chosen first.
(function () {
  var box = document.querySelector(".platform-choice");
  if (!box) return;
  var row = box.querySelector(".platform-tabs");
  var tabs = Array.prototype.slice.call(row.querySelectorAll("button"));
  var panels = Array.prototype.slice.call(box.querySelectorAll(".platform"));
  var agent = navigator.userAgent;
  // An iPad says "Macintosh": the touch points tell them apart.
  var apple = /iPhone|iPad|iPod/.test(agent) || (/Macintosh/.test(agent) && navigator.maxTouchPoints > 1);
  var own = apple ? "ios" : /Android/.test(agent) ? "android" : /Windows/.test(agent) ? "windows"
    : /Macintosh/.test(agent) ? "macos"
    : /Linux/.test(agent) ? (/aarch64|arm64/i.test(agent) ? "linux_arm64" : "linux") : "";

  function choose(platform) {
    tabs.forEach(function (tab) {
      var on = tab.getAttribute("data-platform") === platform;
      tab.setAttribute("aria-pressed", on ? "true" : "false");
      tab.classList.toggle("active", on);
    });
    panels.forEach(function (panel) { panel.hidden = panel.getAttribute("data-platform") !== platform; });
  }

  tabs.forEach(function (tab) {
    tab.addEventListener("click", function () { choose(tab.getAttribute("data-platform")); });
  });
  var mine = tabs.filter(function (tab) { return tab.getAttribute("data-platform") === own; })[0];
  if (mine) {
    var mark = document.createElement("span");
    mark.className = "own-system";
    mark.textContent = " · " + row.getAttribute("data-current");
    mine.appendChild(mark);
  }
  box.querySelector(".ios-note").hidden = !apple;
  row.hidden = false;
  choose((mine || tabs[0]).getAttribute("data-platform"));
})();

// "Back" returns to the list the reader came from, with its filters and scroll position.
(function () {
  var back = document.querySelector("a.back");
  if (!back) return;
  // The entry page and the Simplified Chinese page show the same list.
  function path(address) {
    return new URL(address, location.href).pathname.replace(/\/$/, "/index.html").replace(".zh-Hans.", ".");
  }
  // Each jump to a section adds a history entry. The depth counts them.
  var depth = (history.state && history.state.depth) || 0;
  window.addEventListener("hashchange", function () {
    if (history.state && history.state.depth !== undefined) depth = history.state.depth;
    else history.replaceState({ depth: ++depth }, "");
  });
  history.replaceState({ depth: depth }, "");
  back.addEventListener("click", function (event) {
    if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (!document.referrer || path(document.referrer) !== path(back.href) || history.length <= depth + 1) return;
    event.preventDefault();
    history.go(-depth - 1);
  });
})();

// Search and categories on the home page. Without JavaScript all games are listed.
(function () {
  var finder = document.querySelector(".finder");
  if (!finder) return;

  var input = finder.querySelector("input");
  var chips = Array.prototype.slice.call(finder.querySelectorAll("button[data-group]"));
  var cards = Array.prototype.slice.call(document.querySelectorAll(".cards > li[data-order]"));
  var count = finder.querySelector(".result span");
  var clear = finder.querySelector(".clear");
  var empty = finder.querySelector(".no-result");
  var languages = Array.prototype.slice.call(document.querySelectorAll("a[data-lang]")).map(function (link) {
    return { link: link, page: link.getAttribute("href") };
  });
  var chosen = {};
  var toggle = finder.querySelector(".filter-toggle");
  var panel = finder.querySelector(".filters");
  var badge = finder.querySelector(".filter-count");

  function setOpen(open) {
    panel.hidden = !open;
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  }

  toggle.addEventListener("click", function () { setOpen(panel.hidden); });

  // Cards without a date, a port without a release, come after the dated ones.
  var sort = finder.querySelector("select");
  function order(card) { return Number(card.getAttribute("data-order")); }
  var compare = {
    default: function (a, b) { return order(a) - order(b); },
    number: function (a, b) { return a.getAttribute("data-number").localeCompare(b.getAttribute("data-number")); },
    updated: function (a, b) {
      return b.getAttribute("data-date").localeCompare(a.getAttribute("data-date")) || order(a) - order(b);
    },
    name: function (a, b) {
      // The language of the page decides: pinyin for Simplified Chinese, strokes for Traditional Chinese.
      return a.getAttribute("data-name").localeCompare(b.getAttribute("data-name"), document.documentElement.lang);
    },
    progress: function (a, b) { return b.getAttribute("data-done") - a.getAttribute("data-done") || order(a) - order(b); }
  };
  var request = document.querySelector(".cards > .card-request");
  function arrange() {
    cards.slice().sort(compare[sort.value]).forEach(function (card) { card.parentNode.appendChild(card); });
    if (request) { request.parentNode.appendChild(request); }
  }

  // The address holds the search, so a link or the other language keeps it.
  var params = new URLSearchParams(location.search);
  input.value = params.get("q") || "";
  if (Object.prototype.hasOwnProperty.call(compare, params.get("sort"))) sort.value = params.get("sort");
  chips.forEach(function (chip) {
    var group = chip.getAttribute("data-group");
    if (params.get(group) === chip.getAttribute("data-value")) chosen[group] = params.get(group);
  });

  function apply() {
    var words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    var shown = 0;
    cards.forEach(function (card) {
      var text = card.getAttribute("data-search");
      var visible = words.every(function (word) { return text.indexOf(word) !== -1; }) &&
        Object.keys(chosen).every(function (group) {
          return (card.getAttribute("data-" + group) || "").split(" ").indexOf(chosen[group]) !== -1;
        });
      card.hidden = !visible;
      if (visible) shown += 1;
    });

    chips.forEach(function (chip) {
      var on = chosen[chip.getAttribute("data-group")] === chip.getAttribute("data-value");
      chip.setAttribute("aria-pressed", on ? "true" : "false");
      chip.classList.toggle("active", on);
    });

    var next = new URLSearchParams();
    if (input.value.trim()) next.set("q", input.value.trim());
    Object.keys(chosen).forEach(function (group) { next.set(group, chosen[group]); });
    // "Clear" removes the search and the categories. The sort order stays.
    var filtered = next.toString() !== "";
    if (sort.value !== "default") next.set("sort", sort.value);
    var query = next.toString() ? "?" + next.toString() : "";
    history.replaceState(null, "", location.pathname + query + location.hash);
    languages.forEach(function (other) { other.link.setAttribute("href", other.page + query); });

    var active = Object.keys(chosen).length;
    badge.textContent = active;
    badge.hidden = !active;
    count.textContent = finder.getAttribute("data-count").replace("{n}", shown);
    clear.hidden = !filtered;
    empty.hidden = shown > 0;
  }

  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var group = chip.getAttribute("data-group");
      var value = chip.getAttribute("data-value");
      if (chosen[group] === value) delete chosen[group];
      else chosen[group] = value;
      apply();
    });
  });

  input.addEventListener("input", apply);
  clear.addEventListener("click", function () {
    input.value = "";
    chosen = {};
    apply();
    input.focus();
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "/" && document.activeElement !== input) {
      event.preventDefault();
      input.focus();
    }
  });

  sort.addEventListener("change", function () {
    arrange();
    apply();
  });

  finder.hidden = false;
  // A link from a game page chooses a category: show which one.
  setOpen(Object.keys(chosen).length > 0);
  arrange();
  apply();
})();

// Open a screenshot in a large view. Without JavaScript the link opens the picture file.
(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll(".shots a"));
  if (!links.length || !window.HTMLDialogElement) return;

  var dialog = document.createElement("dialog");
  dialog.className = "viewer";
  dialog.innerHTML =
    '<img alt=""><div><button data-step="-1">&#8249;</button>' +
    '<button data-close>&#10005;</button><button data-step="1">&#8250;</button></div>';
  document.body.appendChild(dialog);
  var image = dialog.querySelector("img");
  var current = 0;

  function show(index) {
    current = (index + links.length) % links.length;
    image.src = links[current].href;
    image.alt = links[current].querySelector("img").alt;
  }

  links.forEach(function (link, index) {
    link.addEventListener("click", function (event) {
      event.preventDefault();
      show(index);
      dialog.showModal();
    });
  });

  dialog.addEventListener("click", function (event) {
    var step = event.target.getAttribute("data-step");
    if (step) show(current + Number(step));
    else if (event.target === dialog || event.target.hasAttribute("data-close")) dialog.close();
  });

  dialog.addEventListener("keydown", function (event) {
    if (event.key === "ArrowLeft") show(current - 1);
    if (event.key === "ArrowRight") show(current + 1);
  });

  var start = null;
  dialog.addEventListener("touchstart", function (event) {
    start = event.touches.length === 1 ? event.touches[0].clientX : null;
  }, {passive: true});
  dialog.addEventListener("touchend", function (event) {
    if (start === null) return;
    var moved = event.changedTouches[0].clientX - start;
    if (Math.abs(moved) > 40) show(current + (moved < 0 ? 1 : -1));
  });
})();

// Arrows for the row of screenshots: a mouse wheel does not scroll it sideways.
// A keyboard reaches each picture without them, so the arrows are not focus stops.
(function () {
  var row = document.querySelector(".shots");
  if (!row) return;
  var strip = document.createElement("div");
  strip.className = "strip";
  row.parentNode.insertBefore(strip, row);
  strip.appendChild(row);
  var arrows = [-1, 1].map(function (step) {
    var arrow = document.createElement("button");
    arrow.type = "button";
    arrow.className = "strip-arrow " + (step < 0 ? "back" : "forward");
    arrow.tabIndex = -1;
    arrow.setAttribute("aria-hidden", "true");
    arrow.textContent = step < 0 ? "\u2039" : "\u203a";
    arrow.addEventListener("click", function () {
      row.scrollBy({left: step * row.clientWidth * 0.8, behavior: "smooth"});
    });
    strip.appendChild(arrow);
    return arrow;
  });
  function update() {
    arrows[0].hidden = row.scrollLeft < 2;
    arrows[1].hidden = row.scrollLeft + row.clientWidth > row.scrollWidth - 2;
  }
  row.addEventListener("scroll", update, {passive: true});
  window.addEventListener("resize", update);
  window.addEventListener("load", update);
  update();
})();

// The list of contents marks the section that the reader is in.
(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll(".toc a[href^='#']"));
  if (!links.length) return;
  var targets = links.map(function (link) {
    return document.getElementById(decodeURIComponent(link.hash.slice(1)));
  });
  var waiting = false;
  function mark() {
    waiting = false;
    var current = -1;
    targets.forEach(function (target, index) {
      // The heading is at the top of the window, below the space that a jump leaves. A narrow
      // screen also has the list of contents there.
      var line = window.innerWidth < 992 ? 132 : 100;
      if (target && target.getBoundingClientRect().top <= line) current = index;
    });
    links.forEach(function (link, index) {
      link.classList.toggle("active", index === current);
      // A narrow screen shows the list in one line: the marked entry stays in view.
      var row = link.closest(".nav");
      if (index === current && !link.hasAttribute("aria-current") && row.scrollWidth > row.clientWidth) {
        row.scrollLeft += link.getBoundingClientRect().left - row.getBoundingClientRect().left - 8;
      }
      if (index === current) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    });
  }
  window.addEventListener("scroll", function () {
    if (waiting) return;
    waiting = true;
    window.requestAnimationFrame(mark);
  }, {passive: true});
  mark();
})();

// Share a game page: the sheet of the phone, or else a copy of the address.
(function () {
  var button = document.querySelector("button.share");
  if (!button || !(navigator.share || (navigator.clipboard && navigator.clipboard.writeText))) return;
  button.hidden = false;
  var label = button.textContent;
  button.addEventListener("click", function () {
    // "data-url" names another page than this one: the donation page shares the home page.
    var address = new URL(button.getAttribute("data-url") || location.href, location.href).href.split("#")[0];
    if (navigator.share) {
      // Closing the sheet rejects the promise.
      navigator.share({title: button.getAttribute("data-title"), url: address}).catch(function () {});
      return;
    }
    navigator.clipboard.writeText(address).then(function () {
      button.textContent = button.getAttribute("data-done");
      setTimeout(function () { button.textContent = label; }, 2000);
    });
  });
})();

// On a phone, a play button stays at the bottom after the reader scrolled past the one at the top.
(function () {
  var dock = document.querySelector(".play-dock");
  var button = document.querySelector(".get .btn-primary");
  if (!dock || !button || !window.IntersectionObserver) return;
  var phone = window.matchMedia("(max-width: 767.98px)");
  var passed = false;
  function update() {
    var show = passed && phone.matches;
    dock.hidden = !show;
    document.body.classList.toggle("docked", show);
  }
  new IntersectionObserver(function (entries) {
    var entry = entries[entries.length - 1];
    passed = !entry.isIntersecting && entry.boundingClientRect.top < 0;
    update();
  }).observe(button);
  phone.addEventListener("change", update);
})();

// Copy buttons. A browser without a clipboard gets no button: the text beside it can be selected.
(function () {
  Array.prototype.forEach.call(document.querySelectorAll("button[data-copy]"), function (button) {
    if (!navigator.clipboard) {
      button.hidden = true;
      return;
    }
    var label = button.textContent;
    button.addEventListener("click", function () {
      navigator.clipboard.writeText(button.getAttribute("data-copy")).then(function () {
        button.textContent = button.getAttribute("data-done");
        setTimeout(function () { button.textContent = label; }, 2000);
      }).catch(function () {});
    });
  });
})();

// Visits and plays from the counter. A blocked or failed request leaves the number hidden.
(function () {
  if (!window.fetch) return;
  Array.prototype.forEach.call(document.querySelectorAll("[data-counter]"), function (element) {
    fetch(element.getAttribute("data-counter"))
      .then(function (answer) { return answer.ok ? answer.json() : null; })
      .then(function (body) {
        // The counter sends a text with separators, such as "1 234".
        var number = body ? Number(String(body.count).replace(/\D/g, "")) : 0;
        if (number < Number(element.getAttribute("data-from"))) return;
        element.textContent = element.getAttribute("data-text")
          .replace("{count}", number.toLocaleString(document.documentElement.lang));
        element.hidden = false;
      })
      .catch(function () {});
  });
})();

