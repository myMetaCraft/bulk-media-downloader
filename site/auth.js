/* Header, sign-in, and account. The session cookie is httpOnly, so this file
   never reads a token. */
(function () {
  var PRIMARY = "https://api.bulkmediadownloader.com";
  var FALLBACK = "https://bulk-media-downloader-production.up.railway.app";
  var base = "";
  var canFallback = true;

  function apiBase() {
    if (base) return base;
    var params = new URLSearchParams(location.search);
    var override = params.get("api") || "";
    canFallback = !override;
    base = String(override || window.BMD_API || PRIMARY).replace(/\/$/, "");
    return base;
  }

  function read(r) {
    return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, body: j }; });
  }

  function api(path, opt) {
    opt = opt || {};
    opt.credentials = "include";
    return fetch(apiBase() + path, opt).then(read).catch(function (e) {
      if (canFallback && apiBase() !== FALLBACK && e instanceof TypeError) {
        base = FALLBACK;
        canFallback = false;
        return fetch(apiBase() + path, opt).then(read);
      }
      throw e;
    });
  }

  api("/api/account").then(function (res) {
    var link = document.getElementById("nav-account");
    if (link && res.ok && res.body.signed_in) {
      link.textContent = "Account";
      link.setAttribute("href", "/account/");
    }
  }).catch(function () {});

  var form = document.getElementById("login-form");
  var sent = document.getElementById("login-sent");
  var note = document.getElementById("login-note");
  var params = new URLSearchParams(location.search);
  var token = params.get("token") || "";
  if (token && form) {
    form.hidden = true;
    if (note) note.textContent = "Signing you in…";
    api("/api/login/verify", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ token: token })
    }).then(function (res) {
      if (res.ok && res.body.ok) location.href = "/account/";
      else if (note) note.textContent = (res.body && res.body.error) || "This sign-in link is invalid or has expired.";
    }).catch(function () {
      if (note) note.textContent = "The download server could not be reached.";
    });
  }
  if (form) {
    form.onsubmit = function (e) {
      e.preventDefault();
      var email = document.getElementById("email").value.trim();
      api("/api/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email })
      }).then(function (res) {
        if (res.body && res.body.error && note) { note.textContent = res.body.error; return; }
        form.hidden = true;
        if (sent) sent.hidden = false;
      }).catch(function () {
        if (note) note.textContent = "The download server could not be reached.";
      });
    };
  }

  var card = document.getElementById("account-card");
  if (!card) return;
  var status = document.getElementById("account-status");
  api("/api/account").then(function (res) {
    var body = res.body || {};
    if (!body.signed_in) { location.href = "/login/"; return; }
    status.hidden = true;
    card.hidden = false;
    document.getElementById("account-email").textContent = body.email || "";
    var planName = body.premium ? (body.plan === "yearly" ? "Premium yearly" : body.plan === "monthly" ? "Premium monthly" : "Premium") : "Free";
    var price = body.plan === "yearly" ? "$120/year" : body.plan === "monthly" ? "$28/month" : "";
    document.getElementById("account-plan").textContent = "Plan: " + planName + (price ? " (" + price + ")" : "");
    var renew = document.getElementById("account-renew");
    if (body.premium && body.renews_at) renew.textContent = "Renews: " + body.renews_at.slice(0, 10);
    else if (!body.premium) renew.textContent = "No active subscription.";
    else renew.textContent = "";
    var usage = document.getElementById("account-usage");
    var notice = document.getElementById("account-notice");
    if (usage && body.premium) {
      var used = Number(body.links_this_month || 0);
      var remaining = body.links_remaining != null ? Number(body.links_remaining) : Math.max(0, Number(body.monthly_link_limit || 0) - used);
      var limit = Number(body.monthly_link_limit || 0);
      usage.textContent = used.toLocaleString("en-US") + " used, " + remaining.toLocaleString("en-US") + " remaining of " + limit.toLocaleString("en-US");
    }
    if (notice && body.fair_use_reached) {
      notice.hidden = false;
      notice.textContent = "After this limit you can download further, but with 100% ads.";
    }
    var manage = document.getElementById("manage-sub");
    if (manage) {
      manage.hidden = !body.customer_id;
      manage.onclick = function () {
        manage.disabled = true;
        api("/api/portal", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" })
          .then(function (res) {
            if (res.body && res.body.url) location.href = res.body.url;
            else manage.disabled = false;
          }).catch(function () { manage.disabled = false; });
      };
    }
    document.getElementById("sign-out").onclick = function () {
      api("/api/logout", { method: "POST" }).then(function () { location.href = "/"; });
    };
  }).catch(function () {
    status.textContent = "The download server could not be reached.";
  });
})();
