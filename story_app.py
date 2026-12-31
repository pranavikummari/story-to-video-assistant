import json
import os

if os.path.exists("story.json"):
    with open("story.json", "r", encoding="utf-8") as file:
        scenes = json.load(file)
else:
    scenes = [
        {"place": "Village", "character": "Clock seller", "action": "arrives"},
        {"place": "Market", "character": "Children", "action": "gather"},
        {"place": "House", "character": "Old woman", "action": "waits"}
    ]

def show_story(scenes):
    num = 1
    for scene in scenes:
        print("Scene", num, ":", scene["place"], "-", scene["character"], "-", scene["action"])
        num = num + 1
    print("Total scenes:", len(scenes))

while True:
    try:
        count = int(input("How many scenes to add? "))
        break
    except ValueError:
        print("Please type digits, like 2.")

for turn in range(count):
    place = input("Where? ")
    character = input("Who? ")
    action = input("Does what? ")
    scenes.append({"place": place, "character": character, "action": action})

show_story(scenes)

with open("story.json", "w", encoding="utf-8") as file:
    json.dump(scenes, file, indent=4, ensure_ascii=False)

print("Story saved!")
