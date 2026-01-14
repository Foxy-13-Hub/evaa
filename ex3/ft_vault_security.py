if __name__ == "__main__":
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    try:
        print("Initiating secure vault access...")
        with open("classified_data.txt", "r") as file:
            print("Vault connection established with failsafe protocols\n")
            print("SECURE EXTRACTION:")
            print(file.read())
        with open("security_protocols.txt", "a") as file:
            file.write("\nVault automatically sealed upon completion")
        with open("security_protocols.txt", "r") as file:
            print("\nSECURE PRESERVATION:")
            print(file.read())
        print("\nAll vault operations completed with maximum security.")
    except FileNotFoundError:
        print("File not found.")
