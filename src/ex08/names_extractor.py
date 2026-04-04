import sys

def names_extractor():
    if len(sys.argv) != 2:
        return

    input_file = sys.argv[1]
    try:
        with open(input_file, 'r') as f_in, open('employees.tsv', 'w') as f_out:
            f_out.write("Name\tSurname\tEmail\n")
            
            for line in f_in:
                email = line.strip()
                if not email:
                    continue
                full_name_part = email.split('@')[0]
                name, surname = full_name_part.split('.')
                f_out.write(f"{name.capitalize()}\t{surname.capitalize()}\t{email}\n")
    except FileNotFoundError:
        return

if __name__ == '__main__':
    names_extractor()