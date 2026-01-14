import sys

if __name__ == "__main__":
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    archi_id = input("Input Stream active. Enter archivist ID: ")
    status_rep = input("Input Stream active. Enter status report: ")
    print(
        "\n{[}STANDARD{]} Archive status from "
        f"{archi_id}: {status_rep}", file=sys.stdout
    )
    print(
        "{[}ALERT{]} System diagnostic: Communication channels verified",
        file=sys.stderr
    )
    print(
        "{[}STANDARD{]} Data transmission complete",
        file=sys.stdout
    )
    print("\nThree-channel communication test successful.")
