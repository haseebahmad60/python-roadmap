# Password Hash Generator

A simple command-line Python application that demonstrates the fundamentals of secure password storage using cryptography, hashing, salting, and encoding.

## Table of Contents
1. [Overview](#overview)
2. [Key Cryptographic Concepts](#key-cryptographic-concepts)
3. [How It Works](#how-it-works)
4. [How to Run](#how-to-run)

---

## Overview

Storing plain-text passwords in databases is a severe security risk. This project demonstrates how to securely transform a password into a one-way representation (a cryptographic digest) combined with a random "salt" to prevent rainbow-table and collision attacks.

---

## Key Cryptographic Concepts

### 1. Hashing
Hashing is a one-way mathematical function that maps input data of arbitrary size to a fixed-size bit string (the hash). It is designed to be **irreversible**—meaning you cannot easily reconstruct the original password from the hash.

### 2. SHA-256 (Secure Hash Algorithm 256-bit)
SHA-256 is a widely recognized cryptographic hash function that produces a 256-bit (32-byte) signature. When converted to a hexadecimal string, it yields exactly 64 characters. 
* *Note:* While SHA-256 is excellent for checking file integrity or verifying data matches, it is extremely fast. Real-world applications should use deliberately slow algorithms (like Argon2id or bcrypt) for password storage to resist brute-force attacks.

### 3. Salting
A salt is a cryptographically secure random value generated for each password and concatenated with it before hashing. 
* **Why it matters:** If two users choose the exact same password (e.g., `dragon123`), they would normally have identical hashes in the database. A unique salt ensures that even identical passwords produce entirely different hashes, protecting against database-wide pattern recognition and pre-computed rainbow-table attacks.

### 4. `secrets` vs `random`
Python's standard `random` module uses pseudo-random number generation suited for simulations, not security. We use the `secrets` module because it generates **cryptographically secure random bytes** suitable for security tokens and salts.

### 5. Base64 Encoding
Base64 is a binary-to-text encoding scheme. Random salt bytes contain non-printable characters that are hard to display or store. Base64 translates these raw bytes into a clean, readable text string (containing characters `A-Z`, `a-z`, `0-9`, `+`, `/`, and `=`).

---

## How It Works

```text
User Password (String) ──> encode("utf-8") ──> Bytes
                                                 │
                                                 ▼
Cryptographically Secure Salt (Bytes) ────────>  +  ──> Salted Password Bytes
                                                         │
                                                         ▼
                                                     SHA-256
                                                         │
                                                         ▼
Hexadecimal Digest (64-char string) <─────────────── hexdigest()
```

---

## How to Run

Ensure you have Python 3.x installed. Run the script directly from your terminal:

```bash
python main.py
```

### Example Session
```text
==================================================
    PASSWORD HASHING TOOL   
==================================================
Enter your password: mypassword123
==================================================
PASSWORD HASHING RESULTS
==================================================
Algorithm used: SHA-256
Salt: G7ThmoIgbNiKj6p1PZVc3A==
Hashed Password: 2d424bf4d830e67c979227ddf1badd211021a103ab03ba3542a5e14ab286aadd
==================================================
```
