# Traffitonics — We Drive Digitally

Agency landing page for local businesses in Wagholi, Kharadi, Hadapsar & east Pune.
Live: https://traffitonics.vercel.app · Vercel project `traffitonics` (team `zenith-reachers-group`)

## Stack
Static `public/` + Vercel serverless `api/` (no framework, no build step, ₹0).
Lead form → `POST /api/leads` → Supabase table `traffitonics_leads`
(project: SendQuote India `yabsujbilznpoayueokq`, RLS enabled, no anon policies,
service-role access only from the API). Owner lead view: `/admin`, gated by
`OWNER_TOKEN` env (timing-safe compare, token kept in browser memory only).

## Env vars (Vercel project settings; names only, never commit values)
- `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` (sensitive)
- `OWNER_TOKEN` (encrypted — owner reads it in Vercel env settings to open /admin)
- `WHATSAPP_NUMBER` (plain; defaults to founder number in code)

## Offer on the page
Local Growth Package ₹4,999–₹7,499/month: GBP optimisation + 8 creatives +
4 reels + WhatsApp follow-up support + monthly report. Ad spend excluded.
Entry offer: one free reel, subject to availability + fit call, no obligation.
No testimonials, no results claims, no ranking/sales guarantees anywhere.

## Develop / test
`npm run dev` (local server on :3000), `npm run check`, `npm test`.

## Visual identity (2026-12-26 visual-first upgrade)
Original logo mark: lime "T" (traffic) crossed by a coral rising route arrow
(growth) on a dark tile — `public/logo.svg`, `favicon.svg`, `icon-192/512.png`,
`icon-maskable-512.png`, `apple-touch-icon.png`, `site.webmanifest`, `og.png`
(1200×630, palette-quantised ~46KB) + `og.svg`. Regenerate PNGs with
`python3 scripts/make-assets.py` (PIL, no external assets). Page uses a custom
inline-SVG icon set (23 symbols, no emoji icons), a 3D CSS/SVG hero scene
(phone reel + floating GBP/ads/report/WhatsApp cards, pointer tilt, float
motion, reduced-motion safe), icon tiles per service/package/process, and
~45% less marketing copy (877 → 481 words). Report/chart visuals are labelled
illustrations — no invented metrics, testimonials or photos.

## Deploy
Direct deployment via Vercel connector: `upload_file` per file (SHA1 refs —
a single inlined-args call exceeds the 128KB per-argument limit), then
`create_deployment` (project `traffitonics`, target production).
Verified live 2026-12-26 (visual upgrade, deployment
`dpl_3FXnaRDcj8uffoz4Zp6k7X9QAxSX`, READY): home/styles/app/favicon/logo/
og/icons/manifest/admin/robots/sitemap/health all 200, admin API 401 without
token, invalid lead 400, test lead 201 → row confirmed in
`traffitonics_leads` → test row deleted (0 leads remain). Tests 3/3 pass.
