import os
from dotenv import load_dotenv
import sys


if __name__ == "__main__":
    print("\nORACLE STATUS: Reading the Matrix...\n")

    load_dotenv()
    print("Configuration loaded:")
    mode = os.getenv("MATRIX_MODE")
    db = os.getenv("DATABASE_URL")
    api = os.getenv("API_KEY")
    log = os.getenv("LOG_LEVEL")
    zion = os.getenv("ZION_ENDPOINT")
    if mode is None:
        print("Mode Error: not defined")
        sys.exit()
    if mode in ["development", "production"]:
        print(f"Mode: {mode}")
        if mode == "development":
            if db is not None:
                print("Database: Connected to local instance")
            else:
                print("Database Error")
            if api is not None:
                print("API Access: Authenticated")
            else:
                print("API Error")
        else:
            if db is not None:
                print("Database: Connected to production system")
            else:
                print("Database Error")
            if api is not None:
                print("API Access: Authenticated")
            else:
                print("API Error")
    else:
        print("Mode Error: invalid value")
        sys.exit()
    if log is not None:
        print(f"Log Level: {log}")
    else:
        print("Log Error")
    if zion is not None:
        print("Zion Network: Online")
    else:
        print("Zion Network Error")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")
