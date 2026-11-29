/* Adsterra on the downloader pages only.
   Free visitors, and Premium visitors who are over the monthly link cap, see every unit.
   Premium visitors under the cap see one leaderboard, a popunder at most every 48 hours,
   the add-link overlay on every second new field, and the paste overlay on every second Paste click.
   The popunder script is not requested until Download is clicked.
   The add-link overlay is not shown until Add link is clicked.
   The paste overlay is the same closable interstitial, shown only after the clipboard read has been started.
   If Add link and Paste both ask while the overlay is already open, it stays one overlay.
   If the account request fails, the visitor is treated as free. */
window.BMD_ADS = {
  premiumAdRatio: 0.5,
  popunderHoursFree: 24,
  popunderHoursPremium: 48,
  popunderSrc: "https://accountut.com/1/f5c8e8b11980c347a9c91dcd1104da3d",
  nativeSrc: "https://bellnewyork.org/21/006e9b72e5c8a4a88b8392b06ab89f00",
  nativeId: "container-006e9b72e5c8a4a88b8392b06ab89f00",
  banners: {
    leaderDesktop: { key: "f4491afeec6ac93aa2b253fecfc5afa0", w: 728, h: 90, src: "https://bellnewyork.org/22/f4491afeec6ac93aa2b253fecfc5afa0" },
    leaderMobile: { key: "4bfcabe2c9060d9c0291d954c5f66afb", w: 320, h: 50, src: "https://bellnewyork.org/22/4bfcabe2c9060d9c0291d954c5f66afb" },
    rect: { key: "45a65db613211852d937882bdc335cce", w: 300, h: 250, src: "https://bellnewyork.org/22/45a65db613211852d937882bdc335cce" }
  },
  slots: {
    "banner-leader": { enabled: true, html: "" },
    "banner-rect": { enabled: true, html: "" },
    "banner-native": { enabled: true, html: "" },
    "interstitial": { enabled: true, html: "" },
    "popunder": { enabled: true, html: "" }
  }
};

window.bmdAdTier = "free";
window.bmdAdAudience = "free";
window.bmdPopunderLoaded = false;

window.bmdSetAdAudience = function (account) {
  var reduced = !!(account && account.signed_in && account.premium && !account.fair_use_reached);
  window.bmdAdAudience = reduced ? "reduced" : "free";
  window.bmdAdTier = reduced ? "premium" : "free";
  if (document && document.documentElement && document.documentElement.classList) {
    document.documentElement.classList.toggle("ads-fewer", reduced);
  }
  return window.bmdAdAudience;
};

window.bmdPageBannerNames = function () {
  if (window.bmdAdAudience === "reduced") return ["banner-leader"];
  return ["banner-leader", "banner-rect", "banner-native"];
};

window.bmdPopunderHours = function () {
  return window.bmdAdAudience === "reduced" ? 48 : 24;
};

window.bmdPopunderAllowed = function (now) {
  now = now || Date.now();
  var last = 0;
  try { last = Number(localStorage.getItem("bmd-popunder-at") || 0); } catch (e) {}
  return !last || (now - last) >= window.bmdPopunderHours() * 3600000;
};

window.bmdMarkPopunder = function (now) {
  try { localStorage.setItem("bmd-popunder-at", String(now || Date.now())); } catch (e) {}
};

window.bmdInterstitialAllowed = function (kind) {
  if (window.bmdAdAudience !== "reduced") return true;
  var key = kind === "paste" ? "bmd-paste-ads" : "bmd-add-field-ads";
  var n = 0;
  try { n = Number(localStorage.getItem(key) || 0); } catch (e) {}
  n += 1;
  try { localStorage.setItem(key, String(n)); } catch (e) {}
  return n % 2 === 0;
};

function bmdLeaderSpec() {
  var ads = window.BMD_ADS.banners;
  var mobile = false;
  try { mobile = window.matchMedia && window.matchMedia("(max-width: 700px)").matches; } catch (e) {}
  return mobile ? ads.leaderMobile : ads.leaderDesktop;
}

function bmdBannerDocument(spec) {
  var options = JSON.stringify({ key: spec.key, format: "iframe", height: spec.h, width: spec.w, params: {} });
  return "<!doctype html><html><head><meta charset=\"utf-8\"></head><body style=\"margin:0\">"
    + "<script>var atOptions=" + options + ";<\/script>"
    + "<script data-cfasync=\"false\" src=\"" + spec.src + "\"><\/script></body></html>";
}

window.bmdBannerFrame = function (spec) {
  var frame = document.createElement("iframe");
  frame.width = String(spec.w);
  frame.height = String(spec.h);
  frame.title = "Advertisement";
  frame.setAttribute("scrolling", "no");
  frame.style.border = "0";
  frame.style.maxWidth = "100%";
  frame.setAttribute("sandbox", "allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox");
  frame.srcdoc = bmdBannerDocument(spec);
  return frame;
};

function bmdFill(el, node) {
  if (!el) return;
  el.hidden = false;
  el.textContent = "";
  el.appendChild(node);
}

window.bmdMountPageBanners = function () {
  if (!document || !document.querySelector) return;
  var names = window.bmdPageBannerNames();
  ["banner-leader", "banner-rect", "banner-native"].forEach(function (name) {
    var el = document.querySelector('[data-ad="' + name + '"]');
    if (!el) return;
    if (names.indexOf(name) < 0) { el.hidden = true; el.textContent = ""; return; }
    if (name === "banner-leader") bmdFill(el, window.bmdBannerFrame(bmdLeaderSpec()));
    else if (name === "banner-rect") bmdFill(el, window.bmdBannerFrame(window.BMD_ADS.banners.rect));
    else {
      el.hidden = false;
      el.textContent = "";
      var script = document.createElement("script");
      script.async = true;
      script.setAttribute("fetchpriority", "high");
      script.setAttribute("data-cfasync", "false");
      script.src = window.BMD_ADS.nativeSrc;
      var box = document.createElement("div");
      box.id = window.BMD_ADS.nativeId;
      el.appendChild(script);
      el.appendChild(box);
    }
  });
};

window.bmdMaybePopunder = function (now) {
  if (!window.bmdPopunderAllowed(now)) return false;
  window.bmdMarkPopunder(now);
  if (window.bmdPopunderLoaded) return true;
  window.bmdPopunderLoaded = true;
  if (!document || !document.createElement || !document.body) return true;
  var script = document.createElement("script");
  script.setAttribute("data-cfasync", "false");
  script.src = window.BMD_ADS.popunderSrc;
  document.body.appendChild(script);
  return true;
};

window.bmdCloseInterstitial = function () {
  var gate = document.getElementById ? document.getElementById("gate") : null;
  if (gate) gate.hidden = true;
  var slot = document.getElementById ? document.getElementById("gate-slot") : null;
  if (slot) slot.textContent = "";
};

window.bmdShowInterstitial = function (kind) {
  var allowed = window.bmdInterstitialAllowed(kind);
  var gate = document.getElementById ? document.getElementById("gate") : null;
  var slot = document.getElementById ? document.getElementById("gate-slot") : null;
  if (gate && gate.hidden === false) return false;
  if (!allowed) return false;
  if (!gate || !slot || !document.createElement) return false;
  slot.textContent = "";
  slot.appendChild(window.bmdBannerFrame(window.BMD_ADS.banners.rect));
  gate.hidden = false;
  var close = document.getElementById("gate-x");
  if (close && close.focus) close.focus();
  return true;
};

(function () {
  if (!document || !document.getElementById) return;
  var gate = document.getElementById("gate");
  var close = document.getElementById("gate-x");
  if (close) close.addEventListener("click", function () { window.bmdCloseInterstitial(); });
  if (gate && gate.addEventListener) gate.addEventListener("click", function (e) { if (e.target === gate) window.bmdCloseInterstitial(); });
  if (document.addEventListener) document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") window.bmdCloseInterstitial();
  });
})();

(function () {
  var PRIMARY = "https://api.bulkmediadownloader.com";
  var FALLBACK = "https://bulk-media-downloader-production.up.railway.app";
  var override = "";
  if (typeof URLSearchParams !== "undefined" && typeof location !== "undefined") {
    override = new URLSearchParams(location.search).get("api") || "";
  }
  var api = String(override || window.BMD_API || PRIMARY).replace(/\/$/, "");
  var settled = false;
  function finish(account) {
    if (settled) return;
    settled = true;
    window.bmdSetAdAudience(account);
    if (document.querySelector && document.querySelector("[data-ad='banner-leader']")) window.bmdMountPageBanners();
  }
  function read(r) { return r.json().catch(function () { return null; }); }
  if (typeof fetch !== "function") { finish(null); return; }
  var timer = typeof setTimeout === "function" ? setTimeout(function () { finish(null); }, 2500) : 0;
  function stopWait() { if (typeof clearTimeout === "function") clearTimeout(timer); }
  fetch(api + "/api/account", { credentials: "include" })
    .then(read)
    .then(function (account) { stopWait(); finish(account); })
    .catch(function (e) {
      if (!override && api !== FALLBACK && e instanceof TypeError) {
        fetch(FALLBACK + "/api/account", { credentials: "include" })
          .then(read)
          .then(function (account) { stopWait(); finish(account); })
          .catch(function () { stopWait(); finish(null); });
        return;
      }
      stopWait();
      finish(null);
    });
})();
