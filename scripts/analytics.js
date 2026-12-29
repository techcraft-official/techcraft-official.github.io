// Inline at build time so that blocked tags never block navigation.
// Only hand off a short-lived, non-identifying context on internal navigation.
const params = new URLSearchParams(location.search);
const sources = new Map([
  ["fb","facebook"], ["facebook","facebook"], ["youtube","youtube"], ["ytb","youtube"],
  ["threads","threads"], ["github","github"], ["tiktok","tiktok"], ["tt","tiktok"]
]);
const tagged = (params.get("utm_source") || params.get("source") || "").trim().toLowerCase();
let ref = null;
try { ref = new URL(document.referrer); } catch {}
const internal = ref?.origin === location.origin;
const facebook = /(^|\.)facebook\.com$/.test(ref?.hostname || "") ||
  ref?.hostname === "com.facebook.katana" || ref?.hostname === "com.facebook.orca";
const handoffKey = "tc_navigation_v1";
let prior;
try {
  const item = sessionStorage.getItem(handoffKey);
  sessionStorage.removeItem(handoffKey);
  if (internal && item) {
    const v = JSON.parse(item);
    if (v.path === location.pathname && Date.now() - v.time < 120000 &&
        (v.source === "other" || sources.get(v.source) === v.source) &&
        ["utm","alias","referrer","other"].includes(v.kind) &&
        [v.repo,v.entry].every(s => s === null || (typeof s === "string" && /^[a-z0-9-]{1,80}$/.test(s)))) prior = v;
  }
} catch {}
const source = tagged ? (sources.get(tagged) || "other") : prior?.source || (facebook ? "facebook" : "other");
const sourceKind = prior?.source === source ? prior.kind : tagged ?
  (params.has("utm_source") ? "utm" : "alias") : facebook ? "referrer" : "other";
const isHubPath = path => ["/", "/index.html", "/vi/", "/en/"].includes(path);
const onHub = isHubPath(location.pathname);
let entryRepo = prior?.entry || null;
let lastView;
const seen = new WeakSet();
function report(name, repo, fields = {}) {
  if (typeof window.gtag !== "function") return;
  window.gtag("event", name, {
    send_to: "G-8VWCJG1F0N",
    tc_source: source, source_kind: sourceKind, repo_slug: repo || "none",
    entry_repo: entryRepo || "none", page_kind: onHub ? "hub" : repo ? "guide" : "directory",
    guide_lang: lang, ...fields
  });
}
function trackView() {
  const repo = currentRepo();
  if (repo === lastView) return;
  const landing = lastView === undefined && !internal && !prior &&
    !["reload","back_forward"].includes(performance.getEntriesByType("navigation")[0]?.type);
  lastView = repo;
  if (!repo) return;
  if (landing) entryRepo = repo;
  report("tc_repo_view", repo, {view_type:landing ? "landing" : "internal"});
}
document.addEventListener("click", e => {
  const a = e.target.closest("a[href]");
  if (!a || a.origin !== location.origin || a.target === "_blank" || e.defaultPrevented ||
      e.ctrlKey || e.metaKey || e.altKey || e.shiftKey || e.button !== 0) return;
  const toHub = isHubPath(a.pathname);
  const topicBase = "/awesome-engineering/topics/";
  if (toHub === onHub && !location.pathname.startsWith(topicBase) && !a.pathname.startsWith(topicBase)) return;
  try {
    sessionStorage.setItem(handoffKey, JSON.stringify({time:Date.now(),path:a.pathname,
      source,kind:sourceKind,entry:entryRepo,repo:currentRepo(),
      catalog:a.hash === "#udemy" ? placement(a) : null}));
  } catch {}
}, true);
if (onHub && location.hash === "#udemy" && ["nav","footer","sidebar","guide","content"].includes(prior?.catalog)) {
  report("tc_udemy_browse", currentRepo(), {cta_position:prior.catalog,link_step:"browse",click_target:"catalog"});
}
const emit = (event, fields = {}) => {
  const record = {event, source, lang, ...fields};
  if (window.dataLayer) window.dataLayer.push(record);
  window.dispatchEvent(new CustomEvent("techcraft:event", {detail:record}));
  if (event === "lesson_expand") report("tc_lesson_expand", fields.repo, {lesson_part:fields.part});
  if (event === "lesson_open") report("tc_lesson_open", fields.repo, {next_repo:fields.destination});
};
function trackClick(a) {
  const kind = product(a);
  if (!kind) return;
  const browse = a.origin === location.origin && ["#udemy","#dev-insider"].includes(a.hash);
  const step = browse ? "browse" : a.origin === location.origin ? "internal" : "outbound";
  const repo = currentRepo();
  const position = placement(a);
  emit(kind + "_click", {repo:a.dataset.lesson || repo, placement:position, step});
  if (browse && !onHub) return; // Report on arrival instead of racing page unload.
  const fields = {cta_position:position,link_step:step};
  if (kind === "reading_guide" || kind === "github_repo") {
    report("tc_" + kind + "_click",repo,fields);
  } else if (kind === "dev_insider" || kind === "udemy") {
    const target = a.pathname.match(/^\/collection\/(\d+)\/?$/);
    const post = a.hostname === "www.patreon.com" && a.pathname.match(/^[/]posts[/]([0-9]+)/);
    fields.click_target = browse ? "catalog" : post ? "post_" + post[1] : target ? "series_" + target[1] :
      kind === "dev_insider" ? "membership" : a.pathname.slice(1).replace("-udemy","");
    report("tc_" + kind + (browse ? "_browse" : "_click"), repo, fields);
  }
}
document.addEventListener("click", e => {
  const a = e.target.closest("a[href]");
  if (a) trackClick(a);
},true);
document.addEventListener("auxclick", e => {
  const a = e.target.closest("a[href]");
  if (a && e.button === 1) trackClick(a);
},true);
