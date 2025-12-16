print("Добро пожаловать в игру ХО (Крестики-Нолики)")
print("Игроки ходят по очереди сперва 'Х', затем 'О'")
print("Для выбора координат вводите строка-столбец (Например: 2-1)")

# Игровая доска 3х3
board = {
    0: {0:"-",1:"-",2:"-"},
    1: {0:"-",1:"-",2:"-"},
    2: {0:"-",1:"-",2:"-"}
}

# Функция вывода текущего состояние игровой доски с номерами полей
def show_board():
    print("x |y 1 2 3")
    for x in board:
        print(x+1, "| ", *board[x].values())

# Функция проверки есть ли победитель или ничья
def check_win():
    # Определяем размер доски(считаем что квадратная)
    size = len(board)

    # Проверяем на заполненность строки 1 игроком, если выигрышная возвращаем символ Игрока
    for row in board:
        if len(set(board[row].values())) == 1 and board[row][0] != "-":
            return board[row][0]

    # Проверяем на заполненность столбцов 1 игроком, если выигрышная возвращаем символ Игрока
    for col in range(size):
        values = [board[row][col] for row in range(size)]
        if len(set(values)) == 1 and values[0] != "-":
            return values[0]

    # Проверяем на заполненность 2 диагоналей 1 игроком, если выигрышная возвращаем символ Игрока
    diag1 = [board[i][i] for i in range(size)]
    diag2 = [board[i][size - i - 1] for i in range(size)]
    if len(set(diag1)) == 1 and diag1[0] != "-":
        return diag1[0]
    if len(set(diag2)) == 1 and diag2[0] != "-":
        return diag2[0]

    # Проверяем остались ли ходы в игре, если нет - возвращаем True = ничья
    if not any(cell == "-" for row in board.values() for cell in row.values()):
        return True

    # Если нет победителя или ничьей возвращаем False
    return False

# Функция проверки правильности введённых пользователем значений и возврат позиции хода x, y
def prepare_input(text):
    # Проверка что значение введено в формате x-y и в диапазоне 1-3 для каждого числа
    # Также возвращает 2 значения x и y если удовлетворяет условиям, либо None
    if len(text) == 3 and text[0].isdigit() and text[1] == "-" and text[2].isdigit():
        x, y = int(text[0]), int(text[2])
        if 1<=x<=3 and 1<=y<=3:
            return x-1, y-1
    return None, None

# Фиксация позиции куда сходил пользователь
def set_position(player, x, y):
    # Проверка что клетка свободна, и установка на неё символа игрока
    # Если поле занято возвращает False
    if board[x][y] == "-":
        board[x][y] = player
        return True
    else:
        return False

def start_game():
    player = "X"    # - Символ игрока кто ходит (начинает X)
    show_board()
    while True:
        # Запрос позиции куда будет совершен ход игрока
        input_text = input(f"Сейчас ходит {player}. Введите значение x-y (0 для выхода):")
        # При вводе 0 - выход из игры
        if input_text == "0":
            print("Игра завершена пользователем.")
            break
        # Получение данных о позиции (и проверка на корректность введённых данных)
        x, y = prepare_input(input_text)
        if x == None or y == None:
            print("Вы ввели данные в неверном формате.")
            continue

        # Установки позиции куда сходил игрок
        if set_position(player, x, y):
            # показать обновленную игровую доску
            show_board()
            # проверка на выигрыш или ничью
            check = check_win()
            if check:
                if check == True:
                    print("!!! Игра окончена !!! Ничья")
                    break
                else:
                    print(f"!!! Игра окончена !!! Победил: {check}")
                    break
            else:
                # Если игра не завершена меняем игрока и продолжаем цикл с начала
                if player == "X":
                    player = "O"
                else:
                    player = "X"
                continue

        else:
            print("Данное поле занято, выберете другое")
            continue

start_game()