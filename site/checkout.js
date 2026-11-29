/* Checkout buttons. Stripe is used when the server says so. FastSpring is used
   only when the server is switched to that provider and site/config.js has paths.
   Secrets never belong in this file. */
(function () {
  var DEFAULT_API = "https://bulk-media-downloader-production.up.railway.app";
  var fs = window.BMD_FASTSPRING || {};
  var store = String(fs.store || "").trim();
  var monthly = String(fs.monthly || "").trim();
  var yearly = String(fs.yearly || "").trim();

  function apiBase() {
    var params = new URLSearchParams(location.search);
    return String(params.get("api") || window.BMD_API || DEFAULT_API).replace(/\/$/, "");
  }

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

  function fastspringCheckout(product) {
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

  function stripeCheckout(plan) {
    var button = document.getElementById(plan === "yearly" ? "buy-yearly" : "buy-monthly");
    if (button) button.disabled = true;
    fetch(apiBase() + "/api/checkout", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ plan: plan })
    }).then(function (r) {
      return r.json().then(function (j) { return { ok: r.ok, body: j }; });
    }).then(function (res) {
      if (res.ok && res.body.url) { location.href = res.body.url; return; }
      if (button) button.disabled = false;
      var note = document.getElementById("license-note");
      if (note) note.textContent = (res.body && res.body.error) || "Checkout could not start.";
    }).catch(function () {
      if (button) button.disabled = false;
    });
  }

  function arm(id, label, onclick) {
    var button = document.getElementById(id);
    if (!button) return;
    button.disabled = false;
    button.className = "btn";
    button.textContent = label;
    button.onclick = onclick;
  }

  function wireFastspring() {
    if (ready(monthly) || ready(yearly)) loadBuilder();
    if (ready(monthly)) arm("buy-monthly", "Subscribe monthly", function () { fastspringCheckout(monthly); });
    if (ready(yearly)) arm("buy-yearly", "Subscribe yearly", function () { fastspringCheckout(yearly); });
  }

  function wireStripe() {
    arm("buy-monthly", "Subscribe monthly", function () { stripeCheckout("monthly"); });
    arm("buy-yearly", "Subscribe yearly", function () { stripeCheckout("yearly"); });
  }

  var manage = document.getElementById("manage-sub");
  function showManage() {
    if (!manage) return;
    var key = "";
    try { key = localStorage.getItem("bmd-license") || ""; } catch (e) {}
    if (!key) return;
    manage.hidden = false;
    manage.onclick = function () {
      manage.disabled = true;
      fetch(apiBase() + "/api/portal", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Authorization": "Bearer " + key },
        body: "{}"
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (j.url) location.href = j.url;
        else manage.disabled = false;
      }).catch(function () { manage.disabled = false; });
    };
  }

  fetch(apiBase() + "/api/config").then(function (r) { return r.json(); }).then(function (cfg) {
    var payment = (cfg && cfg.payment) || {};
    if (payment.provider === "stripe" && payment.configured) wireStripe();
    else if (payment.provider === "fastspring") wireFastspring();
    if (payment.provider === "stripe") showManage();
  }).catch(function () {});

  var status = document.getElementById("thanks-status");
  if (!status) return;
  var params = new URLSearchParams(location.search);
  var api = apiBase();
  var session = params.get("session_id") || "";
  var order = params.get("order") || params.get("orderId") || params.get("id") || params.get("reference") || "";
  var keyBox = document.getElementById("thanks-key");
  var save = document.getElementById("thanks-save");

  function showKey(key) {
    keyBox.hidden = false;
    keyBox.value = key;
    save.hidden = false;
    if (manage) manage.hidden = false;
    status.textContent = "Premium is active for this order. Save the key in this browser. It is sent with your next download.";
    try { localStorage.setItem("bmd-license", key); } catch (e) {}
    showManage();
  }

  save.onclick = function () {
    try {
      localStorage.setItem("bmd-license", keyBox.value.trim());
      status.textContent = "Saved on this device.";
      showManage();
    } catch (e) {
      status.textContent = "This browser blocked local storage. Copy the key and paste it on the pricing page.";
    }
  };

  if (!session && !order) {
    status.textContent = "No order number was in this link. If you already have a key, paste it below.";
    showManage();
    return;
  }

  var query = session ? ("session_id=" + encodeURIComponent(session)) : ("order=" + encodeURIComponent(order));
  var tries = 0;
  function poll() {
    fetch(api + "/api/license?" + query)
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
