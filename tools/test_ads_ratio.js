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
if (w.bmdAdAudience !== "free") throw new Error("default audience");
if (typeof w.bmdMaybePopunder === "function") throw new Error("popunder still defined");
if (typeof w.bmdShowInterstitial === "function") throw new Error("interstitial still defined");

w.bmdSetAdAudience(null);
if (w.bmdAdAudience !== "free") throw new Error("failed lookup is free");
w.bmdSetAdAudience({ signed_in: false });
if (w.bmdPageBannerNames().join() !== "banner-leader,banner-rect,banner-native") throw new Error("free banners");

w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: true });
if (w.bmdAdAudience !== "free") throw new Error("over cap is full ads");
if (w.bmdPageBannerNames().indexOf("banner-native") < 0) throw new Error("over cap keeps native");

w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: false });
if (w.bmdAdAudience !== "reduced") throw new Error("under cap is reduced");
if (w.bmdPageBannerNames().join() !== "banner-leader") throw new Error("under cap one banner");

const src = fs.readFileSync(__dirname + "/../site/ads.js", "utf8");
if (/popunder|accountut\.com|interstitial|social-bar|pla3\.com/i.test(src)) throw new Error("overlay ad still in ads.js");
if (!src.includes("banner-leader") || !src.includes("banner-rect") || !src.includes("banner-native")) {
  throw new Error("inline banners missing");
}
console.log("ads ratio ok");
