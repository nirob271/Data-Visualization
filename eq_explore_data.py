from pathlib import Path
import json

path = Path('data/eq_data_1_day_m1.json')
contents = path.read_text()
all_eq_data = json.loads(contents)



path = Path('data/readable_eq_data.json')
readable_contents = json.dumps(all_eq_data, indent=4)
path.write_text(readable_contents)