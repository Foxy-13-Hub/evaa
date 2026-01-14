def crisis_response_system(file_name):
    try:
        with open(file_name, "r") as file:
            print(f"ROUTINE ACCESS: Attempting access to '{file_name}'...")
            print(f"SUCCESS: Archive recovered - ``{file.read()}''")
        print("STATUS: Normal operations resumed")
    except FileNotFoundError:
        print(f"CRISIS ALERT: Attempting access to '{file_name}'...")
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    except PermissionError:
        print(f"CRISIS ALERT: Attempting access to '{file_name}'...")
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained")
    except Exception as tmp:
        print(f"CRISIS ALERT: Attempting access to '{file_name}'...")
        print("RESPONSE:", tmp)
        print("STATUS: Crisis handled")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    crisis_response_system("lost_archive.txt")
    print()
    crisis_response_system("classified_vault.txt")
    print()
    crisis_response_system("standard_archive.txt")
    print("\nAll crisis scenarios handled successfully. Archives secure.")
