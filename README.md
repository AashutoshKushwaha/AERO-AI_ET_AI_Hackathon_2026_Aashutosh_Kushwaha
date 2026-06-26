# AERO-AI — Autonomous Urban Air Quality Intelligence

> **ET AI Hackathon 2026 · Problem Statement #5 — AI-Powered Urban Air Quality Intelligence for Smart City Intervention**
> *Theme: Smart Cities / Environmental Intelligence / Geospatial Analytics / Public Health*

AERO-AI moves city administrations **from reactive monitoring to proactive, evidence-based intervention**. It fuses air-quality monitoring data onto a geospatial hex grid, attributes pollution to its likely sources, forecasts the next 48 hours, and turns that intelligence into two concrete actions: **statutory enforcement protocols** and **hyperlocal multilingual citizen advisories**.

India deploys 900+ CAAQMS stations, yet a 2024 CAG audit found only **31%** of monitored cities have any actionable response protocol linked to the readings. *The data exists; the intelligence layer to act on it does not.* AERO-AI is that intelligence layer.

---

## Table of Contents
- [What it does](#what-it-does)
- [Live demo flow](#live-demo-flow)
- [Architecture](#architecture)
- [Tech stack](#tech-stack)
- [Project structure](#project-structure)
- [Getting started](#getting-started)
- [Data](#data)
- [Alignment with the challenge](#alignment-with-the-challenge)
- [Roadmap](#roadmap)

---

## What it does

| Capability | Maps to challenge component | Where |
|---|---|---|
| **Geospatial risk heatmap** — H3 hexagonal grid, 3D extrusion, CPCB AQI colour bands, hover raycast tooltips (zone · AQI · category) | Geospatial Source Attribution Engine | `app.py`, `src/ingest.py` |
| **Source attribution** — CatBoost + SHAP decomposes AQI into Vehicular / Industrial / Biomass / Meteorological drivers | Geospatial Source Attribution Engine | `src/models.py` |
| **48-hour dispersion forecast** — wind-driven decay trajectory per zone | Hyperlocal Predictive Forecasting Agent | `src/models.py` |
| **Autonomous enforcement agent** — generates a statutory dispatch order keyed to the dominant local source (Air Act, 1981) | Enforcement Intelligence & Prioritisation Agent | `src/agents.py` |
| **Hyperlocal citizen advisory** — multilingual health warnings (English / Hindi / Kannada) by AQI severity | Citizen Health Risk Advisory System | `src/agents.py` |
| **Multi-city coverage** — Bangalore, Chennai, Delhi, Hyderabad, Mumbai | Multi-City Comparative Dashboard | `data/` |

---

## Live demo flow

1. **Select an urban centre** in the sidebar → KPI cards update (avg AQI + CPCB category, active nodes, high-risk zones, enforcement SLA).
2. **Read the map** — each H3 hexagon is one zone, coloured by CPCB band and extruded by AQI. Hover (raycast) any hex — even when zoomed to street level — to read its zone name, AQI, and category.
3. **Inspect attribution** — the SHAP panel breaks the selected zone's AQI into its source drivers.
4. **Trigger enforcement** — generates a machine-readable dispatch order for the dominant source.
5. **Push advisories** — severity-aware health guidance in three languages.
6. **Forecast** — 48-hour AQI trajectory for the zone.

---

## Architecture

```mermaid
flowchart TD
    subgraph SOURCES["Data Sources"]
        A1["CPCB AQI CSVs<br/>5 metros · 2018-2024"]
        A2["Weather / Mobility feed"]
        A3["Contextual feature layers<br/>traffic · industry · biomass · wind · temp"]
    end

    subgraph INGEST["Ingestion & Spatial Fusion — src/ingest.py"]
        B1["Load & merge city CSVs"]
        B2["Geocode → lat/lon"]
        B3["H3 spatial indexing (res 8)"]
        B4["Feature fusion + AQI target"]
    end

    subgraph INTEL["Intelligence Layer — src/models.py"]
        C1["AttributionEngine<br/>CatBoost regressor"]
        C2["SHAP TreeExplainer<br/>source decomposition"]
        C3["ForecastEngine<br/>48h dispersion trajectory"]
    end

    subgraph AGENTS["Action Layer — src/agents.py"]
        D1["EnforcementAgent<br/>statutory dispatch order"]
        D2["CitizenAdvisoryAgent<br/>multilingual health alerts"]
    end

    subgraph UI["Presentation — app.py (Streamlit)"]
        E1["H3 geospatial heatmap (PyDeck)"]
        E2["KPI cards + SHAP attribution"]
        E3["Enforcement console + advisories"]
        E4["48h forecast chart"]
    end

    A1 --> B1
    A2 --> B4
    A3 --> B4
    B1 --> B2 --> B3 --> B4
    B4 --> C1 --> C2
    B4 --> C3
    C2 --> D1
    B4 --> D2
    C2 --> E2
    B3 --> E1
    C3 --> E4
    D1 --> E3
    D2 --> E3
```

A rendered, annotated version lives in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

---

## Tech stack

| Layer | Technology |
|---|---|
| UI / App | Streamlit 1.32 (custom Inter + glassmorphism theme) |
| Geospatial | Uber H3 (hex indexing), PyDeck / deck.gl (3D H3HexagonLayer, Carto basemap) |
| ML — attribution | CatBoost gradient boosting + SHAP explainability |
| ML — forecast | Wind-driven atmospheric dispersion trajectory model |
| Data | pandas, NumPy |
| Language | Python 3.12 |

---

## Project structure

```
aero_ai_hackathon/
├── app.py                  # Streamlit application (UI + orchestration)
├── requirements.txt
├── .streamlit/
│   └── config.toml         # dark theme
├── src/
│   ├── ingest.py           # data load, geocode, H3 fusion, feature engineering
│   ├── models.py           # AttributionEngine (CatBoost+SHAP), ForecastEngine
│   └── agents.py           # EnforcementAgent, CitizenAdvisoryAgent
├── data/
│   ├── archive/            # 5 city AQI CSVs (2018-2024)
│   └── weather_mobility.csv
└── docs/
    ├── ARCHITECTURE.md     # architecture diagram + component notes
    └── DEMO_SCRIPT.md      # demo video narration + shot list
```

---

## Getting started

**Prerequisites:** Python 3.12, Windows/macOS/Linux.

```bash
# 1. Create & activate a virtual environment
python -m venv venv
venv\Scripts\activate           # Windows
# source venv/bin/activate      # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

> **Note on `h3` / `shap`:** on Python 3.12 use wheel-shipping versions (`h3>=4.0`, `shap>=0.46`) — the older pinned versions require a C++ build toolchain. `requirements.txt` is already set accordingly.

---

## Data

- **5 metros:** Bangalore, Chennai, Delhi, Hyderabad, Mumbai
- **Span:** daily records, **2018-01-01 → 2024-12-31** (~12,600 rows)
- **Pollutants:** AQI, PM2.5, PM10, NO₂, SO₂, CO, O₃
- Contextual driver layers (traffic density, industrial activity, biomass burning, wind speed, temperature) are fused per zone to power source attribution.

CSVs live in `data/archive/`. The ingestion layer discovers them recursively, so dropping additional city files in `data/` extends coverage automatically.

---

## Alignment with the challenge

**Expected deliverables**

| Deliverable | Status |
|---|---|
| Working Prototype | ✅ `app.py` |
| Architecture Diagram | ✅ [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) |
| Presentation Deck | ✅ `docs/AERO-AI_Deck.pptx` |
| Demo Video | ✅ Script & shot list in [`docs/DEMO_SCRIPT.md`](docs/DEMO_SCRIPT.md) |

**Judging criteria** — Innovation 25% · Business Impact 25% · Technical Excellence 20% · Scalability 15% · User Experience 15%.

---

## Roadmap

These are the next "intrinsics" to deepen technical credibility against the challenge's accuracy-based evaluation focus:

- [ ] Train attribution **on the real CPCB AQI series** (not a synthetic target) and surface **statistical confidence scores**.
- [ ] Replace the heuristic forecast with a validated time-series model; report **RMSE vs a persistence baseline**.
- [ ] Add a **multi-city comparative** view (trends + intervention effectiveness).
- [ ] LLM-backed advisories (Claude) with **per-city regional languages** (e.g. Tamil for Chennai) and ward-level vulnerability mapping.
- [ ] Integrate **satellite (Sentinel/MODIS) thermal anomalies** and real-time CAAQMS feeds.

---

*Built for the ET AI Hackathon 2026.*
