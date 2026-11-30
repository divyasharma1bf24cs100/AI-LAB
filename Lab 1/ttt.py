board = [" "] * 9
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
player = "X"

for _ in range(9):
    print(f"\n{board[0]}|{board[1]}|{board[2]}\n-+-+-\n{board[3]}|{board[4]}|{board[5]}\n-+-+-\n{board[6]}|{board[7]}|{board[8]}\n")
    
    move = int(input(f"Player {player} (1-9): ")) - 1
    if board[move] != " ":
        print("Spot taken! Turn skipped.")
        continue
        
    board[move] = player
    
    if any(board[a] == board[b] == board[c] == player for a, b, c in wins):
        print(f"Player {player} wins!")
        break
        
    player = "O" if player == "X" else "X"
else:
    print("It's a draw!")
