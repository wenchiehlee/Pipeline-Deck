/* Deck Bar. Add to a portal:
 *   <script src=".../deck-bar.js" data-deck="UX-Deck" defer><\/script>
 * data-list overrides the list address (default: data/decks.json beside this file).
 * The bar mounts in [data-deck-bar] if the page has one, else at the end of <body>.
 */
(function () {
  "use strict";
  var script = document.currentScript;
  var current = script.getAttribute("data-deck") || "";
  var source = new URL(script.getAttribute("data-list") || "data/decks.json",
    script.src || document.baseURI).href;
  var STATUS = { not_deployed: "未部署", blocked: "受阻" };
  var CSS = [
    ":host{display:block;max-width:1320px;margin:28px auto;padding:0 16px;text-align:left;" +
      "font:14px/1.4 system-ui,-apple-system,'Segoe UI','Noto Sans TC',sans-serif;color:#0f172a}",
    "*{box-sizing:border-box}",
    "nav{background:#f8fafc;border:1px solid #e2e8f0;border-radius:16px;padding:14px}",
    ".tabs{display:inline-flex;flex-wrap:wrap;gap:4px;padding:4px;background:#e9eef5;border-radius:999px}",
    ".tab{appearance:none;border:0;background:transparent;color:#475569;cursor:pointer;margin:0;" +
      "font:600 13px/1 inherit;font-family:inherit;padding:8px 14px;border-radius:999px}",
    ".tab:hover{color:#0f172a}",
    ".tab[aria-pressed=true]{background:#fff;color:#0f172a;box-shadow:0 1px 3px #0f172a26}",
    ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:8px;margin-top:12px}",
    ".card{position:relative;display:flex;flex-direction:column;gap:8px;min-width:0;padding:10px;background:#fff;" +
      "border:1px solid #e2e8f0;border-radius:12px;transition:transform .15s,box-shadow .15s}",
    ".card:hover{transform:translateY(-2px);box-shadow:0 6px 16px #0f172a14}",
    ".card[aria-current]{border-color:#2563eb;box-shadow:0 0 0 1px #2563eb;background:#f5f8ff}",
    ".head{display:flex;align-items:center;gap:5px;min-width:0}",
    ".name{flex:1;font-weight:700;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}",
    ".tag{position:absolute;top:-8px;right:10px;font-size:10.5px;font-weight:700;padding:2px 6px;border-radius:999px;background:#2563eb;color:#fff}",
    "dl{margin:0}dt{color:#64748b;font-size:11px}dd{margin:0 0 4px;font-size:13.5px;font-weight:700;overflow-wrap:anywhere}",
    ".empty{color:#94a3b8;font-size:12px}",
    ".asof{color:#94a3b8;font-size:10.5px;margin-top:auto}.asof+.links{margin-top:0}",
    ".links{display:flex;gap:5px;margin-top:auto}",
    "a,.status{flex:1;text-align:center;font-size:11.5px;font-weight:600;padding:5px 3px;border-radius:7px;" +
      "border:1px solid #cbd5e1;text-decoration:none;white-space:nowrap}",
    "a{background:#fff;color:#334155}a:hover{background:#f1f5f9}",
    "a.primary{background:#2563eb;border-color:#2563eb;color:#fff}a.primary:hover{background:#1d4ed8}",
    ".status{border-style:dashed;color:#64748b}",
    ".note{display:block;color:#64748b;padding:14px 4px 2px}",
    "a:focus-visible,button:focus-visible{outline:3px solid #6d28d9;outline-offset:2px}",
    "@media(max-width:1240px) and (min-width:960px){.grid{grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:6px}.card{padding:8px}.name{font-size:12px}}",
    "@media(max-width:520px){.tabs{display:flex;flex-wrap:nowrap;border-radius:12px}" +
      ".tab{flex:1;line-height:1.25;padding:8px 4px;font-size:12px;border-radius:9px}}",
    "@media(prefers-reduced-motion:reduce){.card{transition:none}.card:hover{transform:none}}"
  ].join("");

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  function link(label, url, deck, className) {
    if (typeof url !== "string" ||
      (url.indexOf("https://") !== 0 &&
        !/^http:\/\/[a-z0-9.-]+\.ts\.net(?::\d{1,5})?\//.test(url))) return null;
    var a = el("a", className, label);
    a.href = url;
    a.setAttribute("aria-label", deck + " " + label);
    return a;
  }

  function card(deck) {
    var box = el("div", "card");
    var head = el("div", "head");
    head.appendChild(el("span", "", deck.icon));
    var name = head.appendChild(el("span", "name", deck.id));
    name.title = deck.id;
    if (deck.id === current) {
      box.setAttribute("aria-current", "page");
      head.appendChild(el("span", "tag", "Current"));
    }
    box.appendChild(head);
    var metrics = el("dl");
    (Array.isArray(deck.metrics) ? deck.metrics : []).forEach(function (metric) {
      metrics.appendChild(el("dt", "", metric.label));
      metrics.appendChild(el("dd", "", metric.value));
    });
    box.appendChild(metrics.firstChild ? metrics : el("span", "empty", "尚無指標"));
    if (metrics.firstChild && deck.as_of) box.appendChild(el("span", "asof", "資料日期 " + deck.as_of));
    var links = el("div", "links");
    var portal = deck.status === "live" &&
      link(deck.restricted ? "授權入口" : "Portal", deck.portal, deck.id, "primary");
    // A working Deck without a public address is a private one.
    links.appendChild(portal || el("span", "status", STATUS[deck.status] || "私人"));
    var repo = link("Repo", deck.repo, deck.id, "");
    if (repo) links.appendChild(repo);
    box.appendChild(links);
    return box;
  }

  function render(nav, list) {
    if (list.schema !== 1 || !Array.isArray(list.families)) throw new Error("unknown list format");
    var own = list.families.filter(function (family) {
      return family.decks.some(function (deck) { return deck.id === current; });
    })[0];
    var tabs = el("div", "tabs");
    var panel = el("div");
    var buttons = [];

    // One family is open at a time. The tabs stay put; only the cards below change.
    function show(open) {
      buttons.forEach(function (button, i) {
        button.setAttribute("aria-pressed", String(list.families[i] === open));
      });
      panel.textContent = "";
      if (!open) return;
      var grid = panel.appendChild(el("div", "grid"));
      open.decks.forEach(function (deck) { grid.appendChild(card(deck)); });
    }

    list.families.forEach(function (family) {
      var button = el("button", "tab", family.label);
      button.type = "button";
      button.addEventListener("click", function () { show(family); });
      buttons.push(tabs.appendChild(button));
    });
    nav.appendChild(tabs);
    nav.appendChild(panel);
    show(own);
    nav.setAttribute("data-version", list.version);
  }

  function start() {
    var host = document.querySelector("[data-deck-bar]") ||
      document.body.appendChild(document.createElement("div"));
    var root = host.attachShadow({ mode: "open" });
    root.appendChild(el("style", "", CSS));
    var nav = el("nav");
    nav.setAttribute("aria-label", "Deck 導覽");
    root.appendChild(nav);
    fetch(source, { cache: "no-cache" })
      .then(function (response) {
        if (!response.ok) throw new Error("HTTP " + response.status);
        return response.json();
      })
      .then(function (list) { render(nav, list); })
      .catch(function () {
        nav.textContent = "";
        nav.appendChild(el("span", "note", "Deck 導覽暫時無法載入"));
      });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
