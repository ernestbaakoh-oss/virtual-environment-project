import sys


def main() -> None:
    print("Virtual environment is active!")
    print(f"Python: {sys.executable}")
    print(f"Version: {sys.version.split()[0]}")


if __name__ == "__main__":
    main()
