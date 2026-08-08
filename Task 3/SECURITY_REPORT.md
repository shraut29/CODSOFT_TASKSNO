# CODSOFT Task 3 - Secure Code Assessment Report

## 1. Project Title

Secure Code Assessment of a Flask Login Application

## 2. Objective

The objective of this task is to examine a Flask-based login application, identify common security weaknesses, perform a security assessment using manual code review and static code analysis, and implement secure coding practices to improve the application's security.

## 3. Technologies Used

- Python 3.13
- Flask
- Werkzeug Security
- Bandit
- Visual Studio Code
- Google Chrome
- Windows PowerShell

## 4. Application Description

A simple Flask login application was developed for the security assessment.

The application contains a login form where a user enters a username and password. Two versions of the application were created:

1. `vulnerable_app.py` - intentionally insecure version
2. `secure_app.py` - improved secure version

The vulnerable version was analyzed to identify security weaknesses. The identified weaknesses were then addressed in the secure version.

## 5. Security Assessment Methodology

The following methods were used:

### Manual Security Review

The Python source code was manually inspected to identify insecure coding practices such as:

- Hardcoded credentials
- Insecure Flask debug configuration
- Plain-text password handling
- Lack of basic input validation

### Static Code Analysis

Bandit was used to automatically scan the Python source code for common security issues.

Command used:

    python -m bandit vulnerable_app.py

The vulnerable application produced two Bandit findings.

The secure application was then scanned using:

    python -m bandit secure_app.py

The final secure application produced no Bandit issues.

## 6. Vulnerabilities Identified

### Vulnerability 1: Hardcoded Password

**Tool:** Bandit B105

**Location:** `vulnerable_app.py`

The vulnerable application stored the password directly in the source code.

Example:

    USERNAME = "admin"
    PASSWORD = "admin123"

**Risk:**

Anyone who obtains access to the source code can see the credential.

**Severity reported by Bandit:** Low

**Recommended Fix:**

Credentials should not be stored directly in application source code. Sensitive configuration should be stored outside the source code using environment variables or a secure secrets-management system.

---

### Vulnerability 2: Flask Debug Mode Enabled

**Tool:** Bandit B201

**Location:** `vulnerable_app.py`

The vulnerable application used:

    app.run(debug=True)

**Risk:**

Flask debug mode exposes detailed debugging information and the Werkzeug debugger. Debug mode should not be enabled for production applications.

**Severity reported by Bandit:** High

**Recommended Fix:**

Disable debug mode in the application:

    app.run(debug=False)

Production applications should also use an appropriate production WSGI server.

---

### Security Weakness 3: Plain-Text Password Handling

The vulnerable version directly compared the submitted password with a readable password value.

This is not a secure way to handle passwords.

**Recommended Fix:**

The secure version uses Werkzeug password hashing functions:

    generate_password_hash()
    check_password_hash()

This allows password verification using a password hash instead of storing the readable password in the Python source code.

---

### Security Improvement 4: Input Validation

The secure version checks whether the username and password fields are empty before processing the login request.

Example:

    if not username or not password:
        return "Username and password are required.", 400

This prevents empty credentials from being processed.

## 7. Security Improvements Implemented

The following improvements were implemented in `secure_app.py`:

- Removed the hardcoded password from the Python source code.
- Stored sensitive configuration using environment variables.
- Used password hashing for password verification.
- Added basic input validation.
- Disabled Flask debug mode.
- Used `check_password_hash()` for secure password verification.
- Returned appropriate HTTP status codes for invalid requests.

## 8. Static Analysis Results

### Vulnerable Application

Command:

    python -m bandit vulnerable_app.py

Results:

- B105 - hardcoded password string
- B201 - Flask debug mode enabled
- Total issues: 2

### Secure Application

Command:

    python -m bandit secure_app.py

Results:

    No issues identified.

Total issues:

- High: 0
- Medium: 0
- Low: 0
- Total: 0

## 9. Before and After Comparison

| Security Aspect | Vulnerable Version | Secure Version |
|---|---|---|
| Hardcoded password | Present | Removed |
| Password handling | Plain-text comparison | Password hash verification |
| Credentials | Stored in source code | Environment variables |
| Debug mode | Enabled | Disabled |
| Input validation | Limited | Added |
| Bandit findings | 2 | 0 |

## 10. Testing

The vulnerable application was tested locally using:

    http://127.0.0.1:5000

The vulnerable version successfully accepted the test credentials.

The secure version was also tested locally and successfully processed valid login requests.

Invalid or empty credentials were rejected by the secure version.

## 11. Conclusion

The security assessment demonstrated how insecure coding practices can introduce vulnerabilities into a web application.

Manual source-code review and Bandit static analysis identified security issues in the vulnerable application. The application was then improved using secure coding practices including password hashing, environment-based configuration, input validation, and disabled debug mode.

The final secure application was scanned again using Bandit and produced:

    No issues identified.

This demonstrates the improvement in the security posture of the application.

## 12. Evidence

Screenshots included with this project demonstrate:

1. Vulnerable source code containing the hardcoded password.
2. Vulnerable application login.
3. Flask debug mode enabled.
4. Bandit scan showing B105 and B201.
5. Secure application running with debug mode disabled.
6. Successful secure login.
7. Final Bandit scan showing no issues identified.