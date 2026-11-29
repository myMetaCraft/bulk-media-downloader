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

reset();
w.bmdSetAdAudience(null);
if (!w.bmdInterstitialAllowed("paste") || !w.bmdInterstitialAllowed("paste")) throw new Error("free paste every click");
w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: true });
if (!w.bmdInterstitialAllowed("paste")) throw new Error("over cap paste every click");
reset();
w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: false });
if (w.bmdInterstitialAllowed("paste")) throw new Error("under cap first paste has no overlay");
if (!w.bmdInterstitialAllowed("paste")) throw new Error("under cap second paste has overlay");
if (w.bmdInterstitialAllowed("paste")) throw new Error("under cap third paste has no overlay");
if (w.bmdInterstitialAllowed()) throw new Error("paste clicks do not change the add-link count");

const src = fs.readFileSync(__dirname + "/../site/ads.js", "utf8");
if (src.indexOf("bmdMaybePopunder()") >= 0 && src.indexOf("function () {\n  if (!window.bmdPopunderAllowed") < 0) {
  /* popunder is a function, not called from the loader */
}
if (/bmdMaybePopunder\(\)/.test(src.split("window.bmdMaybePopunder =")[0])) throw new Error("popunder called during load");
if (/bmdShowInterstitial\(\)/.test(src.split("window.bmdShowInterstitial =")[0])) throw new Error("interstitial called during load");

function loadWithGate() {
  const mem = {};
  let appends = 0;
  const slot = {
    hidden: true,
    appends: 0,
    set textContent(v) { if (!v) this.appends = this.appends; },
    appendChild() { appends += 1; this.appends += 1; }
  };
  const gate = { hidden: true, addEventListener() {} };
  const doc = {
    documentElement: { classList: { toggle() {} } },
    getElementById(id) {
      if (id === "gate") return gate;
      if (id === "gate-slot") return slot;
      if (id === "gate-x") return { focus() {}, addEventListener() {} };
      return null;
    },
    querySelector() { return null; },
    addEventListener() {},
    createElement() { return { style: {}, setAttribute() {} }; }
  };
  const context = {
    window: {},
    localStorage: {
      getItem(k) { return Object.prototype.hasOwnProperty.call(mem, k) ? mem[k] : null; },
      setItem(k, v) { mem[k] = String(v); }
    },
    document: doc,
    fetch() { return Promise.resolve({ json: () => Promise.resolve(null) }); },
    Number, String, Date, Math, JSON
  };
  context.window = context;
  vm.runInNewContext(fs.readFileSync(__dirname + "/../site/ads.js", "utf8"), context);
  return { w: context.window, gate, appends: () => appends };
}

const both = loadWithGate();
both.w.bmdSetAdAudience(null);
if (!both.w.bmdShowInterstitial("paste")) throw new Error("free paste opens overlay");
if (both.w.bmdShowInterstitial()) throw new Error("add link while paste overlay is open must not open another");
if (both.appends() !== 1) throw new Error("paste and add together show one overlay");
if (both.gate.hidden !== false) throw new Error("the one overlay stays open");

const premium = loadWithGate();
premium.w.bmdSetAdAudience({ signed_in: true, premium: true, fair_use_reached: false });
if (premium.w.bmdShowInterstitial("paste") || premium.w.bmdShowInterstitial()) throw new Error("under cap first paste and add stay closed");
if (premium.appends() !== 0) throw new Error("under cap first pair draws no banner");
if (!premium.w.bmdShowInterstitial("paste")) throw new Error("under cap second paste opens overlay");
if (premium.w.bmdShowInterstitial()) throw new Error("under cap second add does not stack a second overlay");
if (premium.appends() !== 1) throw new Error("under cap together still one overlay");
premium.w.bmdCloseInterstitial();
if (premium.gate.hidden !== true) throw new Error("close hides the overlay");
if (premium.w.bmdShowInterstitial("paste")) throw new Error("under cap third paste stays closed");
if (premium.w.bmdShowInterstitial()) throw new Error("under cap third add stays closed");
if (!premium.w.bmdShowInterstitial()) throw new Error("under cap fourth add opens its own overlay");
if (premium.appends() !== 2) throw new Error("the later add-link opens its own overlay");

console.log("ads ratio ok");
