# AERO-AI — Architecture

*ET AI Hackathon 2026 · Problem Statement #5 — Urban Air Quality Intelligence*

This document describes the system architecture, the responsibility of each layer, and the data contract that flows between them.

---

## 1. System overview

AERO-AI is a four-layer pipeline — **Ingestion → Intelligence → Action → Presentation** — that converts raw monitoring data into source-attributed, forecast-aware, actionable interventions.

```mermaid
flowchart LR
    subgraph L1["1 · INGESTION & SPATIAL FUSION"]
        direction TB
        I1["CPCB AQI CSVs<br/>(5 metros, 2018-2024)"]
        I2["Geocode cities → lat/lon"]
        I3["H3 hex indexing (res 8)"]
        I4["Fuse contextual drivers<br/>traffic · industry · biomass<br/>wind · temperature"]
        I1 --> I2 --> I3 --> I4
    end

    subgraph L2["2 · INTELLIGENCE"]
        direction TB
        M1["AttributionEngine<br/>CatBoost regressor"]
        M2["SHAP TreeExplainer<br/>→ source % per zone"]
        M3["ForecastEngine<br/>48h dispersion trajectory"]
        M1 --> M2
    end

    subgraph L3["3 · ACTION (AGENTS)"]
        direction TB
        A1["EnforcementAgent<br/>statutory dispatch order"]
        A2["CitizenAdvisoryAgent<br/>multilingual health alerts"]
    end

    subgraph L4["4 · PRESENTATION (Streamlit)"]
        direction TB
        P1["Geospatial H3 heatmap"]
        P2["KPIs + SHAP panel"]
        P3["Enforcement console"]
        P4["Citizen advisories"]
        P5["48h forecast"]
    end

    L1 --> L2
    L2 --> L3
    L2 --> L4
    L3 --> L4
```

---

## 2. Layer responsibilities

### Layer 1 — Ingestion & Spatial Fusion (`src/ingest.py`)
- **Discovery:** recursively globs `data/**/*.csv`, separating city AQI files from the weather/mobility reference feed.
- **Normalisation:** strips stray columns, infers `City` from filename when absent.
- **Geocoding:** maps each city to a lat/lon centroid, with jitter to distribute monitoring nodes spatially.
- **Spatial indexing:** assigns every record an **H3 cell at resolution 8** (~0.46 km² hexagons) — the spatial primitive for the entire platform.
- **Feature fusion:** attaches contextual driver layers (traffic density, industrial activity, biomass burning, wind speed, temperature) used as attribution features.
- **Output contract:** a single DataFrame with `City, Date, AQI, PM2.5…O3, lat, lon, h3_index, traffic_density, industrial_activity, biomass_burning, wind_speed, temp`.

### Layer 2 — Intelligence (`src/models.py`)
- **`AttributionEngine`** — a `CatBoostRegressor` trained to predict AQI from the five driver features. At inference, a **SHAP `TreeExplainer`** decomposes a zone's prediction into per-source contributions, normalised into four actionable categories:
  - Vehicular Emissions, Industrial Stacks, Biomass/Waste Burning, Meteorological Stagnation.
- **`ForecastEngine`** — produces a 48-hour AQI trajectory using a wind-driven exponential-decay dispersion model (`decay = e^(-0.05 · wind_speed)`), clamped to the valid AQI range.

### Layer 3 — Action / Agents (`src/agents.py`)
- **`EnforcementAgent`** — selects the dominant SHAP source and emits a structured, statutory **dispatch order** (incident ID, target H3 zone, criticality, driver, action protocol, legal authority — Air Act, 1981).
- **`CitizenAdvisoryAgent`** — generates severity-aware health guidance in **English, Hindi, and Kannada**.

### Layer 4 — Presentation (`app.py`)
- Streamlit app with a custom Inter + glassmorphism dark theme.
- **PyDeck `H3HexagonLayer`** (3D extruded, CPCB colour bands, Carto dark basemap) + a flat ground-level pick layer so **raycast hover tooltips** work at every zoom level.
- KPI cards, SHAP attribution chart/table, enforcement console, multilingual advisories, and the 48-hour forecast.

---

## 3. Spatial model: why H3

[Uber H3](https://h3geo.org/) gives uniform, hierarchical hexagonal cells. Hexagons avoid the distortion and ambiguous adjacency of square grids, making them ideal for:
- consistent **zone-level** aggregation of monitoring data,
- clean neighbour analysis for dispersion, and
- a stable key (`h3_index`) shared across the map, attribution, enforcement orders, and tooltips.

Resolution 8 (~460 m edge-to-edge) approximates a city "ward/zone" granularity — the level at which the challenge asks for attribution and intervention.

---

## 4. Data contract (per-zone record)

| Field | Source | Used by |
|---|---|---|
| `h3_index` | Ingestion (H3) | Map, enforcement order, tooltip |
| `AQI` | CPCB CSV / target | KPIs, map elevation/colour, forecast seed |
| `PM2.5 … O3` | CPCB CSV | Feature context |
| `traffic_density, industrial_activity, biomass_burning, wind_speed, temp` | Fusion layer | Attribution features, forecast |
| `lat, lon` | Geocoder | Map view state |

---

## 5. Scalability notes

- **Stateless intelligence** — attribution/forecast are pure functions of a zone record; horizontally scalable per zone.
- **H3 partitioning** — work can be sharded by hex prefix across workers.
- **Pluggable ingestion** — new cities are added by dropping CSVs into `data/`; no code change.
- **Model artefacts** are cached in-process (`@st.cache_resource`); in production they'd be served from a model registry and refreshed on a schedule.

---

## 6. Production evolution (roadmap)

```mermaid
flowchart LR
    subgraph NOW["Prototype (this repo)"]
        N1["Batch CSV ingest"]
        N2["CatBoost + SHAP"]
        N3["Heuristic forecast"]
        N4["Rule-based agents"]
    end
    subgraph NEXT["Production target"]
        X1["Real-time CAAQMS + Sentinel/MODIS feeds"]
        X2["Attribution on real series + confidence"]
        X3["Validated time-series forecast (RMSE vs baseline)"]
        X4["LLM agents (Claude) · regional languages · ward vulnerability"]
    end
    N1 --> X1
    N2 --> X2
    N3 --> X3
    N4 --> X4
```
