# Password Strength Checker

An educational command-line tool that evaluates password strength by checking length, character diversity, and identifying common, insecure choices.

## Table of Contents
1. [Features](#features)
2. [Scoring Criteria](#scoring-criteria)
3. [How it Works](#how-it-works)
4. [Limitations](#limitations)
5. [How to Run](#how-to-run)

---

## Features

- **Length Check**: Verifies if the password meets the minimum requirement (12+ characters).
- **Complexity Check**: Validates the presence of uppercase letters, lowercase letters, digits, and special characters.
- **Common Password Scanner**: Cross-references the input against a list of frequently used insecure passwords (case-insensitive).
- **Actionable Feedback**: Generates targeted suggestions to help improve weak passwords.

---

## Scoring Criteria

A score from `0` to `5` is calculated based on these five parameters:

1. **Length** is at least 12 characters (`+1`)
2. Contains at least one **lowercase** letter (`+1`)
3. Contains at least one **uppercase** letter (`+1`)
4. Contains at least one **digit** (`+1`)
5. Contains at least one **special character** (`+1`)

### Strength Classification
- **0–1**: Very Weak
- **2**: Weak
- **3**: Medium
- **4**: Strong
- **5**: Very Strong

---

## How it Works

The tool runs multiple independent checks on the password string using Python's built-in string methods and generator expressions with `any()`:

- **Lowercase check**: `any(c.islower() for c in password)`
- **Uppercase check**: `any(c.isupper() for c in password)`
- **Digit check**: `any(c.isdigit() for c in password)`
- **Special character check**: `any(not c.isalnum() for c in password)`

---

## Limitations

> [!NOTE]
> This is a basic educational tool. In production, simple character-class complexity rules are often less effective than checking passwords against compromised database corpuses (like HaveIBeenPwned) or using advanced entropy calculators (like `zxcvbn`).

---

## How to Run

Ensure Python 3.x is installed, then run the script from your terminal:

```bash
python main.py
```

### Example Output
```text
==================================================
    PASSWORD STRENGTH CHECKER
==================================================
Enter your password: MyP@ssword12

==================================================
PASSWORD STRENGTH CHECKER RESULTS
==================================================
Length (>=12):      ✅
Lowercase:          ✅
Uppercase:          ✅
Digit:              ✅
Special Character:  ✅
--------------------------------------------------
Score: 5/5
Strength: Strong Password
--------------------------------------------------
⚠ WARNING: This password is extremely common and insecure!
==================================================
```
