/* Checkout buttons. Stripe is used when the server says so. FastSpring is used
   only when the server is switched to that provider and site/config.js has paths.
   Secrets never belong in this file. */
(function () {
  var PRIMARY = "https://api.bulkmediadownloader.com";
  var FALLBACK = "https://bulk-media-downloader-production.up.railway.app";
  var fs = window.BMD_FASTSPRING || {};
  var store = String(fs.store || "").trim();
  var monthly = String(fs.monthly || "").trim();
  var yearly = String(fs.yearly || "").trim();

  function apiBase() {
    var params = new URLSearchParams(location.search);
    return String(params.get("api") || window.BMD_API || PRIMARY).replace(/\/$/, "");
  }

  function fetchApi(path, opt) {
    opt = opt || {};
    opt.credentials = "include";
    var override = new URLSearchParams(location.search).get("api") || "";
    return fetch(apiBase() + path, opt).catch(function (e) {
      if (!override && apiBase() !== FALLBACK && e instanceof TypeError) {
        return fetch(FALLBACK + path, opt);
      }
      throw e;
    });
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
    rememberPlan(product === yearly ? "yearly" : "monthly");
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

  function rememberPlan(plan) {
    try { sessionStorage.setItem("bmd-checkout-plan", plan === "yearly" ? "yearly" : "monthly"); } catch (e) {}
  }

  function stripeCheckout(plan) {
    rememberPlan(plan);
    var button = document.getElementById(plan === "yearly" ? "buy-yearly" : "buy-monthly");
    if (button) button.disabled = true;
    fetchApi("/api/checkout", {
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
    manage.hidden = false;
    manage.onclick = function () {
      manage.disabled = true;
      fetchApi("/api/portal", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: "{}"
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (j.url) location.href = j.url;
        else manage.disabled = false;
      }).catch(function () { manage.disabled = false; });
    };
  }

  if ((document.getElementById("buy-monthly") || document.getElementById("buy-yearly")) && window.bmdTrack) {
    window.bmdTrack("premium_view");
  }

  fetchApi("/api/config").then(function (r) { return r.json(); }).then(function (cfg) {
    var payment = (cfg && cfg.payment) || {};
    if (payment.provider === "stripe" && payment.configured) wireStripe();
    else if (payment.provider === "fastspring") wireFastspring();
  }).catch(function () {});

  var status = document.getElementById("thanks-status");
  if (!status) return;
  var params = new URLSearchParams(location.search);
  var session = params.get("session_id") || "";
  var order = params.get("order") || params.get("orderId") || params.get("id") || params.get("reference") || "";

  function purchaseOnce(body) {
    if (!window.bmdTrack) return;
    var id = session || order;
    if (!id || id.indexOf("@") >= 0 || id.indexOf("http") >= 0) return;
    var plan = "";
    try { plan = sessionStorage.getItem("bmd-checkout-plan") || ""; } catch (e) {}
    if (!plan && body && body.plan) plan = String(body.plan);
    var key = "bmd-purchase-" + id;
    try {
      if (sessionStorage.getItem(key)) return;
      sessionStorage.setItem(key, "1");
    } catch (e) {}
    window.bmdTrack("purchase", {
      transaction_id: id,
      value: plan === "yearly" ? 120 : 28,
      currency: "USD"
    });
  }

  function signedIn(body) {
    purchaseOnce(body);
    status.textContent = body.premium
      ? "You're signed in on this browser. Premium is active for " + (body.email || "your email") + "."
      : "You're signed in on this browser.";
    var go = document.getElementById("thanks-account");
    if (go) go.hidden = false;
    showManage();
  }

  if (!session && !order) {
    status.textContent = "Payment was canceled, or this page was opened without a checkout. You can sign in with your email.";
    return;
  }

  var tries = 0;
  function poll() {
    fetchApi("/api/session/claim", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(session ? { session_id: session } : { order: order })
    }).then(function (r) { return r.json().then(function (j) { return { ok: r.ok, body: j }; }); })
      .then(function (res) {
        if (res.ok && res.body.signed_in) { signedIn(res.body); return; }
        if (res.body && res.body.status === "revoked") {
          status.textContent = "This subscription is no longer active.";
          return;
        }
        tries += 1;
        if (tries < 8) {
          status.textContent = "Payment received. Signing you in…";
          setTimeout(poll, 1500);
        } else {
          status.textContent = "Sign-in is not ready yet. Wait a minute and reload this page, or use Sign in with the email from checkout.";
        }
      })
      .catch(function () {
        status.textContent = "The download server could not be reached. Reload this page in a moment.";
      });
  }
  poll();
})();
