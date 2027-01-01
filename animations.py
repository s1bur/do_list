import random
import json

with open("phrases.json", "r", encoding="utf-8") as file:
    phrases = json.load(file)
    phrase = random.choice(phrases)

current_phrase = ""
phrase_index = 0

#func for words
def phrase_type(app, task_entry, current_phrase, phrase_index,phrase):
    if phrase_index < len(phrase):
        current_phrase += phrase[phrase_index]
        phrase_index += 1
        print(current_phrase)
        task_entry.configure(placeholder_text=current_phrase)
        app.after(200, lambda: phrase_type(app, task_entry, current_phrase, phrase_index, phrase))
    else:
        app.after(1000, lambda: phrase_erase(app, task_entry, current_phrase, phrase))

#func for starting the word-by-word animation
def start_animation(app, task_entry):
    phrase = random.choice(phrases)
    current_phrase = ''
    phrase_index = 0
    phrase_type(app, task_entry, current_phrase, phrase_index,phrase)

#func for deleting words 
def phrase_erase(app, task_entry, current_phrase, phrase):
    if current_phrase:
        current_phrase = current_phrase[:-1]
        print(current_phrase)
        task_entry.configure(placeholder_text=current_phrase)
        app.after(200, lambda: phrase_erase(app, task_entry, current_phrase, phrase))
    else:
        app.after(1000, lambda: start_animation(app, task_entry))
