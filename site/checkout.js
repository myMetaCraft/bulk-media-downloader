/* FastSpring checkout. Store and product paths come from site/config.js.
   Leave them empty and the pricing buttons stay "Coming soon".
   The HMAC secret never belongs in this file. */
(function () {
  var DEFAULT_API = "https://bulk-media-downloader-production.up.railway.app";
  var fs = window.BMD_FASTSPRING || {};
  var store = String(fs.store || "").trim();
  var monthly = String(fs.monthly || "").trim();
  var yearly = String(fs.yearly || "").trim();

  function ready(product) { return !!(store && product); }

  function hosted(product) {
    var bare = store.replace(/^https?:\/\//, "").replace(/\/$/, "");
    var host = bare.split("/")[0];
    if (host.indexOf(".") < 0) host += ".onfastspring.com";
    return "https://" + host + "/" + String(product).replace(/^\//, "");
  }

  window.bmdFsData = function (data) {
    var id = data && (data.id || data.order || data.reference);
    if (id) location.href = "/thanks/?order=" + encodeURIComponent(id);
  };

  function loadBuilder() {
    if (!store || document.getElementById("fsc-api")) return;
    var script = document.createElement("script");
    script.id = "fsc-api";
    script.src = "https://sbl.onfastspring.com/sbl/1.0.1/fastspring-builder.min.js";
    script.async = true;
    script.setAttribute("data-storefront", store);
    script.setAttribute("data-continuous", "true");
    script.setAttribute("data-data-callback", "bmdFsData");
    document.body.appendChild(script);
  }

  function checkout(product) {
    try {
      if (window.fastspring && window.fastspring.builder) {
        window.fastspring.builder.push({
          reset: true,
          products: [{ path: product, quantity: 1 }],
          checkout: true
        });
        return;
      }
    } catch (e) {}
    location.href = hosted(product);
  }

  function arm(id, product, label) {
    var button = document.getElementById(id);
    if (!button || !ready(product)) return;
    button.disabled = false;
    button.textContent = label;
    button.onclick = function () { checkout(product); };
  }

  if (ready(monthly) || ready(yearly)) loadBuilder();
  arm("buy-monthly", monthly, "Subscribe monthly");
  arm("buy-yearly", yearly, "Subscribe yearly");

  var status = document.getElementById("thanks-status");
  if (!status) return;
  var params = new URLSearchParams(location.search);
  var api = String(params.get("api") || window.BMD_API || DEFAULT_API).replace(/\/$/, "");
  var order = params.get("order") || params.get("orderId") || params.get("id") || params.get("reference") || "";
  var keyBox = document.getElementById("thanks-key");
  var save = document.getElementById("thanks-save");

  function showKey(key) {
    keyBox.hidden = false;
    keyBox.value = key;
    save.hidden = false;
    status.textContent = "Premium is active for this order. Save the key in this browser. It is sent with your next download.";
  }

  save.onclick = function () {
    try {
      localStorage.setItem("bmd-license", keyBox.value.trim());
      status.textContent = "Saved on this device.";
    } catch (e) {
      status.textContent = "This browser blocked local storage. Copy the key and paste it on the pricing page.";
    }
  };

  if (!order) {
    status.textContent = "No order number was in this link. If you already have a key, paste it below.";
    return;
  }

  var tries = 0;
  function poll() {
    fetch(api + "/api/license?order=" + encodeURIComponent(order))
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, body: j }; }); })
      .then(function (res) {
        if (res.ok && res.body.key) { showKey(res.body.key); return; }
        if (res.body && res.body.status === "revoked") {
          status.textContent = "This subscription is no longer active.";
          return;
        }
        tries += 1;
        if (tries < 8) {
          status.textContent = "Payment received. Waiting for the license key…";
          setTimeout(poll, 1500);
        } else {
          status.textContent = "The key is not ready yet. Wait a minute and reload this page. You can also paste a key below if you already have one.";
        }
      })
      .catch(function () {
        status.textContent = "The download server could not be reached. Reload this page in a moment.";
      });
  }
  poll();
})();
