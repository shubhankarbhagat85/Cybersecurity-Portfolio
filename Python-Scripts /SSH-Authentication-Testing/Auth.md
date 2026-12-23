# Python-Based SSH Authentication Testing Tool

## 1. Overview

The **Python-Based SSH Authentication Testing Tool** is an educational security project designed to demonstrate automated SSH authentication testing using Python.

The tool uses a predefined password wordlist to perform sequential authentication attempts against a locally hosted SSH service. Its purpose is to understand how password-based SSH authentication works, how automated authentication testing operates, and why weak credentials can expose systems to security risks.

The project uses Python libraries such as Pwntools and Paramiko to establish SSH connections and handle authentication-related exceptions.

**Project Details:**

| Parameter | Description |
|---|---|
| Project Name | Python-Based SSH Authentication Testing Tool |
| Programming Language | Python 3 |
| Protocol | SSH (Secure Shell) |
| Libraries | Pwntools, Paramiko |
| Testing Method | Wordlist-Based Authentication Testing |
| Target Environment | Localhost (192.168.1.24) |
| Target Username | kali |
| Purpose | Educational and Authorized Security Testing |

## 2. Summary

This project demonstrates how Python can be used to automate SSH authentication testing through a wordlist-based approach.

Instead of manually entering credentials, the script reads candidate passwords from a text file and processes them sequentially. It attempts to establish an SSH session using the specified username and each candidate password.

The authentication process is handled through Pwntools, while Paramiko is used to identify authentication-related exceptions.

If authentication succeeds, the script identifies the successful login attempt. If authentication fails, it handles the exception and continues processing the remaining candidates.

This project highlights the security implications of weak passwords and demonstrates why SSH authentication requires appropriate security controls.

## 3. About Python and Its Role in Offensive Security

Python is one of the most widely used programming languages in cybersecurity because of its simplicity, flexibility, and extensive ecosystem of security-related libraries.

In offensive security, Python helps security researchers automate repetitive tasks, interact with network services, develop testing utilities, and analyze potential vulnerabilities.

### How Python Helps in Offensive Security

**1. Automation**

Python can automate repetitive security-testing activities, reducing manual effort and improving testing efficiency.

**2. Network Communication**

Libraries such as Socket, Scapy, and Paramiko allow security professionals to interact with network protocols and services.

**3. Penetration Testing**

Python can be used to develop custom security-testing scripts for identifying weaknesses in authentication, network configurations, and applications.

**4. Exploit Development**

Python provides useful libraries and frameworks for understanding vulnerabilities and developing controlled proof-of-concept exploits.

**5. Security Analysis**

Python can process logs, analyze network traffic, automate reconnaissance, and assist in identifying suspicious activity.

### Why Python Was Used in This Project

Python was selected because:

- It offers straightforward syntax and readability.
- Pwntools provides convenient SSH interaction functionality.
- Paramiko provides SSH-related exception handling.
- It supports file handling for reading password wordlists.
- It allows authentication-testing workflows to be automated.

Python makes it easier to understand how authentication-testing tools operate without requiring complex low-level programming.

## 4. Script Breakdown

### 4.1 Importing Required Libraries

```python
from pwn import *
import paramiko
```

- `pwntools`: Provides the `ssh()` helper function for establishing SSH connections.
- `paramiko`: Provides SSH-related exception classes, including `AuthenticationException`.

### 4.2 Target Configuration

```python
host = "192.168.1.24"
username = "kali"
attempts = 0
```

- `host`: Specifies the target SSH server.
- `127.0.0.1`: Represents the local machine through the loopback interface.
- `username`: Defines the account used for authentication testing.
- `attempts`: Tracks the number of processed password candidates.

### 4.3 Reading the Password Wordlist

```python
with open("ssh-common-passwords.txt", "r") as password_list:
```

The script opens a text file containing candidate passwords.

Each line represents a password candidate that is processed during the authentication-testing workflow.

```python
password = password.strip()
```

The `strip()` method removes leading and trailing whitespace, including newline characters.

### 4.4 Establishing an SSH Connection

```python
response = ssh(
    host=host,
    user=username,
    password=password,
    timeout=1
)
```

The Pwntools SSH helper attempts to establish an authenticated SSH session using the supplied credentials.

The timeout parameter specifies the maximum time allowed for the connection operation.

### 4.5 Checking Authentication

```python
if response.connected():
```

The script checks whether the SSH session has been successfully established.

A successful authenticated connection indicates that the supplied credentials were accepted by the SSH service.

The script then reports the successful authentication result and closes the session.

### 4.6 Exception Handling

```python
except paramiko.ssh_exception.AuthenticationException:
    print("[X] Invalid password!")
```

If the SSH server rejects the supplied credentials, an authentication exception is raised.

The exception handler catches this failure and allows the program to continue processing the wordlist.

**Technical Note:** Other errors, such as connection refusal, timeouts, and SSH transport failures, may require additional exception handling.

### 4.7 Script Execution Flowchart

The following flowchart represents the logical execution of the authentication-testing script.

```mermaid
flowchart TD
    A([Start]) --> B[Import Pwntools and Paramiko]
    B --> C[Configure SSH Host and Username]
    C --> D[Open Password Wordlist]
    D --> E[Read Next Password Candidate]
    E --> F{More Passwords Available?}
    F -- No --> G[End: Wordlist Exhausted]
    F -- Yes --> H[Attempt SSH Authentication]
    H --> I{Authentication Successful?}
    I -- Yes --> J[Report Successful Authentication]
    J --> K[Close SSH Session]
    K --> L([Stop])
    I -- No --> M[Handle Authentication Failure]
    M --> E
```

### Flowchart Explanation

1. **Initialization:** The required libraries and target parameters are initialized.
2. **Wordlist Loading:** The password file is opened.
3. **Candidate Selection:** The next password candidate is read.
4. **Authentication Attempt:** An SSH authentication request is initiated.
5. **Result Evaluation:** The script evaluates whether an authenticated SSH session was established.
6. **Failure Handling:** Authentication failures are handled through exception management.
7. **Termination:** The process stops after successful authentication or when the wordlist is exhausted.

## 5. How It Could Be Used

This type of tool can help security professionals understand and evaluate password-based SSH authentication within authorized environments.

### Potential Use Cases

**1. Local Security Labs**

Students can use an isolated virtual machine environment to understand SSH authentication and automated security testing.

**2. Password Security Assessment**

Security administrators can use controlled authentication audits to evaluate whether weak credentials are being used within an approved testing environment.

**3. Cybersecurity Education**

The project helps beginners understand how authentication requests, password candidates, SSH sessions, and exception handling work together.

**4. Understanding Brute-Force Attack Patterns**

The workflow demonstrates the general behaviour of automated password-guessing attempts, helping defenders understand how such activity may appear in SSH server logs.

**5. Defensive Security Research**

The project provides a foundation for studying authentication failures, account lockout mechanisms, rate limiting, and SSH monitoring.

**Important:** Testing should only be performed against systems you own or have explicit authorization to assess.

## 6. Outcome

The project demonstrates how Python can automate SSH authentication testing using a predefined password wordlist.

The implementation provides practical exposure to:

- Establishing SSH connections through Python.
- Understanding password-based authentication.
- Processing password candidates from text files.
- Handling authentication-related exceptions.
- Identifying successful and unsuccessful authentication outcomes.
- Understanding the security risks associated with weak SSH credentials.

The project also demonstrates how simple automation scripts can replicate patterns associated with password-guessing activity.

## 7. Learning Takeaways

Working on this project helped develop an understanding of several cybersecurity and programming concepts.

| Area | Learning Outcome |
|---|---|
| Python | File handling, loops, variables, and exception handling |
| Networking | Understanding SSH communication |
| Authentication | Understanding password-based SSH login |
| Pwntools | Using the SSH helper functionality |
| Paramiko | Understanding SSH exception handling |
| Automation | Understanding wordlist-driven testing |
| Offensive Security | Understanding automated credential-guessing techniques |
| Defensive Security | Understanding authentication monitoring and hardening |

### Key Technical Concepts Learned

- How SSH authentication works at a basic level.
- How Python can interact with network services.
- How authentication failures can be handled programmatically.
- How automated password-testing workflows operate.
- Why weak credentials create security vulnerabilities.
- How defenders can identify and mitigate automated login attempts.

## 8. Conclusion

The Python-Based SSH Authentication Testing Tool provided practical exposure to Python programming, SSH communication, and automated authentication testing.

By combining Pwntools and Paramiko, the project demonstrates how Python can be used to interact with SSH services and handle authentication outcomes.

Beyond the offensive security perspective, the project highlights the importance of strong authentication mechanisms and proper SSH security configurations.

It serves as a foundational project for exploring network security, penetration testing, Python automation, and authentication security.

## 9. Remediation for Password Cracking and SSH Brute-Force Attacks

Automated password-guessing attempts can expose SSH services to unauthorized access, particularly when weak or reused passwords are permitted.

The following security measures can help reduce this risk.

### 9.1 Disable Password Authentication

Where operationally appropriate, use SSH public-key authentication instead of password-based authentication.

In `/etc/ssh/sshd_config`, configure:

```bash
PasswordAuthentication no
PubkeyAuthentication yes
```

This reduces exposure to conventional password-guessing attacks.

Ensure that key-based access is tested before disabling password authentication to avoid losing administrative access.

### 9.2 Disable Direct Root Login

Configure the SSH server to prevent direct root authentication:

```bash
PermitRootLogin no
```

This reduces the risk associated with attackers targeting the privileged root account.

### 9.3 Implement Fail2ban

Fail2ban monitors authentication logs and can temporarily block IP addresses that generate repeated failed login attempts.

It helps reduce automated password-guessing activity against SSH services.

### 9.4 Implement Rate Limiting

Use firewall rules and network security controls to restrict excessive SSH connection attempts.

Rate limiting makes automated authentication attempts more difficult and helps reduce unnecessary server load.

### 9.5 Enforce Strong Password Policies

If password authentication must remain enabled:

- Enforce long, unique passwords.
- Prevent the reuse of compromised passwords.
- Avoid common dictionary-based passwords.
- Use a password manager.
- Consider multi-factor authentication.

### 9.6 Enable Multi-Factor Authentication (MFA)

MFA introduces an additional authentication factor beyond the password.

Even if a password is compromised, an attacker may still be unable to authenticate without the additional factor.

### 9.7 Monitor SSH Authentication Logs

Regularly review authentication logs for suspicious activity.

On many Debian-based Linux systems, SSH authentication events can be inspected using:

```bash
sudo journalctl -u ssh
```

Depending on the distribution and logging configuration, authentication records may also be available in:

```bash
/var/log/auth.log
```

Look for:

- Repeated authentication failures.
- Attempts involving unexpected usernames.
- Login activity from unfamiliar IP addresses.
- Unusual successful authentication events.
- Repeated attempts against privileged accounts.

### 9.8 Keep SSH Updated

Regularly update the OpenSSH server and operating system to receive security patches and improvements.

### Final Security Recommendation

A strong SSH security strategy should combine key-based authentication, restricted account access, MFA where supported, rate limiting, and continuous authentication-log monitoring.

No single security measure should be treated as a complete solution.

---

**Disclaimer:** This project is developed strictly for educational purposes and authorized security testing. Unauthorized attempts to access SSH services or guess credentials belonging to other users or systems are not permitted.        
