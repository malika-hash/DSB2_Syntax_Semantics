import sys

def letter_starter():
    if len(sys.argv) != 2:
        return

    target_email = sys.argv[1]

    try:
        with open('employees.tsv', 'r') as file:
            next(file)
            
            for line in file:
                parts = line.strip().split('\t')
                
                if len(parts) == 3:
                    name, surname, email = parts
                if email == target_email:
                        print(f"Dear {name}, welcome to our team! We are sure that it will be a pleasure to work with you. That’s a precondition for the professionals that our company hires.")
                        return
    except FileNotFoundError:
        print("Xato: employees.tsv fayli topilmadi. Avval names_extractor.py ni yurgizing.")

if __name__ == '__main__':
    letter_starter()