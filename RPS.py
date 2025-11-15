# RPS.py

def player(prev_play, opponent_history=[], play_patterns={}):
    """
    This function plays Rock, Paper, Scissors by learning from the
    opponent's past moves. It uses a Markov chain (N=4) to predict
    the opponent's next move based on their last 4 moves.
    """

    # --- Configuration ---
    # Defines the move that beats the key.
    ideal_response = {"R": "P", "P": "S", "S": "R"}
    # A default move to use when we don't have enough data.
    default_guess = "P"
    # How many previous moves to use as a "key" for prediction.
    # N=4 is a good balance.
    HISTORY_LENGTH = 4

    # --- Step 1: Handle Match Resets ---
    # prev_play is "" only on the first game of a match.
    # This is our signal to reset the history and patterns
    # for the new opponent.
    if not prev_play:
        opponent_history.clear()
        play_patterns.clear()
        return default_guess

    # --- Step 2: Update History ---
    # Add the opponent's last move to our history.
    opponent_history.append(prev_play)

    # --- Step 3: Learn from the History ---
    # We need at least (HISTORY_LENGTH + 1) moves to create one
    # complete pattern (e.g., 4 moves as key, 1 as value).
    if len(opponent_history) > HISTORY_LENGTH:
        # The key is the sequence of 4 moves *before* the last one.
        key = "".join(opponent_history[-(HISTORY_LENGTH + 1):-1])
        
        # The value is the move that *followed* that sequence.
        followed_move = opponent_history[-1]

        # Initialize the pattern dictionary for this key if it's new
        if key not in play_patterns:
            play_patterns[key] = {"R": 0, "P": 0, "S": 0}
        
        # Increment the count for the move that followed the pattern
        play_patterns[key][followed_move] += 1

    # --- Step 4: Make a Prediction ---
    my_move = default_guess # Start with the default

    # We need at least HISTORY_LENGTH moves to make a prediction.
    if len(opponent_history) >= HISTORY_LENGTH:
        # Get the last 4 moves as the key to predict from.
        current_key = "".join(opponent_history[-HISTORY_LENGTH:])
        
        # Check if we have ever seen this pattern before.
        if current_key in play_patterns:
            # Get the counts of R, P, S for this pattern
            prediction_counts = play_patterns[current_key]
            
            # Predict the opponent's next move by finding
            # the one they played most often after this pattern.
            predicted_move = max(prediction_counts, key=prediction_counts.get)
            
            # Our move is the one that *beats* their predicted move.
            my_move = ideal_response[predicted_move]

    # --- Step 5: Return Our Move ---
    return my_move