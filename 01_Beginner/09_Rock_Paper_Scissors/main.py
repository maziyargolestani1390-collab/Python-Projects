print("=== Rock - Paper - Scissors ===")
print("Choices: rock, paper, scissors\n")
player1 = input("Player 1, choose: ").lower()
print("\n" * 30)
player2 = input("Player 2, choose: ").lower()
if player1 not in ["rock", "paper", "scissors"] or player2 not in ["rock", "paper", "scissors"]:
    print("\nInvalid choice!")
elif player1 == player2:
    print("\nIt's a draw!")
elif (
    (player1 == "rock" and player2 == "scissors") or
    (player1 == "paper" and player2 == "rock") or
    (player1 == "scissors" and player2 == "paper")
):
    print("\nPlayer 1 wins!")
else:
    print("\nPlayer 2 wins!")
print("\nResults")
print("Player 1:", player1)
print("Player 2:", player2)
