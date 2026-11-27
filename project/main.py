import json
import os
from functions import addChar
from functions import addPhrase


filename = 'dictionary.json'
with open(filename, 'r') as f:
    data = json.load(f)

print(data)

# os.remove(filename)
# with open(filename, 'w') as f:
#     json.dump(data, f, indent=4)