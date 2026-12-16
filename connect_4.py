#connect4_game
#hannaneh_sharifi
#404130843



# تعداد سطرها و ستون های صفحه
rows = 6
cols = 7

#با لیشت دو بعدی صفحه ی بازی رو میسازیم
board = []

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(" ")
    board.append(row)


# گرفتن نام بازیکنان
player1 = input("Enter player 1 name: ")
player2 = input("Enter player 2 name: ")

# مهره های دو بازیکن
players = [player1, player2]
pieces = ["X", "O"]

# مشخص کردن بازیکن شروع کننده
turn = 0


# نمایش صفحه بازی
def show_board():
    print()

    # نمایش شماره ستون ها
    print("0   1   2   3   4   5   6")

    # نمایش خانه های صفحه
    for i in range(rows):
        for j in range(cols):
            print(board[i][j], end=" | ")
        print()
        print("-----------------------------")

    print()


# قرار دادن مهره در ستون انتخاب شده
def drop_piece(col, piece):

    # از پایین صفحه شروع می کنیم
    for i in range(rows - 1, -1, -1):

        # اگر خانه خالی بود
        if board[i][col] == " ":
            board[i][col] = piece
            return True

    # اگر ستون پر بود
    return False


# بررسی برنده شدن بازیکن
def check_win(piece):

    # بررسی چهار مهره افقی
    for i in range(rows):
        for j in range(cols - 3):
            if (board[i][j] == piece and
                board[i][j + 1] == piece and
                board[i][j + 2] == piece and
                board[i][j + 3] == piece):
                return True

    # بررسی چهار مهره عمودی
    for i in range(rows - 3):
        for j in range(cols):
            if (board[i][j] == piece and
                board[i + 1][j] == piece and
                board[i + 2][j] == piece and
                board[i + 3][j] == piece):
                return True

    # بررسی مورب از بالا به پایین
    for i in range(rows - 3):
        for j in range(cols - 3):
            if (board[i][j] == piece and
                board[i + 1][j + 1] == piece and
                board[i + 2][j + 2] == piece and
                board[i + 3][j + 3] == piece):
                return True

    # بررسی مورب از پایین به بالا
    for i in range(3, rows):
        for j in range(cols - 3):
            if (board[i][j] == piece and
                board[i - 1][j + 1] == piece and
                board[i - 2][j + 2] == piece and
                board[i - 3][j + 3] == piece):
                return True

    # اگر هیچ حالت بردی پیدا نشد
    return False


# شروع بازی
while True:

    # نمایش صفحه
    show_board()

    # مشخص کردن بازیکن فعلی
    name = players[turn]
    piece = pieces[turn]

    print(name, "your turn")
    print("Your piece is:", piece)

    # دریافت شماره ستون
    try:
        col = int(input("Choose a column (0-6): "))

    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    # بررسی محدوده شماره ستون
    if col < 0 or col >= cols:
      print("ERROR: Number must be between 0 and 6!")
    continue

    # بررسی پر بودن ستون
    if drop_piece(col, piece) == False:
     print("ERROR: This column is full!")
     continue
    # نمایش صفحه بعد از حرکت
    show_board()

    # بررسی برنده شدن
    if check_win(piece):
        print(name, "won the game!")
        break

    # بررسی پر شدن صفحه و مساوی شدن
    full = True

    for j in range(cols):
        if board[0][j] == " ":
            full = False

    if full:
        print("The game is a draw!")
        break

    # تغییر نوبت بازیکن
    turn = 1 - turn
