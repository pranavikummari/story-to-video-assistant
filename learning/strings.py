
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
print(make_scenes("A man came. Children laughed. A woman waited."))
print(count_word("Clock man CLOCK clock", "clock"))
