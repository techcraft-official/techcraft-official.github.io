"""Build localized case content for both the Hub and standalone share URLs."""
import json
from pathlib import Path
from html import escape

HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE / "incidents.json").read_text(encoding="utf8"))
WIDGET = (HERE / "case-pages.js").read_text(encoding="utf8")
GH = "https://github.com/techcraft-official/"
PAT = "https://www.patreon.com/posts/"


def path(key, lang):
    return f"/cases/{CASES[key]['slug']}/{lang}/"


def content(key, lang, standalone=False):
    item = CASES[key]
    vi = lang == "vi"
    def L(v, e):
        return v if vi else e

    def link(url, label, cls=""):
        external = ' target="_blank" rel="noopener noreferrer"' if url.startswith("https://") else ""
        return f'<a class="{cls}" href="{escape(url)}"{external}>{escape(label)} {"↗" if external else "→"}</a>'

    title, flow, intro, first, test, limit = map(escape, item[lang])
    guide = link(GH + item["source"], L("Mở repo gốc", "Open source repo · VI"), "btn btn-primary case-origin")
    share = path(key, lang)
    copy = L("Sao chép link", "Copy link")
    course = "backend"
    course_name = "Backend Engineering"
    if key == "pending":
        question = L("Webhook đến hai lần, đơn được giao mấy lần?", "Two webhooks, how many fulfillments?")
        actions = [("send", L("Nhận webhook trễ", "Receive late webhook")),
                   ("repeat", L("Phát lại webhook", "Replay webhook")),
                   ("drop", L("Mất webhook", "Lose webhook")),
                   ("check", L("Đối soát với cổng", "Reconcile payment")),
                   ("reset", L("Làm lại", "Reset"))]
        controls = '<div class="case-controls">' + "".join(
            f'<button type="button" value="{action}">{text}</button>' for action, text in actions) + '</div>'
        note = L("Thử nhận rồi phát lại webhook. Sau đó làm lại, chọn mất webhook và đối soát. Mô hình giả định cổng đã xác nhận một khoản thu, sự kiện hợp lệ và việc giao hàng có chống trùng.",
                 "Receive and replay a webhook. Then reset, lose the webhook and reconcile. The model assumes one confirmed charge, authenticated events and idempotent fulfillment.")
        extra = link(GH+"distributed-systems-patterns/blob/main/patterns/02-transactional-outbox-cdc.md",L("Phát sự kiện sau khi ghi đơn · Outbox","Publishing after a write · Outbox · VI"))
        reading = link(PAT+"160402749", L("Đọc P05 · Xử lý webhook","Read P05 · Webhooks · VI"),"case-read")
        reading += link(PAT+"161106747", L("Xem trước P09 · Đối soát · Cần mở khóa","Preview P09 · Reconciliation · Unlock required · VI"))
        course, course_name = ("payment" if vi else "payment-udemy-en"), "Payment System"
    elif key == "pool":
        question = L("Giữ nguyên tải, giảm thời gian giữ kết nối", "Same workload, shorter connection hold")
        note = L("Một kết nối đang bận, bạn đứng đầu hàng đợi. Thời gian giữ còn lại chính là thời gian bạn phải chờ. Giữ cố định proxy 40 ms và SQL 20 ms.", "One connection is busy and you are first in line. Your wait equals its remaining hold time. Proxy and SQL stay at 40 ms and 20 ms.")
        controls = f'<label>{L("Thời gian giữ còn lại","Remaining hold")} (ms)<input type="range" min="0" max="1200" step="10" value="950"></label><button type="button">{L("Thử giảm còn 300 ms","Try 300 ms")}</button>'
        extra = ""
        reading = link(PAT+"155840301",L("Xem P08 · Connection Pool trên Patreon","View P08 · Connection Pool on Patreon · VI"),"case-read")
    else:
        question = L("Thử với hai phiên PostgreSQL", "Try two PostgreSQL sessions")
        note = L("Ví dụ mô phỏng, không chạy SQL thật. Phiên A đã đọc ở REPEATABLE READ trước khi B xóa và commit.", "Simulated, no live SQL. A read at REPEATABLE READ before B deleted and committed.")
        controls = '<button type="button">'+L("Kết thúc phiên A","End session A")+'</button>'
        extra = link(GH+"engineering-cheatsheets/blob/main/cheatsheets/postgresql-production-queries.md#dead-tuples",L("Truy vấn 4 · Ước tính dead tuples","Query 4 · Estimate dead tuples · VI"))
        extra += link("https://www.postgresql.org/docs/current/routine-vacuuming.html",L("Tài liệu PostgreSQL · EN","PostgreSQL documentation"))
        course, course_name = "database", "Database Internals"
        reading = link("https://www.patreon.com/collection/2115129",L("Xem bộ Database Internals","Explore Database Internals · VI"),"case-read")
    if item["lab"]:
        caption = L("Thử giới hạn của khóa chống trùng","Test key expiry on retries") if key=="pending" else L("Thử tính kích thước pool","Try sizing a pool")
        extra = link(f'/playgrounds/{item["lab"]}/{lang}/', caption) + extra
    url = "https://dub.sh/" + (course if course.endswith("-en") else course + "-udemy")
    video = link(url, "Udemy · "+course_name+L(" · Xem giáo trình", " · Syllabus" + (" · VI" if key!="pending" else "")), "case-video")
    secondary = "" if standalone else link(share,L("Mở trang riêng", "Full case"))
    return f"""<div class="case-content">
      <div class="incident-flow">{flow}</div>
      <p><b>{L("Dữ liệu giả lập","Simulated data")}</b> · {intro}</p>
      <div class="case-actions">{guide}<button type="button" data-copy-case="{share}">{copy}</button></div>
      <input class="case-url" aria-label="URL" readonly hidden>
      <section class="case-model" hidden><h3>{question}</h3><p>{note}</p>
        <output aria-live="polite"></output>{controls}
      </section>
      <h3>{L("Kiểm tra đầu tiên","First check")}</h3><p>{first}</p>
      <details class="case-method"><summary>{L("Cách kiểm tra và giới hạn", "How to verify and where it breaks")}</summary><p>{test}</p><p>{limit}</p>{extra}</details>
      <div class="case-learning"><small>{L("HỌC CHUYÊN SÂU","FURTHER STUDY")}</small>{reading}{video}</div>{secondary}
    </div>"""


def build_case_pages(root, base, shell, analytics):
    urls = []
    for key, note in CASES.items():
        for lang in ("vi","en"):
            page = shell(lang, key)
            vi = lang == "vi"
            title = escape(note[lang][0])
            home = f"/{lang}/"
            prefix = page.split('<main class="hub-main">',1)[0]
            prefix = prefix.replace('href="./" aria-current="page"',f'href="{home}"').replace('class="gh-tab active"', 'class="gh-tab"')
            prefix = prefix.replace('href="#udemy"',f'href="{home}#udemy"').replace('id="brand-home" href="'+base+'"',f'id="brand-home" href="{home}"')
            prefix = prefix.replace('id="tab-dir" href="'+base+'awesome-engineering/"', f'id="tab-dir" href="/awesome-engineering/{lang}/"')
            prefix = prefix.replace('?tab=pillars"',f'?tab=pillars&amp;lang={lang}"')
            if vi:
                for a,b in [("Overview","Tổng quan"),("Directory","Danh bạ"),("Pillars","Trụ cột"),("Star on GitHub ↗","Star trên GitHub ↗")]:
                    prefix = prefix.replace(">"+a+"<",">"+b+"<")
            prefix = prefix.replace(">Udemy Courses<",">Udemy<")
            body = f"""<main class="case-page"><a href="{home}#paths">← {"Các tình huống" if vi else "More cases"}</a>
              <article class="case-route" id="case-{key}"><h1>{title}</h1>{content(key,lang,True)}</article></main>"""
            shared = page[page.index("const el = (id)"):page.index("let lang = resolveInitialLang()")]
            helpers = page.split("function product(a)",1)[1].split("const visible =",1)[0]
            script = f"""<script>(()=>{{
              const lang="{lang}", currentRepo=()=>"{note['repo']}";
              {shared.strip()}
              {analytics}
              function product(a){helpers.rstrip()}
              {WIDGET}
              applyTheme();
              el("btn-theme").onclick=()=>{{theme=theme==="dark"?"light":"dark";applyTheme();try{{localStorage.setItem("tc_theme",theme)}}catch{{}}}};
              for(const l of ["en","vi"]){{
                const b=el("btn-"+l);
                b.classList.toggle("active",l===lang);
                b.setAttribute("aria-pressed",String(l===lang));
                b.onclick=()=>{{if(l!==lang){{try{{localStorage.setItem("tc_lang",l)}}catch{{}}
                  location.assign("/cases/{note['slug']}/"+l+"/"+location.search);
                }}}};
              }}
              const article=el("case-{key}");
              wireCase(article,"{key}");
              report("tc_case_open",currentRepo(),{{case_id:article.id,cta_position:"case_study"}});
              if("IntersectionObserver" in window){{
                const observer=new IntersectionObserver(entries=>{{for(const item of entries)if(item.intersectionRatio>=0.5){{trackOfferView(item.target);observer.unobserve(item.target)}}}},{{threshold:0.5}});
                document.querySelectorAll("a[href]").forEach(a=>observer.observe(a));
              }}
            }})();</script></body></html>"""
            suffix = path(key,lang).lstrip("/")
            dest = root / suffix
            dest.mkdir(exist_ok=True,parents=True)
            (dest/"index.html").write_text(prefix+body+script,encoding="utf8",newline="\n")
            urls.append(base+suffix)
    return urls
