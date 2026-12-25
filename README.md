# Hashlens

A privacy-preserving command-line tool that checks whether your password has appeared in a known data breach, so you can change it before attackers try it.

## How It Works

1. Your password is typed with hidden input.
2. It is hashed locally using SHA-1 and written as hexadecimal.
3. Only the first 5 characters of the hash are sent to the Pwned Passwords API.
4. The API returns every breached hash suffix that shares that prefix.
5. Hashlens looks for your suffix on your own machine.

This technique is called **k-anonymity**. Your password and its full hash never leave your device.

## Installation

```bash
pip install requests getpass4
```

## Usage

```bash
python hashlens.py
```

Enter a password when prompted.

## Results

If your password is in a known leak:

```text
This password is not safe and has been breached, immediate action is advised!
```

Stop using it everywhere and replace it with a unique one.

If it is not found:

```text
Not found, your password is safe!...for now
```

This only means it isn't in this database. It does not guarantee the password is strong.

## Credits

Breach data is provided by the [Have I Been Pwned](https://haveibeenpwned.com/Passwords) Pwned Passwords API. Built as a practice project while taking CS50P.
