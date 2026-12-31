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
count = int(input("How many scenes to add? "))
for turn in range(count):
    place = input("Where? ")
    character = input("Who? ")
    action = input("Does what? ")
    scenes.append({"place": place, "character": character, "action": action})

def show_story(scenes):
    num = 1
    for scene in scenes:
        print("Scene", num, ":", scene["place"], "-", scene["character"], "-", scene["action"])
        num = num + 1
    print("Total scenes:", len(scenes))

def count_long(scenes):
    long = []
    for scene in scenes:
        if len(scene["action"]) > 5:
            long.append(scene)
    return len(long)

def get_places(scenes):
    places = []
    for scene in scenes:
        places.append(scene["place"])
    return places

def make_scenes(story):
    list_of_strings = story.split(".")

    scenes = []
    for scene in list_of_strings:
        scene = scene.strip()
        if scene:
            scenes.append(scene)

    return scenes

def count_word(text, word):
    count = []
    list_of_strings = text.strip().split(" ")
    for i in list_of_strings:
        if i == word or i == word.upper() or i == word.capitalize():
            count.append(i)
    return len(count)

show_story(scenes)
print(count_long(scenes))
print(get_places(scenes))
print(make_scenes("A man came. Children laughed. A woman waited."))
print(count_word("Clock man CLOCK clock", "clock"))

with open("story.json", "w", encoding="utf-8") as file:
    json.dump(scenes, file, indent=4, ensure_ascii=False)

print("Story saved!")