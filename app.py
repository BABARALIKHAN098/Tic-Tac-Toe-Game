board=['' for  _ in range(9)]
def print_board():
    print('\n')
    print(f'{board[0]}|{board[1]}|{board[2]}')
    print('--+-----+------+-----+')
    print(f'{board[3]}|{board[4]}|{board[5]}')
    print('--+-----+------+-----+')
    print(f'{board[6]}|{board[7]}|{board[8]}')
def check_winner(player):
   win_combos=[ (0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),
    (2,5,8),(0,4,8),(2,4,6)]
   for combo in win_combos:
       if board[combo[0]]==board[combo[1]]==board[combo[2]]==player:
           return True
   return False

def check_draw():
    return "" not in board

current_player='X'
print('Welcome to tic tac toe!')
print('posstion are in number 1 to 9 (right to left)')
while True:
    print_board()
    move=input('current player choose the position btw(1 to 9)')
    if not move.isdigit()or not 1< int(move)<=9:
        print('Invalid input .Try again ')
        continue
    move=int(move)-1
    board[move]=current_player
    if check_winner(current_player):
        print_board()
        print(f'the current winner is player{current_player}')
        break
    if check_draw():
        print_board
        print('its draw best of luck again')
        break
    current_player='O' if current_player=='X' else'x'