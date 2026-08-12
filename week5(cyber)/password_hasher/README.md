# Salted Hash Demonstration

A command-line learning exercise that converts a password to bytes, generates a random salt with `secrets`, and calculates a SHA-256 digest.

## Important security limitation

This project demonstrates hashing and salting mechanics; it is not a password-storage implementation. SHA-256 is intentionally fast and is therefore unsuitable for storing real user passwords. Production systems should use a maintained password-hashing implementation based on Argon2id, scrypt, or bcrypt, with appropriate parameters and verification functions.

## What it demonstrates

- One-way cryptographic digests
- Unique random salts generated with `secrets.token_bytes`
- UTF-8 conversion from strings to bytes
- Base64 encoding for displaying binary salt values
- Hexadecimal output from `hashlib.sha256(...).hexdigest()`

## Run it

No external packages are required:

```powershell
python main.py
```

Example shape of the output:

```text
Algorithm used: SHA-256
Salt: <random Base64 value>
Hashed Password: <64-character hexadecimal digest>
```

Because the salt is randomly generated, repeated runs with the same input should produce different displayed values.

## What I learned

- Hashing is different from reversible encryption.
- Salts prevent identical passwords from producing identical stored values.
- The `random` module is not intended for security-sensitive randomness; `secrets` is the appropriate standard-library choice.
- Choosing a password-specific, deliberately slow algorithm matters as much as adding a salt.
