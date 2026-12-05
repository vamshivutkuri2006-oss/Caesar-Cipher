
def encrypt(plaintext, key):
    ciphertext = ""

    for char in plaintext:
        if char.isalpha():
            if char.isupper():
                base = ord('A')
            else:
                base = ord('a')

            shifted = (ord(char) - base + key) % 26 + base
            ciphertext += chr(shifted)

        else:
            ciphertext += char

    return ciphertext


def decrypt(ciphertext, key):
    return encrypt(ciphertext, -key)


print("===================================")
print("   WELCOME TO CAESAR CIPHER")
print("===================================")

while True:
    print("\n1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")

    choice = input("\nChoose an option (1/2/3): ")

    if choice == "1":
        text = input("Enter message to encrypt: ")
        key = int(input("Enter key (1-25): "))

        if 1 <= key <= 25:
            result = encrypt(text, key)
            print("\nEncrypted Message:", result)
        else:
            print("Invalid key! Enter a number between 1 and 25.")

    elif choice == "2":
        text = input("Enter message to decrypt: ")
        key = int(input("Enter key (1-25): "))

        if 1 <= key <= 25:
            result = decrypt(text, key)
            print("\nDecrypted Message:", result)
        else:
            print("Invalid key! Enter a number between 1 and 25.")

    elif choice == "3":
        print("Thank you for using Caesar Cipher!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
