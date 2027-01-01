#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the official TechCraft Engineering Hub (https://techcraft-official.github.io/).

Shares the exact Global Shell (header, 5-tab underline nav, footer, scrollbar geometry,
and localStorage 'tc_lang' persistence) with /awesome-engineering/.
"""

from __future__ import annotations

import json
from html import escape
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
GTM_HEAD = (SCRIPT_DIR / "gtm.html").read_text(encoding="utf8").strip()
ANALYTICS = (SCRIPT_DIR / "analytics.js").read_text(encoding="utf8").strip()
GTM_FRAME = ('<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-TWMX5Q8W" '
             'height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>')
LEARNING = json.loads((SCRIPT_DIR / "learning.json").read_text(encoding="utf8"))
INSIDER = json.loads((SCRIPT_DIR / "insider_collections.json").read_text(encoding="utf8"))
INDEX_PATH = REPO_ROOT / "index.html"
NOTFOUND_PATH = REPO_ROOT / "404.html"
NOJEKYLL_PATH = REPO_ROOT / ".nojekyll"

HUB_URL = "https://techcraft-official.github.io/"
AWESOME_URL = "https://techcraft-official.github.io/awesome-engineering/"
PAYMENT_EN = "https://dub.sh/payment-udemy-en"
PAYMENT_URL = "https://dub.sh/payment-udemy"
MEMBERSHIP_URL = "https://www.patreon.com/cw/techcraft_official/membership"
GH_ORG_URL = "https://github.com/techcraft-official"
GH_AWESOME_REPO_URL = "https://github.com/techcraft-official/awesome-engineering"
DI_HOME_URL = "https://www.patreon.com/cw/techcraft_official/membership"


from case_pages import CASES, WIDGET, content, build_case_pages, path as case_path


def build_index_html(locale: str = "", case_key: str = "") -> str:
    language = locale or "en"
    if not LEARNING["labs"]:
        raise ValueError("No playgrounds in learning.json")
    lab_links = [f'<a href="/playgrounds/{lab["id"]}/{language}/">{escape(lab[language])}</a>' for lab in LEARNING["labs"]]
    repo_readme = "README.md" if language=="vi" else "README.en.md"
    insider_json = json.dumps(INSIDER, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    learning_json = json.dumps(LEARNING, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    page_url = HUB_URL + (locale + "/" if locale else "")
    page_title = "TechCraft · Học Backend và Database qua sự cố thực tế" if language == "vi" else "TechCraft · Engineering Hub"
    description = "Thử mô phỏng, giải tình huống và chọn lộ trình học Backend, Database và System Design cùng TechCraft." if language == "vi" else "Run simulations, work through production incidents and explore backend, database and system design learning paths."
    card = HUB_URL + "assets/social/hub-" + language + ".jpg"
    alternates = {code: HUB_URL + (case_path(case_key,code).lstrip("/") if case_key else code+"/") for code in ("vi","en")}
    if case_key:
        note = CASES[case_key]
        page_url = alternates[language]
        page_title = note[language][0] + " · TechCraft"
        description = note[language][2]
        card = HUB_URL+"assets/social/"+note["slug"]+"-"+language+".jpg"
    case_blocks = {k:{loc:content(k, loc) for loc in ("vi","en")}for k in CASES}
    return f"""<!DOCTYPE html>
<html lang="{language}">
<head>
  <meta charset="UTF-8" />
  {GTM_HEAD}
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{page_title}</title>
  <meta name="description" content="{description}" />
  <link rel="canonical" href="{page_url}" />
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"{'Article' if case_key else 'CollectionPage'}","name":{json.dumps(page_title)},"url":"{page_url}","inLanguage":"{language}","publisher":{{"@type":"Organization","name":"TechCraft"}}}}</script>
  <link rel="alternate" hreflang="vi" href="{alternates['vi']}" />
  <link rel="alternate" hreflang="en" href="{alternates['en']}" />
  <link rel="alternate" hreflang="x-default" href="{alternates['en'] if case_key else HUB_URL}" />
  <meta property="og:title" content="{page_title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:image" content="{card}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:locale" content="{"vi_VN" if language == "vi" else "en_US"}" />
  <meta property="og:url" content="{page_url}" />
  <meta property="og:type" content="{'article' if case_key else 'website'}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="{card}" />
  <link rel="icon" type="image/png" href="/assets/techcraft-logo.png" />
  <script>(function(){{try{{var t=localStorage.getItem("tc_theme");if(t==="light"||t==="dark"){{document.documentElement.setAttribute("data-theme",t);}}}}catch(_){{}}}})();</script>
  <style>
    :root {{
      color-scheme: dark;
      --hero-bg: linear-gradient(180deg, rgba(22, 27, 34, 0.92) 0%, rgba(13, 17, 23, 1) 100%);
      --hero-stats-bg: rgba(1, 4, 9, 0.35);
      --spot-next-bg: linear-gradient(135deg, rgba(31, 111, 235, 0.16) 0%, rgba(22, 27, 34, 0.96) 58%, rgba(210, 153, 34, 0.10) 100%);
      --spot-next-h-fg: #f0f6fc;
      --spot-next-d-fg: #c9d1d9;
      --spot-badge-bg: rgba(56, 139, 253, 0.18);
      --spot-badge-border: rgba(88, 166, 255, 0.55);
      --spot-badge-fg: #79c0ff;
      --udemy-hl-bg: rgba(210, 153, 34, 0.15);
      --udemy-hl-hover-bg: rgba(210, 153, 34, 0.25);
      --udemy-hl-border: rgba(227, 179, 65, 0.55);
      --udemy-hl-fg: #f2cc60;
      --udemy-hl-hover-fg: #fae17d;
      --insider-bg: rgba(56, 139, 253, 0.14);
      --insider-hover-bg: rgba(56, 139, 253, 0.24);
      --insider-border: rgba(56, 139, 253, 0.55);
      --insider-fg: #79c0ff;
      --insider-hover-fg: #a5d6ff;
      --insider-solid-bg: #1f6feb;
      --insider-solid-hover: #388bfd;
      --learn-di-bg: linear-gradient(180deg, rgba(31, 111, 235, 0.11) 0%, var(--canvas-default) 52%);
      --learn-ud-bg: linear-gradient(180deg, rgba(210, 153, 34, 0.09) 0%, var(--canvas-default) 52%);
      --alert-bg: rgba(22, 27, 34, 0.55);
      --row-hover: rgba(22, 27, 34, 0.6);
      --tab-hover: rgba(177, 186, 196, 0.08);
      --counter-bg: rgba(110, 118, 129, 0.35);
      --pill-accent-fg: #79c0ff;
      --pill-planned-fg: #e3b341;
      --path-dir-fg: #56d364;
      --path-dir-hover-fg: #7ee787;
      --path-di-fg: #79c0ff;
      --path-di-hover-fg: #a5d6ff;
      --star-ico: #e3b341;
      --toast-shadow: 0 8px 24px rgba(1, 4, 9, 0.7);
      --canvas-inset: #010409;
      --canvas-default: #0d1117;
      --canvas-subtle: #161b22;
      --border-default: #30363d;
      --border-muted: #21262d;
      --fg-default: #e6edf3;
      --fg-muted: #8b949e;
      --fg-subtle: #6e7681;
      --accent-fg: #58a6ff;
      --accent-emphasis: #1f6feb;
      --success-emphasis: #238636;
      --success-emphasis-hover: #2ea043;
      --success-fg: #3fb950;
      --attention-fg: #d29922;
      --done-underline: #f78166;
      --btn-bg: #21262d;
      --btn-hover-bg: #30363d;
      --btn-border: rgba(240, 246, 252, 0.1);
      --btn-hover-border: #8b949e;
      --topic-bg: rgba(56, 139, 253, 0.1);
      --topic-fg: #58a6ff;
      --topic-hover-bg: #1f6feb;
      --mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace;
      --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
    }}
    html[data-theme="light"] {{
      color-scheme: light;
      --canvas-inset: #f6f8fa;
      --canvas-default: #ffffff;
      --canvas-subtle: #f6f8fa;
      --border-default: #d0d7de;
      --border-muted: #d8dee4;
      --fg-default: #1f2328;
      --fg-muted: #656d76;
      --fg-subtle: #6e7781;
      --accent-fg: #0969da;
      --accent-emphasis: #0969da;
      --success-emphasis: #1f883d;
      --success-emphasis-hover: #1a7f37;
      --success-fg: #1a7f37;
      --attention-fg: #9a6700;
      --attention-subtle: #fff8c5;
      --attention-border: rgba(212, 167, 44, 0.55);
      --done-underline: #fd8c73;
      --btn-bg: #f6f8fa;
      --btn-hover-bg: #eaeef2;
      --btn-border: rgba(31, 35, 40, 0.15);
      --btn-hover-border: #8c959f;
      --topic-bg: #ddf4ff;
      --topic-fg: #0969da;
      --topic-hover-bg: #0969da;
      --hero-bg: linear-gradient(180deg, #f6f8fa 0%, #ffffff 100%);
      --hero-stats-bg: #f6f8fa;
      --spot-next-bg: linear-gradient(135deg, #edf6ff 0%, #f6f8fa 58%, #fff8e6 100%);
      --spot-next-h-fg: #1f2328;
      --spot-next-d-fg: #424a53;
      --spot-badge-bg: #ddf4ff;
      --spot-badge-border: rgba(9, 105, 218, 0.35);
      --spot-badge-fg: #0969da;
      --udemy-hl-bg: #fff8c5;
      --udemy-hl-hover-bg: #fae17d;
      --udemy-hl-border: #d4a72c;
      --udemy-hl-fg: #7d4e00;
      --udemy-hl-hover-fg: #5c3800;
      --insider-bg: #ddf4ff;
      --insider-hover-bg: #b6e3ff;
      --insider-border: rgba(9, 105, 218, 0.45);
      --insider-fg: #0969da;
      --insider-hover-fg: #0550ae;
      --insider-solid-bg: #0969da;
      --insider-solid-hover: #0550ae;
      --learn-di-bg: linear-gradient(180deg, rgba(9, 105, 218, 0.06) 0%, #ffffff 52%);
      --learn-ud-bg: linear-gradient(180deg, rgba(212, 167, 44, 0.10) 0%, #ffffff 52%);
      --alert-bg: #f6f8fa;
      --row-hover: #f6f8fa;
      --tab-hover: rgba(208, 215, 222, 0.32);
      --counter-bg: rgba(175, 184, 193, 0.32);
      --pill-accent-fg: #0969da;
      --pill-planned-fg: #9a6700;
      --path-dir-fg: #1a7f37;
      --path-dir-hover-fg: #116329;
      --path-di-fg: #0969da;
      --path-di-hover-fg: #0550ae;
      --star-ico: #bf8700;
      --toast-shadow: 0 8px 24px rgba(31, 35, 40, 0.14);
    }}
    * {{ box-sizing: border-box; }}
    html {{ overflow-y: scroll; scrollbar-gutter: stable; scroll-behavior: smooth; }}
    html, body {{
      margin: 0; padding: 0;
      background: var(--canvas-default);
      color: var(--fg-default);
      font-family: var(--sans);
      font-size: 14px;
      line-height: 1.5;
      -webkit-font-smoothing: antialiased;
    }}
    a, button {{ touch-action: manipulation; }}
    a {{ color: var(--accent-fg); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    :focus-visible {{ outline: 2px solid var(--accent-fg); outline-offset: 2px; border-radius: 4px; }}
    .ico {{ width: 16px; height: 16px; fill: currentColor; flex-shrink: 0; display: inline-block; vertical-align: text-bottom; }}
    .ico-sm {{ width: 14px; height: 14px; }}

    /* ===== SHARED GLOBAL SHELL (Header, Nav, Footer) ===== */
    .gh-header {{ background: var(--canvas-inset); border-bottom: 1px solid var(--border-muted); }}
    .gh-header-inner {{
      max-width: 1280px; margin: 0 auto; padding: 12px 24px; min-height: 56px;
      display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
    }}
    .gh-crumb {{ display: flex; align-items: center; gap: 8px; min-width: 0; font-size: 14px; flex-wrap: wrap; }}
    .gh-brand-link {{ display: inline-flex; align-items: center; gap: 8px; color: var(--fg-default); font-weight: 600; text-decoration: none; }}
    .gh-brand-link:hover {{ color: var(--fg-default); text-decoration: none; opacity: 0.92; }}
    .gh-logo {{ width: 28px; height: 28px; border-radius: 6px; border: 1px solid var(--border-default); flex-shrink: 0; display: block; }}
    .label-pill {{
      display: inline-flex; align-items: center;
      font-size: 12px; font-weight: 500; line-height: 18px;
      padding: 0 7px; border-radius: 999px;
      border: 1px solid var(--border-default); color: var(--fg-muted);
      white-space: nowrap;
    }}
    .label-pill-accent {{
      border-color: var(--insider-border); color: var(--pill-accent-fg); background: var(--insider-bg);
    }}
    .label-pill-planned {{
      border-color: var(--udemy-hl-border); color: var(--pill-planned-fg); background: var(--udemy-hl-bg);
    }}
    .label-pill-offer {{
      border-color: rgba(63, 185, 80, 0.5); color: var(--path-dir-fg); background: rgba(46, 160, 67, 0.14); font-weight: 600;
    }}
    .gh-header-right {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .seg-control {{
      display: inline-flex; border: 1px solid var(--border-default); border-radius: 6px; overflow: hidden; height: 32px; background: var(--btn-bg);
    }}
    .seg-control button {{
      border: 0; background: transparent; color: var(--fg-muted);
      padding: 0 10px; font-size: 12px; font-weight: 600; cursor: pointer; display: inline-flex; align-items: center; gap: 5px;
      font-family: var(--sans);
    }}
    .seg-control button + button {{ border-left: 1px solid var(--border-default); }}
    .seg-control button:hover {{ color: var(--fg-default); background: var(--btn-hover-bg); }}
    .seg-control button.active {{ background: var(--accent-emphasis); color: #ffffff; }}
    .gh-theme-btn {{
      display: inline-flex; align-items: center; justify-content: center;
      width: 32px; height: 32px; padding: 0; border-radius: 6px;
      border: 1px solid var(--border-default); background: var(--btn-bg); color: var(--fg-muted);
      cursor: pointer; flex-shrink: 0; transition: background 0.12s ease, border-color 0.12s ease, color 0.12s ease;
    }}
    .gh-theme-btn:hover {{ background: var(--btn-hover-bg); border-color: var(--btn-hover-border); color: var(--fg-default); }}
    .gh-star-btn {{
      display: inline-flex; align-items: center; gap: 6px; height: 32px; padding: 0 11px;
      border-radius: 6px; border: 1px solid var(--border-default); background: var(--btn-bg);
      color: var(--fg-default); font-size: 12px; font-weight: 500; white-space: nowrap;
      transition: background 0.12s ease, border-color 0.12s ease; text-decoration: none;
    }}
    .gh-star-btn .ico {{ color: var(--star-ico); }}
    .gh-star-btn:hover {{ text-decoration: none; border-color: var(--btn-hover-border); background: var(--btn-hover-bg); color: var(--fg-default); }}

    .gh-tabs {{ position: relative; background: var(--canvas-inset); border-bottom: 1px solid var(--border-default); }}
    .gh-tabs-inner {{
      max-width: 1280px; margin: 0 auto; padding: 0 24px; height: 43px;
      display: flex; align-items: center; gap: 6px; overflow-x: auto; -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
    }}
    .gh-tabs-inner::-webkit-scrollbar {{ display: none; }}
    .gh-tab {{
      display: inline-flex; align-items: center; gap: 7px; height: 43px;
      padding: 0 12px; margin: 0; font-family: var(--sans); font-size: 14px; line-height: 20px; font-weight: 400; color: var(--fg-default);
      border: 0; border-bottom: 2px solid transparent; white-space: nowrap; cursor: pointer;
      background: transparent; flex-shrink: 0; text-decoration: none;
    }}
    .gh-tab .ico {{ color: var(--fg-muted); }}
    .gh-tab:hover {{ text-decoration: none; background: var(--tab-hover); border-radius: 6px 6px 0 0; color: var(--fg-default); }}
    .gh-tab.active {{ font-weight: 600; border-bottom-color: var(--done-underline); }}
    .gh-tab.active .ico {{ color: var(--fg-default); }}
    .counter {{
      display: inline-block; padding: 0 6px; font-size: 12px; font-weight: 500; line-height: 18px;
      border-radius: 999px; background: var(--counter-bg); color: var(--fg-default);
    }}

    .gh-footer {{
      max-width: 1280px; margin: 0 auto; padding: 24px 24px 40px; border-top: 1px solid var(--border-muted);
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px;
      font-size: 12px; color: var(--fg-muted);
    }}
    .gh-footer-left {{ display: flex; align-items: center; gap: 10px; }}
    .gh-footer-left img {{ width: 20px; height: 20px; border-radius: 4px; opacity: 0.85; display: block; }}
    .gh-footer-links {{ display: flex; flex-wrap: wrap; gap: 14px; }}
    .gh-footer-links a {{ color: var(--fg-muted); }}
    .gh-footer-links a:hover {{ color: var(--accent-fg); }}

    @media (max-width: 960px) {{
      .gh-header-inner, .gh-tabs-inner {{ padding-left: 16px; padding-right: 16px; }}
    }}
    @media (max-width: 640px) {{
      .gh-header-inner {{ padding: 8px 12px; min-height: 0; gap: 6px; flex-wrap: nowrap; }}
      .gh-crumb {{ flex: 1; min-width: 0; flex-wrap: nowrap; font-size: 13px; gap: 6px; }}
      #hub-pill {{ display: none; }}
      .gh-header-right {{ width: auto; justify-content: flex-end; flex-shrink: 0; gap: 6px; flex-wrap: nowrap; }}
      #star-label {{ display: none; }}
      .gh-theme-btn {{ width: 36px; height: 36px; }}
      .gh-star-btn {{ padding: 0 9px; font-size: 12px; height: 36px; min-width: 36px; justify-content: center; }}
      .seg-control {{ height: 36px; }}
      .seg-control button {{ padding: 0 9px; font-size: 12px; }}
      .gh-logo {{ width: 24px; height: 24px; }}
      .gh-footer {{ padding: 20px 16px calc(36px + env(safe-area-inset-bottom)); }}
      .gh-footer-links a {{ padding: 6px 0; }}
    }}
    /* ===== END SHARED GLOBAL SHELL ===== */

    /* Buttons */
    .btn {{
      display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      height: 34px; padding: 0 14px; border-radius: 6px;
      font-size: 13px; font-weight: 500; line-height: 20px;
      border: 1px solid var(--border-default); background: var(--btn-bg); color: var(--fg-default);
      cursor: pointer; white-space: nowrap; transition: background 0.12s ease, border-color 0.12s ease;
      max-width: 100%; font-family: var(--sans); text-decoration: none;
    }}
    .btn:hover {{ background: var(--btn-hover-bg); border-color: var(--btn-hover-border); text-decoration: none; color: var(--fg-default); }}
    .btn-sm {{ height: 28px; padding: 0 10px; font-size: 12px; }}
    .btn-primary {{ background: var(--success-emphasis); border-color: var(--btn-border); color: #ffffff; font-weight: 600; }}
    .btn-primary:hover {{ background: var(--success-emphasis-hover); color: #ffffff; }}
    .btn-insider {{
      background: var(--insider-bg); border-color: var(--insider-border); color: var(--insider-fg); font-weight: 600;
    }}
    .btn-insider:hover {{ background: var(--insider-hover-bg); border-color: var(--accent-fg); color: var(--insider-hover-fg); }}
    .btn-insider-solid {{
      background: var(--insider-solid-bg); border-color: var(--btn-border); color: #ffffff; font-weight: 600;
      box-shadow: 0 1px 6px rgba(31, 111, 235, 0.35);
    }}
    .btn-insider-solid:hover {{ background: var(--insider-solid-hover); border-color: var(--accent-fg); color: #ffffff; }}
    .btn-udemy-hl {{
      background: var(--udemy-hl-bg); border-color: var(--udemy-hl-border); color: var(--udemy-hl-fg); font-weight: 600;
    }}
    .btn-udemy-hl:hover {{ background: var(--udemy-hl-hover-bg); border-color: var(--attention-fg); color: var(--udemy-hl-hover-fg); }}

    /* Hub Main Canvas (1280px flush with shared header/nav/footer) */
    .hub-main {{ max-width: 1280px; margin: 0 auto; padding: 24px 24px 56px; }}
    .hub-section {{ margin-bottom: 28px; scroll-margin-top: 20px; }}
    .jump-highlight {{ box-shadow: 0 0 0 2px var(--accent-fg) !important; border-radius: 8px; transition: box-shadow 0.25s ease; }}
    .section-head {{
      display: flex; align-items: baseline; justify-content: space-between; gap: 10px; flex-wrap: wrap;
      margin-bottom: 12px;
    }}
    .section-h {{ margin: 0; font-size: 17px; font-weight: 600; color: var(--fg-default); display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .section-lnk {{ font-size: 13px; color: var(--accent-fg); white-space: nowrap; }}

    /* 1. Brand Product Hero */
    .hero-box {{
      border: 1px solid var(--border-default); border-radius: 8px; overflow: hidden;
      background: var(--hero-bg);
    }}
    .hero-top {{
      padding: 22px 24px 18px; display: flex; gap: 22px; align-items: flex-start; flex-wrap: wrap;
    }}
    .hero-visual {{
      flex: 0 0 296px; align-self: center;
      border: 1px solid var(--border-default); border-radius: 10px;
      background: var(--canvas-subtle); padding: 12px 14px;
    }}
    .hero-visual svg {{ width: 100%; height: auto; display: block; }}
    @media (max-width: 980px) {{
      .hero-visual {{ flex: 1 1 100%; max-width: 420px; }}
    }}
    .hero-avatar {{ width: 72px; height: 72px; border-radius: 12px; border: 1px solid var(--border-default); flex-shrink: 0; }}
    .hero-info {{ flex: 1 1 220px; min-width: 0; max-width: 100%; }}
    .hero-eyebrow {{ margin-bottom: 8px; }}
    .hero-info h1 {{ margin: 0 0 8px; font-size: 26px; font-weight: 600; line-height: 1.25; letter-spacing: -0.02em; }}
    .hero-info p {{ margin: 0 0 14px; font-size: 14.5px; color: var(--fg-muted); max-width: 780px; line-height: 1.55; }}
    .hero-bullets {{ margin: 0 0 18px; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 7px; }}
    .hero-bullets li {{
      font-size: 12px; color: var(--fg-muted); background: var(--canvas-default); border: 1px solid var(--border-default);
      padding: 2px 10px; border-radius: 999px;
    }}
    .hero-actions {{ display: flex; flex-wrap: wrap; gap: 9px; }}
    .hero-stats {{
      display: grid; grid-template-columns: repeat(4, minmax(0, 1fr));
      border-top: 1px solid var(--border-muted); background: var(--hero-stats-bg);
    }}
    .stat-cell {{
      padding: 11px 18px; display: flex; align-items: baseline; gap: 8px;
      border-right: 1px solid var(--border-muted);
      color: inherit; text-decoration: none; transition: background 0.12s ease;
    }}
    .stat-cell:hover {{ background: var(--row-hover); text-decoration: none; color: inherit; }}
    .stat-cell:hover .stat-num {{ color: var(--accent-fg); }}
    .stat-cell:last-child {{ border-right: 0; }}
    .stat-num {{ font-family: var(--mono); font-size: 19px; font-weight: 700; color: var(--fg-default); }}
    .stat-lbl {{ font-size: 12.5px; color: var(--fg-muted); }}

    /* Grids */
    .grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }}
    .grid-4 {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }}

    /* 2. Goal Path Cards (2x2 contextual CTA hubs) */
    .path-card {{
      border: 1px solid var(--border-default); border-radius: 8px; background: var(--canvas-default);
      padding: 20px; display: flex; flex-direction: column; gap: 10px; min-width: 0;
      transition: border-color 0.12s ease;
    }}
    .path-card:hover {{ border-color: #8b949e; }}
    .path-title {{ margin: 0; font-size: 15.5px; font-weight: 600; color: var(--fg-default); display: flex; align-items: center; gap: 8px; }}
    .path-desc {{ margin: 0; font-size: 13px; color: var(--fg-muted); line-height: 1.5; }}
    .path-links {{ display: flex; flex-wrap: wrap; gap: 7px; margin-top: auto; padding-top: 6px; }}
    .path-chip {{
      display: inline-flex; align-items: center; gap: 4px; height: 26px; padding: 0 10px; border-radius: 6px;
      font-size: 12px; font-weight: 500; border: 1px solid var(--border-default); background: var(--canvas-subtle); color: var(--fg-default);
      text-decoration: none;
    }}
    .path-chip:hover {{ border-color: #8b949e; background: var(--btn-hover-bg); text-decoration: none; color: var(--fg-default); }}
    .path-chip-dir {{ border-color: rgba(63, 185, 80, 0.4); color: var(--path-dir-fg); background: rgba(46, 160, 67, 0.1); }}
    .path-chip-dir:hover {{ border-color: #3fb950; background: rgba(46, 160, 67, 0.2); color: var(--path-dir-hover-fg); }}
    .path-chip-di {{ border-color: var(--insider-border); color: var(--pill-accent-fg); background: var(--insider-bg); }}
    .path-chip-di:hover {{ border-color: #58a6ff; background: rgba(56, 139, 253, 0.2); color: var(--path-di-hover-fg); }}

    /* 3. Interactive Web Apps & Roadmap */
    .hub-lessons {{ display:flex; flex-wrap:wrap; gap:6px; margin:12px 0; }}
    .hub-lessons a {{ display:inline-flex; align-items:center; padding:8px 10px; min-height:40px; border:1px solid var(--border-default); color:var(--accent-fg); font-weight:600; font-size:13px; border-radius:6px; }}
    .hub-lessons a:hover {{ background:var(--canvas-subtle); border-color:currentColor; }}
    .featured-box {{
      border: 1px solid var(--border-default); border-radius: 8px; background: var(--canvas-subtle); padding: 20px;
    }}
    .featured-top {{ display: flex; align-items: center; justify-content: space-between; gap: 18px; flex-wrap: wrap; margin-bottom: 14px; }}
    .featured-info {{ flex: 1 1 360px; min-width: 0; }}
    .featured-preview-link {{
      flex: 0 0 290px; display: block; border-radius: 8px; overflow: hidden;
      border: 1px solid var(--border-default); background: var(--canvas-default);
      transition: border-color 0.15s ease, transform 0.15s ease;
    }}
    .featured-preview-link:hover {{ border-color: var(--accent-fg); transform: translateY(-1px); }}
    .featured-preview-img {{ width: 100%; height: auto; display: block; }}
    .featured-top h2 {{ margin: 0 0 6px; font-size: 18px; font-weight: 600; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .featured-top p {{ margin: 0 0 12px; font-size: 13.5px; color: var(--fg-muted); max-width: 760px; }}
    @media (max-width: 820px) {{
      .featured-preview-link {{ flex: 1 1 100%; max-width: 420px; }}
    }}
    .pillar-pills {{ display: flex; flex-wrap: wrap; gap: 7px; margin-bottom: 16px; }}
    .topic-pill {{
      display: inline-flex; align-items: center; gap: 6px; padding: 0 10px; height: 26px; border-radius: 999px;
      background: var(--topic-bg); color: var(--topic-fg); font-size: 12px; font-weight: 500;
      border: 1px solid rgba(56, 139, 253, 0.25); text-decoration: none;
    }}
    .topic-pill:hover {{ background: var(--topic-hover-bg); border-color: var(--topic-hover-bg); color: #ffffff; text-decoration: none; }}
    .pdot {{ width: 8px; height: 8px; border-radius: 50%; display: inline-block; flex-shrink: 0; }}
    .pdot-lg {{ width: 10px; height: 10px; border-radius: 50%; display: inline-block; flex-shrink: 0; }}
    .roadmap-strip {{
      border-top: 1px solid var(--border-default); padding-top: 12px;
      display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
      font-size: 12.5px; color: var(--fg-muted);
    }}
    .roadmap-items {{ display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }}

    /* 2. Deep-Dive Learning Cards (Highlighted right below Hero) */
    .learn-card {{
      border: 1px solid var(--border-default); border-radius: 8px; background: var(--canvas-default);
      padding: 20px; display: flex; flex-direction: column; gap: 12px; min-width: 0; scroll-margin-top: 20px;
    }}
    .learn-card.learn-di {{
      border-top: 2px solid var(--accent-emphasis);
      background: var(--learn-di-bg);
    }}
    .learn-card.learn-ud {{
      border-top: 2px solid var(--attention-fg);
      background: var(--learn-ud-bg);
    }}
    .learn-card h3 {{ margin: 0; font-size: 15.5px; font-weight: 600; display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
    .learn-card p {{ margin: 0; font-size: 13.5px; color: var(--fg-muted); line-height: 1.5; }}
    .learn-pills {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .learn-foot {{ margin-top: auto; padding-top: 4px; }}
    .learn-banner-link {{ display: block; border-radius: 7px; overflow: hidden; border: 1px solid var(--border-default); transition: border-color 0.15s ease; }}
    .learn-banner-link:hover {{ border-color: var(--accent-fg); }}
    .learn-banner {{ width: 100%; height: auto; display: block; }}
    .udemy-list {{ display: grid; grid-template-columns:minmax(0,1fr); gap: 9px; }}
    .ud-btn-left, .ud-btn-left > span {{ min-width:0; overflow-wrap:anywhere }}
    #udemy-list a {{ min-height:48px }}
    .udemy-list .btn {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; height: auto; padding: 7px 12px 7px 7px; white-space: normal; text-align: left; border-left: 3px solid var(--udemy-hl-border); }}
    .ud-btn-left {{ display: flex; align-items: center; gap: 10px; min-width: 0; flex: 1; }}
    .ud-thumb {{ width: 84px; height: 48px; border-radius: 5px; object-fit: cover; flex-shrink: 0; border: 1px solid var(--border-default); display: block; }}
    .ud-btn-right {{ display: inline-flex; align-items: center; gap: 6px; flex-shrink: 0; }}
    .offer-tag {{
      font-size: 11px; font-weight: 600; line-height: 16px; padding: 1px 7px; border-radius: 999px;
      border: 1px solid rgba(63, 185, 80, 0.5); color: var(--path-dir-fg); background: rgba(46, 160, 67, 0.14);
      white-space: nowrap;
    }}

    /* 5. Official Channels (4x2 desktop) */
    .ch-card {{
      border: 1px solid var(--border-default); border-radius: 8px; background: var(--canvas-default);
      padding: 14px 16px; display: flex; flex-direction: column; gap: 6px; min-width: 0; transition: border-color 0.12s ease;
    }}
    .ch-card:hover {{ border-color: #8b949e; text-decoration: none; }}
    .ch-head {{ display: flex; align-items: center; justify-content: space-between; gap: 8px; }}
    .ch-name {{ font-size: 14px; font-weight: 600; color: var(--fg-default); display: inline-flex; align-items: center; gap: 6px; }}
    .ch-handle {{ font-family: var(--mono); font-size: 11.5px; color: var(--accent-fg); word-break: break-word; }}
    .ch-desc {{ margin: 0; font-size: 12.5px; color: var(--fg-muted); line-height: 1.45; }}

    /* Page-specific responsive rules (ALWAYS after base grid rules) */
    @media (max-width: 960px) {{
      .hub-main {{ padding: 16px 16px 40px; }}
      .grid-4 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    }}
    @media (max-width: 640px) {{
      .hero-top {{ padding: 14px; gap: 12px; flex-direction: column; align-items: stretch; }}
      .hero-avatar {{ display: none; }}
      .hero-info {{ flex: 1 1 auto; width: 100%; min-width: 0; }}
      .hero-eyebrow {{ margin-bottom: 5px; }}
      .hero-info h1 {{ font-size: 18.5px; margin-bottom: 6px; line-height: 1.28; }}
      .hero-info p {{ font-size: 13.5px; margin-bottom: 10px; line-height: 1.48; }}
      .hero-bullets {{
        flex-wrap: nowrap; overflow-x: auto; -webkit-overflow-scrolling: touch;
        scrollbar-width: none; margin-bottom: 12px; padding-bottom: 2px; gap: 6px;
        mask-image: linear-gradient(90deg, #000 92%, transparent);
        -webkit-mask-image: linear-gradient(90deg, #000 92%, transparent);
      }}
      .hero-bullets::-webkit-scrollbar {{ display: none; }}
      .hero-bullets li {{ flex-shrink: 0; }}
      .hero-visual {{ flex: 1 1 auto; width: 100%; max-width: 100%; padding: 10px 12px; }}
      .hero-stats {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
      .stat-cell {{ padding: 11px 14px; flex-direction: column; gap: 1px; border-bottom: 1px solid var(--border-muted); }}
      .stat-cell:nth-child(even) {{ border-right: 0; }}
      .stat-cell:nth-last-child(-n+2) {{ border-bottom: 0; }}
      .grid-2, .grid-4 {{ grid-template-columns: 1fr; }}
      .featured-box, .path-card, .learn-card {{ padding: 15px; }}
      .hero-actions .btn, .learn-foot .btn {{
        width: 100%; height: auto; min-height: 42px; padding: 9px 12px;
        white-space: normal; text-align: center; line-height: 1.35; font-size: 13.5px;
      }}
      .ud-thumb {{ width: 72px; height: 42px; }}
      .udemy-list .btn {{ padding: 8px 10px 8px 7px; font-size: 12.5px; }}
      .topic-pill, .path-chip {{ min-height: 36px; padding: 4px 11px; }}
    }}
    @media (max-width: 380px) {{
      .hub-main {{ padding: 12px 10px 32px; }}
      .gh-header-inner {{ padding: 6px 10px; gap: 4px; }}
      .gh-crumb {{ font-size: 12px; gap: 5px; }}
      .gh-theme-btn, .gh-star-btn {{ width: 32px; height: 32px; min-width: 32px; padding: 0 7px; }}
      .seg-control {{ height: 32px; }}
      .seg-control button {{ padding: 0 7px; font-size: 11.5px; }}
      .hero-info h1 {{ font-size: 17.5px; }}
      .hero-actions .btn, .learn-foot .btn {{ font-size: 12.5px; padding: 8px 10px; }}
    }}

    :focus-visible {{ outline: 3px solid var(--accent-fg); outline-offset: 2px; }}
    .btn-insider-solid:hover {{ background: #125bc4; }}
    @media (max-width:960px) {{
      .gh-tabs-inner {{
        display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); align-items:stretch;
        gap:0 4px; height:auto; padding:0 8px; overflow:visible;
      }}
      .gh-tabs-inner .gh-tab {{
        min-width:0; height:auto; min-height:44px; justify-content:center; gap:5px;
        padding:4px 2px; font-size:13px; line-height:1.25; text-align:center; white-space:normal;
        overflow-wrap:anywhere; border-radius:0;
      }}
      .gh-tabs-inner .gh-tab.active {{color:var(--accent-fg); background:var(--canvas-subtle)}}
      .gh-tab .counter {{font-size:11px; line-height:16px; padding:0 5px; flex:none}}
      .gh-tab .ico {{width:14px; height:14px; flex:none}}
      .gh-tab-di, .gh-tab-ud {{font-weight:600}}
      .gh-tab-di,.gh-tab-di .ico {{color:var(--insider-fg)}}
      .gh-tab-ud,.gh-tab-ud .ico {{color:var(--udemy-hl-fg)}}
    }}
    @media (min-width:760px) and (max-width:960px) {{
      .gh-tabs-inner {{grid-template-columns:repeat(6,minmax(0,1fr))}}
    }}
    @media (max-width:399px) {{
      .gh-tabs-inner {{padding:0 4px;gap:0 2px}}
      .gh-tabs-inner .gh-tab {{gap:3px;font-size:12px}}
      .gh-tab .counter {{font-size:10px;padding:0 4px}}
      .gh-tab .ico {{width:12px;height:12px}}
    }}
    @media (max-width:359px) {{
      .gh-tabs-inner .gh-tab .ico {{display:none}}
    }}
    @media (prefers-reduced-motion:reduce) {{ html {{ scroll-behavior:auto; }} * {{ transition:none !important; }} }}

    .hero-top {{ align-items:center; padding:30px; gap:32px; }}
    .hero-info h1 {{ font-size:clamp(25px,3vw,37px); line-height:1.15; letter-spacing:-.035em; max-width:28ch; text-wrap:balance; }}
    .hero-info #hero-p {{ font-size:16px; max-width:64ch; line-height:1.55; margin:12px 0 20px; }}
    .hero-avatar {{ display:none; }}
    .hero-actions {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:12px; }}
    .hero-actions .btn {{ width:100%; height:auto; white-space:normal; }}
    .hero-actions .course {{ display:flex; flex-direction:column; gap:4px; align-items:flex-start; padding:16px; text-align:left; border-radius:10px; line-height:1.35; }}
    .course strong {{ font-size:18px; font-weight:650; }}
    .course small {{ font-size:14px; font-weight:400; color:var(--fg-default); }}
    .course span {{ margin-top:6px; font-size:14px; font-weight:600; }}
    #hero-cta-aw {{ grid-column:1/-1; min-height:43px; font-size:14px; }}
    .hero-visual {{ flex:0 1 320px; }}
    .hero-stats {{ border:1px solid var(--border-default); border-radius:10px; overflow:hidden; margin-bottom:20px; }}
    .hero-bullets {{ justify-content:center; flex-wrap:wrap; margin:18px auto; }}
    @media(max-width:960px) {{
      .hero-visual {{ display:none; }}
      .hero-top {{ padding:20px; }}
      .hero-info {{ flex-basis:100%; }}
    }}
    @media(max-width:620px) {{
      .hero-top {{ padding:16px; }}
      .hero-info #hero-p {{ font-size:14px; margin:10px 0 15px; }}
      .hero-actions {{ grid-template-columns:1fr; gap:9px; }}
      .hero-actions .course {{ padding:12px 14px; gap:3px; }}
      .course strong {{ font-size:17px; }}
      .course span {{ margin-top:3px; }}
      .hero-bullets {{ mask-image:none; }}
      .hero-bullets li {{ white-space:normal; }}
    }}
    #quick,.first-steps{{display:flex;align-items:center;gap:8px;margin:0 0 14px}}
    #quick input[type=search]{{flex:1;min-width:0;width:100%;font:inherit;font-size:16px;border-radius:7px;color:var(--fg-default);border:1px solid var(--border-default);background:var(--canvas-default);padding:9px 12px;height:44px}}
    #quick button{{min-height:44px}}
    .first-steps{{flex-wrap:wrap;column-gap:16px;row-gap:0;font-weight:600;margin:8px 0 0}}
    .first-steps a{{display:inline-flex;align-items:center;min-height:40px;font-size:14px}}
    .hero-info{{min-width:0}}

    #quick{{margin-bottom:0}}
    .hero-info .first-steps{{margin:2px 0 0;gap:0 20px}}
    #learning .grid-2{{align-items:start;gap:10px}}
    #learning .learn-card{{display:block;padding:0;overflow-wrap:anywhere}}
    #learning summary{{cursor:pointer;display:grid;align-items:center;grid-template-columns:1fr auto;padding:14px 16px;list-style:none;gap:3px}}
    #learning summary::-webkit-details-marker{{display:none}}
    #learning summary strong{{font-size:17px}}
    #learning summary span{{grid-row:2;font-weight:500;font-size:14px}}
    #learning summary:after{{content:"+";grid-row:1/3;grid-column:2;font-size:22px}}
    #learning details[open] > summary:after{{content:"−"}}
    #dev-insider summary strong{{color:var(--accent-fg)}}
    #udemy summary strong{{color:var(--attention-fg)}}
    .learn-content{{display:grid;padding:0 16px 16px;gap:12px}}
    .learn-content > h3{{display:none}}
    .learn-content a{{white-space:normal;min-height:44px;height:auto}}
    #about-copy {{line-height:1.55;color:var(--fg-muted);margin:8px 0 12px}}
    #about-review {{white-space:normal;height:auto;min-height:44px;max-width:100%}}
    #dev-insider .learn-content {{gap:0}}
    #dev-insider .di-kicker {{font-size:11px;letter-spacing:.08em;font-weight:650;color:var(--insider-fg);text-transform:uppercase}}
    #dev-insider #di-d {{font-size:17px;font-weight:650;line-height:1.35;color:var(--fg-default);margin:4px 0 12px}}
    .di-actions {{display:grid;grid-template-columns:minmax(0,1fr)}}
    #learning #di-compare summary {{min-height:44px;padding:8px 0;font-weight:600;color:var(--insider-fg);font-size:14px}}
    #learning #di-compare:not([open]) summary:after {{content:"+"}}
    #di-compare p {{margin-bottom:8px}}
    #di-compare {{border-bottom:1px solid var(--border-muted)}}
    #di-select {{font-size:14px;font-weight:600;margin:18px 0 9px}}
    #di-groups {{display:grid;grid-template-columns:1fr 1fr;gap:6px}}
    #di-groups button {{display:flex;align-items:center;gap:7px;cursor:pointer;min-height:44px;background:var(--canvas-subtle);color:var(--fg-default);border:1px solid var(--border-default);border-radius:7px;padding:7px 10px;font:600 13px/1.3 var(--sans);text-align:left}}
    #di-groups svg {{flex:none;color:var(--fg-muted)}}
    #di-groups small {{margin-left:auto;font-size:12px;font-weight:500;color:var(--fg-muted)}}
    #di-groups button:hover {{border-color:var(--insider-border)}}
    #di-groups button[aria-pressed=true] {{border-color:var(--accent-fg);color:var(--insider-fg);background:var(--insider-bg)}}
    #di-groups button[aria-pressed=true] :is(svg,small) {{color:inherit}}
    #di-items {{margin-top:6px}}
    #di-items a {{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:11px 3px;border-bottom:1px solid var(--border-muted);color:var(--insider-fg);line-height:1.4}}
    #di-items b {{font-size:14px;color:var(--fg-default);font-weight:600}}
    #di-items small {{display:block;color:var(--fg-muted);font-size:13px;margin-top:2px}}
    #di-items a:hover {{background:var(--canvas-subtle);text-decoration:none}}
    #di-items a:hover b {{color:var(--insider-fg)}}
    #di-all {{display:flex;align-items:center;justify-content:center;font-weight:550;font-size:13px;margin-top:4px}}
    @media(max-width:460px){{
      #dev-insider .learn-content {{padding:0 12px 4px}}
      #di-groups button {{font-size:12px;padding:6px;gap:4px}}
      .di-actions {{grid-template-columns:1fr;gap:4px}}
      #dev-insider #di-cta {{background:transparent;box-shadow:none;border:0;color:var(--insider-fg)}}
      #di-select {{margin-top:6px}}
    }}
    @media(max-width:360px){{#di-groups svg{{display:none}}}}
    #reading-pick:not([hidden]) {{margin:0 0 12px;padding-bottom:10px;border-bottom:1px solid var(--border-muted)}}
    #reading-pick a {{display:flex;flex-direction:column;justify-content:center;min-height:48px;padding:8px 0;gap:4px;line-height:1.45}}
    #reading-pick span {{color:var(--fg-default);font-size:15px}}
    #reading-pick small {{color:var(--fg-muted);font-size:13px}}
    #reading-pick b {{color:white;background:#165fc8;display:block;padding:12px;border-radius:6px;text-align:center}}
    #reading-pick a:hover b {{background:#124fa8}}
    #reading-pick:not([hidden]) ~ .di-actions {{display:none}}
    #dev-insider #di-cta {{display:flex;align-items:center;justify-content:center;background:var(--canvas-subtle);border:1px solid var(--border-default);color:var(--insider-fg);margin:8px 0}}
    #dev-insider #di-compare[open] + #di-cta {{background:var(--insider-solid-bg,#165fc8);border-color:transparent;color:white}}
    #reading-pick:not([hidden]) ~ #di-d,#reading-pick:not([hidden]) ~ .di-kicker {{display:none}}
    .hub-lessons a span small,#try-now span small {{display:block;font-weight:400;font-size:12px;color:var(--fg-muted);margin-top:3px}}
    {(SCRIPT_DIR / "explore.css").read_text(encoding="utf8")}
    #di-preview,#di-cta{{height:auto;min-height:44px;text-align:center;white-space:normal;padding:10px;line-height:1.4}}
    #learning .ud-btn-left small{{display:block;font-size:13px;color:var(--fg-muted);font-weight:400;line-height:1.4}}
    #learning .ud-btn-left strong{{font-size:14px;line-height:1.4}}
    @media(max-width:480px){{#learning .ud-thumb{{display:none}}}}
    #labs .hub-lessons{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}}
    #labs a{{gap:10px;padding:12px;font-size:15px;min-height:50px}}
    #labs #lab-pick {{ display:block; margin:6px 0 }}
    #labs #try-now {{ width:100%; font-weight:650; border-color:var(--accent-fg) }}
    #weekly {{ color:var(--fg-muted); font-size:13px }}
    #labs summary,#continue-study summary {{ min-height:44px; cursor:pointer; color:var(--accent-fg); padding:10px 0 }}
    #continue-study progress {{ display:block; width:100%; height:8px; accent-color:var(--accent-fg) }}
    #continue-study a {{ display:flex; align-items:center; min-height:44px; padding:8px 0 }}
    #labs a span{{font:600 13px monospace;color:var(--fg-muted)}}
    #labs a b{{margin-left:auto}}
    #lab-intro{{color:var(--fg-muted);font-size:14px;margin:6px 0}}
    @media(max-width:960px){{
      .hero-eyebrow,.hero-stats{{display:none}}
      .gh-header-inner .seg-control,.gh-header-inner .gh-theme-btn{{height:38px}}
      #labs .hub-lessons{{grid-template-columns:1fr}}
      .hero-info #hero-h{{font-size:24px;line-height:1.25}}
      .hero-info #hero-p{{font-size:14px;margin:6px 0 12px}}
      .hero-top{{padding:14px 14px 4px}}
      #learning .section-head{{display:none}}
      #learning summary{{padding:10px 14px}}
      .hub-main .hub-section{{margin-bottom:20px}}
      .hero-info .first-steps a{{font-size:13px}}
    }}
  </style>
</head>
<body id="top">
  {GTM_FRAME}
  <header class="gh-header">
    <div class="gh-header-inner">
      <div class="gh-crumb">
        <a href="{HUB_URL}" id="brand-home" class="gh-brand-link">
          <img class="gh-logo" src="/assets/techcraft-logo.png" alt="TechCraft" />
          <span>techcraft-official</span>
        </a>
        <span class="label-pill" id="hub-pill">Engineering Hub</span>
      </div>
      <div class="gh-header-right">
        <button type="button" class="gh-theme-btn" id="btn-theme" aria-label="Toggle theme" title="Toggle theme"></button>
        <div class="seg-control" role="group" aria-label="Language switch">
          <button type="button" id="btn-en" class="active">EN</button>
          <button type="button" id="btn-vi">VI</button>
        </div>
        <a class="gh-star-btn" href="{GH_AWESOME_REPO_URL}" target="_blank" rel="noopener noreferrer" id="btn-star" aria-label="Star awesome-engineering on GitHub">
          <svg class="ico ico-sm" viewBox="0 0 16 16"><path d="M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z"></path></svg>
          <span id="star-label">Star on GitHub ↗</span>
        </a>
      </div>
    </div>
  </header>

  <nav class="gh-tabs" aria-label="TechCraft navigation">
    <div class="gh-tabs-inner">
      <a class="gh-tab active" id="tab-overview" href="./" aria-current="page">
        <svg class="ico" viewBox="0 0 16 16"><path d="M6.906.664a1.749 1.749 0 0 1 2.187 0l5.25 4.2c.415.332.657.835.657 1.367v7.019A1.75 1.75 0 0 1 13.25 15h-3.5a.75.75 0 0 1-.75-.75V9H7v5.25a.75.75 0 0 1-.75.75h-3.5A1.75 1.75 0 0 1 1 13.25V6.23c0-.531.242-1.034.657-1.366l5.25-4.2Z"></path></svg>
        <span id="tab-overview-lbl">Overview</span>
      </a>
      <a class="gh-tab" id="tab-dir" href="{AWESOME_URL}">
        <svg class="ico" viewBox="0 0 16 16"><path d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"></path></svg>
        <span id="tab-dir-lbl">Directory</span>
        <span class="counter">101</span>
      </a>
      <a class="gh-tab" id="tab-pillars" href="{AWESOME_URL}?tab=pillars">
        <svg class="ico" viewBox="0 0 16 16"><path d="M1 2.5A1.5 1.5 0 0 1 2.5 1h3A1.5 1.5 0 0 1 7 2.5v3A1.5 1.5 0 0 1 5.5 7h-3A1.5 1.5 0 0 1 1 5.5Zm8 0A1.5 1.5 0 0 1 10.5 1h3A1.5 1.5 0 0 1 15 2.5v3A1.5 1.5 0 0 1 13.5 7h-3A1.5 1.5 0 0 1 9 5.5Zm-8 8A1.5 1.5 0 0 1 2.5 9h3A1.5 1.5 0 0 1 7 10.5v3A1.5 1.5 0 0 1 5.5 15h-3A1.5 1.5 0 0 1 1 13.5Zm8 0A1.5 1.5 0 0 1 10.5 9h3a1.5 1.5 0 0 1 1.5 1.5v3a1.5 1.5 0 0 1-1.5 1.5h-3A1.5 1.5 0 0 1 9 13.5Z"></path></svg>
        <span id="tab-pil-lbl">Pillars</span>
        <span class="counter">8</span>
      </a>
      <a class="gh-tab gh-tab-org" href="https://github.com/techcraft-official" target="_blank" rel="noopener noreferrer">
        <svg class="ico" viewBox="0 0 16 16"><path d="M8 0c4.42 0 8 3.58 8 8a8.013 8.013 0 0 1-5.45 7.59c-.4.08-.55-.17-.55-.38 0-.27.01-1.13.01-2.2 0-.75-.25-1.23-.54-1.48 1.78-.2 3.65-.88 3.65-3.95 0-.88-.31-1.59-.82-2.15.08-.2.36-1.02-.08-2.12 0 0-.67-.22-2.2.82-.64-.18-1.32-.27-2-.27-.68 0-1.36.09-2 .27-1.53-1.03-2.2-.82-2.2-.82-.44 1.1-.16 1.92-.08 2.12-.51.56-.82 1.28-.82 2.15 0 3.06 1.86 3.75 3.64 3.95-.23.2-.44.55-.51 1.07-.46.21-1.61.55-2.33-.66-.15-.24-.6-.83-1.23-.82-.67.01-.27.38.01.53.34.19.73.9.82 1.13.16.45.68 1.31 2.69.94 0 .67.01 1.3.01 1.49 0 .21-.15.45-.55.38A7.995 7.995 0 0 1 0 8c0-4.42 3.58-8 8-8Z"></path></svg>
        <span id="tab-org-lbl">GitHub Org ↗</span>
      </a>
      <a class="gh-tab gh-tab-di" href="{MEMBERSHIP_URL}" target="_blank" rel="noopener noreferrer">
        <svg class="ico" viewBox="0 0 16 16"><path d="M0 1.75A.75.75 0 0 1 .75 1h4.253c1.227 0 2.317.59 3 1.501A3.743 3.743 0 0 1 11.006 1h4.245a.75.75 0 0 1 .75.75v10.5a.75.75 0 0 1-.75.75h-4.507a2.25 2.25 0 0 0-1.591.659l-.622.621a.75.75 0 0 1-1.06 0l-.622-.621A2.25 2.25 0 0 0 5.258 13H.75a.75.75 0 0 1-.75-.75Z"></path></svg>
        <span id="tab-di-lbl">Dev Insider ↗</span>
      </a>
      <a class="gh-tab gh-tab-ud" id="tab-udemy" href="#udemy">
        <svg class="ico" viewBox="0 0 16 16"><path d="M8 0a8 8 0 1 1 0 16A8 8 0 0 1 8 0ZM1.5 8a6.5 6.5 0 1 0 13 0 6.5 6.5 0 0 0-13 0Zm4.879-2.773 4.264 2.559a.25.25 0 0 1 0 .428l-4.264 2.559A.25.25 0 0 1 6 10.559V5.442a.25.25 0 0 1 .379-.215Z"></path></svg>
        <span id="tab-udemy-lbl">Udemy Courses</span>
        <span class="counter">4</span>
      </a>
    </div>
  </nav>

  <main class="hub-main">
    <!-- 1. Product Ecosystem Hero -->
    <section class="hub-section hero-box">
      <div class="hero-top">
        <img class="hero-avatar" src="/assets/techcraft-logo.png" alt="TechCraft" />
        <div class="hero-info">
          <div class="hero-eyebrow">
            <span class="label-pill label-pill-accent" id="hero-eyebrow">TechCraft Official Ecosystem</span>
          </div>
          <h1 id="hero-h">{"Học Backend và Database qua sự cố thực tế" if language == "vi" else "Learn backend and databases through production incidents"}</h1>
          <p id="hero-p">{description}</p>
          <form id="quick" role="search" action="{AWESOME_URL}" method="get">
            <input type="hidden" name="lang" value="en">
            <input type="hidden" name="utm_source" disabled>
            <input name="q" type="search" maxlength="120" required aria-label="Search lessons" placeholder="API timeout, Redis, SQL…" />
            <button class="btn btn-primary">Search</button>
          </form>
          <div class="first-steps">
            <a id="hero-cta-aw" href="{AWESOME_URL}">101 repos →</a>
            <a id="all-paths" href="{AWESOME_URL}topics/">18 paths →</a>
          </div>
        </div>
        <div class="hero-visual" aria-hidden="true">
          <svg viewBox="0 0 268 184" fill="none" xmlns="http://www.w3.org/2000/svg">
            <text x="2" y="13" fill="var(--fg-muted)" font-family="ui-monospace, monospace" font-size="10" font-weight="600">LEARNING PATH · 3 LAYERS</text>
            <rect x="0" y="24" width="268" height="40" rx="7" fill="var(--canvas-default)" stroke="var(--success-fg)" stroke-opacity="0.7" stroke-width="1.2"/>
            <rect x="10" y="34" width="6" height="20" rx="3" fill="var(--success-fg)"/>
            <text x="24" y="42" fill="var(--fg-default)" font-family="-apple-system, Segoe UI, sans-serif" font-size="11.5" font-weight="700">1. GitHub Open-Source (Free)</text>
            <text x="24" y="56" fill="var(--fg-muted)" font-family="-apple-system, Segoe UI, sans-serif" font-size="9.5">6 core repos · 101 curated repos</text>
            <path d="M134 64v13" stroke="var(--accent-fg)" stroke-width="1.6" stroke-linecap="round"/>
            <path d="M130 73l4 5 4-5" stroke="var(--accent-fg)" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
            <rect x="0" y="79" width="268" height="40" rx="7" fill="var(--insider-bg)" stroke="var(--accent-fg)" stroke-opacity="0.8" stroke-width="1.2"/>
            <rect x="10" y="89" width="6" height="20" rx="3" fill="var(--accent-fg)"/>
            <text x="24" y="97" fill="var(--insider-fg)" font-family="-apple-system, Segoe UI, sans-serif" font-size="11.5" font-weight="700">2. Dev Insider (Patreon)</text>
            <text x="24" y="111" fill="var(--fg-muted)" font-family="-apple-system, Segoe UI, sans-serif" font-size="9.5">18 topics · Free sample</text>
            <path d="M134 119v13" stroke="var(--attention-fg)" stroke-width="1.6" stroke-linecap="round"/>
            <path d="M130 128l4 5 4-5" stroke="var(--attention-fg)" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
            <rect x="0" y="134" width="268" height="40" rx="7" fill="var(--udemy-hl-bg)" stroke="var(--attention-fg)" stroke-opacity="0.8" stroke-width="1.2"/>
            <rect x="10" y="144" width="6" height="20" rx="3" fill="var(--attention-fg)"/>
            <text x="24" y="152" fill="var(--udemy-hl-fg)" font-family="-apple-system, Segoe UI, sans-serif" font-size="11.5" font-weight="700">3. Udemy Video Courses</text>
            <text x="24" y="166" fill="var(--fg-muted)" font-family="-apple-system, Segoe UI, sans-serif" font-size="9.5">4 in Vietnamese · Payment also in English</text>
          </svg>
        </div>
      </div>
    </section>

    <!-- 2. Deep-Dive Learning Ecosystem (Dev Insider + Udemy — prime spot right below Hero) -->
    <section class="hub-section" id="learning">
      <div class="section-head">
        <h2 class="section-h" id="learn-h">Deep-Dive Learning Ecosystem</h2>
      </div>
      <div class="grid-2">
        <details class="learn-card learn-di" id="dev-insider">
          <summary><strong>Dev Insider</strong><span id="hero-read">Preview articles</span></summary>
          <div class="learn-content">
          <div id="reading-pick" hidden></div>
          <span class="di-kicker">Backend Internals · P01</span>
          <p id="di-d">How does a request travel through a server?</p>
          <div class="di-actions">
            <a class="btn btn-insider-solid" id="di-preview" href="https://www.patreon.com/posts/155821288?collection=2114789" target="_blank" rel="noopener noreferrer">Read free lesson (VI) ↗</a>
          </div>
          <details id="open-example"></details>
          <details id="di-compare"><summary id="di-compare-h">What does membership add?</summary><p id="di-public"></p><p id="di-paid"></p></details>
          <a class="btn" id="di-cta" href="{DI_HOME_URL}" target="_blank" rel="noopener noreferrer">Membership ↗</a>
          <div id="di-select">What do you want to learn?</div>
          <div id="di-groups" role="group" aria-labelledby="di-select"></div>
          <div id="di-items" aria-live="polite" aria-atomic="true"></div>
          <a id="di-all" href="https://www.patreon.com/c/techcraft_official/collections" target="_blank" rel="noopener noreferrer">View all collections on Patreon ↗</a>
        </div>
      </details>
      <details class="learn-card learn-ud" id="udemy">
          <summary><strong>Udemy</strong><span id="hero-watch">4 video courses</span></summary>
          <div class="learn-content">
          <h3><span id="ud-h">Structured Video Courses</span> <span class="label-pill label-pill-planned" id="ud-badge">Udemy · Vietnamese</span> <span class="label-pill label-pill-offer" id="ud-offer-badge">4 courses</span></h3>
          <p id="ud-d">Tap a course title for its syllabus and price. Expand a question to preview a problem. Payment System is also available in English.</p>
          <div class="udemy-list" id="udemy-list"></div>
          </div>
        </details>
      </div>
    </section>

    <section class="hub-section" id="continue-study" hidden></section>
    <section class="hub-section" id="labs">
      <h2 class="section-h">Engineering Playgrounds</h2>
      <p id="lab-intro"></p>
      <strong id="weekly">{"Thử thách tuần này" if language=="vi" else "This week’s challenge"}</strong>
      <div class="hub-lessons" id="lab-pick">{lab_links[0]}</div>
      <details><summary id="lab-more">{len(lab_links)-1} {"thử thách khác" if language=="vi" else "more challenge" if len(lab_links)==2 else "more challenges"}</summary>
        <div id="lab-list" class="hub-lessons">{"".join(lab_links[1:])}</div>
      </details>
      <div class="hub-lessons" id="practice-list">
        <a href="https://github.com/techcraft-official/production-incident-handbook/blob/main/production-failure-labs/{repo_readme}">Production Failure Labs</a>
        <a href="https://github.com/techcraft-official/system-design-visualized/blob/main/engineering-decision-records/{repo_readme}">Engineering Decision Records</a>
        <a href="https://github.com/techcraft-official/backend-engineering-roadmap/blob/main/backend-interview-scenarios/{repo_readme}">Backend Interview Scenarios</a>
      </div>
    </section>
    <!-- 3. Choose by Engineering Goal (4 contextual CTA cards) -->
      <div class="hero-stats">
        <a class="stat-cell" id="st-lnk-1" href="{AWESOME_URL}"><span class="stat-num">101</span><span class="stat-lbl" id="st-1">Curated GitHub Repos</span></a>
        <a class="stat-cell" id="st-lnk-2" href="{AWESOME_URL}?tab=pillars"><span class="stat-num">8</span><span class="stat-lbl" id="st-2">Engineering Pillars</span></a>
        <a class="stat-cell" id="st-lnk-3" href="#paths"><span class="stat-num">6</span><span class="stat-lbl" id="st-3">Core Open-Source Repos</span></a>
        <a class="stat-cell" id="st-lnk-4" href="#channels"><span class="stat-num">8</span><span class="stat-lbl" id="st-4">Official Channels</span></a>
      </div>
    <section class="hub-section" id="paths">
      <div class="section-head">
        <h2 class="section-h" id="paths-h">Start by Your Engineering Goal</h2>
        <a class="section-lnk" id="paths-org-lnk" href="{GH_ORG_URL}" target="_blank" rel="noopener noreferrer">Browse all 6 Open-Source repos on GitHub Org ↗</a>
      </div>
      <div id="case-routes"></div>
      <aside id="proof">
        <h3 id="proof-title"></h3><p id="proof-facts"></p>
        <details><summary id="proof-toggle"></summary>
          <p id="proof-result"></p>
          <code>python -X utf8 labs.py all --lang {language}</code>
          <a id="proof-code" href="https://github.com/techcraft-official/production-incident-handbook/tree/main/production-failure-labs" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
          <a id="proof-review" href="{GH_AWESOME_REPO_URL}/blob/main/REVIEW.md" target="_blank" rel="noopener noreferrer">Review ↗</a>
        </details>
      </aside>
      <details><summary id="all-topics">More resources by discipline</summary>
      <div class="grid-2" id="paths-grid"></div></details>
    </section>

    <!-- 4. Interactive Web Apps & Planned Tools -->
    <section class="hub-section featured-box" id="apps">
      <div class="featured-top">
        <div class="featured-info">
          <h2>
            <svg class="ico" viewBox="0 0 16 16" style="color:var(--accent-fg);"><path d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"></path></svg>
            <span id="feat-h">Awesome Engineering Directory</span>
            <span class="label-pill">Live · 101 Repos</span>
          </h2>
          <p id="feat-p">A production-first directory of 101 vetted GitHub repositories across 8 engineering pillars — each paired with a concrete &ldquo;Start Here&rdquo; path and a real-world thought experiment. Jump straight into any pillar below:</p>
          <div class="hub-lessons">
            <a data-lesson="system-design-primer" href="{AWESOME_URL}repo/system-design-primer/">Cache invalidation →</a>
            <a data-lesson="bustub" href="{AWESOME_URL}repo/bustub/">Buffer pool →</a>
            <a data-lesson="opentelemetry-demo" href="{AWESOME_URL}repo/opentelemetry-demo/">Tracing →</a>
            <a id="feat-paths" href="{AWESOME_URL}topics/">All 18 paths →</a>
          </div>
          <a class="btn btn-primary" id="feat-open-btn" href="https://techcraft-official.github.io/awesome-engineering/">Open Directory →</a>
        </div>
        <a class="featured-preview-link" id="feat-preview-lnk" href="https://techcraft-official.github.io/awesome-engineering/">
          <img class="featured-preview-img" src="/assets/preview-directory.svg" alt="Awesome Engineering Directory preview" loading="lazy" />
        </a>
      </div>
      <div class="pillar-pills" id="pillar-links"></div>
      <div class="roadmap-strip">
        <span id="rm-label">Practice now</span>
        <div class="roadmap-items">
          <a class="label-pill" id="rm-1" href="/playgrounds/connection-pool/{language}/">Connection pool</a>
          <a class="label-pill" id="rm-2" href="/playgrounds/index-scan/{language}/">Index cost</a>
          <a class="label-pill" id="rm-3" href="/playgrounds/load-balancer/{language}/">Load balancing</a>
        </div>
      </div>
    </section>

    <section class="hub-section" id="method">
      <h2 class="section-h" id="method-heading">How TechCraft builds a lesson</h2>
      <p id="method-text">Read the source, change a constraint and test when the design fails.</p>
      <div class="first-steps">
        <a id="method-feedback" href="https://github.com/techcraft-official/awesome-engineering/blob/main/CONTRIBUTING.md">Suggest a correction ↗</a>
        <a id="method-history" href="https://github.com/techcraft-official/awesome-engineering/commits/main/">Update history ↗</a>
      </div>
    </section>
    <!-- 5. 8 Official Channels (4x2) -->
          <ul class="hero-bullets">
            <li>Truth &gt; Virality</li>
            <li>Understanding &gt; Memorization</li>
            <li>Decision Making &gt; Definitions</li>
            <li>Production &gt; Theory</li>
            <li>Long-term Thinking &gt; Short-term Trends</li>
          </ul>
    <section class="hub-section" id="about-techcraft">
      <h2 id="about-h" class="section-h">About TechCraft</h2>
      <p id="about-copy">TechCraft writes engineering exercises based on open-source projects.</p>
      <a class="btn" id="about-review" href="{GH_AWESOME_REPO_URL}/blob/main/REVIEW.en.md" target="_blank" rel="noopener noreferrer">How we review resources and 7 free templates ↗</a>
    </section>

    <section class="hub-section" id="channels" style="margin-bottom:0;">
      <div class="section-head">
        <h2 class="section-h" id="ch-h">Official Channels — Follow TechCraft Everywhere</h2>
      </div>
      <div class="grid-4" id="ch-grid"></div>
    </section>
  </main>

  <footer class="gh-footer">
    <div class="gh-footer-left">
      <img src="/assets/techcraft-logo.png" alt="TechCraft" />
      <span>© 2026 TechCraft · Engineering Education Platform · Truth &gt; Virality</span>
    </div>
    <div class="gh-footer-links">
      <a href="{HUB_URL}" id="ft-overview">Overview</a>
      <a href="{AWESOME_URL}" id="ft-dir">Directory</a>
      <a href="{AWESOME_URL}?tab=pillars" id="ft-pillars">Pillars</a>
      <a href="{GH_ORG_URL}" target="_blank" rel="noopener noreferrer">GitHub Org</a>
      <a href="https://www.youtube.com/@TechCraftOfficial?source=github" target="_blank" rel="noopener noreferrer">YouTube</a>
      <a href="https://www.facebook.com/techcraft.official?source=github" target="_blank" rel="noopener noreferrer">Facebook</a>
      <a href="{MEMBERSHIP_URL}" target="_blank" rel="noopener noreferrer">Dev Insider ↗</a>
      <a href="#udemy" id="ft-udemy">Udemy Courses</a>
    </div>
  </footer>

  <script>
    (function () {{
      const HUB_URL = "{HUB_URL}";
      const AWESOME_URL = "{AWESOME_URL}";

      function resolveInitialLang() {{
        const q = (location.pathname.match(/^[/](vi|en)[/]?$/)?.[1] || new URLSearchParams(window.location.search).get("lang") || "").toLowerCase();
        if (q === "vi" || q === "en") {{
          try {{ localStorage.setItem("tc_lang", q); }} catch (_) {{}}
          return q;
        }}
        try {{
          const saved = localStorage.getItem("tc_lang");
          if (saved === "vi" || saved === "en") return saved;
        }} catch (_) {{}}
        return navigator.language.toLowerCase().startsWith("vi") ? "vi" : "en";
      }}

      const PILLARS = [
        {{ id: "system-design", color: "#3178c6", en: "System Design (12)", vi: "System Design (12)" }},
        {{ id: "database-caching", color: "#336791", en: "Databases (7)", vi: "Database (7)" }},
        {{ id: "backend-api-security", color: "#3fb950", en: "Backend & API (15)", vi: "Backend & API (15)" }},
        {{ id: "reliability-sre-testing", color: "#f78166", en: "SRE & Testing (6)", vi: "SRE & Testing (6)" }},
        {{ id: "devops-cloud-linux", color: "#e3b341", en: "DevOps & Linux (16)", vi: "DevOps & Linux (16)" }},
        {{ id: "clean-code-internals", color: "#a371f7", en: "Clean Code (20)", vi: "Clean Code (20)" }},
        {{ id: "cs-roadmap-career", color: "#58a6ff", en: "CS & Career (12)", vi: "CS & Lộ trình (12)" }},
        {{ id: "ai-engineering", color: "#ec6cb9", en: "AI & LLMs (13)", vi: "AI & LLMs (13)" }},
      ];

      const GOAL_PATHS = [
        {{
          color: "#3fb950",
          en: "Backend & API Internals",
          vi: "Backend & API Internals",
          descEn: "Build rock-solid server fundamentals: HTTP, timeouts, connection pools, auth & API design.",
          descVi: "Nắm chắc nền tảng server thực chiến: HTTP, timeout, connection pool, bảo mật & thiết kế API.",
          links: [
            {{ kind: "gh", url: "{GH_ORG_URL}/backend-engineering-roadmap", en: "Roadmap (GitHub) ↗", vi: "Lộ trình (GitHub) ↗" }},
            {{ kind: "dir", cat: "backend-api-security", en: "15 Backend Repos →", vi: "15 Repo Backend →" }},
            {{ kind: "di", url: "https://www.patreon.com/collection/2114789", en: "Dev Insider: Backend ↗", vi: "Dev Insider: Backend ↗" }},
            {{ kind: "ud", url: "https://dub.sh/backend-udemy", en: "Udemy: Backend ↗", vi: "Udemy: Backend ↗" }},
          ],
        }},
        {{
          color: "#336791",
          en: "Database & Caching",
          vi: "Database & Caching",
          descEn: "Understand B+Trees, MVCC, WAL, Isolation Levels, EXPLAIN plans, Redis & zero-downtime migrations.",
          descVi: "Hiểu bản chất B+Tree, MVCC, WAL, Isolation Level, EXPLAIN, Redis và migration không downtime.",
          links: [
            {{ kind: "gh", url: "{GH_ORG_URL}/database-internals", en: "Database Internals (GitHub) ↗", vi: "Database Internals (GitHub) ↗" }},
            {{ kind: "dir", cat: "database-caching", en: "7 Database Repos →", vi: "7 Repo Database →" }},
            {{ kind: "di", url: "https://www.patreon.com/collection/2115129", en: "Dev Insider: DB Internals ↗", vi: "Dev Insider: DB Internals ↗" }},
            {{ kind: "ud", url: "https://dub.sh/database-udemy", en: "Udemy: DB Internals ↗", vi: "Udemy: DB Internals ↗" }},
            {{ kind: "ud", url: "https://dub.sh/db-design-udemy", en: "Udemy: Prod DB Design ↗", vi: "Udemy: Prod DB Design ↗" }},
          ],
        }},
        {{
          color: "#3178c6",
          en: "System Design & Distributed Systems",
          vi: "System Design & Hệ thống phân tán",
          descEn: "Visual Mermaid architectures, scaling trade-offs, Outbox/CDC, Idempotency & resilience patterns.",
          descVi: "Sơ đồ kiến trúc Mermaid, bảng đánh đổi khi scale, Outbox/CDC, Idempotency và pattern chịu lỗi.",
          links: [
            {{ kind: "gh", url: "{GH_ORG_URL}/system-design-visualized", en: "System Design Visualized ↗", vi: "System Design Visualized ↗" }},
            {{ kind: "gh", url: "{GH_ORG_URL}/distributed-systems-patterns", en: "Distributed Patterns ↗", vi: "Distributed Patterns ↗" }},
            {{ kind: "dir", cat: "system-design", en: "12 System Design Repos →", vi: "12 Repo System Design →" }},
            {{ kind: "di", url: "https://www.patreon.com/collection/2451327", en: "Dev Insider: Data Arch ↗", vi: "Dev Insider: Data Arch ↗" }},
            {{ kind: "ud", get url() {{ return lang === "en" ? "{PAYMENT_EN}" : "{PAYMENT_URL}"; }}, en: "Udemy: Payment System (EN) ↗", vi: "Udemy: Payment System ↗" }},
          ],
        }},
        {{
          color: "#f78166",
          en: "Production Incidents, SRE & DevOps",
          vi: "Sự cố Production, SRE & DevOps",
          descEn: "Calm on-call diagnosis with 8 incident playbooks, SQL/K8s/Redis cheatsheets & observability.",
          descVi: "Chẩn đoán sự cố có căn cứ với 8 playbook on-call, cheat sheet SQL/K8s/Redis và observability.",
          links: [
            {{ kind: "gh", url: "{GH_ORG_URL}/production-incident-handbook", en: "Incident Handbook ↗", vi: "Incident Handbook ↗" }},
            {{ kind: "gh", url: "{GH_ORG_URL}/engineering-cheatsheets", en: "Cheatsheets ↗", vi: "Cheatsheets ↗" }},
            {{ kind: "dir", cat: "reliability-sre-testing", en: "6 SRE & Testing Repos →", vi: "6 Repo SRE & Testing →" }},
            {{ kind: "di", url: "https://www.patreon.com/collection/2489303", en: "Dev Insider: Prod DB Design ↗", vi: "Dev Insider: Prod DB Design ↗" }},
          ],
        }},
      ];

      const UDEMY = [
        {{ url: "https://dub.sh/backend-udemy",
           thumb: "/assets/thumb-udemy-backend.svg",
           title: "Backend Engineering", vi: "API chậm dù CPU thấp. Đo gì trước?", en: "Slow API, low CPU. What do you measure first? · VI" }},
        {{ url: "https://dub.sh/database-udemy",
           thumb: "/assets/thumb-udemy-db-internals.svg",
           title: "Database Internals", vi: "Một câu SQL đi từ truy vấn đến dữ liệu thế nào?", en: "How does SQL reach the stored data? · VI" }},
        {{ url: "https://dub.sh/db-design-udemy",
           thumb: "/assets/thumb-udemy-db-design.svg",
           title: "Production Database Design", vi: "Hai khách cùng đặt ghế cuối. Làm sao tránh bán trùng?", en: "How do you prevent a double booking? · VI" }},
        {{ get url() {{ return lang === "en" ? "{PAYMENT_EN}" : "{PAYMENT_URL}"; }},
           thumb: "/assets/thumb-udemy-payment.svg",
           title: "Payment System", vi: "Giao dịch timeout. Thử lại có trừ tiền hai lần?", en: "Can a retry charge a buyer twice? · English" }},
      ];

      const CHANNELS = [
        {{ name: "GitHub", handle: "techcraft-official", url: "{GH_ORG_URL}", color: "var(--fg-default)",
           en: "Open-source roadmaps, Mermaid diagrams, incident playbooks & curated directory.",
           vi: "Kho mã nguồn mở: lộ trình học, sơ đồ kiến trúc, playbook sự cố & danh bạ 101 repo." }},
        {{ name: "Patreon · Dev Insider", handle: "techcraft_official", url: "{DI_HOME_URL}", color: "#f78166",
           en: "Explore 18 topics in Vietnamese, from backend internals to payment systems. Start with a free lesson.",
           vi: "18 chủ đề từ cách server xử lý request đến thiết kế thanh toán. Bắt đầu với bài miễn phí." }},
        {{ name: "YouTube", handle: "@TechCraftOfficial", url: "https://www.youtube.com/@TechCraftOfficial?source=github", color: "#ff4e45",
           en: "Long-form visual explanations and concise Shorts on backend, databases & system design.",
           vi: "Video giải thích trực quan chuyên sâu & Shorts ngắn về Backend, Database và System Design." }},
        {{ name: "Facebook Page", handle: "techcraft.official", url: "https://www.facebook.com/techcraft.official?source=github", color: "#58a6ff",
           en: "Production case studies, mental models, GitHub spotlights & approachable dev discussions.",
           vi: "Case study Production, tư duy hệ thống, chia sẻ repo GitHub & nội dung dễ tiếp cận mọi level." }},
        {{ name: "TikTok", handle: "@techcraft.official", url: "https://www.tiktok.com/@techcraft.official", color: "#ec6cb9",
           en: "60-second engineering breakdowns, real bug stories & crisp backend trade-offs.",
           vi: "Video 60 giây cô đọng về bản chất backend, lỗi Production thực tế và trade-off thiết kế." }},
        {{ name: "Instagram", handle: "@techcraft7.official", url: "https://www.instagram.com/techcraft7.official/", color: "#d2a8ff",
           en: "Visualized architecture carousels, quick checklists & Reels for rapid daily revision.",
           vi: "Carousel kiến trúc trực quan, checklist tra cứu nhanh và Reels ôn lại kiến thức mỗi ngày." }},
        {{ name: "Threads", handle: "@techcraft7.official", url: "https://www.threads.com/@techcraft7.official", color: "#8b949e",
           en: "Daily production questions, architectural debates & sharp senior-engineer reflections.",
           vi: "Câu hỏi tình huống Production, tranh luận kiến trúc và góc nhìn ngắn gọn hằng ngày." }},
        {{ name: "LinkedIn", handle: "techcraft-vn", url: "https://www.linkedin.com/in/techcraft-vn/", color: "#3178c6",
           en: "System design decisions, engineering leadership & sustainable software career growth.",
           vi: "Phân tích quyết định kiến trúc, tư duy Senior/Lead và phát triển sự nghiệp kỹ thuật bền vững." }},
      ];

      const UI = {{
        en: {{
          docTitle: "TechCraft — Engineering Education Hub",
          hubPill: "Engineering Hub",
          starLabel: "Star on GitHub ↗",
          tabOverview: "Overview",
          tabDir: "Directory",
          tabPil: "Pillars",
          tabOrg: "GitHub Org ↗",
          tabDi: "Dev Insider ↗",
          tabUdemy: "Udemy",
          heroEyebrow: "TechCraft  /  Engineering",
          heroH: "Learn backend and database design through production cases",
          heroP: "Search 101 practical exercises or choose a learning format below.",
          heroCtaAw: "Explore 101 free repository guides →",
          heroCtaDi: "Choose a series · Free previews ↓",
          st1: "Curated GitHub Repos",
          st2: "Engineering Pillars",
          st3: "Core Open-Source Repos",
          st4: "Official Channels",
          pathsH: "Start by Your Engineering Goal",
          pathsOrgLnk: "Browse all 6 Open-Source repos on GitHub Org ↗",
          featH: "Awesome Engineering Directory",
          featP: "101 free exercises across 18 learning paths. Try a scenario below and compare your answer with TechCraft’s approach.",
          featOpen: "Open Directory →",
          rmLabel: "Practice now",
          rm1: "Connection pool",
          rm2: "Index cost",
          rm3: "Load balancing",
          learnH: "Deep-Dive Learning Ecosystem",
          udH: "Structured Video Courses",
          udBadge: "Udemy · Vietnamese",
          udOfferBadge: "4 courses",
          udOfferTag: "View",
          udD: "Tap a course title for its syllabus and price. Expand a question to preview a problem. Payment System is also available in English.",
          chH: "Official Channels — Follow TechCraft Everywhere",
          ftOverview: "Overview",
          ftDir: "Directory",
          ftPillars: "Pillars",
          ftUdemy: "Udemy Courses",
        }},
        vi: {{
          docTitle: "TechCraft — Hệ sinh thái Giáo dục Kỹ thuật",
          hubPill: "Engineering Hub",
          starLabel: "Star trên GitHub ↗",
          tabOverview: "Tổng quan",
          tabDir: "Danh bạ",
          tabPil: "Trụ cột",
          tabOrg: "GitHub Org ↗",
          tabDi: "Dev Insider ↗",
          tabUdemy: "Udemy",
          heroEyebrow: "TechCraft  /  Kỹ thuật phần mềm",
          heroH: "Học Backend và Database qua sự cố thực tế",
          heroP: "Tìm trong 101 bài thực hành hoặc chọn cách học bên dưới.",
          heroCtaAw: "Khám phá 101 repo miễn phí →",
          heroCtaDi: "Chọn series đọc thử miễn phí ↓",
          st1: "Repo GitHub tuyển chọn",
          st2: "Trụ cột kỹ thuật",
          st3: "Kho mã nguồn mở gốc",
          st4: "Kênh chính thức",
          pathsH: "Chọn theo bài toán của bạn",
          pathsOrgLnk: "Xem trọn bộ 6 repo mã nguồn mở trên GitHub Org ↗",
          featH: "Danh bạ Awesome Engineering",
          featP: "101 bài tập miễn phí theo 18 lộ trình. Chọn một tình huống, tự giải rồi mở gợi ý của TechCraft.",
          featOpen: "Mở danh bạ →",
          rmLabel: "Thử ngay",
          rm1: "Pool kết nối",
          rm2: "Chi phí index",
          rm3: "Cân bằng tải",
          learnH: "Hệ sinh thái học chuyên sâu",
          udH: "Khóa học Video trọn bộ",
          udBadge: "Udemy · Tiếng Việt",
          udOfferBadge: "4 khóa học",
          udOfferTag: "Xem khóa",
          udD: "Chạm tên khóa để xem giáo trình và học phí. Mở câu hỏi bên dưới để xem ví dụ. Payment System có thêm bản tiếng Anh.",
          chH: "Hệ sinh thái 8 kênh chính thức của TechCraft",
          ftOverview: "Tổng quan",
          ftDir: "Danh bạ",
          ftPillars: "Trụ cột",
          ftUdemy: "Khóa học Udemy",
        }},
      }};

      const el = (id) => document.getElementById(id);
      const esc = (s) => String(s || "").replace(/[&<>"']/g, m => ({{ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }}[m]));

      const ICO_SUN = `<svg class="ico ico-sm" viewBox="0 0 16 16"><path d="M8 12a4 4 0 1 1 0-8 4 4 0 0 1 0 8Zm0-1.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Zm5.657-8.157a.75.75 0 0 1 0 1.061l-1.061 1.06a.749.749 0 0 1-1.275-.326.749.749 0 0 1 .215-.734l1.06-1.06a.75.75 0 0 1 1.06 0Zm-9.193 9.193a.75.75 0 0 1 0 1.06l-1.06 1.061a.75.75 0 1 1-1.061-1.06l1.06-1.061a.75.75 0 0 1 1.061 0ZM8 0a.75.75 0 0 1 .75.75v1.5a.75.75 0 0 1-1.5 0V.75A.75.75 0 0 1 8 0ZM3 8a.75.75 0 0 1-.75.75H.75a.75.75 0 0 1 0-1.5h1.5A.75.75 0 0 1 3 8Zm13 0a.75.75 0 0 1-.75.75h-1.5a.75.75 0 0 1 0-1.5h1.5A.75.75 0 0 1 16 8Zm-8 5a.75.75 0 0 1 .75.75v1.5a.75.75 0 0 1-1.5 0v-1.5A.75.75 0 0 1 8 13Zm3.536-1.464a.75.75 0 0 1 1.06 0l1.061 1.06a.75.75 0 0 1-1.06 1.061l-1.061-1.06a.75.75 0 0 1 0-1.061ZM2.343 2.343a.75.75 0 0 1 1.061 0l1.06 1.061a.751.751 0 0 1-.018 1.042.751.751 0 0 1-1.042.018l-1.06-1.06a.75.75 0 0 1 0-1.06Z"></path></svg>`;
      const ICO_MOON = `<svg class="ico ico-sm" viewBox="0 0 16 16"><path d="M9.598 1.591a.749.749 0 0 1 .785-.175 7.001 7.001 0 1 1-8.967 8.967.75.75 0 0 1 .961-.96 5.5 5.5 0 0 0 7.046-7.046.75.75 0 0 1 .175-.786Zm1.616 1.945a7 7 0 0 1-7.678 7.678 5.499 5.499 0 1 0 7.678-7.678Z"></path></svg>`;
      let theme = document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark";
      function applyTheme() {{
        document.documentElement.setAttribute("data-theme", theme);
        const btn = document.getElementById("btn-theme");
        if (!btn) return;
        const isDark = theme === "dark";
        const label = lang === "vi"
          ? (isDark ? "Chuyển sang chế độ Sáng" : "Chuyển sang chế độ Tối")
          : (isDark ? "Switch to Light mode" : "Switch to Dark mode");
        btn.innerHTML = isDark ? ICO_SUN : ICO_MOON;
        btn.setAttribute("aria-label", label);
        btn.setAttribute("title", label);
      }}

      let lang = resolveInitialLang();
      const currentRepo = () => prior?.repo || null;
      {ANALYTICS}
      function product(a) {{
        if (a.dataset.lesson) return "lesson";
        if (a.matches(".spot-actions a:nth-child(2)")) return "reading_guide";
        if (a.matches(".spot-actions a:first-child") || a.hostname === "github.com") return "github_repo";
        if ((a.origin === location.origin && a.hash === "#udemy") ||
            (a.hostname === "dub.sh" && (a.pathname.endsWith("-udemy") || a.pathname === "/payment-udemy-en")) ||
            a.hostname === "www.udemy.com") return "udemy";
        if (a.hostname === "www.patreon.com" || /cta-insider|#dev-insider/.test(a.href)) return "dev_insider";
        return "";
      }}
      function placement(a) {{
        if (a.closest(".insight-preview")) return "preview";
        if (a.closest(".spot-next-step")) return "guide_end";
        if (a.closest("#open-example")) return "hub_preview";
        if (a.closest("#reading-pick")) return "recent_guide";
        if (a.closest("#di-items")) return "collection_list";
        if (a.closest(".case-route")) return "case_study";
        if (a.closest("#udemy-list")) return "course_list";
        if (a.closest("#dev-insider")) return "hub_insider";
        return a.closest(".study-bar") ? "bar" : a.closest(".spotlight") ? "guide" :
          a.closest(".gh-tabs") ? "nav" : a.closest(".hero-actions") ? "hero" :
          a.closest("aside") ? "sidebar" : a.closest("footer") ? "footer" : "content";
      }}
      const visible = typeof IntersectionObserver === "function" && new IntersectionObserver(entries => {{
        for (const entry of entries) {{
          if (entry.intersectionRatio < 0.5 || seen.has(entry.target)) continue;
          seen.add(entry.target);
          const a = entry.target;
          trackOfferView(a);
          emit("cta_impression", {{repo: currentRepo(), product:product(a), placement:placement(a)}});
          visible.unobserve(a);
        }}
      }},{{threshold:0.5}});
      function observeLinks() {{
        if (!visible) return;
        visible.disconnect();
        for (const a of document.querySelectorAll("a[href]")) {{
          if (product(a) && !seen.has(a)) visible.observe(a);
        }}
      }}
      let milestones = new Set();
      window.addEventListener("scroll", () => {{
        const guide = document.querySelector(".spotlight.open");
        const end = guide ? guide.getBoundingClientRect().bottom + scrollY : document.documentElement.scrollHeight;
        for (const depth of [25,50,75,100]) {{
          if ((scrollY + innerHeight + 1) * 100 >= end * depth && !milestones.has(depth)) {{
            milestones.add(depth);
            emit("scroll_depth", {{repo:currentRepo(), depth}});
          }}
        }}
      }},{{passive:true}});

      const hubUrl = () => (lang === "vi" ? `${{HUB_URL}}?lang=vi` : HUB_URL);
      const awUrl = (extra = "") => {{
        const parts = [];
        if (source !== "other") parts.push("utm_source="+source);
        if (extra) parts.push(extra);
        return AWESOME_URL + lang + "/" + (parts.length ? "?" + parts.join("&") : "");
      }};

      const learning={learning_json};
      {(SCRIPT_DIR / "learning.js").read_text(encoding="utf8")}
      const incidentNotes = {json.dumps(CASES,ensure_ascii=False)};
      const caseBlocks = {json.dumps(case_blocks,ensure_ascii=False)};
      {WIDGET}
      {(SCRIPT_DIR / "explore.js").read_text(encoding="utf8")}
      const insiderGroups = {insider_json};
      window.addEventListener("pageshow",e=>{{if(e.persisted)renderInsider()}});
      window.addEventListener("storage",e=>{{if(["tc_recent","tc_focus_v2"].includes(e.key) || !e.key)renderInsider()}});
      const insiderCount = insiderGroups.reduce((sum,g)=>sum+g[2].length,0);
      let activeGroup = 0, lastSuggestion;
      function renderInsider() {{
        const vi = lang==="vi";
        const choose = (a,b) => vi ? a : b;
        el("hero-read").textContent = choose(insiderCount+" chủ đề · Đọc thử miễn phí",insiderCount+" topics in Vietnamese · Free preview");
        el("di-d").textContent = choose("Một request đi qua server như thế nào?", "How does a request travel through a server?");
        el("di-preview").textContent = choose("Đọc miễn phí bài đầu ↗", "Read free lesson (VI) ↗");
        const pick=el("reading-pick");
        pick.hidden=true;
        pick.replaceChildren();
        const focus=currentFocus();
        if(!focus.id)lastSuggestion=null;
        try {{
          const {{id,kind}}=focus;
          const basedOn=kind==="lab"?choose("Từ thử thách vừa làm","Based on your challenge"):kind==="answer"?choose("Từ lời giải vừa xem","Based on the solution"):kind==="search"?choose("Theo chủ đề vừa tìm","Based on your search"):choose("Gợi ý từ bài vừa đọc","Based on your last guide");
          const index=insiderGroups.findIndex(g=>g[2].some(item=>item[0]===id));
          if(index>=0 && id!==2220113) {{
            if(lastSuggestion!==id)activeGroup=index;
            lastSuggestion=id;
            const [,title,vn,en]=insiderGroups[index][2].find(item=>item[0]===id);
            pick.hidden=false;
            pick.innerHTML='<small>'+basedOn+'</small><a target="_blank" rel="noopener noreferrer" href="'+insiderUrl(id)+'"><span>'+esc(choose(vn,en))+'</span><b>'+choose("Xem ","Explore ")+esc(title)+choose(" ↗"," · VI ↗")+'</b></a>';
            el("hero-read").textContent=choose("Học tiếp · ","Up next · ")+title;
          }}
        }} catch {{}}
        el("di-cta").textContent = choose("Xem các gói trên Patreon ↗","Compare tiers on Patreon ↗");
        renderSample(focus);
        el("di-compare-h").textContent=choose("Miễn phí và trả phí khác nhau thế nào?", "What do paid members get?");
        el("di-public").textContent=choose("Miễn phí · Làm bài trên Hub, thử 10 mô phỏng và đọc bài mẫu. Trên Patreon, hội viên miễn phí cũng đọc được bộ AI-Proof Engineer.","Free · Try 10 simulations, work through cases and read samples. Free Patreon members can also read AI-Proof Engineer in Vietnamese.");
        el("di-paid").textContent=choose("Trả phí · Đọc thêm các bài thuộc gói đã chọn, ví dụ bài 6–15 của System Design Interview. Một số bài có tài liệu đính kèm. Xem phạm vi từng gói trên Patreon trước khi đăng ký.","Paid · Unlock posts in your tier, including eligible lessons such as System Design Interview 6–15. Some posts include attachments. Check tier access on Patreon before joining. Lessons are in Vietnamese.");
        el("di-select").textContent = choose("Bạn muốn tìm hiểu gì?", "What do you want to learn?");
        el("di-all").textContent = choose("Xem danh mục công khai trên Patreon ↗","Public collections on Patreon ↗");
        const paths = ["M7 6l-5 6 5 6M17 6l5 6-5 6M14 4l-4 16","M4 6a8 3 0 1 0 16 0a8 3 0 1 0-16 0v12a8 3 0 0 0 16 0V6M4 12a8 3 0 0 0 16 0","M9 3h6v5H9zM2 16h6v5H2zM16 16h6v5h-6zM12 8v4M5 16v-4h14v4","M2 5q5-2 10 1 5-3 10-1v14q-5-2-10 1-5-3-10-1zM12 6v14"];
        const groupBox = el("di-groups");
        groupBox.innerHTML = insiderGroups.map(([vn,en,items],i) =>
          `<button type="button" aria-controls="di-items" aria-pressed="${{activeGroup===i}}"><svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="${{paths[i]}}"/></svg>${{esc(choose(vn,en))}}<small>${{items.length}}</small></button>`
        ).join("");
        function draw() {{
          requestAnimationFrame(observeLinks);
          Array.from(groupBox.children).forEach((btn,i)=>btn.setAttribute("aria-pressed", String(i===activeGroup)));
          el("di-items").innerHTML = insiderGroups[activeGroup][2].map(([id,title,vn,en]) =>
            `<a href="${{insiderUrl(id)}}" target="_blank" rel="noopener noreferrer"><span><b>${{esc(title)}}</b><small>${{esc(choose(vn,en))}}</small></span><span aria-hidden="true">↗</span></a>`
          ).join("");
        }}
        Array.from(groupBox.children).forEach((btn,i)=>btn.onclick=()=>{{activeGroup=i; draw();report("tc_collection_group",currentRepo(),{{group_index:i+1}})}});
        draw();
      }}

      function render() {{
        const t = UI[lang];
        document.documentElement.lang = lang;
        document.title = t.docTitle;
        el("btn-en").classList.toggle("active", lang === "en");
        el("btn-vi").classList.toggle("active", lang === "vi");

        el("hub-pill").textContent = t.hubPill;
        el("star-label").textContent = t.starLabel;
        el("brand-home").href = hubUrl();
        el("tab-overview").href = hubUrl();
        el("tab-overview-lbl").textContent = t.tabOverview;
        el("tab-dir-lbl").textContent = t.tabDir;
        el("tab-dir").href = awUrl();
        el("tab-pil-lbl").textContent = t.tabPil;
        el("tab-pillars").href = awUrl("tab=pillars");
        el("tab-org-lbl").textContent = t.tabOrg;
        el("tab-di-lbl").textContent = t.tabDi;
        el("tab-udemy-lbl").textContent = t.tabUdemy;

        el("hero-eyebrow").textContent = t.heroEyebrow;
        requestAnimationFrame(observeLinks);
        el("hero-h").textContent = t.heroH;
        el("hero-p").textContent = t.heroP;
        const form = el("quick"), isVi = lang === "vi";
        el("method-heading").textContent = isVi ? "TechCraft xây dựng bài học thế nào?" : "How TechCraft builds a lesson";
        el("method-text").textContent = isVi ? "Chọn dự án có tài liệu hoặc mã nguồn để kiểm chứng. Chỉ rõ điểm bắt đầu, thay đổi một ràng buộc thực tế rồi phân tích cách làm, chi phí và giới hạn. Mô phỏng dùng số liệu minh họa." : "We select projects with inspectable sources, identify a starting point, then change a constraint to explore solutions, costs and limitations. Simulations use illustrative data.";
        el("method-feedback").textContent = isVi ? "Góp ý và báo lỗi ↗" : "Suggest a correction ↗";
        el("method-history").textContent = isVi ? "Lịch sử cập nhật ↗" : "Update history ↗";
        form.action = AWESOME_URL + lang + "/";
        form.elements.lang.value = lang;
        form.elements.utm_source.disabled = source === "other";
        form.elements.utm_source.value = source;
        form.elements.q.setAttribute("aria-label",isVi ? "Tìm trong 101 bài học" : "Search 101 lessons");
        form.querySelector("button").textContent = isVi ? "Tìm bài" : "Search";
        el("all-paths").textContent = isVi ? "18 lộ trình →" : "18 paths →";
        el("all-paths").href = AWESOME_URL + "topics/" + (isVi ? "vi/" : "");
        el("hero-cta-aw").textContent = isVi ? "101 repo miễn phí →" : "101 free guides →";
        renderLearning();
        el("hero-cta-aw").href = `${{awUrl()}}#directory-section`;
        el("hero-watch").textContent = lang === "vi" ? "4 khóa học · Xem giáo trình và học phí" : "4 courses · Payment in English";
        const labels = lang === "vi"
          ? ["CÁCH HỌC CÙNG TECHCRAFT", "1. GitHub miễn phí", "6 bộ tài liệu · 101 repo tuyển chọn", "2. Dev Insider trên Patreon", "Sơ đồ · Bài thực hành · Đọc thử", "3. Video trên Udemy", "4 khóa tiếng Việt · Payment có bản tiếng Anh"]
          : ["LEARN WITH TECHCRAFT", "1. Free GitHub resources", "6 guides · 101 curated repos", "2. Dev Insider on Patreon", "Diagrams · Labs · Free previews", "3. Udemy video courses", "4 in Vietnamese · Payment also in English"];
        document.querySelectorAll(".hero-visual text").forEach((node,i) => node.textContent = labels[i]);
        el("st-1").textContent = t.st1;
        el("st-2").textContent = t.st2;
        el("st-3").textContent = t.st3;
        el("st-4").textContent = t.st4;
        el("st-lnk-1").href = `${{awUrl()}}#directory-section`;
        el("st-lnk-2").href = awUrl("tab=pillars");

        el("paths-h").textContent = t.pathsH;
        el("paths-org-lnk").textContent = t.pathsOrgLnk;
        renderCases();
        const proofVI=lang==="vi";
        el("proof-title").textContent=proofVI?"TechCraft kiểm chứng thế nào?":"How does TechCraft check its examples?";
        el("proof-facts").textContent=proofVI?"101 bài tập · 18 lộ trình · 10 mô phỏng · 3 tình huống chuyên sâu":"101 exercises · 18 learning paths · 10 simulations · 3 in-depth cases";
        el("proof-toggle").textContent=proofVI?"Chạy 6 lab bằng Python và đối chiếu kết quả":"Reproduce six labs with Python";
        el("proof-result").textContent=proofVI?"Trong mô hình thử nghiệm, gộp yêu cầu giảm lượt đọc nguồn từ 8 xuống 1. Chống trùng giảm số đơn vị bị trừ từ 200 xuống 100. Chạy trong thư mục production-failure-labs.":"In these simulations, coalescing reduced origin reads from 8 to 1. Deduplication reduced debited units from 200 to 100. Run from production-failure-labs.";
        el("proof").querySelector("code").textContent="python -X utf8 labs.py all --lang "+lang;
        el("proof-code").textContent=proofVI?"Xem mã và chạy lab ↗":"View code and run labs ↗";
        el("proof-review").href="{GH_AWESOME_REPO_URL}/blob/main/REVIEW"+(proofVI?"":".en")+".md";
        el("proof-review").textContent=proofVI?"Cách chọn nguồn ↗":"Source review policy ↗";
        el("paths-grid").innerHTML = GOAL_PATHS.map(gp => {{
          const chips = gp.links.map(lk => {{
            const href = lk.kind === "dir" ? `${{awUrl("cat=" + lk.cat)}}#directory-section` : lk.url;
            const ext = lk.kind === "dir" ? "" : ` target="_blank" rel="noopener noreferrer"`;
            const cls = lk.kind === "dir" ? "path-chip path-chip-dir" : (lk.kind === "di" ? "path-chip path-chip-di" : "path-chip");
            return `<a class="${{cls}}" href="${{esc(href)}}"${{ext}}>${{esc(lang === "vi" ? lk.vi : lk.en)}}</a>`;
          }}).join("");
          return `
            <article class="path-card">
              <h3 class="path-title"><span class="pdot-lg" style="background:${{gp.color}}"></span><span>${{esc(lang === "vi" ? gp.vi : gp.en)}}</span></h3>
              <p class="path-desc">${{esc(lang === "vi" ? gp.descVi : gp.descEn)}}</p>
              <div class="path-links">${{chips}}</div>
            </article>
          `;
        }}).join("");

        const lessonNames = lang === "vi"
          ? ["Khóa link đã cache", "Thay trang trong buffer pool", "Tìm nguyên nhân checkout chậm"]
          : ["Revoke a cached link", "Evict a dirty page", "Trace a slow checkout"];
        document.querySelectorAll("[data-lesson]").forEach((link,i)=>{{
          link.href = AWESOME_URL + "repo/" + link.dataset.lesson + "/" + (lang === "vi" ? "vi/" : "") +
            (source === "other" ? "" : "?utm_source=" + source);
          link.textContent = lessonNames[i] + " →";
        }});
        el("feat-h").textContent = t.featH;
        el("feat-p").textContent = t.featP;
        el("feat-paths").href = "https://techcraft-official.github.io/awesome-engineering/topics/" + (lang === "vi" ? "vi/" : "");
        el("feat-paths").textContent = lang === "vi" ? "Cả 18 lộ trình →" : "All 18 paths →";
        el("feat-open-btn").textContent = t.featOpen;
        el("feat-open-btn").href = `${{awUrl()}}#directory-section`;
        if (el("feat-preview-lnk")) el("feat-preview-lnk").href = `${{awUrl()}}#directory-section`;
        el("rm-label").textContent = t.rmLabel;
        el("rm-1").textContent = t.rm1;
        el("rm-1").href="/playgrounds/connection-pool/"+lang+"/";
        el("rm-2").textContent = t.rm2;
        el("rm-2").href="/playgrounds/index-scan/"+lang+"/";
        el("rm-3").textContent = t.rm3;
        el("rm-3").href="/playgrounds/load-balancer/"+lang+"/";

        el("pillar-links").innerHTML = PILLARS.map(p =>
          `<a class="topic-pill" href="${{esc(awUrl("cat=" + p.id) + "#directory-section")}}"><span class="pdot" style="background:${{p.color}}"></span>${{esc(lang === "vi" ? p.vi : p.en)}}</a>`
        ).join("");

        el("learn-h").textContent = t.learnH;
        renderInsider();
        el("ud-h").textContent = t.udH;
        el("ud-badge").textContent = t.udBadge;
        el("ud-offer-badge").textContent = t.udOfferBadge;
        el("ud-d").textContent = t.udD;
        renderCourses();

        el("about-h").textContent = lang==="vi" ? "TechCraft biên soạn những gì?" : "About TechCraft";
        el("about-copy").textContent = lang==="vi" ? "TechCraft chọn 101 repo, viết tình huống và lời giải bằng tiếng Việt và tiếng Anh. Mỗi bài dẫn về nguồn gốc. Bạn có thể thử 10 mô phỏng và dùng 7 mẫu thực hành miễn phí." : "TechCraft curates 101 repos and writes cases and solutions in Vietnamese and English. Each guide links to its original source. Explore 10 simulations and 7 free practice templates.";
        el("about-review").textContent = lang==="vi" ? "Cách chọn tài liệu và 7 mẫu miễn phí ↗" : "Review method and 7 free templates ↗";
        el("about-review").href = "{GH_AWESOME_REPO_URL}/blob/main/" + (lang==="vi" ? "REVIEW.md" : "REVIEW.en.md");
        el("ch-h").textContent = t.chH;
        el("ch-grid").innerHTML = CHANNELS.map(ch => `
          <a class="ch-card" href="${{esc(ch.url)}}" target="_blank" rel="noopener noreferrer">
            <div class="ch-head">
              <span class="ch-name"><span class="pdot-lg" style="background:${{ch.color}}"></span>${{esc(ch.name)}}</span>
              <span style="color:var(--fg-muted);font-size:12px;">↗</span>
            </div>
            <span class="ch-handle">${{esc(ch.handle)}}</span>
            <p class="ch-desc">${{esc(lang === "vi" ? ch.vi : ch.en)}}</p>
          </a>
        `).join("");

        el("ft-overview").textContent = t.ftOverview;
        el("ft-overview").href = hubUrl();
        el("ft-dir").textContent = t.ftDir;
        el("ft-dir").href = awUrl();
        el("ft-pillars").textContent = t.ftPillars;
        el("ft-pillars").href = awUrl("tab=pillars");
        el("ft-udemy").textContent = t.ftUdemy;
        applyTheme();
      }}

      function flashTarget(node) {{
        if (!node) return;
        node.classList.remove("jump-highlight");
        void node.offsetWidth;
        node.classList.add("jump-highlight");
        setTimeout(() => node.classList.remove("jump-highlight"), 1600);
      }}

      function setLang(next) {{
        lang = next;
        try {{ localStorage.setItem("tc_lang", lang); }} catch (_) {{}}
        const p = new URLSearchParams(window.location.search);
        p.delete("lang");
        const qs = p.toString();
        const hash = window.location.hash || "";
        history.replaceState(history.state, "", "/" + lang + "/" + (qs ? "?" + qs : "") + hash);
        document.querySelector('link[rel="canonical"]').href = location.origin + "/" + lang + "/";
        render();
      }}

      el("btn-theme").addEventListener("click", () => {{ theme = theme === "dark" ? "light" : "dark"; try {{ localStorage.setItem("tc_theme", theme); }} catch (_) {{}} applyTheme(); }});
      el("btn-en").addEventListener("click", () => setLang("en"));
      el("btn-vi").addEventListener("click", () => setLang("vi"));
      for(const id of ["dev-insider","di-compare","udemy"]) el(id).addEventListener("toggle",()=>{{
        if(el(id).open) report("tc_hub_expand",currentRepo(),{{lesson_part:id}});
      }});
      el("tab-udemy").addEventListener("click",()=>{{el("udemy").open=true;}});
      window.addEventListener("hashchange", () => {{
        if (window.location.hash.length > 1) {{
          const target = document.getElementById(window.location.hash.slice(1));
          if (target) jumpToHash();
        }}
      }});
      function jumpToHash() {{
        if (window.location.hash.length > 1) {{
          const target = document.getElementById(window.location.hash.slice(1));
          if (target) {{
            if (target.matches("details")) target.open = true;
            target.scrollIntoView({{ behavior: "auto", block: "start" }});
            flashTarget(target);
          }}
        }}
      }}

      if(!location.hash && source==="facebook" && params.get("utm_campaign")==="production-cases"){{
        const target=new Map([["page_01","pool"],["page_02","vacuum"],["page_03","pending"]]).get(params.get("utm_content"));
        if(target)history.replaceState(history.state,"","#case-"+target);
      }}
      render();
      requestAnimationFrame(jumpToHash);
      window.addEventListener("load", () => requestAnimationFrame(jumpToHash));
    }})();
  </script>
</body>
</html>
"""


def build_404_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Page Not Found — TechCraft Engineering Hub</title>
  <link rel="icon" type="image/png" href="{HUB_URL}assets/techcraft-logo.png" />
  <script>(function(){{try{{var t=localStorage.getItem("tc_theme");if(t==="light"||t==="dark"){{document.documentElement.setAttribute("data-theme",t);}}}}catch(_){{}}}})();</script>
  <style>
    :root {{
      --canvas-inset: #010409;
      --canvas-default: #0d1117;
      --canvas-subtle: #161b22;
      --border-default: #30363d;
      --fg-default: #e6edf3;
      --fg-muted: #8b949e;
      --success-emphasis: #238636;
      --success-emphasis-hover: #2ea043;
      --mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
      --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
    }}
    html[data-theme="light"] {{
      --canvas-inset: #f6f8fa;
      --canvas-default: #ffffff;
      --canvas-subtle: #f6f8fa;
      --border-default: #d0d7de;
      --fg-default: #1f2328;
      --fg-muted: #656d76;
      --success-emphasis: #1f883d;
      --success-emphasis-hover: #1a7f37;
    }}
    html[data-theme="light"] .btn {{ background: #f6f8fa; color: #1f2328; border-color: #d0d7de; }}
    html[data-theme="light"] .btn:hover {{ background: #eaeef2; border-color: #8c959f; }}
    html[data-theme="light"] .btn-primary {{ background: #1f883d; color: #fff; border-color: rgba(31,35,40,0.15); }}
    html[data-theme="light"] .btn-primary:hover {{ background: #1a7f37; }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0; min-height: 100vh; display: flex; flex-direction: column; align-items: center; justify-content: center;
      padding: 24px; background: var(--canvas-default); color: var(--fg-default); font-family: var(--sans);
    }}
    .card {{
      width: 100%; max-width: 560px; border: 1px solid var(--border-default); border-radius: 6px;
      background: var(--canvas-subtle); overflow: hidden;
    }}
    .head {{
      padding: 12px 18px; background: var(--canvas-inset); border-bottom: 1px solid var(--border-default);
      display: flex; align-items: center; gap: 8px; font-family: var(--mono); font-size: 13px; color: var(--fg-muted);
    }}
    .head img {{ width: 22px; height: 22px; border-radius: 4px; border: 1px solid var(--border-default); }}
    .body {{ padding: 28px 24px; }}
    .code {{ font-family: var(--mono); font-size: 40px; font-weight: 700; color: var(--fg-muted); line-height: 1; margin: 0 0 10px; }}
    h1 {{ margin: 0 0 8px; font-size: 20px; font-weight: 600; }}
    p {{ margin: 0 0 20px; font-size: 14px; color: var(--fg-muted); line-height: 1.5; }}
    .head {{ overflow-wrap: anywhere; }}
    .actions {{ display: flex; flex-wrap: wrap; gap: 10px; }}
    .btn {{
      display: inline-flex; align-items: center; justify-content: center; min-height: 44px; padding: 0 14px;
      border-radius: 6px; font-size: 13px; font-weight: 500; text-decoration: none;
      border: 1px solid var(--border-default); background: #21262d; color: var(--fg-default);
    }}
    .btn:hover {{ background: #30363d; border-color: #8b949e; }}
    .btn-primary {{ background: var(--success-emphasis); border-color: rgba(240,246,252,0.1); color: #fff; font-weight: 600; }}
    .btn-primary:hover {{ background: var(--success-emphasis-hover); }}
  </style>
</head>
<body>
  <main class="card">
    <div class="head">
      <img src="{HUB_URL}assets/techcraft-logo.png" alt="TechCraft" />
      <span>techcraft-official.github.io</span>
    </div>
    <div class="body">
      <p class="code">404</p>
      <h1 data-vi="Không tìm thấy trang" data-en="Page not found">Page not found</h1>
      <p data-vi="Liên kết có thể đã cũ. Bạn có thể tìm bài theo tên repo hoặc chủ đề." data-en="This link may be outdated. Search by repository name or topic.">This link may be outdated. Search by repository name or topic.</p>
      <div class="actions">
        <a class="btn btn-primary" href="{HUB_URL}en/" data-vi="Về TechCraft Hub" data-en="Back to TechCraft Hub">Back to TechCraft Hub</a>
        <a class="btn" href="{AWESOME_URL}en/" data-vi="Mở danh bạ" data-en="Browse the directory">Browse the directory</a>
        <a class="btn" href="{GH_ORG_URL}">GitHub ↗</a>
      </div>
      <button type="button" class="btn" id="language" style="margin-top:16px;cursor:pointer">Tiếng Việt</button>
      <script>
        const toggle = document.getElementById('language');
        const supported = lang => ['vi','en'].includes(lang);
        const explicit = location.pathname.split('/').filter(Boolean).pop();
        let lang = supported(explicit) ? explicit : new URLSearchParams(location.search).get('lang');
        if (!supported(lang)) try {{ lang = localStorage.getItem('tc_lang'); }} catch {{}}
        if (!supported(lang)) lang = navigator.language.startsWith('vi') ? 'vi' : 'en';
        function render() {{
          document.documentElement.lang = lang;
          document.querySelectorAll('[data-vi]').forEach(node => {{
            node.textContent = node.dataset[lang];
            if (node.tagName === 'A') node.href = node.href.slice(0, -3) + lang + '/';
          }});
          document.title = document.querySelector('h1').textContent + ' · TechCraft';
          toggle.textContent = lang === 'vi' ? 'English' : 'Tiếng Việt';
        }}
        toggle.onclick = () => {{ lang = lang === 'vi' ? 'en' : 'vi'; render(); }};
        render();
      </script>
    </div>
  </main>
</body>
</html>
"""


def main() -> None:
    INDEX_PATH.write_text(build_index_html(), encoding="utf-8", newline="\n")
    for locale in ("vi", "en"):
        dest = REPO_ROOT / locale
        dest.mkdir(exist_ok=True)
        (dest / "index.html").write_text(build_index_html(locale), encoding="utf8", newline="\n")
    items = "".join(f"<url><loc>{HUB_URL}{suffix}</loc></url>\n" for suffix in ("", "vi/", "en/"))
    items += "".join(f"<url><loc>{HUB_URL}playgrounds/{lab}/{lang}/</loc></url>\n"
                     for lab in (item["id"] for item in LEARNING["labs"]) for lang in ("vi", "en"))
    items += "".join(f"<url><loc>{url}</loc></url>\n" for url in build_case_pages(REPO_ROOT,HUB_URL,build_index_html,ANALYTICS))
    namespace = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
    (REPO_ROOT / "hub-sitemap.xml").write_text(f"<urlset {namespace}>\n{items}</urlset>\n", encoding="utf8", newline="\n")
    maps = "".join(f"<sitemap><loc>{HUB_URL}{name}</loc></sitemap>\n" for name in ("hub-sitemap.xml","awesome-engineering/sitemap.xml"))
    (REPO_ROOT / "sitemap.xml").write_text(f"<sitemapindex {namespace}>\n{maps}</sitemapindex>\n", encoding="utf8", newline="\n")
    (REPO_ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {HUB_URL}sitemap.xml\n", encoding="utf8", newline="\n")
    NOTFOUND_PATH.write_text(build_404_html(), encoding="utf-8", newline="\n")
    NOJEKYLL_PATH.write_text("", encoding="utf-8")
    print(f"BUILT index.html ({INDEX_PATH.stat().st_size} bytes)")
    print(f"BUILT 404.html ({NOTFOUND_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
