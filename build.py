import subprocess
import sys

def main():
    print("Running Django database migrations...")
    subprocess.run(
        [sys.executable, "manage.py", "migrate", "--noinput"],
        check=True
    )
    print("Database migrations completed successfully.")

if __name__ == "__main__":
    main()
