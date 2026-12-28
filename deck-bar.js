/* Deck Bar. Add to a portal:
 *   <script src=".../deck-bar.js" data-deck="UX-Deck" defer></script>
 * data-list overrides the list address (default: data/decks.json beside this file).
 * The bar mounts in [data-deck-bar] if the page has one, else at the end of <body>.
 */
(function () {
  "use strict";
  var script = document.currentScript;
  var current = script.getAttribute("data-deck") || "";
  var source = new URL(script.getAttribute("data-list") || "data/decks.json", script.src).href;
  var STATUS = { not_deployed: "未部署", blocked: "受阻" };
  var CSS = ":host{display:block;margin:24px auto;padding:0 16px;max-width:1200px;" +
    "font:14px/1.5 system-ui,sans-serif;color:#142f42}" +
    "nav{display:flex;flex-wrap:wrap;gap:10px;align-items:stretch}" +
    ".card,.family{box-sizing:border-box;background:#fff;border:1px solid #dbe4ed;border-radius:12px;" +
    "padding:10px 14px;color:inherit;font:inherit}" +
    ".card{min-width:150px}.card[aria-current]{border:2px solid #6d28d9;background:#faf5ff}" +
    ".name{font-weight:700}.tag{margin-left:6px;font-size:12px;color:#6d28d9}" +
    ".links{display:flex;gap:10px;margin-top:4px}a{color:#006d63}" +
    ".status,.note{color:#53667b}.family{cursor:pointer;font-weight:700}" +
    "a:focus-visible,button:focus-visible,.card:focus-visible{outline:3px solid #6d28d9;outline-offset:2px}" +
    "@media(max-width:520px){nav{flex-direction:column}}";

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  function link(label, url, deck) {
    if (typeof url !== "string" || url.indexOf("https://") !== 0) return null;
    var a = el("a", "", label);
    a.href = url;
    a.setAttribute("aria-label", deck + " " + label);
    return a;
  }

  function card(deck) {
    var box = el("div", "card");
    var head = el("div", "name", deck.icon + " " + deck.id);
    if (deck.id === current) {
      box.setAttribute("aria-current", "page");
      head.appendChild(el("span", "tag", "Current"));
    }
    box.appendChild(head);
    var links = el("div", "links");
    var portal = deck.status === "live" &&
      link(deck.restricted ? "授權入口" : "Portal", deck.portal, deck.id);
    if (portal) links.appendChild(portal);
    else links.appendChild(el("span", "status", STATUS[deck.status] || "無 Portal"));
    var repo = link("Repo", deck.repo, deck.id);
    if (repo) links.appendChild(repo);
    box.appendChild(links);
    return box;
  }

  function render(nav, list) {
    if (list.schema !== 1 || !Array.isArray(list.families)) throw new Error("unknown list format");
    var own = list.families.filter(function (family) {
      return family.decks.some(function (deck) { return deck.id === current; });
    })[0];
    var ordered = own ? [own].concat(list.families.filter(function (f) { return f !== own; }))
      : list.families;
    // One family is open at a time: its cards come first, the others stay as entry buttons.
    function show(open, focus) {
      nav.textContent = "";
      var first = null;
      if (open && open.private) {
        first = nav.appendChild(el("span", "card note", "私人家族，不公開成員"));
      } else if (open) {
        open.decks.forEach(function (deck) {
          var node = nav.appendChild(card(deck));
          first = first || node;
        });
      }
      ordered.forEach(function (family) {
        if (family === open) return;
        var button = el("button", "family", family.label);
        button.type = "button";
        button.setAttribute("aria-expanded", "false");
        button.addEventListener("click", function () { show(family, true); });
        nav.appendChild(button);
      });
      // The pressed button is gone; keep keyboard users at the cards it opened.
      if (focus && first) {
        first.setAttribute("tabindex", "-1");
        first.focus();
      }
    }
    show(own, false);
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
