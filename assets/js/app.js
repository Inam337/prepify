/* Prepify shared: auth (browser-only), header/footer, helpers.
 * NOTE: static site, so accounts live in this browser's localStorage.
 * It gates the pages for students but is NOT real server security. */
(function () {
  var USERS = "prepify_users", SESSION = "prepify_session";
  // ---- loading: skeleton.js paints a page-shaped skeleton + top bar at once; here we add html.ready when the page is usable ----
  var de = document.documentElement, t0 = Date.now(), done = false;
  function finish() {
    if (done) return; done = true;
    setTimeout(function () {
      de.classList.add("ready");
      setTimeout(function () { ["skel", "splash"].forEach(function (id) { var k = document.getElementById(id); if (k && k.parentNode) k.parentNode.removeChild(k); }); }, 900);
    }, Math.max(0, (document.getElementById("splash") ? 1400 : 450) - (Date.now() - t0))); // splash (first visit) at least 1.4 s, skeleton at least 450 ms, so neither flashes
  }
  // ready on window load, or 1.5 s after the DOM is ready if a slow resource (e.g. the Tailwind CDN) is still loading
  if (document.readyState === "complete") finish(); else {
    window.addEventListener("load", finish);
    document.addEventListener("DOMContentLoaded", function () { setTimeout(finish, 1500); });
  }
  window.addEventListener("pageshow", function (e) { if (e.persisted) { de.classList.add("ready"); ["skel", "splash"].forEach(function (id) { var k = document.getElementById(id); if (k && k.parentNode) k.parentNode.removeChild(k); }); } });
  document.addEventListener("click", function (e) { // leaving for another page: restart only the slim top bar (the next page paints its own skeleton)
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank" || a.hasAttribute("download")) return;
    if (a.origin !== location.origin || (a.pathname === location.pathname && a.search === location.search)) return;
    de.classList.remove("ready");
    setTimeout(function () { de.classList.add("ready"); }, 8000);
  });
  var ROOT = (document.currentScript && document.currentScript.getAttribute("data-root")) || "./";

  function load(k, d) { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }
  function save(k, v) { localStorage.setItem(k, JSON.stringify(v)); }
  function sha(str) { // SHA-256 (pure JS), salted
    str = "prepify:" + str;
    var m = unescape(encodeURIComponent(str)), K = [], H = [1779033703, 3144134277, 1013904242, 2773480762, 1359893119, 2600822924, 528734635, 1541459225], i, j, p = 2;
    for (i = 0; K.length < 64; p++) { for (j = 2; j * j <= p; j++) if (p % j == 0) break; if (j * j > p) K.push((Math.pow(p, 1 / 3) % 1) * 4294967296 | 0); }
    var b = [], l = m.length * 8; for (i = 0; i < m.length; i++) b[i >> 2] |= m.charCodeAt(i) << (24 - (i % 4) * 8);
    b[l >> 5] |= 128 << (24 - l % 32); var nb = (((l + 64) >> 9) << 4) + 16; for (i = 0; i < nb; i++) b[i] = b[i] | 0; b[nb - 1] = l;
    for (i = 0; i < b.length; i += 16) {
      var w = b.slice(i, i + 16), a = H.slice(0);
      for (j = 16; j < 64; j++) { var x = w[j - 15], y = w[j - 2]; w[j] = (w[j - 16] + (((x >>> 7) | (x << 25)) ^ ((x >>> 18) | (x << 14)) ^ (x >>> 3)) + w[j - 7] + (((y >>> 17) | (y << 15)) ^ ((y >>> 19) | (y << 13)) ^ (y >>> 10))) | 0; }
      for (j = 0; j < 64; j++) {
        var e = a[4], t1 = (a[7] + (((e >>> 6) | (e << 26)) ^ ((e >>> 11) | (e << 21)) ^ ((e >>> 25) | (e << 7))) + ((e & a[5]) ^ (~e & a[6])) + K[j] + (w[j] || 0)) | 0;
        var q = a[0], t2 = ((((q >>> 2) | (q << 30)) ^ ((q >>> 13) | (q << 19)) ^ ((q >>> 22) | (q << 10))) + ((q & a[1]) ^ (q & a[2]) ^ (a[1] & a[2]))) | 0;
        a = [(t1 + t2) | 0, a[0], a[1], a[2], (a[3] + t1) | 0, a[4], a[5], a[6]];
      }
      for (j = 0; j < 8; j++) H[j] = (H[j] + a[j]) | 0;
    }
    return H.map(function (v) { return ("00000000" + (v >>> 0).toString(16)).slice(-8); }).join("");
  }

  var Auth = {
    user: function () { return load(SESSION, null); },
    register: function (u) {
      var users = load(USERS, {});
      var key = u.email.trim().toLowerCase();
      if (users[key]) return "An account with this email already exists. Please log in.";
      var cfg = window.PREPIFY_CONFIG;
      if (cfg && ((cfg.admin && cfg.admin.email.toLowerCase() === key) || (cfg.students || []).some(function (x) { return x.email.toLowerCase() === key; }))) return "This email is reserved. Please use a different email.";
      users[key] = { name: u.name.trim(), email: key, school: u.school.trim(), klass: u.klass, pass: sha(u.pass) };
      save(USERS, users);
      save(SESSION, { name: u.name.trim(), email: key, school: u.school.trim(), klass: u.klass, role: "student" });
      return null;
    },
    login: function (email, pass) {
      var key = email.trim().toLowerCase(), cfg = window.PREPIFY_CONFIG;
      if (cfg && cfg.admin && cfg.admin.email.toLowerCase() === key) {
        if (sha(pass) !== cfg.admin.hash) return "Wrong email or password.";
        save(SESSION, { name: cfg.admin.name, email: key, school: "Prepify", klass: "all", role: "admin" });
        return null;
      }
      var builtin = ((cfg && cfg.students) || []).filter(function (x) { return x.email.toLowerCase() === key; })[0];
      if (builtin) {
        if (sha(pass) !== builtin.hash) return "Wrong email or password.";
        save(SESSION, { name: builtin.name, email: key, school: builtin.school, klass: builtin.klass, role: "student" });
        return null;
      }
      var users = load(USERS, {}), u = users[key];
      if (!u || u.pass !== sha(pass)) return "Wrong email or password.";
      save(SESSION, { name: u.name, email: u.email, school: u.school, klass: u.klass, role: "student" });
      return null;
    },
    isAdmin: function () { var u = this.user(); return !!u && u.role === "admin"; },
    logout: function () { localStorage.removeItem(SESSION); }
  };

  var Progress = {
    key: function () { var u = Auth.user(); return "prepify_done_" + (u ? u.email : "guest"); },
    all: function () { return load(this.key(), {}); },
    toggle: function (id) { var a = this.all(); a[id] = !a[id]; if (!a[id]) delete a[id]; save(this.key(), a); return !!a[id]; }
  };

  function nextParam() {
    var m = location.search.match(/[?&]next=([^&]+)/);
    return m ? decodeURIComponent(m[1]) : null;
  }

  function require(role) {
    if (Auth.user() && role === "admin" && !Auth.isAdmin()) { location.replace(ROOT + "tests/"); return false; }
    if (!Auth.user() && role === "admin") { location.replace(ROOT + "admin/login/"); return false; }
    if (!Auth.user()) {
      var here = location.pathname.replace(/\/index\.html$/, "/");
      location.replace(ROOT + "login/?next=" + encodeURIComponent(here));
      return false;
    }
    return true;
  }

  function header(active) {
    var u = Auth.user();
    var admin = Auth.isAdmin();
    var links = [["home", "", "Home"], (admin ? ["tests", "tests/", "All Tests"] : ["student", "student/", "My Page"]), ["books", "books/", "Books"]];
    if (admin) links.push(["admin", "admin/", "Admin"]);
    if (!u) links = [["home", "", "Home"]];
    var nav = links.map(function (l) {
      return '<a href="' + ROOT + l[1] + '"' + (active === l[0] ? ' class="active"' : "") + ">" + l[2] + "</a>";
    }).join("");
    var profile = "";
    if (u) {
      var nm = u.name || u.email || "User", ini = nm.trim().split(/\s+/).map(function (w) { return w[0]; }).slice(0, 2).join("").toUpperCase() || "U";
      profile = '<div class="profile" id="profile"><button class="profile-btn" id="pbtn" type="button" aria-haspopup="true" aria-expanded="false">' +
        '<span class="avatar" aria-hidden="true">' + esc(ini) + '</span><span class="p-name">' + esc(nm.split(" ")[0]) + '</span><span class="p-caret" aria-hidden="true"><svg class="fi" viewBox="0 0 20 20" width="20" height="20" fill="currentColor" aria-hidden="true" focusable="false"><path d="M15.8537 7.64582C16.0493 7.84073 16.0499 8.15731 15.855 8.35292L10.39 13.8374C10.1751 14.0531 9.82574 14.0531 9.6108 13.8374L4.14582 8.35292C3.9509 8.15731 3.95147 7.84073 4.14708 7.64582C4.34269 7.4509 4.65927 7.45147 4.85418 7.64708L10.0004 12.8117L15.1466 7.64708C15.3415 7.45147 15.6581 7.4509 15.8537 7.64582Z"/></svg></span></button>' +
        '<div class="profile-menu" id="pmenu" role="menu"><div class="pm-head"><span class="avatar lg" aria-hidden="true">' + esc(ini) + '</span><div><b>' + esc(nm) + '</b>' +
        '<small>' + esc(u.email || "") + '</small><span class="tag ' + (admin ? "gold" : "") + '">' + (admin ? "Admin" : esc(u.klass ? "Class " + u.klass : "Student")) + '</span></div></div>' +
        (u.school ? '<div class="pm-row">🏫 ' + esc(u.school) + '</div>' : "") +
        '<a href="#" id="logout" class="pm-out" role="menuitem">Log out</a></div></div>';
    } else nav += '<a href="' + ROOT + 'login/" class="btn btn-primary btn-sm">Log in</a>';
    var h = document.getElementById("site-header");
    if (!h) return;
    h.className = "site-header";
    h.innerHTML = '<div class="container"><a class="brand" href="' + ROOT + '"><img src="' + ROOT + 'assets/img/logo-full-brown.png" alt="Prepify"></a>' +
      '<div class="hdr-right">' + profile + '<button class="menu-toggle" aria-label="Menu" aria-expanded="false" id="mt">☰</button></div><nav class="nav" id="nav">' + nav + "</nav></div>";
    var mt = document.getElementById("mt");
    mt.onclick = function () { var o = document.getElementById("nav").classList.toggle("open"); mt.setAttribute("aria-expanded", o); };
    var pb = document.getElementById("pbtn"), pm = document.getElementById("pmenu");
    if (pb) {
      var shut = function () { pm.classList.remove("open"); pb.setAttribute("aria-expanded", "false"); };
      pb.onclick = function (e) { e.stopPropagation(); var o = pm.classList.toggle("open"); pb.setAttribute("aria-expanded", o); };
      document.addEventListener("click", function (e) { if (!pm.contains(e.target)) shut(); });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape") { shut(); pb.focus(); } });
    }
    var lo = document.getElementById("logout");
    if (lo) lo.onclick = function (e) { e.preventDefault(); Auth.logout(); location.href = ROOT; };
  }

  // Visitor counter: one count per browser session via the free Abacus counter API (no cookies, no personal data sent).
  function visitCount() {
    var box = document.getElementById("ft-visits"), out = document.getElementById("ft-vcount");
    if (!box || !window.fetch) return;
    var base = "https://abacus.jasoncameron.dev/", key = "prepify-ai-exams/visits", seen = false;
    try { seen = sessionStorage.getItem("prepify_counted") === "1"; } catch (e) {}
    function show(j) { if (j && typeof j.value === "number") { out.textContent = j.value.toLocaleString("en-US"); box.hidden = false; } }
    function hit() { return fetch(base + "hit/" + key).then(function (r) { return r.json(); }).then(function (j) { try { sessionStorage.setItem("prepify_counted", "1"); } catch (e) {} show(j); }); }
    (seen ? fetch(base + "get/" + key).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(show).catch(hit) : hit()).catch(function () {});
  }

  function footer() {
    var f = document.getElementById("site-footer");
    if (!f) return;
    var u = Auth.user(), admin = Auth.isAdmin();
    f.className = "site-footer";
    var my = admin ? ["admin/", "Admin dashboard"] : u ? ["student/", "My page"] : ["login/", "Student login"];
    f.innerHTML =
      '<div class="ft-wave"></div>' +
      '<div class="container ft-grid">' +
        '<div class="ft-brand"><span class="ft-logo"><img src="' + ROOT + 'assets/img/logo-full-light.png" alt="Prepify"></span>' +
          '<p>Chapter-wise MCQ tests, printable board-style papers and books for 9th and 10th class.</p>' +
          '<div class="ft-badges"><span>9th Class</span><span>10th Class</span><span>BISE Rawalpindi pattern</span></div></div>' +
        '<div><h4>Explore</h4><a href="' + ROOT + '">Home</a><a href="' + ROOT + 'about/">About us</a><a href="' + ROOT + 'contact/">Contact us</a><a href="' + ROOT + my[0] + '">' + my[1] + '</a>' + (u ? '<a href="' + ROOT + 'books/">Books</a>' : "") + (u ? "" : '<a href="' + ROOT + 'login/#signup">Create account</a>') + '</div>' +
        '<div><h4>Subjects</h4><a href="' + ROOT + (u ? (admin ? "tests/" : "student/") : "login/") + '">Physics · 9th</a><span class="soon">Chemistry · soon</span><span class="soon">Biology · soon</span><span class="soon">Mathematics · soon</span></div>' +
        '<div class="ft-cta"><h4>Learn · Practice · Excel</h4><p>Pick your chapter, take the test and check your paper.</p><a class="btn btn-gold btn-sm" href="' + ROOT + my[0] + '">' + (u ? "Go to " + my[1].toLowerCase() : "Get started") + '</a></div>' +
      '</div>' +
      '<div class="ft-bottom"><div class="container"><span>© ' + new Date().getFullYear() + ' <b>Prepify</b>. All rights reserved.</span>' +
        '<span class="ft-note">Practice material prepared on the BISE Rawalpindi paper pattern. Not an official board publication; not affiliated with any examination board.</span>' +
        '<span class="ft-legal"><a href="' + ROOT + 'about/">About</a><a href="' + ROOT + 'contact/">Contact</a><a href="' + ROOT + 'privacy/">Privacy</a><a href="' + ROOT + 'terms/">Terms</a></span>' +
        '<span class="ft-visits" id="ft-visits" hidden>👁 Visitors: <b id="ft-vcount">–</b></span>' +
        '<a href="#" class="ft-top" id="ft-top" aria-label="Back to top">↑ Top</a></div></div>';
    visitCount();
    var tp = document.getElementById("ft-top");
    if (tp) tp.onclick = function (e) { e.preventDefault(); window.scrollTo({ top: 0, behavior: "smooth" }); };
  }

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }

  // ---- theme motion: scroll-reveal + header shadow ----
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var io = (!reduce && "IntersectionObserver" in window) ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: 0.08, rootMargin: "0px 0px -6% 0px" }) : null;
  function reveal() {
    var list = document.querySelectorAll(".card:not(.rv), .class-head:not(.rv), .section > .container > h2:not(.rv), .chap:not(.rv), .table-wrap:not(.rv), .page-head .container:not(.rv)");
    [].forEach.call(list, function (el, i) {
      el.classList.add("rv");
      el.style.setProperty("--d", (Math.min(i % 6, 5) * 70) + "ms");
      if (io) io.observe(el); else el.classList.add("in");
    });
  }
  document.addEventListener("DOMContentLoaded", reveal);
  window.addEventListener("load", reveal);
  if ("MutationObserver" in window) {
    var t = null;
    new MutationObserver(function () { clearTimeout(t); t = setTimeout(reveal, 60); }).observe(document.documentElement, { childList: true, subtree: true });
  }
  window.addEventListener("scroll", function () {
    var h = document.getElementById("site-header");
    if (h) h.classList.toggle("scrolled", window.scrollY > 8);
  }, { passive: true });

  window.App = { reveal: reveal, Auth: Auth, Progress: Progress, require: require, header: header, footer: footer, esc: esc, next: nextParam, root: ROOT };
})();
