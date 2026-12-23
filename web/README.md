# Retail Intelligence Studio

A React + TypeScript frontend for Franklin Osualaaham's Retail Promotion Targeting & Uplift Modeling project.

## Run
```sh
npm ci
npm run dev
npm run build
npm run preview
```

React, Vite, Tailwind CSS, Motion, React Flow, and Recharts. The frontend consumes an aggregate-only JSON snapshot from the original project's audited SQLite dashboard database. To refresh it after running the original pipeline and aggregate export:
```sh
python scripts/export_dashboard.py ../data/dashboard.db
```

The source experiment is the 2008 Hillstrom randomized email experiment. Campaign names refer to merchandise marketed, not customer gender. The website does not send emails, observe today's customer outcomes, or estimate ROI without cost/profit data. Simulation scales held-out estimates illustratively. Women’s/men’s campaign photos are generated editorial illustrations.

## GitHub Pages
This app is static and Vite uses a relative asset base. Build with `npm ci && npm run build`, then deploy `dist/` via a Pages Actions workflow. The repository’s [Pages workflow](../.github/workflows/retail-pages.yml) builds the app from `web/`. Existing Python and Streamlit files remain unchanged. To enable Pages, use Settings → Pages → Source: GitHub Actions.

## Visitor experience
The guided walkthrough demonstrates random assignment (fictional representative shoppers), visualizes historical effects at equal audience sizes, compares equal-reach targeting policies, and provides evidence-based decision feedback. The glossary explains technical concepts alongside the original estimates, and the decision simulator exports a local plain-language scenario brief. All analytical figures remain from the aggregate snapshot; scaled scenarios are illustrative and do not represent a current campaign.
