import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    scores_arr = []
    size = len(sys.argv)
    if size > 1:
        i = 1
        while i < size:
            try:
                nb = int(sys.argv[i])
                scores_arr.append(nb)
            except ValueError as tmp:
                print("Caught ValueError:", tmp)
            i += 1
        size = len(scores_arr)
        print(f"Scores processed: {scores_arr}")
        print(f"Total players: {size}")
        print(f"Total score: {sum(scores_arr)}")
        print(f"Average score: {sum(scores_arr) / size:.2f}")
        print(f"High score: {max(scores_arr)}")
        print(f"Low scores: {min(scores_arr)}")
        print(f"Score range: {max(scores_arr) - min(scores_arr)}")
    else:
        print(
            f"No scores provided. Usage: python3 {sys.argv[0]},"
            " <score1> <score2> ..."
        )
