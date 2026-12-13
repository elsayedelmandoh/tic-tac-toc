# Tic Tac Toe Repository

Welcome to the 'Tic Tac Toe' repository! This repository contains a Python implementation of the classic Tic Tac Toe game, playable on the command line interface.

## Demo

**Live demo:** [elsayedelmandoh-tic-tac-toe.static.hf.space](https://elsayedelmandoh-tic-tac-toe.static.hf.space)

The page in `space/` runs the same rules as `tic_tac_toc.ipynb` in the browser: a 3x3 board, players
X and O, three in a row, a column or a diagonal wins, a full board with no win is a tie. It is a
static page, no server and no model.

The page also plays a series of games in which both players pick a random empty square. The
generator is xorshift32, so a seed gives the same numbers in the page and in the Python engine in
`space/game.py`.

## Results

1000 random games, seed 7, both players picking a random empty square, from `space/game.py`:

| outcome | games | share |
| --- | --- | --- |
| X wins | 576 | 57.6% |
| O wins | 303 | 30.3% |
| tie | 121 | 12.1% |

`results.json` holds the same numbers. The page reports the identical counts for the same seed, and
takes a few milliseconds for the thousand games. This measures random play, not skill: nobody is
choosing a move on purpose.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [How to Use](#how-to-use)
- [Contributing](#contributing)
- [Author](#author)

## Overview

This project involves building a Tic Tac Toe game where players enter their moves as text inputs. The goal is to get three symbols in a row, either horizontally, vertically, or diagonally.

## Features

- Design the game board as a 3x3 list of lists.
- Function to print the game board to the console.
- Function to handle player moves by updating the game board with the player's symbol in the appropriate location.
- Function to check for a win by examining rows, columns, and diagonals for three of the same symbols in a row.
- Function to check for a tie when the game board is full without any player achieving three in a row.
- Main game loop that alternates between two players, prompting them for their moves and checking for win or tie conditions.
- Ability to choose between 'X' and 'O' symbols at the start of the game.
- Option to play again or exit after the game ends.

## How to Use

1. Clone or download the repository to your local machine.
2. Open a terminal or command prompt and navigate to the repository directory.
3. Run the `tic_tac_toe.py` file using a Python interpreter.
4. Follow the on-screen instructions to play the game.
5. Enjoy the classic Tic Tac Toe experience!

## Contributing

Contributions are welcome! If you have suggestions, improvements, or additional content to contribute, feel free to open issues, submit pull requests, or provide feedback. 

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
