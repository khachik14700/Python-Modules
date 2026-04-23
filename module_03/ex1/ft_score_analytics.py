import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    argc = len(sys.argv)
    if argc == 1:
        print(f"No scores provided. Usage: python3"
              f"{sys.argv[0]} <score1> <score2> ...")
    else:
        scores = []
        flag = 0
        for i in range(1, argc):
            try:
                scores.append(int(sys.argv[i]))
            except ValueError:
                print(f"oops, I typed ’{sys.argv[i]}’ instead of ’1000’")
                flag = 1
        if (flag == 0):
            print(f"Scores processed: {scores}")
            print(f"Total players: {len(scores)}")
            print(f"Total score: {sum(scores)}")
            print(f"Average score: {sum(scores) / len(scores)}")
            print(f"High score: {max(scores)}")
            print(f"Low score: {min(scores)}")
            print(f"Score range: {(max(scores) - min(scores))}")
