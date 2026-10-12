from pathlib import Path
import json

path = Path('data/eq_data_1_day_m1.json')
contents = path.read_text()
all_eq_data = json.loads(contents)



all_eq_dicts = all_eq_data['features']
# print(len(all_eq_dicts))

mags = []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    mags.append(mag)
    
print(mags[:10])    


# path = Path('data/readable_eq_data.json')
# readable_contents = json.dumps(all_eq_data, indent=4)
# path.write_text(readable_contents)