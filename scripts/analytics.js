// Inline at build time so that blocked tags never block navigation.
// Keep attribution on this history entry only. A fresh visit starts a new journey.
const params = new URLSearchParams(location.search);
const sources = new Map([
  ["fb","facebook"], ["facebook","facebook"], ["youtube","youtube"], ["ytb","youtube"],
  ["ig","instagram"], ["instagram","instagram"], ["threads","threads"], ["github","github"], ["tiktok","tiktok"], ["tt","tiktok"]
]);
const tagged = (params.get("utm_source") || params.get("source") || "").trim().toLowerCase();
let ref = null;
try { ref = new URL(document.referrer); } catch {}
const internal = ref?.origin === location.origin;
const facebook = /(^|\.)facebook\.com$/.test(ref?.hostname || "") ||
  ref?.hostname === "com.facebook.katana" || ref?.hostname === "com.facebook.orca";
const instagram = /(^|\.)instagram\.com$/.test(ref?.hostname || "") ||
  ref?.hostname === "com.instagram.android";
const handoffKey = "tc_navigation_v1";
let prior;
try {
  const item = sessionStorage.getItem(handoffKey);
  sessionStorage.removeItem(handoffKey);
  const revisit = ["reload","back_forward"].includes(performance.getEntriesByType("navigation")[0]?.type);
  const v = revisit ? history.state?.tcVisit : internal && item ? JSON.parse(item) : null;
  if (v) {
    if ((revisit || (v.path === location.pathname && Date.now() - v.time < 120000)) &&
        (v.source === "other" || sources.get(v.source) === v.source) &&
        ["utm","alias","referrer","other"].includes(v.kind) &&
        [v.repo,v.entry].every(s => s === null || (typeof s === "string" && /^[a-z0-9-]{1,80}$/.test(s)))) prior = v;
  }
} catch {}
if((tagged||params.has("utm_campaign")) && !["reload","back_forward"].includes(performance.getEntriesByType("navigation")[0]?.type))prior=null;
const source = tagged ? (sources.get(tagged) || "other") : prior?.source || (facebook ? "facebook" : instagram ? "instagram" : "other");
const sourceKind = prior?.source === source ? prior.kind : tagged ?
  (params.has("utm_source") ? "utm" : "alias") : (facebook || instagram) ? "referrer" : "other";
const isHubPath = path => ["/", "/index.html", "/vi/", "/en/"].includes(path);
const onHub = isHubPath(location.pathname);
// Restrict attribution to campaign placements. Never forward raw query text.
const campaigns = new Set(["engineering-playgrounds","production-cases","awesome-engineering"]);
const campaignValue = params.get("utm_campaign");
const campaignName = campaigns.has(campaignValue) ? campaignValue : campaigns.has(prior?.campaign) ? prior.campaign : "none";
const labCodes=["cache","pool","retry","stampede","index-scan","replica-lag","rate-limit","queue","load-balancer","idempotency"];
function placementTag(value){
  if(/^(page|group|broadcast)_[0-9]{1,3}$/.test(value||""))return value;
  if(campaignName!=="engineering-playgrounds")return "none";
  const match=/^(?:(group|broadcast|page)_)?([a-z-]+)$/.exec(value||"");
  if(!match)return "none";
  const i=labCodes.indexOf(match[2]);
  return i<0 ? "none" : (match[1]||"page")+"_"+String(i+1).padStart(2,"0");
}
const campaignSlot = source==="facebook" ? placementTag(params.get("utm_content") || prior?.slot) : "none";
const casePage=document.querySelector("article.case-route");
const validCase = id => /^case-(pending|pool|vacuum|index-scan|stampede)$/.test(id||"")?id:"none";
const carriedCase=validCase(casePage?.id || prior?.incident);
function insiderUrl(id){
  const tag=new Map([[2186651,"PaymentSystem"],[2116449,"Caching101"],[2116484,"Redis101"]]).get(Number(id));
  if(tag)return "https://www.patreon.com/techcraft_official/posts?filters%5Btag%5D=%23"+tag;
  if(Number(id)===2116574)return "https://www.patreon.com/posts/155821288";
  return "https://www.patreon.com/collection/"+id;
}
let entryRepo = prior?.entry || null;
function visitState(repo) {
  return {tcVisit:{source,kind:sourceKind,slot:campaignSlot,campaign:campaignName,incident:carriedCase,repo:repo||null,entry:entryRepo}};
}
function rememberVisit(repo) {
  try { history.replaceState({...history.state,...visitState(repo)},""); } catch {}
}
if(onHub||casePage) rememberVisit(casePage ? currentRepo() : prior?.repo);
let lastView;
const seen = new WeakSet();
function report(name, repo, fields = {}) {
  const lab=document.querySelector("body.lab-mode #lab");
  const context=lab ? {lab_id:lab.dataset.labId, lab_method:lab.dataset.method,
    cta_variant:lab.dataset.variant} : {};
  if (typeof window.gtag !== "function") return;
  window.gtag("event", name, {
    send_to: "G-8VWCJG1F0N",
    tc_source: source, source_kind: sourceKind, campaign_slot: campaignSlot, tc_campaign:campaignName, case_id:carriedCase, repo_slug: repo || "none",
    entry_repo: entryRepo || "none", page_kind: casePage ? "case" : lab ? "playground" : onHub ? "hub" : location.pathname.includes("/topics/") ? "path" : repo ? "guide" : "directory",
    guide_lang: lang, ...context, ...fields
  });
}
function trackView() {
  const repo = currentRepo();
  const lab=document.querySelector("body.lab-mode #lab");
  const view=lab ? "lab/"+repo : repo;
  if (view === lastView) return;
  const landing = lastView === undefined && !internal && !prior &&
    !["reload","back_forward"].includes(performance.getEntriesByType("navigation")[0]?.type);
  lastView = view;
  if (landing && repo) entryRepo = repo;
  rememberVisit(repo);
  if (!repo) return;
  report("tc_repo_view", repo, {view_type:landing ? "landing" : "internal"});
  if(lab) report("tc_lab_view",repo);
}
document.addEventListener("submit", e=>{
  if(e.target.id!=="quick")return;
  const dest=new URL(e.target.action);
  if(dest.origin!==location.origin)return;
  try {
    sessionStorage.setItem(handoffKey,JSON.stringify({time:Date.now(),path:dest.pathname,
      source,kind:sourceKind,slot:campaignSlot,campaign:campaignName,incident:carriedCase,entry:entryRepo,repo:null}));
  } catch {}
},true);
document.addEventListener("click", e => {
  const a = e.target.closest("a[href]");
  if (!a || a.origin !== location.origin || a.target === "_blank" || e.defaultPrevented ||
      e.ctrlKey || e.metaKey || e.altKey || e.shiftKey || e.button !== 0) return;
  if (a.pathname === location.pathname && a.search === location.search) return;
  if (a.matches("[data-guide]")) return;
  try {
    sessionStorage.setItem(handoffKey, JSON.stringify({time:Date.now(),path:a.pathname,
      source,kind:sourceKind,slot:campaignSlot,campaign:campaignName,incident:validCase(a.closest('.case-route')?.id||carriedCase),entry:entryRepo,repo:currentRepo(),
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
  if(event==="directory_search") report("tc_search_results",null,{result_count:fields.results});
  if (event === "lesson_expand") {
    report("tc_lesson_expand", fields.repo, {lesson_part:fields.part});
    if(fields.part==="insider_preview")report("tc_preview_open",fields.repo,{cta_position:"guide"});
  }
  if(event==="lesson_share" && fields.method==="copy")report("tc_guide_copy",fields.repo);
  if (event === "lesson_open") report("tc_lesson_open", fields.repo, {next_repo:fields.destination});
};
function offerFields(a, kind, browse) {
  if (browse) return {click_target:"catalog", offer_kind:"catalog"};
  if (kind === "udemy") {
    const course = a.pathname.slice(1).replace(/-udemy(?:-en)?$/, "");
    return {click_target:course, offer_kind:"course", course_lang:course==="payment" && a.pathname.endsWith("-en") ? "en":"vi"};
  }
  const tag=new URL(a.href).searchParams.get("filters[tag]");
  if(["#PaymentSystem","#Redis101","#Caching101"].includes(tag))return {click_target:"tag_"+tag.slice(1),offer_kind:"topic"};
  const series = a.pathname.match(/^\/collection\/(\d+)\/?$/);
  const post = a.pathname.match(/^\/posts\/(\d+)/);
  if (post) return {click_target:"post_"+post[1],offer_kind:["155821288","160402749"].includes(post[1]) ? "free_sample":"article"};
  if (series) return {click_target:"series_"+series[1],offer_kind:"collection"};
  if (a.pathname.endsWith("/collections")) return {click_target:"collections",offer_kind:"catalog"};
  return {click_target:"membership",offer_kind:"membership"};
}
function trackOfferView(a) {
  const kind = product(a);
  if (kind!=="dev_insider" && kind!=="udemy") return;
  const browse = a.origin===location.origin && ["#udemy","#dev-insider"].includes(a.hash);
  report("tc_offer_view",currentRepo(),{
    offer_product:kind, case_id:a.closest(".case-route")?.id || carriedCase, cta_position:placement(a),link_step:browse?"browse":"outbound",...offerFields(a,kind,browse)
  });
}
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
  const incident=a.closest(".case-route");
  if(incident)fields.case_id=incident.id;
  if (kind === "reading_guide" || kind === "github_repo") {
    report("tc_" + kind + "_click",repo,fields);
  } else if (kind === "dev_insider" || kind === "udemy") {
    Object.assign(fields, offerFields(a, kind, browse));
    report("tc_" + kind + (browse ? "_browse" : "_click"), repo, fields);
    if (fields.offer_kind==="membership") report("tc_membership_click",repo,fields);
    if (fields.offer_kind==="free_sample") report("tc_sample_click",repo,fields);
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
