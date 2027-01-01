# Awesome Wetlands [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Open data, tools, models and papers for wetlands, coasts and ecosystem change.

Data and tools are free to use. Links are checked every week. **[Search the list on the site](https://beisekenovnail.github.io/awesome-wetlands/)**

<a href="https://beisekenovnail.github.io/awesome-wetlands/"><img src="docs/site.png" alt="Search for mangrove on the site" width="640"></a>

**New here?** Start with [Global Mangrove Watch](https://www.globalmangrovewatch.org) for maps, [Planetary Computer](https://planetarycomputer.microsoft.com/catalog) for satellite data, the [Coastal Carbon Library](https://github.com/Smithsonian/CCN-Data-Library) for soil cores and [CoastSat](https://github.com/kvos/CoastSat) for shorelines.

## Contents

- [Wetland maps](#wetland-maps)
- [Satellite data](#satellite-data)
- [Field data](#field-data)
- [Water level, tides and storms](#water-level-tides-and-storms)
- [Tools for coasts and tides](#tools-for-coasts-and-tides)
- [Tools for time series](#tools-for-time-series)
- [Tipping points and resilience](#tipping-points-and-resilience)
- [Carbon, fluxes and species](#carbon-fluxes-and-species)
- [Models](#models)
- [Machine learning](#machine-learning)
- [Key papers](#key-papers)
- [Books and courses](#books-and-courses)
- [Communities](#communities)
- [Related lists](#related-lists)

## Wetland maps

- [Global Mangrove Watch](https://www.globalmangrovewatch.org) - Mangrove area and its change for every country.
- [Global Intertidal Change](https://www.intertidal.app) - Tidal flats of the world from Landsat, 1984 to 2016.
- [Global tidal wetland change](https://doi.org/10.1126/science.abm9583) - Losses and gains of tidal flats, marshes and mangroves, 1999 to 2019.
- [Global tidal marshes](https://doi.org/10.1111/geb.13852) - Map of tidal marshes at 10 m for 2020.
- [GLWD v2](https://doi.org/10.5194/essd-17-2277-2025) - Lakes, rivers and wetlands of the world in 33 classes.
- [GWL_FCS30](https://doi.org/10.5194/essd-15-265-2023) - Global wetland map at 30 m with inland and coastal types.
- [National Wetlands Inventory](https://www.fws.gov/program/national-wetlands-inventory) - Official wetland map of the USA.
- [C-CAP](https://coast.noaa.gov/digitalcoast/data/ccapregional.html) - Land cover and its change along the coasts of the USA.
- [Copernicus Coastal Zones](https://land.copernicus.eu/en/products/coastal-zones) - Land cover and land use along the coasts of Europe.
- [Global Surface Water](https://global-surface-water.appspot.com) - Where and when there was open water since 1984.
- [ESA WorldCover](https://planetarycomputer.microsoft.com/dataset/esa-worldcover) - Land cover at 10 m with classes for herbaceous wetland and mangrove.
- [Dynamic World](https://dynamicworld.app) - Land cover from each Sentinel-2 image, with a class for flooded vegetation.
- [Allen Coral Atlas](https://allencoralatlas.org) - Shallow reefs and seagrass of the tropics.
- [Ocean+ Habitats](https://habitats.oceanplus.org) - Mangrove, seagrass, saltmarsh and coral area by country.
- [TIDE](https://tidal-tipping.com) - Tipping points of tidal wetlands in the USA.

## Satellite data

- [Planetary Computer](https://planetarycomputer.microsoft.com/catalog) - Sentinel, Landsat, MODIS and more through one open interface.
- [Earth Engine Data Catalog](https://developers.google.com/earth-engine/datasets) - Petabytes of images ready for analysis in the browser.
- [Awesome GEE Community Catalog](https://gee-community-catalog.org) - Datasets that the community added to Earth Engine.
- [Copernicus Data Space](https://dataspace.copernicus.eu) - Official source of Sentinel images.
- [EarthExplorer](https://earthexplorer.usgs.gov) - Landsat, air photos and elevation from USGS.
- [AppEEARS](https://appeears.earthdatacloud.nasa.gov) - Time series of NASA products for your points or areas, without code.
- [Registry of Open Data on AWS](https://registry.opendata.aws) - Large public datasets in the cloud.

## Field data

- [Coastal Carbon Library](https://github.com/Smithsonian/CCN-Data-Library) - Soil cores and carbon from tidal wetlands around the world.
- [NERRS data](https://cdmo.baruch.sc.edu) - Water quality and weather from estuarine reserves of the USA.
- [CRMS](https://www.lacoast.gov/crms/) - Water level, salinity, vegetation and elevation of Louisiana wetlands.
- [AmeriFlux](https://ameriflux.lbl.gov) - Carbon, water and energy fluxes across the Americas.
- [FLUXNET](https://fluxnet.org) - Flux towers of the whole world in one format.
- [FLUXNET-CH4](https://fluxnet.org/data/fluxnet-ch4-community-product/) - Methane fluxes, many of them from wetlands.
- [PhenoCam](https://phenocam.nau.edu/webcam/) - Daily photos of vegetation and greenness series.
- [EDI](https://edirepository.org) - Archive of ecological data, including the long-term research sites.
- [LTER](https://lternet.edu) - Network of long-term ecological research sites, several of them in salt marshes.
- [NEON](https://www.neonscience.org) - Standard ecological measurements at sites across the USA.
- [GBIF](https://www.gbif.org) - Records of species from all countries.

## Water level, tides and storms

- [NOAA Tides and Currents](https://tidesandcurrents.noaa.gov) - Tide gauges of the USA with an open interface.
- [GESLA](https://gesla787883612.wordpress.com) - Hourly and faster sea level from gauges around the world.
- [PSMSL](https://psmsl.org) - Monthly and yearly mean sea level, some records longer than a century.
- [USGS Water Data](https://waterdata.usgs.gov) - River flow, water level and quality in the USA.
- [IBTrACS](https://www.ncei.noaa.gov/products/international-best-track-archive) - Tracks and strength of all tropical cyclones.
- [Sea Level Rise Viewer](https://coast.noaa.gov/slr/) - Flooding and marsh change at different sea levels in the USA.
- [IPCC AR6 Sea Level Projection Tool](https://sealevel.nasa.gov/data_tools/17) - Sea level projections for any coast.
- [Copernicus Marine](https://marine.copernicus.eu) - Sea level, temperature, salinity and waves of the ocean.

## Tools for coasts and tides

- [CoastSat](https://github.com/kvos/CoastSat) - Shorelines from Landsat and Sentinel-2. `Python`
- [CoastSeg](https://github.com/SatelliteShorelines/CoastSeg) - Shorelines on an interactive map with image segmentation. `Python`
- [DEA Coastlines](https://github.com/GeoscienceAustralia/dea-coastlines) - Yearly shorelines corrected for the tide. `Python`
- [DEA Intertidal](https://github.com/GeoscienceAustralia/dea-intertidal) - Elevation and exposure of the intertidal zone. `Python`
- [eo-tides](https://github.com/GeoscienceAustralia/eo-tides) - Adds the tide to each satellite image. `Python`
- [pyTMD](https://github.com/pyTMD/pyTMD) - Tide prediction from global tide models. `Python`
- [UTide](https://github.com/wesleybowman/UTide) - Tidal analysis of your own records. `Python`
- [noaa_coops](https://github.com/GClunies/noaa_coops) - Downloads NOAA tide gauges. `Python`
- [dataRetrieval](https://github.com/DOI-USGS/dataRetrieval) - Downloads USGS water data. `R`
- [dataretrieval-python](https://github.com/DOI-USGS/dataretrieval-python) - The same for Python. `Python`
- [DSAS](https://www.usgs.gov/centers/whcmsc/science/digital-shoreline-analysis-system-dsas) - Rates of shoreline change from USGS.
- [Water level logger](https://github.com/beisekenovnail/water-level-logger) - Turns Solinst logger files into water depth in the browser.

## Tools for time series

- [Satellite time series recipes](https://github.com/beisekenovnail/satellite-time-series-recipes) - Ten common problems with Sentinel-2, Landsat and MODIS and their fixes. `Python`
- [Awesome Spectral Indices](https://github.com/awesome-spectral-indices/awesome-spectral-indices) - Formulas of spectral indices for many sensors.
- [geemap](https://github.com/gee-community/geemap) - Earth Engine with interactive maps. `Python`
- [xarray](https://github.com/pydata/xarray) - Arrays with time and coordinates, the base of most tools here. `Python`
- [odc-stac](https://github.com/opendatacube/odc-stac) - Loads satellite images from open catalogs into xarray. `Python`
- [Xee](https://github.com/google/Xee) - Opens Earth Engine collections in xarray. `Python`
- [sits](https://github.com/e-sensing/sits) - Classification of satellite image time series. `R`
- [LandTrendr](https://github.com/eMapR/LT-GEE) - Breaks and trends in yearly Landsat series. `Earth Engine`
- [CCDC](https://github.com/GERSL/CCDC) - Change detection from all available Landsat images. `MATLAB`
- [bfast](https://github.com/bfast2/bfast) - Breaks in trend and season. `R`
- [Rbeast](https://github.com/zhaokg/Rbeast) - Change points, trend and season with their uncertainty. `R` `Python` `MATLAB`
- [phenofit](https://github.com/eco-hydro/phenofit) - Start and end of the growing season. `R`
- [TIMESAT](https://web.nateko.lu.se/timesat/timesat.asp) - Smoothing and seasonality of satellite series.
- [pyMannKendall](https://github.com/mmhs013/pyMannKendall) - Trend tests, also for correlated data. `Python`

## Tipping points and resilience

- [ewstools](https://github.com/ThomasMBury/ewstools) - Early warning signals in time series. `Python`
- [EWSmethods](https://github.com/duncanobrien/EWSmethods) - Early warning signals for one or many species. `R`
- [earlywarnings](https://cran.r-project.org/package=earlywarnings) - The classic package for early warning signals. `R`
- [spatialwarnings](https://github.com/spatial-ews/spatialwarnings) - Early warning signals in maps. `R`
- [CriticalTransitions.jl](https://github.com/JuliaDynamics/CriticalTransitions.jl) - Critical transitions in dynamical systems. `Julia`
- [deep-early-warnings](https://github.com/ThomasMBury/deep-early-warnings-pnas) - Deep learning that recognises a coming transition. `Python`
- [Early Warning Signals Toolbox](https://www.early-warning-signals.org) - Guide to the methods with examples.

## Carbon, fluxes and species

- [REddyProc](https://github.com/EarthyScience/REddyProc) - Gap filling and partitioning of eddy covariance fluxes. `R`
- [amerifluxr](https://github.com/chuhousen/amerifluxr) - Downloads AmeriFlux data. `R`
- [BlueCarbon](https://github.com/EcologyR/BlueCarbon) - Carbon stocks and burial rates from soil cores. `R`
- [NEON utilities](https://github.com/NEONScience/NEON-utilities) - Downloads and joins NEON data. `R`
- [rgbif](https://github.com/ropensci/rgbif) - Species records from GBIF. `R`
- [vegan](https://github.com/vegandevs/vegan) - Ordination and diversity for community ecology. `R`

## Models

- [InVEST](https://github.com/natcap/invest) - Ecosystem services, including coastal blue carbon and coastal vulnerability. `Python`
- [rCMEM](https://github.com/tilbud/rCMEM) - Marsh elevation and carbon under sea level rise. `R`
- [SLAMM](https://warrenpinnacle.com/prof/SLAMM/index.html) - How marshes move and change when the sea rises.
- [ICM](https://github.com/CPRA-MP/ICM) - Integrated model of the Louisiana coast: water, vegetation and land.
- [ICM for small marshes](https://github.com/beisekenovnail/icm-coastal-marsh-model) - Daily water level and salinity of a small coastal marsh, based on ICM. `Fortran` `Python`
- [Delft3D](https://github.com/Deltares/Delft3D) - Flow, waves, sediment and morphology.
- [SCHISM](https://github.com/schism-dev/schism) - Flow from rivers and creeks to the ocean on one grid.
- [XBeach](https://oss.deltares.nl/web/xbeach) - Storm impact on beaches, dunes and barrier islands.
- [pyDeltaRCM](https://github.com/DeltaRCM/pyDeltaRCM) - Growth of river deltas. `Python`
- [pyMANGA](https://github.com/pymanga/pyMANGA) - Growth and competition of mangrove trees. `Python`
- [Landlab](https://github.com/landlab/landlab) - Toolkit to build models of the land surface. `Python`

## Machine learning

- [TorchGeo](https://github.com/torchgeo/torchgeo) - Datasets and pretrained models for satellite images. `Python`
- [TerraTorch](https://github.com/torchgeo/terratorch) - Fine-tuning of foundation models for the Earth. `Python`
- [Clay](https://github.com/Clay-foundation/model) - Open foundation model of the Earth. `Python`
- [segment-geospatial](https://github.com/opengeos/segment-geospatial) - Segment Anything for maps and images. `Python`
- [Segmentation Gym](https://github.com/Doodleverse/segmentation_gym) - Training of segmentation models for coasts and landforms. `Python`
- [Satellite image deep learning](https://github.com/satellite-image-deep-learning/techniques) - Large collection of methods with code.

## Key papers

Wetlands and sea level

- [Responses of coastal wetlands to rising sea level](https://doi.org/10.1890/0012-9658(2002)083%5B2869:ROCWTR%5D2.0.CO;2) - Morris et al. 2002.
- [Tidal wetland stability in the face of human impacts and sea-level rise](https://doi.org/10.1038/nature12856) - Kirwan and Megonigal 2013.
- [Future response of global coastal wetlands to sea-level rise](https://doi.org/10.1038/s41586-018-0476-5) - Schuerch et al. 2018.
- [The global distribution and trajectory of tidal flats](https://doi.org/10.1038/s41586-018-0805-8) - Murray et al. 2019.
- [Widespread retreat of coastal habitat is likely at warming levels above 1.5 °C](https://doi.org/10.1038/s41586-023-06448-z) - Saintilan et al. 2023.
- [Extensive global wetland loss over the past three centuries](https://doi.org/10.1038/s41586-022-05572-6) - Fluet-Chouinard et al. 2023.

Carbon and value

- [A blueprint for blue carbon](https://doi.org/10.1890/110004) - Mcleod et al. 2011.
- [The value of estuarine and coastal ecosystem services](https://doi.org/10.1890/10-1510.1) - Barbier et al. 2011.
- [Global hotspots of salt marsh change and carbon emissions](https://doi.org/10.1038/s41586-022-05355-z) - Campbell et al. 2022.

Tipping points

- [Early-warning signals for critical transitions](https://doi.org/10.1038/nature08227) - Scheffer et al. 2009.
- [Methods for detecting early warnings of critical transitions in time series](https://doi.org/10.1371/journal.pone.0041010) - Dakos et al. 2012.
- [Vegetation recovery in tidal marshes reveals critical slowing down](https://doi.org/10.1038/ncomms15811) - van Belzen et al. 2017.
- [Pronounced loss of Amazon rainforest resilience since the early 2000s](https://doi.org/10.1038/s41558-022-01287-8) - Boulton et al. 2022.
- [Reliability of resilience estimation based on multi-instrument time series](https://doi.org/10.5194/esd-14-173-2023) - Smith et al. 2023.

## Books and courses

- [Cloud-Based Remote Sensing with Google Earth Engine](https://www.eefabook.org) - Free book with exercises, from the basics to applications.
- [Spatial Data Science](https://r-spatial.org/book/) - Free book on maps and spatial statistics. `R`
- [Geocomputation with R](https://r.geocompx.org) - Free book on geographic data. `R`
- [Geocomputation with Python](https://py.geocompx.org) - The same for Python. `Python`
- [Forecasting: Principles and Practice](https://otexts.com/fpp3/) - Free book on time series. `R`

## Communities

- [Ecological Forecasting Initiative](https://ecoforecast.org) - Forecasts for nature, with open challenges.
- [Coastal and Estuarine Research Federation](https://www.cerf.science) - Scientists who study estuaries and coasts.
- [Global Wetlands Project](https://www.globalwetlandsproject.org) - Research and tools for coastal wetlands.
- [Wetlands International](https://www.wetlands.org) - Conservation and restoration around the world.
- [Blue Carbon Initiative](https://www.thebluecarboninitiative.org) - Carbon in coastal ecosystems, with a field manual.

## Related lists

- [Awesome Coastal](https://github.com/chrisleaman/awesome-coastal) - For coastal engineers and scientists.
- [Awesome Geospatial](https://github.com/sacridini/Awesome-Geospatial) - Geospatial tools.
- [Awesome Earth Observation Code](https://github.com/acgeospatial/awesome-earthobservation-code) - Code for satellite images.
- [Awesome Open Hydrology](https://github.com/Open-Environmental-Science/awesome-open-hydrology) - Resources for hydrologists.
- [Awesome Deep Ecology](https://github.com/patrickcgray/awesome-deep-ecology) - Deep learning in ecology.

## Add a link

Know something that should be here? [Suggest it](https://github.com/beisekenovnail/awesome-wetlands/issues/new/choose) or read [how to contribute](https://github.com/beisekenovnail/awesome-wetlands/blob/main/CONTRIBUTING.md).

Made by [Nail Beisekenov](https://nailbeisekenov.com), who also wrote TIDE, Satellite time series recipes, Water level logger and ICM for small marshes. License: [CC BY 4.0](https://github.com/beisekenovnail/awesome-wetlands/blob/main/LICENSE).
