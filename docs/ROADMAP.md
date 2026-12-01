# Technical Roadmap – GeoAI Forest Degradation Monitoring

## Phase 0 – Foundation (Current)

**Goal**: Reproducible multi-temporal SAR + optical cubes over test AOIs and a working baseline change detection model.

- [x] Repository scaffolding & professional README
- [x] STAC loader skeleton (Sentinel-1 / Sentinel-2)
- [ ] Define 2–3 fixed Amazon AOIs with known degradation history (PRODES/DETER cross-reference)
- [ ] Implement speckle filtering (Refined Lee + multi-temporal options)
- [ ] Terrain correction + layover/shadow masking
- [ ] Build Xarray/Zarr time cubes at 20 m
- [ ] Baseline U-TAE or simple temporal CNN for binary change detection
- [ ] Basic metrics (IoU, F1, precision-recall) on held-out periods

## Phase 1 – Multi-Sensor Fusion & Foundation Models

**Goal**: Move from optical+SAR stacking to true fusion and leverage pretrained geospatial models.

- [ ] ALOS-2 / PALSAR L-band integration (or high-quality substitute archives)
- [ ] GEDI canopy height change features (or equivalent height proxies)
- [ ] Attention-based optical-SAR fusion module
- [ ] Fine-tune / adapt Prithvi or Clay on the multi-sensor cubes
- [ ] Multi-class head: selective logging vs. road opening vs. fire scar vs. natural disturbance
- [ ] Ablation studies (C-band only vs C+L vs +GEDI)

## Phase 2 – Operational Pipeline & Alerts

**Goal**: From research prototype to usable early-warning system.

- [ ] End-to-end training + inference pipeline (Hydra + Lightning)
- [ ] Raster → vector polygonization with morphological cleaning
- [ ] PostGIS seasonal false-positive filters (phenology, known agriculture, etc.)
- [ ] Confidence calibration and alert ranking
- [ ] Lightweight Streamlit / FastAPI dashboard for AOI monitoring
- [ ] Validation against official Brazilian products (PRODES, DETER, MapBiomas)

## Phase 3 – Scale, Robustness & Production Readiness

**Goal**: Continental-scale capability and scientific/operational maturity.

- [ ] Distributed processing (Dask + GPU / Apache Sedona)
- [ ] Near-real-time / weekly update cadence
- [ ] Active learning loop for hard negatives
- [ ] Uncertainty quantification and model cards
- [ ] Scientific paper + open model release (if data licenses allow)
- [ ] Integration points with existing monitoring systems

---

### Success Metrics (Initial Targets)

| Metric                        | Phase 0 Target | Phase 2 Target |
|-------------------------------|----------------|----------------|
| Pixel F1 (change)             | > 0.55         | > 0.70         |
| Polygon precision (alerts)    | –              | > 0.65         |
| False positive rate (seasonal)| –              | < 25%          |
| Latency (AOI 50×50 km)        | offline        | < 6 h          |

---

*Last updated: 2026-12-01*
