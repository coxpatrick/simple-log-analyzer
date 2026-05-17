log_file = "auth.log"

failed_attempts = 0

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            failed_attempts += 1
            print(line.strip())

print(f"\nTotal failed login attempts: {failed_attempts}")
