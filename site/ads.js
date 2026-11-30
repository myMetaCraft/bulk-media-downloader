/* Ads are off unless window.BMD_ADS_ENABLED is true (set in config.js).
   Keep this file so banners can be turned back on without rewriting the page. */
if (window.BMD_ADS_ENABLED === false || window.BMD_ADS_ENABLED == null) {
  window.bmdMountPageBanners = function () {};
  window.bmdSetAdAudience = function () { return "off"; };
  window.bmdPageBannerNames = function () { return []; };
} else {
/* Adsterra inline banners on the downloader pages only.
   Free visitors, and Premium visitors who are over the monthly link cap, see the leaderboard and rectangle.
   Premium visitors under the cap see the leaderboard only.
   The native unit is not used: it could redirect the visitor or open another tab on load.
   Banner iframes may run their own scripts, but cannot open tabs, popups, or navigate the top page.
   If the account request fails, the visitor is treated as free. */
window.BMD_ADS = {
  premiumAdRatio: 0.5,
  banners: {
    leaderDesktop: { key: "f4491afeec6ac93aa2b253fecfc5afa0", w: 728, h: 90, src: "https://bellnewyork.org/22/f4491afeec6ac93aa2b253fecfc5afa0" },
    leaderMobile: { key: "4bfcabe2c9060d9c0291d954c5f66afb", w: 320, h: 50, src: "https://bellnewyork.org/22/4bfcabe2c9060d9c0291d954c5f66afb" },
    rect: { key: "45a65db613211852d937882bdc335cce", w: 300, h: 250, src: "https://bellnewyork.org/22/45a65db613211852d937882bdc335cce" }
  },
  slots: {
    "banner-leader": { enabled: true, html: "" },
    "banner-rect": { enabled: true, html: "" }
  }
};

window.bmdAdTier = "free";
window.bmdAdAudience = "free";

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
  return ["banner-leader", "banner-rect"];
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
  /* Scripts may run inside the frame. Same-origin is omitted so the frame cannot
     break out of the sandbox. Popups and top-level navigation are not allowed. */
  frame.setAttribute("sandbox", "allow-scripts");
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
  ["banner-leader", "banner-rect"].forEach(function (name) {
    var el = document.querySelector('[data-ad="' + name + '"]');
    if (!el) return;
    if (names.indexOf(name) < 0) { el.hidden = true; el.textContent = ""; return; }
    if (name === "banner-leader") bmdFill(el, window.bmdBannerFrame(bmdLeaderSpec()));
    else bmdFill(el, window.bmdBannerFrame(window.BMD_ADS.banners.rect));
  });
};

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

}
