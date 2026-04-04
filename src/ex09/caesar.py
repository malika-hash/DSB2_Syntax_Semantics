import sys

def caesar():
    if len(sys.argv) != 4:
        raise Exception("Argumentlar soni noto'g'ri! Format: python3 caesar.py [action] [text] [shift]")
    action = sys.argv[1]
    text = sys.argv[2]
    
    try:
        shift = int(sys.argv[3])
    except ValueError:
        raise Exception("Shift (surish qadami) butun son bo'lishi kerak!")
    if any('а' <= char.lower() <= 'я' for char in text):
        raise Exception("The script does not support your language yet.")

  
    result = ""
    real_shift = shift if action == 'encode' else -shift

    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            new_char_code = start + (ord(char) - start + real_shift) % 26
            result += chr(new_char_code)
        else:
            result += char

    print(result)

if __name__ == '__main__':
    caesar()