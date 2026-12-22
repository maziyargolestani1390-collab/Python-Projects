VALID_CHOICES = {"rock", "paper", "scissors"}
BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def get_choice(player):
    choice = input(f"{player}, choose rock, paper, or scissors: ")
    return choice.strip().lower()


def main():
    print("=== Rock - Paper - Scissors ===")
    print("Choices: rock, paper, scissors\n")

    player1 = get_choice("Player 1")
    print("\n" * 30)
    player2 = get_choice("Player 2")

    if player1 not in VALID_CHOICES or player2 not in VALID_CHOICES:
        print("\nInvalid choice! Please use rock, paper, or scissors.")
        return

    if player1 == player2:
        print("\nIt's a draw!")
    elif BEATS[player1] == player2:
        print("\nPlayer 1 wins!")
    else:
        print("\nPlayer 2 wins!")

    print("\nResults")
    print("Player 1:", player1)
    print("Player 2:", player2)


if __name__ == "__main__":
    main()
