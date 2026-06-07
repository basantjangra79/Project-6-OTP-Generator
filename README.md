# 🔐 OTP Generator & Secure Login System

A Python-based command-line Secure Login System that simulates OTP (One-Time Password) authentication with email validation, OTP expiry, limited login attempts, colored terminal output, and security checks.

This project was built to practice real-world authentication logic while improving Python fundamentals such as loops, conditionals, exception handling, modules, and user input validation.

---

# 🚀 Features

### 📧 Email Validation

* Empty email detection
* Minimum length validation
* Checks for `@` symbol
* Checks for `.` domain extension
* Validates characters between `@` and domain

### 🔑 OTP Authentication

* Generates random 4-digit OTP
* OTP expires after 60 seconds
* Maximum 3 OTP attempts
* Login success verification
* Account lock after multiple failed OTP attempts

### 🛡️ Security Features

* Maximum 5 invalid email attempts
* OTP expiration timer
* Limited OTP retries
* Graceful program exit using `Ctrl + C`

### 🎨 User Interface

* Colored terminal output using Colorama
* Professional login screen
* Status messages with emojis
* Interactive command-line experience

---

# 📸 Example Output

```text
===================================
 🔐 Welcome to Secure Login System
===================================

📧 Enter your E-mail: example@gmail.com

📩 OTP has been sent to your E-mail
(Practice OTP: 4827)
Expires in 60 Seconds.

🔢 Enter OTP: 4827

🎉 Login Successful!
✨ Welcome, You did it!
```

---

# 🧠 Concepts Used

This project helped practice:

* Functions & Logic Design
* Loops (`while`)
* Conditional Statements
* String Validation
* Exception Handling
* Random Module
* Time Module
* Terminal Styling
* User Authentication Concepts
* Input Validation
* Program Flow Control

---

# 📦 Modules Used

```python
import random
import time
from colorama import init, Fore, Style
```

### Module Purpose

| Module   | Purpose                 |
| -------- | ----------------------- |
| random   | Generate OTP            |
| time     | OTP Expiry Timer        |
| colorama | Colored Terminal Output |

---

# 📂 Project Structure

```text
Project-6-OTP-Generator/
│
├── otp-generator.py
└── README.md
```

---

# ▶️ How to Run

### 1. Clone Repository

```bash
git clone https://github.com/basantjangra79/Project-6-OTP-Generator.git
```

### 2. Move into Project Folder

```bash
cd Project-6-OTP-Generator
```

### 3. Install Colorama (Optional)

```bash
pip install colorama
```

> The program includes a fallback color system and can run even without Colorama.

### 4. Run Program

```bash
python otp-generator.py
```

---

# 🔍 Email Validation Rules

The entered email must:

✅ Not be empty

✅ Contain `@`

✅ Contain `.`

✅ Have characters between `@` and domain

### Valid Examples

```text
user@gmail.com
basant@example.in
python123@yahoo.com
```

### Invalid Examples

```text
@gmail.com
user@
usergmail.com
user@.com
```

---

# 🔐 OTP Rules

| Rule           | Value      |
| -------------- | ---------- |
| OTP Length     | 4 Digits   |
| Expiry Time    | 60 Seconds |
| OTP Attempts   | 3          |
| Email Attempts | 5          |

---

# ⚠️ Error Handling

### Invalid Email

```text
Invalid Mail! Character Missing in Mail '@'.
```

```text
Invalid Email! Missing domain extension.
```

### Wrong OTP

```text
❌ Wrong OTP. Attempts left: 2
```

### Expired OTP

```text
⏰ OTP expired. Please try again later.
```

### Too Many Email Attempts

```text
Too Many Wrong Attempts!
Wait Sometime & Try Again Later.
```

### Program Exit

```text
Program Gracefully Closed by User.
```

---

# 🎯 Learning Outcome

Through this project, I practiced:

* Building a login authentication flow
* Simulating OTP verification
* Working with timers
* Handling user mistakes safely
* Creating colorful terminal applications
* Designing security-focused logic
* Improving program structure and readability

---

# 🔮 Future Improvements

Possible upgrades for future versions:

* 6-Digit OTP Support
* Real Email OTP Delivery
* WhatsApp OTP Integration
* Password Authentication
* Account Registration System
* OTP Resend Feature
* OTP Attempt Cooldown
* User Database Integration
* SQLite Storage
* Hashing Passwords
* GUI Version using Tkinter
* Web Version using Flask

---

# 👨‍💻 Author

**Basant Jangra**

Python Learning Journey — Project #6

### Projects Completed

* Project 1 — Mini Calculator
* Project 2 — Number Guessing Game
* Project 3 — Password Generator
* Project 4 — To-Do List Maker
* Project 5 — Age Calculator
* Project 6 — OTP Generator & Secure Login System

GitHub:
https://github.com/basantjangra79

Instagram:
@Basantjangra79

---

## ⭐ If you found this project useful, consider starring the repository and following my Python learning journey.
