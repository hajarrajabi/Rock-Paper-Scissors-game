"""
Author: HAJAR Rajabi
Date created: 13/08/2025
Description: Rock Paper Scissors game
"""

import random
from typing import List, Union


class RockPaperScissors:
    def __init__(self, name: str) -> None:
        self.name: str = name  # Store the player's name
        self.choices: List[str] = ["rock", "paper", "scissors"]  # Possible choices in the game

    def get_player_choice(self) -> Union[str, bool]:
        """
        Ask the player for their choice until a valid input is given.
        Returns:
            str  -> "rock", "paper", or "scissors" if valid choice.
            bool -> False if the user quits.
        """
        while True:
            user_choice: str = input(
                f"{self.name} Please enter your choice {self.choices}: or 'q' to quit. You got this! "
            ).strip().lower()

            if user_choice in self.choices:
                return user_choice
            elif user_choice == "q":
                print("👋 Thank you for playing! I hope you had fun. Have a wonderful day! 💛")
                return False
            else:
                print(f"❌ That is not a valid choice. Please choose from {self.choices}.")

    def get_computer_choice(self) -> str:
        """
        Randomly select a choice for the computer.
        """
        return random.choice(self.choices)

    def decide_winner(self, user_choice: str, computer_choice: str) -> str:
        """
        Determine the winner based on the choices.
        Returns a result message string.
        """
        if user_choice == computer_choice:
            return "🤝 It's a tie!"

        # Winning combinations for the player
       
