import requests
import sys
import json

if len(sys.argv) != 2:
    sys.exit()

input = requests.get("https://itunes.apple.com/search?entity=song&limit=10&term="+sys.argv[1])

input_as_json = input.json()



for result in input_as_json["results"]:
    print(result["trackName"])


#print(json.dumps(input_as_json, indent=2))
#print(input_as_json["results"][0]["trackName"])

#print(input.json())
# print(json.dumps(input.json(), indent = 2))
