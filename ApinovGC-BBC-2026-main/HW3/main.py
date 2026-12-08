from fractions import Fraction

from items import NOTES
from maze import BOSSES, MAP, MOVES, read_answer, show_map
from player import find_note, show_notes


def show_help():
    print("w/a/s/d — движение, 1–3 — боссы, E — выход")
    print("solve 5/6 — отправить ответ в комнате босса, hint — подсказка из конспекта")
    print("notes — конспект, sort — по алфавиту, reverse — перевернуть список")
    print("lookup НАЗВАНИЕ — найти запись, forget НАЗВАНИЕ — стереть её")
    print("erase — стереть последнюю запись, preview 2 — показать первые две в копии")
    print("h — помощь, q — выйти")


def main():
    board = [list(row) for row in MAP]
    notes = []
    defeated = []
    x, y = 1, 1
    print("Лабиринт интегралов. Реши задачи трёх боссов и дойди до E.")
    print("@ — игрок, # — стена, ? и + — записки для конспекта.")
    print("Ответ можно писать целым числом, дробью или десятичным числом с 4 знаками.")

    while True:
        show_map(board, x, y)
        print(f"Боссы: {len(defeated)}/{len(BOSSES)}")
        cell = board[y][x]
        if cell == "E":
            if len(defeated) == len(BOSSES):
                print("Все боссы побеждены. Ты вышел из лабиринта!")
                return
            print("Выход закрыт. Сначала реши задачи всех боссов.")
        elif cell in BOSSES:
            print(BOSSES[cell][0] + " — " + BOSSES[cell][1])

        try:
            parts = input("Команда (h — помощь): ").strip().lower().split(maxsplit=1)
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if not parts:
            continue
        command = parts[0]
        argument = parts[1] if len(parts) == 2 else ""

        if command in MOVES:
            dx, dy = MOVES[command]
            if board[y + dy][x + dx] == "#":
                print("Тут стена.")
                continue
            x += dx
            y += dy
            if board[y][x] == "?":
                notes.append("степень")
                board[y][x] = "."
                print("В конспекте появилась запись «степень».")
            elif board[y][x] == "+":
                notes.extend(["сумма", "пределы"])
                board[y][x] = "."
                print("В конспекте появились записи «сумма» и «пределы».")
        elif command == "solve" or command == "hint":
            if cell not in BOSSES:
                print("Сначала зайди в комнату босса.")
                continue
            name, _, expected, note = BOSSES[cell]
            if command == "hint":
                if note in notes:
                    print(NOTES[note])
                else:
                    print("Найди в лабиринте запись «" + note + "».")
                continue
            try:
                answer = read_answer(argument)
            except (ValueError, ZeroDivisionError):
                print("После solve введи число. Например: solve 5/6.")
                continue
            if abs(answer - expected) <= Fraction(1, 10000):
                defeated.append(name)
                board[y][x] = "."
                print(name + " побеждён!")
            else:
                print("Ответ неверный. Можешь попробовать ещё.")
        elif command == "notes":
            show_notes(notes)
        elif command == "sort":
            notes.sort()
            show_notes(notes)
        elif command == "reverse":
            notes.reverse()
            show_notes(notes)
        elif command == "lookup" or command == "forget":
            index = find_note(notes, argument)
            if index == -1:
                print("Такой записи нет.")
            elif command == "forget":
                notes.remove(argument)
                print("Запись удалена.")
            else:
                print(f"Запись №{index + 1}.")
        elif command == "erase":
            if notes:
                print("Стёрта запись:", notes.pop())
            else:
                print("Конспект пуст.")
        elif command == "preview":
            try:
                count = int(argument)
                if count < 1:
                    raise ValueError
            except ValueError:
                print("Пример команды: preview 2.")
                continue
            copied = notes.copy()
            show_notes(copied[:count])
        elif command == "h":
            show_help()
        elif command == "q":
            return
        else:
            print("Неизвестная команда. Введи h.")


if __name__ == "__main__":
    main()
