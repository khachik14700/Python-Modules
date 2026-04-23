if __name__ == "__main__":
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    print("Accessing Storage Vault: ancient_fragment.txt")
    file = None
    try:
        file = open("ancient_fragment.txt", "r")
        print("Connection established...\n")
        text = file.read()
        print("RECOVERED DATA:")
        print(text)
    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first.")
    finally:
        if file:
            file.close()
            print("\nData recovery complete. Storage unit disconnected.")
