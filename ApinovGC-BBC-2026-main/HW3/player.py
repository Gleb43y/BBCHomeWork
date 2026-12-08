from items import NOTES


def show_notes(notes):
    if not notes:
        print("Конспект пуст.")
    for name in notes:
        print(name + " — " + NOTES[name])


def find_note(notes, name):
    if name in notes:
        return notes.index(name)
    return -1
