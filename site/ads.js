/* Ad slots for the static site. Leave html empty until you have a network snippet.
   Paste an Adsterra or PropellerAds tag into html. Do not use Google AdSense here;
   it usually disallows YouTube downloaders. Do not add a second button that says Download.
   The real Download button and the real ZIP button stay the only actions.
   frequencyCapHours applies to onclick, popunder and the interstitial, not to banners.
   Set a slot's enabled to false to hide that placeholder. */
window.BMD_ADS = {
  frequencyCapHours: 12,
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
