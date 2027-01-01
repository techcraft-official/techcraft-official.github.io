# TechCraft Engineering Hub

[Học bằng tiếng Việt](https://techcraft-official.github.io/vi/?utm_source=github) · [Learn in English](https://techcraft-official.github.io/en/?utm_source=github)

[API timeout dù CPU thấp](https://techcraft-official.github.io/cases/connection-pool/vi/?utm_source=github) · [Trace a slow API request](https://techcraft-official.github.io/cases/connection-pool/en/?utm_source=github)

This repository powers the root GitHub Pages site for **TechCraft** at **[https://techcraft-official.github.io/](https://techcraft-official.github.io/)**.

[Cách chọn tài liệu và 7 mẫu miễn phí](https://github.com/techcraft-official/awesome-engineering/blob/main/REVIEW.md) · [Review method and 7 free templates](https://github.com/techcraft-official/awesome-engineering/blob/main/REVIEW.en.md)

[Thanh toán Pending](https://techcraft-official.github.io/cases/payment-pending/vi/?utm_source=github) · [Payment Pending](https://techcraft-official.github.io/cases/payment-pending/en/?utm_source=github)

[Xóa nửa bảng](https://techcraft-official.github.io/cases/postgresql-vacuum/vi/?utm_source=github) · [PostgreSQL VACUUM](https://techcraft-official.github.io/cases/postgresql-vacuum/en/?utm_source=github)

## Engineering Playgrounds

[Thử 10 bài tương tác](https://techcraft-official.github.io/vi/?utm_source=github#labs) · [Explore 10 interactive challenges](https://techcraft-official.github.io/en/?utm_source=github#labs)

Can a retry charge a customer twice? [Try the payment simulation](https://techcraft-official.github.io/playgrounds/idempotency/en/?utm_source=github) · [Thử mô phỏng thanh toán](https://techcraft-official.github.io/playgrounds/idempotency/vi/?utm_source=github)

[Chạy 6 lab bằng Python](https://github.com/techcraft-official/production-incident-handbook/tree/main/production-failure-labs) · [Run the six labs](https://github.com/techcraft-official/production-incident-handbook/blob/main/production-failure-labs/README.en.md) · Cache stampede · 8 → 1 lượt đọc nguồn trong mô hình thử nghiệm / origin reads in the simulation.

## What lives here

- **Curated Directory Sub-App:** [`awesome-engineering`](https://techcraft-official.github.io/awesome-engineering/) — 101 high-signal GitHub repositories organized across 8 engineering pillars with "Start Here" paths and production thought experiments.
- **6 Core Open-Source Repositories (Vietnamese):**
  - [`backend-engineering-roadmap`](https://github.com/techcraft-official/backend-engineering-roadmap)
  - [`database-internals`](https://github.com/techcraft-official/database-internals)
  - [`system-design-visualized`](https://github.com/techcraft-official/system-design-visualized)
  - [`production-incident-handbook`](https://github.com/techcraft-official/production-incident-handbook)
  - [`distributed-systems-patterns`](https://github.com/techcraft-official/distributed-systems-patterns)
  - [`engineering-cheatsheets`](https://github.com/techcraft-official/engineering-cheatsheets)
- **Deep-Dive Learning:** [TechCraft Dev Insider (Patreon)](https://dub.sh/cta-insider) and Udemy courses in Vietnamese: [Backend Engineering](https://dub.sh/backend-udemy) · [Database Internals](https://dub.sh/database-udemy) · [Production Database Design](https://dub.sh/db-design-udemy) · [Payment System](https://dub.sh/payment-udemy). Also in English: [Payment System Design · From Checkout to Reconciliation](https://dub.sh/payment-udemy-en).
- **Official Channels:** [View all 8 official channels](https://techcraft-official.github.io/#channels) — GitHub, Patreon, YouTube, Facebook Page, TikTok, Instagram, Threads, and LinkedIn.

## Rebuild

```bash
python scripts/build_hub.py
```

The Hub build reads `scripts/learning.json` and produces the English and Vietnamese home pages, error page and sitemaps.

For a coordinated release, start in the directory containing the three checkouts. The directory build exports the playgrounds and updates the challenge counts in the linked READMEs. Regenerate lab cards when the order or total changes, then run both checks.

```bash
python awesome-engineering/scripts/build_directory.py --hub techcraft-official.github.io --profile .github/profile
python techcraft-official.github.io/scripts/build_hub.py
node awesome-engineering/scripts/render_cards.cjs --labs
python awesome-engineering/scripts/check_guides.py
python awesome-engineering/scripts/check_locales.py --hub techcraft-official.github.io --profile .github/profile
```

## License

[MIT](./LICENSE) © 2026–2027 TechCraft
