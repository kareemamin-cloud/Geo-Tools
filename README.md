# Free geology and mineral-exploration tools

A working list of free / open-source tools that are actually useful for exploration and mine geology: QGIS plugins, Python packages and desktop apps. Every entry links to the project's own source or download page, and each keeps its author's license.

Nothing here is a copy of someone else's code. Install from the source so you get updates and the author keeps the credit.

Collected November 2026. Versions move fast, so check each project's releases page before you install.

## Start here (the short version)

1. Install **QGIS** (free, https://qgis.org) if you have not already.
2. In QGIS: **Plugins > Manage and Install Plugins**, then search for **Isoliner3D**, **Groundwork** and **SGTool**.
3. For 3D work with drillholes, geochemistry and drill planning, install **GeoStrix**.

---

## QGIS plugins

### Isoliner3D
Standalone 3D viewer for geological surfaces and bodies, independent of QGIS's built-in 3D map. Renders rasters as mesh surfaces, builds watertight bed bodies from multiband grids, draws boreholes as stems with labels, shows section planes with traces, and displays polyhedra / TIN / MultiPolygon Z bodies. Also ships 35 Processing tools: thickness, volume and reserves from a bed grid plus a bench report (ore, waste, metal, margin), 3D interpolation by kriging and multilevel B-splines, drillhole traces from downhole surveys by minimum curvature, sample intervals and length-weighted composites, block models from Micromine / Datamine / Surpac, and more.

- License: GPL-2.0-or-later
- Install: QGIS Plugin Repository, search "Isoliner3D" (https://plugins.qgis.org/plugins/isoliner3d/)
- Source: https://github.com/Valery35/qgis-isoliner3d
- Author: Inform++ LLC, Valery Hronusov

### Groundwork (formerly Geophysics Workbench)
Puts geophysical profiles where they belong: on the map, next to the boreholes and the geology. Sections as a panel under the map, crossing lines marked, interpretation kept as ordinary QGIS layers, report plates in the QGIS layout, and everything visible in the 3D view. Works with resistivity (ERT) and seismic refraction (P-wave velocity models, read from Refrapy and pyGIMLi), and reads well logs from LAS files. GPR and seismic reflection are planned.

- License: GPL-2.0
- Requirements: QGIS 4.2+
- Install: download the release ZIP from https://github.com/SebBenJamin/groundwork-qgis/releases, then in QGIS: Plugins > Install from ZIP
- Source: https://github.com/SebBenJamin/groundwork-qgis
- Author: Paul-Benjamin Riedel

### SGTool
Simple potential-field processing: FFT grid filters (RTP, 1VD, band pass, analytic signal, upward continuation, worms), apparent susceptibility and density grids, Henkel plots, and histograms of apparent and measured petrophysics. Built for gravity and magnetic grids and radiometrics.

- License: MIT
- Install: QGIS Plugin Repository, search "SGTool" (https://plugins.qgis.org/plugins/sgtool/)
- Source: https://github.com/swaxi/SGTool
- Author: Mark Jessell

### tomofast-x-q
QGIS helper plugin for the Tomofast-x gravity and magnetic inversion code: set up and run inversions from inside QGIS instead of hand-editing parameter files.

- License: MIT
- Get it: https://github.com/TOMOFAST/tomofast-x-q (see its README for the install steps)
- Needs Tomofast-x itself, below

---

## Drillhole data and resource estimation

### Orebit GeoSuite
Drillhole preparation, assay EDA and resource estimation, offline in the browser. Workflow is Core (drillhole database prep) then Assay (statistics and EDA) then Resource. Runs locally with no server.

- License: GPL-3.0-only
- Get it: https://github.com/ghoziankarami/geosuite
- Author: Ghozian Karami / Orebit

### Baselode Darkmine
Python and JavaScript toolkit for drillhole data: import, desurveying and 3D views. Useful as a library when you want to script drillhole handling instead of clicking through software.

- License: GPL-3.0-or-later
- Get it: https://github.com/darkmine-oss/baselode

### GEOVALID
Windows application for drillhole database validation: collar to survey to intervals, with checks for duplicates, overlaps, gaps and coverage. Built by an exploration consultant for exploration teams.

- License / price: not stated publicly, and no public download link found
- Contact the author for a build: Ali Alinaghi (https://www.linkedin.com/in/alialinaghi72)
- Post describing it: https://www.linkedin.com/posts/alialinaghi72_mineralexploration-resourceestimation-activity-7497958422269763584-EFdM

---

## 3D modelling and exploration software

### GeoStrix
Free 3D software for mineral exploration on Windows: drillholes with desurveying, geochemistry, geophysics, drill planning. Reads Excel / CSV / shapefile / GeoPackage / GeoTIFF, and exports the whole project to Google Earth. The installer includes the Python engine used for implicit modelling and inversions, and it updates itself.

- License: MIT
- Site: https://geostrix.com/
- Source: https://github.com/Matt-Mendes-ai/geostrix
- Author: Matt Mendes

### GemPy
Python library for implicit 3D structural geological modelling, with uncertainty analysis. The standard open-source option when you want to build a 3D model from surfaces, orientations and stratigraphic pile, and script it. Latest stable release 2026.0.3 (June 2026); the 2026.2.0a5 alpha is newer (Nov 2026).

- License: EUPL-1.2
- Install: `pip install gempy`
- Get it: https://github.com/gempy-project/gempy

### pyvista-krige
Kriging on top of PyVista. Installing it adds a `krige` accessor to every PyVista dataset and plotter, so samples held as point data can be kriged onto a grid, image or surface without leaving PyVista. It wraps PyKrige's ordinary and universal kriging in 2D and 3D and adds drift terms, directional and anisotropic variograms, k-fold and leave-one-out scoring, kriging variance and exceedance probability, cell declustering, conditional simulation, and a variogram slider that re-kriges a coarse preview as you tune it. Prediction runs in memory-bounded chunks. Young project: v0.1.0 is its only release on PyPI so far (Nov 2026).

- License: MIT
- Install: `pip install pyvista-krige` (Python 3.11+); `pip install "pyvista-krige[all]"` adds GSTools models and regression/classification kriging
- Source: https://github.com/kleongf/pyvista-krige
- Author: Kevin Fong

---

## Remote sensing, mapping and geophysics extras

### pyGeoMapper
Python package that turns satellite imagery and DEMs into first-pass geological maps, cross-sections and 3D block models, plus surface-change detection (difference of DEMs) and terrain complexity measures. Ships five notebooks that walk through every module on public data.

- License: AGPL-3.0-or-later
- Install: `pip install pygeomapper`
- Source: https://github.com/GeoLarryLai/pyGeoMapper
- Docs: https://www.geolarrylai.com/projects/pyGeoMapper/
- Author: Larry Syu-Heng Lai

### Tomofast-x
Gravity and magnetic inversion in parallel, with petrophysical constraints. The heavy lifting behind tomofast-x-q. Needs a Linux or WSL build with MPI.

- License: MIT
- Source: https://github.com/TOMOFAST/Tomofast-x
- Manual: https://github.com/TOMOFAST/Tomofast-manual

### Refrapy
Program for seismic refraction data processing (picking, travel-time inversion). Groundwork reads the velocity models it produces.

- License: MIT
- Source: https://github.com/AlgoSismos/Refrapy

### geoapps (Mira Geoscience)
Open-source Python notebook apps for geophysical inversion and interpretation, running on Geoscience ANALYST.

- License: MIT
- Source: https://github.com/MiraGeoscience/geoapps

### Eigenform GeoCluster research harness
Research agent for exploration data: cleans assays, clusters geochemistry, ranks anomalies and reads reports.

- License: Apache-2.0
- Source: https://github.com/EigenformAI/geocluster-research-harness

---

## Catalogs and curated lists

Worth bookmarking: these keep growing and are the fastest way to find a tool for a specific job.

- **XploraHub, open-source exploration and mining tools**: https://xplorahub.com/open-source (tools by listed companies, curated lists, and 75 public data portals in 11 countries)
- **Awesome Mineral Exploration**: https://github.com/XploraHub/awesome-mineral-exploration (geophysical inversion, drillholes, prospectivity mapping, geochemistry, remote sensing, drones and point clouds)
- **Awesome Open Geoscience**: https://github.com/softwareunderground/awesome-open-geoscience
- **Geoscience data portals (XploraHub)**: Catalogue of 76 government geoscience data portals for mineral exploration (Australia, Canada, USA, UK/Ireland, Sweden, Finland, Norway, Greenland, Saudi Arabia, India). For each portal: what it holds, how to get the data, the licence, what to watch out for and when it was last checked. Also ships portals.csv, endpoints.csv and ready-made QGIS WMS/WFS connection files. License: data CC BY 4.0, code MIT (the portals themselves have their own licences, check each one). https://github.com/XploraHub/geoscience-data-portals
- **GeoKniga**: Free, non-commercial Russian geological portal and library. Downloadable books and textbooks on geology, mineralogy, petrography, structural geology, geochemistry, ore geology and palaeontology, plus geological maps and lecture material. No registration needed to read or download. Mostly in Russian. Won the 2016 award of the Russian Geological Society (ROSGEO). Rights: materials are posted for reference and stay with their owners, so check each item before reuse. https://www.geokniga.org/

---

## More open-source repositories (added 28 Nov 2026)

Each entry was checked on its GitHub page on 28 Nov 2026: licence as shown by GitHub, not archived, and pushed to within the last few weeks.

### Mira Geoscience stack
- **geoapps**: Python notebook apps for geophysical inversion and interpretation, built on Mira Geoscience's open code and the geoh5 format. Conda install, see its README. License: MIT. https://github.com/MiraGeoscience/geoapps
- **geoh5py**: Python API for geoh5, an open file format for geoscientific data (drillholes, surveys, models). Lets you script what geoapps and Geoscience ANALYST read and write. License: LGPL-3.0. https://github.com/MiraGeoscience/geoh5py
- **geoapps-utils**: Utility functions shared by the Mira applications. Small, mostly useful if you build on geoapps. License: MIT. https://github.com/MiraGeoscience/geoapps-utils

### Geophysics
- **SimPEG**: Simulation and parameter estimation in geophysics. Gradient-based forward modelling and inversion for gravity, magnetics, EM and DC resistivity. License: MIT. https://github.com/simpeg/simpeg
- **pyGIMLi**: Geophysical inversion and modelling library, strong on ERT and seismic refraction. License: Apache-2.0 (stated in its README). https://github.com/gimli-org/gimli
- **Harmonica**: Forward modelling, inversion and processing of gravity and magnetic data. License: BSD-3-Clause. https://github.com/fatiando/harmonica

### 3D modelling, statistics and data
- **LoopStructural**: Open-source 3D structural geological modelling library. License: MIT. https://github.com/Loop3D/LoopStructural
- **GSTools**: Geostatistical toolbox: variogram estimation, covariance models, kriging, random fields. License: LGPL-3.0. https://github.com/GeoStat-Framework/GSTools
- **lasio**: Read and write well-log data in LAS files with Python. License: MIT. https://github.com/kinverarity1/lasio
- **PyVista**: 3D visualisation and mesh analysis, handy for drillholes and block models. License: MIT. https://github.com/pyvista/pyvista

---

## GIS, geochemistry and ground radar (added 28 Nov 2026)

Checked on GitHub on 28 Nov 2026: licence as shown by GitHub, not archived, pushed to within the last 12 months.

### GIS and mapping
- **QGIS**: The free desktop GIS behind most of the plugins above. License: GPL-2.0. https://github.com/qgis/QGIS (install from https://qgis.org)
- **GeoPandas**: Python tools for geographic data: read shapefiles and GeoPackages, join, buffer, project, export. License: BSD-3-Clause. https://github.com/geopandas/geopandas
- **WhiteboxTools**: Geospatial analysis platform with 500+ tools for terrain, hydrology and LiDAR. License: MIT. https://github.com/jblindsay/whitebox-tools
- **PyGMT**: Python interface to the Generic Mapping Tools, for publication-quality geoscience maps and grids. License: BSD-3-Clause. https://github.com/GenericMappingTools/pygmt

### Geochemistry and modelling
- **pyrolite**: Tools for geochemical data: compositional transforms, normalisation, classification diagrams. License: MIT. https://github.com/morganjwilliams/pyrolite
- **GemGIS**: Spatial data processing for geomodelling: prepares maps, boreholes and DEMs as input for GemPy. License: LGPL-3.0. https://github.com/cgre-aachen/gemgis

### Geophysics
- **gprMax**: Simulates electromagnetic wave propagation, mainly for ground-penetrating radar. License: GPL-3.0. https://github.com/gprMax/gprMax

Gap: no actively maintained, clearly licensed open-source mining-engineering repo (pit design, scheduling) passed these checks yet.

---

## Found on LinkedIn: mining and field tools (added 28 Nov 2026)

Both repos were seen in LinkedIn posts and then checked on GitHub on 28 Nov 2026: licence as shown by GitHub, not archived, recent push.

- **Incline Design**: Free open-source mine design and planning package for mining engineers, geologists and surveyors (mine design, geological modelling, geospatial data). Young project, started Aug 2026, so expect rough edges. License: MIT. https://github.com/Incline-Developers/Incline-Design (site: https://inclinedesign.net)
- **segmenteverygrain**: SAM-based model that finds grains in photos and measures their size and shape. Useful for core, thin-section and outcrop images. License: Apache-2.0. https://github.com/zsylvester/segmenteverygrain

---

## Machine-checked maths behind our code (added 7 Dec 2026)

**Formal Papers** by Google DeepMind: research mathematics and computer science re-written in Lean 4, where the proof checker verifies every step. The papers sit in repositories sharded by publication period, the shared definitions and theorems sit in PaperLib. Apache-2.0. https://github.com/google-deepmind/formal-papers

We do not run Lean. What we take is the statement: admissible variograms, ordinary kriging as the best linear unbiased predictor, nonsingular RBF interpolation, and error bounds in terms of data spacing. The mapping from each result to the part of our modelling code it backs, with the exact theorem names and the limits of each one, is in [formal-papers.md](formal-papers.md). `check_formal_papers.py` verifies those citations against the live repository: module present, declaration present, no `sorry`, no unproved megatheorem axiom.

---

## Notes on licenses

- **MIT, Apache-2.0, EUPL-1.2**: permissive. Use them at work, modify them, ship the results. Apache-2.0 adds a patent grant and requires keeping the notices.
- **GPL-2.0, GPL-3.0, AGPL-3.0**: copyleft. Using them internally is fine. If you distribute a modified version (or, for AGPL, run it as a network service), you have to publish your changes under the same license. Do not paste GPL code into a closed product.
- This repository only contains links and notes. The code stays with its authors.


> **Linko scan (batch 1, 6 Dec 2026)** - 25 curated items (10 open-source tools, 5 open-data sources, 5 references/methods, 5 licensed field photos) plus 12 build ideas and 10 interface patterns worth copying. Full list, licences and credits: [LINKO_SCAN.md](LINKO_SCAN.md).

---

## Surface delivery gate (added 7 Dec 2026)

`surface_guards.py` is the gate before any surface delivery: it takes the contact points a surface was fitted to and prints one row per surface for five numbers (reproduction of its own points, crossings with the surface below, overshoot of the data range, TV against a linear interpolant of the same points, and how far the surface moves when one point is removed), exiting non-zero if any check fails. The limits are criteria, not measurements: zero crossings, overshoot at most 5% of the data range, reproduction within 1e-6 m, and TV at most 1.25x the linear interpolant (the one number that is an opinion); drop-one sensitivity is reported, not judged. The condition number is deliberately not a check: on the six Castle Hill contact surfaces it read 4e22-8e23 while the fit still reproduced its own points to 0.000 m, so a gate on cond would reject good surfaces and pass inverted ones.
