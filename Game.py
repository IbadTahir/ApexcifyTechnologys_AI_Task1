import random
import tkinter as tk


CHOICES = ["rock", "paper", "scissors"]
COUNTER_MOVE = {
    "rock": "paper",
    "paper": "scissors",
    "scissors": "rock",
}


def get_computer_choice():
    """Return a random choice for the computer."""
    return random.choice(CHOICES)


def determine_winner(user_choice, computer_choice):
    """Determine the game outcome as a string."""
    if user_choice == computer_choice:
        return "It's a tie!"

    wins_against = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }

    if wins_against[user_choice] == computer_choice:
        return "You win!"
    return "Computer wins!"


class RockPaperScissorsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock-Paper-Scissors")
        self.root.geometry("420x340")
        self.root.resizable(False, False)

        self.user_score = 0
        self.computer_score = 0
        self.tie_score = 0
        self.user_history = []
        self.user_move_counts = {choice: 1 for choice in CHOICES}
        self.transition_counts = {
            choice: {next_choice: 1 for next_choice in CHOICES}
            for choice in CHOICES
        }

        title_label = tk.Label(
            root,
            text="Rock-Paper-Scissors",
            font=("Segoe UI", 18, "bold"),
            pady=10,
        )
        title_label.pack()

        instruction_label = tk.Label(
            root,
            text="Choose your move:",
            font=("Segoe UI", 11),
        )
        instruction_label.pack()

        button_frame = tk.Frame(root, pady=10)
        button_frame.pack()

        for choice in ["rock", "paper", "scissors"]:
            button = tk.Button(
                button_frame,
                text=choice.capitalize(),
                width=10,
                font=("Segoe UI", 10, "bold"),
                command=lambda c=choice: self.play_round(c),
            )
            button.pack(side=tk.LEFT, padx=6)

        self.user_choice_label = tk.Label(
            root,
            text="You chose: -",
            font=("Segoe UI", 11),
            pady=4,
        )
        self.user_choice_label.pack()

        self.computer_choice_label = tk.Label(
            root,
            text="Computer chose: -",
            font=("Segoe UI", 11),
            pady=4,
        )
        self.computer_choice_label.pack()

        self.result_label = tk.Label(
            root,
            text="Result: Start by choosing a move",
            font=("Segoe UI", 12, "bold"),
            pady=8,
        )
        self.result_label.pack()

        self.score_label = tk.Label(
            root,
            text=self.get_score_text(),
            font=("Segoe UI", 11),
            pady=8,
        )
        self.score_label.pack()

        self.ai_label = tk.Label(
            root,
            text="AI mode: Adaptive pattern learning enabled",
            font=("Segoe UI", 10, "italic"),
            pady=6,
        )
        self.ai_label.pack()

    def get_score_text(self):
        return (
            f"Score - You: {self.user_score} | "
            f"Computer: {self.computer_score} | Ties: {self.tie_score}"
        )

    def predict_user_next_move(self):
        """Predict the user's next move using transition and global frequencies."""
        if not self.user_history:
            return get_computer_choice()

        last_move = self.user_history[-1]
        transition_row = self.transition_counts[last_move]

        total_transition = sum(transition_row.values())
        total_global = sum(self.user_move_counts.values())

        best_move = None
        best_score = -1.0
        for move in CHOICES:
            transition_prob = transition_row[move] / total_transition
            global_prob = self.user_move_counts[move] / total_global
            blended_score = 0.7 * transition_prob + 0.3 * global_prob

            if blended_score > best_score:
                best_score = blended_score
                best_move = move

        return best_move

    def get_adaptive_computer_choice(self):
        """Choose a counter move based on predicted user behavior with exploration."""
        predicted_user_move = self.predict_user_next_move()

        if random.random() < 0.75:
            return COUNTER_MOVE[predicted_user_move]

        return get_computer_choice()

    def update_learning_model(self, user_choice):
        """Update move frequencies and transition counts after each round."""
        if self.user_history:
            previous_move = self.user_history[-1]
            self.transition_counts[previous_move][user_choice] += 1

        self.user_move_counts[user_choice] += 1
        self.user_history.append(user_choice)

    def play_round(self, user_choice):
        computer_choice = self.get_adaptive_computer_choice()
        result = determine_winner(user_choice, computer_choice)

        if result == "You win!":
            self.user_score += 1
        elif result == "Computer wins!":
            self.computer_score += 1
        else:
            self.tie_score += 1

        self.user_choice_label.config(text=f"You chose: {user_choice}")
        self.computer_choice_label.config(text=f"Computer chose: {computer_choice}")
        self.result_label.config(text=f"Result: {result}")
        self.score_label.config(text=self.get_score_text())
        self.update_learning_model(user_choice)


def main():
    root = tk.Tk()
    RockPaperScissorsApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
