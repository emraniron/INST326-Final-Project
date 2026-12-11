# Flag Guessing Game

## Project files

- `final_project.py` contains the Python game code.
- `flag_game_countries.json` contains country data that Emran Sayed compiled with help from ChatGPT.

## Attribution

| Method/function | Primary author | Techniques demonstrated |
| --- | --- | --- |
| `validate_guess` | Emran Sayed | `with` statements, `json.load()` |
| `suggest_country_matches` | Emran Sayed | |
| `eliminate_countries` | Nurullokh Mullajonov | Comprehensions, generator expressions |
| `fits_clue` | Nurullokh Mullajonov | |
| `suggest_best_guess` | Nurullokh Mullajonov | Sequence unpacking |
| `guess_count` | Ugonna Udoji | For loops, dictionary return values |
| `process_guess` | Oluwaseyitan Fashina | Set operations |
| `make_game_result` | Oluwaseyitan Fashina | |
| `calculate_rankings` | Yuhui Tong | Conditional expressions, key function with `list.sort()` |
| `GameBoard.__init__` | Oluwaseyitan Fashina | |
| `GameBoard.add_feedback` | Oluwaseyitan Fashina | |
| `GameBoard.get_previous_feedback` | Oluwaseyitan Fashina | |
| `GameBoard.row__maker` | Oluwaseyitan Fashina | |
| `GameBoard.display_feedback` | Oluwaseyitan Fashina | Concatenating Pandas DataFrames |
| `GameBoard.display_leaderboard` | Oluwaseyitan Fashina | |
| `main` | Oluwaseyitan Fashina | |


## How to play

1. Enter your name and choose a mode:
   - **Easy**: the answer is a well-known country with a simple flag.
   - **Hard**: the answer is a less familiar country or one with a complex flag, and your score is doubled.
2. You have 10 guesses. After each wrong guess, the board shows which of your flag's colors are also in the answer's flag, which are not, and whether the two countries are on the same continent.
3. When you have 5 or fewer guesses left and 7 or fewer countries still fit the clues, the game lists those countries.
4. The game ends when you guess the country or run out of guesses. If you lose, the game shows the answer.

## Scoring and leaderboard

A win is worth 110 points minus 10 for every guess used, doubled on hard. A loss is worth 0.

| Result | Easy | Hard |
| --- | --- | --- |
| Correct on guess 1 | 100 | 200 |
| Correct on guess 10 | 10 | 20 |
| Out of guesses | 0 | 0 |

After every game, the leaderboard lists each player's total score from all their games, from highest to lowest. Scores last until you quit the game, so several people can take turns and compare.

## Installation

This program requires Python 3.14 and Pandas.

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the game:

```bash
python final_project.py
```
