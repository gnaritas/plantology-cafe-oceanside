# DEPLOY — plantology-cafe-oceanside (Plantology Café, Oceanside CA)

Card t_c1112736, built+deployed 2026-12-27 (PST). Template v2 build, once-loved-consignment lineage clone.
Re-entry card: prior attempt (same id) crashed on a model repetition loop after staging build_pages.py + public/ + photos/; this run resumed from that checkpoint (verified on disk before reuse).

## Topology
- Repo: github.com/gnaritas/plantology-cafe-oceanside (PUBLIC, no secrets in tree)
- Railway: fleet-1 project `5be9a2cb-4597-48ed-9368-e8fb587aa71b` (emptiest at placement: 33 live), service `1b50a69e-f2ac-4d6f-a977-9c5ceb93c54a` (plantology-cafe-oceanside), env production
- Deploys: `798b15fe` initial SUCCESS → `b6f3bd7a` BREVO var redeploy → `28f827cc` gallery-inject → `f2bd8816` css lede-color → `17bdc069` css lede-align = CURRENT
- Origin domain: `plantology-cafe-oceanside-demo.up.railway.app` (domain id `769fc29e-3fe6-4bf5-8763-09c38d7be63b`, renamed from -production, syncStatus ACTIVE)
- White-label: `plantology-cafe-oceanside.onsmalltalk.com` via wildcard-router (fleet-3, router service `eccdd8a1-323c-4352-adbd-ed6eaeab738a`, map 182→183 sole-add commit `4f44d07`, router deploy `83ec19b7` SUCCESS, healthz `{"ok":true,"mapped":183}` proof-by-count; strict-curl wildcard cert survived the redeploy)
- REDeploy site: `sites/plantology-cafe-oceanside/_rw.sh up -d -y -p 5be9a2cb-4597-48ed-9368-e8fb587aa71b -e production -s plantology-cafe-oceanside`
- REDeploy router: `sites/wildcard-router/_rw.sh up -d -y -p c4a606c9-6c73-406b-b09c-f7b8f1bb16bd -e production -s wildcard-router`

## Env
- BREVO_API_KEY set on service (len 89, sha256 prefix `cffe2fd403422f54` = fleet sibling fingerprint; secrets line-2 xkeysib-from; relay target jarvis+websites@onsmalltalk.com)

## Railway auth notes (2026-12-27 regime)
- Public GraphQL v2 (`backboard.railway.com/graphql/v2`) returned persistent `Not Authorized`/INTERNAL_SERVER_ERROR for BOTH the permanent workspace token AND a freshly refreshed OAuth user token across 7 header/UA shapes — API-side degradation, matches the morning field note. CLI REST paths (service list/delete, up, variable, domain) worked throughout.
- Working creation path: `railway api 'mutation($input: ServiceCreateInput!) { serviceCreate(input: $input) { id name } }' --variables '{"input":{"projectId":"<fleet>","name":"<slug>"}}'` with the config.json OAuth creds (NO RAILWAY_API_TOKEN in env — the workspace token is NOT an account token for the public API).
- OAuth config token had expired 11:06; refreshed non-interactively per the lane recipe (POST oauth/token grant_type=refresh_token, client_id rlwy_oaci_onEklvmksh1hRUiCo7E2zX12, UA railway-cli/4.0 REQUIRED — default urllib UA trips Cloudflare 1010). Backup `~/.railway/config.json.bak-20261227-plantology`; tokenExpiresAt written as int; new expiry 12:57 PST.
- Seat census: `railway service list -p <uuid> -e production --json` (project list = account-scope, Not Authorized on workspace token = expected).

## Proofs (current container 17bdc069, 2026-12-27)
- `_verify.py` PASS vs origin host: 10 pages, 0 fails, 0 warns (sitemap/canonical pinned to the -demo host = pre-payment canon)
- curl walk white-label: / /coffee /plants /food /visit /about /contact /privacy /thanks all 200, /nope 404, x-robots-tag noindex,nofollow on every response
- node-server trio: healthz 200 JSON, x-robots-tag present, /open 200 image/gif 42B (no staticfile trap — railpack.json pin in tree)
- POST /contact labeled `[test] Jarvis dispatch probe` → 303 /thanks; CONTACT log line logged; zero MAILERR
- Gallery: gph-sec on index, 4 `/assets/shop/` refs, assets 4/4 → 200 image/jpeg (INJECT-OK n=4 kb=245 deploy=28f827cc)
- Funnel OPEN lines: `-photo` + `-whitelabel` probes logged in canonical JSON shape

## Render-sweep + vision first sign-off
- render_sweep.py 10 pages × 2 viewports (white-label origin): 18/20 DOM-gate clean; the 2 FAILs are the /nonexistent-xyz probe hitting server.js inline minimal 404 (thin-text + no-header BY DESIGN — sibling class documented in once-loved DEPLOY.md; custom 404.html passes _verify)
- Vision first sign-off: index desktop + index mobile + coffee desktop CLEAN first pass. Contact desktop pass 1 flagged 2 claims → adjudicated by DOM measurement, BOTH real:
  1. `.lede` cream #e9e2d2 on cream band = cream-on-cream invisible on the 8 non-hero pages (casa-prime class) → fix `0514a87` `.band .lede{color:#5c6a60}` (5.3:1 on cream, .footline family)
  2. lede box centered (margin auto) = left edge 260 vs the 110 column of h1/kicker/form → fix `d579952` `.band .lede{margin-left:0;margin-right:auto}` (thanks page keeps its intentional centered exception — inline style + section text-align:center)
- Post-fix: DOM probe all band pages left=110 color rgb(92,106,96); index hero lede untouched (320, cream); re-sweep 18/20 clean; vision re-adjudication contact desktop + contact mobile + coffee desktop ALL CLEAN
- Map-embed: visit page iframe=1 both viewports; blank-tile headless artifact class (songbird) — embed markup + resource verified, not counted
- Shots: sites/plantology-cafe-oceanside/shots/ (durable mirror, 20 PNGs)

## Photos-first (CLEARED — 4 real photos)
- Receipt `photos/photos_receipt.json` (count=9 usable, source facebook-page per backbone-farmhouse precedent; GBP harvest NOMATCH — thin listing shell, city gate unpassable; FB album via browser lane)
- Vision-verified at harvest: all signage reads PLANTOLOGY CAFE / 'Rooted in Oceanside', zero foreign-business photos
- Gallery picks = receipt order first 4: fb-01 storefront+sign, fb-02 coffee+plants toast (recompressed 1536x2048→750x1000 for the 150KB ceiling), fb-05 plant interior, fb-09 plants-for-sale board

## Facts audit (rule 3)
- Hours: joe.coffee location JSON-LD — Mon 7-1, Tue closed, Wed-Sun 7-4 (matches page + JSON-LD)
- ~300 plants + Vista/Encinitas/San Marcos/Fallbrook growers + mural: SD Union-Tribune 2024-02-14 plant-shops guide (Baltadano quote)
- Erik Baltadano + sisters Jennifer/Nallely; father 30yrs garden industry, Oceanside swap meet: same article (about page)
- Torta Oaxaqueña / La Morena Latte / Albo Mocha / potting room / Latino-owned: bartgrocerybbq mirror reviews + outxout + IG bio
- La Morena NOT claimed as "signature" beyond directory blurb support; no menu prices invented; phone ord-verified +176****3258
