if __name__ == "__main__":
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")

    print("Initializing new storage unit: new_discovery.txt")
    file = open("new_discovery.txt", "w")
    print("Storage unit created successfully...")
    print("\nInscribing preservation data...")
    text = '''[ENTRY 001] New quantum algorithm discovered
[ENTRY 002] Efficiency increased by 347%
[ENTRY 003] Archived by Data Archivist trainee'''
    file.write(text)
    print(text)
    print("\nData inscription complete. Storage unit sealed.")
    file.close()
    print("Archive 'new_discovery.txt' ready for long-term preservation.")
