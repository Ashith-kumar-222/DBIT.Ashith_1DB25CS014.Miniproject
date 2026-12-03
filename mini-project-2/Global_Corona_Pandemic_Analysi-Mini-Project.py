import numpy as np
import pandas as pd
import datetime
import matplotlib.pyplot as plt
from datetime import date, datetime, time, timezone

df = pd.read_csv(r"C:\Users\conta\Desktop\covid-vaccination-doses-per-capita.csv")

print(df.info())

df['Date'] = pd.to_datetime(df['Day'])
df.set_index('Date', inplace=True)
df.drop(['Day'], axis=1, inplace=True)
print(df.head())

print(len (df['Entity'].unique()))
"""
"""
covid_c = df.groupby(['Entity'])
for key, group in covid_c:
    print('+key:',key)
    print('+number:', len(group))
    print(group.head())
    print('\n')

total_df = covid_c[['Cumulative COVID-19 vaccinations per 100 people']].sum()
print(total_df.head())

import folium

map = folium.Map(location = [37.2594750011864, 127.05145091394964],
                 zoom_start = 13,
                 tiles = 'Esri.WorldStreetMap')

print(map)

map = folium.Map(location = [37.2594750011864, 127.05145091394964],
                 zoom_start = 13,
                 tiles = 'Esri.WorldImagery')

print(map)

marker_map = folium.Map(
    location=[45.372, -121.6972],
    zoom_start=12,
    tiles="Esri.WorldStreetMap"
)

folium.Marker(
    location=[45.3288, -121.6625],
    popup="Mt. Hood Meadows",
    icon=folium.Icon(icon="cloud"),
).add_to(marker_map)

folium.Marker(
    location=[45.3311, -121.7113],
    popup="Timberline Lodge",
    icon=folium.Icon(color="green"),
).add_to(marker_map)

folium.CircleMarker(
    location=[45.3800, -121.6000],
    radius=100,
    popup="circle",
    color="#3186cc",
    fill=True,
    fill_color="#3186cc",
).add_to(marker_map)

print(marker_map)

import pandas as pd
import folium

url = (
    "https://raw.githubusercontent.com/python-visualization/folium/"
    "master/examples/data"
)

state_geo = f"{url}/us-states.json"
state_unemployment = f"{url}/US_Unemployment_Oct2012.csv"
state_data = pd.read_csv(state_unemployment)

m = folium.Map(location=[48, -102], zoom_start=3)

folium.Choropleth(
    geo_data=state_geo,
    name="choropleth",
    data=state_data,
    columns=["State", "Unemployment"],
    key_on="feature.id",
    fill_color="YlGn",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Unemployment Rate (%)",
).add_to(m)

folium.LayerControl().add_to(m)

print(m)

import numpy as np
import pandas as pd
import datetime
import matplotlib.pyplot as plt
from datetime import date, datetime, time, timezone

df = pd.read_csv(
    r"C:\Users\conta\Desktop\covid-vaccination-doses-per-capita.csv"
)

df.info()

df["Date"] = pd.to_datetime(df["Day"])
df.set_index("Date", inplace=True)
df.drop(["Day"], axis=1, inplace=True)

print(df.head())

covid_c = df.groupby(["Entity"])

# Separate the information of the created group by key and print them.
for key, group in covid_c:
    print("+key:", key)
    print("+number:", len(group))
    print(group.head())
    print("\n")

metric = "Cumulative COVID-19 vaccinations per 100 people"
total_df = df.sort_index().groupby("Entity")[metric].last().to_frame()
print(total_df.head())


import folium

map = folium.Map(
    location=[37.2594750011864, 127.05145091394964],
    zoom_start=13,
    tiles="Esri.WorldStreetMap",
)

map


import folium

map = folium.Map(
    location=[37.2594750011864, 127.05145091394964],
    zoom_start=13,
    tiles="Esri.WorldImagery",
)

map


marker_map = folium.Map(
    location=[45.372, -121.6972],
    zoom_start=12,
    tiles="Esri.WorldStreetMap",
)

folium.Marker(
    location=[45.3288, -121.6625],
    popup="Mt. Hood Meadows",
    icon=folium.Icon(icon="cloud"),
).add_to(marker_map)

folium.Marker(
    location=[45.3311, -121.7113],
    popup="Timberline Lodge",
    icon=folium.Icon(color="green"),
).add_to(marker_map)

folium.CircleMarker(
    location=[45.3800, -121.6000],
    radius=100,
    popup="circle",
    color="#3186cc",
    fill=True,
    fill_color="#3186cc",
).add_to(marker_map)

marker_map


import pandas as pd

url = (
    "https://raw.githubusercontent.com/python-visualization/folium/master/examples/data"
)
state_geo = f"{url}/us-states.json"
state_unemployment = f"{url}/US_Unemployment_Oct2012.csv"
state_data = pd.read_csv(state_unemployment)

m = folium.Map(location=[48, -102], zoom_start=3)

folium.Choropleth(
    geo_data=state_geo,
    name="choropleth",
    data=state_data,
    columns=["State", "Unemployment"],
    key_on="feature.id",
    fill_color="YlGn",
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name="Unemployment Rate (%)",
).add_to(m)

folium.LayerControl().add_to(m)

m


import folium
import json

center = [35.762887375145795, 84.08313219586536]

m = folium.Map(
    location=center,
    zoom_start=2,
    tiles="Esri.WorldStreetMap",
    max_bounds=True,
    min_zoom=1,
    min_lat=-84,
    max_lat=84,
    min_lon=-175,
    max_lon=187,
)

geo_path = (
    
    r"C:\Users\conta\Desktop\World_Countries_Generalized.geojson"
)

json_data = json.load(open(geo_path, encoding="utf-8"))

folium.Choropleth(
    geo_data=json_data,
    data=total_df,
    columns=(total_df.index, metric),
    key_on="properties.COUNTRY",
    fill_color="RdYlGn",
    fill_opacity=0.7,
    line_opacity=0.5,
).add_to(m)

folium.LayerControl().add_to(m)

output_path = (
    r"C:\Users\conta\Desktop\covid-vaccination-doses-per-capita.csv"
    "corona_vaccination_world_map.html"
)
m.save(output_path)
print(f"Map saved to: {output_path}")