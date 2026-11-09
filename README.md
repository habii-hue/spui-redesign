# St. Paul University Iloilo — HCI redesign

A functional academic website concept inspired by SKlauncher's visual hierarchy and interaction patterns, adapted to Paulinian green, gold, and a formal university tone.

## Run locally

Requires Python 3, or any static web server. No dependency installation or build step is needed.

```powershell
cd spui-redesign
python -m http.server 4173 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:4173. The contents of `dist` can also be hosted by a static website service. `index.html` can be opened directly for an offline demonstration; downloaded images and application code are local, while Google Fonts and official external resources require connectivity.

## Included experiences

- Homepage with academic level tabs and direct access to high-frequency tasks.
- Program catalog with keyword search, level and college filters, empty states, and program detail dialogs.
- Admissions guide with a five-item checklist saved in browser local storage.
- University identity, core values, campus life, scholarships, research, and student services pages.
- News index and three article summaries, with original source links and dates.
- Site search, portal chooser, contact directory, and location link.
- Responsive navigation, keyboard-operable tabs and dialogs, focus indicators, skip link, and reduced-motion support.

This is a front-end prototype. Applications, authentication, payments, current program availability, and official announcements remain with the university's systems.

## Source review

58 unique university homepage-linked pages were retrieved successfully on November 10, 2026 (Asia/Manila). This covers homepage-linked institutional pages and featured articles, not every historic post, PDF, external service, or authenticated portal. See `research/site-audit.json` for the captured text, links, and image inventory and `research/scan.py` for the read-only scan script.

Content and campus photos: https://spuiloilo.edu.ph/

Design reference: https://skmedix.pl/

See `HCI-PRESENTATION.md` for a walkthrough and design rationale.
