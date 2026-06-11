def encrypt(plaintext, shift):
    ciphertext = ""
    for char in plaintext:
        if char.isalpha():
            
            base = ord('A') if char.isupper() else ord('a')
            cipher_char = chr((ord(char) - base + shift) % 26 + base)
            ciphertext += cipher_char
        else:
            
            ciphertext += char
    return ciphertext

def decrypt(ciphertext, shift):
    
    plaintext = ""
    for char in ciphertext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            plain_char = chr((ord(char) - base - shift) % 26 + base)
            plaintext += plain_char
        else:
            plaintext += char
    return plaintext
print("=" * 45)
print("   PROJECT 2: CAESAR CIPHER - DECODELABS")
print("=" * 45)

message = input("\nEnter plaintext : ")
key     = int(input("Enter shift key (1-25): "))

encrypted = encrypt(message, key)
decrypted = decrypt(encrypted, key)

print("\n" + "-" * 45)
print(f"Original  (Input)   : {message}")
print(f"Encrypted (Output)  : {encrypted}")
print(f"Decrypted (Verify)  : {decrypted}")
print("-" * 45)


if decrypted == message:
    print("✓ Decryption successful - Key is symmetric!")
else:
    print("✗ Error in decryption")