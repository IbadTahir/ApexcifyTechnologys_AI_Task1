# Rock-Paper-Scissors Game (Tkinter)

A simple desktop Rock-Paper-Scissors game built with Python and Tkinter.

## Project Overview

This project provides a GUI where you can:
- Choose Rock, Paper, or Scissors
- Play against a computer that adapts using probability-based pattern learning
- See the round result immediately
- Track running scores for player wins, computer wins, and ties
- Bonus (Advanced): AI learns user behavior patterns and predicts likely next moves

## Project File

- Game.py: Main application script and game logic

## Requirements

- Python 3.8 or newer

## Dependencies Install

This project uses Python standard library modules only:
- tkinter
- random

No third-party package installation is required.

If tkinter is missing on your machine, install it as follows:

Windows:
- Reinstall Python from python.org and ensure Tk/Tcl support is included (default in most installers)

Ubuntu or Debian:
- sudo apt update
- sudo apt install python3-tk

macOS (Homebrew Python):
- brew install python-tk

## Run the Project

From the project folder, run:

    python Game.py

On Windows, you can also run:

    py Game.py

## How It Works

- The AI stores your move history and transition patterns (for example, what you play after "rock")
- It estimates your next move with blended probabilities:
    - Transition probability from your last move
    - Overall frequency of your past moves
- In most rounds, it plays the counter move to the predicted choice; sometimes it explores with a random move
- Winner logic is based on standard Rock-Paper-Scissors rules
- Score labels update after every round
