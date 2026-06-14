# Kashmir & Ladakh Geospatial Data Repository

## 📍 Overview

This repository contains geospatial data and visualization resources for Kashmir and Ladakh regions of India. The data has been curated following the **2019 Indian Government Legislation** when Jammu & Kashmir and Ladakh were reorganized as Union Territories.

### Historical Context: Ladakh Union Territory

**August 5, 2019** - The Indian Government passed the Jammu and Kashmir Reorganization Act, 2019, which:
- Bifurcated the state of Jammu & Kashmir into two Union Territories:
  - **Union Territory of Jammu and Kashmir**
  - **Union Territory of Ladakh**
- Ladakh UT was established as a separate administrative entity comprising:
  - **Leh District**
  - **Kargil District**

This repository documents the geospatial boundaries and administrative divisions following this reorganization.

## 📊 Dataset Contents

### Geospatial Files

| File Name | Format | Description |
|-----------|--------|-------------|
| `2011_Dist.shp` | Shapefile | 2011 Census district boundaries |
| `2011_districts_ladakh_ut.geojson` | GeoJSON | 2011 Districts of Ladakh UT |
| `kashmir_geo.geojson` | GeoJSON | Kashmir region boundaries |
| `kashmir_geo_final.geojson` | GeoJSON | Final Kashmir geospatial data |
| `kashmir_ladakh_adm1.json` | JSON | Administrative Level 1 boundaries |
| `kashmir_ladakh_siachen.json` | JSON | Kashmir, Ladakh + Siachen Glacier area |
| `india_district.json` | JSON | India district boundaries |
| `india_districts_ladakh_ut.geojson` | GeoJSON | India districts with Ladakh UT |
| `Siachen_Glacier_Claimed_by_Pakistan_and_India.json` | JSON | Siachen Glacier disputed region |

### Scripts & Notebooks

| File | Type | Purpose |
|------|------|---------|
| `Vis Notebook.ipynb` | Jupyter Notebook | Interactive visualizations and data exploration |
| `explore.py` | Python Script | Data exploration and analysis |
| `kashmir_ladakh_adm1.py` | Python Script | Administrative boundary processing |
| `add_siachen.py` | Python Script | Siachen Glacier data integration |
| `create_map.py` | Python Script | Generate interactive folium maps |

### Map Files

- `ex.html` - Pre-rendered HTML map visualization

## 🗺️ Key Regions Covered

1. **Kashmir** - Historical and administrative boundaries
2. **Ladakh** - Leh and Kargil districts post-2019 reorganization
3. **Siachen Glacier** - Disputed region claimed by both Pakistan and India
4. **Administrative Divisions** - District and sub-district boundaries from 2011 Census

## 🚀 Quick Start

### View Interactive Maps

```bash
# Using Python with Folium
python create_map.py

# Or open the HTML directly
open ex.html
```

### Explore Data with Jupyter

```bash
jupyter notebook "Vis Notebook.ipynb"
```

### Load Data in Python

```python
import geopandas as gpd
import json

# Load GeoJSON
with open('kashmir_geo_final.geojson') as f:
    data = json.load(f)

# Load GeoDataFrame
gdf = gpd.read_file('kashmir_ladakh_siachen.json')
```

## 📚 Data Source

- **Base Dataset**: ADM2 dataset from [DataMeet](https://datameet.org/)
- **Administrative Boundaries**: 2011 Census data
- **Geospatial Processing**: Processed using GeoPandas and Folium

## 📅 Key Dates

- **2011** - Census year (base data reference)
- **August 5, 2019** - Jammu & Kashmir Reorganization Act enacted
  - Ladakh established as Union Territory
  - Leh and Kargil districts became administrative divisions of Ladakh UT
- **2019-Present** - Data updated to reflect new administrative structure

## 🛠️ Technologies Used

- **Python Libraries**: GeoPandas, Folium, Shapely
- **Data Formats**: GeoJSON, Shapefile, JSON
- **Visualization**: Folium (interactive maps), Jupyter Notebooks
- **Tools**: QGIS (optional), VS Code

## 📖 Usage Notes

### For Personal Use

This repository is maintained for personal geospatial analysis and mapping projects. Use these resources to:
- Create custom maps and visualizations
- Analyze administrative boundaries
- Study regional geography and political divisions
- Track territorial changes post-2019

### Working with Different Formats

1. **GeoJSON** - Universal geospatial format, compatible with most tools
2. **Shapefile** - Requires complementary `.shx`, `.dbf`, `.prj` files
3. **JSON** - Simple hierarchical format for basic features

## ⚠️ Disclaimer

- Data is based on 2011 Census and 2019 Government legislation
- Boundaries are subject to political and administrative changes
- Siachen Glacier boundaries reflect disputed territorial claims
- Use for reference and educational purposes

## 🤝 Contributing

Feel free to enhance this repository with:
- Updated geospatial data
- Improved visualizations
- Additional districts/regions
- Bug fixes and documentation

## 📧 Personal Notes

**Repository Owner**: Noor Hasan (@noorhasan1596)  
**Last Updated**: June 2026  
**Purpose**: Personal GIS analysis and mapping for Kashmir & Ladakh regions

