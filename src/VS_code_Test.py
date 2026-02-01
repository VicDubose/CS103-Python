from datetime import datetime
import platform
import sys

def main():
    print("✅ VS Code Python run test (WSL)")
    print("Time:", datetime.now())
    print("Python:", sys.version.split()[0])
    print("Executable:", sys.executable)
    print("Platform:", platform.platform())
    print("first coding attempt to push in git")

if __name__ == "__main__":
    main()