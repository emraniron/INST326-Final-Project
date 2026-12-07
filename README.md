# Flag Guessing Game

## Project files

- `final_project.py` contains the Python game code.
- `flag_game_countries.json` contains country data that Emran Sayed compiled with help from ChatGPT.

## Attribution

| Method/function | Primary author | Techniques demonstrated |
| --- | --- | --- |
| `validate_guess` | Emran Sayed | `with` statements, `json.load()` |
| `suggest_country_matches` | Emran Sayed | |
| `calculate_rankings` | Yuhui Tong | Conditional expressions, key function with `list.sort()` |
| `eliminate_countries` | Nurullokh Mullajonov | |
| `guess_count` | Ugonna Udoji | |
| `process_guess` | Oluwaseyitan Fashina | Set operations |
| `main` | Oluwaseyitan Fashina | |
| `FeedbackHistoryBoard.display_feedback` | Oluwaseyitan Fashina | Concatenating Pandas DataFrames |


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