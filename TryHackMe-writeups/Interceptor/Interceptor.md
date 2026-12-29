# TryHackMe – Interceptor | Complete Walkthrough

# 1. Overview

## About TryHackMe

[TryHackMe](https://tryhackme.com/) is an interactive cybersecurity training platform that provides practical environments for learning penetration testing, network security, web application security, and ethical hacking.

It offers hands-on challenges that help learners understand real-world security vulnerabilities and exploitation techniques.

## About Interceptor

Interceptor is a web application security challenge focused on identifying and exploiting weaknesses in an application's authentication and access-control mechanisms.

The challenge involves investigating a web application named **MediaHub** and exploring vulnerabilities associated with exposed backup files, weak authentication practices, OTP verification, and server-side functionality.

The primary objectives include:

- Reconnaissance and service discovery.
- Directory and file enumeration.
- Discovering an exposed `.bak` file.
- Extracting sensitive authentication information.
- Creating a custom password wordlist.
- Performing authentication testing using Burp Suite Intruder.
- Using the Cluster Bomb attack type.
- Investigating OTP verification using Burp Suite Repeater.
- Accessing the administrative dashboard.
- Investigating the Import Feed functionality.
- Retrieving the required flags.

**Target IP:** `10.48.189.53`

**Target Application:** MediaHub

**Tools Used:** Nmap, Gobuster, Burp Suite, Intruder, Repeater, Firefox and Terminal.

---

# 2. Attack Methodology – Flowchart

The following flowchart represents the overall exploitation methodology followed throughout the challenge.

```mermaid id="4f9q2a"
flowchart TD
    A[Start] --> B[Nmap Reconnaissance]
    B --> C[Gobuster Enumeration]
    C --> D[Identify MediaHub]
    D --> E[Discover login.php.bak]
    E --> F[Extract Authentication Information]
    F --> G[Identify Password Pattern]
    G --> H[Create Custom Wordlist]
    H --> I[Burp Suite Intruder]
    I --> J[Cluster Bomb Testing]
    J --> K[Identify Valid Credentials]
    K --> L[Initial Authentication]
    L --> M[Intercept OTP Request]
    M --> N[Burp Suite Repeater]
    N --> O[OTP Parameter Manipulation]
    O --> P[Admin Dashboard]
    P --> Q[Investigate Import Feed]
    Q --> R[Local File Retrieval Testing]
    R --> S[Retrieve Flags]
    S --> T[End]
```

---

# 3. Reconnaissance and Scanning

Reconnaissance is the initial phase of penetration testing. The objective is to identify exposed services, technologies, and potential entry points.

## 3.1 Target Identification

After starting the Interceptor room on TryHackMe, the target machine was assigned the following IP address:

```bash
10.48.189.53
```

Set the target IP as an environment variable:

```bash
export IP=10.48.189.53
```

## 3.2 Nmap Scanning

Nmap was used to identify open ports, running services, and their versions.

Command:

```bash
nmap -sC -sV -p- 10.48.189.53
```
### Screenshot – Nmap Scan

![Nmap Scan](images/Screenshot_29-12-2026_185254_tryhackme.com.jpeg)

**Command explanation:**

- `-sC` – Executes default NSE scripts.
- `-sV` – Detects service versions.
- `-p-` – Scans all TCP ports.

### Observed Results

| Port | Service | Version |
|---|---|---|
| 22 | SSH | OpenSSH 8.2p1 |
| 53 | DNS | ISC BIND 9.16.1 |
| 80 | HTTP | Apache 2.4.41 |

The HTTP service was running Apache and hosted a web application titled **MediaHub**.

Another observation was that the `PHPSESSID` cookie did not have the HttpOnly attribute enabled, indicating a potentially insecure cookie configuration.



## 3.3 Gobuster Directory Enumeration

Gobuster was used to discover hidden directories and files exposed by the web server.

Command:

```bash
gobuster dir -u "http://$IP" \
-w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt \
-r -x .php,php.bak,.html,.js,.py,.git,.env,.txt \
--exclude-length 1491
```
### Screenshot – Gobuster Results

![Gobuster](images/Screenshot_29-12-2026_18581_tryhackme.com.jpeg)

**Command explanation:**

- `dir` – Directory enumeration mode.
- `-u` – Target URL.
- `-w` – Wordlist location.
- `-r` – Follows redirects.
- `-x` – Specifies file extensions.
- `--exclude-length` – Excludes responses with the specified length.

The enumeration identified several application resources, including:

- `/search.php`
- `/login.php`

Further investigation was conducted to identify exposed backup files and authentication functionality.

---

# 4. Enumeration

## 4.1 Identifying the MediaHub Application

After completing directory enumeration, the target application was accessed through the browser.

```text
http://10.48.189.53
```

The landing page displayed the application name:

**MediaHub**

The application described itself as an internal media portal used by journalists and editors to manage content and publishing.

The login functionality became the primary entry point for further investigation.

### Screenshot – MediaHub Landing Page

![MediaHub](images/Screenshot_29-12-2026_185938_tryhackme.com.jpeg)

## 4.2 Login Page Enumeration

The login page contained two authentication fields:

- Email
- Password

The authentication request was subsequently examined using Burp Suite to understand how the application handled login attempts.

### Screenshot – Login Page

![Login Page](images/Screenshot_29-12-2026_185947_tryhackme.com.jpeg)

## 4.3 Discovering the Backup File – login.php.bak

During the investigation, a backup copy of the login page named `login.php.bak` was discovered.

The backup file was downloaded and examined locally.

```bash
cd ~/Downloads
vi login.php.bak
```

Upon inspecting the source code, sensitive authentication information was discovered.

The backup file contained:

- An administrative test account.
- An administrative email address.
- Information describing the application's password-generation pattern.
- An internal development note.

The exposed information provided useful intelligence for the next stage of authentication testing.

**Security observation:**

Backup files should never be stored inside publicly accessible web directories, especially when they contain sensitive application information.

### Screenshot – Downloaded Backup File

![Backup File](images/Screenshot_29-12-2026_1917_tryhackme.com.jpeg)

### Screenshot – Backup Source Code

![Backup Source Code](images/Screenshot_29-12-2026_19231_tryhackme.com.jpeg)

---

# 5. Attack and Vulnerability Steps

## 5.1 Creating a Custom Password Wordlist

After examining the backup file, a predictable password-generation pattern was identified.

Instead of using a generic password dictionary, a custom wordlist was created based on the information discovered during enumeration.

Create a file:

```bash
nano list.txt
```

Add the relevant password candidates extracted from the identified pattern.

**Note:** Actual password candidates are intentionally omitted from this public writeup.

Save the file and verify its structure:

```bash
cat list.txt
```

The custom wordlist was prepared for subsequent authentication testing.

### Screenshot – Custom Wordlist

![Wordlist](images/Screenshot_29-12-2026_19107_tryhackme.com.jpeg)

## 5.2 Burp Suite Proxy Configuration

Burp Suite was configured to intercept HTTP traffic between the browser and the MediaHub application.

The browser was configured to route traffic through Burp using FoxyProxy.

**Steps:**

1. Launch Burp Suite.
2. Open the Proxy tab.
3. Enable the proxy listener.
4. Configure FoxyProxy to use Burp.
5. Navigate to the MediaHub login page.
6. Submit a test authentication request.
7. Intercept the request for analysis.

The intercepted request was then forwarded to Burp Suite Intruder.

### Screenshot – FoxyProxy Configuration

![FoxyProxy](images/Screenshot_29-12-2026_19310_tryhackme.com.jpeg)

### Screenshot – Login Request Interception

![Intercepted Request](images/Screenshot_29-12-2026_19541_tryhackme.com.jpeg)

## 5.3 Authentication Testing Using Burp Suite Intruder

Burp Suite Intruder was used to test the application's authentication mechanism.

The Cluster Bomb attack type was selected to test combinations of payloads across multiple request parameters.

The intercepted authentication request contained the following parameters:

```text
email
password
```

The administrative email discovered during backup-file enumeration was used for authentication testing.

**Steps:**

1. Send the intercepted login request to Intruder.
2. Select Cluster Bomb as the attack type.
3. Identify the relevant email and password parameters.
4. Configure the payload positions.
5. Load the relevant payload lists.
6. Execute the authorized lab test.
7. Analyze the generated HTTP responses.

### Understanding Cluster Bomb

Cluster Bomb tests combinations of payloads across multiple marked positions.

It is useful when testing authentication mechanisms that accept multiple input parameters.

### Screenshot – Intruder Configuration

![Intruder Configuration](images/Screenshot_29-12-2026_191053_tryhackme.com.jpeg)

## 5.4 Analyzing Intruder Results

After executing the attack, Burp Suite displayed the generated requests and responses.

The results contained:

- Request number.
- Email payload.
- Password payload.
- HTTP status code.
- Response length.
- Response information.

The responses were compared to identify differences in authentication behavior.

These observations were used to identify the credentials required to proceed with the application's authentication workflow.

**Note:** Actual passwords and successful credential combinations have been redacted.


## 5.5 Initial Authentication

Following credential identification, the administrative account was used to authenticate with MediaHub.

The browser was monitored through Burp Suite while submitting the login request.

The application then presented a Two-Factor Verification page.

### Screenshot – Authentication Request

![Authentication](images/Screenshot_29-12-2026_191355_tryhackme.com.jpeg)

## 5.6 OTP Verification

After the initial authentication stage, MediaHub introduced an additional OTP verification step.

The application requested a six-digit OTP to complete the login process.

An invalid test value was submitted, and the application returned an invalid OTP response.

This confirmed that the second authentication stage was active.

### Screenshot – OTP Verification Page

![OTP Page](images/Screenshot_29-12-2026_191521_tryhackme.com.jpeg)

### Screenshot – Invalid OTP Response

![Invalid OTP](images/Screenshot_29-12-2026_191532_tryhackme.com.jpeg)

## 5.7 OTP Parameter Manipulation Using Burp Suite Repeater

The next stage involved investigating how the application handled OTP verification requests.

The verification request was intercepted using Burp Suite Proxy.

The identified endpoint was:

```text
/verify_otp.php
```

The intercepted request was sent to Burp Suite Repeater for further analysis.

### Analyzing the Request

While inspecting the request, an important parameter was identified:

```text
is_verified
```

The application appeared to rely on a client-supplied verification state.

The request was modified to investigate whether the server independently enforced OTP verification.

The modified request was submitted using Burp Repeater.

### Server Response

The application returned a successful verification response:

```json
{
  "ok": true,
  "message": "OTP verified. Redirecting..."
}
```

This demonstrated that the application accepted the manipulated verification state.

**Vulnerability Identified:**

Improper server-side authentication and authorization validation.

Security-critical authentication decisions must never depend on client-controlled parameters.

### Screenshot – Intercepted OTP Request

![OTP Request](images/Screenshot_29-12-2026_19167_tryhackme.com.jpeg)

### Screenshot – OTP Parameter Manipulation

![OTP Bypass](images/Screenshot_29-12-2026_19185_tryhackme.com.jpeg)

## 5.8 Accessing the Admin Dashboard

Following the successful OTP verification bypass, access to the MediaHub administrative dashboard was obtained.

The dashboard displayed:

- Administrative profile information.
- User role.
- Profile picture functionality.
- Search Media functionality.
- Import Feed functionality.
- Dashboard navigation options.

The dashboard also displayed an administrative challenge flag.

**Administrative flag:** Redacted for public disclosure.

### Screenshot – Admin Dashboard

![Admin Dashboard](images/Screenshot_29-12-2026_191851_tryhackme.com.jpeg)

## 5.9 Investigating the Import Feed Functionality

After obtaining administrative access, another interesting feature was identified:

**Import Feed**

The application provided an input field for an RSS/Atom feed URL.

The description indicated that the server would fetch the supplied URL and return its raw output.

This functionality was investigated because server-side URL fetching can introduce Server-Side Request Forgery (SSRF) vulnerabilities when destination validation is insufficient.

### Initial Testing

An external feed URL was submitted for testing.

The corresponding request was intercepted through Burp Suite.

### Screenshot – Import Feed Functionality

![Import Feed](images/Screenshot_29-12-2026_191851_tryhackme.com.jpeg)

### Testing Local Network Access

A localhost address was tested:

```text
http://127.0.0.1
```

The application returned:

```text
Private network access blocked
```

This indicated that the application implemented restrictions against private network access.

### Screenshot – Private Network Access Blocked

![Private Network Blocked](images/Screenshot_29-12-2026_191935_tryhackme.com.jpeg)

### Intercepting the Import Feed Request

The Import Feed request was intercepted through Burp Proxy.

The endpoint identified in the request was:

```text
/import_feed_api.php
```

The request contained a URL parameter controlling the resource fetched by the application.

### Screenshot – Import Feed API Request

![Import Feed API](images/Screenshot_29-12-2026_19208_tryhackme.com.jpeg)

### Analyzing the Request in Repeater

The intercepted request was sent to Burp Suite Repeater to investigate the server-side URL-fetching behavior.

The request parameters and server responses were examined during testing.

### Screenshot – Import Feed Request Analysis

![Import Feed Repeater](images/Screenshot_29-12-2026_192040_tryhackme.com.jpeg)

## 5.10 Investigating Local File Retrieval

Further investigation focused on whether the Import Feed functionality could access local resources.

The local resource under investigation was:

```text
/var/www/user.txt
```

The application returned information through its JSON response.

The captured evidence demonstrates the local file retrieval investigation. However, the actual user flag value is intentionally excluded from this public writeup.

### Screenshot – Local File Retrieval Attempt

![File Retrieval](images/Screenshot_29-12-2026_192312_tryhackme.com.jpeg)

---

# 6. Getting the Flags

## 6.1 Administrative Flag

After successfully exploiting the OTP verification weakness, administrative dashboard access was obtained.

The dashboard displayed the administrative challenge flag.

```text
THM{REDACTED}
```

## 6.2 User Flag

The next objective was to investigate the Import Feed functionality and retrieve the local `user.txt` resource.

The file retrieval investigation was documented through Burp Suite.

The actual flag value has been intentionally redacted.

```text
THM{REDACTED}
```

---



# 7. Conclusion

The Interceptor challenge provided practical experience in identifying and exploiting web application security weaknesses.

The investigation demonstrated how exposed backup files can reveal sensitive application information and how insecure authentication mechanisms can compromise protected resources.

The major activities performed during this challenge included:

1. Reconnaissance using Nmap.
2. Directory enumeration using Gobuster.
3. Discovery of an exposed `login.php.bak` file.
4. Extraction of administrative authentication information.
5. Creation of a custom password wordlist.
6. Authentication testing using Burp Suite Intruder.
7. Cluster Bomb attack methodology.
8. OTP verification analysis using Burp Suite Repeater.
9. Identification of improper server-side verification.
10. Accessing the administrative dashboard.
11. Investigating the Import Feed functionality.
12. Examining local file retrieval behavior.

The most important lesson is that authentication and authorization decisions must be enforced on the server side. Client-controlled parameters must never determine whether a user has successfully completed an authentication step.

---

# 8. Remediation Measures

The following security measures can help prevent the vulnerabilities identified during the challenge.

| Identified Vulnerability | Recommended Remediation |
|---|---|
| Exposed backup files | Store backups outside publicly accessible web directories. |
| Credential disclosure | Remove sensitive credentials and comments from application source code. |
| Weak password practices | Enforce strong password policies and prevent predictable password patterns. |
| Brute-force attacks | Implement rate limiting, account lockout, and monitoring. |
| OTP verification bypass | Validate OTPs independently on the server. |
| Client-controlled verification state | Never trust parameters such as `is_verified` for authorization. |
| Insecure session cookies | Configure HttpOnly, Secure, and SameSite attributes appropriately. |
| SSRF vulnerabilities | Apply strict URL allowlisting and block internal network destinations. |
| Local file disclosure | Restrict file access and use safe server-side file-handling mechanisms. |
| Unauthorized dashboard access | Implement server-side role-based access control. |

### Additional Security Recommendations

- Use HTTPS throughout the application.
- Store passwords using Argon2id or bcrypt.
- Bind OTP verification to the correct user and session.
- Implement OTP expiration and prevent OTP reuse.
- Monitor suspicious authentication attempts.
- Restrict access to sensitive files and directories.
- Conduct regular vulnerability assessments.
- Maintain secure backup-management practices.

---

# 9. Ethical Disclaimer

This walkthrough is intended strictly for educational and cybersecurity learning purposes.

All testing and exploitation activities described in this document are intended for the authorized TryHackMe Interceptor lab environment.

Never perform brute-force attacks, authentication bypass attempts, SSRF testing, or unauthorized file access against systems without explicit permission.

**Learn responsibly. Hack ethically. Stay curious!**

---

**Platform:** TryHackMe  
**Room:** Interceptor  
**Target:** 10.48.189.53  
**Application:** MediaHub  
**Tools:** Nmap, Gobuster, Burp Suite, Intruder, Repeater, Firefox  
**Category:** Web Application Security


