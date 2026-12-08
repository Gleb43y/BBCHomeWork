from fractions import Fraction


MAP = [
    "#############",
    "#..?#....2..#",
    "#.#.#.#####.#",
    "#.#...#..+..#",
    "#.###.#.###.#",
    "#....1#.#.3.#",
    "###.###.#.#.#",
    "#.......#..E#",
    "#############",
]

MOVES = {"w": (0, -1), "a": (-1, 0), "s": (0, 1), "d": (1, 0)}

BOSSES = {
    "1": ("Страж степеней", "∫ от 0 до 2 (3x²) dx", Fraction(8), "степень"),
    "2": ("Сумматор", "∫ от 1 до 3 (2x + 1) dx", Fraction(10), "сумма"),
    "3": ("Король дробей", "∫ от 0 до 1 (x² + x) dx", Fraction(5, 6), "пределы"),
}


def show_map(board, x, y):
    for row in range(len(board)):
        line = board[row][:]
        if row == y:
            line[x] = "@"
        print(" ".join(line))


def read_answer(text):
    number = text.strip().replace(",", ".")
    if len(number) > 32 or "e" in number.lower():
        raise ValueError
    return Fraction(number)
