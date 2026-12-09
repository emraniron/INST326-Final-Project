import json
import random
import pandas as pd


def validate_guess(guess, previous_guesses):
    """
    Accept country names, reject repeats, and suggest partial matches.

    Primary author: Emran Sayed
    Techniques demonstrated: with statements and json.load()

    Adds the lowercase country name to previous_guesses when accepted.
    """
    with open("flag_game_countries.json", "r", encoding="utf-8") as file:
        country_database = json.load(file)

    normalized_guess = guess.strip().lower()

    if normalized_guess in previous_guesses:
        return "Already guessed"

    for country in country_database:
        country_name = country["country"]
        if normalized_guess == country_name.lower():
            previous_guesses.append(normalized_guess)
            return country_name

    suggestions = suggest_country_matches(guess, country_database)

    if len(suggestions) == 1:
        return f"Did you mean {suggestions[0]}?"
    if suggestions:
        return "Please choose: " + " or ".join(suggestions)

    return "Country not found"


def suggest_country_matches(guess, country_database):
    """
    Return country names whose words match the guess's prefixes in order.

    Primary author: Emran Sayed
    """
    guess_words = guess.lower().split()
    if not guess_words:
        return []

    suggestions = []

    for country in country_database:
        country_name = country["country"]
        next_word = 0

        for country_word in country_name.lower().split():
            if country_word.startswith(guess_words[next_word]):
                next_word += 1
                if next_word == len(guess_words):
                    suggestions.append(country_name)
                    break

    return suggestions



def eliminate_countries(possible_countries, previous_feedback):
    """
    Narrow down the list of possible countries using feedback from
    previous guesses. Compare each remaining country against the known
    color and continent clues, removing countries that contradict the
    feedback.
    Primary Author: Nurullokh Mullajonov
    Sequence:
        Retrieve previous feedback, evaluate possible countries,
        eliminate incompatible countries, and return the remaining list.

    Iteration:
        Loop through countries and previous clues to check compatibility.

    Conditional:
        Eliminate countries that contradict known color or continent
        information and keep those that satisfy all clues.
    
    Args:
        possible_countries (list): country dictionaries from
            flag_game_countries.json that could still be the answer.
        previous_feedback (list): one dictionary per earlier guess with
            "guess" (the guessed country's dictionary), "matching_colors"
            (list of the guessed flag's colors that are in the answer's
            flag), and "continent_match" (True if the continents match).

    Returns:
        list: the countries that agree with every clue so far.
    """
    remaining = []

    for country in possible_countries:
        country_colors = set(country["colors"])
        fits_all_clues = True

        for clue in previous_feedback:
            guessed = clue["guess"]
            matching_colors = set(clue["matching_colors"])
            ruled_out_colors = set(guessed["colors"]) - matching_colors
            same_continent = country["continent"] == guessed["continent"]

            if country["country"] == guessed["country"]:
                fits_all_clues = False
            elif not matching_colors.issubset(country_colors):
                fits_all_clues = False
            elif country_colors & ruled_out_colors:
                fits_all_clues = False
            elif clue["continent_match"] != same_continent:
                fits_all_clues = False

            if not fits_all_clues:
                break

        if fits_all_clues:
            remaining.append(country)

    return remaining

def guess_count(previous_guesses, max_guesses=10):
    """
    Count the guesses a player has used and check whether any tries are left.

    Primary author: Ugonna Udoji
    Techniques demonstrated: for loops and dictionary return values

    Sequence:
        Validate the limit, load the valid country names from the JSON,
        count the player's guesses, calculate how many remain, and return
        the updated counts.

    Iteration:
        Loop through previous_guesses, adding one to the count for each
        guess that is a real country in flag_game_countries.json and has not
        already been counted.

    Conditional:
        Skip anything that is not a country in the JSON and any repeat (so
        it never costs the player a try, just like validate_guess), stop
        counting at max_guesses, and mark the player as out of guesses when
        no tries remain.

    Args:
        previous_guesses (list): the player's accepted guesses so far,
            including the latest one. This is the same list validate_guess
            adds to, so entries are lowercase country names.
        max_guesses (int): the most guesses allowed. (Default: 10)

    Returns:
        dict: "guesses_used", "guesses_remaining", and "out_of_guesses".
            This is the guess_info dictionary that process_guess expects, and
            guesses_used is the number of attempts calculate_rankings scores.

    Raises:
        ValueError: if max_guesses is less than 1.
    """
    if max_guesses < 1:
        raise ValueError("max_guesses must be at least 1")

    with open("flag_game_countries.json", "r", encoding="utf-8") as file:
        country_database = json.load(file)

    valid_names = []
    for country in country_database:
        valid_names.append(country["country"].lower())

    guesses_used = 0
    counted_guesses = []

    for guess in previous_guesses:
        normalized_guess = str(guess).strip().lower()

        is_country = normalized_guess in valid_names
        is_repeat = normalized_guess in counted_guesses

        if is_country and not is_repeat and guesses_used < max_guesses:
            counted_guesses.append(normalized_guess)
            guesses_used += 1

    guesses_remaining = max_guesses - guesses_used

    return {
        "guesses_used": guesses_used,
        "guesses_remaining": guesses_remaining,
        "out_of_guesses": guesses_remaining == 0,
    }

def process_guess(guess_info, country_info):
    """
    status: Complete
    Author: Oluwaseyitan Fashina
    
    Compares the guessed country with the target country to generate feedback 
    based on flag colors, continent, and country name.
    
    Sequence: Retrieve country information, convert flag colors into
    sets, compare colors and continents, and generate feedback.
    
    Conditional: Check for matching colors, matching continents, and 
    whether the guessed country is correct
        
        
    Args:
        guess_info (dict): a dictionary containing info about the country guessed
            by the person
        
        country_info (dict): a dictionary containing  info about the country 
        that the player is trying to guess
        
    Returns: feedback (dict): feedback containing the guessed country's 
    information, matching colors, nonmatching guessed colors, whether the
    continents match, and whether the guess is correct. 
            
    Claimed technique: Set operations (intersection and difference).
    
    """
    
    guess_colors = set(guess_info["colors"])
    country_colors = set(country_info["colors"])

    matching_colors = guess_colors & country_colors
    other_colors = guess_colors - country_colors
    
    matching_cotinents = (guess_info["continent"] == country_info["continent"])
    
    correct = guess_info["country"] == country_info["country"]
    

    feedback ={
        "guess":guess_info,
        "matching_colors":list(matching_colors),
        "continent_match":matching_cotinents,
        "other_colors":list(other_colors),
        "correct_guess":correct
    }
    
    return feedback

def make_game_result(player,difficulty,count_info,feedback):
    """
    Constructs a dicitonary containing the results of a completed game.
    
    Args:
        player (str): The name of the player.
        difficulty (str): The selected difficulty level.
        count_info (dict): Information about the player's attempts.
        feedback (dict): Feedback from the player's final guess.
        
    
    Returns:
        dict: The player's name, difficulty, number of attempts, and whether the
        player won the game.
    """
    
    return {
        "player":player,
        "difficulty":difficulty,
        "attempts":count_info["guesses_used"],
        "won":feedback["correct_guess"]
        
        
        
    }
    
    
def calculate_rankings(game_results, player_records):
    """
    Calculate player scores based on difficulty level, number of attempts, and 
    whether the player successfully guessed the country. Update player records, 
    track their best scores, and organize players into a leaderboard.
    
    Sequence: Retrieve player records, calculate scores, update records, compare
    player performances, and generate rankings.
    
    Iteration: Loop through game results to calculate scores and through player 
    records to determine rankings.
    
    Conditional: Award points based on wins, attempts, and difficulty; update 
    personal bests when scores improve; handle ties between players.

    Args:
        game_results (list): a list of dictionaries, containing player's names,
        the difficulty level, the number of attempts used, and whether the 
        player guessed the country correctly.
        player_records (dict): a dictionary with player's names, their total 
        scores, best score, and number of games they have played.
        
    Returns:
        rankings (list): a list of scores from highest to lowest. 
    """
    for game in game_results:
        name = game["player"]
        multiplier = 2 if game["difficulty"] == "hard" else 1
        score = (110 - game["attempts"] * 10) * multiplier if game["won"] else 0
        if name not in player_records:
            player_records[name] = {"total_score": 0, "best_score": 0, 
                                    "games_played": 0}
        player_records[name]["total_score"] += score
        player_records[name]["games_played"] += 1
        if score > player_records[name]["best_score"]:
            player_records[name]["best_score"] = score
    rankings = []
    for name in player_records:
        rankings.append((name, player_records[name]["total_score"]))
    rankings.sort(key = lambda player: player[1], reverse = True)
    return rankings
    pass


class GameBoard:
    """
    Staus: Complete 
    Author: Oluwaseyitan Fashina
    
    Represents the display boards for the Flag guessing game 
    
    Manages the player's feedback history and displays both the feedback table
    and the leaderboard using Pandas DataFrames.
    
    Attributes:
        title (str): The title of the game.
        feedback_entries (list): A list of dictionaries containing feedback
            from the player's previous guesses.
    """
    
    
    def __init__(self):
        """
        Author: Oluwaseyitan Fashina
        
        Initializes the feedback history board.
        
        Side effects:
            Creates the title and initializes an empty list for storing
            feedback from the player's guesses.
        """

        self.title = "Flag Guessing Game"
        self.feedback_entries = []
        
        
    def add_feedback(self,feedback):
        """
        Author: Oluwaseyitan Fashina
        
        Adds feedback from the player's most recent guess to the 
        feedback history
        
        Args:
            feedback (dict): A dictionary containing the feedback generated from
                the player's guess
            Side effects:
                Updates feedback_entries by adding the new feedback.
        """
        self.feedback_entries.append(feedback)
        
    def get_previous_feedback(self):
        """
        Author: Oluwaseyitan Fashina

        Retrieves the feedback from all previous guesses made during the current
        game.

        Returns:
            list: A list of dictionaries containing previous feedback.
        """
        
        return self.feedback_entries
 
        
    def row__maker(self,feedback):
        """
        Author: Oluwaseyitan Fashina

        Converts the feedback from an individual guess into a readable
        DataFrame row.

        Sequence: Retrieve the guessed country's information, format
            the matching and nonmatching colors, and create a DataFrame.

        Conditional: Display None when there are no matching or nonmatching
            colors and convert the continent comparison into a Yes or No 
            response.

        Args:
            feedback (dict): A dictionary containing information and 
                feedback from an individual guess.

        Returns:
            DataFrame: A single row containing the guessed country,
                matching colors, nonmatching colors, and whether the continents 
                match.
        """
        guess_text = feedback["guess"]["country"]
        matching_colors_text = (", ".join(feedback["matching_colors"]) 
                                if feedback["matching_colors"] 
                                else "None")
        
        other_colors_text = (", ".join(feedback["other_colors"]) 
                                if feedback["other_colors"] 
                                else "None")
        content_match_text = ("Yes" if feedback["continent_match"] else "NO")
        
        return pd.DataFrame([{
            "Country": guess_text,
            "Matching Colors":matching_colors_text,
            "Non-matching colors":other_colors_text,
             "Same Continent?":content_match_text
        }])
        
       
    def display_feedback(self,count_info):
        """
        Author: Oluwaseyitan Fashina

        Displays all the player's previous guesses and their feedback in a 
        table, along with the remaining number of attempts.

        Sequence: Display the game title and remaining attempts, 
        create an empty DataFrame, combine the feedback rows,
            and display the completed table.

        Iteration: Loop through the previous feedback entries and
            concatenate each formatted row into the DataFrame.

        Args:
            count_info (dict): A dictionary containing information
                about the player's attempts.

        Side effects:
            Displays the feedback history and remaining guesses
            in the terminal.
            
        Claimed technique:  Concatenating Pandas DataFrame
        """
        print(self.title)
        print(f"Guesses remaining: {count_info["guesses_remaining"]}")
        print("------------------------------------------")

        df = pd.DataFrame(columns=["Country", "Matching Colors",
                                   "Non-matching colors", "Same Continent?"])
        
        for country in self.feedback_entries:
            df = pd.concat([df,self.row__maker(country)],ignore_index=True)
        print(df)
        
        
    def display_leaderboard(self, leaderboard):
        
        """
        Author: Oluwaseyitan Fashina
        
        Displays the player rankings in a readable table
        
        Sequence:
            Creates an empty DataFrame, converts each player record into a row,
            concatentates the rows, and then displays the table
            
        Args:
            leaderboard (list): A list of tuples containing player names and
            their scores, ordered by ranking.
            
        Side effects:
            Displays the player rankings in the terminal.
        """
        df = pd.DataFrame(columns=["Name", "Score"])
        for record in leaderboard:
            row = pd.DataFrame([record],index=[len(df) + 1],
                                columns=df.columns)
            df = pd.concat([df,row],ignore_index=False)
        
        print("Leaderboard")
        print("___________________________")
        print(df)
        print()
                
def main():
    """
    Status: Complete untill more functions are added
    Author: Oluwaseyitan Fashina

    Initializes and manages the Flag Guessing Game

    Coordinates difficulty selection, random country selection,
    guess validation, attempt tracking, feedback generation, 
    country elimination, and the feedback history board through the 
    corresponding functions and methods.

    Sequence:
        Loads the country database, receives player information,
        selects a target country based on difficulty, processs guesses, 
        determines the game result, and displays the  rankings.

    Iteration: Loop through games, player attempts, and country
        information to manage the game.

    Conditional: Check whether guesses are valid, determine whether the player 
        has won or lost, and determine whether the player wants to play again.

    
    """
    with open("flag_game_countries.json", "r", encoding="utf-8") as file:
            country_database = json.load(file)
            
    game_results = []
    
    country_names = [country["country"] for country in country_database]
    
    player_records = {}
    
    running = True

    game_running = True
    
    while game_running:

        print("--------------------------------------------------")
        print("Welcome to our Flag Guessing Game!")

        player = input("Enter your name: ")
        difficulty = ""
        while difficulty not in ["easy", "hard"]:
            difficulty = input("Choose a difficulty (easy/hard): ").strip().lower()
        max_guesses = 5 if difficulty == "hard" else 10
        print(f"You have {max_guesses} attempts to guess the country. Good luck!")

        print()
        player = input("Enter your name: ").strip().capitalize()
        print()
         
        difficulty = input("Enter Mode (Easy or Hard):").strip().lower()
        choosing_difficulty = True
        while choosing_difficulty:
            if difficulty == "easy":
                
                difficulty_countries = ([country 
                                     for country in country_database 
                                     if country["familiarity"] >= 3 
                                     and country["flag_complexity"] <= 3]) 
                break
            elif difficulty == "hard":
                
                difficulty_countries = ([country
                                     for country in country_database 
                                     if country["familiarity"] < 3 
                                     or country["flag_complexity"] > 3])
                break
            else:
                print("Invalid input, Choose Easy or hard ")   
                difficulty = input("Enter Mode (Easy or Hard)")             
            

        
        print("You have 10 attempts to guess the country. Good luck!")
        print()
        
        
        country_to_guess_info = random.choice(difficulty_countries)
        country_to_guess = country_to_guess_info["country"]
        
        print(f"Testing purpose: Answer is {country_to_guess}")
        
        gameboard = GameBoard()
        previous_guesses = []
        
        game_round = True
        while game_round:
            inputting = True
            while inputting:
                
                player_guess = input("Enter your guess: ")
                print()
                guess = validate_guess(player_guess,previous_guesses)
                if guess in country_names:
                    break
                else:
                    print(guess) #Error messing/ sugesstion
        

                
        
            for country in country_database:
                if country["country"] == guess:
                    guessed_country_info = country
                    break
            count_info = guess_count(previous_guesses, max_guesses)
            feedback = process_guess(guessed_country_info,country_to_guess_info)
            gameboard.add_feedback(feedback)
            possible_countries = eliminate_countries(country_database,
                                gameboard.get_previous_feedback())
            
            
            

            if feedback["correct_guess"]:
                print(f"You won in {count_info["guesses_used"]} attempts")
                won = True
                break
            if count_info["out_of_guesses"]:
                print("You Lose. Better luck Next time.")
                print(f"The country was {country_to_guess}.")
                won = False
                break

        game_result = {
            "player": player,
            "difficulty": difficulty,
            "attempts": count_info["guesses_used"],
            "won": won,
        }
        rankings = calculate_rankings([game_result], player_records)

        print()
        print("Leaderboard")
        print("------------------------------------------")
        rank = 0
        previous_score = None
        for position, (name, total_score) in enumerate(rankings, start=1):
            if total_score != previous_score:   # tied players share a rank
                rank = position
                previous_score = total_score
            record = player_records[name]
            print(f"{rank}. {name} - {total_score} points "
                  f"(best: {record["best_score"]}, "
                  f"games: {record["games_played"]})")
        print()

        retry = input("Play again?(N to end game, Y to retry):")
        print()
        if retry.lower() in ["n", "no"]:
            running = False


            if feedback["correct_guess"] == False:
                gameboard.display_feedback(count_info)
                if count_info["out_of_guesses"]:
                    print(
                        f"You Lose. The answer was {country_to_guess}")
                    break
                elif (count_info["guesses_remaining"] <= 5 
                      and len(possible_countries) <= 7):
                    
                    print(f"Possible countries are {', '.join(
                    country["country"] for country in possible_countries)} ")
                    print()
                else:
                    continue
            else:
                print(
                    f"You won in {count_info["guesses_used"]} "
                    f"{
                        'attempt'
                        if count_info["guesses_used"] == 1 
                        else 'attempts'
                        }"
                        )
                print()
                break
                
        game_result = make_game_result(player,difficulty,count_info,feedback)
        
        game_results.append(game_result)
        
        player_records = {}
        leaderboard = calculate_rankings(game_results,player_records)
        
        gameboard.display_leaderboard(leaderboard)
            
        
                
        retry = input(
            "Play again?(N to end game, any other key to play again):")
        print()
        if retry.lower() in ["n","no"]:
            game_running = False
            break
        else:
            continue
                
                     
                
if __name__ == "__main__":
    main()
            