/* Ad slots for the static site. Leave html empty until you have a network snippet.
   Paste an Adsterra or PropellerAds tag into html. Do not use Google AdSense here;
   it usually disallows YouTube downloaders. Do not add a second button that says Download.
   The real Download button and the real ZIP button stay the only actions.
   Free and Premium see the same slots. premiumAdRatio 0.5 means about half as often:
   click ads (Add link, Download popunder) on every second trigger, time caps doubled
   (12h becomes 24h), and each banner on about half of page views.
   popunderOnAddLink turns the Add link click ad on or off.
   addLinkCapSeconds 0 means every eligible click. A larger number waits that long
   between Add link ads. */
window.BMD_ADS = {
  frequencyCapHours: 12,
  premiumAdRatio: 0.5,
  popunderOnAddLink: true,
  addLinkCapSeconds: 0,
  bannerSlots: ["banner-top", "banner-mid", "banner-bottom", "banner-native", "social-bar"],
  slots: {
    "banner-top": { enabled: true, html: "" },
    "banner-mid": { enabled: true, html: "" },
    "banner-bottom": { enabled: true, html: "" },
    "banner-native": { enabled: true, html: "" },
    "social-bar": { enabled: true, html: "" },
    "interstitial": { enabled: true, html: "" },
    "popunder": { enabled: true, html: "" },
    "onclick": { enabled: true, html: "" }
  }
};

window.bmdAdTier = "free";

function bmdPremiumRatio() {
  if (window.bmdAdTier !== "premium") return 1;
  var ratio = Number((window.BMD_ADS || {}).premiumAdRatio);
  if (!(ratio > 0)) return 0;
  if (ratio >= 1) return 1;
  return ratio;
}

function bmdEveryNth() {
  var ratio = bmdPremiumRatio();
  if (ratio >= 1) return 1;
  if (ratio <= 0) return 0;
  return Math.max(2, Math.round(1 / ratio));
}

window.bmdCapHours = function () {
  var hours = Number((window.BMD_ADS || {}).frequencyCapHours || 0);
  var ratio = bmdPremiumRatio();
  if (ratio > 0 && ratio < 1) return hours / ratio;
  return hours;
};

window.bmdClickAdAllowed = function (kind) {
  var ads = window.BMD_ADS || {};
  if (kind === "add-link" && ads.popunderOnAddLink === false) return false;
  var seconds = kind === "add-link" ? Number(ads.addLinkCapSeconds || 0) : 0;
  if (seconds > 0) {
    var last = 0;
    try { last = Number(localStorage.getItem("bmd-add-link-cap") || 0); } catch (e) {}
    if (last && (Date.now() - last) < seconds * 1000) return false;
  }
  var step = bmdEveryNth();
  if (step === 0) return false;
  var allow = true;
  if (step > 1) {
    var key = "bmd-ad-click-" + kind;
    var count = 0;
    try { count = Number(localStorage.getItem(key) || 0); } catch (e) {}
    count += 1;
    try { localStorage.setItem(key, String(count)); } catch (e) {}
    allow = count % step === 0;
  }
  if (allow && seconds > 0) {
    try { localStorage.setItem("bmd-add-link-cap", String(Date.now())); } catch (e) {}
  }
  return allow;
};

window.bmdApplyAdTier = function (tier) {
  window.bmdAdTier = tier === "premium" ? "premium" : "free";
  document.documentElement.classList.toggle("ads-fewer", window.bmdAdTier === "premium");
  var ads = window.BMD_ADS || {};
  var names = ads.bannerSlots || [];
  var step = bmdEveryNth();
  var view = 1;
  try { view = Number(localStorage.getItem("bmd-ad-views") || 0); } catch (e) {}
  if (!window.bmdViewCounted) {
    window.bmdViewCounted = true;
    view += 1;
    try { localStorage.setItem("bmd-ad-views", String(view)); } catch (e) {}
  }
  names.forEach(function (name, index) {
    var show = step === 0 ? false : (step === 1 || ((view + index) % step === 0));
    if (ads.slots && ads.slots[name]) ads.slots[name].enabled = show;
    document.querySelectorAll('[data-ad="' + name + '"]').forEach(function (el) { el.hidden = !show; });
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
  function apply(cfg) { if (cfg && cfg.tier) window.bmdApplyAdTier(cfg.tier); }
  fetch(api + "/api/config", { credentials: "include" })
    .then(function (r) { return r.json(); })
    .then(apply)
    .catch(function (e) {
      if (!override && api !== FALLBACK && e instanceof TypeError) {
        fetch(FALLBACK + "/api/config", { credentials: "include" })
          .then(function (r) { return r.json(); }).then(apply).catch(function () {});
      }
    });
})();
