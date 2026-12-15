/* Prepify skeleton loader. Include as the FIRST script right after <body>.
 * Writes a page-shaped skeleton (home, list, form or document layout) plus a top progress bar.
 * On the first page of a browser session it also shows a black full-screen splash (#splash).
 * assets/js/app.js adds html.ready when the page is ready, which fades the skeleton out and removes it. */
(function () {
  var s = document.currentScript, src = (s && s.src) || "";
  var root = src ? src.replace(/assets\/js\/skeleton\.js.*$/, "") : "./";
  var path = location.pathname.replace(/index\.html$/, "").replace(/\/+$/, "");
  var segs = path.split("/").filter(Boolean), last = segs[segs.length - 1] || "", prev = segs[segs.length - 2] || "";
  var kind = "home";
  if (last === "login") kind = "form";
  else if (last === "tests" || last === "books" || last === "student" || last === "admin") kind = "list";
  else if (last === "about" || last === "contact" || last === "privacy" || last === "terms") kind = "doc";
  else if (prev === "admin" && last === "login") kind = "form";

  function b(w, h, cls, st) { return '<i class="sk ' + (cls || "") + '" style="width:' + w + ";height:" + h + "px;" + (st || "") + '"></i>'; }
  function card() {
    return '<div class="sk-card">' + '<div style="display:flex;gap:12px;align-items:center">' + b("40px", 40, "r") + b("55%", 18) + "</div>" +
      b("100%", 14) + b("88%", 14) + '<div style="display:flex;gap:10px;margin-top:16px">' + b("50%", 44) + b("50%", 44) + "</div></div>";
  }
  function cards(n) { var h = ""; for (var i = 0; i < n; i++) h += card(); return h; }

  var head = '<div class="sk-hd"><div class="container">' + '<img src="' + root + 'assets/img/logo-full-brown.png" alt="" style="height:44px;mix-blend-mode:multiply">' +
    '<span class="sk-nav">' + b("78px", 34, "r") + b("78px", 34, "r") + b("78px", 34, "r") + b("78px", 34, "r") + "</span></div></div>";
  var body = "";
  if (kind === "home") {
    body = '<div class="sk-hero"><div class="container"><div>' + b("150px", 26, "r") + b("86%", 46) + b("64%", 46) + b("92%", 14, "", "margin-top:22px") + b("70%", 14) +
      '<div class="sk-row">' + b("150px", 48, "r") + b("130px", 48, "r") + '</div></div><div class="sk-art">' + b("100%", 300, "", "border-radius:28px") + "</div></div></div>" +
      '<div class="sk-sec"><div class="container">' + b("240px", 28) + '<div class="sk-g">' + cards(3) + "</div></div></div>";
  } else if (kind === "list") {
    body = '<div class="sk-ph"><div class="container">' + b("min(280px,70%)", 32, "d") + b("min(440px,90%)", 14, "d") + "</div></div>" +
      '<div class="sk-sec"><div class="container">' + (last === "tests" || last === "books" ? b("100%", 78, "", "border-radius:22px;margin-bottom:24px") : "") +
      b("200px", 24) + '<div class="sk-g">' + cards(6) + "</div></div></div>";
  } else if (kind === "form") {
    body = '<div class="sk-form">' + b("56px", 56, "r", "margin:0 auto 6px") + b("60%", 26, "", "margin-left:auto;margin-right:auto") + b("100%", 48) + b("100%", 48) + b("100%", 50, "r", "margin-top:22px") + "</div>";
  } else {
    body = '<div class="sk-ph"><div class="container">' + b("min(260px,70%)", 32, "d") + b("min(420px,90%)", 14, "d") + "</div></div>" +
      '<div class="sk-doc">' + b("34%", 24) + b("100%", 14) + b("96%", 14) + b("90%", 14) + b("30%", 24, "", "margin-top:30px") + b("100%", 14) + b("84%", 14) + b("92%", 14) + b("98%", 14) + "</div>";
  }
  // first visit of the session: black full-screen splash on top of the skeleton; later pages show only the skeleton
  var first = false;
  try { first = !sessionStorage.getItem("prepify_splash"); sessionStorage.setItem("prepify_splash", "1"); } catch (e) {}
  var splash = first ? '<div id="splash" aria-hidden="true"><img src="' + root + 'assets/img/logo-full-light.png" alt=""><span class="sp-ring"></span><span class="sp-tag">Prepare Smarter. Perform Better.</span></div>' : "";
  document.write('<div id="topbar"></div><div id="skel" aria-hidden="true">' + head + body + "</div>" + splash);
})();
