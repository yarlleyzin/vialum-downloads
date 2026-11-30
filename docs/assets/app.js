/* Copyright (C) 2026 Yarlley Lucas. All rights reserved. — Vialum website */
(() => {
  "use strict";
  const T = window.VIALUM_I18N || {};
  const REPO = "yarlleyzin/vialum-downloads";
  const RELEASES_PAGE = `https://github.com/${REPO}/releases`;
  const API = `https://api.github.com/repos/${REPO}/releases?per_page=8`;
  const CACHE_KEY = "vialum.releases.v1";
  const CACHE_TTL = 60 * 60 * 1000; // 1 h — well under GitHub's anonymous rate limit
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- navbar ---------- */
  const nav = document.querySelector(".nav");
  const onScroll = () => nav && nav.classList.toggle("scrolled", window.scrollY > 8);
  onScroll(); window.addEventListener("scroll", onScroll, { passive: true });
  const menu = document.querySelector(".menu-btn");
  if (menu) menu.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    menu.setAttribute("aria-expanded", String(open));
  });
  document.querySelectorAll(".nav-links a").forEach(a => a.addEventListener("click", () => { nav.classList.remove("open"); menu && menu.setAttribute("aria-expanded", "false"); }));

  /* ---------- reveal on scroll ---------- */
  const items = document.querySelectorAll(".reveal");
  if (reduced || !("IntersectionObserver" in window)) items.forEach(e => e.classList.add("in"));
  else {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
    items.forEach(e => io.observe(e));
  }

  /* ---------- hero window settles flat as you scroll ---------- */
  const win = document.querySelector(".window");
  if (win && !reduced) {
    const tick = () => {
      const t = Math.min(1, Math.max(0, window.scrollY / 420));
      win.style.setProperty("--tilt", `${8 * (1 - t)}deg`);
      win.style.setProperty("--scale", `${0.97 + 0.03 * t}`);
    };
    tick(); window.addEventListener("scroll", () => requestAnimationFrame(tick), { passive: true });
  }

  /* ---------- spotlight that follows the pointer on cards ---------- */
  if (!reduced && window.matchMedia("(hover: hover)").matches)
    document.querySelectorAll(".card").forEach(c => c.addEventListener("pointermove", e => {
      const r = c.getBoundingClientRect();
      c.style.setProperty("--mx", `${e.clientX - r.left}px`); c.style.setProperty("--my", `${e.clientY - r.top}px`);
    }));

  /* ---------- video: load only when visible ---------- */
  const video = document.querySelector(".video video");
  if (video && "IntersectionObserver" in window) {
    const vo = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      video.querySelectorAll("source[data-src]").forEach(s => { s.src = s.dataset.src; s.removeAttribute("data-src"); });
      video.load(); vo.disconnect();
    }), { rootMargin: "200px" });
    vo.observe(video);
  }

  /* ---------- releases (GitHub API, cached, with fallback) ---------- */
  const fmtSize = b => b >= 1048576 ? `${(b / 1048576).toFixed(1)} MB` : `${Math.max(1, Math.round(b / 1024))} KB`;
  const fmtDate = s => { try { return new Date(s).toLocaleDateString(document.documentElement.lang, { year: "numeric", month: "long", day: "numeric" }); } catch { return s.slice(0, 10); } };
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // Release notes may hold both languages: <!-- lang:en --> … <!-- lang:pt --> …; show the page's language.
  function pickLang(src) {
    const s = src || ""; const want = document.documentElement.lang.toLowerCase().startsWith("pt") ? "pt" : "en";
    const parts = s.split(/<!--\s*lang:(\w+)\s*-->/i);
    if (parts.length < 3) return s;
    for (let i = 1; i < parts.length; i += 2) if (parts[i].toLowerCase() === want) return parts[i + 1];
    return parts[2];
  }

  function md(src) { // tiny, safe Markdown subset for release notes (escaped first)
    const lines = esc(pickLang(src)).split(/\r?\n/); let html = "", list = false;
    const inline = t => t.replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>");
    for (const l of lines) {
      if (/^\s*[-*] /.test(l)) { if (!list) { html += "<ul>"; list = true; } html += `<li>${inline(l.replace(/^\s*[-*] /, ""))}</li>`; continue; }
      if (list) { html += "</ul>"; list = false; }
      if (/^#{1,6} /.test(l)) html += `<h4>${inline(l.replace(/^#{1,6} /, ""))}</h4>`;
      else if (/^\|/.test(l) || /^```/.test(l) || !l.trim()) continue;
      else html += `<p>${inline(l)}</p>`;
    }
    if (list) html += "</ul>";
    return html;
  }

  async function releases() {
    try {
      const c = JSON.parse(localStorage.getItem(CACHE_KEY) || "null");
      // Never serve a cache older than the release this page was built for.
      const baked = (document.documentElement.dataset.latest || "").split(".").map(Number);
      const cached = ((c && c.data && c.data[0] && c.data[0].tag) || "").replace(/^v/, "").split(".").map(Number);
      const stale = baked.some((n, i) => (cached[i] || 0) < n && baked.slice(0, i).every((m, k) => m === (cached[k] || 0)));
      if (c && !stale && Date.now() - c.t < CACHE_TTL) return c.data;
    } catch { /* ignore corrupt cache */ }
    const ctl = new AbortController(); const timer = setTimeout(() => ctl.abort(), 6000);
    try {
      const r = await fetch(API, { headers: { Accept: "application/vnd.github+json" }, signal: ctl.signal });
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      const data = (await r.json()).filter(x => !x.draft).map(x => ({
        tag: x.tag_name, name: x.name, pre: x.prerelease, date: x.published_at, url: x.html_url, body: x.body,
        assets: (x.assets || []).map(a => ({ name: a.name, size: a.size, url: a.browser_download_url }))
      }));
      try { localStorage.setItem(CACHE_KEY, JSON.stringify({ t: Date.now(), data })); } catch { }
      return data;
    } catch {
      try { const c = JSON.parse(localStorage.getItem(CACHE_KEY) || "null"); if (c) return c.data; } catch { }
      return null;
    } finally { clearTimeout(timer); }
  }

  function apply(list) {
    const latest = list && list[0];
    const meta = document.querySelector("[data-release-meta]");
    const setLink = (sel, asset) => document.querySelectorAll(sel).forEach(a => {
      if (asset) { a.href = asset.url; a.setAttribute("download", ""); }
      else a.href = latest ? latest.url : RELEASES_PAGE;
    });
    if (!latest) {
      if (meta) meta.innerHTML = `<a href="${RELEASES_PAGE}">${esc(T.allReleases || "Releases")}</a>`;
      document.querySelectorAll("[data-dl-setup],[data-dl-portable]").forEach(a => a.href = RELEASES_PAGE);
      return;
    }
    const setup = latest.assets.find(a => /^Vialum-Setup-.*\.exe$/i.test(a.name));
    const portable = latest.assets.find(a => /^Vialum\.exe$/i.test(a.name));
    const sums = latest.assets.find(a => /^SHA256SUMS\.txt$/i.test(a.name));
    setLink("[data-dl-setup]", setup); setLink("[data-dl-portable]", portable);
    document.querySelectorAll("[data-dl-sums]").forEach(a => a.href = sums ? sums.url : latest.url);
    const v = latest.tag.replace(/^v/, "");
    document.querySelectorAll("[data-version]").forEach(e => e.textContent = v);
    document.querySelectorAll("[data-setup-name]").forEach(e => e.textContent = setup ? `${setup.name} · ${fmtSize(setup.size)}` : "");
    document.querySelectorAll("[data-portable-name]").forEach(e => e.textContent = portable ? `${portable.name} · ${fmtSize(portable.size)}` : "");
    if (meta) meta.innerHTML = `<b>v${esc(v)}</b>${latest.pre ? ` · ${esc(T.preview || "Preview")}` : ""} · ${esc(fmtDate(latest.date))} · ${esc(T.platform || "Windows 10/11 · 64-bit")}`;
    const cl = document.querySelector("[data-changelog]");
    if (cl) cl.innerHTML = list.slice(0, 5).map(r => `
      <article class="release">
        <header><h3>${esc(r.name || r.tag)}</h3><time datetime="${esc(r.date)}">${esc(fmtDate(r.date))}</time>${r.pre ? `<span class="pre">${esc(T.preview || "Preview")}</span>` : ""}</header>
        <div class="body">${md(r.body)}</div>
        <p><a class="btn btn-ghost btn-sm" href="${esc(r.url)}">${esc(T.viewRelease || "View release")} →</a></p>
      </article>`).join("");
  }

  releases().then(apply);
})();
