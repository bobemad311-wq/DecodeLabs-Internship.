def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    
   
    if mode == 'decrypt':
        shift = -shift
    
    for char in text:
        if char.isalpha():  
            base = ord('A') if char.isupper() else ord('a')
            encrypted_char = chr((ord(char) - base + shift) % 26 + base)
            result += encrypted_char
        else:
            result += char  
    
    return result


def main():
    print("=" * 40)
    print("   DecodeLabs Caesar Cipher Tool")
    print("=" * 40)
    
    text = input("\nEnter your message: ")
    shift = int(input("Enter shift key (1-25): "))
    
    encrypted = caesar_cipher(text, shift, mode='encrypt')
    decrypted = caesar_cipher(encrypted, shift, mode='decrypt')
    
    print("\n--- OUTPUT ---")
    print(f"Original:  {text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    print("=" * 40)


main()