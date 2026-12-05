# 🔐 Caesar Cipher – Text Encryption and Decryption

## 📌 Project Overview

Caesar Cipher is a simple Python-based encryption and decryption program that uses a substitution technique to secure text messages.

It shifts each alphabetic character by a specified key value to generate encrypted text (ciphertext). The same key is used to decrypt the message and recover the original text.

This project is developed as part of a Cybersecurity Internship Task.

## ✨ Features

- Encrypts plaintext into ciphertext.
- Decrypts ciphertext into original text.
- Supports configurable shift keys from 1 to 25.
- Preserves uppercase and lowercase letters.
- Keeps spaces, numbers, and special characters unchanged.
- Provides an interactive menu-based interface.
- Validates the entered key range.

## 🛠️ Technologies Used

- **Programming Language:** Python 3
- **Code Editor:** Visual Studio Code
- **Version Control:** Git and GitHub

## 📂 Project Structure

```text
Caesar-Cipher/
│
├── caesar_cipher.py
├── README.md
├── sample_input.txt
├── sample_output.txt
└── demo.mp4
```

## ⚙️ Requirements

- Python 3 installed on your system.
- Visual Studio Code or any Python-supported editor.
- Basic knowledge of Python.

No external libraries are required.

## 🚀 How to Run the Project

**Step 1:** Clone the repository.

```bash
git clone https://github.com/YOUR-USERNAME/Caesar-Cipher.git
```

**Step 2:** Navigate to the project folder.

```bash
cd Caesar-Cipher
```

**Step 3:** Run the Python program.

```bash
python caesar_cipher.py
```

## 🔒 Encryption Example

**Input:**

```text
Message: Hello, Caesar Cipher!
Key: 3
```

**Output:**

```text
Khoor, Fdhvdu Flskhu!
```

## 🔓 Decryption Example

**Input:**

```text
Encrypted Message: Khoor, Fdhvdu Flskhu!
Key: 3
```

**Output:**

```text
Hello, Caesar Cipher!
```

## 💻 Sample Execution

```text
===================================
   WELCOME TO CAESAR CIPHER
===================================

1. Encrypt
2. Decrypt
3. Exit

Choose an option: 1

Enter message to encrypt: Hello, Caesar Cipher!
Enter key (1-25): 3

Encrypted Message: Khoor, Fdhvdu Flskhu!

Choose an option: 2

Enter message to decrypt: Khoor, Fdhvdu Flskhu!
Enter key (1-25): 3

Decrypted Message: Hello, Caesar Cipher!
```

## 🧠 How Caesar Cipher Works

The Caesar Cipher shifts each alphabetic character by a fixed number of positions.

For example, with a key of 3:

| Original | Encrypted |
|---|---|
| A | D |
| B | E |
| C | F |
| H | K |
| E | H |
| L | O |
| O | R |

The formula used for encryption is:

`E(x) = (x + key) mod 26`

The formula used for decryption is:

`D(x) = (x - key) mod 26`

## 📁 Sample Files

- **sample_input.txt:** Contains example plaintext.
- **sample_output.txt:** Contains the expected encrypted output.
- **demo.mp4:** Demonstration of program
