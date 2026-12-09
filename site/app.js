// Scam Radar TH: reads data/dashboard.json (written by src/build.py) and draws the page.
"use strict";

const T = {
  th: {
    brand: "เรดาร์มิจฉาชีพ",
    updated: "อัปเดต",
    sample: "ข้อมูลตัวอย่างสำหรับทดสอบหน้าเว็บ ไม่ใช่ข่าวจริง",
    eyebrow: "กลโกงที่มีข่าวมากที่สุด 7 วันนี้",
    heroLbl: "ข่าวใน 7 วัน",
    vsLast: "จากสัปดาห์ก่อน",
    newThisWeek: "ใหม่",
    noNews: "ยังไม่มีข่าวกลโกงใน 7 วันล่าสุด",
    flags: "สัญญาณอันตราย",
    todo: "ทำอย่างไรดี",
    hotlineTitle: "โดนหลอกโอนเงินไปแล้ว?",
    hotlineBody: "โทรศูนย์ AOC 1441 ทันที (24 ชม.) เพื่อขอระงับบัญชีคนร้าย เก็บสลิป แชต และเลขบัญชีไว้เป็นหลักฐาน",
    compareTitle: "กลโกงแต่ละประเภท",
    compareNote: "จำนวนข่าวที่พูดถึงกลโกงแต่ละแบบ ไม่ใช่จำนวนคดี กดแถวเพื่อดูข่าวของประเภทนั้น",
    colType: "ประเภท", col7: "ข่าว 7 วันนี้ (ขีดเทา = สัปดาห์ก่อน)", colChange: "เปลี่ยนแปลง", col30: "30 วัน",
    legendNow: "7 วันล่าสุด", legendPrev: "7 วันก่อนหน้า",
    warningsTitle: "คำเตือนที่ตรวจแล้ว",
    warningsNote: "สรุปโดย AI และผ่านการตรวจโดยคนก่อนเผยแพร่ทุกชิ้น",
    noWarnings: "ยังไม่มีคำเตือนที่ผ่านการตรวจ",
    draft: "ร่าง",
    share: "แชร์", copied: "คัดลอกแล้ว",
    sources: "ที่มา",
    newsTitle: "ข่าวกลโกงล่าสุด",
    newsNote: "ลิงก์ไปยังสำนักข่าวต้นทาง ผ่าน Google News",
    all: "ทั้งหมด",
    more: "ดูเพิ่ม",
    noItems: "ไม่มีข่าวในหมวดนี้",
    trendsTitle: "คนไทยกำลังค้นหา",
    trendsNote: "คำค้นยอดนิยมบน Google ประเทศไทยที่เกี่ยวกับกลโกง (14 วัน)",
    noTrends: "ช่วงนี้ไม่มีคำค้นยอดนิยมที่เกี่ยวกับกลโกง",
    factTitle: "รู้ไหม",
    factBody: "ในข้อมูลจำลองธุรกรรมมือถือ 6.36 ล้านรายการ การโอนที่เป็นการโกง 97.7% โอนเงินออกจนหมดบัญชี ถ้าเห็นยอดเงินถูกโอนออกหมดแบบไม่รู้ตัว ให้โทรธนาคารและ 1441 ทันที",
    factNote: "ข้อมูลจำลอง (PaySim) ไม่ใช่สถิติไทย ดูการวิเคราะห์:",
    methodTitle: "ข้อมูลมาจากไหน",
    methodBody: "ทุกเช้าระบบค้นข่าวจาก Google News ด้วยคำค้นของกลโกง 10 ประเภท และดึงคำค้นยอดนิยมจาก Google Trends ประเทศไทย แล้วจัดประเภทจากคำในหัวข่าว ข่าวที่เป็นการเมืองไทยถูกตัดออก ตัวเลขคือจำนวนข่าว ไม่ใช่จำนวนคดีหรือความเสียหาย",
    disclaimer: "เว็บนี้ให้ข้อมูลเพื่อเตือนภัย ไม่ใช่คำแนะนำทางกฎหมายหรือการเงิน หากถูกหลอก ติดต่อ 1441 หรือแจ้งความที่ thaipoliceonline.go.th",
    tipNews: (n, d) => `${d}: ${n} ข่าว`,
  },
  en: {
    brand: "Scam Radar TH",
    updated: "Updated",
    sample: "Sample data for testing the page. Not real news.",
    eyebrow: "Most reported scam in the last 7 days",
    heroLbl: "news stories in 7 days",
    vsLast: "vs last week",
    newThisWeek: "new",
    noNews: "No scam news in the last 7 days yet",
    flags: "Warning signs",
    todo: "What to do",
    hotlineTitle: "Already sent money to a scammer?",
    hotlineBody: "Call the AOC hotline 1441 now (24 h) to ask for the scammer's account to be suspended. Keep slips, chats and account numbers as evidence.",
    compareTitle: "Scams by type",
    compareNote: "Number of news stories about each kind of scam, not number of cases. Tap a row to see its stories.",
    colType: "Type", col7: "Stories, last 7 days (grey tick = week before)", colChange: "Change", col30: "30 days",
    legendNow: "Last 7 days", legendPrev: "Previous 7 days",
    warningsTitle: "Reviewed warnings",
    warningsNote: "Summarised by AI and checked by a person before publishing.",
    noWarnings: "No reviewed warnings yet",
    draft: "draft",
    share: "Share", copied: "Copied",
    sources: "Sources",
    newsTitle: "Latest scam news",
    newsNote: "Links go to the original Thai news outlet via Google News. Headlines are in Thai.",
    all: "All",
    more: "Show more",
    noItems: "No stories of this type",
    trendsTitle: "What Thailand is searching",
    trendsNote: "Top Google searches in Thailand that relate to scams (14 days)",
    noTrends: "No scam-related top searches right now",
    factTitle: "Did you know",
    factBody: "In a simulated set of 6.36 million mobile-money transactions, 97.7% of fraudulent transfers emptied the account. If your balance suddenly drains, call your bank and 1441 at once.",
    factNote: "Simulated data (PaySim), not Thai statistics. Analysis:",
    methodTitle: "Where the data comes from",
    methodBody: "Every morning the tracker searches Google News for 10 kinds of scam and reads Google Trends' top searches for Thailand, then sorts headlines by the words they use. Thai politics is left out. Numbers count news stories, not cases or losses.",
    disclaimer: "This site is a warning service, not legal or financial advice. If you were scammed, call 1441 or report at thaipoliceonline.go.th.",
    tipNews: (n, d) => `${d}: ${n} stories`,
  },
};

const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const safeUrl = (u) => (/^https?:\/\//i.test(u || "") ? u : "#");

let lang = localStorage.getItem("lang") || ((navigator.language || "th").startsWith("en") ? "en" : "th");
let data = null;
let filter = "all";
let shown = 15;

function fmtDate(iso, opts) {
  const d = new Date(iso.length === 10 ? iso + "T00:00:00+07:00" : iso);
  return d.toLocaleDateString(lang === "th" ? "th-TH" : "en-GB", { timeZone: "Asia/Bangkok", ...opts });
}

function deltaHtml(now, prev, t) {
  if (!prev && !now) return `<span class="delta">0</span>`;
  if (!prev) return `<span class="delta up">${t.newThisWeek}</span>`;
  const pct = Math.round(((now - prev) / prev) * 100);
  const arrow = pct > 0 ? "▲" : pct < 0 ? "▼" : "■";
  return `<span class="delta${pct > 0 ? " up" : ""}">${arrow} ${Math.abs(pct)}%</span>`;
}

function label(id) {
  const ty = data.types.find((x) => x.id === id);
  return ty ? ty[lang].label : id;
}

function renderStatic(t) {
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-t]").forEach((el) => { el.textContent = t[el.dataset.t]; });
  document.querySelectorAll(".lang button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
  document.title = lang === "th" ? "เรดาร์มิจฉาชีพ · Scam Radar TH" : "Scam Radar TH · เรดาร์มิจฉาชีพ";
}

function renderHero(t) {
  const top = data.types.find((x) => x.id !== "other" && x.last7 > 0);
  if (!top) { $("#hero").innerHTML = `<div><p class="eyebrow">${t.eyebrow}</p><h1>${t.noNews}</h1></div>`; return; }
  const L = top[lang];
  $("#hero").innerHTML = `
    <div>
      <p class="eyebrow">${t.eyebrow}</p>
      <h1>${esc(L.label)}</h1>
      <div class="hero-stat"><span class="n">${top.last7}</span><span class="lbl">${t.heroLbl}</span>
        ${deltaHtml(top.last7, top.prev7, t)}<span class="lbl">${top.prev7 ? t.vsLast : ""}</span></div>
    </div>
    <div class="hero-lists">
      <div class="panel flags"><h3>${t.flags}</h3><ul>${L.flags.map((f) => `<li>${esc(f)}</li>`).join("")}</ul></div>
      <div class="panel do"><h3>${t.todo}</h3><ul>${L.do.map((f) => `<li>${esc(f)}</li>`).join("")}</ul></div>
    </div>`;
}

function spark(daily, dates) {
  const w = 140, h = 32, max = Math.max(1, ...daily), step = w / (daily.length - 1);
  const pts = daily.map((v, i) => [i * step, h - 2 - (v / max) * (h - 6)]);
  const line = pts.map((p, i) => (i ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1)).join("");
  const hits = daily.map((v, i) => `<rect class="hit" x="${(i * step - step / 2).toFixed(1)}" y="0" width="${step.toFixed(1)}" height="${h}" data-v="${v}" data-d="${dates[i]}"></rect>`).join("");
  return `<svg class="spark" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none" aria-hidden="true">
    <path class="area" d="${line}L${w} ${h}L0 ${h}Z"></path><path d="${line}"></path>${hits}</svg>`;
}

function renderTypes(t) {
  const max = Math.max(1, ...data.types.map((x) => Math.max(x.last7, x.prev7)));
  $("#types").innerHTML = data.types.map((x) => `
    <li tabindex="0" data-id="${x.id}" aria-current="${filter === x.id}"
        aria-label="${esc(x[lang].label)}: ${x.last7}">
      <span class="name">${esc(x[lang].label)}</span>
      <span class="bar-cell"><span class="bar-track">
        ${x.last7 ? `<span class="bar" style="width:${(x.last7 / max) * 100}%"></span>` : ""}
        ${x.prev7 ? `<span class="bar-prev" style="left:${(x.prev7 / max) * 100}%"></span>` : ""}</span>
        <span class="count">${x.last7}</span></span>
      ${deltaHtml(x.last7, x.prev7, t)}
      ${spark(x.daily, data.dates)}
    </li>`).join("") +
    `<li class="legend" aria-hidden="true" style="cursor:default;border:0"><span><i class="k-now"></i>${t.legendNow}</span><span><i class="k-prev"></i>${t.legendPrev}</span></li>`;
}

function shareText(w) {
  const x = w.text[lang] || w.text.th;
  return `${x.title}\n\n${x.summary}\n${x.tips.map((s) => "• " + s).join("\n")}\n\n${location.href.split("#")[0]}`;
}

function renderWarnings(t) {
  if (!data.warnings.length) { $("#warnings").innerHTML = `<p class="empty">${t.noWarnings}</p>`; return; }
  $("#warnings").innerHTML = data.warnings.map((w, i) => {
    const x = w.text[lang] || w.text.th;
    const src = w.sources.map((u, n) => `<a href="${esc(safeUrl(u))}" rel="noopener" target="_blank">${n + 1}</a>`).join(" ");
    return `<article class="card">
      <span class="tag">${esc(label(w.type))}${w.status !== "approved" ? `<span class="draft">${t.draft}</span>` : ""}</span>
      <h3>${esc(x.title)}</h3><p>${esc(x.summary)}</p>
      <ul>${x.tips.map((s) => `<li>${esc(s)}</li>`).join("")}</ul>
      <div class="row"><span>${fmtDate(w.date, { day: "numeric", month: "short", year: "numeric" })} · ${t.sources} ${src}</span>
        <button class="btn" data-share="${i}">${t.share}</button></div>
    </article>`;
  }).join("");
}

function renderNews(t) {
  const ids = ["all", ...data.types.filter((x) => x.last7 || x.prev7 || x.headlines.length).map((x) => x.id)];
  $("#chips").innerHTML = ids.map((id) => `<button data-f="${id}" aria-pressed="${filter === id}">${esc(id === "all" ? t.all : label(id))}</button>`).join("");
  const list = data.latest.filter((n) => filter === "all" || n.type === filter);
  $("#news").innerHTML = list.length ? list.slice(0, shown).map((n) => `
    <li><time datetime="${n.published}">${fmtDate(n.published, { day: "numeric", month: "short" })}</time>
      <div><a href="${esc(safeUrl(n.link))}" rel="noopener" target="_blank">${esc(n.title)}</a>
      <div class="meta">${esc(n.source)} · ${esc(label(n.type))}</div></div></li>`).join("")
    : `<li class="empty">${t.noItems}</li>`;
  $("#more").hidden = list.length <= shown;
  $("#more").textContent = t.more;
}

function renderTrends(t) {
  $("#trends").innerHTML = data.trends.length ? data.trends.map((r) => `
    <li><span class="term">${esc(r.term)}</span><span class="traffic">${esc(r.traffic)} · ${fmtDate(r.date, { day: "numeric", month: "short" })}</span>
      <div class="meta"><a href="${esc(safeUrl(r.news_url))}" rel="noopener" target="_blank">${esc(r.news_title)}</a></div></li>`).join("")
    : `<li class="empty">${t.noTrends}</li>`;
}

function render() {
  const t = T[lang];
  renderStatic(t);
  if (!data) return;
  const sample = $("#sample");
  sample.hidden = data.source === "live";
  sample.textContent = t.sample;
  $("#updated").textContent = `${t.updated} ${fmtDate(data.updated_at, { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" })}`;
  renderHero(t); renderTypes(t); renderWarnings(t); renderNews(t); renderTrends(t);
}

function setFilter(id) {
  filter = filter === id && id !== "all" ? "all" : id;
  shown = 15;
  render();
}

document.addEventListener("click", async (e) => {
  const b = e.target.closest("[data-lang]");
  if (b) { lang = b.dataset.lang; localStorage.setItem("lang", lang); render(); return; }
  const f = e.target.closest("[data-f]");
  if (f) { setFilter(f.dataset.f); return; }
  const row = e.target.closest(".types li[data-id]");
  if (row) { setFilter(row.dataset.id); $("#chips").scrollIntoView({ behavior: "smooth", block: "start" }); return; }
  if (e.target.id === "more") { shown += 30; render(); return; }
  const s = e.target.closest("[data-share]");
  if (s) {
    const text = shareText(data.warnings[+s.dataset.share]);
    if (navigator.share) { try { await navigator.share({ text }); } catch (_) { /* cancelled */ } }
    else { await navigator.clipboard.writeText(text); s.textContent = T[lang].copied; setTimeout(render, 1500); }
  }
});
document.addEventListener("keydown", (e) => {
  const row = e.target.closest && e.target.closest(".types li[data-id]");
  if (row && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); setFilter(row.dataset.id); }
});

const tip = $("#tip");
document.addEventListener("pointermove", (e) => {
  const r = e.target.closest && e.target.closest(".hit");
  if (!r) { tip.hidden = true; return; }
  tip.textContent = T[lang].tipNews(r.dataset.v, fmtDate(r.dataset.d, { day: "numeric", month: "short" }));
  tip.hidden = false;
  const x = Math.min(e.clientX + 12, window.innerWidth - tip.offsetWidth - 8);
  tip.style.left = x + "px"; tip.style.top = (e.clientY - 36) + "px";
});

render();
fetch("data/dashboard.json", { cache: "no-store" })
  .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
  .then((d) => { data = d; render(); })
  .catch(() => { $("#hero").innerHTML = `<h1>${lang === "th" ? "โหลดข้อมูลไม่สำเร็จ" : "Could not load data"}</h1>`; });
