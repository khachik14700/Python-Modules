import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    arguments = len(sys.argv)
    if arguments == 1:
        print("No arguments provided!")
        print("Program name:", sys.argv[0])
    else:
        print("Program name:", sys.argv[0])
        print("Arguments received:", arguments - 1)
        for i in range(1, arguments):
            print(f"Argument {i}: {sys.argv[i]}")

    print("Total arguments:", arguments)
