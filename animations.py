import random
import json

after_id = None

with open("phrases.json", "r", encoding="utf-8") as file:
    phrases = json.load(file)
    phrase = random.choice(phrases)

current_phrase = ""
phrase_index = 0

#func for words
def phrase_type(app, task_entry, current_phrase, phrase_index, phrase):
    global after_id
    if phrase_index < len(phrase):
        current_phrase += phrase[phrase_index]
        phrase_index += 1
        print(current_phrase)
        task_entry.configure(placeholder_text=current_phrase)
        after_id = app.after(200, lambda: phrase_type(app, task_entry, current_phrase, phrase_index, phrase))
    else:
        after_id = app.after(1000, lambda: phrase_erase(app, task_entry, current_phrase, phrase))

#func for starting the word-by-word animation
def start_animation(app, task_entry):
    global after_id

    if after_id is not None:
        app.after_cancel(after_id)
        after_id = None
    phrase = random.choice(phrases)
    current_phrase = ''
    phrase_index = 0
    phrase_type(app, task_entry, current_phrase, phrase_index, phrase)

#func for deleting words 
def phrase_erase(app, task_entry, current_phrase, phrase):
    global after_id
    if current_phrase:
        current_phrase = current_phrase[:-1]
        print(current_phrase)
        task_entry.configure(placeholder_text=current_phrase)
        after_id = app.after(200, lambda: phrase_erase(app, task_entry, current_phrase, phrase))
    else:
        after_id = app.after(1000, lambda: start_animation(app, task_entry))

#func to stop animation 
def stop_animation(app, task_entry):
    global after_id

    if after_id is not None:
        app.after_cancel(after_id)
        after_id = None
    task_entry.configure(placeholder_text='')