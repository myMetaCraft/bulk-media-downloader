/* Ad slots for the static site. Leave html empty until you have a network snippet.
   Paste an Adsterra or PropellerAds tag into html. Do not use Google AdSense here;
   it usually disallows YouTube downloaders. Do not add a second button that says Download.
   The real Download button and the real ZIP button stay the only actions.
   frequencyCapHours applies to onclick, popunder and the interstitial, not to banners.
   Free uses every slot. Premium (tier "premium") keeps the top and bottom banners,
   drops the middle and native banners, skips the interstitial, popunder and onclick,
   and shows the social bar at most once every 24 hours. */
window.BMD_ADS = {
  frequencyCapHours: 12,
  socialBarCapHours: 0,
  tiers: {
    premium: {
      hide: ["banner-mid", "banner-native", "interstitial", "popunder", "onclick"],
      socialBarCapHours: 24
    }
  },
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

window.bmdApplyAdTier = function (tier) {
  var ads = window.BMD_ADS;
  if (!ads || tier !== "premium") return;
  var rule = (ads.tiers && ads.tiers.premium) || {};
  (rule.hide || []).forEach(function (name) {
    if (ads.slots[name]) ads.slots[name].enabled = false;
    document.querySelectorAll('[data-ad="' + name + '"]').forEach(function (el) { el.hidden = true; });
  });
  if (rule.socialBarCapHours) ads.socialBarCapHours = rule.socialBarCapHours;
  document.documentElement.classList.add("ads-fewer");
  if (window.bmdSocialDecided) return;
  window.bmdSocialDecided = true;
  var hours = Number(ads.socialBarCapHours || 0);
  var bar = document.querySelector('[data-ad="social-bar"]');
  if (!hours || !bar) return;
  var last = 0;
  try { last = Number(localStorage.getItem("bmd-social-cap") || 0); } catch (e) {}
  if (last && (Date.now() - last) < hours * 3600000) {
    bar.hidden = true;
    return;
  }
  try { localStorage.setItem("bmd-social-cap", String(Date.now())); } catch (e) {}
};

(function () {
  var key = "";
  try { key = localStorage.getItem("bmd-license") || ""; } catch (e) {}
  if (!key) return;
  var api = String(window.BMD_API || "https://bulk-media-downloader-production.up.railway.app").replace(/\/$/, "");
  fetch(api + "/api/config", { headers: { Authorization: "Bearer " + key } })
    .then(function (r) { return r.json(); })
    .then(function (cfg) { if (cfg && cfg.tier) window.bmdApplyAdTier(cfg.tier); })
    .catch(function () {});
})();
