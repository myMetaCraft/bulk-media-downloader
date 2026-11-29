const fs = require("fs");
const vm = require("vm");
const store = {};
const hidden = {};
const context = {
  window: {},
  localStorage: {
    getItem(k) { return Object.prototype.hasOwnProperty.call(store, k) ? store[k] : null; },
    setItem(k, v) { store[k] = String(v); }
  },
  document: {
    documentElement: { classList: { toggle() {} } },
    querySelectorAll(sel) {
      const name = /data-ad="([^"]+)"/.exec(sel);
      const id = name ? name[1] : sel;
      return [{
        set hidden(v) { hidden[id] = v; },
        get hidden() { return !!hidden[id]; }
      }];
    }
  },
  fetch() { return Promise.resolve({ json: () => Promise.resolve({}) }); },
  Number, String, Date, Math
};
context.window = context;
vm.runInNewContext(fs.readFileSync(__dirname + "/../site/ads.js", "utf8"), context);

const ads = context.window.BMD_ADS;
if (ads.premiumAdRatio !== 0.5) throw new Error("ratio");
if (ads.popunderOnAddLink !== true) throw new Error("popunder flag");
if (ads.addLinkCapSeconds !== 0) throw new Error("cap seconds");

context.window.bmdApplyAdTier("free");
["banner-top", "banner-mid", "banner-bottom", "banner-native", "social-bar"].forEach(function (name) {
  if (hidden[name]) throw new Error("free hid " + name);
});
if (context.window.bmdCapHours() !== 12) throw new Error("free cap " + context.window.bmdCapHours());
if (!context.window.bmdClickAdAllowed("add-link")) throw new Error("free add 1");
if (!context.window.bmdClickAdAllowed("add-link")) throw new Error("free add 2");
if (!context.window.bmdClickAdAllowed("download")) throw new Error("free download");

context.window.bmdViewCounted = false;
context.window.bmdApplyAdTier("premium");
if (context.window.bmdCapHours() !== 24) throw new Error("premium cap " + context.window.bmdCapHours());
const shown = ["banner-top", "banner-mid", "banner-bottom", "banner-native", "social-bar"].filter(function (name) { return !hidden[name]; });
if (shown.length < 2 || shown.length > 3) throw new Error("premium banners " + shown.join(","));
if (context.window.bmdClickAdAllowed("add-link")) throw new Error("premium add 1 should wait");
if (!context.window.bmdClickAdAllowed("add-link")) throw new Error("premium add 2 should show");
if (context.window.bmdClickAdAllowed("download")) throw new Error("premium download 1 should wait");
if (!context.window.bmdClickAdAllowed("download")) throw new Error("premium download 2 should show");
console.log("ads ratio ok");
