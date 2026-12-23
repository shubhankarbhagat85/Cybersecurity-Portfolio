from pwn import *
import sys

if len(sys.argv) != 2:
    print("Invalid arguments!")
    print("Usage: {} <sha256sum>".format(sys.argv[0]))
    sys.exit(1)

wanted_hash = sys.argv[1].lower()
password_file = "rockyou.txt"
attempts = 0

p = log.progress("SHA-256 Password Cracker")
p.status("Attempting to crack: {}".format(wanted_hash))

try:
    with open(password_file, "r", encoding="latin-1") as password_list:
        for password in password_list:
            password = password.rstrip("\r\n").encode("latin-1")

            password_hash = sha256sum(password).decode()

            p.status(
                "[{}] Testing password candidate...".format(attempts)
            )

            if password_hash == wanted_hash:
                p.success(
                    "Password found after {} attempts!".format(attempts + 1)
                )
                print("Password: {}".format(password.decode("latin-1")))
                sys.exit(0)

            attempts += 1

    p.failure("Password hash not found after {} attempts!".format(attempts))

except FileNotFoundError:
    p.failure("Error: rockyou.txt not found!")

except KeyboardInterrupt:
    p.failure("Process interrupted by user.")
    sys.exit(1)
