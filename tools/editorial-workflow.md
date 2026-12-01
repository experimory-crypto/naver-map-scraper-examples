# Customer guide publishing workflow

- Draft one guide per distinct job a customer needs to finish. Start with search rank changes, brand mentions, product review triage, branch review operations, and catalog-price comparisons. Expand by audience and decisions, not substitutions of product, keyword, city, or translation alone.
- Before publishing, confirm the Actor's current input and output contract, document what an incomplete or empty result means, and include a source plus a useful fictional sample or independently verified evidence. Never disclose customer inputs, link to private runs, or present synthetic data as measured.
- Keep developer tutorials in `blog/` and publish distinct end-user guides via `tools/actor-guides.json`. Build with `python3 tools/build_actor_guides.py`; review the HTML, sample CSV, canonical URL, and sitemap. A new guide leaves existing URLs intact.
- Publish in cohorts: first 5, then up to 20 task-specific guides; expand to 100 and toward 1,000 only where there are distinct, maintainable and useful topics. Each cohort records impressions, search clicks, guide-to-example signals where measurable, external first successful runs, and repeat paid use separately. Do not attribute usage to a guide without source evidence.
- In Google Search Console verify the URL-prefix property and submit the site's sitemap. Do not count submission as indexing or ranking. Do not expand to bulk thin or duplicative copy.

Localized bulk cohorts live in `tools/guide-catalogs/`. These guides include KO, EN and zh-Hans per unique topic. The same build command keeps the original Korean guide URLs, generates reciprocal language links and includes localized routes in the sitemap. Translations count as localized editions, not new topics.
