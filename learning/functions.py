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

test = [
    {"place": "Village", "action": "arrives"},
    {"place": "Market", "action": "gather"},
    {"place": "House", "action": "waits"}
]
print(count_long(test))
print(get_places(test))
