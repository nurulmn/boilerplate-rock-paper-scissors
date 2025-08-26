# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.

from collections import Counter

def player(prev_play, opponent_history=[], n=3):
    if not prev_play:
        opponent_history.clear()

    opponent_history.append(prev_play)

    # default move
    guess = "R"

    if len(opponent_history) > n:
        # ambil pola terakhir sepanjang n
        last_n = "".join(opponent_history[-n:])
        patterns = []

        for i in range(len(opponent_history) - n):
            if "".join(opponent_history[i:i+n]) == last_n:
                if i + n < len(opponent_history):
                    patterns.append(opponent_history[i+n])

        if patterns:
            # ambil langkah yang paling sering muncul setelah pola itu
            prediction = Counter(patterns).most_common(1)[0][0]
            # counter langkah prediksi
            counter = {"R": "P", "P": "S", "S": "R"}
            guess = counter[prediction]

    return guess




