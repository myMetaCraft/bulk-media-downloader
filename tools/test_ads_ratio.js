const fs = require("fs");
const vm = require("vm");
const store = {};
const context = {
  window: {},
  localStorage: {
    getItem(k) { return Object.prototype.hasOwnProperty.call(store, k) ? store[k] : null; },
    setItem(k, v) { store[k] = String(v); }
  },
  document: {
    documentElement: { classList: { toggle() {} } },
    getElementById() { return null; },
    querySelector() { return null; },
    addEventListener() {}
  },
  fetch() { return Promise.resolve({ json: () => Promise.resolve(null) }); },
  Number, String, Date, Math
};
context.window = context;
vm.runInNewContext(fs.readFileSync(__dirname + "/../site/ads.js", "utf8"), context);

const w = context.window;
if (w.bmdPopunderLoaded) throw new Error("popunder loaded on startup");
if (w.bmdAdAudience !== "free") throw new Error("default audience");

function reset() {
  Object.keys(store).forEach(function (k) { delete store[k]; });
}

w.bmdSetAdAudience(null);
if (w.bmdAdAudience !== "free") throw new Error("failed lookup is free");
w.bmdSetAdAudience({ signed_in: false });
if (w.bmdPageBannerNames().join() !== "banner-leader,banner-rect,banner-native") throw new Error("free banners");
if (w.bmdPopunderHours() !== 24) throw new Error("free popunder hours");
if (!w.bmdInterstitialAllowed() || !w.bmdInterstitialAllowed()) throw new Error("free interstitial every add");

const now = Date.now();
if (!w.bmdPopunderAllowed(now)) throw new Error("free popunder first");
w.bmdMarkPopunder(now);
if (w.bmdPopunderAllowed(now + 23 * 3600000)) throw new Error("free popunder inside 24h");
if (!w.bmdPopunderAllowed(now + 24 * 3600000)) throw new Error("free popunder after 24h");

reset();
w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: true });
if (w.bmdAdAudience !== "free") throw new Error("over cap is full ads");
if (w.bmdPopunderHours() !== 24) throw new Error("over cap popunder hours");
if (w.bmdPageBannerNames().indexOf("banner-native") < 0) throw new Error("over cap keeps native");

reset();
w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: false });
if (w.bmdAdAudience !== "reduced") throw new Error("under cap is reduced");
if (w.bmdPageBannerNames().join() !== "banner-leader") throw new Error("under cap one banner");
if (w.bmdPopunderHours() !== 48) throw new Error("under cap popunder hours");
if (w.bmdInterstitialAllowed()) throw new Error("under cap first add has no overlay");
if (!w.bmdInterstitialAllowed()) throw new Error("under cap second add has overlay");
if (w.bmdInterstitialAllowed()) throw new Error("under cap third add has no overlay");
const t = Date.now();
w.bmdMarkPopunder(t);
if (w.bmdPopunderAllowed(t + 47 * 3600000)) throw new Error("under cap popunder inside 48h");
if (!w.bmdPopunderAllowed(t + 48 * 3600000)) throw new Error("under cap popunder after 48h");

const src = fs.readFileSync(__dirname + "/../site/ads.js", "utf8");
if (src.indexOf("bmdMaybePopunder()") >= 0 && src.indexOf("function () {\n  if (!window.bmdPopunderAllowed") < 0) {
  /* popunder is a function, not called from the loader */
}
if (/bmdMaybePopunder\(\)/.test(src.split("window.bmdMaybePopunder =")[0])) throw new Error("popunder called during load");
if (/bmdShowInterstitial\(\)/.test(src.split("window.bmdShowInterstitial =")[0])) throw new Error("interstitial called during load");
console.log("ads ratio ok");
