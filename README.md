# DICE-MULTIPLAYER

A simple terminal-based multiplayer dice game written in Python. Players take turns rolling a six-sided die, build a turn score, and choose whether to roll again or hold. The first player to reach the configured winning score wins.

## Features

- Supports 2 to 4 players
- Supports human players and automated bots
- Custom winning score
- Rolling a `1` loses the current turn score
- Holding adds the turn score to the player's total score
- Live scoreboard after each turn
- Bot actions based on the current turn and highest opponent score

## Requirements

- Python 3
- No third-party packages required

## Getting Started

Clone the repository:

```bash
git clone https://github.com/paulolulaja97/DICE-MULTIPLAYER.git
cd DICE-MULTIPLAYER
```

Run the game:

```bash
python player_info.py
```

## How to Play

1. Enter the number of players (from 2 to 4).
2. Enter a name for each player.
3. Choose whether each player is a bot by entering `y` or `n`.
4. Enter the winning score.
5. On each turn:
   - Enter `R` to roll the die.
   - Enter `H` to hold and bank the turn score.

Rolling a number from `2` to `6` adds it to the player's turn score. Rolling `1` resets the turn score to zero and immediately ends the turn.

## Bot Behavior

If a bot is behind or tied with the highest score, it rolls until its turn score reaches `35`, then holds. If the bot is winning, it holds once its turn score reaches `25`; otherwise it continues rolling.

## Code Structure

The repository contains one source file:

- `player_info.py` — defines the `Player` and `Game` classes, contains the bot logic and terminal user interface, and starts the game through `game_settings()`.

## License

No license has been specified for this repository.
