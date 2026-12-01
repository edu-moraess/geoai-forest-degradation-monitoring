# GeoAI Forest Degradation Monitoring

**Early detection of selective logging, clandestine roads and fire scars in tropical forests under persistent cloud cover.**

Multi-sensor fusion pipeline combining **Sentinel-1 (C-band SAR)**, **ALOS-2/PALSAR (L-band SAR)**, **Sentinel-2 optical** and **GEDI LiDAR** canopy height profiles. Powered by geospatial foundation models (Prithvi, Clay, SatMAE) and temporal attention architectures (U-TAE / ConvLSTM).

---

## Problem Statement

In regions such as the Amazon, optical imagery is unusable for months due to cloud cover. Selective logging and illegal road opening leave subtle structural and radiometric signatures that are invisible to traditional change detection but detectable through multi-frequency SAR + canopy height change + temporal deep learning.

This project aims to produce **polygon-level early alerts** with low false positive rates by combining:

- Speckle-filtered, terrain-corrected SAR time series
- Optical-SAR fusion cubes
- Foundation model embeddings + temporal attention
- Vector post-processing and seasonal false-positive filtering in PostGIS

---

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Data Lake (STAC / COG / GeoParquet)         │
│  Sentinel-1  │  ALOS-2  │  Sentinel-2  │  GEDI  │  Ancillary    │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              Preprocessing & Cube Construction                  │
│  • Radiometric + geometric co-registration                      │
│  • Speckle filtering (Lee / Refined Lee / multi-temporal)       │
│  • Terrain correction + layover/shadow masking                  │
│  • Xarray / Zarr multi-dimensional cubes                        │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                 Multi-Sensor Fusion & Embedding                 │
│  • Optical + SAR band stacking / attention fusion               │
│  • Foundation models (Prithvi / Clay / SatMAE)                  │
│  • Temporal Attention Encoder (U-TAE) or ConvLSTM               │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              Change / Anomaly Detection Head                    │
│  • Pixel / patch level degradation probability                  │
│  • Selective logging vs. clear-cut vs. fire scar discrimination │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                 Vector Post-Processing & Alerts                 │
│  • Raster → vector (polygonization)                             │
│  • Morphological filtering + seasonal rules (PostGIS)           │
│  • Confidence scoring + automatic alert generation              │
└─────────────────────────────────────────────────────────────────┘
```

---

## Repository Structure

```
geoai-forest-degradation-monitoring/
├── configs/                  # Hydra / YAML experiment configs
├── data/                     # Local sample data & STAC catalogs (gitignored large files)
├── docs/                     # Architecture decision records, papers, roadmap
├── notebooks/                # Exploratory analysis & model prototyping
├── src/
│   ├── data/                 # Ingestion, STAC, preprocessing, cube builders
│   ├── fusion/               # Optical-SAR fusion modules
│   ├── models/               # U-TAE, Prithvi adapters, detection heads
│   ├── postprocess/          # Vectorization, PostGIS filters, alert logic
│   └── utils/                # Geo helpers, visualization, metrics
├── tests/
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Core Technologies

| Layer                    | Stack                                      |
|--------------------------|--------------------------------------------|
| Data access              | pystac, planetary-computer, stackstac, odc |
| Cube / array             | Xarray, Zarr, Dask                         |
| SAR processing           | snappy / pyroSAR, xarray-spatial           |
| Deep Learning            | TorchGeo, PyTorch, Lightning, Prithvi      |
| Spatial DB               | PostGIS, GeoAlchemy2, Apache Sedona        |
| Indexing                 | H3, S2                                     |
| Orchestration            | Hydra, Prefect / Flyte (future)            |

---

## Roadmap (Phased)

### Phase 0 – Foundation (current)
- [x] Repository scaffolding
- [ ] STAC-based data access for Sentinel-1/2 over Amazon test AOIs
- [ ] Speckle filtering + terrain correction pipeline
- [ ] Baseline U-TAE / temporal CNN change detection

### Phase 1 – Multi-sensor Fusion
- [ ] ALOS-2 / PALSAR L-band integration
- [ ] GEDI canopy height change features
- [ ] Optical-SAR attention fusion module
- [ ] Prithvi / Clay fine-tuning experiments

### Phase 2 – Operational Pipeline
- [ ] End-to-end training & inference pipeline
- [ ] PostGIS alert generation + seasonal FP filtering
- [ ] Confidence calibration & active learning loop
- [ ] Streamlit / FastAPI monitoring dashboard

### Phase 3 – Scale & Production
- [ ] Distributed processing (Sedona / Dask + GPU)
- [ ] Near-real-time alerting (weekly / bi-weekly)
- [ ] Validation against PRODES / DETER / ground truth
- [ ] Model card + scientific paper draft

---

## Target AOIs (Initial)

- Amazonas / Pará / Mato Grosso border regions with known selective logging pressure
- Areas with high cloud persistence and existing PRODES/DETER records for validation

---

## Citation & Inspiration

- Prithvi-EO (NASA/IBM)
- U-TAE (Garnot & Landrieu)
- TorchGeo, Clay Foundation Model, SatMAE
- PRODES / DETER (INPE) as operational reference

---

**Status**: Early scaffolding – Phase 0  
**Maintainer**: Eduardo Moraes (@edu-moraess)
