const fs = require("fs");
const vm = require("vm");

function runAds(enabled) {
  const store = {};
  const context = {
    window: { BMD_ADS_ENABLED: enabled },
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
  context.window = Object.assign(context, context.window);
  vm.runInNewContext(fs.readFileSync(__dirname + "/../site/ads.js", "utf8"), context);
  return context.window;
}

const off = runAds(false);
if (typeof off.bmdMountPageBanners !== "function") throw new Error("off mount missing");
if (off.bmdSetAdAudience() !== "off") throw new Error("disabled setAudience should return off");
if (off.bmdPageBannerNames().join() !== "") throw new Error("disabled banners should be empty");
if (typeof off.bmdMaybePopunder === "function") throw new Error("popunder still defined when off");
if (typeof off.bmdShowInterstitial === "function") throw new Error("interstitial still defined when off");

const w = runAds(true);
if (w.bmdAdAudience !== "free") throw new Error("default audience");
if (typeof w.bmdMaybePopunder === "function") throw new Error("popunder still defined");
if (typeof w.bmdShowInterstitial === "function") throw new Error("interstitial still defined");

w.bmdSetAdAudience(null);
if (w.bmdAdAudience !== "free") throw new Error("failed lookup is free");
w.bmdSetAdAudience({ signed_in: false });
if (w.bmdPageBannerNames().join() !== "banner-leader,banner-rect") throw new Error("free banners");

w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: true });
if (w.bmdAdAudience !== "free") throw new Error("over cap is full ads");
if (w.bmdPageBannerNames().join() !== "banner-leader,banner-rect") throw new Error("over cap keeps banners");

w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: false });
if (w.bmdAdAudience !== "reduced") throw new Error("under cap is reduced");
if (w.bmdPageBannerNames().join() !== "banner-leader") throw new Error("under cap one banner");

const src = fs.readFileSync(__dirname + "/../site/ads.js", "utf8");
if (/popunder|accountut\.com|interstitial|social-bar|pla3\.com|banner-native|nativeSrc|allow-popups|allow-top-navigation|006e9b72e5c8a4a88b8392b06ab89f00/i.test(src)) {
  throw new Error("redirect or overlay ad still in ads.js");
}
if (!src.includes("banner-leader") || !src.includes("banner-rect")) {
  throw new Error("inline banners missing");
}
if (!src.includes('sandbox", "allow-scripts"') && !src.includes("sandbox', 'allow-scripts'")) {
  throw new Error("banner sandbox should be allow-scripts only");
}
if (!src.includes("BMD_ADS_ENABLED")) {
  throw new Error("ads.js should gate on BMD_ADS_ENABLED");
}
console.log("ads ratio ok");
