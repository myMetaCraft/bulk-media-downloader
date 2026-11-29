/* Header, sign-in, and account. The session cookie is httpOnly, so this file
   never reads a token. */
(function () {
  var DEFAULT_API = "https://bulk-media-downloader-production.up.railway.app";

  function apiBase() {
    var params = new URLSearchParams(location.search);
    return String(params.get("api") || window.BMD_API || DEFAULT_API).replace(/\/$/, "");
  }

  function api(path, opt) {
    opt = opt || {};
    opt.credentials = "include";
    return fetch(apiBase() + path, opt).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, body: j }; });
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
    var plan = body.premium ? (body.plan === "yearly" ? "Premium yearly" : body.plan === "monthly" ? "Premium monthly" : "Premium") : "Free";
    document.getElementById("account-plan").textContent = "Plan: " + plan;
    var renew = document.getElementById("account-renew");
    if (body.premium && body.renews_at) renew.textContent = "Renews: " + body.renews_at.slice(0, 10);
    else if (!body.premium) renew.textContent = "No active subscription.";
    else renew.textContent = "";
    var usage = document.getElementById("account-usage");
    var notice = document.getElementById("account-notice");
    if (usage && body.premium) {
      var used = Number(body.links_this_month || 0);
      var limit = Number(body.monthly_link_limit || 0);
      usage.textContent = used.toLocaleString("en-US") + " / " + limit.toLocaleString("en-US") + " links this month";
    }
    if (notice && body.fair_use_reached) {
      notice.hidden = false;
      notice.textContent = "You have used this month's " + Number(body.monthly_link_limit || 0).toLocaleString("en-US") + " Premium links. Downloads continue with free limits and the usual ads until the month resets (UTC).";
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
