# OWASP Juice Shop – Manual Web Application Vulnerability Assessment and Penetration Testing (VAPT)

## 1. Overview

This project focuses on performing a manual Vulnerability Assessment and Penetration Testing (VAPT) exercise on OWASP Juice Shop, an intentionally vulnerable web application developed by OWASP.

The objective is to identify, analyze, validate, and document common web application security vulnerabilities using manual testing methodologies and industry-standard security tools.

The project emphasizes understanding how vulnerabilities occur, how they can be exploited, their potential impact, and the security measures required to prevent them.

**Project Details**

| Parameter | Details |
|---|---|
| Project | OWASP Juice Shop VAPT |
| Assessment Type | Manual VAPT |
| Target | OWASP Juice Shop |
| Environment | Localhost using Docker |
| Testing Approach | Black-box / Grey-box |
| Tools | Burp Suite, Firefox Developer Tools, Docker, Linux Terminal, cURL |
| Security Standard | OWASP Top 10 |
| Project Status | Manual Testing |

## 2. Summary

The assessment involves systematically evaluating the security of OWASP Juice Shop by examining its functionalities, analyzing HTTP requests and responses, testing input validation, and evaluating authentication and authorization mechanisms.

Manual penetration testing techniques are used to identify weaknesses that may allow unauthorized access, data exposure, injection attacks, or manipulation of application functionality.

**Key Vulnerability Categories:**

1. SQL Injection (SQLi)
2. Cross-Site Scripting (XSS)
3. Broken Access Control (IDOR)
4. Authentication and Session Management Weaknesses
5. Security Misconfiguration
6. Sensitive Information Exposure
7. API Security Vulnerabilities
8. File Upload Vulnerabilities

The assessment follows a structured process of reconnaissance, application mapping, vulnerability identification, exploitation validation, impact analysis, and reporting.

## 3. About OWASP Juice Shop and Setup Guide

### 3.1 About OWASP Juice Shop

OWASP Juice Shop is an open-source, intentionally insecure web application developed by the Open Worldwide Application Security Project (OWASP).

It simulates a modern e-commerce application containing multiple security vulnerabilities based on real-world web application attack scenarios.

It is designed for cybersecurity students, penetration testers, and developers to practice identifying and understanding web application vulnerabilities in a controlled environment.

**Official Resources:**

- Official Website: https://owasp.org/www-project-juice-shop/
- GitHub Repository: https://github.com/juice-shop/juice-shop
- Companion Guide: https://pwning.owasp-juice.shop/

### 3.2 Installation Prerequisites

- Linux environment (Kali Linux / Ubuntu) or Windows with Docker Desktop.
- Docker installed and running.
- Burp Suite Community Edition.
- Firefox or Chrome browser.
- Basic knowledge of HTTP requests and responses.

### 3.3 Setup Using Docker

**Step 1: Download the Docker Image**

```bash
sudo docker pull bkimminich/juice-shop
```

**Step 2: Create and Run the Container**

```bash
sudo docker run -d \
  --name juice-shop \
  -p 127.0.0.1:3000:3000 \
  bkimminich/juice-shop
```

**Step 3: Verify Container Status**

```bash
sudo docker ps
```

**Step 4: Access the Application**

Open the browser and navigate to:

```text
http://localhost:3000
```

**Step 5: Verify Application Logs**

```bash
sudo docker logs juice-shop
```

The application is now running locally and ready for authorized security testing.

### 3.4 Testing Environment Configuration

Burp Suite Community Edition is configured as an intercepting proxy to capture and analyze communication between the browser and the application.

The default proxy listener is:

```text
127.0.0.1:8080
```

The following tools are used during the assessment:

| Tool | Purpose |
|---|---|
| Burp Suite | Intercepting and modifying HTTP requests |
| Firefox Developer Tools | Inspecting HTML, JavaScript and browser storage |
| Docker | Running the vulnerable application |
| Linux Terminal | Executing commands and inspecting services |
| cURL | Analyzing HTTP responses and endpoints |

## 4. Manual Testing Methodologies – Flowchart

The assessment follows a structured penetration testing methodology.

```mermaid
flowchart TD
    A([Start Assessment]) --> B[Define Scope and Objectives]
    B --> C[Environment Setup]
    C --> D[Reconnaissance]
    D --> E[Application Mapping]
    E --> F[HTTP Request and Response Analysis]
    F --> G[Manual Vulnerability Testing]
    G --> H{Vulnerability Identified?}
    H -->|Yes| I[Validate and Reproduce]
    H -->|No| J[Explore Other Attack Surfaces]
    J --> G
    I --> K[Assess Impact]
    K --> L[Collect Evidence]
    L --> M[Prepare Vulnerability Report]
    M --> N[Recommend Remediation]
    N --> O([End Assessment])
```

### 4.1 Reconnaissance

Reconnaissance involves collecting information about the target application before conducting vulnerability testing.

Activities include:

- Identifying application functionalities.
- Exploring accessible pages and endpoints.
- Identifying technologies and application components.
- Observing publicly accessible information.
- Understanding the application's structure.

### 4.2 Application Mapping

Application mapping involves understanding how the application communicates with its backend.

Activities include:

- Identifying HTTP methods such as GET, POST, PUT and DELETE.
- Mapping API endpoints.
- Understanding authentication workflows.
- Identifying user-controlled parameters.
- Analyzing HTTP headers, cookies and responses.

### 4.3 Manual Vulnerability Testing

The application is tested using manually crafted inputs and modified HTTP requests.

Testing includes:

- Input validation testing.
- Authentication testing.
- Authorization testing.
- Session management testing.
- API security testing.
- Business logic testing.

### 4.4 Vulnerability Validation

Suspected vulnerabilities are investigated to determine whether they are genuine security weaknesses.

Activities include:

- Reproducing the issue.
- Comparing normal and modified requests.
- Examining server responses.
- Verifying the actual security impact.
- Collecting supporting evidence.

### 4.5 Reporting

Confirmed findings are documented with:

- Vulnerability description.
- Affected endpoint.
- Reproduction steps.
- Proof of Concept (PoC).
- Screenshots and HTTP evidence.
- Potential impact.
- Remediation recommendations.

---

## 5. Vulnerabilities – Explanation and Manual Testing

### 5.1 SQL Injection (SQLi)

**OWASP Classification:** A03:2021 – Injection

**Explanation**

SQL Injection is a vulnerability that occurs when an application incorporates untrusted user input into database queries without proper validation or parameterization.

An attacker may manipulate database queries by submitting specially crafted input, potentially allowing unauthorized access to database information, authentication bypass, or modification of stored data.

**How It Works**

Consider an insecure SQL query:

```sql
SELECT * FROM Users
WHERE email = 'USER_INPUT'
AND password = 'PASSWORD_INPUT';
```

If the application directly concatenates user input into the query, malicious input may change the intended SQL logic.

**Manual Testing Methodology**

1. Navigate to the Juice Shop login page.
2. Open Burp Suite and intercept the login request.
3. Send the captured request to Repeater.
4. Identify the email and password parameters.
5. Test SQL injection payloads in the email parameter.

Example:

```sql
' OR 1=1--
```

6. Submit the modified request.
7. Analyze the HTTP response and authentication behaviour.
8. Compare the results with a normal login attempt.

**Potential Impact**

- Authentication bypass.
- Unauthorized database access.
- Exposure of sensitive information.
- Modification or deletion of database records.

### 5.2 Cross-Site Scripting (XSS)

**OWASP Classification:** A03:2021 – Injection

**Explanation**

Cross-Site Scripting is a vulnerability that occurs when an application processes and displays untrusted input without appropriate output encoding or sanitization.

It may allow an attacker to execute malicious JavaScript in another user's browser under the security context of the vulnerable website.

**Types of XSS**

1. **Reflected XSS:** Malicious input is included in an HTTP request and reflected in the application's response without proper encoding.
2. **Stored XSS:** Malicious input is stored by the application and later displayed to other users.
3. **DOM-Based XSS:** Client-side JavaScript processes untrusted input and introduces it into an unsafe DOM operation.

**Manual Testing Methodology**

1. Open the Juice Shop search functionality.
2. Enter a harmless XSS test payload.
3. Capture the request in Burp Suite.
4. Examine how the application processes the input.
5. Inspect the resulting HTML and DOM using browser Developer Tools.
6. Check whether the input is rendered as text or executable HTML.
7. Test additional input locations, such as feedback and profile fields.
8. Determine whether the behaviour is reflected, stored, or DOM-based.

Example test payload:

```html
<script>alert('XSS')</script>
```

Another HTML-context test:

```html
<img src=x onerror=alert('XSS')>
```

**Potential Impact**

- Unauthorized JavaScript execution.
- Manipulation of website content.
- Phishing through malicious page content.
- Exposure of information accessible to the affected browser session.
- Abuse of authenticated user sessions.

### 5.3 Broken Access Control / IDOR

**OWASP Classification:** A01:2021 – Broken Access Control

**Explanation**

Broken Access Control occurs when an application fails to properly enforce authorization restrictions.

IDOR (Insecure Direct Object Reference) is a common example where an attacker manipulates an object identifier to access another user's private information or resources.

For example, an application may use sequential basket IDs to identify shopping baskets.

If the backend does not verify ownership, one user may be able to access another user's basket by modifying the identifier.

**How It Works**

Example request:

```http
GET /rest/basket/1 HTTP/1.1
Host: localhost:3000
```

The identifier `1` represents a particular basket.

If authorization is not properly enforced, changing the identifier may expose another user's basket.

**Manual Testing Methodology**

1. Register two separate test accounts.
2. Log in using Account A.
3. Access the shopping basket.
4. Capture the corresponding API request in Burp Suite.
5. Identify the basket identifier.
6. Log in using Account B.
7. Attempt to access Account A's basket using the second account.
8. Examine whether unauthorized information is returned.
9. Verify whether the backend enforces ownership restrictions.

**Potential Impact**

- Unauthorized access to user information.
- Exposure of shopping basket details.
- Unauthorized modification of resources.
- Privilege escalation in more severe cases.

### 5.4 Authentication and Session Management Weaknesses

**OWASP Classification:** A07:2021 – Identification and Authentication Failures

**Explanation**

Authentication vulnerabilities occur when an application does not properly verify user identities or protect authentication mechanisms.

Session management vulnerabilities occur when authentication sessions are not securely generated, maintained, or invalidated.

Weak authentication controls may allow unauthorized users to access legitimate user accounts.

**Common Weaknesses**

- Weak password policies.
- Account enumeration.
- Inadequate login rate limiting.
- Weak password reset mechanisms.
- Improper session invalidation.
- Insecure session cookie configuration.

**Manual Testing Methodology**

1. Navigate to the login page.
2. Test valid and invalid login credentials.
3. Compare error messages and response behaviour.
4. Examine password policy during registration.
5. Inspect authentication cookies in browser Developer Tools.
6. Check cookie attributes such as Secure, HttpOnly and SameSite.
7. Log in and capture an authenticated request.
8. Log out and replay the previous request using the old session.
9. Determine whether the session has been invalidated.

**Potential Impact**

- Account takeover.
- Unauthorized account access.
- Session hijacking opportunities.
- Exposure of personal information.
- Abuse of legitimate user privileges.

### 5.5 Security Misconfiguration

**OWASP Classification:** A05:2021 – Security Misconfiguration

**Explanation**

Security Misconfiguration occurs when an application, server, database, or supporting component is configured insecurely.

Misconfigurations may expose internal information, create unnecessary attack surfaces, or weaken existing security controls.

**Common Examples**

- Missing security headers.
- Unnecessary services or endpoints.
- Detailed error messages.
- Default credentials.
- Directory listing.
- Exposed configuration files.
- Insecure cookie settings.

**Manual Testing Methodology**

1. Open the application in a browser.
2. Inspect HTTP response headers using Burp Suite.
3. Examine cookie security attributes.
4. Check error responses for unnecessary technical information.
5. Inspect publicly accessible files and directories.
6. Review application configuration exposure.
7. Determine whether the configuration creates an exploitable security weakness.

Example:

```bash
curl -i http://localhost:3000
```

Inspect headers such as:

```text
Content-Security-Policy
X-Content-Type-Options
Strict-Transport-Security
```

Also inspect:

```bash
curl -i http://localhost:3000/robots.txt
```

**Potential Impact**

- Exposure of internal application information.
- Increased attack surface.
- Assistance to attackers during reconnaissance.
- Weakening of browser-side security controls.

### 5.6 Sensitive Information Exposure

**OWASP Classification:** Depends on the root cause; commonly A02:2021 – Cryptographic Failures or A01:2021 – Broken Access Control.

**Explanation**

Sensitive Information Exposure occurs when confidential information is disclosed to unauthorized users or stored without adequate protection.

Sensitive information may include passwords, authentication tokens, personal information, API keys, and confidential application data.

This may occur because of weak access controls, insecure storage, insufficient encryption, or excessive information returned by APIs.

**Manual Testing Methodology**

1. Browse the application and inspect its JavaScript files.
2. Open Burp Suite HTTP history.
3. Examine API responses for unnecessary sensitive fields.
4. Inspect browser Local Storage and Session Storage.
5. Search responses for accidentally exposed credentials, tokens, or personal information.
6. Check whether sensitive information is accessible without proper authentication.
7. Validate whether the disclosed information can be used by an unauthorized party.

Useful search terms:

```text
password
email
token
secret
api_key
```

**Potential Impact**

- Exposure of personal information.
- Credential compromise.
- Unauthorized access to accounts.
- Abuse of exposed authentication tokens.
- Further exploitation of application functionality.

### 5.7 API Security Vulnerabilities

**OWASP Classification:** OWASP API Security Top 10 (2023).

**Explanation**

API security vulnerabilities occur when application programming interfaces fail to properly implement authentication, authorization, input validation, and other security controls.

Modern web applications rely heavily on APIs to exchange information between frontend and backend components.

Weak API security can allow unauthorized access to resources, manipulation of data, or abuse of application functionality.

**Common API Security Issues**

- Broken Object Level Authorization (BOLA).
- Broken Authentication.
- Broken Object Property Level Authorization.
- Unrestricted Resource Consumption.
- Improper API input validation.
- Excessive data exposure.
- Security misconfiguration.

**Manual Testing Methodology**

1. Browse the Juice Shop application.
2. Open Burp Suite HTTP history.
3. Identify API endpoints used by different functionalities.
4. Examine HTTP methods and request parameters.
5. Send requests to Burp Repeater.
6. Test authentication requirements.
7. Examine authorization restrictions.
8. Modify permitted test parameters and observe backend validation.
9. Compare normal and modified API responses.
10. Document confirmed weaknesses.

Example endpoint:

```http
GET /rest/products/search?q=apple HTTP/1.1
Host: localhost:3000
```

**Potential Impact**

- Unauthorized access to application resources.
- Exposure of sensitive API data.
- Unauthorized modification of application records.
- Abuse of backend functionality.
- Denial of service through resource exhaustion.

### 5.8 File Upload Vulnerabilities

**OWASP Classification:** Depends on the root cause; may relate to A04:2021 – Insecure Design or A05:2021 – Security Misconfiguration.

**Explanation**

File Upload Vulnerabilities occur when an application does not properly validate or restrict files uploaded by users.

An insecure file upload mechanism may allow attackers to upload unexpected file types, oversized files, malicious content, or files that can be interpreted unsafely by the server.

**Common Weaknesses**

- Insufficient file extension validation.
- Trusting client-provided MIME types.
- Missing file size restrictions.
- Unsafe file storage locations.
- Improper file content validation.
- Executable files being served or processed unsafely.

**Manual Testing Methodology**

1. Identify application functionalities that support file uploads.
2. Upload a legitimate image file.
3. Intercept the upload request using Burp Suite.
4. Inspect the filename, extension and Content-Type.
5. Test harmless invalid file formats.
6. Compare server responses.
7. Examine whether the application validates actual file content.
8. Determine whether uploaded files are stored and served securely.

**Potential Impact**

- Unauthorized file storage.
- Exposure of sensitive files.
- Abuse of server-side file processing.
- Malware hosting.
- Remote code execution in severe cases involving unsafe server-side execution.

---

## 6. Outcome

The assessment aims to provide practical exposure to web application security testing through manual vulnerability identification and validation.

**Expected Outcomes:**

- Identification of common web application security weaknesses.
- Understanding HTTP communication and API functionality.
- Practical experience with Burp Suite Proxy and Repeater.
- Analysis of authentication and authorization mechanisms.
- Understanding of injection-based vulnerabilities.
- Evaluation of session management and security configurations.
- Development of vulnerability documentation and reporting skills.

**Actual Assessment Results:**

The final list of successfully identified vulnerabilities, affected endpoints, and supporting evidence will be updated as testing progresses.

## 7. Learning Takeaways

Through this project, the following technical skills and concepts are explored:

**Web Application Security**
- Understanding web application architecture.
- Identifying vulnerable input handling.
- Understanding common OWASP Top 10 vulnerabilities.

**Manual Penetration Testing**
- HTTP request and response analysis.
- Burp Suite Proxy and Repeater.
- Manual SQL Injection and XSS testing.
- Authentication and session management testing.
- IDOR and access control testing.

**API Security**
- API endpoint discovery.
- API authentication and authorization.
- Request parameter manipulation.
- Response analysis and validation.

**Professional VAPT Skills**
- Vulnerability reproduction.
- Proof of Concept development.
- Security impact analysis.
- Evidence collection.
- Technical report preparation.
- Security remediation recommendations.

The project emphasizes understanding the root cause of vulnerabilities instead of depending entirely on automated scanners.

## 8. Conclusion

The OWASP Juice Shop project provides a controlled environment for understanding and practicing real-world web application penetration testing methodologies.

By performing manual testing, analyzing HTTP communication, validating security weaknesses, and documenting findings, the project develops practical skills relevant to Web Application Security and VAPT roles.

The assessment highlights the importance of identifying vulnerabilities, understanding their security impact, and recommending effective remediation measures.

It also provides a foundation for progressing towards advanced web application and API security testing.

## 9. Remediation Measures

The following security measures are recommended to strengthen applications against the vulnerability categories covered in this assessment.

| Vulnerability | Recommended Remediation |
|---|---|
| SQL Injection | Use prepared statements, parameterized queries and server-side validation. |
| Cross-Site Scripting | Apply context-aware output encoding, HTML sanitization and Content Security Policy. |
| IDOR / Broken Access Control | Implement server-side authorization and object ownership validation. |
| Authentication Weaknesses | Enforce strong passwords, MFA, rate limiting and secure recovery mechanisms. |
| Session Management | Use secure cookies, session rotation and proper session invalidation. |
| Security Misconfiguration | Follow secure configuration standards and disable unnecessary services. |
| Sensitive Information Exposure | Encrypt sensitive information and restrict access to confidential data. |
| API Security | Implement authentication, authorization, input validation and rate limiting. |
| File Upload Vulnerabilities | Validate file content, extensions, MIME types, size and storage permissions. |

### General Security Recommendations

1. Follow OWASP secure coding guidelines.
2. Conduct regular vulnerability assessments.
3. Implement secure authentication and authorization mechanisms.
4. Keep application dependencies and components updated.
5. Perform security testing throughout the software development lifecycle.
6. Maintain proper logging and monitoring.
7. Conduct periodic penetration testing.

---

## Project References

- OWASP Juice Shop: https://owasp.org/www-project-juice-shop/
- Juice Shop GitHub: https://github.com/juice-shop/juice-shop
- Juice Shop Companion Guide: https://pwning.owasp-juice.shop/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP API Security Top 10: https://owasp.org/www-project-api-security/

---

**Disclaimer:** This project is conducted in an isolated local testing environment for educational purposes and authorized security research. All testing is restricted to the locally deployed OWASP Juice Shop instance.

**Project Status:** Ongoing – Manual Vulnerability Assessment, Validation and Documentation.
