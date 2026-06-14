import folium
import json

# Load GeoJSON file (shapefile components are incomplete, using GeoJSON instead)
with open('2011_districts_ladakh_ut.geojson', 'r') as f:
    geojson_data = json.load(f)

# Create map centered on Kashmir region
m = folium.Map(location=[32.7, 75.3], zoom_start=7)

# Add GeoJSON layer with styling
folium.GeoJson(
    geojson_data,
    style_function=lambda x: {'fillColor': '#ADD8E6', 'color': 'black', 'weight': 2}
).add_to(m)

# Save map
m.save('2011_districts_map.html')
print("Map saved as 2011_districts_map.html")
