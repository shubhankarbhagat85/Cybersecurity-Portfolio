
#!/usr/bin/env python3

"""
Python-Based SSH Authentication Testing Tool

Purpose:
Educational SSH authentication testing in an authorized
local lab environment.

Target: 127.0.0.1
Library: Pwntools, Paramiko
"""

from pwn import ssh, context
import paramiko
import socket

host = "127.0.0.1"
username = "notroot"
wordlist = "ssh-common-passwords.txt"
timeout = 3

attempts = 0
authenticated = False

# Suppress unnecessary Pwntools output
context.log_level = "error"

print("\n======================================")
print(" SSH Authentication Testing Tool")
print("======================================")

print(f"Target Host : {host}")
print(f"Username    : {username}")
print(f"Wordlist    : {wordlist}")
print("--------------------------------------\n")


try:
    with open(wordlist, "r", encoding="utf-8") as password_list:

        for password in password_list:

            password = password.rstrip("\r\n")

            if not password:
                continue

            attempts += 1

            print(f"[{attempts}] Testing authentication...")

            response = None

            try:
                response = ssh(
                    host=host,
                    user=username,
                    password=password,
                    timeout=timeout
                )

                if response.connected():
                    authenticated = True

                    print("\n[+] SSH authentication successful!")
                    print(f"[+] Username: {username}")
                    print(f"[+] Attempts: {attempts}")

                    break

            except paramiko.ssh_exception.AuthenticationException:
                print("[-] Authentication failed.")

            except (socket.timeout, TimeoutError):
                print("[!] Connection timed out.")

            except paramiko.ssh_exception.SSHException:
                print("[!] SSH protocol/transport error.")

            except OSError as error:
                print(f"[!] Network error: {error}")

            finally:
                if response is not None:
                    response.close()

except FileNotFoundError:
    print(f"\n[!] Wordlist not found: {wordlist}")

except PermissionError:
    print("\n[!] Permission denied while accessing wordlist.")

finally:

    print("\n======================================")
    print("          TEST SUMMARY")
    print("======================================")

    print(f"Target       : {host}")
    print(f"Username     : {username}")
    print(f"Total Attempts: {attempts}")

    if authenticated:
        print("[+] Valid SSH authentication established.")

    else:
        print("[-] No successful authentication recorded.")

    print("======================================\n")
