board = [
    [2, 4, 1, 8, 8],
    [4, 2, 8, 2, 1],
    [4, 4, 8, 4, 2],
    [2, 8, 1, 4, 1],
    [2, 4, 4, 4, 4]
]
def spielfeld_anzeigen():
    for zeile in board:
        for zelle in zeile:
            print(' -', end='')
        print(' ')
        for zelle in zeile:
            print(f'|{zelle}', end='')
        print('|')
    for zelle in board[0]:
        print(' -', end='')
    print(' ')

spielfeld_anzeigen()

def koordinaten_eingabe():
    eingabe1 = int(input("Gib die X-Koordinate ein (1-5):"))
    eingabe2 = int(input("Gib die Y-Koordinate ein (1-5):"))
    return [eingabe1 - 1, eingabe2 - 1]

x, y = koordinaten_eingabe()
board[y][x] = ' '
spielfeld_anzeigen()

def play():
    while True:
        spielfeld_anzeigen()
        x, y = koordinaten_eingabe()
        board[y][x] = ' '
        
play()