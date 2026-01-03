import json

from plotly.graph_objs import Scattergeo, Layout # type: ignore
from plotly import offline

filename = ('/Users/kelvin/myrepo/Python Project/data_visual/data/eq_data_30_day_m1.json')

with open(filename) as f:
    readable_file = json.load(f)
    all_qn_dicts = readable_file['features']
    # print(len(all_qn_dicts))
    mags, lats, longs, hover_text = [], [], [], []
    title1= readable_file['metadata']['title']
    for all_equ in all_qn_dicts:
        mag = all_equ['properties']['mag']
        title = all_equ['properties']['title']
        long = all_equ['geometry']['coordinates'][0] 
        lat = all_equ['geometry']['coordinates'][1]

        mags.append(mag)
        longs.append(long)
        lats.append(lat)
        hover_text.append(title)

    # print(mags[:10])
    # print(longs[:5])
    # print(lats[:5])




writeable_file = ('/Users/kelvin/myrepo/Python Project/data_visual/data/readable_eq_data_1_day_m1.json')



with open(writeable_file, 'w') as w:
     u = json.dump(readable_file, w, indent= 4)
     

data = [{'type' : 'scattergeo', 
          'lon' : longs,
          'lat' : lats,
          'text' : hover_text,
          'marker' : {
              'size' : [5*mag for mag in mags],
              'color' : mags,
              'colorscale' : 'Bluered',
              'reversescale' : False,
              'colorbar' : {'title' : 'Magnitude'},

          },
}]
my_layout = Layout(title= title1)
fig = {'data': data, 'layout' : my_layout}
offline.plot(fig, filename= 'Global_earth_quakes.html')

