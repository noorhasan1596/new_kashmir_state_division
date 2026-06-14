# 🗺️ How to Use Geospatial Data - User Guide

## Quick Reference for Personal Use

### 1. Opening & Viewing Files in VS Code

#### GeoJSON Files
```bash
# Install VS Code Extension: "GeoJSON Viewer"
# Then right-click any .geojson file → "Open Preview"
```

**Available GeoJSON files:**
- `kashmir_geo.geojson` - Kashmir region
- `kashmir_geo_final.geojson` - Final Kashmir boundaries
- `2011_districts_ladakh_ut.geojson` - Ladakh districts
- `india_districts_ladakh_ut.geojson` - All India districts

#### Shapefile (.shp)
- Requires multiple companion files (.shx, .dbf, .prj)
- Current file incomplete - use GeoJSON alternative instead

---

### 2. Creating Interactive Maps

#### Using the Pre-built Script

```bash
cd /Users/noorhasan/GIS_Workspace/kashmir
source ../venv/bin/activate
python create_map.py
```

**Output**: `2011_districts_map.html` (open in browser)

#### Create Custom Maps with Python

```python
import folium
import json

# Load GeoJSON
with open('kashmir_geo_final.geojson') as f:
    data = json.load(f)

# Create map
m = folium.Map(location=[32.7, 75.3], zoom_start=6)

# Add data
folium.GeoJson(data).add_to(m)

# Add popup
folium.Popup("Kashmir Region").add_to(m)

# Save
m.save('my_map.html')
```

---

### 3. Working with Jupyter Notebook

#### Open Notebook
```bash
cd /Users/noorhasan/GIS_Workspace/kashmir
jupyter notebook "Vis Notebook.ipynb"
```

#### Create New Notebook Cell
```python
import geopandas as gpd
import folium
import matplotlib.pyplot as plt

# Load GeoJSON as GeoDataFrame
gdf = gpd.read_file('kashmir_geo_final.geojson')

# Display basic info
print(gdf.head())
print(gdf.bounds)
print(gdf.crs)

# Plot
gdf.plot(figsize=(10, 8))
plt.show()
```

---

### 4. Data Analysis Examples

#### Calculate Area & Perimeter

```python
import geopandas as gpd

# Load data
gdf = gpd.read_file('kashmir_geo_final.geojson')

# Calculate area (in square degrees, or convert to km²)
gdf['area_km2'] = gdf.geometry.area * 111320**2  # Approximate conversion

# Get statistics
print(f"Total area: {gdf['area_km2'].sum():,.0f} km²")
print(f"Number of features: {len(gdf)}")
```

#### Find Specific Regions

```python
import geopandas as gpd

# Load all India districts
gdf_india = gpd.read_file('india_districts_ladakh_ut.geojson')

# Filter Ladakh UT
ladakh = gdf_india[gdf_india['admin_level'] == 'Union Territory']
print(ladakh)

# Filter Leh district
leh = gdf_india[gdf_india['district'] == 'Leh']
```

---

### 5. Advanced GIS Operations

#### Merge/Combine Multiple GeoJSON Files

```python
import geopandas as gpd

# Load multiple files
gdf1 = gpd.read_file('kashmir_geo.geojson')
gdf2 = gpd.read_file('2011_districts_ladakh_ut.geojson')

# Combine
combined = gpd.GeoDataFrame(
    pd.concat([gdf1, gdf2], ignore_index=True)
)

# Save
combined.to_file('combined.geojson', driver='GeoJSON')
```

#### Check Coordinates & Bounds

```python
import geopandas as gpd

gdf = gpd.read_file('kashmir_geo_final.geojson')

# Get bounds (min_x, min_y, max_x, max_y)
print(gdf.total_bounds)

# Get center coordinates
centroid = gdf.unary_union.centroid
print(f"Center: {centroid.y}, {centroid.x}")  # lat, lon
```

#### Buffer & Intersection

```python
import geopandas as gpd

# Load data
gdf = gpd.read_file('kashmir_geo_final.geojson')

# Create 10km buffer around features
gdf['buffer'] = gdf.geometry.buffer(0.1)  # ~11km at this latitude

# Check intersections
gdf['intersects'] = gdf.geometry.intersects(gdf.geometry.iloc[0])
```

---

### 6. Visualization Options

#### Matplotlib (Static Maps)

```python
import geopandas as gpd
import matplotlib.pyplot as plt

gdf = gpd.read_file('kashmir_geo_final.geojson')

fig, ax = plt.subplots(figsize=(12, 10))
gdf.plot(ax=ax, alpha=0.5, edgecolor='k', color='lightblue')

ax.set_title('Kashmir Region Boundaries')
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')

plt.tight_layout()
plt.savefig('kashmir_map.png', dpi=300)
plt.show()
```

#### Folium (Interactive Maps)

```python
import folium
import geopandas as gpd

gdf = gpd.read_file('kashmir_geo_final.geojson')

# Create map
m = folium.Map(
    location=[32.7, 75.3],
    zoom_start=6,
    tiles='OpenStreetMap'
)

# Add GeoJSON with styling
folium.GeoJson(
    gdf.to_json(),
    style_function=lambda x: {
        'fillColor': '#blue',
        'color': 'black',
        'weight': 2,
        'fillOpacity': 0.5
    }
).add_to(m)

# Add custom basemap
folium.TileLayer('Stamen Terrain').add_to(m)
folium.LayerControl().add_to(m)

m.save('interactive_map.html')
```

---

### 7. Convert Between Formats

#### GeoJSON to Shapefile

```python
import geopandas as gpd

# Load GeoJSON
gdf = gpd.read_file('kashmir_geo_final.geojson')

# Save as Shapefile
gdf.to_file('kashmir.shp')

# Also creates: .shx, .dbf, .prj files
```

#### Shapefile to GeoJSON

```python
import geopandas as gpd

# Load Shapefile (requires all companion files)
gdf = gpd.read_file('2011_Dist.shp')

# Save as GeoJSON
gdf.to_file('districts.geojson', driver='GeoJSON')
```

#### JSON to GeoJSON

```python
import json
import geopandas as gpd

# Load JSON
with open('kashmir_ladakh_siachen.json') as f:
    data = json.load(f)

# Convert to GeoDataFrame
gdf = gpd.GeoDataFrame.from_features(data['features'])

# Save as GeoJSON
gdf.to_file('output.geojson', driver='GeoJSON')
```

---

### 8. Data Quality Checks

```python
import geopandas as gpd

gdf = gpd.read_file('kashmir_geo_final.geojson')

# Check for NULL geometries
null_geoms = gdf[gdf.geometry.isna()]
print(f"Null geometries: {len(null_geoms)}")

# Check for invalid geometries
invalid_geoms = gdf[~gdf.geometry.is_valid]
print(f"Invalid geometries: {len(invalid_geoms)}")

# Check CRS
print(f"Coordinate Reference System: {gdf.crs}")

# Get geometry type
print(f"Geometry types: {gdf.geometry.type.unique()}")
```

---

### 9. Extract Specific Data

#### Get District Information

```python
import geopandas as gpd

gdf = gpd.read_file('2011_districts_ladakh_ut.geojson')

# List all districts
districts = gdf['DISTRICT'].unique()
print(f"Districts: {districts}")

# Get specific district
leh_district = gdf[gdf['DISTRICT'] == 'Leh']
print(leh_district)
```

#### Get Region Bounds for Custom Maps

```python
import geopandas as gpd

gdf = gpd.read_file('kashmir_geo_final.geojson')

# Get bounds
bounds = gdf.total_bounds
print(f"Min Lat: {bounds[1]}, Max Lat: {bounds[3]}")
print(f"Min Lon: {bounds[0]}, Max Lon: {bounds[2]}")

# Use in Folium
m = folium.Map(
    location=[(bounds[1] + bounds[3])/2, (bounds[0] + bounds[2])/2],
    zoom_start=6
)
```

---

### 10. Helpful Terminal Commands

```bash
# List all files
ls -lah

# Check file sizes
du -sh *.geojson *.json *.shp

# Validate GeoJSON (requires jq)
cat file.geojson | jq . > /dev/null && echo "Valid JSON"

# Preview GeoJSON first 20 lines
head -20 file.geojson

# Count features in GeoJSON
grep -o '"Feature"' file.geojson | wc -l
```

---

## Quick Setup Checklist

- [x] Python virtual environment activated
- [x] GeoPandas, Folium, Matplotlib installed
- [x] GeoJSON Viewer VS Code extension (optional)
- [x] Repository cloned to `/Users/noorhasan/GIS_Workspace/kashmir`
- [x] Sample map created (`2011_districts_map.html`)

---

## Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'geopandas'"
```bash
source ~/GIS_Workspace/venv/bin/activate
pip install geopandas folium
```

### Issue: "Shapefile .shx file not found"
Use GeoJSON files instead (more portable)

### Issue: Map not rendering in Jupyter
```python
# Add at top of notebook
import folium
from IPython.display import IFrame

# Then create map normally
```

### Issue: Large file slow to load
Use subset of data:
```python
gdf_sample = gdf.iloc[:100]  # First 100 features
```

---

## Resources

- **GeoPandas Docs**: https://geopandas.org/
- **Folium Docs**: https://python-visualization.github.io/folium/
- **GeoJSON Spec**: https://geojson.org/
- **QGIS Docs**: https://qgis.org/en/docs/

---

**Last Updated**: June 2026  
**For**: Personal GIS projects and Ladakh/Kashmir mapping
