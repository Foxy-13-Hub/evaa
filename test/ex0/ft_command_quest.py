import sys

if __name__ == "__main__":
    size = len(sys.argv)
    print("=== Command Quest ===")
    if len(sys.argv) == 1:
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
    else:
        i = 1
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {size - 1}")
        while i < size:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    print(f"Total arguments: {size}")
