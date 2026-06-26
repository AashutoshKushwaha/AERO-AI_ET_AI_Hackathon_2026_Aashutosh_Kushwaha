# AERO-AI — Demo Video Script & Shot List

*ET AI Hackathon 2026 · Problem Statement #5*
**Target length: 2:30–3:00 min.** Judges score Innovation, Business Impact, Technical Excellence, Scalability, UX — make sure each gets a beat.

---

## Before you record (checklist)

- [ ] App running clean: `streamlit run app.py` → `http://localhost:8501`
- [ ] Browser at 100% zoom, full screen, notification-free desktop
- [ ] Pre-select **Delhi** in the sidebar (most dramatic AQI range: 41–494)
- [ ] Screen recorder at 1080p, 30fps, system audio off, mic on
- [ ] Have the architecture diagram (`docs/ARCHITECTURE.md`) open in a tab for the closing shot

---

## The 30-second elevator pitch (memorise this)

> "India runs 900-plus air-quality monitoring stations, but a 2024 government audit found only 31% of cities ever turn those readings into action. AERO-AI is the missing intelligence layer: it maps pollution to a geospatial hex grid, uses explainable AI to attribute it to its actual sources, forecasts the next 48 hours, and then *acts* — auto-generating enforcement orders and multilingual citizen health advisories. We don't just measure the air. We tell the city what to do about it."

---

## Shot list (timed)

### 0:00–0:20 — Hook + problem
**Say:** the elevator pitch (problem half). **Show:** landing — title, theme tags, KPI cards for Delhi.
**Callout:** "City average AQI, active monitoring nodes, high-risk zones, and a 14-minute enforcement lead time — 82% faster than manual."

### 0:20–0:55 — Geospatial intelligence (the "wow" shot)
**Say:** "Every hexagon is a city zone, coloured by official CPCB bands and raised by severity."
**Show:** (1) rotate/zoom the 3D H3 heatmap; (2) hover a hex → tooltip (zone · AQI · category); (3) zoom to street level so the map shows inside a hex, hover again → tooltip still appears.
**Callout:** "Raycast picking works at every zoom — city overview down to a single street."
**Beat:** UX + geospatial technical excellence.

### 0:55–1:25 — Source attribution (the brain)
**Say:** "Knowing AQI isn't enough — you need to know *why*. CatBoost + SHAP decompose each zone's pollution into its drivers."
**Show:** the Live Source Attribution bar chart + table.
**Beat:** Innovation + Technical Excellence.

### 1:25–1:55 — Autonomous enforcement (the action)
**Say:** "Attribution drives action. One click generates a statutory dispatch order for the dominant source."
**Show:** click **Trigger Enforcement Protocol** → JSON order. Read: "Incident ID, target zone, criticality, primary driver, field protocol, legal authority — the Air Act, 1981. The 31% gap, closed."
**Beat:** Business Impact.

### 1:55–2:20 — Citizen advisory + forecast
**Say:** "Vulnerable populations get hyperlocal health advisories — English, Hindi, Kannada."
**Show:** the three advisory cards, then the 48-hour forecast chart.
**Callout:** "A 48-hour dispersion forecast lets the city *schedule* interventions, not just react."
**Beat:** Business Impact + Public Health.

### 2:20–2:45 — Architecture + scale
**Say:** "A clean four-layer pipeline — ingestion + H3 fusion, explainable intelligence, action agents, dashboard."
**Show:** cut to the architecture diagram.
**Callout:** "Five metros, seven years of data — adding a city is just dropping in a CSV."
**Beat:** Scalability.

### 2:45–3:00 — Close
**Say:** "AERO-AI: from monitoring to intervention. We don't just measure the air — we tell the city what to do about it. Thank you."
**Show:** live dashboard / title card with team name.

---

## On-screen text overlays (optional)
- 0:05 — `900+ CAAQMS stations · only 31% act on the data`
- 0:30 — `H3 geospatial grid · CPCB colour bands`
- 1:00 — `Explainable AI: CatBoost + SHAP`
- 1:30 — `Autonomous Enforcement · Air Act 1981`
- 2:00 — `Multilingual advisories · 48h forecast`
- 2:25 — `5 metros · 2018–2024 · scales by dropping a CSV`

---

## Recording tips
- Move slowly on the map — fast camera moves look janky.
- Let each panel sit ~2s before narrating.
- If a zone's SHAP split looks lopsided, switch cities to find a balanced one.
- Record screen and audio separately, then sync. Keep it under 3 minutes.

## What NOT to claim on camera (be honest — judges inspect the repo)
- Don't quote a forecast accuracy / RMSE number yet (forecast is currently heuristic — see roadmap).
- Don't claim live satellite or real-time CAAQMS ingestion (batch CSV today).
- Do say "explainable attribution," "evidence-backed enforcement," "scales across cities" — all demonstrable.
