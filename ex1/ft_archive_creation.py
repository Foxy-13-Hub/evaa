if __name__ == "__main__":
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    arr_str = [
        "{[}ENTRY 001{]} New quantum algorithm discovered\n",
        "{[}ENTRY 002{]} Efficiency increased by 347%\n",
        "{[}ENTRY 003{]} Archived by Data Archivist trainee\n",
        "{[}ENTRY 004{]} 1337 is the best"
    ]
    file_name = "new_discovery.txt"
    try:
        print("Initializing new storage unit:", file_name)
        file = open(file_name, "x")
        print("Storage unit created successfully...\n")
        file.close()
        file = open(file_name, "a")
        print("Inscribing preservation data...")
        for tmp in arr_str:
            file.write(tmp)
        file.close()
        file = open(file_name, "r")
        print(file.read())
        print("\nData inscription complete. Storage unit sealed.")
        print(f"Archive '{file_name}' ready for long-term preservation.")
        file.close()
    except Exception:
        print("File already exist")
