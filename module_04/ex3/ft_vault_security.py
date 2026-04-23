if __name__ == "__main__":
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")
    print("Initiating secure vault access...")
    name = "classified_data.txt"
    try:
        with open(name, "r") as file:
            print("Vault connection established with failsafe protocols\n")
            text = file.read()
            print("SECURE EXTRACTION:")
            print(text)
            print()
        with open(name, "w") as file:
            print("SECURE PRESERVATION:")
            text = "[CLASSIFIED] New security protocols archived"
            file.write(text)
            print(text)
        print("Vault automatically sealed upon completion")
        print("\nAll vault operations completed with maximum security.")
    except FileNotFoundError as er:
        print(er)
